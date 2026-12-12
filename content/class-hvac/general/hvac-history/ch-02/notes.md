# Ch 2 · Ice, evaporation and the science of cold

Between about 1600 and 1850 three things happened that turned cooling from a craft into a science. People learned to **measure** hot and cold with thermometers. Scientists discovered that a liquid boiling under low pressure **makes cold on demand**. And merchants built a worldwide **trade in natural ice**, which showed how much people would pay for cold. By 1850 every idea needed for a refrigerating machine was on paper. This chapter tells that story, and it is the bridge from the yakhchal of Chapter 1 to the machines of Chapter 3.

:::tip You need from earlier
- Boiling point falls when pressure falls (Class 11 Physics, Thermal Properties of Matter)
- Latent heat and $Q = mL$, $Q = mc\Delta T$ (Class 11 Physics, Thermal Properties of Matter)
- Heat engines and efficiency (Class 11 Physics, Thermodynamics)
- Evaporation and the old cooling tricks (Chapter 1 of this book)
:::

## Measuring hot and cold

You cannot study cold until you can measure it. Around 1593 Galileo built a **thermoscope**: a glass bulb with a long neck dipped in water. As the air in the bulb warmed or cooled, the water level in the neck moved. It showed *changes* but had no scale, and it also moved when the air pressure changed.

The sealed liquid-in-glass thermometer came from the court of Grand Duke Ferdinand II in Florence in the 1650s. Then Daniel Gabriel Fahrenheit, an instrument maker in Amsterdam who cared about [[precision]], made reliable mercury thermometers from 1714 and published his scale in 1724. In 1742 the Swedish astronomer Anders Celsius proposed a scale with 100 steps between the freezing and boiling points of water, though he put 100 at freezing and 0 at boiling; it was turned the right way round soon after his death.

With thermometers that agreed with each other, scientists could finally ask exact questions: how cold does evaporation make something? How much heat does ice take to melt?

```ng-numerical
id: h02-fahrenheit-to-celsius
title: Reading an old American ice record
question: An 1850s ice-trade report gives a cold-store temperature of {{F}} °F. What is that in °C?
var: F | 14 | 50 | 2
answer: (F-32)*5/9
unit: °C
dp: 1
tol: 1
step: $T_C = \dfrac{5}{9}(T_F - 32)$
step: $T_C = \dfrac59({{F}} - 32)$
step: $T_C =$ **{{(F-32)*5/9:1}} °C**
```

**In one breath:** Galileo's thermoscope (about 1593) showed changes; sealed thermometers (Florence, 1650s), Fahrenheit's mercury thermometer (1714, scale 1724) and Celsius's 100-step scale (1742) let scientists measure cold exactly.

## Cold from evaporation: Cullen, Franklin and Black

Everyone knew that wet skin feels cold in a breeze. The step forward was to make it strong enough to freeze water.

<aside class="discovery"><span class="discovery__kicker">Discovery · Glasgow, 1755</span><b class="discovery__title">Cullen boils ether in a vacuum and makes ice</b><p>William Cullen, a professor of medicine and chemistry at Glasgow, put a vessel of diethyl ether under the glass bell of an air pump and pumped the air away, leaving a partial [[vacuum]]. With the pressure lowered, the ether boiled hard at room temperature, drawing its [[latent heat]] from its surroundings so fast that water in contact with the vessel froze. He published the work in 1756 as an essay on the cold produced by evaporating fluids. It was the first known artificial [[refrigeration]], though it stayed a laboratory curiosity.</p><p class="discovery__why"><b>Why it matters here:</b> Lower the pressure and a liquid boils at a lower temperature, taking its latent heat from whatever it touches. Every refrigerator's evaporator does exactly this.</p></aside>

```ng-steps
id: h02-cullen-experiment
title: Cullen's experiment, step by step
svg:
<svg viewBox="0 0 330 210" fill="none" stroke="currentColor" stroke-width="2">
<path d="M40,170 H220"/>
<path d="M60,170 V80 Q60,40 130,40 Q200,40 200,80 V170"/>
<path d="M200,120 H260 V60 H290" />
<rect x="285" y="40" width="30" height="60"/>
<rect x="100" y="120" width="60" height="50"/>
<g data-step="1"><path class="flow u" d="M180,100 H250 V70 H285"/><text x="214" y="150" font-size="11" fill="currentColor" stroke="none">air pumped out</text></g>
<g data-step="2"><path d="M110,118 q6,-12 0,-24 M130,118 q6,-12 0,-24 M150,118 q6,-12 0,-24" stroke="#E0B400"/><text x="84" y="70" font-size="11" fill="currentColor" stroke="none">ether boils</text></g>
<g data-step="3"><rect class="uf" x="104" y="150" width="52" height="18" opacity="0.5"/><text x="96" y="192" font-size="11" fill="currentColor" stroke="none">water freezes</text></g>
</svg>
step: **The air pump lowers the pressure** inside the glass bell over a dish of ether.
step: **At low pressure the ether boils** at room temperature, and boiling needs latent heat.
step: **The heat is taken from the dish and the water touching it**, so the water cools until it freezes.
```

In 1758 Benjamin Franklin and the chemist John Hadley tried something similar in Cambridge, England. They wetted the bulb of a mercury thermometer with ether again and again, blowing on it with bellows to speed up evaporation. On a warm summer day the thermometer fell to about −14 °C (7 °F) and a thin layer of ice formed on the bulb. Franklin wrote that a person might in principle be frozen to death on a summer's day this way.

<aside class="side-note"><b>Side note:</b> Cullen's student Joseph Black, working in Glasgow around 1761, showed that melting ice soaks up a large amount of heat without getting any warmer. He called it "latent" (hidden) heat, and it explains why [[evaporation]] and melting take so much energy. It is the number every cooling calculation in this book uses.</aside>

```ng-numerical
id: h02-ether-to-freeze
title: How much ether to freeze a cup of water?
question: Ether evaporating takes about 360 kJ of heat per kg. How much ether must evaporate to cool {{m}} g of water from {{T}} °C to 0 °C and then freeze it? ($c = 4.18$ kJ/kg K, $L_f = 334$ kJ/kg)
var: m | 50 | 250 | 50
var: T | 10 | 30 | 5
let: Q = m/1000*(4.18*T + 334)
answer: Q/360*1000
unit: g
dp: 0
tol: 2
step: Heat to remove: $Q = m(c\Delta T + L_f) = {{m/1000:3}}\,(4.18\times{{T}} + 334) = {{Q:2}}$ kJ
step: Ether needed: $m_e = \dfrac{Q}{360}$
step: $m_e \approx$ **{{Q/360*1000:0}} g** of ether, more than the water itself: cold this way was costly
```

**In one breath:** Cullen (Glasgow, 1755) made ice by boiling ether under an air pump; Franklin and Hadley (1758) froze water on a thermometer bulb with evaporating ether; Black (about 1761) explained latent heat. Low pressure plus evaporation equals cold.

## The ice trade: winter sold by the tonne

While scientists experimented, a Boston merchant was turning winter into money. In 1806 Frederic Tudor shipped ice cut from New England ponds to the Caribbean island of Martinique. People laughed and much of it melted, but he kept going. He learned to pack ice in sawdust, a cheap [[insulator]], to build insulated [[ice houses|ice-house]] at each port, and to cut regular blocks. From 1825 the horse-drawn ice plough invented by his supplier Nathaniel Wyeth cut ponds into neat grids, so blocks stacked tightly and melted less.

Even the word "refrigerator" comes from this age: in 1803 a Maryland farmer, Thomas Moore, used it for his insulated box that kept butter cold on the way to market.

<aside class="discovery"><span class="discovery__kicker">Discovery · Boston to Calcutta, 1833</span><b class="discovery__title">American ice reaches India</b><figure><img src="content/class-hvac/general/hvac-history/ch-02/art/calcutta-ice-house.jpg" alt="Old hand-coloured photograph of a large plain building with a domed roof and tall trees, the ice house in Calcutta" loading="lazy" width="200"><figcaption>The Ice House, Calcutta. Hand-coloured photograph by Frederick Fiebig, 1851. Public domain, via Wikimedia Commons.</figcaption></figure><p>In May 1833 the ship <em>Tuscany</em> was loaded in Boston with about 180 tonnes of pond ice packed in sawdust. After a four-month voyage across the equator it reached Calcutta in September with roughly 100 tonnes still frozen. The city's British residents were astonished; a proper ice house was soon built, and Madras got one in 1842 (it still stands, as Vivekananda House). For about thirty years American ice was sold in Indian ports, until ice-making machines made it cheaper to freeze water locally.</p><p class="discovery__why"><b>Why it matters here:</b> The trade proved there was a huge market for cold, and that insulation decides how much of it survives. Both ideas pushed inventors towards machines.</p></aside>

```ng-numerical
id: h02-ice-voyage
title: How much ice survives the voyage?
question: A ship leaves Boston with {{M}} tonnes of ice. On a {{d}}-day voyage the hold loses ice at an average {{r}} tonnes per day. What percentage of the ice arrives?
var: M | 150 | 250 | 10
var: d | 100 | 140 | 10
var: r | 0.4 | 0.8 | 0.1
let: left = M - r*d
answer: left/M*100
unit: %
dp: 0
tol: 2
step: Ice lost: $r\,d = {{r}}\times{{d}} = {{r*d:0}}$ t
step: Ice left: ${{M}} - {{r*d:0}} = {{left:0}}$ t
step: Fraction: $\dfrac{ {{left:0}} }{ {{M}} }\times100 =$ **{{left/M*100:0}} %**
```

```ng-compare
id: h02-natural-vs-machine-ice
title: Natural ice vs machine ice
cols: Natural ice (to about 1870) | Machine ice (from about 1870)
row: Source | ponds and lakes cut in winter | water frozen by a refrigerating machine, any time
row: Depends on | a cold winter and a long voyage | fuel or power, and a machine
row: Cleanliness | pond water, sometimes dirty | can be made from clean water
row: In India | shipped from Boston, 1833 onwards | local ice factories in port cities by the late 1800s
```

**In one breath:** Frederic Tudor's ice trade (from 1806) shipped New England pond ice around the world, reaching Calcutta in 1833 with about 100 of 180 tonnes left; ice houses, sawdust packing and Wyeth's ice plough made it work, and showed the value of cold.

## The ideas that made machines possible

Cullen's ether boiled away into the air and was lost. To make cold continuously you must **catch the vapour and use it again**. The man who first drew that idea was an American engineer, Oliver Evans. In a book of 1805 he described a closed machine: ether would boil under vacuum to make cold, a pump, today's [[compressor]], would squeeze the vapour, the squeezed vapour would turn back to liquid, and the liquid would return to boil again. He never built it or took out a [[patent]], but it is the **[[vapour-compression cycle]]** used by almost every air conditioner today.

```ng-figure
id: h02-closed-cycle
title: The closed cycle Evans imagined
svg:
<svg viewBox="0 0 340 220" role="img" aria-label="Closed loop: evaporator at low pressure, compressor, condenser at high pressure, return valve" fill="none" stroke="currentColor" stroke-width="2">
<rect x="40" y="150" width="110" height="40" rx="6" class="u"/>
<rect x="190" y="30" width="110" height="40" rx="6" stroke="#E0B400"/>
<circle cx="245" cy="120" r="22"/>
<path d="M150,170 H245 V142"/>
<path d="M245,98 V70"/>
<path d="M190,50 H95 V100"/>
<path d="M85,110 l20,0 l-20,20 l20,0 z"/>
<path d="M95,130 V150"/>
<text x="52" y="210" font-size="11" fill="currentColor" stroke="none">evaporator: cold</text>
<text x="186" y="22" font-size="11" fill="currentColor" stroke="none">condenser: heat out</text>
<text x="274" y="124" font-size="11" fill="currentColor" stroke="none">pump</text>
<text x="10" y="96" font-size="11" fill="currentColor" stroke="none">valve</text>
</svg>
caption: Liquid boils at low pressure (cold), the pump squeezes the vapour, it condenses at high pressure (giving out heat) and returns through a valve.
part: 95, 170 | Evaporator | Liquid boils at low pressure, taking heat: the cold side.
part: 245, 120 | Pump (compressor) | Squeezes the vapour to a high pressure.
part: 245, 50 | Condenser | High-pressure vapour gives out heat and turns back to liquid.
part: 95, 120 | Valve | Drops the liquid back to low pressure.
```

```ng-draw
id: h02-draw-closed-cycle
title: Draw the closed cycle from memory
svg: ref: notes#h02-closed-cycle
time: 3
```

Two more ideas came from Europe. In 1823 Michael Faraday in London turned chlorine gas into a liquid by heating a compound of it in one arm of a sealed, bent glass tube while the other arm was cooled: the gas's own pressure squeezed it into a liquid. He noticed that when such a liquid was allowed to boil back into gas, it became very cold. **Gases can be liquefied by pressure, and liquids absorb heat when they boil**: the two halves of the cycle.

<aside class="discovery"><span class="discovery__kicker">Discovery · Paris, 1824</span><b class="discovery__title">Carnot asks how much work heat can do</b><figure><img src="content/class-hvac/general/hvac-history/ch-02/art/sadi-carnot.jpg" alt="Oil portrait of a young man in a dark uniform with a high collar, Sadi Carnot as a student" loading="lazy" width="200"><figcaption>Sadi Carnot at about 17, in the uniform of the École Polytechnique. Portrait by Louis-Léopold Boilly, 1813. Public domain, via Wikimedia Commons.</figcaption></figure><p>Sadi Carnot, a 28-year-old French engineer, published a short book on the motive power of fire. He showed that any engine working between a hot body and a cold one has a top limit to its [[thermal efficiency]], set only by the two temperatures. He died of cholera eight years later and the book was nearly forgotten, until Clapeyron, Kelvin and Clausius built thermodynamics on it.</p><p class="discovery__why"><b>Why it matters here:</b> Run Carnot's [[heat engine]] backwards and it pumps heat from cold to hot, like a [[heat pump]]. His limit becomes the best possible [[COP|coefficient-of-performance]] of every refrigerator and heat pump.</p></aside>

```ng-mnemonic
id: h02-ebcp
title: The closed cycle in four words
trick: **E**very **B**oy **C**an **P**lay: **E**vaporate, **B**oost, **C**ondense, **P**ass back
meaning: **E**vaporate at low pressure (cold), **B**oost the pressure with a pump, **C**ondense at high pressure (heat out), **P**ass back through a valve.
prompt: Name the four steps of the closed vapour-compression cycle in order.
```

```ng-mnemonic
id: h02-dates-ladder
title: Five dates that built the cycle
trick: **55 · 05 · 23 · 24 · 34**: "Cullen cools, Evans draws, Faraday squeezes, Carnot limits, Perkins builds"
meaning: 1755 Cullen's vacuum ice; 1805 Evans's closed-cycle design; 1823 Faraday liquefies gases; 1824 Carnot's limit; 1834 Perkins's working machine (Chapter 3).
prompt: Give the five dates from Cullen to Perkins and what each person did.
```

```ng-explain
id: h02-explain-closed
prompt: In three lines, explain why Cullen's experiment could not cool a room for a whole summer, and what Evans added.
lines: 3
```

**In one breath:** Evans (1805) designed a closed cycle that catches the vapour, compresses it, condenses it and reuses it; Faraday (1823) liquefied gases by pressure and saw them cool as they boiled; Carnot (1824) set the limit on turning heat into work, which also limits every refrigerator.
