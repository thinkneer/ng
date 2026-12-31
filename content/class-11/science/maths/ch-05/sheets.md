# Ch 5 · Linear Inequalities — sheets

## Derivation sheet: Three rules from one idea

*About 10 lines · 8 minutes · everything rests on one sentence.*

**The idea:** ${a<b}$ means that $b-a$ is positive.

**To prove:** (i) ${a+c<b+c{,}}$ (ii) ${ac<bc}$ for ${c>0{,}}$ (iii) ${ac>bc}$ for ${c<0.}$

<figure class="fig">
<svg viewBox="0 0 340 170" role="img" aria-label="Times minus 1 mirrors 2 and 5 to minus 2 and minus 5 and turns their order round" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20,120L320,120" stroke-opacity="0.55"/><path d="M34,116L34,124" stroke-opacity="0.45"/><path d="M56.7,116L56.7,124" stroke-opacity="0.45"/><path d="M79.3,116L79.3,124" stroke-opacity="0.45"/><path d="M102,116L102,124" stroke-opacity="0.45"/><path d="M124.7,116L124.7,124" stroke-opacity="0.45"/><path d="M147.3,116L147.3,124" stroke-opacity="0.45"/><path d="M170,116L170,124" stroke-opacity="0.45"/><path d="M192.7,116L192.7,124" stroke-opacity="0.45"/><path d="M215.3,116L215.3,124" stroke-opacity="0.45"/><path d="M238,116L238,124" stroke-opacity="0.45"/><path d="M260.7,116L260.7,124" stroke-opacity="0.45"/><path d="M283.3,116L283.3,124" stroke-opacity="0.45"/><path d="M306,116L306,124" stroke-opacity="0.45"/><text x="56.7" y="140" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−5</text><text x="124.7" y="140" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−2</text><text x="170" y="140" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">0</text><text x="215.3" y="140" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="283.3" y="140" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><circle cx="215.3" cy="120" r="5.5" fill="currentColor"/><circle cx="283.3" cy="120" r="5.5" fill="currentColor"/><text x="215.3" y="158" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="283.3" y="158" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><text x="249.3" y="158" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">&lt;</text><path d="M170,30L170,112" class="u" stroke-width="2" stroke-dasharray="5 4"/><path d="M215.3,112C215.3,62 124.7,62 124.7,112" stroke="#E0B400" stroke-width="2.5"/><path d="M120.2,106L124.7,112L129.2,106" stroke="#E0B400" stroke-width="2.5"/><path d="M283.3,112C283.3,8 56.7,8 56.7,112" stroke="#E0B400" stroke-width="2.5"/><path d="M52.2,106L56.7,112L61.2,106" stroke="#E0B400" stroke-width="2.5"/><text x="176" y="24" font-size="12" text-anchor="start" fill="currentColor" stroke="none">mirror at 0</text><circle cx="124.7" cy="120" r="6.5" fill="#E0B400" stroke="none"/><circle cx="56.7" cy="120" r="6.5" fill="#E0B400" stroke="none"/><text x="56.7" y="158" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">−b</text><text x="124.7" y="158" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">−a</text><text x="90.7" y="158" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">&lt;</text></svg>
<figcaption>a is left of b. After the mirror −b is left of −a.</figcaption>
</figure>

1. Let ${a<b.}$ Then ${b-a>0.}$
2. **(i)** Take the difference of the new sides:
$$(b+c)-(a+c)=b-a$$
3. It is still positive, so ${\boxed{a+c<b+c}.}$
4. **(ii) and (iii)** Take the difference again:
$$bc-ac=c(b-a)$$
5. If ${c>0{,}}$ positive times positive is positive: ${bc-ac>0{,}}$ so ${\boxed{ac<bc}.}$
6. If ${c<0{,}}$ negative times positive is negative: ${bc-ac<0{,}}$ so ${\boxed{ac>bc}.}$

**Marks examiners look for:** the meaning of ${a<b}$ · the difference of the new sides · the sign of the product in both cases.

**Go on:** prove in the same way that ${a<b}$ and ${b<c}$ give ${a<c.}$ (Add $b-a$ and $c-b.$)

## Derivation sheet: The mean is never below the root of the product

*About 8 lines · 7 minutes · you meet it again in Chapter 8.*

**To prove:** for positive $a$ and $b$

$$\frac{a+b}2\ge\sqrt{ab}$$

<figure class="fig">
<svg viewBox="0 0 340 156" role="img" aria-label="Half circle over a + b: the radius is the mean, the height over the joint is the root of ab" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M60,130A110,110 0 0 1 280,130" /><path d="M60,130L236,130" class="u" stroke-width="3"/><path d="M236,130L280,130" stroke-width="3"/><path d="M236,130L236,42" stroke="#E0B400" stroke-width="3.5"/><path d="M170,130L170,20" stroke-dasharray="5 4"/><text x="118" y="148" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a = 8</text><text x="258" y="148" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">b = 2</text><text x="244" y="92" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">4</text><text x="162" y="75" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">5</text></svg>
<figcaption>Radius = half of a + b. Gold height = root of ab. No height beats the radius.</figcaption>
</figure>

1. A square is never negative: ${(\sqrt a-\sqrt b)^2\ge0.}$
2. Open it: ${a-2\sqrt{ab}+b\ge0.}$
3. Add $2\sqrt{ab}$ on both sides: ${a+b\ge2\sqrt{ab}.}$
4. Divide by 2, a positive number:
$$\boxed{\frac{a+b}2\ge\sqrt{ab}}$$
5. Both sides are equal only if ${\sqrt a=\sqrt b{,}}$ that is ${a=b.}$

**Marks examiners look for:** starting from a true statement · the rule used in each step · when equality holds.

**Use it:** a rectangle has an area of 36 cm². Its sides satisfy ${\tfrac{a+b}2\ge6{,}}$ so its perimeter $2(a+b)$ is at least 24 cm. The square with side 6 cm reaches it.

## Famous problem: Can you still save the average?

You ride to a village 30 km away at 15 km/h. On the way back you want to hurry, so that the average for the whole trip becomes 30 km/h.

**Try on paper:** how fast must you ride back? Guess first. Then find the average for the return speeds 30, 60 and 300 km/h.

<details><summary>Our worked solution</summary>

**Time, not speed.** The whole trip is 60 km. An average of 30 km/h allows 2 hours for it. The way out took ${30\div15=2}$ hours. Nothing is left. **No speed is enough.**

**All averages at once.** Let the return speed be ${v>0.}$ The total time is $2+\tfrac{30}v$ hours.

$$A=\frac{60}{2+\frac{30}v}$$

Since ${\tfrac{30}v>0{,}}$ the denominator is larger than 2. So

$$\boxed{A<30\ \text{for every }v}$$

| Back at | Average |
|---|---|
| 30 km/h | 20 km/h |
| 60 km/h | 24 km/h |
| 300 km/h | about 28.6 km/h |

**What it shows.** A strict inequality can say more than an equation: you may come as close to 30 as you like and never reach it. And the mean of two speeds, here $\tfrac{15+v}2{,}$ is not the average speed.

</details>

## Famous problem: Archimedes traps a number

About 250 BCE nobody could write π exactly. Archimedes did something better than guess: he proved that it lies between two numbers.

<figure class="fig">
<svg viewBox="0 0 340 228" role="img" aria-label="A circle between an inner and an outer regular hexagon" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="170" cy="112" r="78" stroke="#E0B400" stroke-width="4"/><path d="M248,112L209,44.5L131,44.5L92,112L131,179.5L209,179.5Z" class="u" stroke-width="2.5"/><path d="M248,67L170,21.9L92,67L92,157L170,202.1L248,157Z" stroke-dasharray="6 4"/><path d="M170,112L248,112" stroke-opacity="0.6"/><path d="M170,112L209,44.5" stroke-opacity="0.6"/><text x="208" y="128" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">r</text><text x="170" y="220" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">inside 6r, outside about 6.93r</text></svg>
<figcaption>The gold circle is longer than the inner path and shorter than the outer one.</figcaption>
</figure>

**Try on paper:** a circle has radius $r.$ Its circumference is $2\pi r.$ Walk round the inner hexagon, then round the outer one. Which double inequality for π do you get?

<details><summary>Our worked solution</summary>

**Inner hexagon.** It consists of six equilateral triangles with side $r.$ Its path is $6r{,}$ shorter than the circle, because every straight side is a short cut.

**Outer hexagon.** Its six triangles have the *height* $r.$ An equilateral triangle with height $r$ has the side $\tfrac{2r}{\sqrt3}.$ The path is $\tfrac{12r}{\sqrt3}=4\sqrt3\,r{,}$ longer than the circle.

$$6r<2\pi r<4\sqrt3\,r$$

Divide by $2r{,}$ which is positive:

$$\boxed{3<\pi<2\sqrt3\approx3.464}$$

**Archimedes went on.** He doubled the sides to 12, 24, 48 and 96 and reached

$$3\tfrac{10}{71}<\pi<3\tfrac17$$

In decimals: ${3.1408<\pi<3.1429.}$ Three digits are certain.

**What it shows.** Between two borders a number is known as well as you need it. Every measured value in Physics is such a double inequality.

</details>

## Famous problem: The mixture is always in between

Bottle A holds 2 g of salt in 5 mL, bottle B 6 g in 3 mL. Pour them together and you have 8 g in 8 mL: tops added, bottoms added.

<figure class="fig">
<svg viewBox="0 0 340 206" role="img" aria-label="Arrows for two solutions and their sum; the sum has a slope between the two" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M28,180L310,180" stroke-opacity="0.55"/><path d="M40,188.5L40,16.8" stroke-opacity="0.55"/><path d="M40,180L190,146" class="u" stroke-width="3"/><path d="M183.7,150.9L190,146L182.2,144.3" class="u" stroke-width="3"/><path d="M40,180L130,78" class="u" stroke-width="3"/><path d="M127.8,85.7L130,78L122.7,81.2" class="u" stroke-width="3"/><path d="M40,180L280,44" stroke="#E0B400" stroke-width="3.5"/><path d="M275.4,50.5L280,44L272,44.6" stroke="#E0B400" stroke-width="3.5"/><path d="M190,146L280,44" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M130,78L280,44" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="200" y="160" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">2 g in 5 mL</text><text x="124" y="68" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">6 g in 3 mL</text><text x="276" y="34" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">8 g in 8 mL</text><text x="310" y="198" font-size="12" text-anchor="end" fill="currentColor" stroke="none">mL</text><text x="34" y="31" font-size="12" text-anchor="end" fill="currentColor" stroke="none">g</text></svg>
<figcaption>Steepness = strength. The gold sum lies between the two arrows.</figcaption>
</figure>

**Try on paper:** is $\tfrac{2+6}{5+3}$ between $\tfrac25$ and $\tfrac63$? Try three more pairs of positive fractions. Then prove it for all of them.

<details><summary>Our worked solution</summary>

**To prove:** if ${\tfrac ab<\tfrac cd}$ with positive $a,b,c,d{,}$ then

$$\frac ab<\frac{a+c}{b+d}<\frac cd$$

**One tool.** Multiply ${\tfrac ab<\tfrac cd}$ by ${bd>0{:}}$ it says ${ad<bc.}$

**Left part.** Add $ab$ on both sides:

$$\begin{aligned}ab+ad&<ab+bc\\a(b+d)&<b(a+c)\end{aligned}$$

Divide by ${b(b+d)>0{:}}$ $\ \tfrac ab<\tfrac{a+c}{b+d}.$

**Right part.** Add $cd$ to ${ad<bc{:}}$

$$\begin{aligned}ad+cd&<bc+cd\\d(a+c)&<c(b+d)\end{aligned}$$

Divide by ${d(b+d)>0{:}}$ $\ \tfrac{a+c}{b+d}<\tfrac cd.$

**What it shows.** No mixture is stronger than its strongest part or weaker than its weakest. So a tank of 10 % acid can never be brought to 16 % with 15 % acid. The wrong way to add fractions, tops and bottoms, is the right way to mix.

</details>
