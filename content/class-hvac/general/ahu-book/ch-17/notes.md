# Ch 17 · An AHU site casebook

Every chapter so far ended with a first-summer fault. This chapter collects them by **symptom**, because on site you meet the symptom first. For each one: what it looks like, what usually causes it, the cheapest checks first, and the fix.

:::tip Three big ideas
1. **Measure before you mend.** Compare a reading with the design value before you touch anything. Most wasted site days start with a guess.
2. **Split the problem.** Air side, water side, controls or power? One reading at the right place splits it in two.
3. **One gauge can lie.** A single good reading does not clear a unit. Faults hide in the section nobody measures.
:::

:::tip You need from earlier
- Pressure drops in series, and the fan against its system (Ch 0, *What a fan does*)
- Coil load from mass flow and enthalpy (Ch 0, *Moist air*)
- Filter bypass and gauges (Ch 7); face velocity and carryover (Ch 9); trap heights (Ch 10)
- Blade-pass frequency and fan arrays (Ch 11); the written sequence (Ch 14)
:::

## The puzzle: airflow falling, gauges normal

Shamal season, the first year. FAHU-04 loses airflow week by week: about 4 % a week. The BMS shows the fans at their usual speed. The filter gauge reads a normal drop, lower than the other three units. Nobody has changed anything.

```ng-explain
id: ch17-guess
prompt: Before reading on, write your guess on paper. Airflow is falling, but the filter gauge reads normal (even low). Where could the extra resistance be, and why would the gauge not see it?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** when airflow falls but the obvious gauge looks fine, the resistance is somewhere the gauge does not measure.

## A method for any fault

Faults on site feel different each time. The method is the same.

```ng-steps
id: ch17-method
title: From complaint to fix
step: **Write the symptom exactly:** what, where, when (time of day, weather), since when.
step: **Measure:** airflow, pressures across each section, temperatures and humidity, water in and out, power.
step: **Compare with design:** the selection and the commissioning record (Ch 15–16).
step: **Split:** air side, water side, controls or power. One reading at the right place halves the search.
step: **Check the cheapest cause first:** a look, a gauge, a setting, before a part.
step: **Fix, then measure again,** and write the cause and the fix in the unit's log.
```

```ng-mnemonic
id: ch17-measure-first
title: The site rule
trick: **Measure before you mend**
meaning: no part is changed, and no setting touched, until a reading has been compared with the design value.
prompt: What is the first rule of AHU fault-finding?
```

Two traps:

- **Changing two things at once.** If it works, you do not know which fixed it.
- **Trusting the BMS screen alone.** A BMS shows what its sensors say. Check a doubtful sensor with a hand instrument.

```ng-explain
id: ch17-explain-split
prompt: Rooms are warm. In three lines, say which two readings at the AHU would tell you whether the problem is on the air side or the water side.
lines: 3
```

**In one breath:** write the symptom, measure, compare with the design and commissioning record, split air, water, controls and power, check the cheapest cause first, then fix, measure again and log it.

## Water where it should not be

**Water blown past the coil.** Wet floor after the coil, wet fan section, rusting downstream.

- *Causes:* face velocity above the fin's limit; fins dirty, so water bridges them; eliminator missing (Ch 9).
- *Checks:* face velocity = airflow ÷ face area; look at the fins with a torch.

**Water around the drain on the roof, or the pan overflowing.**

- *Causes:* trap too short for the fan suction, trap dried out after a shutdown, drain blocked, air lock in a shared drain (Ch 10).
- *Checks:* trap height against $H = P/(\rho g) + 25$ mm; pour water in the trap; clear the drain.

**Sweating on the outside of the casing.**

- *Causes:* a thermal bridge at the frame, a racked door that no longer seals, wet insulation (Ch 2–3, Ch 16).
- *Checks:* where exactly? Frame lines and door edges point to bridges and seals, not to the foam.

```ng-numerical
id: ch17-num-face
title: Is the coil throwing water?
question: A coil face is {{w}} m wide and {{h}} m high. The unit moves {{q}} m³/s. What is the face velocity?
var: w | 1.4 | 2.4 | 0.1
var: h | 1.2 | 2.0 | 0.1
var: q | 3.0 | 7.0 | 0.5
answer: q/(w*h)
unit: m/s
dp: 2
tol: 2
step: $A = {{w}} \times {{h}} = {{w*h:2}}$ m²
step: $v = q/A = {{q}} / {{w*h:2}} =$ **{{q/(w*h):2}} m/s**
```

**In one breath:** water after the coil means face velocity, dirty fins or a missing eliminator; water at the drain means trap height, a dry trap or a blocked drain; sweating outside means bridges and seals, not foam.

## Rooms warm or humid

Start at the coil. Two readings split the problem: off-coil air, and chilled water in and out.

- **Valve fully open, off-coil air too warm, water returning too cold** (small water temperature rise): the coil is not taking heat from the air. Air-side fault: fins fouled, airflow bypassing the coil, or air in the coil's tubes.
- **Valve fully open, water arriving too warm or too little of it:** water-side fault: plant set point, blocked strainer, valve undersized, other coils taking the flow (Ch 16).
- **Off-coil air right, rooms still humid:** look beyond the AHU: room units, doors and leaks, or moisture carried back by the wheel (Ch 8).
- **Only on humid nights:** the coil was sized for the hot afternoon only. The humid night is the bigger load on this coast (Ch 1).

:::formula Coil load from the air side
$\dot Q = \dot m_a (h_{on} - h_{off})$

$\dot m_a$ in kg/s, $h$ in kJ/kg gives kW.
:::

On the project by day: $6.3 \times (66.8 - 33) \approx 213$ kW. If the measured load is far below that while the valve is wide open, the coil or its water is the limit.

```ng-numerical
id: ch17-num-load
title: What is the coil really doing?
question: A FAHU moves {{m}} kg/s. Air enters the coil at {{h1}} kJ/kg and leaves at {{h2}} kJ/kg. What is the coil load?
var: m | 4.0 | 8.0 | 0.1
var: h1 | 60 | 75 | 1
var: h2 | 30 | 40 | 1
answer: m*(h1-h2)
unit: kW
dp: 0
tol: 2
step: $\dot Q = {{m}} \times ({{h1}} - {{h2}})$
step: $\dot Q =$ **{{m*(h1-h2):0}} kW**
```

**In one breath:** with the valve wide open, off-coil air and the water's temperature rise split air-side from water-side faults; right off-coil air with humid rooms points beyond the AHU; humid-night-only means the coil was sized for the wrong case.

## Noise and vibration

**A low hum or rumble, felt in the structure.**

- *Causes:* shipping restraints left on, mounts bottomed out, fan out of balance, a structure that resonates near the fan speed (Ch 11, 16).
- *Checks:* look at the mounts; measure vibration on the fan and on the roof; does it change with fan speed?

**A tone, a steady whine or note.**

- *Cause:* usually the **blade-pass frequency**: blades × revolutions per second (Ch 11). A silencer weak in that band lets it through (Ch 12).
- *Check:* work out the frequency and compare with the sound measured.

**A whistle or roar that changes with damper position.** High velocity at a damper, louvre or gap; or a fan pushed near stall by a closed damper.

:::formula Blade-pass frequency
$f_{bp} = z \, n / 60$

$z$ = number of blades, $n$ = speed in rpm.
:::

```ng-numerical
id: ch17-num-bpf
title: Which band is the tone in?
question: A plug fan has {{z}} blades and runs at {{n}} rpm. What is its blade-pass frequency?
var: z | 5 | 12 | 1
var: n | 900 | 2400 | 100
answer: z*n/60
unit: Hz
dp: 0
tol: 1
step: $f = {{z}} \times {{n}} / 60$
step: $f =$ **{{z*n/60:0}} Hz**
```

**In one breath:** a felt hum points to mounts, restraints, balance or resonance; a steady tone is usually blade pass, $z\,n/60$; a whistle that moves with a damper is velocity or a fan near stall.

## Airflow falling

A fan at fixed speed delivers less air when the system resistance rises (Ch 0). So falling airflow means **added resistance** or a **weaker fan**.

- **Added resistance:** filters loading (the gauge shows it), but also the wheel, the coil, the sand-trap louvre and dampers (no gauge on most).
- **Weaker fan:** wrong rotation after an electrical change, a failed fan in an array with its backdraft damper stuck open (air goes round in a loop), a speed limit in the drive.

The cure for "one gauge can lie" is a **pressure survey**: read the drop across every section with a hand manometer, and compare each with the selection.

```ng-fill
id: ch17-fill-airflow
title: Reading a pressure survey
cols: Section: design → measured (Pa) | Verdict
row: Filters: 180 → 145 | [[a little low]]
row: Wheel: 130 → 240 | [[high: media loading]]
row: Wet coil: 160 → 290 | [[high: fins fouled]]
row: Silencer: 70 → 75 | [[normal]]
```

**In one breath:** falling airflow is added resistance or a weaker fan; survey the drop across every section, because the filter gauge only sees the filters.

## Smells, sand and dirty air

- **Musty smell:** standing water in the pan, wet insulation, a coil that never dries, UV lamps off (Ch 10, 12).
- **Sand in the rooms:** intake velocity too high at the louvre, filter frames with gaps or missing gaskets, doors leaking on the suction side (Ch 5, 7).
- **Exhaust smells in the supply:** wheel leakage or purge set wrong, or exhaust air re-entering the intake outdoors (Ch 8).

```ng-explain
id: ch17-explain-smell
prompt: A ward smells musty only in the morning. In three lines, say what you would look at first in the AHU and why mornings matter.
lines: 3
```

**In one breath:** musty means standing water or wet surfaces; sand means high intake velocity or filter bypass; exhaust smell means wheel leakage, purge or re-entry.

## Controls that fight

- **Valve hunting:** temperature swinging around set point. Causes: loop tuned too fast, a valve far too big for the coil, a sensor too close to the coil.
- **Will not restart after a fire alarm:** a manual reset nobody wrote down (Ch 13–14).
- **Wheel running when it should not:** enthalpy logic wrong, or a humidity sensor drifting.
- **Sensor drift:** humidity sensors near saturation drift most. Check against a calibrated instrument at set intervals.

```ng-mnemonic
id: ch17-words-first
title: Before blaming the controller
trick: **Sensor, sequence, setting, then software**
meaning: check the sensor's reading, the written sequence, the set points and tuning, and only then the program.
prompt: In what order do you check a control fault?
```

```ng-explain
id: ch17-explain-hunting
prompt: In three lines, explain why an oversized chilled-water valve makes the off-coil temperature hunt at part load.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

This chapter adds no new market claims. Each cause and check rests on the chapter named beside it, where its sources are listed: filters and bypass (Ch 7), coil velocity and carryover (Ch 9), trap heights and air breaks (Ch 10), fans, blade pass and arrays (Ch 11), silencers and UV (Ch 12), sequences and sensors (Ch 14). The pressure-survey numbers are our own illustration.

</details>

**In one breath:** for control faults check the sensor, the written sequence and the settings before the program; hunting is tuning or an oversized valve; no restart is an undocumented reset.

## Site walk

Take this chapter to a running AHU with a hand manometer and a thermometer if you can. Photos stay on your phone.

1. **Find every pressure test point** on the unit. Which sections have a gauge, and which have none?
2. **Read the filter gauge** and note the date of the last change.
3. **Find the drain trap.** Is there water in it? Measure its height.
4. **Listen and touch** at the fan section and on the roof beside it. Hum, tone or nothing?
5. **Find the unit's log or maintenance record.** Is the last fault written with its cause and fix?

```ng-explain
id: ch17-explain-walk
prompt: After your walk, write on paper the one section of the unit you could not measure, and how a fault there would show up first.
lines: 3
```

**In one breath:** at a real unit, find which sections can be measured and which cannot; faults hide in the second kind.

## Project file: the coastal hospital's first-year log

The imagined project's first year, as the facility team logged it. Each line names the chapter that explains it.

| Fault | Chapter |
|---|---|
| Clammy wards on humid nights | 1, 9 |
| Sweating at frame lines | 2, 3 |
| Sand in the pre-filters | 5, 7 |
| Dry trap, water on the roof | 10 |
| Hum and a sweating door | 11, 16 |
| No restart after fire test | 13, 14 |
| Power above the brochure | 15 |
| Airflow falling (FAHU-04) | 7, 8, 9 |

**The puzzle, solved.** The pressure survey on FAHU-04 matches the table in *Airflow falling*: filters a little low, wheel and coil high. Low filter drop with rising downstream drops means dust is **going round** the filters, not through them. The filter section is opened. Two holding-frame gaskets were never fitted after the first filter change. Fine dust has bypassed the filters for weeks. It has loaded the wheel media and the coil fins. The filter gauge read low because part of the air was taking the easy way.

The fix: fit the gaskets, clean the wheel and coil as the makers say, and add **pressure test points across the wheel and coil** to the monthly round. One gauge had lied.

```ng-explain
id: ch17-explain-project
prompt: On paper, write the monthly check round for these FAHUs in five lines, so that each fault in the log above would be caught early.
lines: 5
```

**In one breath:** the hospital's first year produced one fault from almost every chapter; FAHU-04's falling airflow was filter bypass, which the filter gauge could not see and a section-by-section survey found.
