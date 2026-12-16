# Ch 12 · Silencers, humidifiers and UV lamps

After the fan (Ch 11) the air carries noise into the ducts. In some units it still needs water added, or a coil kept clean. Three optional sections do these jobs: the **silencer,** the **humidifier** and the **UV lamp.** Each is a line on a schedule that is easy to accept and easy to get wrong.

:::tip Three big ideas
1. **Low notes need thick pods.** A silencer is chosen band by band, and its weakest band is the low one, where a fan's tone sits.
2. **Added water must vanish before it touches anything.** A humidifier needs full absorption and clean water, or it wets ducts and breeds bacteria.
3. **UV-C works only where it shines.** Light on the wet surfaces, derated for cold air, replaced yearly, interlocked for safety.
:::

:::tip You need from earlier
- Sound power by octave band, and the fan's outlet sound (Ch 11, *Sound by octave band*)
- Humidity ratio of moist air (Ch 0, *Moist air*)
- Where a coil is wettest, and the drain pan (Ch 9, Ch 10)
- Pressure drop rising with velocity squared (Ch 0, *What a fan does*)
:::

## The puzzle: lamps that glow, a coil that fouls

First summer at the coastal hospital. UV-C lamps were fitted on every cooling coil to keep them clean. By late summer, the coil pressure drop on FAHU-02 and FAHU-04 is rising again, and there is a musty smell at their supply grilles. The lamps glow. Their hour meters show under 3 000 hours. On FAHU-01 and FAHU-03 the coils are clean.

```ng-explain
id: ch12-guess
prompt: Before reading on, write your guess on paper. If the lamps are new and glowing, why would two coils foul and two stay clean?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a lamp's glow says nothing about the dose where the slime grows; this chapter shows what does.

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

A **[[splitter silencer]]** is a set of parallel pods of absorbent material, usually mineral wool, with narrow airways between them. Sound travelling along an airway keeps hitting the walls, and part of its energy turns to heat in the fibres.

What a silencer does is given as **[[insertion loss]]:** how many decibels quieter the system is with it in, **in each [[octave band|octave-band]].** The physics shapes that curve:

- **Low frequencies are hard.** A wave is absorbed well only when the absorbent is a good fraction of its wavelength thick. At 63 Hz the wave is about 5.4 m long; at 1000 Hz, about 0.34 m. To work low, you need **thicker splitters** and **longer silencers.**
- **High frequencies beam** straight down a wide airway without touching the walls. So loss falls again at 4000–8000 Hz unless the airways are narrow.
- **Length adds** roughly in proportion in the middle bands.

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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

One maker's data for a 100 mm splitter, 1000 mm long, with 50 mm airways, tested to ISO 7235: 5, 11, 18, 20, 28, 34, 28 and 23 dB from 63 to 8000 Hz ([TROX MS splitter attenuators](https://www.trox.de/en/splitter-sound-attenuators/ms-7db0ac71f60e1f06), one product used as an example). Weakest at the low bands, as the physics says. $343/63 \approx 5.4$ m; $343/1000 \approx 0.34$ m.

</details>

**In one breath:** a splitter silencer absorbs sound in wool pods along narrow airways; its insertion loss is given by band, is weakest at low frequencies, and needs thicker pods and more length to cut a fan's low tone.

## Choosing a silencer: loss, pressure and self-noise

A silencer is chosen against three numbers per band, not one:

1. **Insertion loss needed:** the fan's outlet [[sound power|sound-power-level]] minus what the acoustic consultant allows into the duct, band by band. The band that needs most decides.
2. **Pressure drop:** it rises with the **airway** velocity squared. The splitters block part of the face, so airway air is faster than face air:

:::formula Airway velocity
$v_{airway} = v_{face} \times \dfrac{s + a}{a}$

$s$ = splitter thickness, $a$ = airway width. 100 mm splitters with 50 mm airways: airway velocity three times the face velocity.
:::

3. **Self-noise:** air rushing through the airways makes its own noise, which rises steeply with speed.

Inside an AHU there is room for a wide, slow silencer. The project unit's fan section is about 2.0 × 2.0 m, so 5.5 m³/s gives a face velocity of about 1.4 m/s, and about 4.1 m/s in the airways with 100/50 mm geometry.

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

**For hospitals:** non-combustible wool, held behind a glass-fibre cloth or film facing so it cannot shed fibres, and a cleanable surface.

```ng-compare
id: ch12-facings
title: Silencer facings
cols: Strength | Watch for
row: Bare wool behind perforated sheet | best absorption, cheapest | fibres and dust; not for hospitals
row: Glass-fibre cloth facing | holds fibres; erosion-resistant | slight loss at high frequency
row: Film (foil) facing | sealed, wipeable | loses some mid and high-frequency absorption
row: Packless (no wool) | no fibres at all | much lower insertion loss for its length
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The same maker lists A1 non-combustible wool and VDI 6022 hygiene certification for its splitters (TROX, above). Our sums: $5.5 / 4.0 \approx 1.4$ m/s; $1.4 \times 150/50 \approx 4.1$ m/s.

</details>

**In one breath:** choose a silencer band by band from fan sound minus the allowance, then check airway pressure drop and self-noise; in a hospital, insist on non-combustible wool behind a cloth or film facing.

## Humidifiers: when the Gulf needs water added

On a Gulf coast the air is almost always wet enough: a FAHU spends its life taking water out. Humidifiers appear in a few places: operating theatres and labs that must hold a minimum humidity, museums and archives, some inland sites in a dry winter.

| Type | How | Watch for |
|---|---|---|
| Steam | boils water, injects dry steam | energy; absorption distance |
| Evaporative | air passes wetted pads | water treatment; growth |
| Spray or mist | atomised droplets evaporate | water quality; aerosols |

:::formula Humidifier water rate
$\dot m_{w} = \dot m_a\,(w_{out} - w_{in})$

Steam adds water with almost no change in dry-bulb temperature; evaporative and spray humidifiers cool the air as the water evaporates.
:::

Two rules keep a humidifier safe:

- the water must **fully evaporate** before it meets anything cold or a bend (the **absorption distance,** from the maker);
- the water system must be **clean,** drained when idle and treated. Standing warm water and aerosols can spread bacteria such as *Legionella*.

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

**In one breath:** Gulf FAHUs rarely need humidifiers, but theatres, labs and archives can; steam adds water without cooling, evaporative and spray types cool, and every type needs full absorption and clean, drained water.

## UV-C lamps on coils

A chilled-water coil is wet, dark and fed with dust: a surface for biofilm. **[[UV-C|uv-c]]** lamps (low-pressure mercury lamps, mainly 254 nm) shine on the coil and drain pan. The light damages the DNA and RNA of microbes on the surface. The aim in a FAHU is a cleaner coil and pan, not disinfecting the moving air, which passes too fast for much of a dose.

What decides whether it works:

- **Light on the right surfaces.** Biofilm grows where it is wet: the coil's leaving face, where condensate drains, and the pan. Ask for a calculated irradiance map at the real distance, corners included, not a lamp count.
- **Derating in cold, moving air.** Low-pressure lamps give much less in cold air at coil velocities: about half, in one article.
- **Lamp life:** about 9 000–10 000 hours of useful output. A lamp running all year needs replacing about yearly, even though it still glows.
- **Safety:** UV-C harms eyes and skin. Door interlocks, a lockable switch outside, a viewport, warning signs, and encapsulated lamps.
- **Materials:** UV-C ages plastics, rubbers and cable sheaths in its view. Shield or choose them.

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

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

About half output in typical coil conditions (around 2.5 m/s and 13 °C) and about 9 000 h of useful life ([CSE, how UV-C energy works in HVAC](https://www.csemag.com/?p=12742)); "on the order of 10 000 hours" and an airflow switch so lamps run only with air moving ([Schoen, ASHRAE Journal, August 2021](https://www.ashrae.org/file%20library/technical%20resources/ashrae%20journal/2021journaldocuments/august2021_26-31_ieq_schoen.pdf)). That the leaving face and pan are the wettest surfaces follows from where condensate forms and drains (Ch 9, Ch 10); check the maker's recommended lamp position for each coil.

</details>

**In one breath:** UV-C keeps a wet coil and pan cleaner only where its light lands; ask for an irradiance map on the wet surfaces with cold-air derating, replace lamps about yearly, fit door and airflow interlocks, and protect plastics.

## Site faults

| Symptom | Likely cause → fix |
|---|---|
| Low hum at the grilles | silencer chosen on dB(A) → thicker or longer pods |
| Whistle at the silencer | fast airways, self-noise → wider airways |
| Fibres on supply grilles | torn facing → repair; cloth or film facing |
| Wet duct after a humidifier | absorption distance too short → move the lance |
| Coil fouls despite UV | lamps old, dusty or on the wrong face → re-aim, replace, wipe |
| Lamp on with the door open | interlock bypassed → restore it |

**In one breath:** silencer faults are low-band hum, self-noise and torn facings; humidifier faults are water that does not absorb; UV faults are lamps old, dusty, misplaced or interlocks bypassed.

## Site walk

Stand beside an AHU with a silencer or UV lamps. Photos stay on your phone.

1. **Find the silencer.** How thick are the pods? How wide the airways? Is the facing whole?
2. **Find the UV lamps** through a viewport. On which face of the coil do they sit: entering or leaving?
3. **Look at the lamp tubes.** Clean, or dusty? Is there an hour meter?
4. **Find the door interlock.** Does opening the door switch the lamps off? (Ask; do not test it with your eyes.)
5. **Look at nearby plastics and seals** in view of the lamps. Any cracking or chalky surfaces?

```ng-explain
id: ch12-explain-walk
prompt: After your walk, write on paper the silencer's pod thickness and airway, which coil face the lamps light, and the state of the interlock.
lines: 3
```

**In one breath:** at a real unit, measure the silencer, find which face the lamps light, check their hours and cleanliness, the interlock and the plastics nearby.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s, fan array after the coil, then an in-unit **silencer** before the outlet fire damper. No humidifier. **UV-C** lamps on the coils.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *an attenuator section to achieve NR 35 in occupied spaces, and UV-C lamps on all cooling coils, with safety interlocks*. Three traps:

- **NR 35 in rooms is not a silencer specification.** The room level depends on ducts, grilles and rooms. Ask for the allowable sound power into the duct by band at the unit outlet; offer a silencer against that.
- **UV-C "on all coils":** ask for the irradiance basis, which face, the lamp life and the replacement plan.
- **Humidifier:** none. Confirm that no theatre or lab is served by these FAHUs.

**2 · Submittal.** The fan's outlet sound power (imagined) is 92, 91, 89, 86, 83, 80, 76 and 71 dB from 63 to 8000 Hz. The consultant allows 80, 78, 76, 74, 72, 70, 68 and 66 dB. So the loss needed is 12, 13, 13, 12, 11, 10, 8 and 5 dB. A 1000 mm silencer with 100 mm pods gives only about 5 and 11 dB in the two lowest bands: returned. The re-submittal uses 200 mm pods, 1500 mm long. The UV layout shows lamps on the **leaving** face of each coil, over the pan.

**3 · Factory.** Check the facing is cloth-backed and whole, and the pod noses face the airflow. Check the UV door interlocks and the lockable switch.

**4 · Delivery and storage.** Silencer ends are left open on the roof; sand gets into the wool. Specify end covers until connected.

**5 · Installation.** On FAHU-02 and FAHU-04 the chilled-water pipework blocks the leaving-side access door. The installer moves their lamps to the **entering** face, where they can be reached. Nobody tells the design team.

**6 · Start-up.** One UV door interlock is found wired out "for testing". It is restored, and the test sheet gets a line for each interlock.

**7 · First summer: the puzzle, solved.** On FAHU-02 and FAHU-04 the lamps light the coil's entering face. But the air entering the coil is still above its dew point; water forms deeper in, and drains from the leaving rows into the pan. The wettest surfaces, where biofilm grows, are on the far side of the coil, in the lamps' shadow. Behind several rows of fins, almost no light reaches them.

On FAHU-01 and FAHU-03 the lamps light the leaving face and pan, as designed, and those coils stay clean. The fix: move the lamps back to the leaving side, reroute the pipe or add an access panel, and clean the two fouled coils. And add a rule: **a lamp moved is a dose changed; tell the designer.**

```ng-explain
id: ch12-explain-project
prompt: On paper, write the tender query and compliance line for this project's attenuator clause, turning "NR 35 in rooms" into what the unit maker can guarantee.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The lamp move is imagined for this project. That light falls off sharply through a deep finned coil is our reasoning from the coil's geometry; the irradiance map the tender asked for would show it.

</details>

**In one breath:** turn "NR 35 in rooms" into an outlet allowance by band, choose the silencer by its weakest band, specify UV-C by irradiance on the wet surfaces, life and interlocks, and treat any lamp moved on site as a new design.
