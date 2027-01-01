# Ch 13 · Statistics — sheets

## Derivation sheet: The short formula for the variance

*About 10 lines · 6 minutes.*

**To prove:** ${\sigma^2=\dfrac{\sum x_i^2}n-\bar x^2}$

<figure class="fig">
<svg viewBox="0 0 340 150" role="img" aria-label="Right triangle with legs mean 10 and standard deviation 5; the square on the long side is 125" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M50,110 L210,110 L210,30 Z" class="uf" fill-opacity=".1" stroke="none"/><path d="M50,110 L210,110" class="u" stroke-width="2.4"/><path d="M210,110 L210,30" stroke="#E0B400" stroke-width="3.4"/><path d="M50,110 L210,30"  stroke-width="2.2"/><path d="M200,110 v-10 h10" stroke-width="1.2"/><text x="130" y="128" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">mean 10: square 100</text><text x="220" y="68" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">σ = 5:</text><text x="220" y="84" font-size="12" text-anchor="start" fill="currentColor" stroke="none">square 25</text><text x="112" y="62" font-size="12" text-anchor="end" fill="currentColor" stroke="none">square 125</text></svg>
<figcaption>Line B from the notes: 100 + 25 = 125.</figcaption>
</figure>

1. The definition:
$$\sigma^2=\frac1n\sum(x_i-\bar x)^2$$
2. Open every bracket:
$$(x_i-\bar x)^2=x_i^2-2\bar x\,x_i+\bar x^2$$
3. Add up n such lines. The mean is the same number in each of them, so it may stand in front of the sum:
$$\sum x_i^2-2\bar x\sum x_i+n\bar x^2$$
4. Use ${\sum x_i=n\bar x}{:}$
$$\begin{aligned}&\sum x_i^2-2n\bar x^2+n\bar x^2\\&=\sum x_i^2-n\bar x^2\end{aligned}$$
5. Divide by n:
$$\boxed{\sigma^2=\frac{\sum x_i^2}n-\bar x^2}$$

**What the triangle says.** ${\bar x^2+\sigma^2}$ is the mean of the squares. That is Pythagoras with the legs mean and σ. So the mean of the squares is never smaller than the square of the mean.

**Marks examiners look for:** the definition first · all three sums · the step with ${n\bar x}$ · the result in one line.

## Derivation sheet: Shift and stretch

*About 9 lines · 5 minutes.*

**To prove:** for ${y_i=ax_i+b}$ the mean is ${a\bar x+b}$ and the variance is ${a^2\sigma^2}.$

<figure class="fig">
<svg viewBox="0 0 340 216" role="img" aria-label="Four numbers, then shifted by 6, then doubled" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g><path d="M18,50 L328,50"  stroke-width="1.3" stroke-opacity=".7"/><path d="M24,50 L24,54"  stroke-width="1.5"/><text x="24" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M37.3,50 L37.3,54"  stroke-width="1.5"/><path d="M50.6,50 L50.6,54"  stroke-width="1.5"/><text x="50.6" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M63.9,50 L63.9,54"  stroke-width="1.5"/><path d="M77.2,50 L77.2,54"  stroke-width="1.5"/><text x="77.2" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M90.5,50 L90.5,54"  stroke-width="1.5"/><path d="M103.8,50 L103.8,54"  stroke-width="1.5"/><text x="103.8" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M117.1,50 L117.1,54"  stroke-width="1.5"/><path d="M130.4,50 L130.4,54"  stroke-width="1.5"/><text x="130.4" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">8</text><path d="M143.7,50 L143.7,54"  stroke-width="1.5"/><path d="M157,50 L157,54"  stroke-width="1.5"/><text x="157" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M170.3,50 L170.3,54"  stroke-width="1.5"/><path d="M183.6,50 L183.6,54"  stroke-width="1.5"/><text x="183.6" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">12</text><path d="M196.9,50 L196.9,54"  stroke-width="1.5"/><path d="M210.2,50 L210.2,54"  stroke-width="1.5"/><text x="210.2" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">14</text><path d="M223.5,50 L223.5,54"  stroke-width="1.5"/><path d="M236.8,50 L236.8,54"  stroke-width="1.5"/><text x="236.8" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">16</text><path d="M250.1,50 L250.1,54"  stroke-width="1.5"/><path d="M263.4,50 L263.4,54"  stroke-width="1.5"/><text x="263.4" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">18</text><path d="M276.7,50 L276.7,54"  stroke-width="1.5"/><path d="M290,50 L290,54"  stroke-width="1.5"/><text x="290" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">20</text><path d="M303.3,50 L303.3,54"  stroke-width="1.5"/><path d="M316.6,50 L316.6,54"  stroke-width="1.5"/><text x="316.6" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">22</text><circle cx="37.3" cy="42" r="5" class="uf" stroke="none"/><circle cx="77.2" cy="42" r="5" class="uf" stroke="none"/><circle cx="117.1" cy="42" r="5" class="uf" stroke="none"/><circle cx="130.4" cy="42" r="5" class="uf" stroke="none"/><path d="M54.1,26 L126.9,26" stroke="#E0B400" stroke-width="3"/><path d="M90.5,19 L90.5,31"  stroke-width="2.4"/><text x="134.9" y="30" font-size="12" text-anchor="start" fill="currentColor" stroke="none">mean 5, σ = 2.7</text></g><g><path d="M18,122 L328,122"  stroke-width="1.3" stroke-opacity=".7"/><path d="M24,122 L24,126"  stroke-width="1.5"/><text x="24" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M37.3,122 L37.3,126"  stroke-width="1.5"/><path d="M50.6,122 L50.6,126"  stroke-width="1.5"/><text x="50.6" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M63.9,122 L63.9,126"  stroke-width="1.5"/><path d="M77.2,122 L77.2,126"  stroke-width="1.5"/><text x="77.2" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M90.5,122 L90.5,126"  stroke-width="1.5"/><path d="M103.8,122 L103.8,126"  stroke-width="1.5"/><text x="103.8" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M117.1,122 L117.1,126"  stroke-width="1.5"/><path d="M130.4,122 L130.4,126"  stroke-width="1.5"/><text x="130.4" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">8</text><path d="M143.7,122 L143.7,126"  stroke-width="1.5"/><path d="M157,122 L157,126"  stroke-width="1.5"/><text x="157" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M170.3,122 L170.3,126"  stroke-width="1.5"/><path d="M183.6,122 L183.6,126"  stroke-width="1.5"/><text x="183.6" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">12</text><path d="M196.9,122 L196.9,126"  stroke-width="1.5"/><path d="M210.2,122 L210.2,126"  stroke-width="1.5"/><text x="210.2" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">14</text><path d="M223.5,122 L223.5,126"  stroke-width="1.5"/><path d="M236.8,122 L236.8,126"  stroke-width="1.5"/><text x="236.8" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">16</text><path d="M250.1,122 L250.1,126"  stroke-width="1.5"/><path d="M263.4,122 L263.4,126"  stroke-width="1.5"/><text x="263.4" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">18</text><path d="M276.7,122 L276.7,126"  stroke-width="1.5"/><path d="M290,122 L290,126"  stroke-width="1.5"/><text x="290" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">20</text><path d="M303.3,122 L303.3,126"  stroke-width="1.5"/><path d="M316.6,122 L316.6,126"  stroke-width="1.5"/><text x="316.6" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">22</text><circle cx="117.1" cy="114" r="5" class="uf" stroke="none"/><circle cx="157" cy="114" r="5" class="uf" stroke="none"/><circle cx="196.9" cy="114" r="5" class="uf" stroke="none"/><circle cx="210.2" cy="114" r="5" class="uf" stroke="none"/><path d="M133.9,98 L206.7,98" stroke="#E0B400" stroke-width="3"/><path d="M170.3,91 L170.3,103"  stroke-width="2.4"/><text x="214.7" y="102" font-size="12" text-anchor="start" fill="currentColor" stroke="none"></text><text x="125.9" y="102" font-size="12" text-anchor="end" fill="currentColor" stroke="none">mean 11, σ = 2.7</text></g><g><path d="M18,194 L328,194"  stroke-width="1.3" stroke-opacity=".7"/><path d="M24,194 L24,198"  stroke-width="1.5"/><text x="24" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M37.3,194 L37.3,198"  stroke-width="1.5"/><path d="M50.6,194 L50.6,198"  stroke-width="1.5"/><text x="50.6" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M63.9,194 L63.9,198"  stroke-width="1.5"/><path d="M77.2,194 L77.2,198"  stroke-width="1.5"/><text x="77.2" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M90.5,194 L90.5,198"  stroke-width="1.5"/><path d="M103.8,194 L103.8,198"  stroke-width="1.5"/><text x="103.8" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M117.1,194 L117.1,198"  stroke-width="1.5"/><path d="M130.4,194 L130.4,198"  stroke-width="1.5"/><text x="130.4" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">8</text><path d="M143.7,194 L143.7,198"  stroke-width="1.5"/><path d="M157,194 L157,198"  stroke-width="1.5"/><text x="157" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M170.3,194 L170.3,198"  stroke-width="1.5"/><path d="M183.6,194 L183.6,198"  stroke-width="1.5"/><text x="183.6" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">12</text><path d="M196.9,194 L196.9,198"  stroke-width="1.5"/><path d="M210.2,194 L210.2,198"  stroke-width="1.5"/><text x="210.2" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">14</text><path d="M223.5,194 L223.5,198"  stroke-width="1.5"/><path d="M236.8,194 L236.8,198"  stroke-width="1.5"/><text x="236.8" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">16</text><path d="M250.1,194 L250.1,198"  stroke-width="1.5"/><path d="M263.4,194 L263.4,198"  stroke-width="1.5"/><text x="263.4" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">18</text><path d="M276.7,194 L276.7,198"  stroke-width="1.5"/><path d="M290,194 L290,198"  stroke-width="1.5"/><text x="290" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">20</text><path d="M303.3,194 L303.3,198"  stroke-width="1.5"/><path d="M316.6,194 L316.6,198"  stroke-width="1.5"/><text x="316.6" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">22</text><circle cx="50.6" cy="186" r="5" class="uf" stroke="none"/><circle cx="130.4" cy="186" r="5" class="uf" stroke="none"/><circle cx="210.2" cy="186" r="5" class="uf" stroke="none"/><circle cx="236.8" cy="186" r="5" class="uf" stroke="none"/><path d="M84.1,170 L229.9,170" stroke="#E0B400" stroke-width="3"/><path d="M157,163 L157,175"  stroke-width="2.4"/><text x="237.9" y="174" font-size="12" text-anchor="start" fill="currentColor" stroke="none"></text><text x="235.9" y="174" font-size="12" text-anchor="start" fill="currentColor" stroke="none">σ = 5.5</text><text x="78.1" y="174" font-size="12" text-anchor="end" fill="currentColor" stroke="none">mean 10</text></g></svg>
<figcaption>First row: four numbers. Second: each + 6. Third: each × 2.</figcaption>
</figure>

1. Sum of the new values. The b is added n times:
$$\sum y_i=a\sum x_i+nb$$
2. Divide by n:
$$\boxed{\bar y=a\bar x+b}$$
3. The new deviation. Here b disappears:
$$y_i-\bar y=a(x_i-\bar x)$$
4. Square, add, divide by n:
$$\boxed{\sigma_y^2=a^2\sigma_x^2}$$
5. The positive root: ${\sigma_y=|a|\,\sigma_x}.$

**The shortcut method is this rule read backwards.** From ${y=\dfrac{x-A}h}$ follows ${x=hy+A}.$ So ${\bar x=h\bar y+A}$ and ${\sigma_x=h\,\sigma_y}.$

**Marks examiners look for:** nb, not b, in line 1 · the line in which b cancels · a², not a · the modulus in the last line.

## Famous problem: Where should the shop stand?

Eight houses stand along a straight road, at 4, 5, 7, 8, 8, 13, 17 and 18 (in hundreds of metres). One shop is to be built on the road. Every day one person from each house walks to it.

<figure class="fig">
<svg viewBox="0 0 340 140" role="img" aria-label="Eight houses along a road and two places for a shop, at 8 and at 10" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14,80 L328,80"  stroke-width="2"/><path d="M77.4,78 v-8 l5,-5 l5,5 v8 Z" class="u" stroke-width="1.5"/><path d="M93,78 v-8 l5,-5 l5,5 v8 Z" class="u" stroke-width="1.5"/><path d="M124.2,78 v-8 l5,-5 l5,5 v8 Z" class="u" stroke-width="1.5"/><path d="M139.8,78 v-8 l5,-5 l5,5 v8 Z" class="u" stroke-width="1.5"/><path d="M139.8,63 v-8 l5,-5 l5,5 v8 Z" class="u" stroke-width="1.5"/><path d="M217.8,78 v-8 l5,-5 l5,5 v8 Z" class="u" stroke-width="1.5"/><path d="M280.2,78 v-8 l5,-5 l5,5 v8 Z" class="u" stroke-width="1.5"/><path d="M295.8,78 v-8 l5,-5 l5,5 v8 Z" class="u" stroke-width="1.5"/><path d="M144.8,82 l7,10.5 h-14 Z" fill="#E0B400" stroke="none"/><text x="144.8" y="108" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">shop here?</text><path d="M176,82 l7,10.5 h-14 Z" fill="currentColor" stroke="none"/><text x="186" y="108" font-size="12" text-anchor="start" fill="currentColor" stroke="none">or here?</text><text x="82.4" y="132" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="144.8" y="132" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="176" y="132" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="222.8" y="132" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">13</text><text x="300.8" y="132" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">18</text><path d="M20,118 L320,118"  stroke-width="1" stroke-opacity=".4"/></svg>
<figcaption>Houses on a road. Two places for the shop: 8 or 10?</figcaption>
</figure>

**Try on paper:** (1) Where must the shop stand so that the eight ways together are as short as possible? Prove it without any formula: push the shop a little and count. (2) The last house moves from 18 to 60. Where should the shop go now?

<details><summary>Our worked solution</summary>

**(1)** Put the shop somewhere and push it one step to the right. Every house on its left gets one step **more**, every house on its right one step **less**.

- Left of 8 there are more houses on the right (at most 3 on the left, at least 5 on the right). Pushing right helps.
- Right of 8 there are at least 5 houses on the left. Pushing right makes it worse.

So the best place is $\boxed{8}{,}$ the **median**. The ways add up to 4 + 3 + 1 + 0 + 0 + 5 + 9 + 10 = **32**. At the mean, 10, they add up to 36.

**(2)** Nothing changes: the last house is still on the right, whether at 18 or at 60. The best place is still 8. The mean would have moved to

$$\frac{80-18+60}8=15.25$$

where hardly anybody lives.

**What it shows.** The shortest sum of distances belongs to the median. If you minimise the sum of the **squares** instead, you get the mean: that rule hates long ways so much that it runs after the one far house.

</details>

## Famous problem: Three lists, the same two numbers

In 1973 the statistician Francis Anscombe published four small sets of data. Their averages, their scatter and more agreed almost perfectly. Then he drew them, and they looked completely different. Here is a small version of our own.

<figure class="fig">
<svg viewBox="0 0 340 222" role="img" aria-label="Three sets of eight dots, each with mean 10 and standard deviation 5" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M188,12 L188,196" stroke="#E0B400" stroke-width="1.6" stroke-dasharray="5 4"/><path d="M50,56 L326,56"  stroke-width="1.3" stroke-opacity=".7"/><path d="M50,122 L326,122"  stroke-width="1.3" stroke-opacity=".7"/><path d="M50,196 L326,196"  stroke-width="1.3" stroke-opacity=".7"/><path d="M56,196 L56,200"  stroke-width="1.5"/><text x="56" y="213" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M122,196 L122,200"  stroke-width="1.5"/><text x="122" y="213" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">5</text><path d="M188,196 L188,200"  stroke-width="1.5"/><text x="188" y="213" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M254,196 L254,200"  stroke-width="1.5"/><text x="254" y="213" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">15</text><path d="M320,196 L320,200"  stroke-width="1.5"/><text x="320" y="213" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">20</text><circle cx="108.8" cy="48" r="4.5" class="uf" stroke="none"/><circle cx="122" cy="48" r="4.5" class="uf" stroke="none"/><circle cx="148.4" cy="48" r="4.5" class="uf" stroke="none"/><circle cx="161.6" cy="48" r="4.5" class="uf" stroke="none"/><circle cx="161.6" cy="38" r="4.5" class="uf" stroke="none"/><circle cx="227.6" cy="48" r="4.5" class="uf" stroke="none"/><circle cx="280.4" cy="48" r="4.5" class="uf" stroke="none"/><circle cx="293.6" cy="48" r="4.5" class="uf" stroke="none"/><circle cx="122" cy="114" r="4.5" class="uf" stroke="none"/><circle cx="122" cy="104" r="4.5" class="uf" stroke="none"/><circle cx="122" cy="94" r="4.5" class="uf" stroke="none"/><circle cx="122" cy="84" r="4.5" class="uf" stroke="none"/><circle cx="254" cy="114" r="4.5" class="uf" stroke="none"/><circle cx="254" cy="104" r="4.5" class="uf" stroke="none"/><circle cx="254" cy="94" r="4.5" class="uf" stroke="none"/><circle cx="254" cy="84" r="4.5" class="uf" stroke="none"/><circle cx="56" cy="188" r="4.5" class="uf" stroke="none"/><circle cx="188" cy="188" r="4.5" class="uf" stroke="none"/><circle cx="188" cy="178" r="4.5" class="uf" stroke="none"/><circle cx="188" cy="168" r="4.5" class="uf" stroke="none"/><circle cx="188" cy="158" r="4.5" class="uf" stroke="none"/><circle cx="188" cy="148" r="4.5" class="uf" stroke="none"/><circle cx="188" cy="138" r="4.5" class="uf" stroke="none"/><circle cx="320" cy="188" r="4.5" class="uf" stroke="none"/><text x="24" y="52" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="24" y="118" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><text x="24" y="192" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">D</text></svg>
<figcaption>Three lists with the same mean and the same σ.</figcaption>
</figure>

**B:** 4, 5, 7, 8, 8, 13, 17, 18\
**C:** 5, 5, 5, 5, 15, 15, 15, 15\
**D:** 0, 10, 10, 10, 10, 10, 10, 20

**Try on paper:** (1) Show that all three have the mean 10 and σ = 5. (2) Which measure from this chapter can tell them apart? (3) Find a fourth list of eight numbers with the mean 10 and σ = 5.

<details><summary>Our worked solution</summary>

**(1)** The sums are 80 each time. The squares of the deviations:

- B: 36 + 25 + 9 + 4 + 4 + 9 + 49 + 64 = 200
- C: eight times 25 = 200
- D: 100 + 0 + … + 0 + 100 = 200

So always ${\sigma^2=\frac{200}8=25}$ and $\boxed{\sigma=5}.$

**(2)** The mean deviation: B has 36/8 = 4.5, C has 40/8 = 5, D has 20/8 = 2.5. The range as well: 14, 10, 20.

**(3)** You need eight deviations with the sum 0 and the squares 200. One way: 7, −7, 7, −7 give 196, and 1, −1, 1, −1 give 4. Together 200. So for example

$$\boxed{3,\ 3,\ 9,\ 9,\ 11,\ 11,\ 17,\ 17}$$

**What it shows.** Two numbers can never replace a whole list. Draw the dots first, then compute.

</details>

## Famous problem: How many can be far away?

In a bell curve about 95 % of the values lie within 2σ. But what about **any** list, however strange? In 1867 Pafnuty Chebyshev published a simple proof that there is a limit for every list in the world. Irénée-Jules Bienaymé had found it before him, in 1853.

<figure class="fig">
<svg viewBox="0 0 340 102" role="img" aria-label="Number line with the stretch of two standard deviations on both sides of the mean" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="60" y="24" width="220" height="48" rx="0" fill="#E0B400" fill-opacity="0.2" stroke="none"/><rect x="60" y="24" width="220" height="48" rx="0" stroke="#E0B400" stroke-width="1.4"/><path d="M20,72 L320,72"  stroke-width="1.5"/><path d="M60,72 L60,77"  stroke-width="1.5"/><text x="60" y="92" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−2σ</text><path d="M170,72 L170,77"  stroke-width="1.5"/><text x="170" y="92" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">mean</text><path d="M280,72 L280,77"  stroke-width="1.5"/><text x="280" y="92" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">+2σ</text><text x="170" y="52" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">at least ¾ of all values</text><text x="34" y="52" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">rest</text><text x="306" y="52" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">rest</text></svg>
<figcaption>Inside the gold stretch: three quarters or more, in every list.</figcaption>
</figure>

**Try on paper:** A list has n values. k of them are at least 2σ away from the mean. Show that k is at most a quarter of n. Then find a list in which it is **exactly** a quarter.

<details><summary>Our worked solution</summary>

Look at the sum of all squared deviations. It is ${n\sigma^2}.$

Each of the k far values has a deviation of at least 2σ, so its square is at least ${4\sigma^2}.$ The other squares are not negative. So

$$n\sigma^2\ge k\cdot4\sigma^2$$

If σ is not 0, divide by ${4\sigma^2}{:}$

$$\boxed{k\le\frac n4}$$

**Exactly a quarter:** list D from the last problem. Mean 10, σ = 5, and 0 and 20 lie exactly 2σ away: 2 values of 8.

**In general:** at most ${\dfrac1{m^2}}$ of the values are at least m standard deviations away from the mean. For m = 3 that is one ninth.

**What it shows.** σ is more than a number for a report. It **guarantees** something, for every list, without knowing its shape.

</details>
