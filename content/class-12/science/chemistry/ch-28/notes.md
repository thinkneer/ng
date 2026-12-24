# Practical · The investigatory project

The project carries **4 of the 30 marks**. It is work of about ten periods, and it is the only part of the practical in which *you* choose the question. A second benefit is hidden: the [[viva]] often begins with it, so a project you truly did lets you start on ground you know.

:::tip You need from earlier
- **KMnO₄ against [[oxalic acid|oxalic-acid]]:** 2 mol to 5 mol (the practical in Ch 12).
- **Proteins and [[denaturation]]:** Ch 10.
- **[[Enzymes|enzyme]] as catalysts, and rate:** Ch 3 and Ch 10.
- **Food tests:** the practical before this one (Ch 27).
:::

## Choosing a question

The 2026–27 list suggests eight topics. Any other topic is allowed if your teacher approves it. A topic is not yet a project. It becomes one when you can say **what you will measure**.

```ng-fill
id: ip-topics
title: Eight topics: what would you measure?
cols: Suggested topic | One thing to measure
row: Oxalate in guava as it ripens | [[mg of oxalate in 100 g, by titration]]
row: Casein in different milks | [[grams of dry casein from 100 mL]]
row: Soya milk against natural milk | [[time to set as curd at one temperature]]
row: A food preservative | [[days until the first mould shows]]
row: Starch and salivary amylase | [[minutes until iodine stays brown]]
row: Fermentation of flours and juices | [[mL of CO₂ in 30 minutes]]
row: Oils from saunf, ajwain, elaichi | [[grams of oil from 100 g of seed]]
row: Common food adulterants | [[how many of ten shop samples fail a test]]
```

Then hold everything else still. If two things change together, you cannot say which one caused the result.

```ng-mnemonic
id: ip-chai
title: Change, measure, keep
trick: **C**hai **M**eri **K**adak
meaning: **C**hange one thing, **M**easure one thing, **K**eep everything else the same.
prompt: What three rules make a project a fair test?
```

:::tip Bisulphate or metabisulphite?
The syllabus prints "potassium bisulphate" as the preservative. That is $\ce{KHSO4}$, which does not protect food. NCERT's manual uses **[[potassium metabisulphite|potassium-metabisulphite]]**, $\ce{K2S2O5}$, which gives $\ce{SO2}$ in acidic food, and the $\ce{SO2}$ stops moulds and bacteria. Use $\ce{K2S2O5}$, and be ready to say why.
:::

```ng-explain
id: ip-fair-test
prompt: A student keeps pickle with a preservative in the fridge and pickle without it on a sunny shelf. The second one spoils. In three lines, say what is wrong and how to repair it.
lines: 3
answer: Two things changed together, the preservative and the temperature, so the result proves nothing about either. Keep both jars at the same place and temperature, with the same mass and the same kind of jar. The jar without the preservative is then a proper control.
```

**In one breath:** Change one thing, measure one thing with a number and a unit, keep the rest the same.

## One project from start to end

**Question.** Which milk gives the most [[casein]]: cow's, buffalo's, or cow's milk with water added?

**Idea.** Casein is the main protein of milk. In milk at about pH 6.6 its particles carry negative charge, so they push one another away and stay spread out. Acid brings $\ce{H+}$. Near **pH 4.6** the charges on casein balance. This is its [[isoelectric point|isoelectric-point]]. The particles stop repelling, clump and sink as curds. The liquid left is the [[whey]].

**Curd-making is the same step done slowly:** bacteria make the acid.

```ng-figure
id: ip-casein
title: Curds, then filter
svg:
<svg viewBox="0 0 350 224" role="img" aria-label="Warm milk in a water bath receives acid drop by drop, and the curds are then caught on a filter paper" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="22" y="120" width="128" height="64" fill="currentColor" fill-opacity="0.06" stroke="none"/><path d="M22,104V184H150V104"/><path d="M22,120H50M122,120H150" stroke-width="1"/><rect x="50" y="112" width="72" height="58" fill="#E0B400" fill-opacity="0.18" stroke="none"/><path d="M50,84V170H122V84"/><path d="M50,112H122" stroke-width="1"/><circle cx="62" cy="162" r="5" fill="#E0B400" stroke-width="1"/><circle cx="74" cy="160" r="6" fill="#E0B400" stroke-width="1"/><circle cx="88" cy="163" r="5" fill="#E0B400" stroke-width="1"/><circle cx="101" cy="161" r="6" fill="#E0B400" stroke-width="1"/><circle cx="112" cy="163" r="4" fill="#E0B400" stroke-width="1"/><circle cx="82" cy="150" r="4" fill="#E0B400" stroke-width="1"/><circle cx="106" cy="148" r="4" fill="#E0B400" stroke-width="1"/><path d="M112,46V136" stroke-width="4"/><path d="M112,46V136" stroke="#fff" stroke-width="1.4"/><path d="M78,40V66L82,78L86,66V40Z"/><rect x="75" y="22" width="14" height="18" rx="5" class="uf" fill-opacity="0.5"/><circle cx="82" cy="92" r="2.6" class="uf" stroke="none"/><text x="86" y="204" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">water bath, 50 °C</text><path d="M166,140L202,140M195.7,137.0L202,140L195.7,143.0"/><path d="M222,60L262,108V146M306,60L268,108V146"/><path d="M229,64L265,106L299,64" stroke-dasharray="4 3" stroke="#E0B400" stroke-width="2"/><path d="M245,82L265,105L284,82Z" fill="#E0B400" fill-opacity="0.75" stroke-width="1"/><path d="M250,120V138L232,184H300L280,138V120"/><path d="M240,164H292L300,184H232Z" fill="currentColor" fill-opacity="0.08" stroke="none"/><circle cx="265" cy="154" r="2" fill="currentColor" stroke="none"/><text x="266" y="204" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">whey</text><text x="264" y="46" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">filter paper</text></svg>
caption: Every sample gets the same volume, temperature and acid.
part: 52, 48 | Dilute acid | A drop at a time, until the liquid between the curds turns clear.
part: 134, 64 | Thermometer | Keep to one temperature for every sample.
part: 36, 146 | Water bath | No direct flame: milk burns on the glass.
part: 302, 88 | Casein | Curds of protein, with fat trapped inside.
part: 318, 170 | Whey | Water, milk sugar, salts and the soluble proteins.
```

```ng-draw
id: draw-casein
title: Draw the set-up
svg: ref: notes#ip-casein
time: 5
```

```ng-steps
id: ip-casein-steps
title: The method
step: Warm **100 mL** of the first milk to **50 °C** in a water bath. Do not boil.
step: Add dilute acetic or hydrochloric acid **drop by drop**, stirring, until the curds separate and the liquid turns clear. Then stop.
step: Filter through a paper you have **already weighed**. Wash with water.
step: Wash out the **fat** with the solvent your teacher gives (ethanol, then a little ether or acetone). No flame in the room.
step: Dry the paper and casein in warm air and weigh. Dry again and weigh again, until the mass **stops changing**.
step: Do it three times for each milk, with the same volume, temperature and acid.
```

```ng-mnemonic
id: ip-char-point
title: The pH where casein sinks
trick: *Chaar point chhe, casein neeche*
meaning: At pH **4.6** casein has no net charge, clumps and goes to the bottom.
prompt: At about what pH does casein come out of milk?
```

**Sample readings** (made up to show the working; 100 mL each time)

| Milk | Dry casein, three trials (g) | Mean (g) |
|---|---|---|
| Cow's | 2.72 · 2.68 · 2.70 | 2.70 |
| Buffalo's | 3.55 · 3.63 · 3.62 | 3.60 |
| Cow's + water (80 : 20) | 2.18 · 2.13 · 2.17 | 2.16 |

:::skeleton Working for one trial (sample readings)
Mass of paper = 1.04 g; paper + dry casein = 3.76 g

$$\begin{aligned}m&=3.76-1.04\\&=\boxed{2.72\ \text{g in 100 mL}}\end{aligned}$$

**Check with the watered sample:** 80 mL of milk in 100 mL should give $0.80\times2.70=2.16$ g. It does.
:::

That third sample is clever, because its answer is **known in advance**. If your method did not give about four-fifths of the first value, you would suspect the method, not the milk. Such a sample tests *you*.

```ng-numerical
id: ip-casein-percent
title: Casein from your weighings
question: {{V}} mL of milk gives casein that weighs {{b:2}} g with its paper. The paper alone weighs {{p:2}} g. Find the grams of casein in 100 mL of milk.
var: V | 50 | 200 | 50
var: c | 2.4 | 3.8 | 0.1
var: p | 0.90 | 1.20 | 0.05
let: b = p+c*V/100
answer: (b-p)*100/V
unit: g
dp: 2
tol: 2
step: Casein $={{b:2}}-{{p:2}}={{b-p:2}}$ g
step: In 100 mL: ${{b-p:2}}\times\dfrac{100}{ {{V}} }=$ **{{(b-p)*100/V:2}} g**
```

```ng-video
id: video-casein
title: Casein Protein from Milk - Making Curds
youtube: https://www.youtube.com/watch?v=QsKRQ1G9l1Q
channel: Memorial University Biochemistry Department
note: Pause when the curds appear. Say in one line why they come out just then, then watch on.
```

**In one breath:** Acid takes casein to pH 4.6, where it has no net charge and clumps; filter, wash out fat, dry to constant mass, weigh.

## What the result can and cannot say

Now plot it. Here is the same table as bars, with the fat that a careless student would have weighed too.

```ng-figure
id: ip-bars
title: What was really weighed
svg:
<svg viewBox="0 0 344 230" role="img" aria-label="Bars of casein per 100 millilitres for three milks, with the trapped fat drawn above each" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M44,24V190H330"/><path d="M40,190H44"/><text x="35" y="194" text-anchor="end" font-size="12" fill="currentColor" stroke="none">0</text><path d="M40,162H44"/><text x="35" y="166" text-anchor="end" font-size="12" fill="currentColor" stroke="none">2</text><path d="M40,134H44"/><text x="35" y="138" text-anchor="end" font-size="12" fill="currentColor" stroke="none">4</text><path d="M40,106H44"/><text x="35" y="110" text-anchor="end" font-size="12" fill="currentColor" stroke="none">6</text><path d="M40,78H44"/><text x="35" y="82" text-anchor="end" font-size="12" fill="currentColor" stroke="none">8</text><path d="M40,50H44"/><text x="35" y="54" text-anchor="end" font-size="12" fill="currentColor" stroke="none">10</text><text x="44" y="14" text-anchor="start" font-size="12" fill="currentColor" stroke="none">grams from 100 mL</text><rect x="66" y="152.2" width="50" height="37.8" class="uf" fill-opacity="0.75" stroke="none"/><rect x="66" y="97.6" width="50" height="54.6" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="4 3" fill="#E0B400" fill-opacity="0.12"/><rect x="66" y="152.2" width="50" height="37.8"/><text x="91" y="90.6" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">6.6</text><text x="91" y="180" text-anchor="middle" font-size="13" fill="currentColor" stroke="none" font-weight="700">2.70</text><text x="91" y="207" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">cow</text><rect x="158" y="139.6" width="50" height="50.4" class="uf" fill-opacity="0.75" stroke="none"/><rect x="158" y="44.4" width="50" height="95.2" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="4 3" fill="#E0B400" fill-opacity="0.12"/><rect x="158" y="139.6" width="50" height="50.4"/><text x="183" y="37.4" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">10.4</text><text x="183" y="180" text-anchor="middle" font-size="13" fill="currentColor" stroke="none" font-weight="700">3.60</text><text x="183" y="207" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">buffalo</text><rect x="250" y="159.8" width="50" height="30.2" class="uf" fill-opacity="0.75" stroke="none"/><rect x="250" y="116.4" width="50" height="43.4" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="4 3" fill="#E0B400" fill-opacity="0.12"/><rect x="250" y="159.8" width="50" height="30.2"/><text x="275" y="109.4" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">5.3</text><text x="275" y="180" text-anchor="middle" font-size="13" fill="currentColor" stroke="none" font-weight="700">2.16</text><text x="275" y="207" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">cow, with</text><text x="275" y="222" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">20 % water</text></svg>
caption: Solid: casein. Dashed: fat still in the curd. The number on top is what an unwashed curd would weigh (sample readings).
part: 130, 60 | Before washing | Curd and fat weighed together: far too heavy.
part: 318, 140 | The dashed part | Fat. A solvent washes it out.
part: 137, 168 | The solid part | Casein, the number you want.
```

```ng-draw
id: draw-casein-bars
title: Draw the bar chart
svg: ref: notes#ip-bars
time: 5
```

Without the solvent wash, cow's milk seems to hold 6.6 g of "casein". The error is not small: it is more than the answer.

Next, a harder question. A milk gives 2.70 g. Is it pure cow's milk? Slide the graph before you reply.

```ng-graph
id: ip-watered
title: Casein as water is added
x: water (%) | 0 | 50
y: casein (g) | 0 | 4
curve: casein | c*(1-x/100)
slider: c | pure milk (g) | 2.4 | 4 | 0.05 | 2.7
preset: Cow's milk | c=2.7
preset: Buffalo's milk | c=3.6
note: Buffalo's milk with 25 % water gives 2.7 g too, the same as pure cow's milk.
```

So the number alone cannot prove that milk is pure. An honest conclusion says exactly what was shown: *these three samples gave these masses*. It does not say *this dairy is dishonest*.

```ng-numerical
id: ip-water-added
title: How much water?
question: Pure milk of one kind gives {{c:2}} g of casein in 100 mL. A diluted sample of the same milk gives {{f:2}} g. What percentage of the sample is added water?
var: c | 2.60 | 3.60 | 0.10
var: f | 1.60 | 2.40 | 0.10
answer: 100*(1-f/c)
unit: %
dp: 0
tol: 3
step: Milk left in 100 mL $=\dfrac{ {{f:2}} }{ {{c:2}} }\times100={{100*f/c:0}}$ mL
step: Added water $=100-{{100*f/c:0}}=$ **{{100*(1-f/c):0}} %**
```

<aside class="side-note"><b>Side note:</b> Mother's milk has much less casein than cow's milk, and more whey protein. Its curd is softer, so a baby's stomach empties faster. That is one reason why plain cow's milk is not advised before the first birthday.</aside>

**In one breath:** Wash out the fat before you weigh, plot bars, and claim only what your samples show.

## A trap inside the guava project

This topic looks easy. Boil the crushed fruit in water, filter, add dilute $\ce{H2SO4}$, and titrate warm with 0.001 M $\ce{KMnO4}$. One [[titration]] for each stage of ripeness.

But permanganate does not look for oxalate. It takes electrons from **anything** that will give them. Guava is famous for vitamin C, about 200 mg in 100 g, and vitamin C gives electrons easily. The oxalate in our sample is only 18 mg.

<figure class="fig" id="ip-rival">
<svg viewBox="0 0 344 172" role="img" aria-label="Electrons given to permanganate by the oxalate and by the vitamin C in the same guava" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="12" y="22" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">oxalate, 18 mg</text><rect x="12" y="30" width="40.9" height="26" fill="#E0B400" fill-opacity="0.85"/><text x="62" y="48" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">0.41</text><text x="12" y="84" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">vitamin C, 200 mg</text><rect x="12" y="92" width="227" height="26" class="uf" fill-opacity="0.6"/><text x="247" y="110" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">2.27</text><path d="M12,130V136M12,133H239M239,130V136" stroke-width="1"/><text x="12" y="156" text-anchor="start" font-size="12" fill="currentColor" stroke="none">electrons for permanganate, mmol in 100 g</text></svg>
<figcaption>In the same 100 g of guava, vitamin C can give over five times as many electrons as the oxalate (two for each molecule).</figcaption>
</figure>

If most of the vitamin C reaches the flask, you are measuring vitamin C. **The repair:** catch the oxalate first.

```ng-steps
id: ip-guava-steps
title: Oxalate only
step: Boil 100 g of crushed guava with water, filter, and make the clear liquid up to **250 mL**.
step: Take **50 mL**. Add calcium chloride solution. White calcium oxalate settles: $\ce{Ca^2+ + C2O4^2- -> CaC2O4 v}$.
step: Leave it for some hours. Filter and **wash well**. Vitamin C and sugars go away with the washings.
step: Dissolve the white solid in warm dilute $\ce{H2SO4}$. The oxalate is free again, and alone.
step: Titrate at 50–60 °C with 0.0010 M $\ce{KMnO4}$ to the first lasting pink.
```

```ng-derive
id: derive-oxalate-mass
title: From titre to milligrams
prompt: 50 mL of a 250 mL extract from 100 g of guava needed V mL of M molar permanganate. Find the oxalate ($\ce{C2O4^2-}$, 88 g mol⁻¹) in 100 g of fruit, in mg.
time: 5
check: Permanganate used $=MV$ mmol | 1
check: 2 mol of $\ce{MnO4-}$ take 5 mol of oxalate, so oxalate in 50 mL $=\frac52MV$ mmol | 1
check: The whole extract is 5 times larger: $\frac52MV\times5$ mmol in 100 g | 1
check: Multiply by 88: mass $=1100\,MV$ mg | 1
```

:::skeleton Worked calculation (sample readings)
**Given:** $M=0.0010$ M, $V=16.4$ mL

$$\begin{aligned}n(\ce{MnO4-})&=0.0010\times16.4\\&=0.0164\ \text{mmol}\\[4pt]n(\text{oxalate})&=\tfrac52\times0.0164\\&=0.0410\ \text{mmol}\\[4pt]\text{in 250 mL}&=5\times0.0410\\&=0.205\ \text{mmol}\\[4pt]\text{mass}&=0.205\times88\\&=\boxed{18.0\ \text{mg in 100 g}}\end{aligned}$$
:::

Repeat with half-ripe and fully ripe fruit from the same tree. Reports disagree about whether oxalate rises or falls as guava ripens, so do not copy a conclusion. Write down what your own three numbers say.

```ng-numerical
id: ip-oxalate-find
title: Your turn: oxalate in 100 g
question: 50 mL out of a 250 mL extract from 100 g of guava needs {{V:1}} mL of 0.0010 M permanganate, after the oxalate was separated. Find the oxalate (88 g mol⁻¹) in 100 g of the fruit.
var: V | 8 | 20 | 0.4
answer: 1.1*V
unit: mg
dp: 1
tol: 2
step: Oxalate in 50 mL $=\frac52\times0.0010\times{{V:1}}={{0.0025*V:4}}$ mmol
step: In 250 mL: ${{0.0125*V:4}}$ mmol
step: Mass $={{0.0125*V:4}}\times88=$ **{{1.1*V:1}} mg**
```

```ng-explain
id: ip-check-blank
prompt: How could you show, with one extra titration, that something other than oxalate uses up permanganate in guava juice? Three lines.
lines: 3
answer: Take the clear liquid left after calcium chloride has removed the oxalate. Add dilute sulphuric acid and titrate it warm with the same permanganate. If it still decolourises permanganate, other reducing substances such as vitamin C are present, and a direct titration of the juice gives too high a value.
```

**In one breath:** Permanganate counts every electron giver; separate the oxalate as its calcium salt, then titrate that alone.

## Projects that measure a rate

Two topics on the list are really Ch 3 in the kitchen.

**Starch and saliva.** The [[enzyme]] is [[amylase]]. Mix starch solution with a little diluted saliva in a water bath. Every minute, put two drops into fresh iodine solution. Blue-black means starch is still there. The time until the iodine **stays brown** is your reading.

Add a little salt too: chloride ions switch amylase fully on. Use only your own saliva, and wash the glass yourself.

| Bath (°C) | Time to stay brown (min) | 1/time (min⁻¹) |
|---|---|---|
| 20 | 12 | 0.08 |
| 37 | 4 | 0.25 |
| 50 | 7 | 0.14 |
| 70 | still blue after 30 | 0 |

*(sample readings)*

The rate climbs, as in every reaction, and then falls. Heat unfolds the enzyme, and at 70 °C it is finished. Acid does the same: amylase works best near pH 7, so it stops soon after food reaches the stomach.

```ng-video
id: video-amylase
title: Action of Salivary Amylase on Starch - MeitY OLabs
youtube: https://www.youtube.com/watch?v=iaqxTaXit9M
channel: amritacreate
note: Rule the table of time against iodine colour before you start, and fill it in as the drops change.
```

**[[Fermentation]].** [[Yeast]] turns sugar into ethanol and carbon dioxide:

$$\begin{aligned}&\ce{C6H12O6}\\&\quad\ce{-> 2C2H5OH + 2CO2}\end{aligned}$$

NCERT's manual watches a balloon fill. A balloon gives you "bigger" and "smaller". An upturned measuring cylinder gives you **millilitres**, and so a graph.

```ng-figure
id: ip-ferm
title: Catching the gas
svg:
<svg viewBox="0 0 350 214" role="img" aria-label="A flask of flour paste and yeast sends its gas through a tube into an upturned measuring cylinder full of water" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M46,136L30,176A6,6 0 0 0 36,184H112A6,6 0 0 0 118,176L102,136Z" fill="#E0B400" fill-opacity="0.22" stroke="none"/><path d="M62,64V96L30,176A6,6 0 0 0 36,184H112A6,6 0 0 0 118,176L86,96V64"/><circle cx="58" cy="158" r="3" stroke-width="1"/><circle cx="76" cy="150" r="2.4" stroke-width="1"/><circle cx="90" cy="166" r="3" stroke-width="1"/><circle cx="70" cy="172" r="2.4" stroke-width="1"/><circle cx="66" cy="142" r="2" stroke-width="1"/><circle cx="84" cy="140" r="2" stroke-width="1"/><rect x="60" y="54" width="28" height="16" fill="currentColor" fill-opacity="0.35" rx="2"/><path d="M74,84V32H196V168H246V158" stroke-width="4"/><path d="M74,84V32H196V168H246V158" stroke="#fff" stroke-width="1.4"/><rect x="172" y="122" width="150" height="62" fill="currentColor" fill-opacity="0.06" stroke="none"/><path d="M172,104V184H322V104"/><path d="M172,122H226M266,122H322" stroke-width="1"/><rect x="226" y="82" width="40" height="70" fill="currentColor" fill-opacity="0.08" stroke="none"/><path d="M226,152V36A8,8 0 0 1 234,28H258A8,8 0 0 1 266,36V152"/><path d="M226,82H266" stroke-width="1"/><path d="M256,50H266" stroke-width="1"/><path d="M256,66H266" stroke-width="1"/><path d="M256,82H266" stroke-width="1"/><path d="M256,98H266" stroke-width="1"/><path d="M256,114H266" stroke-width="1"/><circle cx="246" cy="146" r="2.4" stroke-width="1"/><circle cx="244" cy="130" r="2.6" stroke-width="1"/><circle cx="248" cy="108" r="3" stroke-width="1"/><text x="74" y="204" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">flour, water, yeast</text><text x="247" y="204" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">trough of water</text><text x="284" y="60" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">CO₂</text></svg>
caption: The gas pushes water out of the cylinder, so its volume can be read.
part: 18, 146 | The food | The same mass, water and yeast every time.
part: 110, 58 | Rubber stopper | Airtight, or the gas is lost.
part: 140, 18 | Delivery tube | Never let it dip into the paste.
part: 290, 86 | Gas collected | Read the volume every five minutes.
```

```ng-draw
id: draw-ferm
title: Draw the gas set-up
svg: ref: notes#ip-ferm
time: 5
```

```ng-numerical
id: ip-sugar-used
title: Sugar behind the bubbles
question: Yeast in a flour paste gives {{V}} mL of CO₂ at 25 °C and 1 atm. How many milligrams of glucose (180 g mol⁻¹) were fermented? (Molar volume 24.5 L mol⁻¹)
var: V | 20 | 100 | 5
answer: V/24.5/2*180
unit: mg
dp: 0
tol: 2
step: $\ce{CO2}$: $\dfrac{ {{V}} }{24.5}={{V/24.5:2}}$ mmol
step: One glucose gives 2 $\ce{CO2}$: ${{V/49:2}}$ mmol of glucose
step: Mass $={{V/49:2}}\times180=$ **{{V/24.5/2*180:0}} mg**
```

:::tip Which one ferments faster?
Compare gas from the **same mass** of each food at the **same temperature** with the same yeast. Read every flask at the same times. Otherwise the winner is only the bigger spoonful.
:::

**In one breath:** Pick a clear end (iodine stays brown, so many mL of gas), time it, and change only temperature, pH or food.

## Is the food honest?

An [[adulterant]] is something cheaper or harmful mixed into food. Each test below uses a difference you already know. Always run the same test on a sample you trust.

```ng-fill
id: ip-adulterants
title: Test, sign and reason
cols: Food and test | If adulterated
row: Sugar + dilute HCl | [[fizzes: chalk is a carbonate]]
row: Turmeric in water + a little conc. HCl, then more water | [[pink stays after dilution: metanil yellow, a dye]]
row: Chilli powder dropped on water | [[colour spreads through the water: a soluble dye]]
row: Peppercorns stirred into water | [[some float: papaya seeds are lighter]]
row: Melted butter + sugar + conc. HCl, shaken | [[crimson acid layer: vanaspati]]
```

**Look closely at turmeric.** Pure turmeric also turns pinkish with strong acid, but the pink fades when you add water. Only the pink that *stays* is a warning. Without the pure sample beside it you would accuse an honest shop.

The red of real chilli dissolves in oil, not in water. Vanaspati is caught because Indian law had a little sesame oil mixed into it as a marker, and sesame oil gives the crimson colour.

<aside class="side-note"><b>Side note:</b> This is not a small matter. In 1998 bad mustard oil made more than 3,000 people ill in Delhi, and about 60 died. Their legs swelled and their hearts failed: epidemic dropsy, the disease caused by oil from argemone seeds, which look like mustard. A simple colour test can find that oil.</aside>

:::tip Safety and honesty
Concentrated acid only with goggles and a teacher. Never taste a sample. **[[Essential oil|essential-oil]] project:** petroleum ether catches fire from a distant flame, so distil it on a heating mantle, never over a burner. Write "sample B, bought loose", not the name of the shop.
:::

```ng-explain
id: ip-turmeric-explain
prompt: You add acid to a turmeric sample and it turns pink. In two lines, say what you do before you write "adulterated".
lines: 2
answer: I add water and see whether the pink stays, and I run the same test on turmeric I ground myself. Only if the sample stays pink and the pure one fades do I report a dye.
```

**In one breath:** One property for each cheat (fizz, float, spread, stay pink), and a trusted sample beside every test.

## Writing it up

| Page | What goes on it |
|---|---|
| Title, certificate, thanks | your school's format |
| Aim | one sentence with *what changes* and *what is measured* |
| Theory | half a page, with the equation |
| Method | your steps, with a labelled drawing |
| Readings | every trial, also the bad ones |
| Working and graph | one calculation in full |
| Result | the number, the unit, the limit |
| Errors and next step | what you would change |
| Sources | books and sites you used |

```ng-explain
id: ip-one-minute
prompt: Write what you will say when the examiner asks, "Tell me about your project." Use the casein project. Five lines.
lines: 5
answer: I compared the casein in three milks. I warmed 100 mL of each to 50 °C, added dilute acid until the casein clumped near pH 4.6, filtered, washed out the fat, dried and weighed. Cow's milk gave 2.70 g and buffalo's 3.60 g. Cow's milk with one-fifth water gave 2.16 g, just as I had calculated, so the method works. My largest error was fat and water left in the curd, so I dried it until the mass stopped changing.
```

Ten honest pages beat thirty copied ones. You will be asked about every line in the file, and "I got it from the internet" ends the conversation badly.

**In one breath:** Aim, method, all readings, one full working, a result with its limit, and sources; then practise saying it in one minute.
