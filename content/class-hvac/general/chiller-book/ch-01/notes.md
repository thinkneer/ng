# Ch 1 · The family: scroll, screw and oil-free, and how to read a chiller

Before taking a chiller apart, learn to recognise one. This chapter names the parts every air-cooled chiller has, sorts the family by its compressor, and shows how capacity is controlled. Then it teaches the habit that saves the most trouble: never read a capacity without its conditions.

:::tip Three big ideas
1. **The compressor names the family.** Scroll, screw or oil-free centrifugal sets the size range, how it slows down and what it needs.
2. **Capacity is a pair: a number and its conditions.** 1200 kW at 35 °C is not 1200 kW at 46 °C.
3. **Read a chiller from its water connections.** In, out, flow direction and the sensors at the nozzles tell you how it will be controlled.
:::

:::tip You need from earlier
- Water flow from load, $\dot m = \dot Q/(c_p\Delta T)$ (Ch 0, *Water carries the heat*)
- The four-step cycle (Ch 0, *The cycle in four steps*)
- Lift, and why a hotter day costs capacity (Ch 0, *Heat in, heat out, and the price of lift*)
:::

## The puzzle: the standby that could not stand in

First summer at the coastal hospital. In late July a fan motor fails on CH-01, and it is off for a week. CH-04, the standby, takes its place. The design day arrives: 46 °C.

By 3 pm the plant cannot hold 6 °C. The water in the supply header creeps up towards 7.5 °C. CH-02 and CH-03 are at full load and on target. CH-04 is also at full load, but its own leaving water is well above 6 °C. Its name plate says 1200 kW, like the others.

```ng-explain
id: ch01-guess
prompt: Before reading on, write your guess on paper. All four chillers say 1200 kW. Why would one fall short on the hottest afternoon, when nothing on it is broken?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a number on a name plate is half a fact; this chapter shows the other half.

## What every air-cooled chiller has

Open any air-cooled [[chiller]] and you find the same parts, in the order the heat travels:

- **Water connections** in and out, with temperature sensors and a flow switch.
- The **[[evaporator]]**, where the refrigerant boils and the water is cooled.
- **[[Compressors|compressor]]**, often two to four, on two or more refrigerant circuits.
- **Condenser coils**, usually folded into V-shapes along the top of the unit.
- **Condenser fans** on top, blowing the hot air upwards.
- **[[Expansion valves|expansion-valve]]**, one per circuit.
- A **control and power panel** at one end.

<figure class="fig" id="ch01-chiller">
<svg viewBox="0 0 360 206" role="img" aria-label="Side view of an air-cooled chiller: fans on top, V-shaped condenser coils, evaporator below, compressors at one end, panel at the other, water connections underneath" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="20" y="40" width="320" height="130"/>
<ellipse cx="80" cy="36" rx="26" ry="5"/>
<ellipse cx="150" cy="36" rx="26" ry="5"/>
<ellipse cx="220" cy="36" rx="26" ry="5"/>
<ellipse cx="290" cy="36" rx="26" ry="5"/>
<path d="M40,45 L70,110 L100,45 L130,110 L160,45 L190,110 L220,45 L250,110 L280,45 L310,110 L330,62" class="u" stroke-width="2"/>
<rect x="110" y="130" width="150" height="24" rx="12" class="u"/>
<rect x="268" y="128" width="26" height="34" stroke="#E0B400" stroke-width="2"/>
<rect x="300" y="128" width="26" height="34" stroke="#E0B400" stroke-width="2"/>
<rect x="26" y="118" width="50" height="46"/>
<path d="M130,154 V186 M152,154 V186" stroke-width="3"/>
<g fill="currentColor" stroke="none">
<text x="170" y="22">fans</text>
<text x="118" y="124">V-shaped coils</text>
<text x="150" y="146">evaporator</text>
<text x="262" y="122">compressors</text>
<text x="30" y="133">panel</text>
<text x="92" y="200">water in</text>
<text x="156" y="200">out</text>
</g>
</svg>
<figcaption>An air-cooled screw chiller from the side (our own drawing, not to scale). Air is drawn in through the V-coils and blown up by the fans; the water passes through the evaporator underneath.</figcaption>
</figure>

```ng-figure
id: ch01-chiller-parts
title: Label the chiller
svg: ref: notes#ch01-chiller
caption: Tap each pin; then trace the heat from the water to the air.
part: 80, 36 | Condenser fan | Pulls outdoor air through the coils and blows it up and away.
part: 55, 78 | Condenser coil (V-bank) | Where the refrigerant condenses; folded into Vs to fit more coil on the frame.
part: 240, 142 | Evaporator | Water side of the machine: water is cooled, refrigerant boils.
part: 281, 150 | Compressor | Several per unit, on separate circuits; the yellow parts take the power.
part: 51, 158 | Control and power panel | Starters or drives, controller, isolator; it sits in the sun.
part: 130, 166 | Water connections | Inlet and outlet nozzles, with the sensors and flow switch nearby.
```

```ng-draw
id: ch01-draw-chiller
title: Draw the chiller from the side
svg: ref: notes#ch01-chiller
time: 4
```

Most chillers above a few hundred kilowatts have at least **two [[refrigerant circuits|refrigerant-circuit]]**. Each is a complete loop: its own compressor (or two), its own coil section, its own expansion valve. They share the evaporator's water. If one circuit trips, the other keeps cooling. That is the first layer of redundancy, inside the box.

```ng-explain
id: ch01-explain-circuits
prompt: In three lines, explain why a 1200 kW chiller with two refrigerant circuits is safer for a hospital than one with a single circuit.
lines: 3
```

**In one breath:** every air-cooled chiller has water connections, an evaporator, several compressors on two or more circuits, V-shaped condenser coils, fans on top, expansion valves and a panel; two circuits mean one fault does not stop the cooling.

## The family, sorted by compressor

The compressor sets the size range and the character of the machine. Three kinds dominate air-cooled chillers:

- **[[Scroll|scroll-compressor]]:** small, sealed compressors that run fully on or off. Several are joined in one unit, or units are joined as **modules**. Common at the small end.
- **[[Screw|screw-compressor]]:** one or two rotors squeeze the vapour. Capacity slides smoothly with a valve, or with an inverter drive. The workhorse of large air-cooled plants.
- **Oil-free centrifugal:** a spinning impeller on [[magnetic bearings|magnetic-bearing-chiller]], always driven by a variable-speed drive. Newer in air-cooled form; strong at part load.

```ng-compare
id: ch01-family
title: Scroll, screw and oil-free (air-cooled)
cols: Size and oil | Slows down by
row: Scroll | 40–160 kW a unit; oil sealed in | switching on and off
row: Screw | 270–1700 kW; oil separator | slide valve or speed
row: Oil-free | 1–3 MW; no oil | speed, smoothly
```

The sizes are one public range each (scroll units can be joined as modules), not the market's limits. Sizes overlap and grow each year. What matters for an engineer is the pattern: small and simple, large and continuous, large and oil-free.

```ng-fill
id: ch01-fill-family
title: Which family?
cols: Clue | Family
row: Runs fully on or off, sealed, small | [[Scroll]]
row: Rotors and a slide valve | [[Screw]]
row: Magnetic bearings, no oil | [[Oil-free centrifugal]]
row: Most common in large Gulf air-cooled plants | [[Screw]]
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

One maker's scroll range: eleven sizes, 40–156 kW nominal, several compressors in parallel ([Carrier 30RBS, Australia](https://www.carrier.com/commercial/en/au/products/commercial-products/chillers/30rbs--montleul-)). One screw range: 267–1682 kW nominal, R-134a, flooded evaporator, running up to 55 °C ([Carrier 30XA, UAE](https://www.carrier.com/building-solutions/en/ae/products/commercial/chillers/30xa-252---1702)). Oil-free air-cooled: 480–600 RT (about 1690–2110 kW), magnetic bearing, all inverter, R-513A ([LG](https://www.lg.com/global/business/hvac/chiller/air-cooled-centrifugal-chiller/)); 300–850 tons, up to 3 MW ([Trane](https://www.trane.com/commercial/north-america/us/en/products-systems/chillers/data-center-chillers/oil-free-magnetic-bearing.html)). Inverter single-screw machines for 46–55 °C ambient are offered for the Middle East ([Daikin Applied](https://blog.daikinapplied.eu/news-center/air-cooled-chillers-middle-east)). The "most common in large Gulf plants" line is our reading of these regional ranges, not a market survey.

</details>

**In one breath:** scroll machines are small and run on or off, screw machines are the large workhorse with smooth capacity, oil-free centrifugals are large and speed-controlled with no oil; check each maker's real range.

## Fixed speed, inverter and steps of capacity

A hospital's load moves all day. The chiller must follow it. There are three ways:

- **Steps:** switch compressors on and off. A unit with four scrolls has steps of about 25 %.
- **A slide valve:** a screw compressor can open a bypass inside itself and pump less, smoothly, down to a minimum.
- **Speed:** an inverter drive slows the compressor. Capacity falls with speed, and part-load efficiency is usually better.

The **minimum capacity** matters. If the load falls below it, the chiller must stop, then start again when the water warms: [[short-cycling|short-cycling]]. Each start wears the compressor. Ch 9 shows how loop volume helps.

:::formula Minimum capacity of a unit
$Q_{min} = \dfrac{Q_{unit}}{n_{comp}} \times f_{min}$

$n_{comp}$ = compressors that share the load equally; $f_{min}$ = the smallest fraction one can run at alone.
:::

For example, a 1200 kW unit with four equal compressors, each able to run down to 40 % of itself, can go down to $1200/4 \times 0.4 =$ **120 kW**, or 10 % of the unit. These figures are our illustration; the maker states the real minimum.

The other gain of an inverter is the start. A fixed-speed motor started across the line draws several times its running current. A drive ramps up from almost nothing. Gulf utilities limit starting current, so this matters (Ch 10).

```ng-numerical
id: ch01-num-min
title: Lowest load before short-cycling
question: A {{Q}} kW chiller has {{n}} equal compressors. Each can run alone down to {{f}} % of its own capacity. What is the unit's minimum capacity?
var: Q | 400 | 1600 | 100
var: n | 2 | 4 | 1
var: f | 20 | 60 | 5
answer: Q/n*f/100
unit: kW
dp: 0
tol: 2
step: One compressor: ${{Q}}/{{n}} = {{Q/n:0}}$ kW
step: At {{f}} %: ${{Q/n:0}} \times {{f/100:2}} =$ **{{Q/n*f/100:0}} kW**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Slide-valve and speed control are described for screw machines by makers, e.g. a "variable capacity valve" on one range ([Carrier 30XA](https://www.carrier.com/building-solutions/en/ae/products/commercial/chillers/30xa-252---1702)) and an inverter that keeps inrush current "near to zero" on another ([Daikin Applied](https://blog.daikinapplied.eu/news-center/air-cooled-chillers-middle-east)). The 40 % per-compressor minimum is our illustration only.

</details>

**In one breath:** chillers follow load by switching compressors, sliding a valve or changing speed; the minimum capacity decides when they short-cycle; inverters add smooth part load and gentle starts.

## Capacity is a pair: a number and its conditions

Every capacity is true only at stated conditions: the water temperatures, the outdoor air, and an allowance for dirt in the tubes (the [[fouling factor|fouling-factor]]). Standard [[rating conditions|rating-conditions]] for air-cooled chillers are **12 → 7 °C water and 35 °C air**. Brochures quote "nominal" capacity there.

A Gulf roof is harder on both counts:

- **Hotter air:** 46 °C instead of 35 °C. In our cycle model that alone cuts capacity by about **12 %** (about 1 % per kelvin).
- **Colder water:** 6 °C leaving instead of 7 °C. The refrigerant must boil about 1 K colder; its vapour is thinner, and the compressor moves less of it. In our model about **4 %** less.

Together, a "1200 kW" nominal chiller gives roughly **1020 kW** on the hospital's design day, about **15 % less**, and takes about 19 % more power. Real machines differ: the maker's selection at the project's conditions is the only number to sign.

:::formula Capacity at site conditions (model estimate)
$Q_{site} \approx Q_{nom} \times r_{air} \times r_{water}$

Our model: $r_{air} \approx 0.88$ for 35 → 46 °C; $r_{water} \approx 0.96$ for 7 → 6 °C leaving.
:::

```ng-numerical
id: ch01-num-site
title: From nominal to the roof
question: A brochure gives {{Q}} kW nominal (35 °C air, 7 °C leaving). Estimate the capacity at {{Ta}} °C air and 6 °C leaving, using about 1.1 % less per kelvin of hotter air and 3.7 % less for the colder water.
var: Q | 600 | 1800 | 50
var: Ta | 40 | 52 | 1
let: ra = 1 - 0.011*(Ta-35)
answer: Q*ra*0.963
unit: kW
dp: 0
tol: 2
step: $r_{air} = 1 - 0.011 \times ({{Ta}} - 35) = {{ra:3}}$
step: $Q_{site} \approx {{Q}} \times {{ra:3}} \times 0.963 =$ **{{Q*ra*0.963:0}} kW**
```

```ng-mnemonic
id: ch01-pair
title: Reading any capacity
trick: **"At what?"**
meaning: never accept a kW figure without asking: at what air temperature, at what water temperatures, at what fouling?
prompt: What must you ask whenever you see a chiller capacity?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Standard rating conditions for air-cooled chillers: evaporator 12.00 °C entering, 7.00 °C leaving, air 35.00 °C, evaporator fouling 0.018 m²·K/kW ([AHRI Standard 551/591 (SI), 2023, Table 4](https://www.ahrinet.org/system/files/2023-06/ANSI%20AHRI%20Standard%20551%20591-2023%20%28SI%29.pdf)). The ratios are from our CoolProp cycle model for R-134a with constant compressor swept volume and volumetric efficiency (evaporating 5 → 4 °C, condensing 49 → 60 °C): capacity 0.85 of nominal, power 1.19. Real volumetric efficiency falls as the pressure ratio rises, so the real loss can be larger.

</details>

**In one breath:** nominal capacity is at 12 → 7 °C water and 35 °C air; on a 46 °C roof with 6 °C water expect roughly 15 % less in our model; only the maker's selection at project conditions counts.

## Reading a chiller from its water connections

Stand at the water end of a chiller and read it like a label:

- **Inlet and outlet.** Each nozzle is marked. The water must enter where it says "in". Piped the wrong way, the sensors swap jobs.
- **Two temperature sensors** sit in the nozzles: entering and leaving water. The controller holds the **leaving** temperature at its set point.
- **A flow switch** (or a pressure-difference switch across the evaporator) proves water is moving before a compressor may start.
- **Vent and drain** points, and the connection size and type: grooved, flanged or welded.

Then read the **name plate**: model, refrigerant and charge per circuit, the electrical supply and current, and the design pressures. Then the **general arrangement drawing**: weights at each support, clearances around the coils, and where the water and power connect.

```ng-explain
id: ch01-explain-nozzles
prompt: In three lines, explain what goes wrong if a chiller's water is piped into the outlet nozzle and out of the inlet nozzle.
lines: 3
```

**In one breath:** at the water end read the in and out nozzles, the entering and leaving sensors, the flow switch, vents and drains; then the name plate and the GA drawing; reversed piping swaps what the sensors measure.

## Site walk

Walk the roof with the plant operator. Photos stay on your phone.

1. **Count the fans and the compressors** on one chiller. How many refrigerant circuits does it have?
2. **Find the name plate.** Write the model, refrigerant and charge per circuit.
3. **Find the water nozzles.** Which is in, which is out? Does the piping agree?
4. **Find the two water temperature sensors.** Which one does the controller show as "leaving"?
5. **Ask for the selection sheet.** At what air and water temperatures is its capacity stated?

```ng-explain
id: ch01-explain-walk
prompt: After your walk, write on paper the chiller's family, its number of circuits, its rated capacity and the conditions printed beside it.
lines: 3
```

**In one breath:** at a real chiller, count circuits, read the name plate and the nozzles, find the leaving-water sensor, and see the conditions behind its capacity.

## Project file: the coastal hospital chillers

The imagined project of Ch 0: a 300-bed coastal hospital. On its roof, four air-cooled screw chillers, CH-01 to CH-04, three on duty and one standby, feeding the FAHUs and the room units.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *four air-cooled screw chillers, 1200 kW each, chilled water 13/6 °C, R-134a or lower-GWP refrigerant, minimum two circuits, suitable for operation up to 52 °C ambient, coil protection for coastal environment*. The traps:

- **"1200 kW each"** at what air? Ask: at 46 °C design ambient, 13 → 6 °C, with the standard fouling allowance.
- **"Operation up to 52 °C"**: running is not the same as full capacity. Ask for the capacity at 52 °C too.
- **"Lower-GWP"**: a different refrigerant changes capacity and pressures (Ch 8). Ask for both selections.
- **"Minimum two circuits"**: fine. Ask for the minimum capacity and the number of capacity steps.

**2 · Submittal.** The selection printout shows 1200 kW at 46 °C and 13/6 °C for CH-01 to CH-04, with EER and sound data at the same point. The consultant approves it, with a note: any change of model needs a new selection at the same conditions.

**3 · Factory.** CH-01 to CH-03 ship on time. CH-04 is delayed by twelve weeks.

**4 · Delivery and storage.** To keep the programme, the contractor offers a unit from stock from another range: "same capacity, 1200 kW". The one-page letter attaches a brochure page, not a selection. Under pressure it is accepted.

**5 · Installation.** CH-04 is set beside the others, piped and wired. Its connections are a different size, so the pipework is adapted on site.

**6 · Start-up.** Commissioning runs in March. At 30 °C air and part load, all four chillers make 6 °C water without trouble. Nothing looks wrong.

**7 · First summer: the puzzle, solved.** The brochure's 1200 kW was **nominal**: 12 → 7 °C water and 35 °C air. On the 46 °C design day with 13 → 6 °C water, our model gives CH-04 about **1020 kW**. As standby, that never showed. On duty, the plant needed 3600 kW and had about $1200 + 1200 + 1020 = 3420$. The 180 kW shortfall let the header water drift up.

The fix: get the maker's selection for CH-04 at project conditions; if it is short, add capacity (a larger unit or a fifth module), or accept a written limit on which chillers may run together at peak. And add a rule: **a substitute is a new submittal, at the same conditions.**

```ng-explain
id: ch01-explain-project
prompt: On paper, write the tender query for this project's chiller clause: the capacity conditions, the 52 °C point, the refrigerant options, and what a substitution must include.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The substitution is imagined for this project. 1020 kW is $1200 \times 0.85$ from our cycle model above; the real figure would come from the maker's selection at 46 °C and 13 → 6 °C.

</details>

**In one breath:** ask for every capacity at the project's air, water and fouling conditions, including the 52 °C point; check circuits, steps and refrigerant options; treat any substitute as a new submittal with a selection at the same conditions.
