# Practical · Sugars, fats and proteins in food

What is in a spoon of dal, a slice of bread, a glass of milk? With five bottles and a hot water bath you can answer. First learn each test on a pure sample, so that you know what a *yes* looks like. Then turn to the kitchen.

:::tip You need from earlier
- **Glucose, fructose, sucrose, starch:** Ch 10.
- **[[Peptide bonds|peptide-bond]] and [[denaturation]]:** Ch 10.
- **Fehling's and Tollens' tests:** the practical before this one, and Ch 8.
- **[[Esters|ester]] and their hydrolysis:** Ch 8.
:::

## Is it a carbohydrate at all?

**Molisch's test** answers for every carbohydrate, from glucose to starch.

Add 2 or 3 drops of 1-naphthol in alcohol to the solution. Tilt the tube and run about 2 mL of concentrated $\ce{H2SO4}$ **slowly down the side**. The acid is denser, so it slides underneath and sits there. A **violet ring** grows where the two meet.

```ng-figure
id: molisch-ring
title: The violet ring
svg:
<svg viewBox="0 0 336 180" role="img" aria-label="Molisch test: a violet ring where sugar solution meets the acid layer below" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M48.0,44H92.0V148.0A22.0,22.0 0 0 1 48.0,148.0Z" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M48.0,44H92.0" stroke-width="1"/><path d="M45.0,20H48.0V148.0A22.0,22.0 0 0 0 92.0,148.0V20H95.0"/><path d="M48,104H92V148A22,22 0 0 1 48,148Z" fill="currentColor" fill-opacity="0.16" stroke="none"/><rect x="48" y="99" width="44" height="9" fill="#7D3C98" fill-opacity="0.9" stroke="none"/><path d="M96,70L140,58" stroke-width="1" stroke-dasharray="1 4"/><text x="144" y="56" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">sugar solution +</text><text x="144" y="71" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">1-naphthol in alcohol</text><path d="M96,103L140,103" stroke-width="1" stroke-dasharray="1 4"/><text x="144" y="107" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">violet ring</text><path d="M96,136L140,146" stroke-width="1" stroke-dasharray="1 4"/><text x="144" y="144" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">conc. H₂SO₄, denser,</text><text x="144" y="159" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">poured down the side</text></svg>
caption: The acid breaks the carbohydrate into simple sugars, strips out water to give a furfural, and that joins with 1-naphthol.
part: 26, 74 | Upper layer | Your sample with 1-naphthol.
part: 26, 104 | Meeting place | Both reagents are together only here.
part: 26, 142 | Lower layer | Concentrated acid. Do not shake.
```

```ng-draw
id: draw-molisch
title: Draw the ring test
svg: ref: notes#molisch-ring
time: 3
```

:::tip Safety
Concentrated sulphuric acid chars skin and cloth. Goggles on, tube pointing away from everyone, and never pour the used mixture on to a little water. Tip it slowly into a *large* volume of cold water.
:::

```ng-explain
id: why-ring
prompt: In two lines, say why the colour appears as a ring and not all through the tube.
lines: 2
answer: The dense acid lies under the sugar solution without mixing. Sugar, 1-naphthol and acid are together only at the surface between the layers, so the violet product forms there.
```

**In one breath:** A violet ring at the acid layer says carbohydrate; it does not say which.

## Which sugar?

Three questions sort the sugars.

**1. Does it reduce copper?** Heat with [[Benedict's solution|benedicts-solution]] (or [[Fehling's|fehlings-solution]]) in a boiling water bath for 2 minutes. Orange-red $\ce{Cu2O}$ means a [[reducing sugar|reducing-sugar]]: glucose, fructose, maltose, lactose.

$$\begin{aligned}&\ce{RCHO + 2Cu^2+ + 5OH-}\\&\quad\ce{-> RCOO- + Cu2O v}\\&\qquad\ce{+ 3H2O}\end{aligned}$$

Fructose is a ketone, so why does it pass? In alkali it rearranges into glucose and mannose, which have the $\ce{-CHO}$ group. Sucrose fails because both of its reducing ends are locked in the bond between its two halves: it is a [[non-reducing sugar|non-reducing-sugar]].

The colour also tells you roughly *how much*:

<figure class="fig" id="benedict-scale">
<svg viewBox="0 0 336 176" role="img" aria-label="Benedict colours from blue through green, yellow and orange to brick red as reducing sugar increases" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M21.0,40H55.0V95.0A17.0,17.0 0 0 1 21.0,95.0Z" fill="#2E86C1" fill-opacity="0.75" stroke="none"/><path d="M21.0,40H55.0" stroke-width="1"/><path d="M18.0,16H21.0V95.0A17.0,17.0 0 0 0 55.0,95.0V16H58.0"/><text x="38" y="132" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">blue</text><path d="M86.0,40H120.0V95.0A17.0,17.0 0 0 1 86.0,95.0Z" fill="#5E9E4A" fill-opacity="0.8" stroke="none"/><path d="M86.0,40H120.0" stroke-width="1"/><path d="M83.0,16H86.0V95.0A17.0,17.0 0 0 0 120.0,95.0V16H123.0"/><text x="103" y="132" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">green</text><path d="M151.0,40H185.0V95.0A17.0,17.0 0 0 1 151.0,95.0Z" fill="#E3C72E" fill-opacity="0.9" stroke="none"/><path d="M151.0,40H185.0" stroke-width="1"/><path d="M148.0,16H151.0V95.0A17.0,17.0 0 0 0 185.0,95.0V16H188.0"/><text x="168" y="132" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">yellow</text><path d="M216.0,40H250.0V95.0A17.0,17.0 0 0 1 216.0,95.0Z" fill="#E58A1F" fill-opacity="0.9" stroke="none"/><path d="M216.0,40H250.0" stroke-width="1"/><path d="M213.0,16H216.0V95.0A17.0,17.0 0 0 0 250.0,95.0V16H253.0"/><text x="233" y="132" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">orange</text><path d="M281.0,40H315.0V95.0A17.0,17.0 0 0 1 281.0,95.0Z" fill="#B5401F" fill-opacity="0.95" stroke="none"/><path d="M281.0,40H315.0" stroke-width="1"/><path d="M278.0,16H281.0V95.0A17.0,17.0 0 0 0 315.0,95.0V16H318.0"/><text x="298" y="132" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">brick red</text><path d="M38,150L298,150M291.9,146.6L298,150L291.9,153.4"/><text x="38" y="170" text-anchor="start" font-size="12" fill="currentColor" stroke="none">no reducing sugar</text><text x="298" y="170" text-anchor="end" font-size="12" fill="currentColor" stroke="none">plenty</text></svg>
<figcaption>Blue liquid + a little red solid looks green. More solid, and it goes yellow, orange, brick red.</figcaption>
</figure>

```ng-draw
id: draw-benedict-scale
title: Draw and colour the scale
svg: ref: notes#benedict-scale
time: 3
```

<aside class="side-note"><b>Side note:</b> For decades this scale was how sugar in urine was judged at the bedside, and it guided the treatment of diabetes. Today's strips use an enzyme that reacts only with glucose, so other reducing substances no longer mislead.</aside>

```ng-numerical
id: cu2o-mass
title: Red solid from glucose
question: A sample contains {{m}} mg of glucose (180 g mol⁻¹). If each mole gives one mole of Cu₂O (143 g mol⁻¹), what mass of red solid forms?
var: m | 50 | 500 | 50
answer: m/180*143
unit: mg
dp: 0
tol: 2
step: moles of glucose $=\dfrac{ {{m}} }{180}={{m/180:3}}$ mmol
step: mass $={{m/180:3}}\times143=$ **{{m/180*143:0}} mg**
```

**2. One unit or two?** *Barfoed's reagent* is copper acetate in weak **acid**. That makes it a poor oxidising agent, and only [[monosaccharides|monosaccharide]] reduce it within 5 minutes. Do not boil longer: a [[disaccharide]] slowly breaks up and gives a false yes.

**3. Aldose or ketose?** *Seliwanoff's reagent* is resorcinol in $\ce{HCl}$. Heat for 2 minutes. Fructose turns **red**; glucose stays pale, because aldoses lose water much more slowly.

```ng-fill
id: three-sugars
title: Predict before you heat
cols: Test | Glucose · fructose · sucrose
row: Molisch's | [[violet ring · violet ring · violet ring]]
row: Benedict's | [[red · red · stays blue]]
row: Barfoed's, 5 min | [[red · red · no]]
row: Seliwanoff's, 2 min | [[no · red · red]]
```

Sucrose gives red in the last test because the hot acid first splits it, and half of what comes out is fructose.

**Unlocking sucrose.** Heat 5 mL of sucrose solution with 5 drops of concentrated $\ce{HCl}$, cool, and make it slightly alkaline with $\ce{NaOH}$. *Now* test with Benedict's: orange-red.

$$\begin{aligned}&\ce{C12H22O11 + H2O}\\&\quad\ce{-> C6H12O6 + C6H12O6}\end{aligned}$$

```ng-steps
id: sucrose-steps
title: A sugar that changes its answer
step: Sucrose + Benedict's, heated: **stays blue**.
step: Fresh sucrose + a little $\ce{HCl}$, heated: it splits into glucose and fructose.
step: Neutralise with $\ce{NaOH}$. Skip this and the acid destroys the reagent.
step: Benedict's again: **orange-red**.
```

```ng-mnemonic
id: sugar-trio
title: Three tests, three questions
trick: **Ben** asks *can you reduce?* **Bar** asks *are you single?* **Sel** asks *are you a ketone?*
meaning: **Ben**edict: reducing sugar. **Bar**foed: monosaccharide. **Sel**iwanoff: ketose.
prompt: What question does each of Benedict's, Barfoed's and Seliwanoff's tests ask?
```

```ng-video
id: video-carbohydrates
title: Test for Carbohydrates, Proteins and Fats - MeitY OLabs
youtube: https://www.youtube.com/watch?v=QacQmS3aaTI
channel: amritacreate
note: Before each result, name the test and the colour you expect. Then rule the food table and fill it in.
```

**In one breath:** Benedict finds reducing sugars, Barfoed single units, Seliwanoff ketoses; sucrose needs acid before it reduces.

## Starch and iodine

Add a few drops of iodine solution to the **cooled** starch sol: **blue-black**. Iodine slips inside the coils of amylose, and the long chain of trapped iodine absorbs light differently.

Heat the tube and the colour goes; cool it and it returns. The coil opens and closes. So never do the test hot.

```ng-explain
id: hot-starch
prompt: In two lines, explain why the blue colour of starch and iodine disappears on heating and returns on cooling.
lines: 2
answer: The colour comes from iodine held inside the coiled amylose chain. Heat loosens the coil and iodine escapes; on cooling the coil forms again and traps it.
```

**In one breath:** Cold starch plus iodine is blue-black, because iodine sits inside the amylose coil.

## Oils and fats

Fats and oils are [[triglycerides|triglyceride]]: esters of glycerol with three long acids.

**Spot test.** Rub a drop on paper and warm gently. Water dries; oil leaves a spot that lets light through.

**Acrolein test.** Heat the sample gently with a few crystals of dry $\ce{KHSO4}$. Glycerol loses water and a sharp, choking smell of [[acrolein]] appears:

$$\begin{aligned}&\ce{C3H8O3}\\&\quad\ce{-> CH2=CH-CHO + 2H2O}\end{aligned}$$

It is the smell of oil burning in a pan. Let one faint trace reach you and no more: it irritates the eyes and lungs.

```ng-numerical
id: glycerol-in-fat
title: How much of a fat is glycerol?
question: A triglyceride has molar mass {{M}} g mol⁻¹. What percentage of its mass comes out as glycerol (92 g mol⁻¹) on complete hydrolysis?
var: M | 720 | 890 | 10
answer: 92/M*100
unit: %
dp: 1
tol: 2
step: One mole of fat gives one mole of glycerol
step: $\dfrac{92}{ {{M}} }\times100=$ **{{92/M*100:1}} %**. The rest is mostly the three long acids.
```

```ng-fill
id: fat-check
title: Does it smell of acrolein with KHSO₄?
cols: Sample | Result and reason
row: Mustard oil | [[yes: an ester of glycerol]]
row: Ghee | [[yes: an ester of glycerol]]
row: Glycerol itself | [[yes: it is glycerol that loses water]]
row: Petrol | [[no: hydrocarbons, no glycerol]]
```

**In one breath:** Fats leave a clear spot on paper and give choking acrolein when heated with KHSO₄, because they contain glycerol.

## Proteins

Three tests look at three different parts of a protein.

**[[Biuret test|biuret-test]]: the backbone.** To 2 mL of the solution add 2 mL of 10 % $\ce{NaOH}$, then a **few drops** of dilute copper sulphate. Violet: $\ce{Cu^2+}$ is held by nitrogen atoms of the peptide chain. It needs at least two peptide bonds, so single amino acids and dipeptides fail.

**[[Ninhydrin]]: free amino groups.** Heat with 3 or 4 drops. Blue-violet. Amino acids pass this one too. It also stains your fingers purple, for the same reason.

**Xanthoproteic test: benzene rings.** Warm with a little concentrated nitric acid: **yellow**, as rings in tyrosine and tryptophan are nitrated. Cool, add $\ce{NaOH}$: **orange**.

```ng-fill
id: protein-parts
title: What does each test see?
cols: Test and colour | Part of the protein
row: Biuret, violet | [[peptide bonds, two or more]]
row: Ninhydrin, blue-violet | [[free amino groups]]
row: Xanthoproteic, yellow then orange | [[aromatic rings]]
```

:::tip Too much copper hides the violet
Extra copper sulphate leaves blue copper hydroxide, and blue covers violet. A few drops, and look against white paper.
:::

<aside class="side-note"><b>Side note:</b> The biuret test has a modern life. Hospital analysers add the same copper reagent to a drop of serum and measure how deep the violet is. That number is the "total protein" in a blood report.</aside>

```ng-mnemonic
id: biuret-bonds
title: Which part does biuret see?
trick: **Bi**uret needs **bi** (two) bonds; **Nin**hydrin sees **N**H₂; **X**antho sees rings
meaning: Biuret: two or more peptide bonds. Ninhydrin: free –NH₂. Xanthoproteic: aromatic rings.
prompt: Which protein test fails with a single amino acid?
```

**In one breath:** Biuret violet sees peptide bonds, ninhydrin sees free amino groups, and nitric acid yellows the aromatic rings.

## Now the food

```ng-figure
id: food-tests
title: Four quick answers
svg:
<svg viewBox="0 0 336 168" role="img" aria-label="Four food tests: blue-black with iodine, orange-red with Benedict, violet with biuret, a translucent spot on paper for fat" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="42" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">iodine</text><path d="M26.0,50H58.0V108.0A16.0,16.0 0 0 1 26.0,108.0Z" fill="#1B2A5C" fill-opacity="0.9" stroke="none"/><path d="M26.0,50H58.0" stroke-width="1"/><path d="M23.0,24H26.0V108.0A16.0,16.0 0 0 0 58.0,108.0V24H61.0"/><text x="42" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">blue-black</text><text x="42" y="160" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">starch</text><text x="126" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Benedict’s</text><path d="M110.0,50H142.0V108.0A16.0,16.0 0 0 1 110.0,108.0Z" fill="#D9682B" fill-opacity="0.9" stroke="none"/><path d="M110.0,50H142.0" stroke-width="1"/><path d="M107.0,24H110.0V108.0A16.0,16.0 0 0 0 142.0,108.0V24H145.0"/><text x="126" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">orange-red</text><text x="126" y="160" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">reducing sugar</text><text x="210" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">biuret</text><path d="M194.0,50H226.0V108.0A16.0,16.0 0 0 1 194.0,108.0Z" fill="#7D3C98" fill-opacity="0.7" stroke="none"/><path d="M194.0,50H226.0" stroke-width="1"/><path d="M191.0,24H194.0V108.0A16.0,16.0 0 0 0 226.0,108.0V24H229.0"/><text x="210" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">violet</text><text x="210" y="160" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">protein</text><text x="294" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">paper</text><rect x="264" y="34" width="60" height="78" fill="currentColor" fill-opacity="0.12"/><circle cx="294" cy="72" r="18" fill="#E0B400" fill-opacity="0.45" stroke-width="1"/><text x="294" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">clear spot</text><text x="294" y="160" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">oil or fat</text></svg>
caption: The four results to know by heart.
part: 42, 38 | Iodine | Cold sample only.
part: 126, 38 | Benedict's | Hot water bath, 2 minutes.
part: 210, 38 | Biuret | No heating needed.
```

```ng-draw
id: draw-food-tests
title: Draw and colour the food tests
svg: ref: notes#food-tests
time: 4
```

**Prepare.** Boil about 0.1 g of flour or powdered dal with 10 mL of water and cool. Use milk as it is, 0.5 mL for each test. Take a **fresh portion** for every test. Run one tube of plain water beside each: that is your [[control|experimental-control]].

**Sample result table** (cover the right side and predict)

```ng-fill
id: food-table
title: What is in it?
cols: Food | Mainly found
row: Milk | [[protein, fat, and lactose (a reducing sugar)]]
row: Rice flour | [[starch; very little protein]]
row: Wheat flour | [[starch and protein]]
row: Gram flour (besan) | [[protein and starch, a little fat]]
row: Groundnut | [[fat and protein, some carbohydrate]]
```

NCERT's manual lists milk under fats and proteins. Milk also holds nearly 5 % lactose, so Benedict's turns red with it. Record what *you* see.

:::skeleton One row of the record
**Test:** gram flour extract + 10 % $\ce{NaOH}$ + 3 drops of $\ce{CuSO4}$
**Observation:** violet colour
**Inference:** protein present
**Control:** water with the same reagents stays pale blue
:::

```ng-numerical
id: lactose-glass
title: Sugar in a glass of milk
question: Milk holds {{p}} g of lactose in 100 mL. How much lactose is in a {{v}} mL glass?
var: p | 4.5 | 5.0 | 0.1
var: v | 150 | 300 | 50
answer: p*v/100
unit: g
dp: 1
tol: 2
step: $\dfrac{ {{p}} }{100}\times{{v}}=$ **{{p*v/100:1}} g**
step: Many adults make little lactase, the enzyme that splits it, and feel bloated after milk
```

**In one breath:** One fresh portion per test and a water control; colours for starch, sugar and protein, a clear spot for fat.
