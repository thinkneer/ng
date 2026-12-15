# Ch 10 · How Quantities Combine: Understanding Data

Your class's average in a test is 70 and the other section's is 80. Is the average of both sections 75? Very often, **no**. A glass of sweet lemonade poured into a jug of plain lemonade: is the mix "halfway sweet"? Only sometimes. And a chart that shows one family spends half its money on food: does that family spend *more* on food than another? Not necessarily. This chapter is about what happens when quantities are **put together**: groups of data, mixtures, marks with different importance, and the bars of a chart. One question runs through it: **when things combine, how much does each part count?**

:::tip You need from earlier
- **Average (mean)** (Class 6–8): add the values, divide by how many there are.
- **Percentages and ratios** (Class 6–8): 12% of 300 mL is 36 mL; a ratio 2 : 3 : 5 splits a whole into 10 parts.
- **Linear equations in one variable** (Ch 2): solving $0.05(40+y)=2.8+0.035y$ type equations.
- **Bar graphs and pie charts** (Class 6–8): reading a value from a bar; a share as an angle.
:::

**Where this goes next:** Class 10 Chapter 13, *Statistics*, where the mean of grouped data is exactly a weighted mean (each class mark weighted by its frequency), and every later chapter that reads a chart.

## The average of averages trap

A quiz club has 12 members from Class 9 and 4 from Class 6. In a quiz the Class 9 members average 18 marks and the Class 6 members average 10. What is the club's [[average]]?

The quick answer, $\tfrac{18+10}{2}=14$, treats the two groups as if they were the same size. They are not: there are three times as many Class 9 members. Go back to what an average **means**: total of all the marks ÷ number of members.

- Class 9 total: $12\times18=216$ (an average of 18 over 12 people)
- Class 6 total: $4\times10=40$

$$\text{club average}=\frac{216+40}{12+4}=\frac{256}{16}=16$$

The true average, 16, is closer to 18 than to 10, because most members scored around 18. The "average of the averages" gave each **group** one vote; the real average gives each **member** one vote.

:::tip Multiply back to totals
An average times its count gives back the total: average 18 over 12 members means 216 marks in all. Always rebuild totals before combining.
:::

```ng-fill
id: trap-check
title: Two ways to combine, checked
cols: Groups | Average of averages | True average
row: 12 at 18, 4 at 10 | 14 | [[16]]
row: 5 at 60, 5 at 80 | 70 | [[70]]
row: 2 at 60, 8 at 80 | 70 | [[76]]
```

<aside class="side-note admin-link"><b>Watch on YouTube:</b> <a href="https://www.youtube.com/watch?v=ebEkn-BiW5k">Simpson's Paradox</a> · minutephysics. How combining groups can flip a comparison, the extreme form of the trap in this section. Make your own two-class marks table on paper where this happens. <i>Opens YouTube in a new tab.</i></aside>

**In one breath:** An average of averages is right only by luck. Turn each average back into a total (average × count), add the totals and divide by the total count.

## The combined average formula

Let one collection have $n$ values with average $a$, and another have $m$ values with average $b$. Their totals are $an$ and $bm$, so

:::formula Combined average of two groups
$$\bar{x}=\frac{an+bm}{n+m}$$
:::

The same works for three groups with averages $a, b, c$ and sizes $p, q, r$: $\bar{x}=\dfrac{ap+bq+cr}{p+q+r}$.

**When does the simple average work?** When the groups are the **same size**. Put $q=r=p$:

$$\frac{ap+bp+cp}{3p}=\frac{(a+b+c)p}{3p}=\frac{a+b+c}{3}$$

A walker logs steps 6 days a week. Her weekly averages for three weeks are 7200, 8100 and 9000 steps a day. Every week has 6 days, so the overall daily average is simply $\tfrac{7200+8100+9000}{3}=8100$. But if week 3 had only 3 walking days, the weeks no longer count equally:

$$\frac{7200\times6+8100\times6+9000\times3}{6+6+3}$$

$$=\frac{118800}{15}=7920$$

```ng-derive
id: derive-combined-average
title: Derive the combined average, and when the simple average is enough
prompt: Two groups have $n$ and $m$ values with averages $a$ and $b$. Derive the average of the combined group, and show that it equals $\tfrac{a+b}{2}$ when $n=m$.
time: 5
check: Sum of group 1 is $an$ and sum of group 2 is $bm$ (from the meaning of average) | 1
check: Combined average $=\dfrac{an+bm}{n+m}$ (total ÷ total count) | 1
check: Put $m=n$: $\dfrac{an+bn}{2n}=\dfrac{(a+b)n}{2n}=\dfrac{a+b}{2}$ | 1
```

```ng-numerical
id: combined-average-fresh
title: Two sections, one average
question: Section A has {{n1}} students with an average of {{a1}} marks; Section B has {{n2}} students with an average of {{a2}} marks. Find the average of all the students.
var: n1 | 20 | 40 | 2
var: a1 | 55 | 75 | 1
var: n2 | 10 | 30 | 2
var: a2 | 65 | 85 | 1
answer: (n1*a1 + n2*a2)/(n1 + n2)
dp: 2
tol: 1
step: Totals: ${{n1}}\times{{a1}}={{n1*a1}}$ and ${{n2}}\times{{a2}}={{n2*a2}}$
step: $\bar{x}=\dfrac{ {{n1*a1}}+{{n2*a2}} }{ {{n1+n2}} }=$ **{{(n1*a1+n2*a2)/(n1+n2):2}}**
```

**In one breath:** Combined average = (sum of all totals) ÷ (sum of all counts) = (an + bm)/(n + m). Only when the groups are the same size does it equal the plain average of the averages.

## Mixtures: the mix lies between, closer to the bigger part

The same idea works for [[mixtures|mixture]]. The [[concentration]] of sugar in a drink is $\dfrac{\text{amount of sugar}}{\text{amount of drink}}$.

**Equal amounts.** Two glasses of lemonade, each $y$ mL, one 6% sugar and one 12% sugar, are poured together:

$$\frac{0.06y+0.12y}{y+y}=\frac{0.18y}{2y}=0.09=9\%$$

Exactly midway, like the walker's equal weeks.

**Unequal amounts.** A jug of 600 mL at 8% sugar and a glass of 300 mL at 14% sugar:

$$\frac{600\times0.08+300\times0.14}{600+300}$$

$$=\frac{48+42}{900}=\frac{90}{900}=10\%$$

Not 11%: the mix is pulled towards 8%, because twice as much of it came from the jug. Think of a see-saw: put 600 mL at the 8% mark and 300 mL at the 14% mark; it balances at 10%, where $600\times2=300\times4$.

```ng-figure
id: balance-mean
title: A mixture balances like a see-saw
svg:
<svg viewBox="0 0 320 170" role="img" aria-label="A beam balanced on a pivot at 10 percent: 600 millilitres at 8 percent on the left, 300 millilitres at 14 percent on the right" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M30.0,100 H290.0" stroke-width="3"/><path d="M30.0,100 V106" stroke-width="1"/><text x="30.0" y="120" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">7%</text><path d="M62.5,100 V106" stroke-width="1"/><text x="62.5" y="120" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">8%</text><path d="M95.0,100 V106" stroke-width="1"/><text x="95.0" y="120" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">9%</text><path d="M127.5,100 V106" stroke-width="1"/><path d="M160.0,100 V106" stroke-width="1"/><text x="160.0" y="120" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">11%</text><path d="M192.5,100 V106" stroke-width="1"/><text x="192.5" y="120" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">12%</text><path d="M225.0,100 V106" stroke-width="1"/><text x="225.0" y="120" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">13%</text><path d="M257.5,100 V106" stroke-width="1"/><text x="257.5" y="120" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">14%</text><path d="M290.0,100 V106" stroke-width="1"/><text x="290.0" y="120" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">15%</text><path d="M127.5,102 L115.5,128 H139.5 Z" fill="#E0B400" stroke="none"/><rect x="44.5" y="82" width="16" height="16" class="u" stroke-width="1.5"/><rect x="62.5" y="82" width="16" height="16" class="u" stroke-width="1.5"/><rect x="44.5" y="64" width="16" height="16" class="u" stroke-width="1.5"/><rect x="62.5" y="64" width="16" height="16" class="u" stroke-width="1.5"/><rect x="44.5" y="46" width="16" height="16" class="u" stroke-width="1.5"/><rect x="62.5" y="46" width="16" height="16" class="u" stroke-width="1.5"/><rect x="248.5" y="82" width="16" height="16" class="u" stroke-width="1.5"/><rect x="248.5" y="64" width="16" height="16" class="u" stroke-width="1.5"/><rect x="248.5" y="46" width="16" height="16" class="u" stroke-width="1.5"/><text x="62.5" y="34" fill="currentColor" stroke="none" font-size="11" text-anchor="middle">600 mL at 8%</text><text x="257.5" y="34" fill="currentColor" stroke="none" font-size="11" text-anchor="middle">300 mL at 14%</text><path d="M62.5,140 H127.5 M127.5,140 H257.5" stroke-width="1" stroke-dasharray="3 3"/><text x="95.0" y="154" fill="currentColor" stroke="none" font-size="11" text-anchor="middle">2 steps</text><text x="192.5" y="154" fill="currentColor" stroke="none" font-size="11" text-anchor="middle">4 steps</text><text x="127.5" y="166" fill="currentColor" stroke="none" font-size="11" text-anchor="middle" font-weight="bold">mix: 10%</text></svg>
caption: Twice the amount sits at half the distance: 600 × 2 = 300 × 4, so the mix is 10%, not the midway 11%.
part: 127.5, 115 | Balance point: the mix | The concentration of the mixture, 10%.
part: 62.5, 66 | 600 mL at 8% | The bigger amount pulls the balance point towards it.
part: 257.5, 66 | 300 mL at 14% | The smaller amount sits twice as far from the balance point.
```

```ng-graph
id: mixing-graph
title: Pour in more of the second drink
x: mL of drink 2 added | 0 | 2000
y: sugar % | 0 | 20
curve: mix | (w1*c1 + x*c2)/(w1 + x)
curve: drink 1 | c1 + 0*x
curve: drink 2 | c2 + 0*x
slider: c1 | drink 1 sugar % | 0 | 20 | 1 | 8
slider: c2 | drink 2 sugar % | 0 | 20 | 1 | 14
slider: w1 | mL of drink 1 | 100 | 1500 | 100 | 600
preset: Our jug and glass | c1=8, c2=14, w1=600
preset: Diluting with water | c1=12, c2=0, w1=500
note: The mix always stays between the two lines. At 300 mL it reads 10%; it climbs towards drink 2's line but never crosses it, however much you pour.
```

```ng-mnemonic
id: bigger-pulls
title: Where the mix lands
trick: **"Between, and the bigger part pulls."**
meaning: A mixture's concentration lies between the two concentrations, closer to the one there is more of; equal amounts land exactly midway.
prompt: Where does the concentration of a mixture of two drinks lie?
```

```ng-numerical
id: mix-fresh
title: Concentration of a mix
question: {{v1}} mL of a drink with {{c1}}% sugar is mixed with {{v2}} mL of a drink with {{c2}}% sugar. Find the sugar concentration of the mixture, in %.
var: v1 | 100 | 800 | 100
var: c1 | 4 | 10 | 1
var: v2 | 100 | 800 | 100
var: c2 | 11 | 18 | 1
answer: (v1*c1 + v2*c2)/(v1 + v2)
dp: 2
tol: 1
step: Sugar: ${{v1}}\times\dfrac{ {{c1}} }{100}+{{v2}}\times\dfrac{ {{c2}} }{100}={{(v1*c1+v2*c2)/100:2}}$ g (taking 1 mL ≈ 1 g)
step: Concentration $=\dfrac{ {{(v1*c1+v2*c2)/100:2}} }{ {{v1+v2}} }\times100=$ **{{(v1*c1+v2*c2)/(v1+v2):2}}%**
```

**In one breath:** Concentration of a mix = total amount of the substance ÷ total amount of mixture. It lies between the two starting concentrations, midway for equal amounts and closer to the bigger amount otherwise, like a see-saw.

## Finding a missing amount, and adding water

Because the mixture rule is an equation, it can find an unknown, whether the mixture is milk, tea or [[brass]] (copper and zinc melted together). A dairy has 30 L of buffalo milk with 7% fat and wants milk with 4.5% fat by adding cow milk with 3% fat. How much cow milk, $y$ litres?

$$0.045(30+y)=30\times0.07+0.03y$$
$$1.35+0.045y=2.1+0.03y$$
$$0.015y=0.75\quad\Rightarrow\quad y=50\text{ L}$$

Check: $\tfrac{2.1+1.5}{80}=\tfrac{3.6}{80}=4.5\%$. The see-saw agrees: 4.5 is 2.5 away from 7 and 1.5 away from 3, so the amounts must be in the ratio $1.5:2.5=3:5$, and $30:50=3:5$.

**Adding water** is mixing with a 0% liquid. (Sea water's [[salinity]], its saltiness, is about 3.5%; drinking water's is almost 0%.) A lab has 300 mL of a 3% salt solution and needs the 0.9% strength of a saline drip. The salt stays the same: $300\times0.03=9$ g. At 0.9%, 9 g of salt needs $9\div0.009=1000$ mL of solution, so add $1000-300=700$ mL of water. This is [[dilution]].

:::skeleton Water to add for a weaker solution (3 marks)
**Given:** 300 mL at 3%; target 0.9%.<br>**To find:** water to add, $w$ mL.

$$300\times0.03=0.009(300+w)$$
$$9=2.7+0.009w$$
$$w=700$$

$\boxed{700\text{ mL of water}}$ [1 + 1 + 1]
:::

:::tip You can't mix past the ends
Mixing 3% salt water with pure water gives anything from 3% down towards 0%, never 4%. Mixing two solutions can never give a strength outside the range of the two.
:::

```ng-numerical
id: dilution-fresh
title: How much water?
question: A bottle holds {{V}} mL of a {{c}}% salt solution. How much water must be added to bring it down to {{t}}%?
var: V | 100 | 500 | 50
var: c | 2 | 5 | 0.5
var: t | 0.5 | 1.5 | 0.1
answer: V*c/t - V
dp: 0
tol: 1
step: Salt stays the same: ${{V}}\times\dfrac{ {{c}} }{100}={{V*c/100:2}}$ g
step: New volume $=\dfrac{ {{V*c/100:2}} }{ {{t}}/100 }={{V*c/t:1}}$ mL
step: Water to add $={{V*c/t:1}}-{{V}}=$ **{{V*c/t-V:0}} mL**
```

**In one breath:** Write "substance before = substance after" and solve for the unknown amount. Water counts as a 0% liquid; mixing can only land between the two strengths.

## The weighted mean

Every example so far had the same shape: values $x_1, x_2, \ldots, x_n$, each multiplied by how big or how important it is, $w_1, w_2, \ldots, w_n$, then divided by the sum of those numbers.

:::formula Weighted mean
$$\bar{x}=\frac{w_1x_1+w_2x_2+\cdots+w_nx_n}{w_1+w_2+\cdots+w_n}$$
:::

This is the **[[weighted mean]]** (weighted average); the $w$'s are the **[[weights|weight]]**. They are not always kilograms: they can be counts of people, volumes, days or importance. When all the weights are equal it becomes the ordinary **[[arithmetic mean]]**.

<aside class="discovery"><span class="discovery__kicker">Discovery · Bhillamāla, 628 CE</span><b class="discovery__title">Brahmagupta's mean depth</b><p>In the <i>Brāhmasphuṭasiddhānta</i>, Brahmagupta gives a rule for the mean depth of a pit dug unevenly: multiply each depth by the length dug to that depth, add, and divide by the whole length. Commentators such as Pṛthūdakasvāmī (about 864 CE) later worked examples with it.</p><p class="discovery__why"><b>Why it matters here:</b> his rule is exactly the weighted mean, with lengths as the weights.</p></aside>

**A pit, Brahmagupta's way.** A trench 10 m long is 3 m deep for its first 4 m and 2 m deep for the remaining 6 m. Mean depth $=\dfrac{4\times3+6\times2}{4+6}=\dfrac{24}{10}=2.4$ m.

**Gold, the goldsmith's way.** Pure gold is 24 [[karat]]. Jewellery gold is an [[alloy]], gold mixed with copper or silver, and the same rule finds its purity. Melt 10 g of 22-karat gold with 5 g of 18-karat gold:

$$\frac{10\times22+5\times18}{15}=\frac{310}{15}\approx20.7\text{ karat}$$

<aside class="side-note"><b>Side note:</b> Old Indian goldsmiths measured purity in <i>varṇa</i>, with 16 varṇa for pure gold (equal to 24 karat today). Śrīdharācārya's <i>Pāṭīgaṇita</i> has sums on melting gold of different varṇa together.</aside>

```ng-fill
id: weights-fill
title: What are the weights here?
cols: Situation | Value $x$ | Weight $w$
row: Combining class averages | class average | [[number of students]]
row: Mixing drinks | sugar % | [[volume of each drink]]
row: Mean depth of a pit | depth | [[length dug to that depth]]
row: Purity of melted gold | karat | [[mass of each piece]]
```

**In one breath:** Weighted mean = (sum of weight × value) ÷ (sum of weights). The weights say how much each value counts: a size, an amount, a length or an importance.

## Custom weights: marks and ratings

Sometimes we **choose** the weights to say what matters more. A school combines internal tests, a project and the final exam in the ratio 2 : 3 : 5. Aarav scores 70%, 80% and 62%.

The ratio means the 10 parts are: internals twice, project three times, final five times, as if the list were 70, 70, 80, 80, 80, 62, 62, 62, 62, 62:

$$\frac{70\times2+80\times3+62\times5}{2+3+5}=\frac{690}{10}=69\%$$

The plain average, $\tfrac{70+80+62}{3}\approx70.7\%$, is higher: it ignores that his weakest score, the final, counts for half.

:::tip Make the marks comparable first
If the marks are 18 out of 25, 42 out of 50 and 66 out of 80, change each to a percentage (72%, 84%, 82.5%) **before** weighting. Weighting raw marks out of different totals mixes up the scales.
:::

**Ratings.** A café is rated by one customer 4 for food, 5 for service and 3 for ambience, with weights 5 : 3 : 2. Overall rating $=\dfrac{4\times5+5\times3+3\times2}{10}=\dfrac{41}{10}=4.1$. A shop that keeps changing its products might give recent reviews double weight, so old complaints count less.

**Double every weight** and nothing changes: both the top and the bottom of the fraction double. Only the **ratio** of the weights matters.

```ng-numerical
id: weighted-marks-fresh
title: Annual score with weights
question: Internal tests {{x1}}%, project {{x2}}%, final exam {{x3}}%, combined in the ratio {{w1}} : {{w2}} : {{w3}}. Find the annual score.
var: x1 | 50 | 95 | 1
var: x2 | 50 | 95 | 1
var: x3 | 50 | 95 | 1
var: w1 | 1 | 4 | 1
var: w2 | 1 | 4 | 1
var: w3 | 3 | 6 | 1
answer: (w1*x1 + w2*x2 + w3*x3)/(w1 + w2 + w3)
dp: 1
tol: 1
step: $\bar{x}=\dfrac{ {{w1}}\times{{x1}}+{{w2}}\times{{x2}}+{{w3}}\times{{x3}} }{ {{w1+w2+w3}} }$
step: $=\dfrac{ {{w1*x1+w2*x2+w3*x3}} }{ {{w1+w2+w3}} }=$ **{{(w1*x1+w2*x2+w3*x3)/(w1+w2+w3):1}}%**
```

**In one breath:** Chosen weights say how much each part matters; a ratio 2 : 3 : 5 counts the parts 2, 3 and 5 times. Change marks to percentages first; doubling every weight leaves the mean unchanged.

## Adding or removing a value

An average changes when a value joins or leaves, and the same rebuild-the-total idea handles it.

**One more value.** A cyclist averages 32 km a day for 9 days, then rides 52 km on day 10. Total $=32\times9+52=340$, so the new average is $340\div10=34$ km. Guess first: one big day lifts the average, but only a little, because it is one day in ten.

**Run rate** in cricket is the average number of runs per over. After 10 overs at a [[run rate]] of 7.2 the team has 72 runs; an 11th over of 15 makes it $\tfrac{87}{11}\approx7.91$.

**One value leaves.** Five friends average 40 kg; one weighing 44 kg leaves. Total $200-44=156$, so the four remaining average $156\div4=39$ kg.

**Average price.** You hold 20 shares bought at ₹200; you buy 30 more at ₹150. Average price $=\dfrac{20\times200+30\times150}{50}=\dfrac{8500}{50}=₹170$. To bring the average down to ₹160 instead, you would need $k$ shares at ₹150 with $\tfrac{4000+150k}{20+k}=160$, so $k=80$.

```ng-mnemonic
id: rebuild-total
title: Changing an average
trick: **"Total in, total out."**
meaning: Average × count gives the total; add or remove the value; divide by the new count.
prompt: How do you find a new average when one value is added?
```

```ng-numerical
id: new-average-fresh
title: One more day
question: A stork flies an average of {{a}} km a day for {{n}} days. On the next day it flies {{v}} km. Find its new daily average.
var: n | 8 | 25 | 1
var: a | 30 | 50 | 0.5
var: v | 20 | 70 | 1
answer: (n*a + v)/(n + 1)
dp: 2
tol: 1
step: Old total $={{n}}\times{{a}}={{n*a:1}}$ km
step: New average $=\dfrac{ {{n*a:1}}+{{v}} }{ {{n+1}} }=$ **{{(n*a+v)/(n+1):2}} km**
```

**In one breath:** To add or remove a value, rebuild the total (average × count), change it, and divide by the new count. One value among many moves the average only a little.

## Cluster charts: what is placed side by side

Numbers in a table are hard to compare at a glance; a chart helps.

<aside class="discovery"><span class="discovery__kicker">Discovery · London, 1786</span><b class="discovery__title">The first bar chart</b><p>William Playfair, a Scottish engineer, published <i>The Commercial and Political Atlas</i> in 1786 with line graphs of trade and one chart of bars for Scotland's trade, the first bar chart we know of. In 1801 he drew the first pie charts.</p><p class="discovery__why"><b>Why it matters here:</b> every chart in this chapter is his idea, grown up.</p></aside>

 Here are three families' monthly spending, in ₹ thousand, in four [[categories|category]]:

```ng-fill
id: family-table
title: Monthly spending (₹ thousand)
cols: Family | Food, Rent | Travel, Other
row: P | 12, 14 | 6, 8
row: Q | 10, 6 | 2, 2
row: R | 9, 12 | [[6, 3]]
```

A **[[cluster bar chart]]** draws a group (cluster) of bars side by side, and its [[legend]] (the key above the chart) says which shade is which category. You can cluster by family, as below, or by category (all the Food bars together, then all the Rent bars).

```ng-figure
id: cluster-chart
title: Cluster column chart, clustered by family
svg:
<svg viewBox="0 0 320 214" role="img" aria-label="Cluster column chart: monthly spending of families P, Q and R on food, rent, travel and other, side by side" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M40,24 V170 H312"/><path d="M36,170.0 H40"/><text x="33" y="174.0" fill="currentColor" stroke="none" font-size="10" text-anchor="end">0</text><path d="M36,135.0 H40"/><text x="33" y="139.0" fill="currentColor" stroke="none" font-size="10" text-anchor="end">4</text><path d="M40,135.0 H312" stroke-dasharray="2 4" stroke-opacity="0.35"/><path d="M36,100.0 H40"/><text x="33" y="104.0" fill="currentColor" stroke="none" font-size="10" text-anchor="end">8</text><path d="M40,100.0 H312" stroke-dasharray="2 4" stroke-opacity="0.35"/><path d="M36,65.0 H40"/><text x="33" y="69.0" fill="currentColor" stroke="none" font-size="10" text-anchor="end">12</text><path d="M40,65.0 H312" stroke-dasharray="2 4" stroke-opacity="0.35"/><path d="M36,30.0 H40"/><text x="33" y="34.0" fill="currentColor" stroke="none" font-size="10" text-anchor="end">16</text><path d="M40,30.0 H312" stroke-dasharray="2 4" stroke-opacity="0.35"/><rect x="54" y="65.0" width="14" height="105.0" class="uf" stroke="none"/><rect x="70" y="47.5" width="14" height="122.5" fill="#E0B400" stroke="none"/><rect x="86" y="117.5" width="14" height="52.5" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="102" y="100.0" width="14" height="70.0" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="85" y="185" fill="currentColor" stroke="none" font-size="12" text-anchor="middle">Family P</text><rect x="144" y="82.5" width="14" height="87.5" class="uf" stroke="none"/><rect x="160" y="117.5" width="14" height="52.5" fill="#E0B400" stroke="none"/><rect x="176" y="152.5" width="14" height="17.5" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="192" y="152.5" width="14" height="17.5" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="175" y="185" fill="currentColor" stroke="none" font-size="12" text-anchor="middle">Family Q</text><rect x="234" y="91.2" width="14" height="78.8" class="uf" stroke="none"/><rect x="250" y="65.0" width="14" height="105.0" fill="#E0B400" stroke="none"/><rect x="266" y="117.5" width="14" height="52.5" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="282" y="143.8" width="14" height="26.2" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="265" y="185" fill="currentColor" stroke="none" font-size="12" text-anchor="middle">Family R</text><text x="12" y="100.0" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" transform="rotate(-90 12 100.0)">₹ thousand</text><rect x="40" y="3" width="10" height="10" class="uf" stroke="none"/><text x="54" y="12" fill="currentColor" stroke="none" font-size="11">Food</text><rect x="110" y="3" width="10" height="10" fill="#E0B400" stroke="none"/><text x="124" y="12" fill="currentColor" stroke="none" font-size="11">Rent</text><rect x="180" y="3" width="10" height="10" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="194" y="12" fill="currentColor" stroke="none" font-size="11">Travel</text><rect x="250" y="3" width="10" height="10" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="264" y="12" fill="currentColor" stroke="none" font-size="11">Other</text></svg>
caption: Each family is one cluster of four bars, one per category.
part: 77, 72 | Rent, family P | The tallest bar: ₹14 thousand. Easy to compare within one family.
part: 151, 112 | Food, family Q | Q's biggest category, ₹10 thousand.
part: 273, 140 | Travel, family R | ₹6 thousand; compare with P's travel bar in another cluster.
```

**Which clustering?** Clustered by family (above), questions *inside* a family are easy: "What did Q spend most on?" Clustered by category, questions *across* families are easy: "Which family spent least on rent?" Choose the clustering that puts side by side the bars you want to compare.

But "Which family spent the most in all?" is hard on both: you must add four bar heights in your head.

```ng-explain
id: which-cluster
prompt: In two lines, say how you would cluster the bars to answer "Which family spent the most on travel?", and why.
lines: 2
answer: Cluster by category, so the three travel bars stand side by side and their heights can be compared directly.
```

**In one breath:** A cluster chart puts bars side by side; cluster by the thing whose bars you want to compare next to each other. Totals are hard to read from it.

## Stacked bar charts: totals and their parts

Put each family's four bars **end to end** instead of side by side, and you get a **[[stacked bar chart]]**: the whole bar is the family's total, and the pieces show what it is made of.

```ng-figure
id: stacked-chart
title: Stacked bar chart of the same spending
svg:
<svg viewBox="0 0 320 206" role="img" aria-label="Stacked bar chart: one bar per family, made of food, rent, travel and other; totals 40, 20 and 30 thousand rupees" fill="none" stroke="currentColor" stroke-width="1.2"><rect x="58.0" y="30" width="72.0" height="40" class="uf" stroke="none"/><text x="94.0" y="63" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">12</text><rect x="130.0" y="30" width="84.0" height="40" fill="#E0B400" stroke="none"/><text x="172.0" y="63" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">14</text><rect x="214.0" y="30" width="36.0" height="40" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="232.0" y="63" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">6</text><rect x="250.0" y="30" width="48.0" height="40" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="274.0" y="63" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">8</text><text x="52" y="55" fill="currentColor" stroke="none" font-size="12" text-anchor="end">P</text><text x="302.0" y="55" fill="currentColor" stroke="none" font-size="11">40</text><rect x="58.0" y="80" width="60.0" height="40" class="uf" stroke="none"/><text x="88.0" y="113" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">10</text><rect x="118.0" y="80" width="36.0" height="40" fill="#E0B400" stroke="none"/><text x="136.0" y="113" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">6</text><rect x="154.0" y="80" width="12.0" height="40" fill="currentColor" fill-opacity="0.4" stroke="none"/><rect x="166.0" y="80" width="12.0" height="40" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="52" y="105" fill="currentColor" stroke="none" font-size="12" text-anchor="end">Q</text><text x="182.0" y="105" fill="currentColor" stroke="none" font-size="11">20</text><rect x="58.0" y="130" width="54.0" height="40" class="uf" stroke="none"/><text x="85.0" y="163" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">9</text><rect x="112.0" y="130" width="72.0" height="40" fill="#E0B400" stroke="none"/><text x="148.0" y="163" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">12</text><rect x="184.0" y="130" width="36.0" height="40" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="202.0" y="163" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">6</text><rect x="220.0" y="130" width="18.0" height="40" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="229.0" y="163" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">3</text><text x="52" y="155" fill="currentColor" stroke="none" font-size="12" text-anchor="end">R</text><text x="242.0" y="155" fill="currentColor" stroke="none" font-size="11">30</text><path d="M58,26 V178 H308"/><path d="M58.0,178 V182"/><text x="58.0" y="194" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">0</text><path d="M118.0,178 V182"/><text x="118.0" y="194" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">10</text><path d="M178.0,178 V182"/><text x="178.0" y="194" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">20</text><path d="M238.0,178 V182"/><text x="238.0" y="194" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">30</text><path d="M298.0,178 V182"/><text x="298.0" y="194" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">40</text><rect x="58" y="5" width="10" height="10" class="uf" stroke="none"/><text x="72" y="14" fill="currentColor" stroke="none" font-size="11">Food</text><rect x="122" y="5" width="10" height="10" fill="#E0B400" stroke="none"/><text x="136" y="14" fill="currentColor" stroke="none" font-size="11">Rent</text><rect x="186" y="5" width="10" height="10" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="200" y="14" fill="currentColor" stroke="none" font-size="11">Travel</text><rect x="250" y="5" width="10" height="10" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="264" y="14" fill="currentColor" stroke="none" font-size="11">Other</text></svg>
caption: P spends ₹40 thousand, R ₹30 thousand, Q ₹20 thousand: the totals are read straight off the bar ends.
part: 180, 39 | Rent piece of P's bar | 14 units long: it starts at 12 (after food), not at 0.
part: 88, 89 | Food piece of Q's bar | Starts at 0, so it is the easiest piece to read.
part: 270, 178 | Scale (₹ thousand) | The full length of a bar is that family's total.
```

**What gets easier:** totals ("Who spent most overall?" P), and the fraction a piece makes of its own bar (P's rent is 14 of 40, about a third).

**What gets harder:** only the first piece starts at 0. To read P's rent you subtract: it runs from 12 to 26, so it is 14. Comparing the same category across bars is harder too, because the pieces start at different places.

```ng-draw
id: draw-stacked
title: Draw the stacked bar chart
svg: ref: notes#stacked-chart
time: 5
```

```ng-fill
id: stacked-read
title: Read it off the stacked chart
cols: Question | Answer
row: Total spending of family R | [[₹30 thousand]]
row: Where Q's rent piece starts and ends | [[10 to 16]]
row: Fraction of P's spending on food | [[12/40 = 30%]]
```

**In one breath:** A stacked bar chart joins the parts end to end, so each bar's length is a total. Totals and "part of its own bar" are easy; reading a middle piece needs a subtraction.

## The 100% stacked bar chart: shares, not amounts

Now stretch every family's bar to the **same length**, called 100%, and split it in [[proportion]] to the spending. This is a **[[100% stacked bar chart|hundred-percent-stacked-bar-chart]]**. Each piece shows a [[percentage]] of that family's own total.

To make it, turn each row into percentages. Family R spent 9, 12, 6, 3 out of 30:

$$\frac{9}{30}\times100=30\%,\ \ \frac{12}{30}\times100=40\%$$

$$\frac{6}{30}\times100=20\%,\ \ \frac{3}{30}\times100=10\%$$

```ng-steps
id: make-percent-bar
title: From a table row to a 100% bar
step: **Add the row.** Family R: $9+12+6+3=30$ thousand rupees. This total becomes 100%.
step: **Divide each part by the total and multiply by 100.** Food 30%, rent 40%, travel 20%, other 10%.
step: **Check** that the shares add to 100%: $30+40+20+10=100$.
step: **Draw** a bar of the fixed length (say 10 cm) and mark pieces of 3 cm, 4 cm, 2 cm and 1 cm, in the same order for every family.
```

```ng-figure
id: percent-chart
title: 100% stacked bar chart of the same spending
svg:
<svg viewBox="0 0 320 206" role="img" aria-label="100% stacked bar chart: each family bar has the same length and is split into the shares of food, rent, travel and other" fill="none" stroke="currentColor" stroke-width="1.2"><rect x="40.0" y="30" width="78.0" height="40" class="uf" stroke="none"/><text x="79.0" y="63" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">30%</text><rect x="118.0" y="30" width="91.0" height="40" fill="#E0B400" stroke="none"/><text x="163.5" y="63" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">35%</text><rect x="209.0" y="30" width="39.0" height="40" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="228.5" y="63" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">15%</text><rect x="248.0" y="30" width="52.0" height="40" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="274.0" y="63" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">20%</text><text x="34" y="55" fill="currentColor" stroke="none" font-size="12" text-anchor="end">P</text><rect x="40.0" y="80" width="130.0" height="40" class="uf" stroke="none"/><text x="105.0" y="113" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">50%</text><rect x="170.0" y="80" width="78.0" height="40" fill="#E0B400" stroke="none"/><text x="209.0" y="113" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">30%</text><rect x="248.0" y="80" width="26.0" height="40" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="261.0" y="113" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">10%</text><rect x="274.0" y="80" width="26.0" height="40" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="287.0" y="113" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">10%</text><text x="34" y="105" fill="currentColor" stroke="none" font-size="12" text-anchor="end">Q</text><rect x="40.0" y="130" width="78.0" height="40" class="uf" stroke="none"/><text x="79.0" y="163" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">30%</text><rect x="118.0" y="130" width="104.0" height="40" fill="#E0B400" stroke="none"/><text x="170.0" y="163" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">40%</text><rect x="222.0" y="130" width="52.0" height="40" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="248.0" y="163" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">20%</text><rect x="274.0" y="130" width="26.0" height="40" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="287.0" y="163" fill="currentColor" stroke="none" font-size="10" text-anchor="middle" font-weight="bold">10%</text><text x="34" y="155" fill="currentColor" stroke="none" font-size="12" text-anchor="end">R</text><path d="M40,26 V178 H306"/><path d="M40.0,178 V182"/><text x="40.0" y="194" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">0%</text><path d="M105.0,178 V182"/><text x="105.0" y="194" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">25%</text><path d="M170.0,178 V182"/><text x="170.0" y="194" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">50%</text><path d="M235.0,178 V182"/><text x="235.0" y="194" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">75%</text><path d="M300.0,178 V182"/><text x="300.0" y="194" fill="currentColor" stroke="none" font-size="10" text-anchor="middle">100%</text><rect x="40" y="5" width="10" height="10" class="uf" stroke="none"/><text x="54" y="14" fill="currentColor" stroke="none" font-size="11">Food</text><rect x="108" y="5" width="10" height="10" fill="#E0B400" stroke="none"/><text x="122" y="14" fill="currentColor" stroke="none" font-size="11">Rent</text><rect x="176" y="5" width="10" height="10" fill="currentColor" fill-opacity="0.4" stroke="none"/><text x="190" y="14" fill="currentColor" stroke="none" font-size="11">Travel</text><rect x="244" y="5" width="10" height="10" fill="none" stroke="currentColor" stroke-width="1.2"/><text x="258" y="14" fill="currentColor" stroke="none" font-size="11">Other</text></svg>
caption: Every bar is the same length. Q spends the biggest share on food (50%), yet the smallest amount in all.
part: 150, 39 | Rent share of P | 35% of P's own total.
part: 92, 89 | Food share of Q | Half of Q's spending, the biggest food share.
part: 276, 178 | 100% mark | Every bar ends here, whatever the family's total.
```

It does the job of a **[[pie chart]]** (each piece is a share of a whole), but lengths along one line are easier to compare than angles of slices turned different ways.

```ng-compare
id: stacked-vs-percent
title: Stacked vs 100% stacked bar chart
cols: Stacked | 100% stacked
row: Bar length | the total amount | always 100%
row: A piece shows | an amount | a share (%)
row: Compare totals? | yes | no
row: Compare shares? | roughly | easily
```

```ng-numerical
id: share-fresh
title: A piece as a percentage
question: A family spends ₹{{f}} thousand on food out of a monthly total of ₹{{T}} thousand. What percentage of its 100% bar is the food piece?
var: T | 20 | 60 | 5
var: s | 0.2 | 0.5 | 0.05
let: f = round(T*s)
answer: f/T*100
dp: 1
tol: 1
step: Share $=\dfrac{ {{f}} }{ {{T}} }\times100$
step: $=$ **{{f/T*100:1}}%**
```

**In one breath:** A 100% stacked bar chart gives every bar the same length and splits it into percentage shares, like a pie chart drawn as a strip. It compares shares, not amounts.

## What a chart can and cannot tell you

An [[inference]] is a conclusion the data really supports. Q spends 50% on food and P spends 30%. Does Q spend more on food? **No**: 50% of 20 is 10, but 30% of 40 is 12. A share only becomes an amount when you know the total.

<aside class="discovery"><span class="discovery__kicker">Discovery · London, 1858</span><b class="discovery__title">A chart that changed hospitals</b><figure><img src="content/class-9/general/maths/art/tl-nightingale-diagram.jpg" alt="Florence Nightingale's two circular diagrams of army deaths by month" loading="lazy" width="200"><figcaption>Florence Nightingale, 1858. Public domain.</figcaption></figure><p>After the Crimean War, Florence Nightingale drew wedge diagrams of soldiers' deaths month by month, coloured by cause. The largest wedges were deaths from preventable disease, far more than from wounds. Her pictures persuaded the government to clean up army hospitals.</p><p class="discovery__why"><b>Why it matters here:</b> showing the parts of a whole well, as stacked charts do, can change what people decide.</p></aside>

Two school libraries make the same point. In library X, 60% of the books are fiction; in library Y, 45%. If X has 200 books and Y has 400, then X has 120 fiction books and Y has 180. Y has the **smaller share but more books**.

:::tip Wrong: "bigger share means more"
A 100% bar shows a part of *its own* total. Comparing shares across bars says nothing about amounts unless the totals are known.
:::

:::tip Wrong: "equal bars mean equal totals"
Every 100% bar has the same length whatever the total. Two 100% bars can come from totals of 20 and 2000.
:::

What **can** be said from a 100% bar: comparisons **inside** one bar ("P spends more on rent than on food"). From a stacked chart you can always make the 100% chart (divide by each total), but **not** the other way round: the totals were thrown away.

One special case: if every total is the same, the two charts look alike. A 24-hour day is a good example. A Class 9 student's day of 8 h sleep, 7 h school, 3 h study, 2 h play and travel, 2 h meals and care, 2 h leisure is a stacked bar of 24 hours **and** a 100% bar at once (sleep $\tfrac{8}{24}\approx33\%$). Sleep is the biggest piece of almost everyone's day, and at this age it is when the body grows and the day's learning is stored.

```ng-mnemonic
id: stack-or-percent
title: Which bar chart?
trick: **"Stack for totals, 100 for shares."**
meaning: Want totals and parts? Use a stacked chart. Want only shares? Use a 100% stacked chart, and never read amounts from it.
prompt: When do you use a stacked bar chart, and when a 100% stacked bar chart?
```

```ng-fill
id: infer-fill
title: Can you infer it from the 100% chart?
cols: Statement | Can we say?
row: R spends more on rent than on food | [[Yes, inside one bar]]
row: Q spends more on food than P | [[No, totals unknown]]
row: P and R spend equal shares on food | [[Yes, 30% each]]
row: All three families spend the same in total | [[No, every bar is 100%]]
```

**In one breath:** From a 100% chart compare only inside a bar; across bars, a bigger share is not a bigger amount unless the totals are known. A stacked chart can always be turned into a 100% chart, never the reverse.



## Going further (enrichment, not assessed)

These ideas from the book's starred problems are puzzles for paper, not exam content.

**Add 1 to every weight.** Doubling every weight changes nothing, but adding the same number does: weights 1 and 3 on the values 10 and 20 give $\tfrac{10+60}{4}=17.5$; weights 2 and 4 give $\tfrac{20+80}{6}\approx16.7$. Adding a constant makes the weights more nearly equal, so the mean moves towards the plain average, 15.

**Shares in a shrinking farm.** If every kind of animal decreases in number, can every share decrease? No: the shares always add to 100%, so if some go down, another must go up or all stay the same (when every number falls by the same fraction).

**When groups disagree with the whole.** A treatment can do better in each of two groups of patients and yet worse overall, if the groups are very different in size. This surprise is [[Simpson's paradox|simpsons-paradox]], a weighted-mean effect; the Sheets page works through a real example.


```ng-explain
id: double-weights
prompt: In three lines, use algebra to show that doubling every weight does not change a weighted mean.
lines: 3
answer: With weights $2w_i$ the mean is $\tfrac{\sum 2w_ix_i}{\sum 2w_i}=\tfrac{2\sum w_ix_i}{2\sum w_i}$; the 2 cancels, leaving the original weighted mean.
```

**In one breath:** Only the ratio of the weights matters, so doubling them changes nothing while adding a constant does. Shares always add to 100%, and a whole can disagree with all its parts when group sizes differ.
