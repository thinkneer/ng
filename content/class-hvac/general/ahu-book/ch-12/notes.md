# Ch 12 · Silencers, humidifiers and UV lamps

After the fan (Ch 11) the air carries noise into the ducts, and in some units it still needs water added or a coil kept clean. Three optional sections do these jobs: the **silencer**, the **humidifier** and the **UV lamp**. Each is a line on a schedule that is easy to accept and easy to get wrong: a silencer chosen by one dB(A) number that does nothing at 63 Hz, a humidifier that wets the duct, a lamp that is dim by the second year and switches on while someone is in the section. This chapter takes each apart and shows the physics behind the choice.

:::tip You need from earlier
- Sound power by octave band, and the fan's outlet spectrum (Ch 11 of this book)
- Humidity ratio and enthalpy of moist air (HVAC Mastery Ch 18)
- Pressure drop rising with velocity squared (Ch 5 of this book)
- The fan section position and casing access doors (Ch 1–2 of this book)
:::

## How a splitter silencer works

<figure class="fig" id="ch12-silencer">
<svg viewBox="0 0 360 200" role="img" aria-label="Plan view of a splitter silencer: casing, three splitters with rounded noses and airways between them" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="70" y="20" width="200" height="160" stroke-width="2"/>
<g class="u">
<path d="M95,20 V180 M95,20 H125 V180 H95"/>
<path d="M155,20 V180 M155,20 H185 V180 H155"/>
<path d="M215,20 V180 M215,20 H245 V180 H215"/>
</g>
<g stroke-width="0.6" stroke-dasharray="2 3">
<path d="M100,25 V175 M110,25 V175 M120,25 V175 M160,25 V175 M170,25 V175 M180,25 V175 M220,25 V175 M230,25 V175 M240,25 V175"/>
</g>
<path d="M95,180 Q110,195 125,180 M155,180 Q170,195 185,180 M215,180 Q230,195 245,180" stroke="#E0B400" stroke-width="2"/>
<path d="M140,195 V188 M135,193 L140,188 L145,193"/>

<g fill="currentColor" stroke="none">
<text x="5" y="100">casing</text>
<text x="128" y="14">airway</text>
<text x="285" y="100">air ↑</text>
<text x="280" y="190">nose (air in)</text>
</g>
</svg>
<figcaption>A splitter silencer seen from above: air enters at the bottom through rounded noses (yellow), flows up the airways between three splitters, and the sound in it is absorbed by the mineral wool inside the splitters (dotted) behind a perforated or cloth facing.</figcaption>
</figure>

```ng-figure
id: ch12-silencer-parts
title: Label the splitter silencer
svg: ref: notes#ch12-silencer
caption: Tap each pin; then say which dimension matters most for the 63 Hz band.
part: 110, 100 | Splitter (pod) | Mineral wool in a frame; thickness sets how low a frequency it absorbs.
part: 140, 60 | Airway | The gap between splitters; narrower airways absorb more and cost more pressure.
part: 240, 130 | Facing | Perforated sheet, glass cloth or film; keeps fibres in the wool and the wool cleanable.
part: 170, 186 | Nose | A rounded entry that cuts pressure drop and the noise the silencer itself makes.
part: 70, 140 | Casing | The duct-shaped box the splitters sit in; in an AHU, part of the unit casing.
```

```ng-draw
id: ch12-draw-silencer
title: Draw a splitter silencer in plan
svg: ref: notes#ch12-silencer
time: 3
```

A **[[splitter silencer]]** is a set of parallel pods (splitters) of absorbent material, usually mineral wool, with narrow airways between them. Sound travelling along an airway keeps hitting the absorbent walls, and part of its energy turns into heat in the fibres. What the silencer does is given as **[[insertion loss]]** (IL): how many decibels quieter the system is with the silencer in than without it, **in each [[octave band|octave-band]]**.

The physics sets the shape of the IL curve:

- **Low frequencies are hard.** A sound wave is absorbed well only when the absorbent is a good fraction of its wavelength thick. At 63 Hz the wavelength in air is about 5.4 m; at 1000 Hz, about 0.34 m. A 100 mm splitter is thick for 1000 Hz and thin for 63 Hz. To work at low frequencies you need **thicker splitters** and **longer silencers**.
- **High frequencies beam.** At high frequencies sound travels down the middle of a wide airway without touching the walls, so IL falls again at 4000 and 8000 Hz unless the airways are narrow.
- **Length adds** roughly in proportion in the middle bands.

One maker's data for a 100 mm splitter, 1000 mm long, with 50 mm airways, tested to ISO 7235: 5, 11, 18, 20, 28, 34, 28 and 23 dB in the bands from 63 to 8000 Hz ([TROX MS splitter attenuators](https://www.trox.de/en/splitter-sound-attenuators/ms-7db0ac71f60e1f06), one product used as an example). The low bands are where it is weakest, and the low bands are where a rooftop fan's tone sits (Ch 11).

:::formula Wavelength of sound
$\lambda = \dfrac{c}{f}$

$c \approx 343$ m/s in air at 20 °C. 63 Hz: about 5.4 m; 1000 Hz: about 0.34 m.
:::

```ng-numerical
id: ch12-num-lambda
title: How long is the wave?
question: Find the wavelength of sound at {{f}} Hz in air ($c$ = 343 m/s), and compare it with a 100 mm splitter.
var: f | 63 | 4000 | 1
answer: 343/f
unit: m
dp: 2
tol: 2
step: $\lambda = 343 / {{f}} =$ **{{343/f:2}} m**
step: Splitter thickness over wavelength: $0.1 / {{343/f:2}} = {{0.1*f/343:3}}$
```

```ng-mnemonic
id: ch12-thick-low
title: Which silencer for low notes?
trick: **Low notes need thick pods**
meaning: Low frequencies have long waves; only thick splitters and long silencers absorb them.
prompt: What must change in a silencer to cut more 63 and 125 Hz noise?
```

**In one breath:** a splitter silencer absorbs sound in mineral-wool pods along narrow airways; its insertion loss is given by octave band, is weakest at low frequencies where waves are long, and needs thicker pods and more length to cut a fan's low tone.

## Choosing a silencer: loss, pressure and self-noise

A silencer is chosen against three numbers per band, not one:

1. **Insertion loss needed:** the fan's outlet [[sound power|sound-power-level]] (Ch 11) minus what the acoustic consultant allows into the duct, band by band. The band that needs the most decides the silencer.
2. **Pressure drop:** it rises with the **airway** velocity squared. Because splitters block part of the face, the air in the airways is faster than the face velocity:

:::formula Airway velocity
$v_{airway} = v_{face} \times \dfrac{s + a}{a}$

$s$ = splitter thickness, $a$ = airway width. 100 mm splitters with 50 mm airways: airway velocity three times the face velocity.
:::

3. **Self-noise** (regenerated noise): air rushing through the airways makes its own noise, which rises steeply with velocity. A fast, narrow silencer can make more noise in the high bands than it removes.

Inside an AHU there is room for a wide, slow silencer: the project unit's fan section is about 2.0 × 2.0 m, so 5.5 m³/s gives a face velocity of about 1.4 m/s and an airway velocity of about 4.1 m/s with 100/50 mm geometry. That keeps pressure drop and self-noise low.

```ng-numerical
id: ch12-num-airway
title: Airway velocity in a silencer
question: A silencer face of {{A}} m² carries {{V}} m³/s. Splitters are {{s}} mm thick with {{a}} mm airways. Find the airway velocity.
var: A | 1.5 | 5.0 | 0.1
var: V | 2.0 | 8.0 | 0.1
var: s | 100 | 200 | 50
var: a | 50 | 150 | 25
answer: V/A*(s + a)/a
unit: m/s
dp: 2
tol: 2
step: $v_{face} = {{V}}/{{A}} = {{V/A:2}}$ m/s
step: $v_{airway} = {{V/A:2}} \times \dfrac{ {{s + a}} }{ {{a}} } =$ **{{V/A*(s + a)/a:2}} m/s**
```

**Hospital and Gulf items.** The wool must be non-combustible (fire class A1 in that maker's data) and must not shed fibres into the air: ask for a glass-fibre cloth or film facing behind the perforated sheet, and for hygiene certificates where the spec asks (the same maker lists VDI 6022). In a dusty FAHU the silencer sits after the filters, but the facing must still be cleanable.

```ng-compare
id: ch12-facings
title: Silencer facings
cols: Strength | Watch for
row: Bare wool behind perforated sheet | best absorption, cheapest | fibres and dust; not for hospitals
row: Glass-fibre cloth facing | holds fibres; erosion-resistant | slight loss at high frequency
row: Film (foil) facing | sealed, wipeable | loses some mid and high-frequency absorption
row: Packless (no wool) | no fibres at all | much lower insertion loss for its length
```

**In one breath:** choose a silencer band by band from fan sound minus the allowance, then check airway pressure drop and self-noise; in a hospital, insist on non-combustible wool behind a cloth or film facing and a cleanable surface.

## Humidifiers: when the Gulf needs water added

On a Gulf coast the air is almost always wet enough: a FAHU spends its life taking water out (Ch 9–10). Humidifiers appear in a few places: operating theatres and laboratories that must hold a minimum humidity, museums and archives, some inland sites in a dry winter, and process rooms. When one is needed, the choice is about how the water gets into the air and how clean it stays.

| Type | How | Watch for |
|---|---|---|
| Steam (electrode or resistive, or from a boiler) | boils water, injects dry steam through a lance | energy; absorption distance before coils and bends |
| Evaporative (wetted media) | air passes over wetted pads | water treatment; bleed; growth on the pads |
| Spray or high-pressure mist | atomised water droplets evaporate | water quality; carryover; aerosols from poor water |

The load of a steam humidifier is the water it must add:

:::formula Humidifier water rate
$\dot m_{w} = \dot m_a\,(w_{out} - w_{in})$

Steam adds water with almost no change in dry-bulb temperature; evaporative and spray humidifiers cool the air as the water evaporates.
:::

Two rules keep a humidifier from becoming a source of trouble: the added water must **fully evaporate** before it meets anything cold or a bend (the **absorption distance**, given by the maker for the duct conditions), and the water system must be clean, drained when idle and treated, because standing warm water and aerosols are a route for bacteria such as *Legionella*.

```ng-numerical
id: ch12-num-hum
title: Steam needed by a theatre AHU
question: An AHU supplies {{m}} kg/s; the humidity ratio must rise from {{w1}} to {{w2}} g/kg. Find the steam rate in kg/h.
var: m | 1.0 | 4.0 | 0.1
var: w1 | 3.0 | 5.0 | 0.2
var: w2 | 5.5 | 7.5 | 0.2
answer: m*(w2 - w1)/1000*3600
unit: kg/h
dp: 1
tol: 2
step: $\Delta w = ({{w2}} - {{w1}})/1000 = {{(w2 - w1)/1000:4}}$ kg/kg
step: $\dot m_w = {{m}} \times {{(w2 - w1)/1000:4}} \times 3600 =$ **{{m*(w2 - w1)/1000*3600:1}} kg/h**
```

**In one breath:** Gulf FAHUs rarely need humidifiers, but theatres, labs, archives and dry inland winters can; steam adds water without cooling, evaporative and spray types cool, and every type needs full absorption before cold surfaces and a clean, drained water system.

## UV-C lamps on coils

A chilled-water coil is wet, dark and fed with dust: a surface for biofilm. **[[UV-C|uv-c]]** lamps (germicidal ultraviolet, from low-pressure mercury lamps emitting mainly at 254 nm) are mounted to shine on the coil face and drain pan, where the light damages the DNA and RNA of microbes on the surface. The aim in a FAHU is a cleaner coil and pan (less pressure drop, less odour), not disinfecting the moving air, which passes too fast for much of a dose.

What decides whether it works:

- **Irradiance on the coil face**, corners included. Ask the maker for a calculated irradiance map at the actual distance, with derating, not a lamp count.
- **Derating in cold, moving air:** low-pressure lamps give much less output in cold air at coil velocities; one engineering article puts it at about **half** in typical coil conditions (around 2.5 m/s and 13 °C) ([CSE, how UV-C energy works in HVAC](https://www.csemag.com/?p=12742)).
- **Lamp life:** about **9 000 hours** of useful life in the same article, and "on the order of 10 000 hours" in an ASHRAE Journal case study ([Schoen, ASHRAE Journal, August 2021](https://www.ashrae.org/file%20library/technical%20resources/ashrae%20journal/2021journaldocuments/august2021_26-31_ieq_schoen.pdf)): a lamp running all year needs replacing about every year, even though it still glows.
- **Safety:** UV-C harms eyes and skin. Lamps must switch off when an access door opens (door interlocks), have a lockable switch outside the section, a viewport to check them without opening, warning signs, and encapsulated lamps that hold glass and mercury if one breaks; the ASHRAE Journal case adds an airflow switch so lamps run only with air moving.
- **Materials:** UV-C ages many plastics, rubbers and cable sheaths it shines on. Check that seals, gaskets, wiring and any plastic parts in view of the lamps are UV-resistant or shielded.

```ng-fill
id: ch12-fill-uv
title: UV-C on a coil: the numbers that matter
cols: Item | Typical
row: Main wavelength of low-pressure mercury lamps | [[254 nm]]
row: Useful lamp life (one article) | [[about 9 000 hours]]
row: Output in cold air at coil velocity | [[about half (derated)]]
```

```ng-mnemonic
id: ch12-uv-four
title: Before you trust a UV-C offer
trick: **Map, derate, replace, interlock**
meaning: An irradiance map at the coil face; derating for cold moving air; a yearly replacement plan; door and airflow interlocks.
prompt: What four things must a UV-C coil offer show?
```

**In one breath:** UV-C lamps keep a wet coil and pan cleaner by irradiating their surfaces; ask for an irradiance map with cold-air derating, plan yearly replacement at about 9 000–10 000 hours, fit door and airflow interlocks, and protect plastics and seals from the light.

## Site faults

| Symptom | Likely cause → fix |
|---|---|
| Ward hears a low hum through the supply grilles | silencer chosen on dB(A); weak at 63–125 Hz → thicker or longer splitters, or more silencer downstream |
| Whistle or hiss at the silencer | high airway velocity, self-noise → wider airways or bigger face |
| Fibres or dust on supply grilles after work in the unit | torn facing → repair; specify cloth or film facing |
| Wet duct and insulation after a humidifier | absorption distance too short → move the lance, add distance, or a short-absorption lance |
| Coil pressure drop rising again despite UV | lamps past their life or dimmed by dust → replace yearly; wipe lamps at filter changes |
| Lamp on with the door open | interlock bypassed → restore it; make the switch lockable |

**In one breath:** silencer faults are low-band hum, self-noise and torn facings; humidifier faults are water that does not absorb in time; UV faults are lamps past their life or interlocks bypassed.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s, fan array after the coil, then an in-unit **silencer** before the outlet fire damper. No humidifier is scheduled; **UV-C** lamps are asked for on the coils.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *an attenuator section to achieve NR 35 in occupied spaces, and UV-C lamps on all cooling coils, with safety interlocks*. The traps:

- **NR 35 in rooms is not a silencer specification.** The room level depends on the ducts, grilles and rooms (the acoustic consultant's model). Ask for the allowable sound power into the duct by octave band at the unit outlet; offer a silencer against that.
- **UV-C "on all coils":** ask for the irradiance basis, lamp life and replacement plan; state the interlocks and the materials check.
- **Humidifier:** none. Confirm in a tender query that no theatre or lab is served by these FAHUs (those have their own AHUs).

**2 · Submittal.** The fan's outlet sound power (imagined data) is 92, 91, 89, 86, 83, 80, 76 and 71 dB in the bands from 63 to 8000 Hz; the consultant allows 80, 78, 76, 74, 72, 70, 68 and 66 dB into the duct. The insertion loss needed is 12, 13, 13, 12, 11, 10, 8 and 5 dB. A 1000 mm silencer with 100 mm splitters gives only about 5 and 11 dB in the two lowest bands: returned. The re-submittal uses 200 mm splitters, 1500 mm long, whose data (in this imagined selection) meet every band, and shows the pressure drop and self-noise at the airway velocity.

**3 · Factory.** Check the facing is cloth-backed and unbroken; check the splitter noses face the airflow. Check the UV lamps' interlocks on the access doors and the lockable isolator.

**4 · Delivery and storage.** Silencer sections are stored on the roof with their ends unsealed; sand gets into the wool before installation. Specify end covers until connected.

**5 · Installation.** The duct leaves the unit through a tight bend just after the silencer outlet: the bend regenerates noise the silencer just removed. The duct is reworked with a longer radius.

**6 · Start-up.** The commissioning engineer finds one UV door interlock wired out "for testing". It is restored, and the test sheet gets a line for each interlock.

**7 · First summer.** The wards are quiet, but the coil pressure drop starts rising in month 11 on the units where the lamps were never wiped. Lamps are wiped at each filter change and replaced at 12 months.

```ng-explain
id: ch12-explain-project
prompt: On paper, write the tender query and compliance line for this project's attenuator clause, turning "NR 35 in rooms" into what the unit maker can guarantee.
lines: 5
```

**In one breath:** turn "NR 35 in rooms" into an outlet sound-power allowance by band, choose the silencer by its weakest band with pressure drop and self-noise shown, specify UV-C by irradiance, life and interlocks, and check facings, noses, end covers and interlocks on site.
