# Ch 14 · Electrical, controls and BMS points

Every component in Ch 2–13 is now in the casing. What turns them into a working FAHU is the wiring and the logic: power to the fans, the drives and their effect on the building's supply, the sensors that tell the controller what the air is doing, the sequence that starts, runs, protects and stops the unit, and the link that shows all of it to the building management system (BMS). Most FAHU complaints in their first year are not broken parts but control: a valve that hunts, a wheel that runs when it should not, a unit that does not restart after a fire alarm. This chapter covers the power side, sensors and their accuracy, a FAHU points list, the sequences, and BACnet integration.

:::tip You need from earlier
- Fans on VFDs or EC motors, and the coil-off danger hours (Ch 11 of this book)
- Wheel speed control and when to stop the wheel (Ch 8 of this book)
- Water velocity at part load and minimum valve opening (Ch 9 of this book)
- Fire alarm stop and restart (Ch 13 of this book)
:::

## Power to the unit

A rooftop FAHU takes power at one point and shares it between the fans, the wheel drive, the controls, lights and any UV lamps or heaters.

- **Where the switchgear lives:** a **unit-mounted control panel** (factory-wired and tested, delivered as one product) or a **motor control centre** (MCC) in a plant room with cables to the unit. Unit-mounted saves site wiring and tests everything in the factory; it puts electronics on a hot roof, so its enclosure, cooling and sun shield matter.
- **Starting:** large motors started direct on line draw several times their running current. DEWA's regulations (2017 edition) list current-limiting starting equipment such as adjustable speed drives and approve larger motors case by case ([DEWA Regulations for Electrical Installations, 2017](https://dewa.gov.ae/-/media/DEWA_Regulations_for_Electrical_Installations_2017_Edition.ashx)). VFDs and EC motors start softly by nature.
- **Power factor:** the same regulations ask for an installation power factor between 0.9 lagging and unity, with 0.95 lagging recommended.
- **Outdoor enclosures:** they ask for weather-protected IP55 outdoor switches and socket outlets; the unit's isolators and panels on a roof need at least the same thought.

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

**[[Harmonics|harmonics]].** A VFD or EC motor's rectifier draws current in pulses, not a smooth sine wave. These harmonic currents heat transformers and cables and distort the building's voltage. DEWA's regulations name VSDs and VFDs as harmonic sources and hold the consumer to European and UK power-quality standards, with the cost of excess on the consumer. Many specifications also quote **IEEE 519-2022**: at the point where the building connects to the utility, the current's total demand distortion (TDD) is limited by how stiff the supply is, from 5 % where the short-circuit current is less than 20 times the load current up to 20 % for very stiff supplies, and voltage distortion at 1 kV or less to 8 % ([summary of IEEE 519-2022 tables](https://powerquality.blog/2023/06/01/power-quality-ieee-519-2022/)). For an AHU maker the practical questions are: does each drive have a DC choke or line reactor, does the spec ask for low-harmonic drives or filters, and who does the building-level harmonic study.

:::formula Total demand distortion
$\text{TDD} = \dfrac{I_{h,rms}}{I_L}$

$I_{h,rms}$ = rms of all harmonic currents; $I_L$ = maximum demand load current at the connection point.
:::

**In one breath:** a FAHU's power comes through a unit-mounted panel or an MCC; check starting method, power factor, enclosure rating on the roof, and the harmonics its drives add against the limits the spec and the utility apply.

## Sensors and what their accuracy means

The controller only knows what its sensors tell it. In a FAHU the key ones are:

| Sensor | Where | Used for |
|---|---|---|
| Temperature and humidity | outdoor, off-coil, exhaust | coil control, wheel logic, dew point |
| Differential pressure | across each filter bank, the wheel, the coil | dirty-filter alarms, fault finding |
| Airflow measuring station or fan inlet ring | intake or fan | constant outdoor airflow |
| Duct static pressure | supply duct | fan speed where the duct is variable |
| Smoke detector | supply (and return or exhaust) duct | fire stop (Ch 13) |
| Valve position feedback | chilled-water valve | hunting, minimum opening |

A FAHU's real job is **dry** air: room fan-coils do most of the sensible cooling, and the FAHU removes the outdoor air's moisture. So the best controlled variable is often the **off-coil [[dew point]]**, worked out from temperature and humidity, rather than the dry-bulb temperature alone. Humidity sensors are less accurate than temperature sensors, and near saturation small errors matter:

:::formula Dew point from temperature and RH (Magnus)
$\gamma = \ln(\text{RH}) + \dfrac{17.625\,T}{243.04 + T}$

$T_{dp} = \dfrac{243.04\,\gamma}{17.625 - \gamma}$

$T$ in °C, RH as a fraction.
:::

At 12 °C, a reading of 95 % RH gives a dew point of about 11.2 °C; if the sensor is 2 % out either way, the true dew point is anywhere from about 10.9 to 11.5 °C. That ±0.3 K is acceptable; a sensor that has drifted by 5 % after a year in wet air is not. Wet off-coil air is hard on humidity sensors: ask for sensors made for high humidity, and a calibration check in the maintenance plan.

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

A **[[points list]]** is the contract between the AHU maker, the controls contractor and the BMS: every signal, its type and what it does. Types: **AI** (analogue in, a measurement), **AO** (analogue out, a modulating command), **DI** (digital in, a status or alarm), **DO** (digital out, an on/off command).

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
| Drain-pan float switch | DI | overflow alarm (Ch 10) |

```ng-fill
id: ch14-fill-points
title: Point types
cols: Point | Type
row: Chilled-water valve command | [[AO]]
row: Fan run status | [[DI]]
row: Off-coil humidity | [[AI]]
row: Damper open command | [[DO]]
```

**In one breath:** a points list fixes every signal by type (AI, AO, DI, DO) and purpose; for a FAHU it covers air states, filter pressures, airflow, valve, fan and wheel commands, proofs, fire inputs and a pan overflow switch.

## Sequences of operation

A **[[sequence of operation]]** is the logic written out in words, before anyone codes it. For the project FAHU:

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

During **normal running**, the valve controls the off-coil dew point, with a **minimum valve position** or flow so the coil's water never goes laminar (Ch 9); the fans hold the airflow as filters load; filter pressure drops raise alarms at the change point; a fan failure in an N+1 array raises an alarm while the others speed up (Ch 11). On a **fire alarm** or duct smoke signal, the fans stop and the dampers close (Ch 13). After **power returns** or the alarm clears, the unit restarts through the same sequence, automatically or after a manual reset, as the fire strategy says, and that choice is written down.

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

**In one breath:** a sequence starts by proving safety and dampers, runs fans low until the coil cools, ramps to duty, then controls dew point with a minimum valve, holds airflow, runs the wheel only when it helps, stops on fire, and restarts as the fire strategy says.

## BACnet and the BMS

Most Gulf BMS specifications ask for **[[BACnet|bacnet]]** (the ASHRAE/ISO standard protocol for building automation). The unit's controller exposes its points as BACnet **objects** (analogue input, binary output, and so on), each with properties such as present value, units and status.

- **Device profiles** say how much a controller can do: a **B-ASC** (application-specific controller) serves and accepts values; a **B-AAC** (advanced application controller) also handles alarms and its own schedules; a **B-BC** (building controller) adds trending and backup ([Chipkin, BACnet device profiles](https://docs.chipkin.com/news/bacnet-device-profiles/)). A spec that asks for alarms and schedules in the unit needs at least B-AAC.
- **BTL listing:** BACnet Testing Laboratories check that a product does what its claimed profile requires; specs often ask for a BTL-listed controller.
- **Networks:** **BACnet/IP** over Ethernet, or **BACnet MS/TP** over a two-wire RS-485 trunk (slower, limited devices per trunk). Agree which, and who provides the network.
- **Integration document:** object list, names, units, alarm limits and who owns each set point. Agree it at submittal, not at commissioning.

```ng-explain
id: ch14-explain-bacnet
prompt: In three lines, explain the difference between a B-ASC and a B-AAC controller, and which one a spec needs if the FAHU must raise its own alarms and run its own schedule.
lines: 3
```

**In one breath:** BACnet exposes the unit's points as objects; device profiles set what the controller can do (B-ASC, B-AAC, B-BC), BTL listing checks it, the network is IP or MS/TP, and an agreed object list avoids a commissioning fight.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, each with an EC fan array (4 fans, N+1), an enthalpy wheel, two stacked chilled-water coils, filters, UV lamps, and a fire-alarm stop.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *a unit-mounted control panel with DDC controller, BACnet compatible, all points as per points schedule, VFDs for all fans, harmonic filters*. The traps:

- **"BACnet compatible"** is not a profile. Offer a BTL-listed B-AAC with BACnet/IP, and state it.
- **"VFDs for all fans"** with an EC array: EC motors have their own electronics; offer them and say so.
- **"Harmonic filters"** without a limit: ask for the target (e.g. IEEE 519 at the connection point) and who does the building study; state each EC drive's own harmonic data.
- **Points schedule** lists one fan status; the array has four. Offer per-fan status and an N+1 alarm.
- **Panel on the roof:** offer a sun shield, ventilation or cooling, and an enclosure rating suited to the site.

**2 · Submittal.** The sequence submitted says "control supply air temperature at 12 °C". The consultant returns it: control the off-coil **dew point**, with minimum valve position, coil-off fan protection, wheel enthalpy logic and the restart rule. The revised sequence is written in words and agreed before programming.

**3 · Factory.** Witness a panel test: every point forced and seen at the controller; a simulated fire alarm stops the fans; one fan failed by hand raises the N+1 alarm and the others speed up.

**4 · Delivery and storage.** Panels shipped fitted to the units; humidity sensors capped. One unit sits two months on site with the panel door open; the controller fails from dust and condensation. Panels stay closed and sealed until commissioning.

**5 · Installation.** The BMS contractor's MS/TP trunk is planned, but the spec asked for BACnet/IP. The integration document is redone. The fire alarm interface is wired to the wrong relay on one unit: found in the point-to-point check.

**6 · Start-up.** On the first humid night, the off-coil humidity sensor on FAHU-02 reads 99 % and the controller drives the valve fully open, overcooling the wards. The sensor is wet: a mist eliminator was missing upstream. A sensor for high humidity is fitted in a protected position, and an alarm added for "RH above 98 % for 30 minutes".

**7 · First summer.** After a planned fire-alarm test one FAHU did not restart (Ch 13). The restart after alarm is made automatic for these units, as the fire strategy allows, with a BMS alarm if any unit is still off five minutes after the reset.

```ng-explain
id: ch14-explain-project
prompt: On paper, write this project's FAHU sequence in five numbered lines: start, normal control (what variable, what limits), wheel, fire stop, restart.
lines: 5
```

**In one breath:** turn "BACnet compatible, VFDs, harmonic filters" into a BTL-listed profile, EC drives with their data and a stated harmonic target, write the sequence around dew point, minimum valve, coil-off protection, wheel logic and restart, and prove every point before start-up.
