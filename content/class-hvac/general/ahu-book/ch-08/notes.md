# Ch 8 · Heat recovery for humid fresh air

The exhaust air leaving a building is cool and fairly dry. The outdoor air coming in is hot and wet. A heat-recovery device lets one pre-treat the other. In the Gulf the best devices recover **moisture** as well as heat, because much of the load is water. On the project FAHU, a good [[enthalpy wheel]] cuts the coil load on a hot day from about 390 kW to about 215 kW (Ch 1).

:::tip Three big ideas
1. **"70 % efficient" is half a sentence.** Ask which effectiveness (sensible, latent or total), at which flows, on which day.
2. **Only wheels and membranes move water.** In the Gulf that latent share often decides the device.
3. **Leak fresh into foul, never foul into fresh.** Keep the supply side at the higher pressure and turn the wheel through its purge.
:::

:::tip You need from earlier
- Enthalpy and humidity ratio of moist air (Ch 0, *Moist air*)
- Coil load from mass flow and enthalpy (Ch 0, *What a coil does to air*)
- The FAHU's loads on hot days and humid nights (Ch 1, *Why the Gulf FAHU is the hard one*)
- Leakage through gaps grows with the square root of pressure (Ch 6, *How tight is shut?*)
:::

## The puzzle: a wheel that slowly gave up

First summer at the coastal hospital. Through July and August the FAHUs' chilled-water valves open a little wider each week. Off-coil air creeps up. The pressure drop across each wheel's supply side has risen by about 40 % since start-up. The wheels turn at full speed, the belts are tight, and the supply filters were changed on time.

```ng-explain
id: ch08-guess
prompt: Before reading on, write your guess on paper. What could make a wheel's recovery fall and its pressure drop rise over one summer, when its supply filters are clean?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a wheel has two air streams through the same channels; this chapter shows what each one brings.

## Effectiveness: sensible, latent and total

A recovery device's **effectiveness** is the energy it actually moves, divided by the most it could move. The most is reached if the supply air came all the way to the exhaust air's state.

:::formula Effectiveness
$\varepsilon = \dfrac{\dot m_s\,(x_{s,in} - x_{s,out})}{\dot m_{min}\,(x_{s,in} - x_{e,in})}$

$x$ = dry-bulb temperature for **sensible**, humidity ratio for **latent**, enthalpy for **total** effectiveness. With balanced flows, $\dot m_s = \dot m_{min}$ and ε is just the fraction of the gap closed.
:::

AHRI 1061 defines the three effectivenesses this way, and rates wheels, plates and heat pipes on them. The three can differ a lot:

- a wheel can be 75 % sensible and 70 % latent;
- a plate or heat pipe can be 70 % sensible and **zero** latent.

So a clause that says "70 % efficiency" without which one, at which flows and conditions, cannot be checked.

**The project unit, with balanced flows.** Outdoor air 95 kJ/kg, room exhaust 48 kJ/kg: a gap of 47 kJ/kg. A 75 % total effectiveness closes about 35 kJ/kg of it. The supply leaves the wheel at about 60 kJ/kg, and the wheel recovers about $6.3 \times 35 \approx 220$ kW.

```ng-numerical
id: ch08-num-eff
title: Air leaving an enthalpy wheel
question: Outdoor air at {{ho}} kJ/kg meets room exhaust at {{he}} kJ/kg in a wheel with {{eps}} % total effectiveness (balanced flows). Find the supply enthalpy leaving the wheel.
var: ho | 85 | 105 | 1
var: he | 44 | 52 | 1
var: eps | 55 | 85 | 5
answer: ho - eps/100*(ho - he)
unit: kJ/kg
dp: 1
tol: 1
step: Gap $= {{ho}} - {{he}} = {{ho - he}}$ kJ/kg
step: $h_{s,out} = {{ho}} - {{eps}}/100 \times {{ho - he}} =$ **{{ho - eps/100*(ho - he):1}} kJ/kg**
```

```ng-mnemonic
id: ch08-three-questions
title: Before you trust "70 % efficient"
trick: **Which one, which flows, which day?**
meaning: Which effectiveness (sensible, latent or total), at which supply and exhaust flows, at which outdoor and room conditions.
prompt: What three things must a heat-recovery efficiency figure state?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Definitions and the rated devices: [AHRI Standard 1061-2023](https://www.ahrinet.org/system/files/2023-11/AHRI%20Standard%201061-2023%20SI.pdf). The 75/70 % and 70/0 % pairs are illustrations of the kind of numbers makers print, not one product. Our sums: $0.75 \times 47 \approx 35$; $95 - 35 = 60$; $6.3 \times 35 \approx 220$ kW.

</details>

**In one breath:** effectiveness is the share of the outdoor-to-exhaust gap a device closes, in temperature (sensible), humidity ratio (latent) or enthalpy (total), based on the smaller flow; always ask which one, at what flows and conditions.

## The enthalpy wheel, part by part

<figure class="fig" id="ch08-wheel">
<svg viewBox="0 0 360 210" role="img" aria-label="Face of an enthalpy wheel split into exhaust and supply halves, with a purge sector, seals, hub and belt drive" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<circle cx="150" cy="105" r="88" class="u" stroke-width="2"/>
<path d="M62,105 H238" stroke-width="4"/>
<circle cx="150" cy="105" r="8" fill="currentColor"/>
<path d="M150,105 L230,70" stroke="#E0B400" stroke-width="2"/>
<path d="M238,105 A88,88 0 0 0 230,70 L150,105 Z" fill="#E0B400" fill-opacity="0.3" stroke="none"/>
<path d="M74,60 A88,88 0 0 1 120,22" stroke-width="1"/>
<path d="M118,16 L124,22 L116,26" stroke-width="1"/>
<path d="M238,105 C270,60 300,60 312,90 C320,120 290,150 238,140" stroke-dasharray="4 3"/>
<rect x="296" y="88" width="34" height="26" rx="3"/>
<g fill="currentColor" stroke="none">
<text x="96" y="60">exhaust out</text>
<text x="104" y="160">outdoor air in</text>
<text x="296" y="132">motor</text>
</g>
</svg>
<figcaption>An enthalpy wheel seen from the supply side: the upper half carries exhaust, the lower half outdoor air. The rotor turns from the exhaust side into the supply side through the purge sector (yellow). The centre seal (thick line) and rim seals separate the streams; a belt from the motor drives the rim.</figcaption>
</figure>

```ng-figure
id: ch08-wheel-parts
title: Label the enthalpy wheel
svg: ref: notes#ch08-wheel
caption: Tap each pin; then say which way the wheel must turn for the purge sector to work.
part: 112, 128 | Media (rotor) | Corrugated aluminium foil coated with a desiccant; thousands of small channels.
part: 205, 98 | Purge sector | A small wedge where outdoor air flushes exhaust out of the channels before they turn into the supply side.
part: 86, 105 | Centre seal | Brush or labyrinth seal across the face; with the rim seals it limits leakage between streams.
part: 150, 125 | Hub and bearings | Carries the rotor; bearing life and access matter on a 2 m wheel.
part: 280, 70 | Drive belt | Turns the rim from the motor; tension and wear checked in maintenance.
part: 313, 101 | Drive motor | Constant speed or on a VFD; speed sets the recovery.
```

```ng-draw
id: ch08-draw-wheel
title: Draw the wheel face
svg: ref: notes#ch08-wheel
time: 4
```

- **Media:** corrugated aluminium foil wound into a disc of small channels. A **sensible** wheel is bare aluminium. An **enthalpy** wheel has a desiccant coating, such as silica gel or a molecular sieve. It adsorbs water vapour from the humid stream and gives it up to the drier one.
- **Cassette:** a steel frame that holds the rotor, seals and drive. Large wheels come split in segments.
- **Seals:** brush or labyrinth seals on the rim and across the centre. They wear and need adjusting.
- **Purge sector:** a small wedge where a little outdoor air blows through the channels just before they turn into the supply side. It flushes out the exhaust trapped in them.
- **Drive:** a small motor and a belt round the rim. With a speed controller, the wheel can be slowed to recover less.

The media's channels are small, and both streams pass through them. Whatever dust either stream carries, the channels collect.

```ng-explain
id: ch08-explain-desiccant
prompt: In three lines, explain how a desiccant-coated wheel moves water from the humid outdoor air to the drier exhaust air, and why a bare aluminium wheel cannot.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Makers of molecular-sieve wheels choose small pores (such as 3 Å) so that water, whose molecule is about 2.7 Å across, gets in while larger odour molecules mostly do not; this is a design claim from wheel makers, so ask for the media's data. Silica gel and molecular sieves are the two common desiccants.

</details>

**In one breath:** an enthalpy wheel is a desiccant-coated foil rotor in a cassette, with seals, a purge sector and a belt drive; the desiccant moves water from the wet stream to the dry one, and its fine channels collect the dust of both streams.

## Leakage between the streams: EATR and OACF

A wheel lets some exhaust air into the supply in two ways:

- **carryover:** air trapped in the channels as they rotate;
- **seal leakage:** air pushed across the seals by the pressure difference.

AHRI 1061 measures them with a tracer gas and reports two numbers:

- **[[EATR|exhaust-air-transfer-ratio]]** (exhaust air transfer ratio): the share of the supply air leaving the wheel that came from the exhaust.
- **OACF** (outdoor air correction factor): outdoor air in, divided by supply air out. An OACF of 1.05 means drawing 5 % more outdoor air than you supply, because some leaks to the exhaust side.

Two design rules keep leakage the safe way:

- **Pressure:** keep the supply side at the wheel above the exhaust side. Then seal leakage runs fresh into foul (some fresh air wasted), not foul into fresh.
- **Purge:** the purge works only if the wheel turns from the exhaust side, through the purge, into the supply side. Turned the wrong way, it does nothing.

For a hospital, some exhausts (isolation rooms, laboratories) must never pass a wheel, whatever its EATR. Infection-control guidance and the consultant decide. A plate, heat pipe or run-around coil is used instead.

```ng-mnemonic
id: ch08-push-fresh
title: Which way should a wheel leak?
trick: **Fresh pushes, foul pulls**
meaning: Keep the supply (fresh) side at the higher pressure at the wheel, so leakage goes from fresh to foul, never foul into fresh.
prompt: At a wheel, which stream should be at the higher pressure?
```

```ng-numerical
id: ch08-num-oacf
title: Outdoor air needed with an OACF
question: A FAHU must supply {{V}} m³/s. The wheel's OACF is {{f}}. How much outdoor air must enter the unit?
var: V | 2.0 | 8.0 | 0.5
var: f | 1.00 | 1.15 | 0.01
answer: V*f
unit: m³/s
dp: 2
tol: 1
step: $\dot V_{oa} = \text{OACF} \times \dot V_{supply} = {{f}} \times {{V}}$
step: $\dot V_{oa} =$ **{{V*f:2}} m³/s**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

EATR and OACF as defined in [AHRI Standard 1061-2023](https://www.ahrinet.org/system/files/2023-11/AHRI%20Standard%201061-2023%20SI.pdf). We give no typical EATR figure: it depends on the purge, the seals and the pressure difference, so ask the maker for EATR and OACF measured to AHRI 1061 at the project's design pressures.

</details>

**In one breath:** wheels leak by carryover and across seals, measured as EATR and OACF; keep the supply side at higher pressure, turn the wheel through the purge the right way, and keep forbidden exhausts off the wheel.

## Plates, heat pipes and run-around coils

```ng-compare
id: ch08-devices
title: Air-to-air recovery devices
cols: Recovers | Cross-leakage
row: Enthalpy wheel | heat + moisture, high | some (EATR); purge and pressure control it
row: Plate (aluminium) | heat only | very low; streams must be side by side
row: Enthalpy plate (membrane) | heat + some moisture | very low
row: Heat pipe | heat only | none through the tubes
row: Run-around coils | heat only, lower | none; streams can be far apart
```

- A **plate exchanger** passes the two streams through alternate channels of thin plates. Aluminium plates recover heat only; membrane "enthalpy plates" pass some moisture.
- A **heat pipe** is a bank of sealed tubes with a refrigerant that boils at the warm end and condenses at the cool end. No moving parts, no leakage path, but heat only.
- **Run-around coils** are two water coils, one in each stream, joined by a pumped loop. The streams can be in different plant rooms, with zero cross-contamination, at lower effectiveness.

In a Gulf FAHU the choice is usually the wheel (best recovery, moisture included, leakage to manage) or a sensible device (no leakage, but none of the latent load). On a humid night the latent part is about two-thirds of the load (Ch 1).

```ng-explain
id: ch08-explain-choice
prompt: In four lines, say which recovery device you would offer for a hotel FAHU and which for a hospital isolation-ward FAHU, and why.
lines: 4
```

**In one breath:** plates and heat pipes recover heat with little or no leakage, run-around coils join distant streams with none, and only wheels and membrane plates recover moisture; in the Gulf that latent share often decides for the wheel, unless the exhaust must never touch the supply.

## Unbalanced flows and speed control

Hospitals and hotels usually exhaust less air through the FAHU than they supply: toilet and kitchen extracts take the rest. If the exhaust through the wheel is only 80 % of the supply, the smaller flow limits what the wheel can move.

At 75 % effectiveness, the supply enthalpy now falls by only $0.75 \times 0.8 \times 47 \approx 28$ kJ/kg, not 35. The coil sees about 67 kJ/kg instead of 60. That is why Ch 1's coil load with the wheel is about 215 kW, not 170. A selection printed at balanced flows overstates the recovery: ask for it at the real flows.

**Speed control.** Slowing or stopping the wheel helps when recovery would **add** load. On a mild Gulf winter day, the outdoor air can be cooler and drier than the exhaust. The BMS compares outdoor and exhaust enthalpy, and slows or stops the wheel. A bypass damper (Ch 6) can also send outdoor air round it.

```ng-numerical
id: ch08-num-unbal
title: Recovery with less exhaust than supply
question: Outdoor air is 95 kJ/kg, exhaust 48 kJ/kg. The wheel's effectiveness is {{eps}} % and the exhaust is {{r}} % of the supply. Find the supply enthalpy leaving the wheel.
var: eps | 60 | 85 | 5
var: r | 60 | 100 | 5
answer: 95 - eps/100*r/100*47
unit: kJ/kg
dp: 1
tol: 1
step: Drop $= {{eps}}/100 \times {{r}}/100 \times 47 = {{eps/100*r/100*47:1}}$ kJ/kg
step: $h_{s,out} = 95 - {{eps/100*r/100*47:1}} =$ **{{95 - eps/100*r/100*47:1}} kJ/kg**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Our sums with 6.3 kg/s and 33 kJ/kg off-coil: balanced, $6.3 \times (60 - 33) \approx 170$ kW; at 80 % exhaust, $6.3 \times (67 - 33) \approx 214$ kW. Treating effectiveness as unchanged at unbalanced flows is a simplification; a real selection run at the real flows gives the true figure.

</details>

**In one breath:** with less exhaust than supply, the smaller flow limits recovery, so ask for selections at the real flows; slow or stop the wheel, or bypass it, when outdoor air is better than the exhaust.

## Site walk

Stand beside a FAHU with a heat-recovery wheel. Photos stay on your phone.

1. **Find the wheel** through its access door (with permission). Which way does it turn? Where is the purge sector?
2. **Look at the media face** on each side. Clean foil, or grey with dust and lint?
3. **Find the filters.** Is there a filter on the exhaust side before the wheel, or only on the supply?
4. **Read the pressures** across the wheel, if gauges are fitted. Which side is higher?
5. **Check the drive:** belt tension, motor label, any speed controller.

```ng-explain
id: ch08-explain-walk
prompt: After your walk, write on paper the wheel's rotation and purge side, which stream is at the higher pressure, and whether both streams are filtered.
lines: 3
```

**In one breath:** at a real wheel, check rotation and purge, the media on both faces, filters on both streams, the pressures and the drive.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, enthalpy wheels about 2.2 m across, exhaust from general areas only.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *a heat recovery wheel with efficiency not less than 70 %*. Four traps:

- **Which efficiency?** Offer total effectiveness at the real flows (exhaust 80 % of supply), and quote sensible and latent too.
- **Leakage:** no EATR or OACF limit is given. For a hospital, ask; offer a purge sector and state both at the design pressures.
- **Which exhausts?** Confirm no isolation-room or laboratory exhaust passes the wheel.
- **Filters:** the clause covers only the supply filters. Ask whether the exhaust side is filtered before the wheel; price a filter there.

**2 · Submittal.** The wheel selection shows 78 % total at balanced flow. The consultant returns it: at the real flows recovery is lower, and the coil (Ch 9) must be re-selected. The exhaust-side filter is struck out to save cost: "the exhaust air is from clean wards".

**3 · Factory.** Check the purge is where the rotor enters the supply, and that the motor turns that way.

**4 · Delivery and storage.** One wheel segment arrives with crushed media at the rim. Crushed channels do not recover and can shed foil; the segment is replaced.

**5 · Installation.** On first run the wheel turns the wrong way. The motor rotation is reversed.

**6 · Start-up.** Staff report a faint toilet-extract odour in corridors. The exhaust side at the wheel reads 60 Pa **above** the supply side. Balance dampers are reset so the supply side is higher, and the odour goes.

**7 · First summer: the puzzle, solved.** The exhaust air was "clean" only by hospital standards. It carried lint from bedding and curtains, skin flakes and the fine dust that passes the supply filters and settles indoors. With no filter on the exhaust side, all of it went into the wheel's channels. The same channels then turned into the supply side, so the supply side's pressure drop rose too.

A coated channel passes less air and exposes less desiccant. So the wheel recovered less each week, and the coil made up the difference. The fix: clean the media by the maker's method, and add the exhaust-side filter struck out at stage 2. Both streams pass through one rotor, so both need filters.

```ng-explain
id: ch08-explain-project
prompt: On paper, write the compliance line for this project's wheel clause (≥ 70 % efficiency), stating which effectiveness, at which flows, the EATR and OACF, and the purge sector.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The 40 % rise is imagined for this project. That wheel media collects dust from an unfiltered stream, and that makers ask for filters on both sides, is the reasoning of this chapter; follow the wheel maker's filter and cleaning instructions for a real unit.

</details>

**In one breath:** pin down which effectiveness, at which flows, and the leakage limits at tender; re-select the coil at real flows; check purge and rotation; keep the supply side at the higher pressure; and filter both streams, because one rotor serves both.
