# Ch 8 · Microbes in Human Welfare

Microbes are often thought of only as germs, but most are harmless and many are hugely useful. This short chapter is a tour of six places where microbes work for us: the kitchen, factories, sewage plants, biogas plants, farms (as pest-killers) and soil (as fertilisers). The marks come from matching each product or job to the right microbe, so keep the scientific names straight.

:::tip You need from earlier
- **Fermentation:** yeast turns sugar into ethanol and CO₂; lactic acid bacteria make lactic acid (Class 11, Respiration in Plants).
- **Bacteria, fungi and cyanobacteria** as groups (Class 11, Biological Classification).
- **Enzymes and competitive inhibitors** (Class 11, Biomolecules).
- **Pathogens and the immune system** (Class 12, Ch 7).
:::

## Microbes in household products

**Curd.** *Lactobacillus* and other **[[lactic acid bacteria|lactic-acid-bacteria]] (LAB)** grow in milk and convert it to curd. They produce acids that coagulate and partially digest milk proteins. A small amount of curd added to fresh milk as an [[inoculum]] (starter) contains millions of LAB, which multiply at suitable temperatures. LAB also **increase vitamin B₁₂** in curd and check disease-causing microbes in our stomach.

**Dough and batter.** The dough for idli and dosa is fermented by bacteria; the puffed-up look comes from **carbon dioxide** gas. Dough for bread is fermented by **baker's yeast**, ***Saccharomyces cerevisiae***.

**Toddy**, a traditional drink of some parts of southern India, is made by [[fermenting|fermentation]] sap from palms. Microbes are also used to ferment fish, soybean and bamboo shoots.

**Cheese.** Different microbes give cheeses their textures, flavours and tastes. The large holes in **Swiss cheese** come from a large amount of CO₂ produced by the bacterium ***Propionibacterium sharmanii***. **Roquefort cheese** is ripened by growing specific **fungi** on it.

```ng-steps
id: ch08-curd
title: How milk becomes curd
step: Add a little curd (the **starter**, millions of LAB) to warm milk.
step: ***Lactobacillus*** and other LAB multiply at a suitable temperature.
step: They make **lactic acid**, which **coagulates and partly digests milk proteins**.
step: Curd forms, with more **vitamin B₁₂** than milk; LAB in the stomach also check disease-causing microbes.
```

```ng-mnemonic
id: ch08-swiss-cheese
title: Who makes the holes in Swiss cheese?
trick: **P**opping **S**wiss **h**oles
meaning: ***P**ropionibacterium **sh**armanii* releases lots of CO₂, which leaves the big holes. Roquefort is ripened by fungi.
prompt: Which bacterium makes the large holes in Swiss cheese?
```

```ng-video
id: ch08-video-food
title: The beneficial bacteria that make delicious food - Erez Garty
youtube: https://www.youtube.com/watch?v=eksagPy5tmQ
channel: TED-Ed
note: Then rule three columns on paper (food, microbe, what it makes) and fill them for bread, curd and Swiss cheese.
```

```ng-numerical
id: ch08-lab-doubling
title: How a spoonful fills the pot
question: A spoonful of curd puts {{N}} million lactic acid bacteria into warm milk. They double every {{g}} minutes. How many million are there after {{h}} hours?
var: N | 1 | 5 | 1
var: g | 30 | 60 | 30
var: h | 2 | 5 | 1
let: n = 60*h/g
answer: N*2^n
unit: million
dp: 0
tol: 1
step: Number of doublings $n=\dfrac{ {{h}}\times60 }{ {{g}} }={{n:0}}$.
step: Number $=N_0\times2^n={{N}}\times2^{ {{n:0}} }=$ **{{N*2^n:0}} million**.
step: In a cold kitchen each doubling takes much longer, so curd sets slowly in winter. In the end the acid they make slows the bacteria themselves.
```

**In one breath:** LAB (*Lactobacillus*) make curd and add vitamin B₁₂; yeast (*S. cerevisiae*) and bacteria raise dough with CO₂; toddy from palm sap; Swiss cheese holes from *Propionibacterium sharmanii*; Roquefort ripened by fungi.

## Microbes in industrial products

For industrial production, microbes are grown in very large vessels called **[[fermentors|fermentor]]**.

**Fermented beverages.** ***Saccharomyces cerevisiae***, here called **brewer's yeast**, ferments malted cereals and fruit juices to produce ethanol. **Wine and beer** are made **without distillation**; **whisky, brandy and rum** are made by **[[distilling|distillation]]** the fermented broth.

**Antibiotics.** [[Antibiotics|antibiotic]] are chemicals produced by some microbes that kill or retard the growth of other (disease-causing) microbes. **Penicillin** was the first, discovered by chance: **Alexander Fleming**, working on *Staphylococci* bacteria, noticed that a mould growing on an unwashed culture plate stopped the bacteria growing around it. The mould was ***Penicillium notatum***. Its full potential as an effective antibiotic was established much later by **Ernest Chain and Howard Florey**; penicillin was used extensively to treat soldiers wounded in World War II. Fleming, Chain and Florey received the **Nobel Prize in 1945**. Antibiotics have greatly improved our ability to treat diseases like plague, whooping cough, diphtheria and leprosy.

**Chemicals, enzymes and bioactive molecules.** Microbes make organic acids, alcohol, [[enzymes|enzyme]] and medicines. Two names to know by their work: **[[streptokinase]]** removes clots from blood vessels after a heart attack, and **[[statins|statin]]** lower blood cholesterol by **competitively inhibiting** the enzyme that makes it.

```ng-fill
id: ch08-industrial-products
title: Microbes and their industrial products
cols: Product | Microbe | Use
row: Citric acid | [[*Aspergillus niger* (fungus)]] | food industry
row: Acetic acid | [[*Acetobacter aceti* (bacterium)]] | vinegar
row: Butyric acid | [[*Clostridium butylicum* (bacterium)]] | industry
row: Lactic acid | [[*Lactobacillus* (bacterium)]] | food industry
row: Ethanol | [[*Saccharomyces cerevisiae* (yeast)]] | industrial ethanol
row: Lipases | microbes | [[detergent formulations; remove oily stains]]
row: Pectinases, proteases | microbes | [[clarify fruit juices]]
row: Streptokinase | [[*Streptococcus* (genetically engineered)]] | [["clot buster" for heart-attack patients]]
row: Cyclosporin A | [[*Trichoderma polysporum* (fungus)]] | [[immunosuppressant in organ transplants]]
row: Statins | [[*Monascus purpureus* (yeast)]] | [[lower blood cholesterol]]
```

:::tip Two uses of Saccharomyces cerevisiae
Baker's yeast in bread and brewer's yeast in beverages and industrial ethanol are the same species, *Saccharomyces cerevisiae*.
:::

```ng-steps
id: ch08-penicillin
title: How penicillin was found and made useful
step: **Alexander Fleming**, growing *Staphylococci*, saw a **mould** on an unwashed plate.
step: The bacteria could **not grow around the mould**.
step: He traced it to a chemical, **penicillin**, made by ***Penicillium notatum***.
step: **Ernest Chain and Howard Florey** established its full potential as an antibiotic; it treated soldiers wounded in World War II.
step: Fleming, Chain and Florey shared the **Nobel Prize in 1945**.
```

```ng-mnemonic
id: ch08-acids-and-drugs
title: Acids and drugs from microbes
trick: **C**A · **A**A · **B**C · **S**M · **C**T: "**C**itric **A**unty, **A**cetic **A**unty, **B**utyric **C**ousin, **S**tatin **M**ama, **C**yclosporin **T**ai"
meaning: Citric acid–***A**spergillus*; acetic–***A**cetobacter*; butyric–***C**lostridium*; statins–***M**onascus*; cyclosporin A–***T**richoderma*.
prompt: Which microbe gives statins?
```

```ng-compare
id: ch08-distilled-or-not
title: Fermented drinks: distilled or not
cols: Not distilled | Distilled
row: Examples | wine, beer | whisky, brandy, rum
row: Made by | brewer's yeast fermenting malted cereals or fruit juice | the same fermented broth, then distilled
```

```ng-figure
id: ch08-fleming-plate
title: What Fleming saw on the plate
svg:
<svg viewBox="0 0 340 208" role="img" aria-label="Fleming's culture plate: a mould with a clear ring around it and bacterial colonies beyond" fill="none" stroke="currentColor">
<circle cx="104" cy="104" r="94" stroke-width="1.4"/><circle cx="104" cy="104" r="88" stroke-width="1.4"/>
<circle cx="80" cy="84" r="42" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 4"/>
<path class="uf" fill-opacity="0.35" stroke-width="1.4" d="M99.0,84.0L102.2,90.0L96.5,93.5L96.3,100.3L89.5,100.5L86.0,106.2L80.0,103.0L74.0,106.2L70.5,100.5L63.7,100.3L63.5,93.5L57.8,90.0L61.0,84.0L57.8,78.0L63.5,74.5L63.7,67.7L70.5,67.5L74.0,61.8L80.0,65.0L86.0,61.8L89.5,67.5L96.3,67.7L96.5,74.5L102.2,78.0Z"/>
<g fill="currentColor" stroke="none"><circle cx="90.3" cy="131.4" r="3.6"/><circle cx="156.6" cy="124.1" r="3.6"/><circle cx="125.5" cy="114.1" r="3.6"/><circle cx="40.1" cy="136.8" r="3.6"/><circle cx="130.6" cy="130.2" r="3.6"/><circle cx="130.8" cy="71.0" r="3.6"/><circle cx="78.4" cy="170.6" r="3.6"/><circle cx="129.4" cy="158.6" r="3.6"/><circle cx="137.4" cy="117.1" r="3.6"/><circle cx="80.3" cy="159.6" r="3.6"/><circle cx="122.2" cy="40.5" r="3.6"/><circle cx="106.2" cy="163.8" r="3.6"/><circle cx="31.0" cy="92.3" r="3.6"/><circle cx="130.9" cy="100.6" r="3.6"/><circle cx="135.9" cy="149.1" r="3.6"/><circle cx="109.5" cy="44.4" r="3.6"/><circle cx="145.1" cy="39.2" r="3.6"/><circle cx="40.5" cy="114.4" r="3.6"/><circle cx="56.6" cy="41.2" r="3.6"/><circle cx="55.3" cy="146.5" r="3.6"/><circle cx="157.1" cy="111.6" r="3.6"/><circle cx="117.3" cy="127.5" r="3.6"/><circle cx="168.5" cy="129.1" r="3.6"/><circle cx="95.0" cy="154.1" r="3.6"/><circle cx="57.1" cy="161.6" r="3.6"/><circle cx="121.0" cy="138.0" r="3.6"/><circle cx="166.8" cy="84.9" r="3.6"/><circle cx="160.3" cy="62.8" r="3.6"/><circle cx="153.7" cy="54.0" r="3.6"/><circle cx="65.1" cy="135.2" r="3.6"/><circle cx="154.1" cy="142.1" r="3.6"/><circle cx="142.3" cy="132.4" r="3.6"/><circle cx="176.9" cy="115.8" r="3.6"/><circle cx="133.6" cy="31.4" r="3.6"/><circle cx="154.9" cy="89.7" r="3.6"/><circle cx="176.5" cy="73.7" r="3.6"/><circle cx="133.4" cy="57.9" r="3.6"/><circle cx="41.4" cy="148.6" r="3.6"/><circle cx="147.6" cy="161.1" r="3.6"/><circle cx="167.6" cy="96.1" r="3.6"/><circle cx="69.5" cy="151.3" r="3.6"/><circle cx="103.5" cy="146.8" r="3.6"/><circle cx="148.8" cy="76.5" r="3.6"/><circle cx="28.1" cy="114.5" r="3.6"/><circle cx="80.8" cy="33.8" r="3.6"/><circle cx="141.6" cy="89.7" r="3.6"/></g>
<path stroke-width="0.8" stroke-opacity="0.75" d="M94,74L212,40M122,88L212,92M168,140L212,146"/>
<g fill="currentColor" stroke="none" font-size="11"><text x="216" y="38"><tspan font-style="italic">Penicillium</tspan></text><text x="216" y="52">mould</text><text x="216" y="90">Clear ring: no</text><text x="216" y="104">bacteria grow</text><text x="216" y="144"><tspan font-style="italic">Staphylococcus</tspan></text><text x="216" y="158">colonies</text></g>
</svg>
caption: The mould and the bacteria never touch. Something must be spreading out of the mould through the jelly: penicillin. Our simplified drawing.
part: 80, 78 | Penicillium notatum | The mould that made the chemical.
part: 56, 113 | Clear ring | Penicillin has spread this far; Staphylococci cannot grow here.
part: 150, 150 | Staphylococci | Beyond the ring the penicillin is too weak, so colonies grow.
```

```ng-video
id: ch08-video-antibiotics
title: How can we solve the antibiotic resistance crisis? - Gerry Wright
youtube: https://www.youtube.com/watch?v=ZvhFeGEDFC8
channel: TED-Ed
note: Then answer on paper in two lines: why must a course of antibiotics be finished, and why not taken for a cold?
```

<aside class="side-note"><b>Side note:</b> Penicillin stops bacteria from building their cell wall. Our cells have no cell wall, so it spares them. Viruses have none either, which is one reason no antibiotic cures a cold.</aside>

```ng-explain
id: ch08-explain-statin
prompt: A statin does not destroy the enzyme that makes cholesterol, yet blood cholesterol falls. In three lines, explain how, using the words active site and compete.
lines: 3
answer: The statin has a shape close to that of the enzyme's own substrate. The two compete for the active site, and while a statin molecule sits there the substrate cannot bind. So less cholesterol is made each minute, although the enzyme itself is unharmed: this is competitive inhibition.
```

**In one breath:** Fermentors scale up microbes. Brewer's yeast makes wine and beer (no distillation) and whisky, brandy, rum (distilled). Penicillin from *Penicillium notatum* (Fleming; Chain and Florey; Nobel 1945). Citric acid (*Aspergillus niger*), acetic (*Acetobacter aceti*), butyric (*Clostridium butylicum*), lactic (*Lactobacillus*); streptokinase clot-buster; cyclosporin A immunosuppressant; statins from *Monascus purpureus*.

## Microbes in sewage treatment

Cities produce large amounts of waste water, **[[sewage]]**, containing large amounts of organic matter and microbes, many of them pathogens. It cannot be dumped into rivers directly, so it is treated in **sewage treatment plants (STPs)** to make it less polluting. Treatment is mainly done by [[heterotrophic|heterotroph]] microbes naturally present in sewage, in two stages.

**Primary treatment** is physical. Floating debris is removed by sequential filtration, and grit (soil and small pebbles) by [[sedimentation]]. Solids that settle form the **primary [[sludge]]**; the liquid above, the **[[effluent]]**, goes on to secondary treatment.

**Secondary (biological) treatment.** The primary effluent passes into large **aeration tanks**, where it is constantly agitated mechanically and air is pumped in. Useful [[aerobic]] microbes grow vigorously as **[[flocs|floc]]**: masses of bacteria associated with fungal filaments in a mesh-like structure. They consume most of the organic matter, which sharply reduces the **BOD** ([[biochemical oxygen demand|biochemical-oxygen-demand]]) of the effluent.

**BOD** is the amount of oxygen that would be consumed if all the organic matter in one litre of water were oxidised by bacteria. Sewage is treated until its BOD is reduced; a high BOD means the water is highly polluted with organic matter.

Once BOD is low enough, the effluent goes to a **settling tank**, where the flocs settle as **activated sludge**. A small part of this sludge is pumped back into the aeration tank as an **inoculum**. The rest goes to large tanks called **anaerobic sludge digesters**, where other kinds of bacteria, which grow [[anaerobically|anaerobic]], digest the bacteria and fungi in the sludge. This produces a mixture of gases, **methane, hydrogen sulphide and carbon dioxide**: **biogas**. The treated effluent is released into rivers and streams.

```ng-figure
id: ch08-sewage
title: Sewage treatment plant, step by step
svg:
<svg viewBox="0 0 330 150" role="img" aria-label="Steps of sewage treatment">
<g fill="none" stroke="currentColor" stroke-width="1.2"><rect x="4" y="20" width="70" height="40" rx="5"/><rect x="88" y="20" width="70" height="40" rx="5"/><rect x="172" y="20" width="70" height="40" rx="5"/><rect x="256" y="20" width="70" height="40" rx="5"/><rect x="172" y="96" width="70" height="40" rx="5"/></g>
<g font-size="10" fill="currentColor" text-anchor="middle"><text x="39" y="30">Primary</text><text x="39" y="42">filter +</text><text x="39" y="54">settle</text><text x="123" y="30">Aeration</text><text x="123" y="42">tank</text><text x="123" y="54">BOD falls</text><text x="207" y="30">Settling</text><text x="207" y="42">tank</text><text x="207" y="54">flocs settle</text><text x="291" y="37">Effluent</text><text x="291" y="49">to river</text><text x="207" y="110">Anaerobic</text><text x="207" y="121">digester</text><text x="207" y="132">→ biogas</text></g><text x="4" y="80" font-size="10" fill="currentColor">primary sludge</text>
<path class="u" fill="none" stroke-width="1.4" d="M74,40H86M158,40H170M242,40H254M207,60V94M190,60Q160,84,130,62M39,60V68"/>
<path class="uf" d="M88,40l-6,-4v8zM172,40l-6,-4v8zM256,40l-6,-4v8zM207,96l-4,-6h8zM128,62l2,8l5,-5z"/>
<text x="140" y="90" font-size="10" fill="currentColor">inoculum</text>
</svg>
caption: Sewage treatment: physical primary stage, then biological secondary stage with flocs in aeration tanks; part of the activated sludge returns as inoculum, the rest is digested anaerobically to biogas.
part: 8, 40 | Primary treatment | Physical: filtration and sedimentation; solids settle as primary sludge.
part: 123, 63 | Aeration tank | Air pumped in; aerobic flocs eat organic matter and BOD falls.
part: 207, 63 | Settling tank | Flocs settle as activated sludge.
part: 176, 70 | Inoculum | Part of the activated sludge returns to the aeration tank.
part: 207, 139 | Anaerobic sludge digester | Bacteria digest sludge; biogas (CH₄, H₂S, CO₂) forms.
part: 291, 63 | Effluent | Treated water released into rivers.
```

To save rivers from pollution, the **Ministry of Environment and Forests** started the **Ganga Action Plan** and **Yamuna Action Plan** to build large numbers of sewage treatment plants.

```ng-steps
id: ch08-sewage-steps
title: Sewage treatment in order
step: **Primary (physical)**: sequential filtration removes floating debris; sedimentation removes grit. Settled solids = **primary sludge**.
step: The primary effluent goes to **aeration tanks**: agitation + air; aerobic microbes grow as **flocs**.
step: Flocs consume organic matter: **BOD falls sharply**.
step: In the **settling tank**, flocs settle as **activated sludge**; a little is pumped back as **inoculum**.
step: The rest goes to **anaerobic sludge digesters**: bacteria digest it and release **biogas**.
step: The treated **effluent** is released into rivers and streams.
```

```ng-compare
id: ch08-primary-vs-secondary
title: Primary vs secondary sewage treatment
cols: Primary treatment | Secondary treatment
row: Nature | physical | biological
row: Process | filtration and sedimentation | aerobic flocs in aeration tanks, then settling
row: Removes | debris, grit, settleable solids | dissolved and suspended organic matter (BOD falls)
row: Product | primary sludge | activated sludge (→ inoculum and digesters)
```

```ng-draw
id: ch08-draw-sewage
title: Draw the flow chart of sewage treatment
svg: ref: notes#ch08-sewage
time: 4
```

```ng-video
id: ch08-video-sewage
title: Secondary treatment of sewage
youtube: https://www.youtube.com/watch?v=yF9hQUebDNA
channel: Melbourne Water
note: Then close the video and write the path of the water in five boxes, marking where air is added and where sludge goes back.
```

```ng-numerical
id: ch08-bod-load
title: How much oxygen demand is removed?
question: A treatment plant takes in {{F}} million litres of sewage a day. Its BOD falls from {{B}} mg per litre to {{b}} mg per litre. How many kilograms of oxygen demand does the plant remove each day?
var: F | 10 | 50 | 5
var: B | 200 | 300 | 10
var: b | 10 | 30 | 5
answer: F*(B-b)
unit: kg
dp: 0
tol: 1
step: BOD removed from each litre $={{B}}-{{b}}={{B-b}}$ mg.
step: 1 million litres $\times$ 1 mg per litre $=10^6$ mg $=1$ kg.
step: Total $={{F}}\times{{B-b}}=$ **{{F*(B-b):0}} kg** a day. Untreated, this oxygen would be taken from the river, and from its fish.
```

**In one breath:** Primary treatment is physical (filtration, sedimentation → primary sludge). Secondary is biological: flocs in aeration tanks cut BOD; activated sludge settles, some returns as inoculum, the rest is digested anaerobically to biogas (CH₄, H₂S, CO₂). BOD = oxygen needed to oxidise organic matter in 1 L of water.

## Microbes in biogas production

**[[Biogas]]** is a mixture of gases, mainly **methane**, produced by microbial activity and used as fuel. Bacteria that grow anaerobically on cellulose-rich material and produce large amounts of methane along with CO₂ and H₂ are called **[[methanogens|methanogen]]**; one common genus is ***Methanobacterium***. They are found in the anaerobic sludge of sewage plants and in the **[[rumen]]** of cattle, where they help digest [[cellulose]]. Cattle dung (**gobar**) is therefore rich in these bacteria and is used to make biogas (gobar gas).

A **biogas plant** has a concrete tank, 10–15 feet deep, into which bio-wastes and a [[slurry]] of dung are fed. A floating cover over the slurry rises as gas is produced. The gas goes out through an outlet pipe to homes for cooking and lighting, and the spent slurry is removed through another outlet and used as fertiliser. The technology was developed in India mainly through the efforts of the **Indian Agricultural Research Institute (IARI)** and the **Khadi and Village Industries Commission (KVIC)**.

```ng-figure
id: ch08-biogas-plant
title: A biogas plant
svg:
<svg viewBox="0 0 340 174" role="img" aria-label="Biogas plant with digester, floating gas holder, inlet and outlet" fill="none" stroke="currentColor">
<path stroke-opacity="0.5" d="M0,60H330"/>
<rect x="100" y="60" width="130" height="110" stroke-width="1.6"/>
<rect class="uf" x="101" y="92" width="128" height="77" fill-opacity="0.25" stroke="none"/>
<rect class="u" x="114" y="32" width="102" height="62" stroke-width="1.6"/>
<path stroke-width="1.4" d="M165,32V18H300M50,70V156H100M230,156H275V64"/>
<rect x="30" y="40" width="40" height="30" stroke-width="1.3"/>
<rect x="255" y="40" width="40" height="24" stroke-width="1.3"/>
<path stroke="#E0B400" stroke-width="2" d="M292,18l-6,-4v8z"/>
<g fill="currentColor" stroke="none" font-size="10"><text x="4" y="34">Dung + water</text><text x="148" y="62">Gas</text><text x="132" y="138">Digester slurry</text><text x="196" y="12">Biogas to homes</text><text x="246" y="80">Spent</text><text x="246" y="92">slurry</text><text x="300" y="74">Ground</text></g>
</svg>
caption: Dung slurry enters the digester; methanogens make biogas under a floating gas holder; spent slurry leaves as manure. Our simplified drawing.
part: 50, 55 | Inlet (mixing tank) | Cattle dung and water mixed into a slurry.
part: 116, 112 | Digester | Concrete tank, 10–15 feet deep; anaerobic methanogens work here.
part: 204, 50 | Floating gas holder | Rises as gas collects over the slurry.
part: 312, 18 | Gas outlet | Biogas (mostly methane) piped for cooking and lighting.
part: 275, 122 | Outlet | Spent slurry removed and used as manure.
```

```ng-mnemonic
id: ch08-methanogens
title: Where methanogens live
trick: **M**ethane **M**akers live in the **R**umen and the **S**ludge
meaning: ***M**ethanobacterium* (methanogens) work anaerobically on cellulose in cattle **rumen** and in the anaerobic **sludge** of STPs; dung is rich in them.
prompt: Name a methanogen and two places it is found.
```

```ng-draw
id: ch08-draw-biogas
title: Draw a biogas plant
svg: ref: notes#ch08-biogas-plant
time: 5
```

<aside class="side-note"><b>Side note:</b> We cannot digest cellulose, because our gut makes no enzyme that cuts it. A cow makes none either: the microbes in its rumen do the work, and the cow lives on what they release.</aside>

```ng-explain
id: ch08-explain-airtight
prompt: Air leaks into a biogas tank through a crack. Gas for cooking falls to almost nothing in a few days, though dung is still fed in. In three lines, explain why.
lines: 3
answer: Methanogens are anaerobic: they grow and make methane only where there is no oxygen. Air entering through the crack stops them, while aerobic microbes take over and turn the waste mostly into carbon dioxide, which does not burn. So the cover must keep air out as well as hold the gas in.
```

**In one breath:** Biogas is mostly methane made by anaerobic methanogens such as *Methanobacterium*, found in cattle rumen and dung. A biogas plant digests dung slurry under a floating cover; spent slurry is manure. IARI and KVIC developed it in India.

## Microbes as biocontrol agents

**[[Biocontrol]]** means using biological methods to control plant diseases and pests, instead of chemical pesticides that harm humans, animals and the environment. Organic farmers aim to keep pests at manageable levels by understanding the web of interactions on a farm, rather than eliminating them: without pests, the predators that live on them would starve too.

- **Ladybird** beetles and **dragonflies** control **aphids** and **mosquitoes**.
- The bacterium ***Bacillus thuringiensis*** (**Bt**) controls butterfly caterpillars. Dried [[spores|spore]] mixed with water are sprayed on plants such as brassicas and fruit trees; caterpillars eat them and the toxin released in their gut kills them, while other insects are unharmed. Its toxin genes have also been introduced into crop plants (see Ch 10).
- The fungus ***Trichoderma*** is a free-living soil fungus that controls several plant pathogens.
- **[[Baculoviruses|baculovirus]]** attack insects and other arthropods; most of those used as biocontrol agents belong to the genus ***Nucleopolyhedrovirus***. They are **species-specific, narrow-spectrum** insecticides with no negative effects on plants, mammals, birds, fish or non-target insects, so they are ideal for **integrated pest management (IPM)** and ecologically sensitive areas.

```ng-fill
id: ch08-biocontrol
title: Biocontrol agents and their targets
cols: Agent | Controls
row: Ladybird beetle | [[aphids]]
row: Dragonfly | [[mosquitoes]]
row: *Bacillus thuringiensis* (Bt) | [[butterfly caterpillars]]
row: *Trichoderma* (fungus) | [[several plant pathogens]]
row: Baculoviruses (*Nucleopolyhedrovirus*) | [[insects; narrow-spectrum, ideal for IPM]]
```

**In one breath:** Ladybirds and dragonflies eat aphids and mosquitoes; Bt kills caterpillars; *Trichoderma* fights plant pathogens; baculoviruses (*Nucleopolyhedrovirus*) are narrow-spectrum insecticides ideal for IPM.

## Microbes as biofertilisers

Chemical fertilisers pollute, so farmers are turning to organic farming and **[[biofertilisers|biofertiliser]]**: organisms that enrich the nutrient quality of soil. The main sources are bacteria, fungi and cyanobacteria.

- ***Rhizobium*** lives in the **[[root nodules|root-nodule]] of legumes** and [[fixes|nitrogen-fixation]] atmospheric nitrogen into organic forms the plant can use.
- Free-living soil bacteria such as ***Azospirillum*** and ***Azotobacter*** also fix nitrogen, enriching the soil.
- Fungi form [[symbiotic|symbiosis]] associations with plant roots called **[[mycorrhiza]]**. Many members of the genus ***Glomus*** form mycorrhiza. The fungus **absorbs phosphorus** from soil and passes it to the plant; such plants also show **resistance to root pathogens**, **tolerance to salinity and drought**, and better overall growth.
- **[[Cyanobacteria]]** are autotrophic microbes, widely distributed in water and on land, many of which fix nitrogen: ***Anabaena***, ***Nostoc***, ***Oscillatoria***. In **paddy fields** they are important biofertilisers; blue-green algae also add organic matter to the soil and raise its fertility.

:::tip Free-living vs symbiotic nitrogen fixers
*Rhizobium* is symbiotic (legume root nodules); *Azotobacter* and *Azospirillum* are free-living. *Glomus* is a fungus that supplies phosphorus, not nitrogen.
:::

```ng-fill
id: ch08-biofertilisers
title: Kinds of biofertiliser
cols: Kind (example) | What it gives
row: Symbiotic N-fixer (*Rhizobium*) | [[nitrogen, in legume root nodules]]
row: Free-living N-fixer (*Azotobacter*, *Azospirillum*) | [[nitrogen to the soil]]
row: Mycorrhiza (*Glomus*) | [[phosphorus; drought, salt and pathogen tolerance]]
row: Cyanobacteria (*Anabaena*, *Nostoc*, *Oscillatoria*) | [[nitrogen + organic matter in paddy fields]]
```

```ng-mnemonic
id: ch08-cyanobacteria
title: Nitrogen-fixing cyanobacteria
trick: **A N**ew **O**scar for rice
meaning: ***A**nabaena*, ***N**ostoc*, ***O**scillatoria*: biofertilisers in paddy (rice) fields.
prompt: Name three nitrogen-fixing cyanobacteria.
```

**In one breath:** Biofertilisers: *Rhizobium* (legume nodules), free-living *Azospirillum* and *Azotobacter* fix nitrogen; mycorrhizal *Glomus* supplies phosphorus and gives disease, salt and drought tolerance; cyanobacteria (*Anabaena*, *Nostoc*, *Oscillatoria*) enrich paddy fields.
