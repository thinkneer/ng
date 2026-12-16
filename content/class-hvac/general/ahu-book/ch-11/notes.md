# Ch 11 · Fans, motors and drives

Everything so far has cost pressure: louvre, dampers, filters, wheel, coil (Ch 5–10). The fan pays for all of it, every hour the unit runs. It is also the part a hospital hears, and loses if it stops. This chapter takes the fan section apart, then shows the physics behind the choices.

:::tip Three big ideas
1. **The fan runs where its curve meets the system's.** Loading filters steepen the system curve; speed control follows the fan laws: one, two, three.
2. **Power is flow × pressure ÷ efficiency.** Every point of efficiency is megawatt-hours a year, and the duty point must state the filter state.
3. **Redundancy needs hardware.** N+1 means design flow with one fan out, and a stopped fan needs a damper, or air runs backwards through it.
:::

:::tip You need from earlier
- Fan pressure, the fan curve and the system curve (Ch 0, *What a fan does*)
- The pressure build-up of the sections (Ch 15, *Checking the fan line by hand*)
- Draw-through and blow-through (Ch 1, *The order of the sections, and why*)
- Non-return dampers and blade types (Ch 6, *Opposed or parallel blades*)
:::

## The puzzle: one fan down, a third of the air gone

First summer at the coastal hospital. Each FAHU has four EC plug fans, offered as N+1: any three should give the full 5.5 m³/s. One hot afternoon a chiller trips, and one fan on FAHU-03 stops on a fault.

The other three speed up to full, as designed. But the supply airflow falls to about two-thirds of design. The wards on that unit get warm and stuffy.

```ng-explain
id: ch11-guess
prompt: Before reading on, write your guess on paper. Three fans were selected to carry the full flow. Where could a third of the air go when the fourth one stops?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a fan array is redundant only if a stopped fan stops being a hole; this chapter shows why.

## The fan section, part by part

<figure class="fig" id="ch11-fan">
<svg viewBox="0 0 360 220" role="img" aria-label="Side section of a plug fan in an AHU: inlet cone, impeller, motor, base frame and anti-vibration mounts" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M60,15 V75 M60,125 V185" stroke-width="2"/>
<path d="M60,75 Q80,80 92,70 M60,125 Q80,120 92,130"/>
<rect x="92" y="40" width="40" height="120" class="u" stroke-width="2"/>
<path d="M96,50 L128,62 M96,70 L128,82 M96,90 L128,102 M96,110 L128,122 M96,130 L128,142" class="u" stroke-width="1"/>
<path d="M132,100 H160"/>
<rect x="160" y="75" width="55" height="50"/>
<path d="M150,160 H235 M170,125 V160 M205,125 V160"/>
<polyline points="160,160 166,165 154,170 166,175 160,180"/>
<polyline points="225,160 231,165 219,170 231,175 225,180"/>
<path d="M40,185 H330" stroke-width="1"/>
<path d="M15,100 H55 M48,95 L55,100 L48,105"/>
<path d="M112,38 V18 M107,25 L112,18 L117,25" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none">
<text x="12" y="92">air in</text>
<text x="5" y="58">inlet cone</text>
<text x="140" y="30">impeller</text>
<text x="70" y="14">air out</text>
<text x="165" y="66">motor</text>
<text x="245" y="205">AV mounts</text>
</g>
</svg>
<figcaption>A plug fan in an AHU's fan section: air enters through the inlet cone in the panel, the open impeller throws it outwards into the section (yellow), the motor drives the impeller directly, and the motor and fan stand on a base frame isolated from the casing floor by anti-vibration (AV) mounts.</figcaption>
</figure>

```ng-figure
id: ch11-fan-parts
title: Label the fan section
svg: ref: notes#ch11-fan
caption: Tap each pin; then say which part sets the fan's efficiency most.
part: 75, 78 | Inlet cone | Guides air smoothly into the impeller eye; the gap to the impeller must be small and even.
part: 112, 120 | Impeller | Backward-curved or aerofoil blades between a back plate and a shroud; steel, aluminium or composite.
part: 195, 112 | Motor | IEC motor on a VFD, or an EC motor; direct drive in a plug fan.
part: 215, 158 | Base frame | Carries fan and motor as one rigid assembly.
part: 160, 172 | Anti-vibration mounts | Springs or rubber that stop vibration reaching the casing and the roof.
```

```ng-draw
id: ch11-draw-fan
title: Draw a plug-fan section
svg: ref: notes#ch11-fan
time: 4
```

- **Impeller:** the blades and the plates that hold them.
  - **Forward-curved:** many short blades curving towards the rotation, in a scroll. Small and cheap, lower efficiency, and its power keeps rising with flow.
  - **Backward-curved:** fewer blades curving away. Higher efficiency, and a power curve that peaks (non-overloading).
  - **Aerofoil:** backward-curved blades with a wing section. The highest efficiency.
- **Housing:** a scroll for housed fans. None for a **[[plug fan]]:** its open impeller blows into the whole section. Plug fans save length, allow outlets in any direction, and can be grouped in arrays.
- **Inlet cone:** guides air into the impeller eye. A large or uneven gap costs efficiency and adds noise.
- **Bearings:** their life is given as **[[L10 life|l10-life]]:** the hours by which 10 % of a large group would have failed.
- **Motor and drive:** a standard induction motor on a [[variable frequency drive|variable-speed-drive]] (VFD), or an **[[EC motor]]** with its electronics built in.
- **Balancing:** the rotating parts are balanced to a [[balance grade]].
- **Anti-vibration mounts:** springs or rubber under the base frame, so vibration does not reach the roof.

```ng-compare
id: ch11-impellers
title: Impeller types in AHUs
cols: Strength | Watch for
row: Forward-curved (housed) | small, cheap, quiet at low pressure | low efficiency; power rises with flow (overloads)
row: Backward-curved (housed) | high efficiency; non-overloading | larger; scroll sets the outlet direction
row: Aerofoil | highest efficiency | cost; blade erosion in dusty air
row: Plug or plenum | compact; any outlet direction; arrays | needs room around it; slightly lower peak efficiency
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

AMCA 204 puts HVAC fans above 3.7 kW in category BV-3 with balance grade G 6.3, and smaller HVAC fans in BV-2 at G 16 ([AMCA 204-20](https://amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-204-20.pdf)). The impeller comparison is the usual textbook picture; a real selection's curves decide.

</details>

**In one breath:** a fan section is an impeller, an inlet cone, a housing or none, bearings rated by L10, a motor and drive, a balance grade and anti-vibration mounts; each is a line on the data sheet.

## Fan curve, system curve and the fan laws

A fan does not decide its own flow. It runs where its **fan curve** (the pressure it can make at each flow) crosses the **[[system curve]]** (the pressure the unit and ducts need at each flow).

:::formula System curve
$\Delta p_{sys} = k\,\dot V^2$

$k$ grows as filters load: the system curve gets steeper and the flow falls unless the fan speeds up.
:::

With speed control, the fan follows the **fan laws** between speeds $n_1$ and $n_2$:

:::formula Fan laws
$\dfrac{\dot V_2}{\dot V_1} = \dfrac{n_2}{n_1}$

$\dfrac{\Delta p_2}{\Delta p_1} = \left(\dfrac{n_2}{n_1}\right)^2$

$\dfrac{P_2}{P_1} = \left(\dfrac{n_2}{n_1}\right)^3$
:::

The cube law is why speed control saves so much. At 80 % speed, power is only about half ($0.8^3 \approx 0.51$). It holds only along a system curve through zero. A system that must hold a fixed pressure saves less.

```ng-numerical
id: ch11-num-laws
title: Fan laws: power at a new speed
question: A fan takes {{P1}} kW at {{n1}} rpm. Find its power at {{n2}} rpm on the same system.
var: P1 | 3 | 15 | 0.5
var: n1 | 1200 | 1800 | 50
var: n2 | 700 | 1150 | 50
answer: P1*(n2/n1)^3
unit: kW
dp: 2
tol: 2
step: $\dfrac{n_2}{n_1} = {{n2/n1:3}}$
step: $P_2 = {{P1}} \times {{n2/n1:3}}^3 =$ **{{P1*(n2/n1)^3:2}} kW**
```

```ng-mnemonic
id: ch11-one-two-three
title: The fan laws in one line
trick: **One, two, three**
meaning: Flow goes with speed to the power 1, pressure to the power 2, power to the power 3.
prompt: How do flow, pressure and power change with fan speed?
```

**In one breath:** the fan runs where its curve meets the system curve, which steepens as filters load; with speed control, flow, pressure and power follow speed to the powers one, two and three.

## Fan power and efficiency rules

The air power is flow times pressure. The electrical power divides that by the efficiencies of fan, motor and drive:

:::formula Electrical power of a fan
$P_e = \dfrac{\dot V\,\Delta p_t}{\eta_{fan}\,\eta_{motor}\,\eta_{drive}}$

$\dot V$ in m³/s, $\Delta p_t$ in Pa, $P_e$ in W. The **[[specific fan power]]** is $P_e/\dot V$, in kW per m³/s.
:::

For the project FAHU, about 1000 Pa at 60 % overall: $5.5 \times 1000 / 0.6 \approx 9.2$ kW. That is a [[specific fan power]] of about 1.7 kW per m³/s, and about 73 MWh a year per unit at 8 000 hours. Each 5 points of efficiency is worth several MWh a year.

Three sets of rules appear in Gulf specifications:

- **Motor efficiency classes** (IEC 60034-30-1): IE1 to IE4, and later IE5. They cover motors run straight off the mains; EC motors are rated another way.
- **Fan efficiency grades** (EU Regulation 327/2011, often written "ErP compliant"): a minimum efficiency grade by fan type and size. It is European; a project applies it only if the specification says so.
- **Specific fan power** limits from energy codes and green building rules: check the project's code and edition.

```ng-numerical
id: ch11-num-power
title: Electrical power and SFP
question: A FAHU fan moves {{V}} m³/s against {{dp}} Pa with an overall efficiency of {{eta}} %. Find the electrical power.
var: V | 2.0 | 8.0 | 0.5
var: dp | 600 | 1400 | 50
var: eta | 45 | 70 | 1
answer: V*dp/(eta/100)/1000
unit: kW
dp: 2
tol: 2
step: $P_e = \dfrac{ {{V}} \times {{dp}} }{ {{eta/100:2}} } =$ **{{V*dp/(eta/100)/1000:2}} kW**
step: SFP $= {{V*dp/(eta/100)/1000:2}}/{{V}} = {{dp/(eta/100)/1000:2}}$ kW per m³/s
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

IE values for 4-pole 50 Hz motors: 7.5 kW 88.7 % (IE2), 90.4 % (IE3), 92.6 % (IE4); 15 kW 90.6, 92.1, 93.9 % ([ABB technical note, IEC 60034-30-1](https://library.e.abb.com/public/db64d153e3c346938e18916e66fb1d0d/9AKK107319%20EN%2005-2018_20848_ABB_Technical_note_IEC_60034_30_1.pdf)). For backward-curved centrifugal fans above 5 kW the 2015 tier of 327/2011 is grade N 61 housed, N 62 unhoused ([Swedish Energy Agency review of 327/2011](https://www.energimyndigheten.se/4a98d4/globalassets/energieffektivisering_/jag-ar-saljare-eller-tillverkare/dokument/produkter-med-krav/industriflaktar/20150430_explanatory_fan_review_en_327-2011.pdf)). Our sums: $5.5 \times 1000 / 0.6 \approx 9\,170$ W; × 8 000 h ≈ 73 MWh.

</details>

**In one breath:** fan electrical power is flow times pressure over the efficiencies of fan, motor and drive; specs set limits through motor IE classes, fan grades and specific fan power, and each point of efficiency is MWh a year.

## Motors, drives and the Gulf heat

- **Induction motor on a VFD:** standard, replaceable anywhere. The VFD adds losses and [[harmonics]] (Ch 14), and needs a cool, clean place.
- **EC motor:** permanent magnets in the rotor and the drive electronics built in. Efficient at part speed, one compact unit per fan, natural for arrays. **The electronics have an ambient limit.**

Where does the motor sit? In a **draw-through** FAHU the fan is after the coil, so the motor breathes air at about 12–14 °C. The danger hours are when the coil is **not** cooling: start-up on a 46 °C afternoon before chilled water arrives, or a chiller trip. Then the fan section fills with outdoor-temperature air.

Standard motor ratings assume an ambient up to 40 °C. Above it, the maker's derating applies. So ask for the maximum ambient of the motor or EC electronics, and what the unit does when the coil is off on a design day.

Other items on a Gulf motor data sheet: insulation class, IP rating for a wet section, bearings and their L10, thermistors, and protection against bearing currents on larger VFD-fed motors.

:::formula Bearing life L10 (ball bearings)
$L_{10} = \left(\dfrac{C}{P}\right)^3 \dfrac{10^6}{60\,n}$ hours

$C$ = dynamic load rating, $P$ = equivalent load (same units), $n$ = rpm. Roller bearings use the exponent 10/3.
:::

```ng-explain
id: ch11-explain-heat
prompt: In three lines, explain why a draw-through FAHU's fan motor rarely sees 46 °C air in normal running, and name two situations in which it does.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

One EC maker's guide lists maximum ambients of 40, 45, 50, 55 or 60 °C depending on the model ([ebm-papst, EC plug fans in AHUs](https://ebmpapst.com/content/dam/ebm-papst/loc/apac/australia/brochures/ebm-papst_EC_Plug_Fans_in_AHU_Applications_Best_Practice_Guide_2018-01_r1.pdf)). The 40 °C basis for standard motor ratings is IEC 60034-1.

</details>

**In one breath:** choose a motor on a VFD or an EC motor, then check its ambient limit against the hours the coil is off, and read insulation, IP rating, bearings and bearing-current protection off the data sheet.

## Sound by octave band

A fan makes a tone at its **[[blade-pass frequency]]** and broadband noise from turbulence. Makers give the **[[sound power level]]** in eight [[octave bands|octave-band]], 63 to 8000 Hz, for three paths:

- **inlet;**
- **outlet,** into the duct (the silencer of Ch 12 must treat it);
- **casing breakout,** through the panels to the roof.

A single dB(A) figure hides the low bands, where rooftop noise travels and silencers are weakest.

:::formula Blade-pass frequency
$f_{bp} = \dfrac{z\,n}{60}$

$z$ = number of blades, $n$ = rpm. A 7-blade impeller at 1450 rpm: about 169 Hz (the 125 Hz octave band).
:::

:::formula Adding identical sources
$L_{w,N} = L_{w,1} + 10\log_{10} N$

Four identical fans: +6 dB; two: +3 dB.
:::

Four smaller fans make about 6 dB more than one of them. But each small fan is quieter in the low bands than one big fan doing the whole job, and their tones sit higher, where silencers work better. Whether an array is quieter overall depends on the selection: compare octave-band data, not claims.

```ng-fill
id: ch11-fill-sound
title: Fan sound: what each item tells you
cols: Item | Tells you
row: Outlet $L_w$ by octave band | [[what the duct silencer must remove]]
row: Casing breakout $L_w$ | [[noise through the panels to the roof]]
row: Blade-pass frequency | [[the band where the fan's tone sits]]
```

**In one breath:** fan sound is a blade-pass tone plus broadband noise, given as sound power in eight bands for inlet, outlet and casing; identical sources add 10 log N, and arrays are judged by their band data.

## Fan arrays and redundancy

A **[[fan array]]** is several plug fans side by side, each with its own motor. A hospital FAHU that stops leaves the wards without fresh air. With an array, one fan can fail and the rest carry on.

**N+1** means design flow with one fan out. Three things make it real:

- **every fan selected for one-fan-out duty,** at the final filter pressure;
- **a non-return damper or blanking device on each fan,** so a stopped fan does not let air run backwards through it;
- **room around each impeller,** so the fans do not starve each other.

Why the damper? The fans blow into a shared discharge plenum at a higher pressure than their shared suction side. A stopped fan's open cone joins the two. Air takes that short way back, round and round, instead of going to the wards.

With N+1, every fan normally runs below its best duty and speeds up when one stops. The selection must show both points.

```ng-numerical
id: ch11-num-array
title: Flow per fan with one out
question: An array of {{N}} fans must deliver {{V}} m³/s. Find the flow per fan with all running and with one out.
var: N | 3 | 8 | 1
var: V | 3.0 | 9.0 | 0.5
answer: V/(N-1)
unit: m³/s (one out)
dp: 2
tol: 2
step: All running: ${{V}}/{{N}} = {{V/N:2}}$ m³/s per fan
step: One out: ${{V}}/{{N-1}} =$ **{{V/(N-1):2}} m³/s per fan**
```

```ng-mnemonic
id: ch11-count-one-out
title: How to check an N+1 array
trick: **Count the fans with one out**
meaning: Select every fan for the design flow divided by one fewer fan, at the final filter pressure.
prompt: How do you size each fan in an N+1 array?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

NIH's design guidance asks for N+1 arrays in labs and critical facilities, an isolation damper on each fan so a stopped fan does not spin backwards, a drive per motor, and usually no more than eight fans ([NIH technical bulletin on fan arrays, 2023](https://orf.od.nih.gov/TechnicalResources/Documents/Technical%20Bulletins/23TB/Fan%20Arrays%20-%20June%202023%20Technical%20Bulletin%20_508.pdf)). One EC maker recommends at least half an impeller diameter from the walls, about one diameter between impellers and half a diameter of inlet clearance ([ebm-papst guide](https://ebmpapst.com/content/dam/ebm-papst/loc/apac/australia/brochures/ebm-papst_EC_Plug_Fans_in_AHU_Applications_Best_Practice_Guide_2018-01_r1.pdf)).

</details>

**In one breath:** N+1 means design flow with one fan out, which needs every fan selected for that duty, a damper per fan so a stopped one is not a hole, and room around each impeller.

## Site walk

Stand beside an AHU's fan section. Photos stay on your phone.

1. **Count the fans.** One housed fan, or an array of plug fans?
2. **Read a motor label:** power, speed, IE class or EC, maximum ambient.
3. **Look behind each fan** in an array. Is there a non-return damper or a blanking plate?
4. **Find the anti-vibration mounts.** Are any transit locks (often painted red) still fitted?
5. **Listen and feel.** A hum in the structure? Vibration on the casing?

```ng-explain
id: ch11-explain-walk
prompt: After your walk, write on paper the fan type, how many fans, whether each can be isolated if it stops, and any vibration you felt.
lines: 3
```

**In one breath:** at a real fan section, count the fans, read the motor, look for a damper per fan, check the mounts and feel for vibration.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, draw-through, total pressure about 1000 Pa with half-loaded filters (about 1100 Pa at final filters).

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *backward-curved plug fans, IE4 motors on VFDs, fan array with redundancy, fans ErP 2015 compliant, sound data to be submitted*. Four traps:

- **IE4 and EC motors:** the IE class does not apply to an EC motor as written. Offer the EC fan's overall efficiency at duty, and ask the consultant to accept it.
- **"Redundancy" undefined:** offer N+1 (four fans; any three give 5.5 m³/s at final filter pressure), with a damper per fan.
- **Sound data:** offer octave-band sound power for inlet, outlet and casing, not dB(A).
- **Duty point:** select for flow at final filter pressure; show energy at average pressure.

**2 · Submittal.** The first selection shows four fans at 1.375 m³/s each, at 1000 Pa. Returned: no one-fan-out point, no motor ambient. The re-submittal adds three fans at 1.83 m³/s each against 1100 Pa, a non-return damper per fan, and the EC electronics' 50 °C limit.

**3 · Factory.** Witness a run test: flow and power at duty, vibration within limits, and one fan switched off to show the other three reach design flow. To save cost and length, the dampers are swapped for **blanking plates kept on site,** to be fitted by hand if a fan fails. The change is accepted on a site memo.

**4 · Delivery and storage.** The anti-vibration mounts' transit locks are painted red and listed on the start-up sheet.

**5 · Installation.** Fans, mounts and flexible connections are fitted; the transit locks removed and ticked off.

**6 · Start-up.** One EC fan trips on over-temperature on a 46 °C afternoon: chilled water is not yet on. The start-up sequence keeps the fans at low speed until the coil is cooling (Ch 14).

**7 · First summer: the puzzle, solved.** The chiller trip let the fan section fill with hot air, and one fan's electronics tripped, as at start-up. The other three sped up, as designed. But nobody fitted the blanking plate: it was in a store, and the trip came on a Friday afternoon.

So the stopped fan's open cone joined the discharge plenum to the suction side. Air from the plenum ran back through it, and the three working fans spent much of their effort moving that loop. The wards lost about a third of their air.

The fix: fit the non-return dampers the submittal promised, interlocked so a stopped fan's damper closes by itself. And add the over-temperature trip to the chiller-trip sequence, so the fans slow down before they overheat.

```ng-explain
id: ch11-explain-project
prompt: On paper, write the compliance line for this project's fan clause: array and redundancy, duty points with filter state, motor or EC efficiency basis, maximum ambient, and the sound data you will submit.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

"About a third" is imagined for this project: the real loss depends on the plenum pressure and the stopped fan's open area. That backflow through a stopped fan short-circuits an array is the reason NIH asks for an isolation damper on each fan (above).

</details>

**In one breath:** define redundancy as N+1 at final filter pressure with a damper per fan, give the EC efficiency basis, submit sound for three paths, state the motor ambient and plan for coil-off hours; a value-engineered damper is a hole waiting for the first fault.
