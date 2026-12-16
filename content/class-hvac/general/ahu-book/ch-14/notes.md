# Ch 14 · Electrical, controls and BMS points

Every part from Ch 2 to Ch 13 is now in the casing. Wiring and logic turn them into a working FAHU: power to the fans, sensors that tell the controller what the air is doing, a sequence that starts, runs, protects and stops the unit, and a link that shows it all to the building management system (BMS). Most first-year FAHU complaints are not broken parts. They are control.

:::tip Three big ideas
1. **Power has side effects.** Starting current, power factor and harmonics reach the whole building, not just the unit.
2. **Control the job, not the habit.** A FAHU's job is dry air, so it controls the off-coil dew point, not only a temperature.
3. **Write it in words, then prove every point.** The sequence says what happens in every case; the points list and tests prove the wiring does it.
:::

:::tip You need from earlier
- Dew point and moist air (Ch 0, *Moist air*)
- EC motors, VFDs and roof heat (Ch 11, *Motors, drives and the Gulf heat*)
- When to slow or stop the wheel (Ch 8, *Unbalanced flows and speed control*)
- Minimum water velocity in a coil (Ch 9, *The water side: velocity, circuits and pressure*)
- Fans stopping on a fire alarm (Ch 13, *The FAHU in a fire: static or dynamic?*)
:::

## The puzzle: the unit that stayed off

First summer at the coastal hospital. The fire team runs a planned fire-alarm test at 10 pm. All four FAHUs stop, as they should. The panel is reset. FAHU-01, -02 and -04 restart. FAHU-03 does not. The BMS screen shows it "enabled", with no alarm. By morning its wards are warm and clammy.

```ng-explain
id: ch14-guess
prompt: Before reading on, write your guess on paper. Why would one unit stay off after the alarm is reset, while the BMS shows nothing wrong?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a screen that says "enabled" is not a unit that runs; this chapter shows how to make the two agree.

## Power to the unit

A rooftop FAHU takes power at one point. It shares it between fans, wheel drive, controls, lights and any UV lamps.

- **Where the switchgear lives:** a **unit-mounted control panel** (wired and tested in the factory) or a **motor control centre** (MCC) in a plant room. Unit-mounted saves site wiring. It also puts electronics on a hot roof, so enclosure, cooling and sun shield matter.
- **Starting:** a large motor started direct on line draws several times its running current. VFDs and EC motors start softly by nature.
- **Power factor:** the utility sets a band for the installation. Check what the drives do to it.
- **Outdoor enclosures:** switches and panels on a roof need weather protection, IP55 or better.

:::formula Three-phase motor current
$I = \dfrac{P_{out}}{\sqrt 3\,V\,\text{PF}\,\eta}$

$P_{out}$ in W, $V$ line-to-line in V. An 11 kW motor at 400 V, PF 0.9, η 0.93: about 19 A.
:::

```ng-numerical
id: ch14-num-current
title: Running current of a fan motor
question: A {{P}} kW fan motor runs at 400 V with power factor {{pf}} and efficiency {{eta}} %. Find the line current.
var: P | 2.2 | 30 | 0.1
var: pf | 0.80 | 0.95 | 0.01
var: eta | 88 | 95 | 1
answer: P*1000/(sqrt(3)*400*pf*eta/100)
unit: A
dp: 1
tol: 2
step: $I = \dfrac{ {{P*1000}} }{1.732 \times 400 \times {{pf}} \times {{eta/100:2}}}$
step: $I =$ **{{P*1000/(sqrt(3)*400*pf*eta/100):1}} A**
```

**[[Harmonics|harmonics]].** A VFD or EC motor's rectifier draws current in pulses, not a smooth sine wave. These harmonic currents heat transformers and cables and distort the building's voltage. Specifications often quote **IEEE 519-2022**, which limits the current's total demand distortion (TDD) where the building meets the utility. The limit depends on how stiff the supply is. For an AHU maker the practical questions are: does each drive have a DC choke or line reactor, does the spec ask for low-harmonic drives or filters, and who does the building-level study?

:::formula Total demand distortion
$\text{TDD} = \dfrac{I_{h,rms}}{I_L}$

$I_{h,rms}$ = rms of all harmonic currents; $I_L$ = maximum demand load current at the connection point.
:::

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

DEWA's regulations (2017 edition) list current-limiting starting equipment such as adjustable speed drives, approve larger motors case by case, ask for an installation power factor between 0.9 lagging and unity (0.95 lagging recommended), ask for weather-protected IP55 outdoor switches and socket outlets, and name VSDs and VFDs as harmonic sources, holding the consumer to European and UK power-quality standards ([DEWA Regulations for Electrical Installations, 2017](https://dewa.gov.ae/-/media/DEWA_Regulations_for_Electrical_Installations_2017_Edition.ashx)). IEEE 519-2022 TDD limits run from 5 % where the short-circuit current is under 20 times the load current up to 20 % for very stiff supplies; voltage distortion at 1 kV or less is limited to 8 % ([summary of IEEE 519-2022 tables](https://powerquality.blog/2023/06/01/power-quality-ieee-519-2022/)).

</details>

**In one breath:** a FAHU's power comes through a unit panel or an MCC; check starting method, power factor, enclosure rating on the roof, and the harmonics its drives add against the limits the spec and the utility apply.

## Sensors and what their accuracy means

The controller only knows what its sensors tell it.

| Sensor | Where | Used for |
|---|---|---|
| Temperature and humidity | outdoor, off-coil, exhaust | coil control, wheel logic, dew point |
| Differential pressure | across each filter bank, the wheel, the coil | dirty-filter alarms, fault finding |
| Airflow station or fan inlet ring | intake or fan | constant outdoor airflow |
| Duct static pressure | supply duct | fan speed where the duct is variable |
| Smoke detector | supply duct, after the filters | fire stop |
| Valve position feedback | chilled-water valve | hunting, minimum opening |

A FAHU's real job is **dry** air. Room fan-coils do most of the sensible cooling; the FAHU removes the outdoor air's moisture. So the best controlled variable is often the **off-coil [[dew point]]**, worked out from temperature and humidity. Humidity sensors are less accurate than temperature sensors, and near saturation small errors matter.

:::formula Dew point from temperature and RH (Magnus)
$\gamma = \ln(\text{RH}) + \dfrac{17.625\,T}{243.04 + T}$

$T_{dp} = \dfrac{243.04\,\gamma}{17.625 - \gamma}$

$T$ in °C, RH as a fraction.
:::

At 12 °C and 95 % RH the dew point is about 11.2 °C. If the sensor is 2 % out either way, the true dew point is anywhere from about 10.9 to 11.5 °C. That is acceptable. A sensor that has drifted 5 % after a year in wet air is not. Ask for sensors made for high humidity, and a calibration check in the maintenance plan.

```ng-numerical
id: ch14-num-dp
title: Off-coil dew point from a sensor reading
question: The off-coil sensor reads {{T}} °C and {{RH}} % RH. Find the dew point.
var: T | 10 | 15 | 0.5
var: RH | 85 | 99 | 1
let: g = ln(RH/100) + 17.625*T/(243.04 + T)
answer: 243.04*g/(17.625 - g)
unit: °C
dp: 1
tol: 1
step: $\gamma = \ln({{RH/100:2}}) + \dfrac{17.625 \times {{T}}}{243.04 + {{T}}} = {{g:4}}$
step: $T_{dp} = \dfrac{243.04 \times {{g:4}}}{17.625 - {{g:4}}} =$ **{{243.04*g/(17.625 - g):1}} °C**
```

```ng-mnemonic
id: ch14-dry-air
title: What does a FAHU control?
trick: **Dry air is the job**
meaning: Room units do the sensible cooling; the FAHU's job is moisture, so it controls the off-coil dew point.
prompt: What variable should a FAHU's coil valve control?
```

**In one breath:** a FAHU controller reads temperature, humidity, pressure difference, airflow, static and smoke; since its job is dry air, control the off-coil dew point, and choose and recalibrate humidity sensors for near-saturated air.

## A FAHU points list

A **[[points list]]** is the contract between the AHU maker, the controls contractor and the BMS: every signal, its type and what it does. **AI** = analogue in (a measurement). **AO** = analogue out (a modulating command). **DI** = digital in (a status or alarm). **DO** = digital out (an on/off command).

| Point | Type | Purpose |
|---|---|---|
| Outdoor air temperature, RH | AI | wheel logic, sequences |
| Off-coil temperature, RH | AI | dew-point control |
| Exhaust air temperature, RH | AI | wheel logic |
| Filter differential pressures | AI | dirty-filter alarm, trend |
| Supply airflow | AI | outdoor-air control |
| Chilled-water valve command | AO | dew-point control |
| Fan speed command | AO | airflow control |
| Wheel speed command | AO | recovery control |
| Fan enable; damper open | DO | start and stop |
| Fan run or fault, each fan | DI | proof, N+1 alarm |
| Damper end switches | DI | proof before fan start |
| Wheel rotation sensor | DI | broken belt alarm |
| Fire alarm; duct smoke detector | DI | fire stop |
| Fire trip latched | DI | shows a unit waiting for a reset |
| Drain-pan float switch | DI | overflow alarm (Ch 10) |

A command (DO) and its proof (DI) belong together. If the unit is commanded on but no fan proves running within a few minutes, that is an alarm: **command and status disagree.**

```ng-fill
id: ch14-fill-points
title: Point types
cols: Point | Type
row: Chilled-water valve command | [[AO]]
row: Fan run status | [[DI]]
row: Off-coil humidity | [[AI]]
row: Damper open command | [[DO]]
```

**In one breath:** a points list fixes every signal by type (AI, AO, DI, DO) and purpose; pair each command with its proof and alarm when they disagree.

## Sequences of operation

A **[[sequence of operation]]** is the logic written in words, before anyone codes it. For the project FAHU:

```ng-steps
id: ch14-start
title: Starting a FAHU safely
step: **Enable.** The BMS (or schedule) calls the unit; the controller checks no fire alarm or smoke signal is active.
step: **Open and prove dampers.** Outdoor and exhaust dampers open; their end switches must prove open before any fan starts.
step: **Start fans at low speed.** Fans start and prove running; no fan runs against closed dampers.
step: **Wait for cooling.** The chilled-water valve opens; fans stay at low speed until the off-coil temperature shows the coil is cooling (protects motors on a hot day, Ch 11).
step: **Ramp to duty.** Fans ramp to the airflow set point; the valve takes control of the off-coil dew point.
step: **Enable the wheel.** The wheel runs when outdoor enthalpy is above exhaust enthalpy by a dead band; otherwise it slows or stops (Ch 8).
```

During **normal running**, the valve controls the off-coil dew point, with a **minimum valve position** so the coil's water never goes laminar (Ch 9). The fans hold the airflow as filters load. Filter pressure drops raise alarms at the change point. A fan failure in an N+1 array raises an alarm while the others speed up (Ch 11). On a **fire alarm** or smoke signal, the fans stop and the dampers close. After **power returns** or the alarm clears, the unit restarts through the same sequence, automatically or after a manual reset, as the fire strategy says. That choice is written down, the same for every unit.

:::tip Write the sequence before the code
Most control faults are missing words: what happens on a humid night at minimum flow, after a power cut, or when one fan fails. If the sequence does not say, the programmer guesses.
:::

```ng-mnemonic
id: ch14-prove-move
title: The first rule of a start sequence
trick: **Prove before you move**
meaning: Dampers proved open before fans start; fans proved running before the next step; the coil proved cooling before full speed.
prompt: What must be proved at each step of a FAHU start?
```

**In one breath:** a sequence proves safety and dampers, runs fans low until the coil cools, ramps to duty, controls dew point with a minimum valve, runs the wheel only when it helps, stops on fire, and restarts by one written rule.

## BACnet and the BMS

Most Gulf BMS specifications ask for **[[BACnet|bacnet]]** (the ASHRAE/ISO standard protocol for building automation). The unit's controller exposes its points as BACnet **objects** (analogue input, binary output and so on), each with properties such as present value, units and status.

- **Device profiles** say how much a controller can do. A **B-ASC** (application-specific controller) serves and accepts values. A **B-AAC** (advanced application controller) also handles alarms and its own schedules. A **B-BC** (building controller) adds trending and backup. A spec that wants alarms and schedules in the unit needs at least B-AAC.
- **BTL listing:** BACnet Testing Laboratories check that a product does what its claimed profile requires.
- **Networks:** **BACnet/IP** over Ethernet, or **BACnet MS/TP** over a two-wire RS-485 trunk (slower, fewer devices per trunk). Agree which, and who provides the network.
- **Integration document:** object list, names, units, alarm limits and who owns each set point. Agree it at submittal, not at commissioning.

```ng-explain
id: ch14-explain-bacnet
prompt: In three lines, explain the difference between a B-ASC and a B-AAC controller, and which one a spec needs if the FAHU must raise its own alarms and run its own schedule.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Device profiles B-ASC, B-AAC and B-BC and what each adds: [Chipkin, BACnet device profiles](https://docs.chipkin.com/news/bacnet-device-profiles/).

</details>

**In one breath:** BACnet exposes the unit's points as objects; profiles set what the controller can do (B-ASC, B-AAC, B-BC), BTL listing checks it, the network is IP or MS/TP, and an agreed object list avoids a commissioning fight.

## Site walk

Stand at a FAHU's control panel with the controls technician. Photos stay on your phone.

1. **Read the panel label.** What enclosure rating? Is there a sun shield or a cooling fan?
2. **Find the drives.** EC motors or VFDs? Any choke, reactor or harmonic filter?
3. **Find the off-coil sensor.** Is it a high-humidity type? When was it last checked?
4. **Find the fire alarm terminals.** Which relay do they drive? Does a trip latch, and where is its reset?
5. **Open the BMS screen for this unit.** Does it show command and status separately, and alarm when they disagree?

```ng-explain
id: ch14-explain-walk
prompt: After your walk, write on paper how this unit restarts after a fire alarm, and how the BMS would tell you if it did not.
lines: 3
```

**In one breath:** at a real unit, check the panel's protection, the drives, the humidity sensor, how the fire trip resets, and whether the BMS compares command with status.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, each with an EC fan array (4 fans, N+1), an enthalpy wheel, two stacked chilled-water coils, filters, UV lamps and a fire-alarm stop.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *a unit-mounted control panel with DDC controller, BACnet compatible, all points as per points schedule, VFDs for all fans, harmonic filters*. The traps:

- **"BACnet compatible"** is not a profile. Offer a BTL-listed B-AAC with BACnet/IP, and state it.
- **"VFDs for all fans"** with an EC array: EC motors have their own electronics. Offer them and say so.
- **"Harmonic filters"** without a limit: ask for the target (e.g. IEEE 519 at the connection point) and who does the building study. State each EC drive's harmonic data.
- **Points schedule** lists one fan status; the array has four. Offer per-fan status and an N+1 alarm.
- **Panel on the roof:** offer a sun shield, ventilation and a suitable enclosure rating.

**2 · Submittal.** The sequence submitted says "control supply air temperature at 12 °C". The consultant returns it: control the off-coil **dew point**, with minimum valve, coil-off fan protection, wheel enthalpy logic and the restart rule. The consultant's comment on restart says only "as per fire strategy". The revised sequence is agreed before programming, but the restart line still reads "as per fire strategy".

**3 · Factory.** Witness a panel test: every point forced and seen at the controller; a simulated fire alarm stops the fans; one fan failed by hand raises the N+1 alarm and the others speed up.

**4 · Delivery and storage.** Panels ship fitted to the units, humidity sensors capped. One unit sits two months with its panel door open; the controller fails from dust and condensation. Panels stay shut and sealed until commissioning.

**5 · Installation.** The BMS contractor plans an MS/TP trunk, but the spec asked for BACnet/IP. The integration document is redone. On FAHU-03 the fire alarm interface is landed on the wrong relay. The point-to-point check sees the fans stop on alarm, ticks the line, and moves on.

**6 · Start-up.** On the first humid night, FAHU-02's off-coil humidity sensor reads 99 % and the valve drives fully open, overcooling the wards. The sensor is wet: a mist eliminator is missing upstream. A high-humidity sensor is fitted in a protected position, with an alarm for "RH above 98 % for 30 minutes".

**7 · First summer: the puzzle, solved.** On FAHU-03 the alarm is landed on a relay that **latches**: after a trip it stays open until someone presses a reset in the unit's panel. On the other three it drops out when the fire panel resets. The start-up test only checked that the fans **stopped**, never that they **restarted**. And the BMS showed "enabled" because it showed only its own command. It had no alarm for "commanded on, not running".

The fix: move FAHU-03 to the same relay as the others, write the restart rule in words (automatic after the fire panel resets, as the strategy allows), add a "fire trip latched" point, and add an alarm if any unit commanded on is not proved running five minutes later. The test sheet gains a line: **after every stop test, prove the restart.**

```ng-explain
id: ch14-explain-project
prompt: On paper, write this project's FAHU sequence in five numbered lines: start, normal control (what variable, what limits), wheel, fire stop, restart.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The latching relay is imagined for this project. Whether a FAHU restarts by itself after a fire alarm is set by the fire strategy and the authority, not by the controls contractor.

</details>

**In one breath:** turn "BACnet compatible, VFDs, harmonic filters" into a BTL-listed profile, EC drives with their data and a stated harmonic target; write the sequence around dew point, minimum valve, wheel logic and one restart rule; pair every command with its proof, and test the restart as well as the stop.
