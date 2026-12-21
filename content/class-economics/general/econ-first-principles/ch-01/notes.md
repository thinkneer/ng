# Chapter 1 · Scarcity, Choice and Opportunity Cost

You have one evening, ₹500 and a long list of things you would like to do with both. Whatever you pick, something else on the list does not happen. That small, everyday fact is the seed of the whole subject. Economics is the study of how people, firms and whole countries choose when they cannot have everything, and of what those choices add up to. This chapter builds the first three tools: **scarcity**, **opportunity cost** and **thinking at the margin**. Then it draws them as one picture, the production possibility frontier, which we will use for the rest of the book.

:::tip You need from earlier
- Percentages, ratios and reading a table (Class 8 Maths)
- Plotting points and reading the slope of a line (Class 9 Maths, linear equations)
- Land, labour and capital as what is needed to produce (Class 9 Social Science)
- Optional: the derivative as a rate of change (Class 12 Maths)
:::

## Scarcity: why every choice costs something

A thing is [[scarce|scarcity]] when there is less of it than people would like to use at a price of zero. Time is scarce: everyone gets 24 hours. Land is scarce, clean water is scarce in many towns, and so are skilled doctors, seats in good colleges and the attention of a teacher in a class of fifty. Even a billionaire faces scarcity, because he still has one life and one day at a time.

Scarcity is not the same as poverty. A rich country has more of almost everything than a poor one, yet it still cannot build every road, hospital and school its people want, all at once. A [[resource]] used for one purpose cannot be used, at the same moment, for another. So every society, every family and every person keeps facing a **[[trade-off]]**: more of one thing means less of something else.

This gives economics its working definition. In 1932 the economist Lionel Robbins described it as the study of how people use scarce means, which have other possible uses, to reach their many ends. Notice what that definition leaves out: money, banks and the stock market. Those come later. The core is choice under scarcity, and it applies just as well to a student planning a week as to a finance minister planning a budget.

<aside class="side-note"><b>Side note:</b> economists call something a <i>free good</i> only when there is so much of it that using more costs nobody anything, like air in an open field. Clean air in a crowded city is not a free good: cleaning it uses scarce resources.</aside>

```ng-explain
id: c01-why-scarce
prompt: In three lines, explain why a very rich country still faces scarcity. Use one example of your own.
lines: 3
```

**In one breath:** scarcity means wants are larger than the resources to meet them, for the rich and the poor alike. So every choice is a trade-off: using something here means not using it there.

## Opportunity cost: the value of what you give up

If every choice gives something up, the honest way to count the cost of a choice is to count what is given up. The [[opportunity cost]] of a choice is the value of the **best alternative you did not choose**. Not all the alternatives added together; only the best one, because that is the one you would otherwise have taken.

:::formula Opportunity cost
Opportunity cost of a choice = value of the best alternative given up

It includes money you pay (**explicit cost**) and income or time you give up (**implicit cost**).
:::

Take a three-year degree. Say the fees are ₹2 lakh a year. Is the cost ₹6 lakh? Only if those three years were otherwise worth nothing. If you could have worked for ₹3 lakh a year instead, the three years also cost ₹9 lakh of earnings you will never see. The real cost is closer to ₹15 lakh. What about food and rent during college? If you would have eaten and paid rent anyway while working, they are not a cost of the degree: they are the same on both paths.

:::skeleton Worked example: the real cost of a degree
**Given:** fees ₹2 lakh a year for 3 years; the best job open instead pays ₹3 lakh a year; living costs are the same either way.<br>
**To find:** the opportunity cost of the degree.<br>
**Model:** count only what differs between the two paths.<br>
**Solution:**

$$\text{Explicit cost}=3\times2=6\text{ lakh}$$

$$\text{Implicit cost}=3\times3=9\text{ lakh}$$

$$\boxed{\text{Opportunity cost}=15\text{ lakh}}$$

**Check:** living costs cancel because they are on both paths. A degree is still worth it if it raises lifetime earnings (and life) by more than ₹15 lakh.
:::

:::tip Same on both paths, not a cost
A cost you pay whichever way you choose cannot help you choose. Leave it out.
:::

The hardest part of opportunity cost is that the alternative is invisible. You see the college building; you do not see the job you did not take. In 1850 the French writer Frédéric Bastiat built a famous story on this. A boy breaks a shop window, and a bystander says it is good for trade: the glazier gets work. Bastiat's answer was that people count only *what is seen* (the glazier's earnings) and forget *what is not seen*: the shoemaker who would have sold the shopkeeper a pair of shoes with that money. The town is not richer; it has a window it already had, and no shoes.

```ng-numerical
id: c01-degree-cost
title: The real cost of three years of study
question: A course costs ₹{{F}} lakh a year in fees for 3 years. The best job open to you instead pays ₹{{S}} lakh a year. Living costs are the same either way. What is the opportunity cost of the course, in lakh?
var: F | 1 | 4 | 0.5
var: S | 2 | 6 | 0.5
answer: 3*(F+S)
unit: lakh
dp: 1
tol: 1
step: Explicit cost $=3\times{{F}}={{3*F:1}}$ lakh
step: Implicit cost (earnings given up) $=3\times{{S}}={{3*S:1}}$ lakh
step: Opportunity cost $=$ **{{3*(F+S):1}} lakh**; living costs cancel
```

```ng-mnemonic
id: c01-seen-unseen
title: Remember to count the invisible cost
trick: **See the window, then look for the shoes**
meaning: The window is the cost you see. The shoes that were never bought are the cost you do not. Opportunity cost counts both.
prompt: What does Bastiat's broken window teach about counting costs?
```

**In one breath:** the cost of a choice is the best thing you gave up, both the money you paid and the income or time you gave up. Costs that are the same on every path are not costs of the choice.

## Sunk costs and thinking at the margin

Two more habits make choices clean. The first is about the past. A [[sunk cost]] is money, time or effort already spent that no decision now can bring back. You bought a ₹300 film ticket and the film is dull after twenty minutes. Should you stay because you paid? The ₹300 is gone whether you stay or leave, so it is the same on both paths: it cannot help you choose. Compare only what lies ahead: two more dull hours against whatever else you could do with them.

Firms fall into the same trap. A company that has spent ₹50 crore on a project that will clearly fail is tempted to spend ₹20 crore more "so the first fifty are not wasted". But the fifty are spent either way. The only question is whether the next twenty bring back more than twenty.

The second habit is about the next step. Most real choices are not all or nothing; they are **how much**. How many hours to study tonight, how many workers to hire, how many buses to run. Economists answer these by thinking **at the margin**: compare the extra benefit of one more unit, the [[marginal benefit]], with its extra cost, the [[marginal cost]].

:::formula Rule of the margin
Do one more unit while marginal benefit > marginal cost.

Stop where they are equal. Averages and sunk costs do not enter.
:::

The benefit of one more unit usually falls as you have more. The first hour of revision fixes the biggest gaps; the fifth hour mostly polishes. The marginal cost often rises: the fifth hour costs sleep you badly need. So the best amount is usually somewhere in the middle, not zero and not "as much as possible".

```ng-fill
id: c01-study-hours
title: How many hours to revise tonight? (MB = marks gained; MC = marks lost tomorrow to tiredness)
cols: Hour | MB vs MC | Do it?
row: 1st | 6 vs 1 | [[yes]]
row: 2nd | 4 vs 1 | [[yes]]
row: 3rd | 3 vs 2 | [[yes]]
row: 4th | 2 vs 3 | [[no: cost is now larger]]
row: 5th | 1 vs 5 | [[no]]
```

Thinking at the margin also explains a puzzle that troubled early economists: why is water, which keeps us alive, cheap, while diamonds, which nobody needs, are dear? Because price follows the value of **one more** unit. Water is so plentiful that one more litre adds little; diamonds are so rare that one more adds a lot. Total value and marginal value are different things.

People respond to changes at the margin, which is why an [[incentive]] works. Make bus fares ₹5 cheaper and some people who were just on the edge between bus and scooter switch. Nobody's whole life changes; the people at the margin move.

```ng-mnemonic
id: c01-sunk-boat
title: Ignore what is already spent
trick: **Don't swim after a sunk boat**
meaning: A sunk cost is gone on every path. Decide only on what lies ahead: the next unit's benefit against the next unit's cost.
prompt: Should money already spent decide whether to continue a project?
```

**In one breath:** costs already paid are sunk and should not steer a choice. For "how much" choices, keep going while the next unit's benefit is larger than its cost, and stop where they meet.

## The production possibility frontier

Now put scarcity, trade-offs and opportunity cost into one picture. Imagine a village with a fixed amount of land, workers and tools, and today's know-how. It can grow wheat or weave cloth, or some of each. The table lists the most it can make of both together; the last column is the cloth given up for the latest 20 tonnes of wheat.

| Point | Wheat (t) · cloth | Cloth given up |
|---|---|---|
| A | 0 · 100 | – |
| B | 20 · 96 | 4 |
| C | 40 · 84 | 12 |
| D | 60 · 64 | 20 |
| E | 80 · 36 | 28 |
| F | 100 · 0 | 36 |

Plot these points and join them, and you have the village's [[production possibility frontier|production-possibility-curve]] (PPF, also called the production possibility curve): the boundary between what it can make and what it cannot.

<figure class="fig" id="ppf-village">
<svg viewBox="0 0 330 230" role="img" aria-label="Production possibility frontier of a village making wheat and cloth" fill="none" stroke="currentColor">
<path d="M40,20 V190 H305" stroke-width="1.5"/>
<path class="u" d="M40.0,30.0 L52.5,30.4 L65.0,31.6 L77.5,33.6 L90.0,36.4 L102.5,40.0 L115.0,44.4 L127.5,49.6 L140.0,55.6 L152.5,62.4 L165.0,70.0 L177.5,78.4 L190.0,87.6 L202.5,97.6 L215.0,108.4 L227.5,120.0 L240.0,132.4 L252.5,145.6 L265.0,159.6 L277.5,174.4 L290.0,190.0" stroke-width="2.5"/>
<path d="M190,87.6 H240" stroke-dasharray="4 3"/>
<path d="M240,87.6 V132.4" stroke="#E0B400" stroke-width="3"/>
<g fill="currentColor" stroke="none">
<circle cx="40" cy="30" r="3.5"/><circle cx="140" cy="55.6" r="3.5"/><circle cx="190" cy="87.6" r="3.5"/><circle cx="240" cy="132.4" r="3.5"/><circle cx="290" cy="190" r="3.5"/>
<circle cx="140" cy="130" r="3.5"/>
<circle cx="250" cy="62" r="3.5" fill="none" stroke="currentColor" stroke-width="1.5"/>
</g>
<g fill="currentColor" stroke="none" font-size="12">
<text x="47" y="22">A</text>
<text x="144" y="47">C</text>
<text x="196" y="80">D</text>
<text x="246" y="150">E</text>
<text x="294" y="182">F</text>
<text x="96" y="174">G: idle workers</text>
<text x="196" y="40">H: out of reach</text>
<text x="264" y="114" fill="#E0B400">−28</text>
<text x="170" y="214">Wheat (tonnes)</text>
<text x="14" y="120" transform="rotate(-90 14 120)">Cloth (bolts)</text>
</g>
</svg>
<figcaption>The village's frontier. Moving from D to E adds 20 tonnes of wheat and gives up 28 bolts of cloth (gold). G wastes resources; H cannot be reached today.</figcaption>
</figure>

Read the picture like an economist:

- **Points on the frontier** (A to F) are **efficient**: you cannot have more of one good without less of the other. That is what [[efficiency]] means here.
- **A point inside**, like G, means some workers or land are idle or badly used. The village could have more of both. Unemployment shows up as a point inside the frontier.
- **A point outside**, like H, cannot be reached with today's resources and know-how, however hard people work.
- **The slope** at any point is the opportunity cost: how much cloth one more tonne of wheat costs.

```ng-figure
id: ppf-village-parts
title: Read the frontier
svg: ref: notes#ppf-village
caption: Tap a pin, then say each part out loud before you read it.
part: 165, 70 | The frontier | The most cloth for each amount of wheat: every point on it is efficient.
part: 140, 130 | Point G, inside | Resources idle or wasted: more of both goods is possible.
part: 250, 62 | Point H, outside | Not reachable with today's resources and know-how.
part: 240, 110 | The gold drop | Opportunity cost: 28 bolts of cloth for the 20 tonnes of wheat from D to E.
```

**Why does the frontier bow outwards?** Look at the last column of the table. The first 20 tonnes of wheat cost only 4 bolts of cloth, but the last 20 cost 36. The opportunity cost of wheat **rises** as the village makes more of it. The reason is that resources are not equally good at everything. The first workers moved to the fields are the ones who are poor weavers but fine farmers, on the best wheat land. By the end, the village is pulling its master weavers off their looms to farm stony ground. Each extra tonne of wheat costs more cloth than the last. That rising cost is what bends the curve outwards. If every worker and every field were equally good at both jobs, the cost would stay the same and the frontier would be a straight line.

:::tip The slope is a cost, not a speed
The steepness of the frontier is cloth given up per tonne of wheat. A steeper part means wheat is dearer there.
:::

For this village the table follows one rule: cloth $=100-\dfrac{w^2}{100}$, where $w$ is tonnes of wheat. Change the numbers and watch the shape.

```ng-graph
id: c01-ppf-graph
title: A bowed frontier and its opportunity cost
x: Wheat (tonnes) | 0 | 150
y: Cloth (bolts) | 0 | 160
curve: Frontier | max(0, C0*(1 - (x/W0)^2))
slider: C0 | Most cloth (all workers weave) | 50 | 150 | 10 | 100
slider: W0 | Most wheat (all workers farm) | 50 | 150 | 10 | 100
preset: Our village | C0=100, W0=100
preset: Better looms | C0=140, W0=100
preset: More workers | C0=130, W0=130
note: Better looms raise only the cloth end: the frontier pivots up. More workers push both ends out. Either way, the trade-off is still there.
```

The frontier is not fixed for ever. Over time it shifts outward through **growth**: more workers, more machines and tools (more [[capital]]), better seeds, better methods. A shift that helps only one good, like better looms, swings the frontier up at that end. A disaster such as a flood or a war shifts it inward.

```ng-steps
id: c01-ppf-shifts
title: How the frontier moves
svg:
<svg viewBox="0 0 300 200" fill="none" stroke="currentColor"> <path d="M30,15 V175 H290" stroke-width="1.5"/> <g data-step="1"><path class="u" d="M30,75 Q150,75 170,175" stroke-width="2.5"/></g> <g data-step="2"><path d="M30,35 Q160,35 170,175" stroke="#E0B400" stroke-width="2.5" stroke-dasharray="6 4"/></g> <g data-step="3"><path d="M30,35 Q210,30 240,175" stroke="#E0B400" stroke-width="2.5"/></g> <g fill="currentColor" stroke="none" font-size="11"><text x="200" y="192">Wheat</text><text x="36" y="13">Cloth</text></g> </svg>
step: **Today's frontier.** Fixed land, workers, tools and know-how.
step: **Better looms.** Only cloth gets easier to make, so the frontier swings up at the cloth end; the wheat end stays where it was.
step: **More workers and machines.** Both goods get easier: the whole frontier moves outward. Points like H come within reach.
```

```ng-draw
id: c01-draw-ppf
title: Draw the village's frontier from memory
svg: ref: notes#ppf-village
time: 4
```

```ng-numerical
id: c01-ppf-cost
title: Opportunity cost along the frontier
question: On the village frontier, cloth $=100-\dfrac{w^2}{100}$. How many bolts of cloth does the village give up to raise wheat from {{a}} to {{a+10}} tonnes?
var: a | 10 | 80 | 10
answer: ((a+10)^2 - a^2)/100
unit: bolts
dp: 0
tol: 1
step: Cloth at {{a}} t: $100-\dfrac{ {{a}}^2}{100}={{100-a*a/100:0}}$
step: Cloth at {{a+10}} t: $100-\dfrac{ {{a+10}}^2}{100}={{100-(a+10)^2/100:0}}$
step: Given up $=$ **{{((a+10)^2-a*a)/100:0}} bolts**, more than for any earlier 10 tonnes
```

**In one breath:** the frontier shows the most a society can make of two goods with today's resources. On it, more of one means less of the other; its slope is the opportunity cost, which rises because resources suit some jobs better than others. Growth pushes it out.

## What, how and for whom: choices for a whole society

A single village picking a point on its frontier is answering, in miniature, the three questions every society must answer:

1. **What to produce, and how much?** Which point on the frontier: more wheat or more cloth, more hospitals or more roads?
2. **How to produce it?** With many workers and few machines, or few workers and many machines? Which method wastes least?
3. **For whom?** Who gets the wheat and the cloth once they are made: who works, who owns land, who is old or sick?

There are three broad ways to answer them, which economists call [[economic systems|economic-system]].

```ng-compare
id: c01-systems
title: Two pure answers to what, how and for whom
cols: Market economy | Command economy
row: Who decides | buyers and sellers, through prices | central planners, through orders
row: Strength | prices carry information and reward effort | can move resources fast to one goal
row: Weakness | ignores those with no money; side effects on others | planners lack information; incentives weaken
row: Example | near: Hong Kong in the 1980s | the Soviet Union's five-year plans
```

In a [[market economy]], no one decides the whole. Each farmer grows what seems most profitable, each family buys what it values most, and prices tell everyone where resources are wanted. In a [[command economy]], a central authority decides, as the Soviet Union did with its five-year plans. Every economy in the world today is a [[mixed economy]], with markets doing most of the work and the government running some things (defence, roads, courts) and correcting markets where they fail. India chose an especially planned mix after 1947 and moved towards markets after 1991; Stage 5 of this book tells that story.

The rest of this book is, in a sense, a long answer to one question: when do markets answer what, how and for whom well, and when do they not? Stage 2 shows how markets work; Stage 3 shows where they fail.

```ng-mnemonic
id: c01-three-questions
title: The three questions every economy answers
trick: **W–H–W: What, How, for Whom**
meaning: **W**hat to make and how much · **H**ow to make it · for **W**hom it is made.
prompt: Name the three central questions every economy must answer.
```

```ng-explain
id: c01-mixed
prompt: In four lines, explain why almost every country today runs a mixed economy rather than a pure market or a pure command economy.
lines: 4
```

**In one breath:** every society must decide what to make, how to make it and for whom. Markets answer through prices, command economies through planners; real economies mix the two, and the rest of this book asks when each works.
