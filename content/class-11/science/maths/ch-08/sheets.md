# Ch 8 · Sequences and Series — sheets

## Derivation sheet: The sum of a G.P.

*About 10 lines · 6 minutes · asked in most schools.*

**To prove:** ${a+ar+ar^2+\cdots+ar^{n-1}=\dfrac{a(r^n-1)}{r-1}}$ for ${r\ne1}.$

<figure class="fig">
<svg viewBox="0 0 340 154" role="img" aria-label="The sum 3 plus 6 plus 12 plus 24 plus 48 written twice, the second row doubled and moved one place" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g><text x="4" y="33" font-size="13.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">S =</text><rect x="59" y="13" width="38" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="59" y="13" width="38" height="30" rx="5"/><text x="78" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="105" y="13" width="38" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="105" y="13" width="38" height="30" rx="5"/><text x="124" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><rect x="151" y="13" width="38" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="151" y="13" width="38" height="30" rx="5"/><text x="170" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">12</text><rect x="197" y="13" width="38" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="197" y="13" width="38" height="30" rx="5"/><text x="216" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">24</text><rect x="243" y="13" width="38" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="243" y="13" width="38" height="30" rx="5"/><text x="262" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">48</text></g><g><text x="4" y="79" font-size="13.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">2S =</text><rect x="105" y="59" width="38" height="30" rx="5" fill="#E0B400" fill-opacity="0.45"/><text x="124" y="80" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><rect x="151" y="59" width="38" height="30" rx="5" fill="#E0B400" fill-opacity="0.45"/><text x="170" y="80" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">12</text><rect x="197" y="59" width="38" height="30" rx="5" fill="#E0B400" fill-opacity="0.45"/><text x="216" y="80" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">24</text><rect x="243" y="59" width="38" height="30" rx="5" fill="#E0B400" fill-opacity="0.45"/><text x="262" y="80" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">48</text><rect x="289" y="59" width="38" height="30" rx="5" fill="#E0B400" fill-opacity="0.45"/><text x="308" y="80" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">96</text></g><g><path d="M104,92 L144,10"  stroke-width="2"/><path d="M150,92 L190,10"  stroke-width="2"/><path d="M196,92 L236,10"  stroke-width="2"/><path d="M242,92 L282,10"  stroke-width="2"/></g><g><path d="M4,104 H330"  stroke-opacity="0.5"/><text x="4" y="133" font-size="13.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">2S − S =</text><rect x="239" y="112" width="78" height="32" rx="5" fill="#E0B400" fill-opacity="0.22"/><text x="278" y="133" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">96 − 3</text></g></svg>
<figcaption>The idea with 3 + 6 + 12 + 24 + 48: double, move, subtract.</figcaption>
</figure>

1. Call the sum ${S_n}{:}$
$$S_n=a+ar+ar^2+\cdots+ar^{n-1}$$
2. Multiply both sides by r. Every term turns into the next one:
$$rS_n=ar+ar^2+\cdots+ar^{n-1}+ar^n$$
3. Write the second line under the first, one place further to the right. The terms from ${ar}$ to ${ar^{n-1}}$ stand in both.
4. Subtract the first line from the second:
$$rS_n-S_n=ar^n-a$$
5. Take out the common factors:
$$(r-1)S_n=a(r^n-1)$$
6. Since ${r\ne1}{,}$ divide by ${r-1}{:}$
$$\boxed{S_n=\frac{a(r^n-1)}{r-1}}$$
7. If ${r=1}{,}$ all n terms are a. Then ${S_n=na}.$

**Marks examiners look for:** both lines written out · “the middle terms cancel” · ${r\ne1}$ before dividing · the case ${r=1}.$

**Check it:** for ${n=1}$ the formula gives ${a}{;}$ for ${n=2}$ it gives ${a(r+1)}.$

## Derivation sheet: A.M. is never less than G.M.

*About 8 lines · 5 minutes.*

**To prove:** for positive a and b, ${\dfrac{a+b}2\ge\sqrt{ab}}{,}$ with equality only for ${a=b}.$

<figure class="fig">
<svg viewBox="0 0 340 212" role="img" aria-label="Semicircle on a plus b: the radius is the arithmetic mean A, the height where a and b meet is the geometric mean G" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,170 A140,140 0 0 1 310,170 Z" /><path d="M170,170 V30" class="u" stroke-width="2.6"/><path d="M254,170 V58" stroke="#E0B400" stroke-width="3"/><path d="M170,170 L254,58" class="u" stroke-width="1.6" stroke-dasharray="5 4"/><path d="M246,170 v-8 h8"  stroke-opacity="0.6"/><circle cx="170" cy="170" r="3" fill="currentColor" stroke="none"/><circle cx="254" cy="58" r="3.5" fill="currentColor" stroke="none"/><text x="160" y="110" font-size="16" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">A</text><text x="263" y="124" font-size="16" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">G</text><path d="M30,180 v8 H252 v-8"  stroke-opacity="0.6"/><text x="142" y="204" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><path d="M256,180 v8 H310 v-8"  stroke-opacity="0.6"/><text x="282" y="204" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text></svg>
<figcaption>The height G never rises above the radius A.</figcaption>
</figure>

1. a and b are positive, so ${\sqrt a}$ and ${\sqrt b}$ exist.
2. Form the difference:
$$A-G=\frac{a+b}2-\sqrt{ab}$$
3. One denominator:
$$A-G=\frac{a-2\sqrt a\sqrt b+b}2$$
4. The numerator is a perfect square:
$$A-G=\frac{(\sqrt a-\sqrt b)^2}2$$
5. A square is never negative:
$$\boxed{A-G\ge0,\quad A\ge G}$$
6. The square is 0 only if ${\sqrt a=\sqrt b}{,}$ that is ${a=b}.$

**Marks examiners look for:** starting from ${A-G}$ · the perfect square · the reason “never negative” · the case of equality.

**In the drawing:** the small right triangle has the sides ${G}{,}$ ${\dfrac{a-b}2}$ and the longest side ${A}.$ So ${A^2-G^2=\left(\dfrac{a-b}2\right)^2}.$

## Famous problem: Achilles and the tortoise

Achilles runs 10 m a second, a tortoise walks 1 m a second. It gets 100 m of start. Zeno of Elea argued about 2450 years ago: when Achilles reaches the place where the tortoise was, it has moved on a little. When he reaches that place, it has moved on again. So he never catches it. Or does he?

**Try on paper:** write the distances Achilles runs, one after the other. Which list do you get?

<details><summary>Our worked solution</summary>

While Achilles runs 100 m, the tortoise walks 10 m. While he runs these 10 m, it walks 1 m, and so on:

$$100+10+1+0.1+\cdots$$

A G.P. with ${a=100}$ and ${r=\dfrac1{10}}.$ Zeno is right that it has infinitely many terms. But its sum is finite:

$$\frac{100}{1-\frac1{10}}=\frac{1000}9=111\frac19\text{ m}$$

The times are 10 s, 1 s, 0.1 s, … and add up to

$$\boxed{11\frac19\text{ seconds}}$$

**Check it another way:** Achilles gains 9 m every second. For 100 m he needs ${\dfrac{100}9=11\dfrac19}$ seconds.

<figure class="fig">
<svg viewBox="0 0 340 108" role="img" aria-label="Steps of length 1, one half, one quarter close in on the point 2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14,60 H328"  stroke-opacity="0.7"/><path d="M14,52 Q89,12 164,52" stroke="#E0B400" stroke-width="2.2"/><path d="M164,52 L155.0,51.6" stroke="#E0B400" stroke-width="2.2"/><path d="M164,52 L158.7,44.7" stroke="#E0B400" stroke-width="2.2"/><circle cx="14" cy="60" r="4" class="uf" stroke="none"/><text x="89" y="86" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><path d="M164,52 Q201.5,28 239,52" stroke="#E0B400" stroke-width="2.2"/><path d="M239,52 L230.1,50.9" stroke="#E0B400" stroke-width="2.2"/><path d="M239,52 L234.3,44.3" stroke="#E0B400" stroke-width="2.2"/><circle cx="164" cy="60" r="4" class="uf" stroke="none"/><text x="201.5" y="86" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">½</text><path d="M239,52 Q257.75,40 276.5,52" stroke="#E0B400" stroke-width="2.2"/><path d="M276.5,52 L267.6,50.9" stroke="#E0B400" stroke-width="2.2"/><path d="M276.5,52 L271.8,44.3" stroke="#E0B400" stroke-width="2.2"/><circle cx="239" cy="60" r="4" class="uf" stroke="none"/><text x="257.75" y="86" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">¼</text><path d="M276.5,52 Q285.875,42.625 295.25,52" stroke="#E0B400" stroke-width="2.2"/><circle cx="276.5" cy="60" r="4" class="uf" stroke="none"/><path d="M295.25,52 Q299.938,47.3125 304.625,52" stroke="#E0B400" stroke-width="2.2"/><circle cx="295.25" cy="60" r="4" class="uf" stroke="none"/><path d="M314,36 V74" class="u" stroke-width="2.4"/><text x="314" y="98" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text></svg>
<figcaption>The same idea with halves: 1 + ½ + ¼ + … closes in on 2.</figcaption>
</figure>

**What it shows.** Infinitely many steps need not take for ever, if each is a fixed part of the one before.

</details>

## Famous problem: A snowflake with an endless border

Take an equilateral triangle. Cut every side into three equal parts and set a small triangle on the middle part. Do the same with every new side, again and again. How long does the border get? How large the area?

<figure class="fig">
<svg viewBox="0 0 340 162" role="img" aria-label="A triangle, then a star with 12 sides, then a snowflake with 48 sides" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M17.0,104.5 L60.0,30.0 L103.0,104.5 Z" class="uf" fill-opacity="0.25" stroke="none"/><path d="M17.0,104.5 L60.0,30.0 L103.0,104.5 Z"/><text x="60" y="154" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">3 sides</text><path d="M127.0,104.5 L141.3,79.7 L127.0,54.8 L155.7,54.8 L170.0,30.0 L184.3,54.8 L213.0,54.8 L198.7,79.7 L213.0,104.5 L184.3,104.5 L170.0,129.3 L155.7,104.5 Z" class="uf" fill-opacity="0.25" stroke="none"/><path d="M127.0,104.5 L141.3,79.7 L127.0,54.8 L155.7,54.8 L170.0,30.0 L184.3,54.8 L213.0,54.8 L198.7,79.7 L213.0,104.5 L184.3,104.5 L170.0,129.3 L155.7,104.5 Z"/><text x="170" y="154" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">12 sides</text><path d="M237.0,104.5 L241.8,96.2 L237.0,87.9 L246.6,87.9 L251.3,79.7 L246.6,71.4 L237.0,71.4 L241.8,63.1 L237.0,54.8 L246.6,54.8 L251.3,46.6 L256.1,54.8 L265.7,54.8 L270.4,46.6 L265.7,38.3 L275.2,38.3 L280.0,30.0 L284.8,38.3 L294.3,38.3 L289.6,46.6 L294.3,54.8 L303.9,54.8 L308.7,46.6 L313.4,54.8 L323.0,54.8 L318.2,63.1 L323.0,71.4 L313.4,71.4 L308.7,79.7 L313.4,87.9 L323.0,87.9 L318.2,96.2 L323.0,104.5 L313.4,104.5 L308.7,112.8 L303.9,104.5 L294.3,104.5 L289.6,112.8 L294.3,121.0 L284.8,121.0 L280.0,129.3 L275.2,121.0 L265.7,121.0 L270.4,112.8 L265.7,104.5 L256.1,104.5 L251.3,112.8 L246.6,104.5 Z" class="uf" fill-opacity="0.25" stroke="none"/><path d="M237.0,104.5 L241.8,96.2 L237.0,87.9 L246.6,87.9 L251.3,79.7 L246.6,71.4 L237.0,71.4 L241.8,63.1 L237.0,54.8 L246.6,54.8 L251.3,46.6 L256.1,54.8 L265.7,54.8 L270.4,46.6 L265.7,38.3 L275.2,38.3 L280.0,30.0 L284.8,38.3 L294.3,38.3 L289.6,46.6 L294.3,54.8 L303.9,54.8 L308.7,46.6 L313.4,54.8 L323.0,54.8 L318.2,63.1 L323.0,71.4 L313.4,71.4 L308.7,79.7 L313.4,87.9 L323.0,87.9 L318.2,96.2 L323.0,104.5 L313.4,104.5 L308.7,112.8 L303.9,104.5 L294.3,104.5 L289.6,112.8 L294.3,121.0 L284.8,121.0 L280.0,129.3 L275.2,121.0 L265.7,121.0 L270.4,112.8 L265.7,104.5 L256.1,104.5 L251.3,112.8 L246.6,104.5 Z"/><text x="280" y="154" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">48 sides</text></svg>
<figcaption>The first three stages: 3, 12 and 48 sides.</figcaption>
</figure>

**Try on paper:** by which factor does the border grow at each stage? How many new triangles come, and how small are they?

<details><summary>Our worked solution</summary>

**The border.** Each side is replaced by four sides of a third of its length. So the border grows by the factor ${\dfrac43}$ at every stage:

$$P,\ \tfrac43P,\ \left(\tfrac43\right)^2P,\ …$$

Here ${r>1}{:}$ it grows beyond every limit. Start with sides of 3 cm. After 100 stages the border would be longer than the way from the Earth to the Sun.

**The area.** Call the first triangle 1. At the first stage come 3 triangles of area ${\dfrac19}{,}$ together ${\dfrac13}.$ At each later stage there are 4 times as many, each of ${\dfrac19}$ the area. So the added areas form a G.P. with ${r=\dfrac49}{:}$

$$1+\frac13+\frac13\cdot\frac49+\cdots=1+\frac{\frac13}{1-\frac49}$$

$$\boxed{\text{area}=1+\frac35=\frac85}$$

**What it shows.** One figure holds both kinds of G.P.: an endless border round an area you could paint. Helge von Koch described the curve in Sweden in 1904.

</details>

## Famous problem: Everyone brings five

“Pay ₹1000, bring five new members, and each of them brings five. Everyone earns!” Such clubs are called pyramid schemes. They are against the law in India. Why can they not work?

**Try on paper:** one person starts and brings five. Write the number of new members in each round. In which round would the world run out of people? About 8 billion live on it.

<details><summary>Our worked solution</summary>

New members per round: 5, 25, 125, … In round n there are ${5^n}.$ Together after n rounds:

$$S_n=\frac{5(5^n-1)}{5-1}$$

| Round | New members | Together |
|---|---|---|
| 5 | 3125 | 3905 |
| 10 | 9 765 625 | about 1.2 crore |
| 14 | 6.1 billion | 7.6 billion |
| 15 | 30.5 billion | impossible |

After 14 rounds nearly everyone on Earth would be in. Real schemes break down much earlier.

**Who loses?** The last round, because it finds nobody new. How large is it?

$$\frac{5^n}{S_n}\approx\frac45$$

$$\boxed{\text{about 80 \% lose}}$$

whenever it stops, after 3 rounds or after 14.

**What it shows.** In a growing G.P. the last term outweighs all others. Here the last term is the people who paid and got nothing.

</details>
