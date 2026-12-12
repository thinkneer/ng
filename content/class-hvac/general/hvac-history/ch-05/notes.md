# Ch 5 · Ozone, climate and smarter machines

By 1970 cooling was everywhere: fridges in most homes of rich countries, air conditioning in offices, cars and many houses, cold chains feeding cities. The machines were safe, thanks to CFCs, and cheap to run while oil was cheap. Then two shocks arrived. In 1973 the price of oil jumped and engineers had to save energy. In 1974 two chemists showed that the "perfectly safe" CFCs were eating the ozone layer. The fifty years since have been spent cleaning up the refrigerants and making machines far more efficient, and the work is not finished.

:::tip You need from earlier
- CFC-12 and why it was chosen (Chapter 3 of this book)
- The ozone layer and the greenhouse effect (Class 9 and 10 Science; Class 11 Chemistry, Environmental Chemistry in the old book)
- COP and the vapour-compression cycle (Chapters 2–4 of this book)
- Ultraviolet light and its effects (Class 12 Physics, Electromagnetic Waves)
:::

## The ozone alarm, 1974 to 1987

The [[ozone layer]] is a thin spread of ozone ($\ce{O3}$) in the [[stratosphere]], about 15 to 35 km up. It absorbs most of the Sun's harmful ultraviolet-B light (part of the [[electromagnetic spectrum]]) before it reaches the ground.

<aside class="discovery"><span class="discovery__kicker">Discovery · Irvine, California, 1974</span><b class="discovery__title">The safe gas that is not safe up there</b><p>Mario Molina and F. Sherwood Rowland asked a simple question: CFCs do not react with anything near the ground, so where do they end up? Their answer, published in <em>Nature</em> in June 1974, was that they slowly drift up to the stratosphere. There strong ultraviolet light breaks them apart and frees chlorine atoms, and each chlorine atom can destroy many thousands of ozone molecules before it is locked away.</p><p class="discovery__why"><b>Why it matters here:</b> The very stability that made [[CFCs|chlorofluorocarbon]] safe in a kitchen let them survive long enough to reach the ozone layer.</p></aside>

```ng-steps
id: h05-chlorine-cycle
title: How one chlorine atom destroys many ozone molecules
svg:
<svg viewBox="0 0 340 200" fill="none" stroke="currentColor" stroke-width="2">
<path d="M10,180 H330" stroke-dasharray="4 4"/>
<text x="250" y="196" font-size="11" fill="currentColor" stroke="none">ground level</text>
<g data-step="1"><path class="flow" d="M60,175 V60"/><text x="70" y="120" font-size="11" fill="currentColor" stroke="none">CFC drifts up</text></g>
<g data-step="2"><path d="M60,40 l10,-15 M80,45 l15,-10" stroke="#E0B400"/><text x="90" y="30" font-size="11" fill="currentColor" stroke="none">UV breaks it: Cl freed</text></g>
<g data-step="3"><circle cx="170" cy="90" r="40" class="u"/><text x="140" y="95" font-size="12" fill="currentColor" stroke="none">Cl + O₃</text><text x="225" y="80" font-size="11" fill="currentColor" stroke="none">ClO + O₂</text></g>
<g data-step="4"><path class="flow u" d="M210,110 Q240,150 170,135"/><text x="215" y="150" font-size="11" fill="currentColor" stroke="none">Cl set free again</text></g>
</svg>
step: **CFCs drift up** for years, because nothing near the ground breaks them down.
step: **In the stratosphere, ultraviolet light splits them**, freeing chlorine atoms.
step: **A chlorine atom reacts with ozone**: $\ce{Cl + O3 -> ClO + O2}$.
step: **The ClO meets a free oxygen atom**, $\ce{ClO + O -> Cl + O2}$, and the chlorine is free to destroy another ozone molecule: a chain of thousands.
```

At first many people doubted it. Then in May 1985 Joe Farman, Brian Gardiner and Jonathan Shanklin of the British Antarctic Survey reported that ozone over Antarctica in spring had fallen by a third or more since the 1970s: the **ozone hole**. Satellite records confirmed it.

The world moved fast. On 16 September 1987 countries signed the **[[Montreal Protocol]]**, agreeing to cut CFCs, later to end them. It has been strengthened many times and every country in the UN has joined it. Developed countries stopped making CFCs by 1996; developing countries, including India, by 2010. Molina, Rowland and Paul Crutzen shared the 1995 Nobel Prize in Chemistry. Scientists now expect the ozone layer to return to its 1980 state around the middle of this century (about the 2060s over Antarctica).

```ng-explain
id: h05-explain-ozone
prompt: In three lines, explain why a refrigerant that is completely harmless in your kitchen could still destroy ozone 25 km up.
lines: 3
```

**In one breath:** Molina and Rowland (1974) showed CFCs reach the stratosphere where UV frees chlorine that destroys ozone in a chain; Farman's team found the Antarctic ozone hole (1985); the Montreal Protocol (16 September 1987) phased CFCs out, and the ozone layer is slowly healing.

## From ozone to climate: HCFCs, HFCs and Kigali

The first replacements were **HCFCs**, such as HCFC-22 (R-22), the [[refrigerant]] in most Indian air conditioners for decades. Their hydrogen lets most of them break down in the lower air, the [[troposphere]], so they harm ozone far less, but not zero, and they too are being phased out (in India by 2030).

Next came **[[HFCs|hydrofluorocarbon]]**, such as R-134a in car air conditioners and fridges and R-410A in split ACs. They contain no chlorine, so they do not harm ozone at all. But they are powerful **greenhouse gases**, adding to the [[greenhouse effect]]. To compare gases, scientists use the **[[global warming potential]]** (GWP): how much heat one kilogram of a gas traps over 100 years, compared with one kilogram of $\ce{CO2}$.

:::formula CO₂-equivalent of a refrigerant charge
$m_{\ce{CO2}\text{-eq}} = m \times \text{GWP}$

Use: climate effect if a charge of mass $m$ leaks. Slip: GWP is per kilogram, so multiply by kilograms.
:::

```ng-fill
id: h05-gwp-table
title: Refrigerants and their GWP (100-year values)
cols: Refrigerant | Type | GWP
row: R-22 | HCFC | [[1810]]
row: R-410A | HFC blend | [[2088]]
row: R-134a | HFC | [[1430]]
row: R-32 | HFC | [[675]]
row: R-290 (propane) | natural | [[3]]
row: R-744 ($\ce{CO2}$) | natural | [[1]]
```

```ng-numerical
id: h05-leak-co2e
title: What does a leaking split AC cost the climate?
question: A split AC holds {{m}} kg of R-410A (GWP 2088). If the whole charge leaks, how many tonnes of $\ce{CO2}$ is that equal to? And how many if the same AC used {{m}} kg of R-32 (GWP 675) instead?
var: m | 0.8 | 2.0 | 0.2
let: a = m*2088/1000
let: b = m*675/1000
answer: a
unit: t CO₂-eq
dp: 2
tol: 1
step: R-410A: $m\times\text{GWP} = {{m}}\times2088 = {{m*2088:0}}$ kg $=$ **{{a:2}} t CO₂-eq**
step: R-32: ${{m}}\times675 = {{m*675:0}}$ kg $= {{b:2}}$ t CO₂-eq
step: About a third: one reason R-32 replaced R-410A in many Indian ACs
```

On 15 October 2016, in Kigali, Rwanda, the countries of the Montreal Protocol agreed the **[[Kigali Amendment]]**: HFCs will be cut step by step everywhere. Rich countries started in 2019. India (in a group with a later start) freezes its HFC use in 2028 and cuts it in steps from 2032 to 2047. That is why your next AC may use R-32 or R-290, and why the old **[[natural refrigerants|natural-refrigerant]]** (ammonia, $\ce{CO2}$, hydrocarbons) are back.

```ng-fill
id: h05-cfc-hcfc-hfc
title: Three generations of fluorinated refrigerants
cols: Type | Ozone harm | Treaty
row: CFC (R-12) | [[high]] | Montreal, 1987
row: HCFC (R-22) | [[low]] | Montreal; India ends by 2030
row: HFC (R-410A) | [[none, but high GWP]] | [[Kigali, 2016]]
```

**In one breath:** HCFCs (R-22) harmed ozone less; HFCs (R-134a, R-410A) do not harm ozone but are strong greenhouse gases measured by GWP; the Kigali Amendment (2016) phases HFCs down (India: freeze 2028, cuts from 2032), so low-GWP and natural refrigerants are returning.

## Smarter machines: scrolls, inverters and VRF

The oil crisis of 1973 made every kilowatt-hour count, and [[energy efficiency ratio]] figures started to matter to buyers. Engineers attacked the biggest waste in a typical machine: the [[compressor]] running flat out and then switching off.

**Better compressors.** The **scroll compressor**, two interleaved spirals, one orbiting inside the other, was patented by the French engineer Léon Creux in 1905, but it could only be made accurately enough with modern machine tools. Mass production started in the 1980s. Scrolls have few moving parts and are quiet and efficient, and they now sit in most home ACs.

**Variable speed.** An ordinary AC compressor is either on or off, so the room swings around the set point. An **[[inverter compressor]]** uses electronics to change the motor's speed and runs slowly when only a little cooling is needed.

<aside class="discovery"><span class="discovery__kicker">Discovery · Japan, 1980 to 1981</span><b class="discovery__title">The first inverter air conditioners</b><p>Toshiba put the first split air conditioners with inverter-driven compressors on sale in Japan: a model for shops and offices in December 1980 and one for homes in December 1981. Power electronics, then new, let the compressor speed follow the load. The IEEE now lists it as an engineering milestone.</p><p class="discovery__why"><b>Why it matters here:</b> Running slowly most of the time is far more efficient than starting and stopping; it also holds [[humidity]] steadier. Most split ACs sold in India today are inverter models.</p></aside>

```ng-figure
id: h05-onoff-vs-inverter
title: Room temperature with an on–off AC and an inverter AC
svg:
<svg viewBox="0 0 340 200" role="img" aria-label="Graph: on-off AC makes a saw-tooth room temperature; inverter AC holds a nearly flat line" fill="none" stroke="currentColor" stroke-width="2">
<path d="M40,20 V170 H330"/>
<path d="M40,95 H330" stroke-dasharray="4 4" stroke-width="1"/>
<path class="u" d="M40,60 L70,130 L100,70 L130,130 L160,70 L190,130 L220,70 L250,130 L280,70 L310,130"/>
<path d="M40,60 Q80,100 120,96 T330,95" stroke="#E0B400" stroke-width="3"/>
<text x="4" y="98" font-size="11" fill="currentColor" stroke="none">set</text>
<text x="240" y="188" font-size="11" fill="currentColor" stroke="none">time</text>
<text x="44" y="16" font-size="11" fill="currentColor" stroke="none">room temperature</text>
<text x="210" y="152" font-size="11" fill="currentColor" stroke="none">on–off: saw-tooth</text>
<text x="196" y="48" font-size="11" fill="currentColor" stroke="none">inverter: steady</text>
</svg>
caption: The on–off machine overshoots and undershoots the set point; the inverter slows down and holds it.
part: 130, 130 | On–off swing | Compressor stops; the room warms until it starts again.
part: 250, 95 | Inverter line | Compressor runs slowly and steadily near the set point.
part: 40, 135 | Set-point line | The temperature chosen on the remote.
```

**One outdoor unit, many rooms.** In 1982 Daikin launched **VRV** (variable refrigerant volume), now called **VRF**: one outdoor unit with an inverter compressor feeds refrigerant to many indoor units, each controlled separately. It suits offices, hotels and hospitals that used to need large chillers and ducts.

**Smarter control.** A [[thermostat]] became programmable in the 1980s and "learning" smart thermostats, such as the Nest of 2011, adjust themselves to people's habits. Big buildings now run building management systems that watch thousands of sensors.

```ng-mnemonic
id: h05-sivs
title: Four steps to smarter machines
trick: **S-I-V-S**: "**S**ave **I**ndia's **V**ery **S**ummers"
meaning: **S**croll compressors (1980s), **I**nverters (Toshiba 1980–81), **V**RF (Daikin 1982), **S**mart thermostats (2010s).
prompt: Name the four advances that made AC more efficient after 1973, with dates.
```

**In one breath:** after the 1973 oil crisis, scroll compressors (patented 1905, mass-produced in the 1980s), inverter ACs (Toshiba 1980–81), VRF (Daikin 1982) and smart controls made cooling far more efficient by matching the machine to the load.

## India's cooling story

India is one of the hottest large countries, with a fast-growing [[urban heat island]] problem in its cities, and its cooling demand is growing faster than almost anywhere. A few landmarks:

- **2006:** the Bureau of Energy Efficiency (BEE) begins **star labels** for room ACs, first voluntary, later compulsory. The rating now uses ISEER, a seasonal efficiency figure based on Indian temperatures.
- **2015:** GIFT City in Gujarat opens India's first **[[district cooling]]** plant (first phase about 10 000 TR), with a chilled-water storage tank charged at night, using water's [[thermal mass]].
- **March 2019:** India becomes one of the first countries with a national **India Cooling Action Plan**, looking twenty years ahead at buildings, cold chains, transport and refrigerants, aiming for [[sustainable]] cooling for all.
- **1 January 2020:** all new room ACs must come set to a default of **24 °C**, because every degree lower costs several per cent more electricity.

```ng-numerical
id: h05-default-24
title: What the 24 °C default saves
question: An AC uses {{E}} kWh a night at a setting of {{T}} °C. Assume each degree raised saves about 6 % of the energy. How much does it use at 24 °C?
var: E | 6 | 12 | 1
var: T | 18 | 22 | 1
let: n = 24 - T
answer: E*pow(0.94, n)
unit: kWh
dp: 1
tol: 2
step: Degrees raised: $24 - {{T}} = {{n}}$
step: Energy at 24 °C: ${{E}}\times0.94^{ {{n}} }$
step: About **{{E*pow(0.94,n):1}} kWh**, a saving of {{E - E*pow(0.94,n):1}} kWh a night (6 % per degree is a rule of thumb)
```

**In one breath:** India's BEE star labels (from 2006), the GIFT City district cooling plant (2015), the India Cooling Action Plan (2019) and the 24 °C default for new ACs (2020) are its main steps towards efficient cooling.
