# Ch 3 · Machines that make cold

By 1830 the ideas were ready: boil a liquid at low pressure to make cold, then catch, compress and condense the vapour so it can be used again. What was missing was someone to build the machine, make it reliable and find customers. Over the next hundred years inventors in Britain, the United States, Australia, France and Germany did exactly that. Breweries, meat ships and ice factories came first; the home fridge arrived only in the 1910s and 1920s. The century ends with a "miracle" refrigerant that seemed perfectly safe, and that story leads straight to Chapter 5.

:::tip You need from earlier
- The closed cycle: evaporate, compress, condense, expand (Chapter 2 of this book)
- Adiabatic expansion cools a gas: $TV^{\gamma-1}$ = constant (Class 11 Physics, Thermodynamics)
- Latent heat and $Q = mL$ (Class 11 Physics, Thermal Properties of Matter)
- Ammonia is very soluble in water (Class 12 Chemistry, The p-Block Elements, in the old book)
:::

## The first working machines: Perkins, Gorrie and Harrison

**Jacob Perkins**, an American inventor living in London, took out a British [[patent]] in August 1834 for a machine to make ice and cool liquids. It was Evans's closed cycle made real: ether boiled at low pressure in a coil sitting in water, a hand-worked pump drew off the vapour and pressed it into a condenser, and the liquid ether returned through a valve. His mechanic, John Hague, built a working model that made a small amount of ice. Nobody bought one, but the [[vapour-compression cycle]] had worked for the first time.

In Florida, the doctor **John Gorrie** had a different motive. In the hot, [[humid|humidity]] town of Apalachicola his patients were dying of fever, and he believed cool air would help them. In the 1840s he cooled his hospital rooms with air blown over ice hung from the ceiling. Ice had to come by ship from the north, so he designed a machine to make it.

<aside class="discovery"><span class="discovery__kicker">Discovery · Apalachicola, Florida, 1851</span><b class="discovery__title">A doctor patents an ice machine</b><figure><img src="content/class-hvac/general/hvac-history/ch-03/art/gorrie-patent.jpg" alt="Line drawing from a patent: a wooden frame on a brick base holding pumps, cylinders and a large flywheel" loading="lazy" width="200"><figcaption>Figure 1 of John Gorrie's ice machine, US Patent 8080, 6 May 1851. Public domain, via Wikimedia Commons.</figcaption></figure><p>Gorrie's machine used no special liquid at all, only air. A pump, driven by a horse, water, wind or steam, squeezed air, which got hot; water carried that heat away; then the air was let expand in a cylinder, almost [[adiabatically|adiabatic]], where it cooled far below freezing and chilled brine around cans of water. He won a US patent in May 1851. His financial backer died, critics mocked "manufactured ice", and Gorrie died in 1855 without selling a machine.</p><p class="discovery__why"><b>Why it matters here:</b> His was an air cycle, the same idea that cools aircraft cabins today. And he wanted cold for comfort and health, not just for ice: an early dream of air conditioning.</p></aside>

```ng-steps
id: h03-gorrie-air-cycle
title: How Gorrie's air cycle made cold
svg:
<svg viewBox="0 0 340 200" fill="none" stroke="currentColor" stroke-width="2">
<rect x="20" y="70" width="70" height="60" rx="6"/>
<rect x="135" y="70" width="70" height="60" rx="6" class="u"/>
<rect x="250" y="70" width="70" height="60" rx="6"/>
<path d="M90,100 H135 M205,100 H250"/>
<text x="26" y="62" font-size="11" fill="currentColor" stroke="none">compressor</text>
<text x="140" y="62" font-size="11" fill="currentColor" stroke="none">water cooler</text>
<text x="256" y="62" font-size="11" fill="currentColor" stroke="none">expander</text>
<g data-step="1"><text x="30" y="155" font-size="12" fill="currentColor" stroke="none">hot, high p</text><path d="M40,95 h30 M40,105 h30" stroke="#E0B400"/></g>
<g data-step="2"><path class="flow u" d="M150,170 V135 M190,135 V170"/><text x="140" y="190" font-size="11" fill="currentColor" stroke="none">water takes heat</text></g>
<g data-step="3"><text x="250" y="155" font-size="12" fill="currentColor" stroke="none">very cold air</text><path class="flow u" d="M320,100 H335"/></g>
</svg>
step: **Air is compressed**: work is done on it, so it becomes hot and high-pressure.
step: **Water carries the heat away**, bringing the compressed air back near room temperature.
step: **The air expands in a cylinder**, doing work on a piston, and comes out far colder than it went in; it chills brine around cans of water, which freeze.
```

```ng-numerical
id: h03-air-expansion
title: How cold does expanding air get?
question: Compressed air at {{T1}} K expands in Gorrie's cylinder from {{r}} atmospheres to 1 atmosphere without heat exchange ($\gamma = 1.4$). Find its temperature after expansion, $T_2 = T_1 / r^{0.2857}$.
var: T1 | 295 | 310 | 5
var: r | 2 | 5 | 0.5
let: T2 = T1/pow(r, 0.2857)
answer: T2
unit: K
dp: 0
tol: 1
step: For adiabatic expansion: $\dfrac{T_2}{T_1} = \left(\dfrac{p_2}{p_1}\right)^{(\gamma-1)/\gamma} = r^{-0.2857}$
step: $T_2 = \dfrac{ {{T1}} }{ {{r}}^{0.2857} }$
step: $T_2 \approx$ **{{T2:0}} K** ({{T2-273:0}} °C): cold enough to freeze water
```

Meanwhile in Australia, **James Harrison**, a Scottish-born newspaper owner in Geelong, Victoria, noticed that ether used to clean printing type left the metal cold. He built an ether vapour-compression ice machine on the Barwon River in 1851, took out a Victorian patent in 1855 and a London one in 1856, and built machines for a brewery and for ice-making. In 1873 he tried to send frozen beef to Britain on the sailing ship *Norfolk*, cooled by stored ice; the ice ran out and the meat spoiled. He was ruined, but he was right that meat could cross the world frozen.

**In one breath:** Perkins (London, 1834) built the first working vapour-compression machine; Gorrie (Florida, patent 1851) made ice with an air cycle to cool fever patients; Harrison (Geelong, 1850s) built practical ether ice machines for breweries. All three struggled to sell them.

## Absorption, ammonia and the brewers

Compression needs a strong engine. The French brothers **Edmond and Ferdinand Carré** found a way to make cold from **heat** instead. Edmond built a machine in 1850 using water as the [[refrigerant]] and sulphuric acid to soak up its vapour. Ferdinand went further, using **ammonia** dissolved in water, and patented his [[absorption refrigeration]] machine in France in 1859 and in the United States in 1860. Heating the ammonia solution drove out ammonia gas under pressure; the gas condensed, boiled in the cold coil, and was soaked back up by water, ready to be heated again. A small flame or a steam pipe did the work of the [[compressor]].

The American Civil War (1861–65) cut the southern states off from northern ice, and machine ice took its place: by 1865 New Orleans was making its own ice with Carré machines.

```ng-compare
id: h03-compression-vs-absorption
title: Compression vs absorption
cols: Vapour compression (Perkins, Linde) | Absorption (Carré)
row: Driven by | work: a pump or compressor | heat: a flame, steam or waste heat
row: Moving parts | compressor | almost none (small pump, or none at all)
row: Classic fluids | ether, then ammonia, later CFCs and HFCs | ammonia–water; later water–lithium bromide
row: Where it wins | efficient, compact | where heat is free or silence matters
```

The biggest early customers were **brewers**. Lager beer must ferment and age cold, so breweries depended on winter ice. In Munich, the engineer **Carl von Linde** set out to design a refrigerating machine properly, using thermodynamics rather than trial and error.

<aside class="discovery"><span class="discovery__kicker">Discovery · Munich, 1873 to 1876</span><b class="discovery__title">Linde engineers cold for a brewery</b><figure><img src="content/class-hvac/general/hvac-history/ch-03/art/carl-von-linde.jpg" alt="Old black-and-white photograph of a young man with a beard and a dark jacket, Carl von Linde" loading="lazy" width="200"><figcaption>Carl von Linde in 1868. Photographer unknown. Public domain, via Wikimedia Commons.</figcaption></figure><p>Carl von Linde, a professor at the Munich Polytechnic, calculated which design and which fluid would give the most cold for the least coal. His first machine, built in 1873 for the Spaten brewery, used methyl ether. In 1876 he built a far more reliable machine using ammonia, with carefully sealed compressor glands. He founded his own company in 1879, and within a few years his machines were cooling breweries, slaughterhouses and cold stores across Europe. In 1895 he went on to liquefy air.</p><p class="discovery__why"><b>Why it matters here:</b> Linde turned refrigeration into engineering: design from thermodynamics, then test. Ammonia (R-717), a [[natural refrigerant]], is still the main refrigerant in big industrial plants.</p></aside>

```ng-mnemonic
id: h03-carre-heat
title: Which machine runs on heat?
trick: **Carré cares about heat**: the C-machine runs on a flame
meaning: Carré's absorption machine is driven by **heat** (flame, steam); Perkins's and Linde's compression machines are driven by **work** (a compressor).
prompt: Which early refrigerating machine was driven by heat instead of a compressor?
```

**In one breath:** the Carré brothers made cold from heat with absorption machines (ammonia–water patent, 1859–60), which kept the US South in ice in the Civil War; Linde designed efficient ammonia compression machines for breweries (1873–76) and made refrigeration an engineering science.

## Cold across the oceans

Argentina, Australia and New Zealand had huge herds and few people; Europe had many people and little land. Frozen meat could join them, if it survived a voyage of three months through the tropics. After Harrison's *Norfolk* failed in 1873, the French engineer Charles Tellier fitted the ship *Frigorifique* with a refrigerating machine and in 1876–77 carried chilled meat between France and Argentina. In 1877–78 the *Paraguay*, cooled by a Carré ammonia machine, carried frozen meat from Argentina to France.

The voyage that changed farming was the *Dunedin*. In February 1882 it sailed from New Zealand with a steam-driven Bell-Coleman air-cycle machine (Gorrie's idea, improved) and about 4300 frozen sheep carcasses, plus lamb, butter and game. Ninety-eight days later it reached London, and the meat sold well. Within a few years frozen-meat ships were a whole new industry, and the **cold chain**, keeping food cold from farm to plate, had begun.

```ng-numerical
id: h03-dunedin-heat
title: Heat leaking into a meat hold
question: A ship's insulated hold gains heat at {{P}} kW through its walls. How much heat (in GJ) must the refrigerating machine remove over a {{d}}-day voyage, just to stop the meat warming?
var: P | 5 | 20 | 1
var: d | 80 | 110 | 5
let: Q = P*d*24*3600/1e6
answer: Q
unit: GJ
dp: 1
tol: 2
step: Time: $t = {{d}}\times24\times3600$ s
step: $Q = Pt = {{P}}\times10^3\times{{d*24*3600}}$ J
step: $Q \approx$ **{{Q:1}} GJ**: about as much heat as melting {{Q*1e6/334/1000:0}} tonnes of ice
```

**In one breath:** after the *Norfolk* failed (1873), the *Frigorifique* (1876–77), the *Paraguay* (1877–78) and above all the *Dunedin* (1882, New Zealand to London in 98 days) proved frozen meat could cross the world: the start of the cold chain.

## Fridges come home, and the search for a safe refrigerant

Homes in 1900 kept food in an **icebox**: a wooden cabinet lined with tin or zinc, with a block of ice delivered every few days. Electric household refrigerators appeared in the 1910s: the DOMELRE (1913, Chicago) sat on top of an icebox; Kelvinator sold home units from 1918, and Frigidaire soon after. In 1927 General Electric's **Monitor-Top** put a sealed compressor in a drum on top of the cabinet. It was reliable and sold by the hundreds of thousands.

But the refrigerants were dangerous. Home machines used **ammonia**, **sulphur dioxide** or **methyl chloride**: toxic, and in some cases flammable. Leaks in the 1920s killed people in their homes, and newspapers ran the stories.

Two kinds of answer appeared. One was to remove moving parts that could leak. In 1922 two Swedish students, Baltzar von Platen and Carl Munters, invented an absorption fridge with no moving parts at all, sold by Electrolux; it is still used in hotel minibars and caravans. In Berlin, Albert Einstein and his former student Leo Szilard, moved by a report of a family killed by a leaking fridge, designed their own absorption fridge with no moving parts and patented it (the US patent was granted in 1930).

The other answer was to find a **safe fluid**.

<aside class="discovery"><span class="discovery__kicker">Discovery · Dayton, Ohio, 1928 to 1930</span><b class="discovery__title">The "miracle" refrigerant</b><p>Frigidaire, then part of General Motors, asked the chemist Thomas Midgley Jr. for a refrigerant that was non-toxic, non-flammable and boiled at the right temperature. With Albert Henne and Robert McNary he looked across the periodic table, settled on fluorine, and in 1928 made dichlorodifluoromethane: CFC-12, later sold as Freon-12. At a chemistry meeting in 1930 Midgley breathed in a lungful of it and gently blew out a candle, to show it was neither poisonous nor flammable.</p><p class="discovery__why"><b>Why it matters here:</b> [[Chlorofluorocarbons|chlorofluorocarbon]] made home fridges and air conditioners safe enough for everyone. Fifty years later they were found to destroy the [[ozone layer]] (Chapter 5).</p></aside>

```ng-fill
id: h03-refrigerant-eras
title: Refrigerants of the first century
cols: Refrigerant | Used from | Its problem
row: Ether | 1834 (Perkins), 1850s (Harrison) | [[highly flammable]]
row: Ammonia (R-717) | 1870s (Carré, Linde) | [[toxic; needs a well-sealed machine]]
row: Sulphur dioxide, methyl chloride | 1900s–1920s home fridges | [[toxic; deadly leaks]]
row: CFC-12 | 1930 onwards | [[destroys stratospheric ozone]]
```

```ng-mnemonic
id: h03-four-eras
title: The first four refrigerant eras
trick: **E-A-S-C**: "Every Ammonia System Changed"
meaning: **E**ther (1830s–50s), **A**mmonia (from the 1870s), **S**ulphur dioxide and methyl chloride (early home fridges), **C**FC-12 (from 1930).
prompt: Name the four refrigerant eras from Perkins to Midgley.
```

```ng-explain
id: h03-explain-cfc
prompt: In three lines, explain why CFC-12 seemed like the perfect refrigerant in 1930.
lines: 3
```

**In one breath:** electric home fridges arrived in the 1910s and the sealed GE Monitor-Top in 1927, but toxic refrigerants leaked and killed people; absorption fridges with no moving parts (von Platen and Munters 1922; Einstein and Szilard, patent 1930) and Midgley's CFC-12 (1928, shown in 1930) answered the safety problem.
