# Chapter 0 · Economics in Sixteen Ideas

Before the long road, a map. Economics looks like a subject about money, graphs and the stock market, so many people skip the economic news and feel that prices and interest rates simply happen to them, like the weather. It is closer to home than that. It is the study of how people choose when they cannot have everything, and of what happens when millions of those choices meet. This chapter walks through sixteen ideas in one sitting: the choices of one person, then markets and prices, then the whole economy, then money, banks, central banks and governments. Each idea gets a few lines, one picture and one rule, and points to the chapter that goes deep.

:::tip You need from earlier
- Percentages and percentage change (Class 8 Maths)
- Reading a graph with two axes (Class 9 Maths)
- Simple and compound interest (Class 8 Maths)
- Optional: Chapter 1 of this book, for scarcity and the margin in full
:::

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/BookNoteApp/status/2135004865579622819">Economics Explained in 8 Pages</a> · @BookNoteApp, 2026. The same sixteen ideas as eight illustrated pages, each with a one-line rule. Read it once, then write the sixteen rules from memory on one sheet and check them against this chapter.</aside>

## One person choosing: scarcity, the margin and trade

### 1 · Scarcity and trade-offs

Time, money, land, materials and attention are all limited, so nobody can have everything: that is [[scarcity]]. Every choice is therefore a [[trade-off]]: an hour, a rupee or a field used for one thing is not free for anything else. So the true cost of a choice is the best thing given up for it, its [[opportunity cost]], not only the money that changed hands. A country is no different: a factory making tanks is not making tractors.

**Rule:** because everything is limited, every choice costs the best thing given up.

### 2 · Thinking at the margin

Real choices are rarely all or nothing. You do not decide whether to eat at all; you decide whether to have one more roti. The useful question is always what **one more**, or one less, adds and costs. Behind it sits a pattern that holds almost everywhere: each extra unit of the same thing is worth less than the one before. The first glass of water on a hot day is worth a great deal; the fifth, very little.

<figure class="fig" id="fig-glasses">
<svg viewBox="0 0 320 200" role="img" aria-label="Each extra glass of water is worth less" fill="none" stroke="currentColor"><path d="M40,170 H290" stroke-width="1.5"/><rect class="uf" x="45" y="50" width="40" height="120" fill-opacity="0.35" stroke-width="1.5"/><rect class="uf" x="93" y="104" width="40" height="66" fill-opacity="0.35" stroke-width="1.5"/><rect class="uf" x="141" y="134" width="40" height="36" fill-opacity="0.35" stroke-width="1.5"/><rect class="uf" x="189" y="148" width="40" height="22" fill-opacity="0.35" stroke-width="1.5"/><rect class="uf" x="237" y="160" width="40" height="10" fill-opacity="0.35" stroke-width="1.5"/><path d="M40,140 H295" stroke="#E0B400" stroke-width="2" stroke-dasharray="6 4"/><g fill="currentColor" stroke="none" font-size="12"><text x="60" y="188">1</text><text x="108" y="188">2</text><text x="156" y="188">3</text><text x="204" y="188">4</text><text x="252" y="188">5</text><text x="240" y="133" fill="#E0B400">cost</text><text x="40" y="22">benefit of each extra glass</text></g></svg>
<figcaption>Each extra glass is worth less than the one before; stop where the benefit falls below the cost (gold), after the third. Idea from a chart by @BookNoteApp on X.</figcaption>
</figure>

This settles an old puzzle. Water keeps us alive and diamonds do not, yet diamonds cost far more. Water is plentiful, so the next glass is worth little; diamonds are rare, so the next one is worth a lot. Prices follow the value of the **next** unit, not of the whole supply. Chapter 1 works this out in full.

**Rule:** each extra unit is worth less than the last, and prices follow that next unit.

### 3 · Trade and specialisation

When two people trade freely, both expect to come out ahead, or they would not agree. Trade is not a contest where one side wins what the other loses: each side gets something it values more than what it gives. The gains grow with [[specialisation]], each person doing one job and trading for the rest. In 1776 Adam Smith described a small pin workshop where ten workers, each doing one or two steps, made upwards of 48 000 pins a day between them, while one person alone could hardly make twenty. Splitting work this way is the [[division of labour|division-of-labour]].

<figure class="fig" id="fig-pins">
<svg viewBox="0 0 320 200" role="img" aria-label="Pins made by ten workers together and alone" fill="none" stroke="currentColor"><path d="M90,20 V150 H300" stroke-width="1.5"/><rect class="uf" x="90" y="40" width="200" height="34" fill-opacity="0.35" stroke-width="1.5"/><rect x="90" y="95" width="3" height="34" fill="#E0B400" stroke="#E0B400"/><g fill="currentColor" stroke="none" font-size="12"><text x="10" y="62">together</text><text x="10" y="117">alone</text><text x="150" y="62" font-weight="bold">48 000</text><text x="102" y="117" fill="#E0B400">under 200</text><text x="90" y="172">pins a day, ten workers</text></g></svg>
<figcaption>Ten workers splitting the steps made about 48 000 pins a day; working alone, under 20 each. Idea from a chart by @BookNoteApp on X.</figcaption>
</figure>

About forty years later David Ricardo added the surprising part: it pays to specialise **even when one side is better at everything**. Who should do a job is decided not by who is best at it, but by who gives up least to do it: their [[comparative advantage]]. That is why countries trade even when one could make everything itself, and why almost nobody grows their own food or builds their own house. Chapter 2 is about this.

**Rule:** trade leaves both sides better off, and a job goes to whoever gives up least to do it.

```ng-numerical
id: c00-pins
title: How much did dividing the work multiply output?
question: Ten workers splitting the steps make {{P}} pins a day. Working alone, each could make about {{a}} pins a day. How many times more does the team make per worker?
var: P | 40000 | 50000 | 2000
var: a | 10 | 20 | 2
answer: P/10/a
unit: times
dp: 0
tol: 2
step: Per worker together: $\dfrac{ {{P}} }{10}={{P/10:0}}$ pins
step: Ratio: $\dfrac{ {{P/10:0}} }{ {{a}} }=$ **{{P/10/a:0}} times**
```

**In one breath:** scarcity makes every choice a trade-off, costed by the best thing given up. Decide one unit at a time, and trade: splitting work by comparative advantage makes both sides richer.

## Markets: prices, demand and supply, and where they fail

### 4 · Prices are signals

Nobody knows how much bread a city will eat tomorrow or how much copper the world will use next year, yet the shops are stocked and factories get their copper, mostly without anyone giving orders. Prices make this possible. A price sums up, in one number, what millions of buyers and sellers know about how scarce something is and how much it is wanted.

In 1945 the economist Friedrich Hayek explained this with tin. When tin gets scarcer, because a new use was found or a mine closed, its price rises. Every user of tin then uses a little less and looks for something else, and none of them needs to know why. The price told them all they needed. It works because people respond to an [[incentive]]: when something gets dearer, people use less; when making it pays more, more people make it.

<figure class="fig" id="fig-tin">
<svg viewBox="0 0 320 200" role="img" aria-label="When tin gets scarcer its price rises and its use falls" fill="none" stroke="currentColor"><path d="M40,170 H290" stroke-width="1.5"/><path d="M70,30 V170 M260,30 V170" stroke-dasharray="2 3"/><path class="u" d="M70,60 L260,140" stroke-width="2.5"/><path d="M70,130 L260,45" stroke="#E0B400" stroke-width="2.5"/><g fill="currentColor" stroke="none"><circle cx="70" cy="60" r="4"/><circle cx="260" cy="140" r="4"/></g><circle cx="70" cy="130" r="4" fill="#E0B400" stroke="none"/><circle cx="260" cy="45" r="4" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" font-size="12"><text x="50" y="188">before</text><text x="240" y="188">after</text><text x="268" y="49" fill="#E0B400">price</text><text x="268" y="144">use</text></g></svg>
<figcaption>Tin gets scarcer: its price rises (gold) and every user cuts back, without anyone being told why. Idea from a chart by @BookNoteApp on X.</figcaption>
</figure>

**Rule:** a price carries information: it rises when something gets scarcer or more wanted, and people adjust without needing to know why.

### 5 · Demand and supply

Two patterns sit behind almost every price. [[Demand|demand]]: the higher the price, the less people buy, because some switch to something cheaper and some go without. [[Supply|supply]]: the higher the price, the more sellers offer, because making the thing is worth more of their time and money.

How strongly buyers react depends mostly on whether they have a choice. With good substitutes, a small price rise sends many buyers elsewhere; with none, like the electricity that runs a home, people keep buying almost the same amount. This sensitivity is [[elasticity]]. Buyers pay most, and have least power, where they have no alternative, which is why prices rise fastest on things people cannot do without.

<figure class="fig" id="fig-elasticity">
<svg viewBox="0 0 320 200" role="img" aria-label="The same price rise with and without substitutes" fill="none" stroke="currentColor"><path d="M25,20 V160 H155" stroke-width="1.5"/><path class="u" d="M80,25 L100,155" stroke-width="2.5"/><path d="M25,70 H87 V160 M25,95 H92 V160" stroke-dasharray="3 3"/><rect x="87" y="150" width="5" height="10" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" font-size="12"><text x="45" y="180">no substitute</text></g><path d="M175,20 V160 H305" stroke-width="1.5"/><path class="u" d="M185,30 L300,150" stroke-width="2.5"/><path d="M175,70 H223 V160 M175,95 H252 V160" stroke-dasharray="3 3"/><rect x="223" y="150" width="29" height="10" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" font-size="12"><text x="195" y="180">many substitutes</text></g><g fill="currentColor" stroke="none" font-size="12"><text x="4" y="74">P₂</text><text x="4" y="99">P₁</text></g></svg>
<figcaption>The same price rise: with no substitute, buyers cut back a little; with many substitutes, a lot (gold). Idea from a chart by @BookNoteApp on X.</figcaption>
</figure>

**Rule:** buyers buy less as a price rises and sellers offer more, and buyers with no alternative react least.

### 6 · Where supply meets demand

Put the two together and the price settles where the amount buyers want equals the amount sellers want to sell: the [[equilibrium price|market-equilibrium]]. Above it, sellers are left with unsold goods and cut the price; below it, buyers find empty shelves and sellers raise it. A rule that holds the price below this point, a [[price ceiling]] such as a cap on rents, leaves more people wanting the thing than there is to go round. The [[shortage]] then shows up as queues and waiting lists instead of a higher price.

<figure class="fig" id="fig-price-cap">
<svg viewBox="0 0 330 200" role="img" aria-label="A price cap below equilibrium creates a shortage" fill="none" stroke="currentColor"><path d="M40,15 V170 H300" stroke-width="1.5"/><path class="u" d="M50,30 L280,160" stroke-width="2.5"/><path class="u" d="M50,150 L280,30" stroke-width="2.5"/><circle cx="160" cy="92" r="4" fill="currentColor" stroke="none"/><path d="M40,128 H300" stroke-dasharray="6 4"/><path d="M92,128 H223" stroke="#E0B400" stroke-width="4"/><path d="M92,128 V170 M223,128 V170" stroke="#E0B400" stroke-dasharray="2 3"/><g fill="currentColor" stroke="none" font-size="12"><text x="284" y="28">S</text><text x="284" y="164">D</text><text x="304" y="132">cap</text><text x="126" y="188" fill="#E0B400">shortage</text></g></svg>
<figcaption>A cap below the meeting point E: buyers want more than sellers offer, and the gap (gold) shows up as queues. Idea from a chart by @BookNoteApp on X.</figcaption>
</figure>

```ng-figure
id: c00-cap-parts
title: Read the capped market
svg: ref: notes#fig-price-cap
caption: Tap a pin, say what it is, then check.
part: 250, 47 | Supply line | Sellers offer more at higher prices.
part: 250, 143 | Demand line | Buyers want more at lower prices.
part: 160, 92 | Meeting point | The equilibrium: the price where plans agree.
part: 157, 128 | The shortage | At the capped price buyers want more than sellers offer.
```

This makes economic news easier to read: most headlines about prices are really about a change in demand or a change in supply. More people want something at every price → demand has risen → the price goes up. Something gets cheaper to make → supply has risen → the price comes down.

**Rule:** the price settles where demand meets supply, and every price change comes from a change in one of the two.

```ng-draw
id: c00-draw-cap
title: Draw a capped market from memory
svg: ref: notes#fig-price-cap
time: 3
```

### 7 · Competition and market power

When a business makes large profits, others notice and start selling the same thing. Each newcomer must win customers, usually by charging less, so prices fall until profits are back to ordinary levels. This [[competition]] is the main force that keeps prices close to what things cost to make.

When a seller has no real rivals, that force is missing. A [[monopoly]] can charge far more than its costs, and it often gains by selling **less**, because a scarcer product fetches a higher price. That is why governments block some mergers and break up some companies. A business that earns much more than others in its industry, year after year, is usually protected by something that keeps rivals out: a patent, a licence, a network everyone already uses, or sheer size. Chapter 9 goes deep.

**Rule:** competition pushes prices down towards cost, and profits that stay high mean something keeps rivals out.

### 8 · When markets get it wrong

Markets work well when the people in a deal bear all its costs and get all its benefits. Some costs fall on people outside the deal. A factory that pollutes a river does not pay the people downstream, so the price of its goods leaves that cost out, and too much gets made. A cost like this is an [[externality]].

<figure class="fig" id="fig-full-cost">
<svg viewBox="0 0 320 200" role="img" aria-label="The full cost is the price plus the cost to others" fill="none" stroke="currentColor"><path d="M30,160 H300" stroke-width="1.5"/><rect class="uf" x="45" y="90" width="60" height="70" fill-opacity="0.35" stroke-width="1.5"/><rect x="130" y="45" width="60" height="45" fill="#E0B400" fill-opacity="0.5" stroke="#E0B400"/><path d="M105,90 H130 M190,45 H215" stroke-dasharray="2 3"/><rect class="uf" x="215" y="45" width="60" height="115" fill-opacity="0.35" stroke-width="1.5"/><g fill="currentColor" stroke="none" font-size="12"><text x="55" y="180">price</text><text x="124" y="180" fill="#E0B400">cost to others</text><text x="218" y="180">full cost</text></g></svg>
<figcaption>The price leaves out the harm to people outside the deal (gold); the full cost adds it back. Idea from a chart by @BookNoteApp on X.</figcaption>
</figure>

The opposite problem comes with things nobody can be charged for. Once a street is lit, everyone walking down it gets the light, paid or not, so no company can earn a living selling street lighting. These are [[public goods|public-good]]. Markets make too little of them, which is why governments usually pay for them from taxes. A tax on cigarettes is an attempt to add back a cost the price left out. Chapter 10 goes deep.

**Rule:** markets make too much of what harms people outside the deal, and too little of what nobody can be charged for.

```ng-fill
id: c00-market-rules
title: Which idea explains it?
cols: What happens | The idea
row: Onion prices jump after floods destroy crops | [[supply falls]]
row: A cap on rents brings long waiting lists | [[price ceiling: shortage]]
row: A new phone maker undercuts the others | [[competition]]
row: A kiln's smoke harms the village downwind | [[externality]]
row: Nobody sells flood warnings for profit | [[public good]]
```

**In one breath:** prices carry information and settle where demand meets supply; competition pulls them towards cost. Markets fail when costs land outside the deal or nobody can be charged, and a capped price turns into queues.

## The whole economy: output, growth and recessions

### 9 · What GDP measures and where growth comes from

To talk about a whole economy, economists add up the value of everything a country produces in a year, from cars and houses to haircuts and hospital care. The total is [[gross domestic product|gross-domestic-product]], or GDP. When the news says the economy grew 7 %, it means GDP, after allowing for higher prices, was 7 % bigger than the year before.

Over the long run a country gets richer in only one lasting way: each hour of work must produce more. That is [[productivity]], and it rises with better tools, better skills and better ways of organising work. Small differences in growth add up, because each year's growth builds on the last, like [[compound interest]]. A quick rule: divide 70 by the growth rate to get the years it takes to double. At 1 % a year output doubles in about 70 years, at 2 % in about 35, at 7 % in about 10.

```ng-graph
id: c00-doubling
title: Years to double at a steady growth rate
x: Years | 0 | 80
y: Output (start = 100) | 0 | 400
curve: Output | 100*(1 + g/100)^x
slider: g | Growth rate (% a year) | 1 | 10 | 0.5 | 2
preset: 1 % | g=1
preset: 2 % | g=2
preset: 7 % | g=7
note: Find where the curve crosses 200, then compare it with 70 ÷ g. The same holds for wages: pay that rises and stays up comes from producing more value in each hour.
```

**Rule:** GDP measures what a country produces in a year, and lasting growth comes only from producing more in each hour of work.

### 10 · Recessions and unemployment

Economies do not grow smoothly. They grow for some years, shrink for a while, then grow again. A period when output falls is a [[recession]]; a common rule of thumb in the news is two quarters in a row of falling GDP.

<figure class="fig" id="fig-quarters">
<svg viewBox="0 0 320 200" role="img" aria-label="Quarterly growth with a recession" fill="none" stroke="currentColor"><path d="M20,100 H300" stroke-width="1.5"/><rect class="uf" x="26" y="58" width="15" height="42" fill-opacity="0.35"/><rect class="uf" x="47" y="49" width="15" height="51" fill-opacity="0.35"/><rect class="uf" x="68" y="64" width="15" height="36" fill-opacity="0.35"/><rect class="uf" x="89" y="58" width="15" height="42" fill-opacity="0.35"/><rect class="uf" x="110" y="70" width="15" height="30" fill-opacity="0.35"/><rect class="uf" x="131" y="85" width="15" height="15" fill-opacity="0.35"/><rect x="152" y="100" width="15" height="36" fill="#E0B400" fill-opacity="0.6" stroke="#E0B400"/><rect x="173" y="100" width="15" height="60" fill="#E0B400" fill-opacity="0.6" stroke="#E0B400"/><rect x="194" y="100" width="15" height="18" fill="#E0B400" fill-opacity="0.6" stroke="#E0B400"/><rect class="uf" x="215" y="79" width="15" height="21" fill-opacity="0.35"/><rect class="uf" x="236" y="64" width="15" height="36" fill-opacity="0.35"/><rect class="uf" x="257" y="49" width="15" height="51" fill-opacity="0.35"/><rect class="uf" x="278" y="58" width="15" height="42" fill-opacity="0.35"/><g fill="currentColor" stroke="none" font-size="12"><text x="140" y="180" fill="#E0B400">recession</text><text x="20" y="30">growth, quarter by quarter</text></g></svg>
<figcaption>Growth comes in waves; quarters of falling output (gold) make a recession. Idea from a chart by @BookNoteApp on X.</figcaption>
</figure>

Recessions feed on themselves. Worried people spend less; businesses sell less, so they cut jobs and stop investing; those who lose jobs spend less again, and the fall spreads. A recovery runs the same way in reverse. A person counts as **unemployed** only if they have no job, are available to start one and have looked for work recently. Students, retired people and those who have given up looking are not counted at all, so the unemployment rate can fall because people stop looking, not only because they find work. Nobody has found a reliable way to time downturns. Chapter 16 goes deep.

**Rule:** economies grow and shrink in turns, and a fall in spending spreads as lost sales turn into lost jobs.

```ng-numerical
id: c00-unemployment
title: Can unemployment fall without new jobs?
question: A town has {{E}} people in work and {{U}} people looking for work. Then {{q}} of the job-seekers give up looking. What is the unemployment rate now, in %?
var: E | 500 | 900 | 50
var: U | 40 | 80 | 10
var: q | 5 | 20 | 5
let: before = 100*U/(E+U)
answer: 100*(U-q)/(E+U-q)
unit: %
dp: 1
tol: 2
step: Before: $\dfrac{ {{U}} }{ {{E}}+{{U}} }\times100={{before:1}}\%$
step: After: $\dfrac{ {{U-q}} }{ {{E+U-q}} }\times100=$ **{{100*(U-q)/(E+U-q):1}} %**, lower, with not one new job
```

**In one breath:** GDP adds up a year's output; growth compounds, and only rising productivity lifts incomes for good. Output also moves in waves, and in a recession lost spending turns into lost jobs.

## Money, inflation, interest and banks

### 11 · What money is

Without money, people would have to swap goods directly, [[barter]], which works only when each side happens to want exactly what the other has. Money solves this. It is anything people accept in payment because they trust others will accept it from them in turn. It does three jobs: it pays, it prices everything in one unit, and it keeps value to spend later. With eight goods and no money, people must keep track of 28 swap rates (each pair once); price them in money and there are only 8.

<figure class="fig" id="fig-prices-to-track">
<svg viewBox="0 0 320 185" role="img" aria-label="Eight goods need 28 swap rates without money, 8 prices with it" fill="none" stroke="currentColor"><path d="M85,35 L124,51" stroke-width="0.8"/><path d="M85,35 L140,90" stroke-width="0.8"/><path d="M85,35 L124,129" stroke-width="0.8"/><path d="M85,35 L85,145" stroke-width="0.8"/><path d="M85,35 L46,129" stroke-width="0.8"/><path d="M85,35 L30,90" stroke-width="0.8"/><path d="M85,35 L46,51" stroke-width="0.8"/><path d="M124,51 L140,90" stroke-width="0.8"/><path d="M124,51 L124,129" stroke-width="0.8"/><path d="M124,51 L85,145" stroke-width="0.8"/><path d="M124,51 L46,129" stroke-width="0.8"/><path d="M124,51 L30,90" stroke-width="0.8"/><path d="M124,51 L46,51" stroke-width="0.8"/><path d="M140,90 L124,129" stroke-width="0.8"/><path d="M140,90 L85,145" stroke-width="0.8"/><path d="M140,90 L46,129" stroke-width="0.8"/><path d="M140,90 L30,90" stroke-width="0.8"/><path d="M140,90 L46,51" stroke-width="0.8"/><path d="M124,129 L85,145" stroke-width="0.8"/><path d="M124,129 L46,129" stroke-width="0.8"/><path d="M124,129 L30,90" stroke-width="0.8"/><path d="M124,129 L46,51" stroke-width="0.8"/><path d="M85,145 L46,129" stroke-width="0.8"/><path d="M85,145 L30,90" stroke-width="0.8"/><path d="M85,145 L46,51" stroke-width="0.8"/><path d="M46,129 L30,90" stroke-width="0.8"/><path d="M46,129 L46,51" stroke-width="0.8"/><path d="M30,90 L46,51" stroke-width="0.8"/><path d="M235,90 L235,35" class="u" stroke-width="1.5"/><path d="M235,90 L274,51" class="u" stroke-width="1.5"/><path d="M235,90 L290,90" class="u" stroke-width="1.5"/><path d="M235,90 L274,129" class="u" stroke-width="1.5"/><path d="M235,90 L235,145" class="u" stroke-width="1.5"/><path d="M235,90 L196,129" class="u" stroke-width="1.5"/><path d="M235,90 L180,90" class="u" stroke-width="1.5"/><path d="M235,90 L196,51" class="u" stroke-width="1.5"/><circle cx="85" cy="35" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="124" cy="51" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="140" cy="90" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="124" cy="129" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="85" cy="145" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="46" cy="129" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="30" cy="90" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="46" cy="51" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="235" cy="35" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="274" cy="51" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="290" cy="90" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="274" cy="129" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="235" cy="145" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="196" cy="129" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="180" cy="90" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="196" cy="51" r="6" fill="currentColor" fill-opacity="0.15"/><circle cx="235" cy="90" r="9" fill="#E0B400" stroke="#E0B400"/><g fill="currentColor" stroke="none" font-size="12"><text x="40" y="172">barter: 28 prices</text><text x="188" y="172">money: 8 prices</text></g></svg>
<figcaption>Eight goods swapped directly need 28 exchange rates; priced in money (gold centre), just 8. Idea from a chart by @BookNoteApp on X.</figcaption>
</figure>

Most money today is not backed by gold or anything else. Notes and bank balances are worth something because people trust they will be accepted tomorrow, and because the government accepts them for taxes. Money is a claim on things, not wealth in itself: a sum of money is worth exactly what it can buy, and that can change.

**Rule:** money has value because people trust others will accept it, and it is worth exactly what it can buy.

```ng-mnemonic
id: c00-money-jobs
title: The three jobs of money
trick: **Pay, Price, Park**
meaning: **Pay** for things (medium of exchange) · **Price** everything in one unit (unit of account) · **Park** value for later (store of value).
prompt: Name the three jobs money does.
```

### 12 · Inflation

[[Inflation]] is a general rise in prices across the economy, so each rupee buys less than it did. Statistics offices measure it by pricing a large basket of what households buy, month after month, and reporting how much more the same basket costs than a year earlier. The usual cause is spending growing faster than what the economy can produce: too much money chasing too few goods. It can also start on the supply side, when something used everywhere, like fuel, suddenly costs more. Once people expect prices to keep rising, they ask for higher pay and set higher prices in advance, and that keeps inflation going.

Even mild inflation adds up. At 2 % a year, ₹100 in cash buys about ₹55 worth after 30 years; at 5 %, about ₹23; at 10 %, about ₹6. Cash kept for years quietly loses value, and a pay rise smaller than inflation is really a pay cut: the [[purchasing power]] of the pay has fallen.

```ng-graph
id: c00-what-100-buys
title: What ₹100 in cash buys as the years pass
x: Years | 0 | 30
y: What ₹100 buys (₹) | 0 | 100
curve: Buys | 100/(1 + i/100)^x
slider: i | Inflation (% a year) | 1 | 12 | 0.5 | 5
preset: 2 % | i=2
preset: 5 % | i=5
preset: 10 % | i=10
note: Read off year 30 at 2 %, 5 % and 10 %: about 55, 23 and 6. Idea from a chart by @BookNoteApp on X.
```

**Rule:** inflation means each rupee buys less, and over many years even mild inflation takes a large share of what cash can buy.

### 13 · Interest rates

Interest is the price of money over time. A borrower pays it for using money now rather than later, and a saver earns it for waiting. Like other prices it rises when many want to borrow and few want to lend, and lenders charge more when the risk of not being repaid is higher and when they expect inflation to shrink what they get back.

The figure that matters is the [[real interest rate]]: the quoted rate minus inflation. A deposit paying 4 % while prices rise 5 % leaves you a little poorer every year. Interest is also charged on interest already added, so over long periods both savings and debts grow faster each year than the year before. The interest rate is the price of everything bought on credit and the reward for everything not spent.

```ng-numerical
id: c00-real-rate
title: What does your deposit really earn?
question: A fixed deposit pays {{r}} % a year while prices rise {{i}} % a year. Roughly what is the real interest rate, in %?
var: r | 3 | 8 | 0.5
var: i | 2 | 8 | 0.5
answer: r - i
unit: %
dp: 1
tol: 5
step: Real rate $\approx$ quoted rate $-$ inflation
step: $={{r}}-{{i}}=$ **{{r-i:1}} %** (a minus means you can buy less each year)
```

**Rule:** interest is the price of money over time, and the rate that counts is what is left after inflation.

### 14 · How banks create money

Most people picture a bank as a place that takes in savings and lends them out. That is not quite how it works. When a bank makes a loan, it does not hand over someone else's savings: it adds a new deposit to the borrower's account, and that deposit is new money that did not exist before. When the loan is repaid, the money disappears again. The Bank of England explained this plainly in 2014: most money is created by ordinary banks when they lend, and in Britain about 97 % of the money people hold is bank deposits rather than notes and coins. (In India notes and coins are a much bigger share, but bank deposits are still most of the money.)

A bank keeps only a small part of its deposits ready as cash. That works as long as only a few people ask for their money at once. If many ask together, even a sound bank can run out: a [[bank run]]. That is why governments insure deposits up to a limit (in India through the DICGC, a part of the RBI) and why central banks stand ready to lend to banks in trouble. The money in your account is really a loan from you to the bank. Chapter 15 goes deep.

**Rule:** banks create most money when they lend, and keep only a small part of deposits ready as cash.

```ng-explain
id: c00-bank-money
prompt: In four lines, explain to a friend how a bank loan of ₹1 lakh adds ₹1 lakh of new money, and what happens to it when the loan is repaid.
lines: 4
```

**In one breath:** money is trusted claims that pay, price and park value; inflation shrinks what it buys. Interest is the price of time, and only the rate after inflation counts. Banks create most money when they lend, which works only while depositors stay calm.

## Who steers: central banks and governments

### 15 · What central banks do

Every major economy has a [[central bank]]: the Reserve Bank of India here, the Federal Reserve in the United States, the Bank of England in Britain. Its main tool is a short-term interest rate (in India the repo rate) that feeds into what ordinary banks charge on loans and pay on deposits. Most central banks aim at a steady, low inflation; the RBI's target is 4 %, with a band of 2 to 6 %.

When inflation is too high, the central bank raises its rate. Borrowing gets dearer and saving pays more, so people and businesses spend less and prices rise more slowly. When the economy is weak, it cuts the rate to encourage spending. The difficulty is the delay: a rate change takes up to about two years to have its full effect on inflation, so central banks must act on forecasts, and can raise too much or too late. A central bank can slow the economy down or support it, but it cannot make it produce more for long. Creating money faster than output grows only raises prices.

<figure class="fig" id="fig-rate-lags">
<svg viewBox="0 0 320 195" role="img" aria-label="How long a rate change takes to work" fill="none" stroke="currentColor"><path d="M70,15 V150 H300" stroke-width="1.5"/><path d="M140,15 V150 M210,15 V150" stroke-dasharray="2 3" stroke-width="0.8"/><rect x="70" y="25" width="35" height="22" fill="#E0B400" fill-opacity="0.6" stroke="#E0B400"/><rect class="uf" x="105" y="65" width="175" height="22" fill-opacity="0.35"/><rect class="uf" x="125" y="105" width="155" height="22" fill-opacity="0.35"/><g fill="currentColor" stroke="none" font-size="12"><text x="10" y="40" fill="#E0B400">loans</text><text x="10" y="80">prices</text><text x="10" y="120">jobs</text><text x="66" y="168">0</text><text x="200" y="168">12</text><text x="270" y="168">24</text><text x="140" y="186">months after a rate change</text></g></svg>
<figcaption>A rate change reaches loan rates within weeks (gold); prices and jobs feel it over the next one to two years. Idea from a chart by @BookNoteApp on X.</figcaption>
</figure>

**Rule:** central banks steer inflation through interest rates, the full effect takes up to about two years, and they cannot make an economy produce more for long.

### 16 · What governments can and cannot do

Governments collect taxes and spend on schools, roads, pensions and defence. When they spend more than they collect in a year, the gap is a [[fiscal deficit]], and they borrow to cover it. Each year's deficit adds to the national [[debt]], the total still owed.

<figure class="fig" id="fig-deficits-debt">
<svg viewBox="0 0 320 195" role="img" aria-label="Each year's deficit adds to the debt" fill="none" stroke="currentColor"><path d="M20,170 H300" stroke-width="1.5"/><rect class="uf" x="30" y="104" width="24" height="66" fill-opacity="0.3"/><rect x="30" y="104" width="24" height="7" fill="#E0B400" stroke="#E0B400"/><rect class="uf" x="63" y="97" width="24" height="73" fill-opacity="0.3"/><rect x="63" y="97" width="24" height="7" fill="#E0B400" stroke="#E0B400"/><rect class="uf" x="96" y="88" width="24" height="82" fill-opacity="0.3"/><rect x="96" y="88" width="24" height="7" fill="#E0B400" stroke="#E0B400"/><rect class="uf" x="129" y="79" width="24" height="91" fill-opacity="0.3"/><rect x="129" y="79" width="24" height="7" fill="#E0B400" stroke="#E0B400"/><rect class="uf" x="162" y="68" width="24" height="102" fill-opacity="0.3"/><rect x="162" y="68" width="24" height="7" fill="#E0B400" stroke="#E0B400"/><rect class="uf" x="195" y="56" width="24" height="114" fill-opacity="0.3"/><rect x="195" y="56" width="24" height="7" fill="#E0B400" stroke="#E0B400"/><rect class="uf" x="228" y="43" width="24" height="127" fill-opacity="0.3"/><rect x="228" y="43" width="24" height="7" fill="#E0B400" stroke="#E0B400"/><rect class="uf" x="261" y="28" width="24" height="142" fill-opacity="0.3"/><rect x="261" y="28" width="24" height="7" fill="#E0B400" stroke="#E0B400"/><g fill="currentColor" stroke="none" font-size="12"><text x="30" y="30" fill="#E0B400">each year's deficit (gold)</text><text x="30" y="46">piles up as debt</text><text x="230" y="188">years</text></g></svg>
<figcaption>Each year's deficit (gold) sits on top of the debt left by the years before. Idea from a chart by @BookNoteApp on X.</figcaption>
</figure>

In a recession a government can soften the fall by spending more or taxing less, putting money into the economy when private spending drops. Some of this happens by itself: tax income falls and support payments rise as people lose work. What a government cannot do is make spending free. Everything it spends is paid for in one of three ways: taxes now, borrowing that must be repaid with interest from taxes later, or creating new money, which shows up as inflation. Every promise made with public money comes with a bill, even when nobody mentions it. Chapter 16 goes deep.

**Rule:** everything a government spends is paid for in the end by taxes, by borrowing or by inflation.

```ng-mnemonic
id: c00-who-pays
title: Who pays for public spending?
trick: **Tax, Borrow or Print: there is no fourth door**
meaning: Taxes now, borrowing (taxes later, with interest) or new money (inflation). Every public promise goes through one of the three.
prompt: What are the only three ways a government's spending is paid for?
```

```ng-explain
id: c00-sixteen-rules
prompt: On one sheet, write the sixteen rules of this chapter from memory, one line each. Then check them here and circle the ones you missed.
lines: 8
```

**In one breath:** central banks steer inflation with interest rates, slowly and only within limits. Governments can cushion a recession, but every rupee they spend comes from taxes, borrowing or inflation.
