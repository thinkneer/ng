# Ch 11 · Fans, motors and drives

Everything so far has cost pressure: the louvre, dampers, filters, wheel, coil and pan (Ch 5–10). The fan pays for all of it, every hour the unit runs, and it is the part a hospital hears, feels and loses if it stops. This chapter takes the fan section apart: impeller, inlet cone and housing, shaft and bearings, motor and drive, balancing and anti-vibration mounts, and the sound it makes by octave band. Then it shows the physics behind the choices: fan and system curves, the fan laws, fan power and efficiency rules, and why Gulf FAHUs increasingly use arrays of plug fans.

:::tip You need from earlier
- Pressure drops of each section, clean and dirty (Ch 5–10 of this book)
- Fan power, $P = \dot V\,\Delta p / \eta$ (HVAC Mastery Ch 3)
- Draw-through and blow-through layouts (Ch 1 of this book)
- Decibels: adding sources on a log scale (HVAC Mastery Ch 2)
:::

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

- **Impeller:** the blades and the plates that hold them. **Forward-curved** (many short blades curving towards the rotation, in a scroll housing): small and cheap, low pressure, lower efficiency, and its power keeps rising with flow. **Backward-curved** (fewer blades curving away): higher efficiency and a power curve that peaks (non-overloading). **Aerofoil** blades are backward-curved blades with a wing section: the highest efficiency. Materials: painted or galvanised steel, aluminium, or composite (light, corrosion-free; check its temperature and fire limits).
- **Housing:** a scroll (volute) for housed fans; none for a **plug** (plenum) fan, whose open impeller discharges into the whole section ([[plug fan]]). Plug fans give up a little peak efficiency against the best housed fans but save length, allow outlets in any direction, and can be grouped in arrays.
- **Inlet cone:** shapes the flow into the impeller eye; a large or uneven gap between cone and impeller costs efficiency and adds noise.
- **Shaft and bearings:** on belt or coupled fans, the bearings carry belt pull and rotor weight. Their life is given as **[[L10 life|l10-life]]**: the hours at which 10 % of a large group of such bearings would have failed.
- **Motor and drive:** a standard IEC induction motor on a [[variable frequency drive|variable-speed-drive]] (VFD), direct or belt-driven, or an **[[EC motor]]** (electronically commutated) with its electronics built in.
- **Balancing:** the rotating parts are balanced to a [[balance grade]]; AMCA 204 puts HVAC fans above 3.7 kW in its category BV-3, with balance grade G 6.3, and smaller HVAC fans in BV-2 at G 16 ([AMCA 204-20](https://amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-204-20.pdf)).
- **Anti-vibration mounts and flexible connection:** springs or rubber under the base frame, and a flexible connection (or an isolated inlet panel) between fan and casing, so vibration does not reach the roof.

```ng-compare
id: ch11-impellers
title: Impeller types in AHUs
cols: Strength | Watch for
row: Forward-curved (housed) | small, cheap, quiet at low pressure | low efficiency; power rises with flow (overloads)
row: Backward-curved (housed) | high efficiency; non-overloading | larger; scroll sets the outlet direction
row: Aerofoil | highest efficiency | cost; blade erosion in dusty air
row: Plug or plenum | compact; any outlet direction; arrays | needs room around it; slightly lower peak efficiency
```

**In one breath:** a fan section is an impeller (forward-curved, backward-curved, aerofoil, or open plug), an inlet cone, a housing or none, shaft and bearings rated by L10, a motor and drive, a balance grade, and anti-vibration mounts; each is a line on the data sheet.

## Fan curve, system curve and the fan laws

A fan does not decide its own flow. It runs where its **fan curve** (pressure it can make at each flow, at a given speed) crosses the **[[system curve]]** (pressure the unit and ducts need at each flow). For turbulent flow the system pressure rises with the square of the flow:

:::formula System curve
$\Delta p_{sys} = k\,\dot V^2$

$k$ grows as filters load: the system curve gets steeper and the flow falls unless the fan speeds up.
:::

On a VFD or EC motor the fan follows the **fan laws** between speeds $n_1$ and $n_2$ (same fan, same air density):

:::formula Fan laws
$\dfrac{\dot V_2}{\dot V_1} = \dfrac{n_2}{n_1}$

$\dfrac{\Delta p_2}{\Delta p_1} = \left(\dfrac{n_2}{n_1}\right)^2$

$\dfrac{P_2}{P_1} = \left(\dfrac{n_2}{n_1}\right)^3$
:::

The [[fan laws|affinity-laws]]' cube law is why speed control saves so much: 80 % speed needs only about half the power ($0.8^3 \approx 0.51$). It holds only along a system curve that passes through zero; a system with a fixed pressure to hold (a duct static set point) saves less.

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

The air power is flow times total pressure; the electrical power is that divided by the efficiency of the fan, motor and drive together:

:::formula Electrical power of a fan
$P_e = \dfrac{\dot V\,\Delta p_t}{\eta_{fan}\,\eta_{motor}\,\eta_{drive}}$

$\dot V$ in m³/s, $\Delta p_t$ in Pa, $P_e$ in W. The **[[specific fan power]]** is $P_e/\dot V$, in kW per m³/s.
:::

For the project FAHU, with about 1000 Pa total (internal sections with half-loaded filters plus the external ducts) and 60 % overall: $5.5 \times 1000 / 0.6 \approx 9.2$ kW, a specific fan power of about 1.7 kW per m³/s. Over 8 000 hours a year that is about 73 MWh per unit. Each 5 points of efficiency is worth several MWh a year.

Three sets of rules appear in Gulf specifications:

- **Motor efficiency classes** (IEC 60034-30-1): IE1 to IE4, with IE5 added in later editions. For a 4-pole 50 Hz motor, ABB's note on the standard gives 7.5 kW as 88.7 % (IE2), 90.4 % (IE3) and 92.6 % (IE4); 15 kW as 90.6, 92.1 and 93.9 % ([ABB technical note, IEC 60034-30-1](https://library.e.abb.com/public/db64d153e3c346938e18916e66fb1d0d/9AKK107319%20EN%2005-2018_20848_ABB_Technical_note_IEC_60034_30_1.pdf)). The standard covers motors for direct-on-line running; EC motors and motors made only for drives are rated by other parts of IEC 60034.
- **Fan efficiency** (EU Regulation 327/2011, copied into many Gulf specs as "ErP compliant"): minimum efficiency grades for fans from 125 W to 500 kW input; for backward-curved centrifugal fans above 5 kW the 2015 tier is N 61 with a housing and N 62 without ([Swedish Energy Agency review of 327/2011](https://www.energimyndigheten.se/4a98d4/globalassets/energieffektivisering_/jag-ar-saljare-eller-tillverkare/dokument/produkter-med-krav/industriflaktar/20150430_explanatory_fan_review_en_327-2011.pdf)). Whether a project must meet it is the specification's decision: the regulation is European.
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

**In one breath:** fan electrical power is flow times total pressure over the product of fan, motor and drive efficiencies; specs set limits through motor IE classes, fan efficiency grades (EU 327/2011) and specific fan power, and each point of efficiency is MWh a year.

## Motors, drives and the Gulf heat

**IEC motor on a VFD:** standard, replaceable anywhere, wide range of sizes. The VFD adds losses and [[harmonics]] (Ch 14) and needs a cool, clean place. **EC motor:** the rotor carries permanent magnets and the drive electronics are built into the motor; high efficiency at part speed, one compact unit per fan, natural for arrays. The electronics have an ambient limit: one maker's best-practice guide lists maximum ambients of 40, 45, 50, 55 or 60 °C depending on the model ([ebm-papst, EC plug fans in AHUs](https://ebmpapst.com/content/dam/ebm-papst/loc/apac/australia/brochures/ebm-papst_EC_Plug_Fans_in_AHU_Applications_Best_Practice_Guide_2018-01_r1.pdf)).

Where is the motor? In a **draw-through** FAHU the fan sits after the coil, so the motor breathes air at about 12–14 °C: comfortable. The danger hours are when the coil is not cooling: start-up on a 46 °C afternoon before chilled water arrives, a chiller trip, or a **blow-through** unit where the fan sits before the coil in outdoor air. Standard motor ratings assume an ambient up to 40 °C (IEC 60034-1); above it, the maker's derating curve applies. So ask: the maximum ambient of the motor or EC electronics, and what the unit does when the coil is off on a design day.

Other motor items on a Gulf data sheet: insulation class and temperature rise, enclosure (IP rating) for a wet section, bearings and their L10, thermistors, and for VFD-fed motors insulated bearings or shaft grounding against bearing currents on larger frames.

:::formula Bearing life L10 (ball bearings)
$L_{10} = \left(\dfrac{C}{P}\right)^3 \dfrac{10^6}{60\,n}$ hours

$C$ = dynamic load rating, $P$ = equivalent load (same units), $n$ = rpm. Roller bearings use the exponent 10/3.
:::

```ng-explain
id: ch11-explain-heat
prompt: In three lines, explain why a draw-through FAHU's fan motor rarely sees 46 °C air in normal running, and name two situations in which it does.
lines: 3
```

**In one breath:** choose an IEC motor on a VFD or an EC motor, then check the ambient limit against the hours the coil is off and against blow-through layouts, and read insulation, IP rating, bearings (L10) and bearing-current protection off the data sheet.

## Sound by octave band

A fan makes sound at its **[[blade-pass frequency]]** (blades × revolutions per second) and as broadband noise from turbulence. Makers give the **[[sound power level]]** $L_w$ (dB re 1 pW) in eight [[octave bands|octave-band]], 63 to 8000 Hz, for three paths: the **inlet**, the **outlet** (into the duct, which the silencer of Ch 12 must treat), and **casing breakout** (through the panels to the roof). A single dB(A) figure hides the low bands, where rooftop noise travels and silencers are weakest.

:::formula Blade-pass frequency
$f_{bp} = \dfrac{z\,n}{60}$

$z$ = number of blades, $n$ = rpm. A 7-blade impeller at 1450 rpm: about 169 Hz (the 125 Hz octave band).
:::

:::formula Adding identical sources
$L_{w,N} = L_{w,1} + 10\log_{10} N$

Four identical fans: +6 dB; two: +3 dB.
:::

An array of four smaller fans at higher speed makes about 6 dB more than one of them, but each small fan is quieter in the low bands than one large fan doing the whole job, and their blade-pass tones sit higher, where silencers work better. Whether an array is quieter overall is a property of the selection: compare octave-band data, not claims.

```ng-fill
id: ch11-fill-sound
title: Fan sound: what each item tells you
cols: Item | Tells you
row: Outlet $L_w$ by octave band | [[what the duct silencer must remove]]
row: Casing breakout $L_w$ | [[noise through the panels to the roof]]
row: Blade-pass frequency | [[the band where the fan's tone sits]]
```

**In one breath:** fan sound comes as a blade-pass tone and broadband noise, given as sound power in eight octave bands for inlet, outlet and casing; identical sources add 10 log N, and arrays must be judged by their octave-band data.

## Fan arrays and redundancy

A **[[fan array]]** (fan wall) is several plug fans side by side, each with its own motor. A hospital FAHU that stops sends untreated air (or none) to the wards; with an array, one fan can fail and the rest carry on. **N+1** means the array still delivers the design flow with one fan out: NIH's design manual requires it for labs and critical facilities, and also asks for an isolation damper on each fan so a stopped fan does not spin backwards, its own VFD per motor, and arrays of usually no more than eight fans ([NIH technical bulletin on fan arrays, 2023](https://orf.od.nih.gov/TechnicalResources/Documents/Technical%20Bulletins/23TB/Fan%20Arrays%20-%20June%202023%20Technical%20Bulletin%20_508.pdf)). One EC fan maker recommends at least half an impeller diameter from the casing walls, about one diameter between impellers, and half a diameter of inlet clearance ([ebm-papst guide](https://ebmpapst.com/content/dam/ebm-papst/loc/apac/australia/brochures/ebm-papst_EC_Plug_Fans_in_AHU_Applications_Best_Practice_Guide_2018-01_r1.pdf)).

With N+1, every fan normally runs below its best duty and speeds up when one stops. The selection must show both points: all fans running, and one out.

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

**In one breath:** a fan array gives redundancy: N+1 means design flow with one fan out, which needs a damper per fan, a drive per motor, spacing around each impeller, and a selection shown at both duty points.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, draw-through, fan section after the coil, total pressure about 1000 Pa with half-loaded filters (about 1100 Pa at final filter pressure).

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *backward-curved plug fans, IE4 motors on VFDs, fan array with redundancy, fans ErP 2015 compliant, sound data to be submitted*. The traps:

- **"IE4 motors" and EC motors:** if an EC array is offered, the IE class of the line-operated motor standard does not apply as written; offer the EC fan's overall efficiency at duty and ask the consultant to accept it.
- **"Redundancy" undefined:** offer N+1 (4 fans, any 3 deliver 5.5 m³/s at final filter pressure) and state it.
- **Sound data:** offer octave-band $L_w$ for inlet, outlet and casing at duty, not a dB(A) figure.
- **Duty point:** select at the final filter pressure for flow, and show the power at average pressure for energy.

**2 · Submittal.** The first selection shows 4 fans at 1.375 m³/s each, at 1000 Pa. The consultant returns it: there is no one-fan-out point, and the motor ambient is not stated. The re-submittal adds 3 fans at 1.83 m³/s each against 1100 Pa (still inside each fan's curve, at higher speed), backdraft dampers per fan, and the EC electronics' maximum ambient (50 °C) with a note on start-up before chilled water.

**3 · Factory.** Witness a run test: measured flow and power at duty, vibration on each fan within the BV-3 start-up limits of AMCA 204 for its mounting, and one fan switched off to show the other three reach design flow.

**4 · Delivery and storage.** The AV mounts' transit locks are left in place. Specify that they are painted red and listed on the start-up sheet.

**5 · Installation.** On the roof, with the transit locks still fitted, vibration reaches the roof slab and the ward below hears a hum at the blade-pass tone. The locks are removed and the hum goes.

**6 · Start-up.** One EC fan trips on over-temperature on a 46 °C afternoon: the chilled water is not yet on and the section air is at outdoor temperature. The start-up sequence is changed so the fans stay at low speed until the coil is cooling (Ch 14).

**7 · First summer.** As filters load, the VFDs creep up to full speed and the flow falls 8 % short in the last month before filter change: the duty was selected at clean filters on one unit. The filter change pressure is lowered for that unit until a fan with more margin is fitted.

```ng-explain
id: ch11-explain-project
prompt: On paper, write the compliance line for this project's fan clause: array and redundancy, duty points with filter state, motor or EC efficiency basis, maximum ambient, and the sound data you will submit.
lines: 5
```

**In one breath:** define redundancy as N+1 at final filter pressure, give the EC efficiency basis instead of an IE class that does not apply, submit octave-band sound for three paths, state the motor ambient and the start-up plan, and remove the transit locks.
