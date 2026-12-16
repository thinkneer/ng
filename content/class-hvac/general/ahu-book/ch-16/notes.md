# Ch 16 · Factory tests, delivery, installation and commissioning

A selection (Ch 15) is a promise on paper. This chapter follows the unit from the factory floor to handover. It covers what a factory test can prove, how sections travel and are lifted and stored, what installers get wrong, the order of start-up, and how flows are measured.

:::tip Three big ideas
1. **Find faults where they are cheapest: the factory.** Test there what the factory can prove. Leave capacity and room sound to the certificate and the site.
2. **Most first-year faults are made between factory and start-up.** Lifting, storage and installation break good units.
3. **Protect before you power; measure what you designed for.** Prove the safeties before any fan runs. Then measure mass flow and dew point, not just "it runs".
:::

:::tip You need from earlier
- Fan pressure, and flow through a fixed resistance (Ch 0, *What a fan does*)
- Air density and mass flow (Ch 0, *Air as a gas*)
- Casing leakage classes (Ch 2) and trap heights (Ch 10)
- Fan arrays, vibration and one fan out (Ch 11); the written sequence (Ch 14)
:::

## The puzzle: a humming ward and a sweating door

First summer at the coastal hospital. Nurses on the top floor report a low hum under FAHU-03. The other three units are quiet. On the same unit, one access door is cold and wet on the outside on humid mornings. The other doors are dry.

All four units passed the same factory test.

```ng-explain
id: ch16-guess
prompt: Before reading on, write your guess on paper. What could make one unit hum and one of its doors sweat, when four identical units passed the same factory test?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** when identical units passed the same factory test and only one misbehaves, look at what happened to that one unit after it left the factory.

## Factory tests

A [[factory acceptance test|factory-acceptance-test]] (FAT) checks the real units before they ship. The client or consultant often witnesses it. The factory is the cheapest place to find a fault. There, a panel is changed in an hour. On a roof it needs a crane.

A typical witness test, in order:

1. **Documents and look:** dimensions, section order, connection sides, materials as submitted, name plates.
2. **Coil pressure test:** each coil holds its test pressure for the stated time (Ch 9).
3. **Casing leakage:** the closed unit is pressurised, then depressurised. The leak flow is measured against the panel area. EN 1886:2025 tests at **+400 Pa and −400 Pa**. The 2007 edition used −400 and +700 Pa.
4. **Electrical:** insulation resistance, earth, and every control point forced and seen at the controller (Ch 14).
5. **Run test:** rotation, current, vibration, and one fan stopped to prove the N+1 alarm (Ch 11).

:::formula Casing leakage allowance
$q_L = f \times A$

$f$ = the class's leak rate (L/s per m² of panel), $A$ = panel area.
:::

The project casing has 115 m² of panel. At the 2007 L1 rate of 0.15 L/s·m², the allowance is about **17 L/s**. That is about 0.3 % of 5.5 m³/s.

```ng-numerical
id: ch16-num-leak
title: Leakage allowance of a casing
question: An AHU casing has {{A}} m² of panel. Its class allows {{f}} L/s per m² at the test pressure. What is the allowed leak flow, and what percentage is that of a design flow of {{q}} m³/s?
var: A | 60 | 160 | 5
var: f | 0.15 | 0.45 | 0.05
var: q | 3.0 | 8.0 | 0.5
let: L = A*f
answer: 100*L/(1000*q)
unit: %
dp: 2
tol: 2
step: $q_L = {{A}} \times {{f}} = {{L:1}}$ L/s
step: $100 \times {{L:1}} / ({{q}} \times 1000) =$ **{{100*L/(1000*q):2}} %**
```

:::tip What a factory test cannot prove
The factory has no design-day air and no building ducts. So it cannot prove coil capacity or room sound. Those rest on the certificate (Ch 15) and the site.
:::

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

- EN 1886 test pressures: the 2024 draft (prEN 1886, iTeh sample) says the leakage test pressure "is changed to 400 Pa and −400 Pa"; it also says classes for strength, casing leakage and filter bypass exist only for the **real unit**, while a model box gives the test procedure only. The 2007 values (−400 Pa; +700 Pa) and the L1 rate (0.15 L/s·m² at −400 Pa) are as in Ch 2.
- Eurovent Certification, *Programme focus: air handling units*: model box tests for strength, leakage, bypass and thermal performance; a yearly check of the selection software; one real unit per range compared with the software in an independent laboratory, retested every three years.

</details>

**In one breath:** a witness test checks documents and materials, coil pressure, real-unit casing leakage (±400 Pa under EN 1886:2025), wiring and points, and a run with one fan out; it cannot prove coil capacity or room sound.

## Delivery, lifting and storage

**Shipping splits.** A long FAHU travels in sections. Each split falls between sections, never through a coil or the wheel. Each section has its own lifting points. The joining kit (gaskets, bolts, cover strips) travels with it, labelled.

**Lifting.** Lift only by the base-frame lugs. Use a **spreader bar** so the slings to the casing pull straight up. Angled slings squeeze the casing, and their tension grows as the angle flattens:

:::formula Sling tension, two slings
$T = \dfrac{W}{2 \sin\theta}$

$W$ = weight (N), $\theta$ = sling angle above the horizontal.
:::

A 2.5 t section on two slings at 60° puts about **14 kN** in each sling. At 30° it is about **25 kN**. Without a spreader bar, part of that pull squeezes the casing sideways. A squeezed casing racks: it goes out of square, and its doors stop sealing.

<figure class="fig" id="ch16-lift">
<svg viewBox="0 0 340 220" role="img" aria-label="A section lifted with a spreader bar: slings from the hook to the bar, then vertical slings to the base frame lugs" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M170,12 v16" />
<path d="M164,28 q6,10 12,0" />
<path d="M170,34 L80,74 M170,34 L260,74" />
<path d="M70,74 H270" stroke-width="4" class="u"/>
<path d="M80,78 V160 M260,78 V160" />
<rect x="70" y="110" width="200" height="56" rx="2"/>
<path d="M62,166 H278 V176 H62 Z" fill="currentColor" fill-opacity="0.15"/>
<circle cx="80" cy="164" r="4" fill="#E0B400" stroke="none"/>
<circle cx="260" cy="164" r="4" fill="#E0B400" stroke="none"/>
<text x="185" y="22" fill="currentColor" stroke="none">hook</text>
<text x="20" y="64" fill="currentColor" stroke="none">spreader bar</text>
<text x="120" y="142" fill="currentColor" stroke="none">AHU section</text>
<text x="100" y="200" fill="currentColor" stroke="none">base frame lugs</text>
<text x="215" y="54" fill="currentColor" stroke="none">θ</text>
</svg>
<figcaption>Lifting a section: the spreader bar keeps the slings to the casing vertical (our own sketch).</figcaption>
</figure>

```ng-figure
id: ch16-lift-parts
title: Lifting a section
svg: ref: notes#ch16-lift
caption: Tap each part.
part: 170, 40 | Hook and angled slings | Tension grows as θ flattens: T = W / (2 sin θ).
part: 240, 74 | Spreader bar | Keeps the slings to the casing vertical.
part: 260, 120 | Vertical sling | Pulls straight up; no squeeze on panels.
part: 80, 164 | Base frame lug | Lift only here, never by panels or coil headers.
```

**Storage.** Gulf sites often store units outdoors for weeks, in sun, dust and humidity. Makers' storage instructions usually ask for:

- units off the ground, on a level base;
- all openings and pipe ends capped;
- wrapping kept on and shaded; doors closed; sensors and controllers sealed;
- fan and wheel shafts turned by hand at set intervals, so bearings do not mark from standing still.

```ng-fill
id: ch16-fill-storage
title: Storage: what protects what?
cols: Instruction | What it prevents
row: Cap openings and pipe ends | [[dust and water inside coils and casing]]
row: Turn fan shafts by hand | [[bearing marks from standing still]]
row: Keep panels closed and sealed | [[controller damage from dust and condensation]]
row: Off the ground on a level base | [[base frame twist and standing water]]
```

**In one breath:** split between sections with labelled joining kits; lift only by the base-frame lugs with a spreader bar, because sling tension is $W/(2\sin\theta)$ and angled slings rack the casing; store off the ground, capped, shaded and closed, and turn shafts by hand.

## Installation

The installer finishes the casing the factory started. Many of the faults in Ch 17 begin here.

- **Base:** level and flat. The base frame bears along its whole length, not on four points. A twisted frame racks the panels.
- **Joining sections:** gaskets on the full perimeter, bolts tightened in order, cover strips fitted. The joint is part of the casing's leakage class.
- **Fans:** remove the **shipping restraints** from the anti-vibration mounts. Do not stretch the flexible connections tight.
- **Drain:** build the trap to the heights in Ch 10. On the project that needs a 200 mm plinth.
- **Coil piping:** isolating valves, a strainer, a flushing bypass, unions, a balancing valve. Support the pipes apart from the coil header.
- **Ducts and fire dampers:** connect through flexible connectors; fix fire dampers as listed (Ch 13).
- **Electrical:** cables from below or with drip loops; glands sealed; sun shield on the panel (Ch 14).

```ng-mnemonic
id: ch16-level-joined
title: Installation checks in the order they fail
trick: **Level, Join, Free, Trap, Flush**
meaning: **Level** base · **Join** sections with full gaskets · **Free** the fan mounts of shipping restraints · **Trap** to Ch 10 heights · **Flush** the pipes on bypass before the coil.
prompt: What five installation checks come first on an AHU?
```

```ng-explain
id: ch16-explain-restraints
prompt: In three lines, explain what happens if a fan's shipping restraints are left in place, and how you would spot it.
lines: 3
```

**In one breath:** install on a level base that carries the frame along its length; join sections with full gaskets; free the fan mounts; build the trap to height; flush pipes on a bypass; support pipes apart from the coil.

## Pre-commissioning and start-up

Start-up goes in a fixed order. Nothing runs before what protects it is proved.

```ng-steps
id: ch16-start
title: From a dead unit to a running FAHU
step: **Clean and inspect inside:** remove debris; check panels, doors and joints; fit the filters.
step: **Prove the protections:** fire-alarm stop, damper end switches, humidity alarms, door interlocks for UV lamps.
step: **Electrical checks:** insulation resistance, earth, supply voltage and phase order.
step: **Fans:** bump for rotation, then run; record current, speed and vibration for **every** unit.
step: **Water side:** pipes flushed on bypass; then fill and vent the coil; stroke the valve.
step: **Run the sequence:** start, normal control, wheel logic, fire stop and restart, as written (Ch 14).
```

```ng-mnemonic
id: ch16-protect-first
title: Start-up order
trick: **Protect before you power**
meaning: prove fire stop, end switches and interlocks **before** any fan runs; then power, then water, then the sequence.
prompt: What must be proved before an AHU's fans run for the first time?
```

```ng-explain
id: ch16-explain-order
prompt: In three lines, explain why chilled-water pipes are flushed on a bypass before the coil is filled.
lines: 3
```

**In one breath:** clean, prove every protection, check the electrics, run the fans and record each unit, flush then fill the water side, then run the written sequence end to end.

## Testing, adjusting and balancing

[[TAB|testing-adjusting-and-balancing]] sets each flow to design and records it. Two flows matter most on a FAHU: air and chilled water.

**Air: two methods.**

1. **Duct traverse.** Read a [[pitot tube|pitot-tube]] at a grid of points across a straight duct. Average, then multiply by the area. It needs a long straight duct. Rooftop units rarely have one.
2. **Fan inlet ring.** Many plug fans have a pressure tap at the inlet cone. The maker gives a **k factor** for each fan size.

:::formula Flow from an inlet-ring k factor
$q = k \sqrt{\Delta p}$

Check the maker's units: commonly $q$ in m³/h and $\Delta p$ in Pa.
:::

With $k = 348$ and 400 Pa, one fan moves $348 \times 20 = 6960$ m³/h, about **1.93 m³/s**. The project's fans each move 1.375 m³/s (4950 m³/h). So each tap should read about $(4950/348)^2 \approx$ **200 Pa**.

```ng-numerical
id: ch16-num-kfactor
title: Fan flow from the inlet-ring pressure
question: A plug fan's inlet ring has k = {{k}} (q in m³/h, Δp in Pa). The tap reads {{pr}} Pa. What is the fan's airflow in m³/s?
var: k | 150 | 500 | 10
var: pr | 100 | 600 | 25
answer: k*sqrt(pr)/3600
unit: m³/s
dp: 2
tol: 2
step: $q = {{k}} \sqrt{ {{pr}} } = {{k*sqrt(pr):0}}$ m³/h
step: $q = {{k*sqrt(pr):0}} / 3600 =$ **{{k*sqrt(pr)/3600:2}} m³/s**
```

**Water.** Read the pressure drop across a balancing valve or the coil. Set the flow to design (the project: about 7.0 L/s).

**Then prove the result,** not only the flows:

- off-coil dew point on a humid day (Ch 14);
- filter drops at clean, as the gauges' baseline (Ch 7);
- sound and vibration, recorded per unit;
- every sensor checked against a calibrated instrument.

:::tip Measure the flow you designed for
A FAHU is designed for a mass flow. Record the air temperature where you measure, and convert the volume to mass (Ch 0, *Air as a gas*).
:::

**Handover.** Manuals, as-built drawings and sequences, the TAB report, spare filters, operator training. The defects liability period starts. What happens next is Ch 17.

```ng-explain
id: ch16-explain-traverse
prompt: In three lines, say why an inlet-ring k factor is often better than a duct traverse on a rooftop FAHU, and what it depends on.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

An ebm-papst plug-fan data sheet (distributor copy, Farnell) notes on its drawing an "inlet ring with pressure tap (k-factor: 348)". The data sheet gives no formula or units; $q = k\sqrt{\Delta p}$ with $q$ in m³/h and $\Delta p$ in Pa is the convention we have seen in makers' fan documents, so check each maker's own note. The 7.0 L/s and 1.375 m³/s are the project values from Ch 9 and Ch 11.

</details>

**In one breath:** measure air by traverse where the duct allows or by each fan's inlet ring ($q = k\sqrt{\Delta p}$, in the maker's units); set water flow at the balancing valve; then prove dew point, record filter drops, sound and vibration, calibrate sensors, and hand over.

## Site walk

Take this chapter to a real AHU during or after installation. Photos stay on your phone.

1. **Find the lifting lugs** on the base frame. Are there marks of slings anywhere else on the casing?
2. **Find the anti-vibration mounts** under a fan. Is any shipping bolt, bracket or red tag still there?
3. **Find a section joint.** Look and feel along it: is the gasket continuous, are the cover strips fitted?
4. **Find the coil piping.** Trace the strainer, the isolating valves and the balancing valve. Is there a flushing bypass?
5. **Find the commissioning or TAB record.** Is there a vibration reading for this unit, and an airflow with its temperature?

```ng-explain
id: ch16-explain-walk
prompt: After your walk, write on paper the one thing you found that a factory test could never have caught, and who should have checked it.
lines: 3
```

**In one breath:** at a real unit, check the lugs, the mounts, a joint, the coil piping and the commissioning record: each one is a fault that only site work can create or catch.

## Project file: the coastal hospital FAHUs, tender to first summer

This chapter walks the imagined project once, end to end. It collects what each chapter found at each stage. Four rooftop FAHUs, 5.5 m³/s each, 800 m from the sea.

**1 · Tender.** Each vague clause becomes a query or a checkable line: panel fire class and density (Ch 3), coastal skins with stated paint classes (Ch 4), sand-trap efficiency at the real speed (Ch 5), ISO 16890 filter groups (Ch 7), wheel at the design day (Ch 8), coil coating and face velocity (Ch 9), a BACnet profile (Ch 14), class and fan power with a stated state (Ch 15).

**2 · Submittal.** Returned items: selection at clean filters (Ch 15), coil line with dry-bulb only (Ch 9), no one-fan-out point (Ch 11), sequence on temperature instead of dew point (Ch 14).

**3 · Factory.** All four units pass: leakage within class, coils hold pressure, points forced, one fan stopped and the others speed up.

**4 · Delivery and storage.** The crane crew is short of a spreader bar for the last lift, FAHU-03's fan section. They lift it on angled slings. One unit stands two months with its panel door open; its controller fails (Ch 14).

**5 · Installation.** Plinth at 200 mm for the trap (Ch 10). Fire dampers fixed in the slab as listed (Ch 13). Two extra duct elbows add about 60 Pa (Ch 15). Nobody checks FAHU-03's fan mounts after the late lift.

**6 · Start-up and TAB.** Inlet rings read about 200 Pa per fan: about 1.375 m³/s each. The dew point is checked on a humid night. But the start-up sheet for FAHU-03 has no vibration reading. It was started on a busy day.

**7 · First summer: the puzzle, solved.** Two faults, both from step 4 and 5:

- **The hum:** FAHU-03's fan mounts still have their shipping restraints. The springs cannot work, so the fans' vibration goes straight into the roof slab. Removing the restraints stops the hum. A vibration reading at start-up would have caught it.
- **The sweating door:** the angled slings squeezed the fan section. The casing racked slightly. One door no longer seals. That door is on the fan's discharge side, where the casing is above outdoor pressure. Cold air leaks out through the gap and chills the door's edge. The outside surface falls below the outdoor dew point and sweats (Ch 3). The frame is re-squared and the seal replaced.

The factory test was right: the units left the factory sound.

```ng-explain
id: ch16-explain-project
prompt: On paper, write the five most important lines you would add to this project's start-up checklist so these two faults are caught before handover.
lines: 5
```

**In one breath:** every stage has its own checks; the factory proved the units sound; the hum and the sweating door were made by a lift without a spreader bar and a start-up sheet without a vibration reading.
