# Ch 10 · Conic Sections — sheets

## Derivation sheet: The equation of the ellipse

*About 14 lines · 9 minutes.*

**To prove:** if the distances of P from ${F_1(-c,0)}$ and ${F_2(c,0)}$ add up to 2a, then ${\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1}$ with ${b^2=a^2-c^2}.$

<figure class="fig">
<svg viewBox="0 0 330.6 268.6" role="img" aria-label="An ellipse drawn with two pins and a string; the two golden parts of the string add up to 10" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="165.3" cy="138.3" rx="135" ry="108" class="u" stroke-width="2.8"/><path d="M84.3,138.3 L219.3,39.3 L246.3,138.3" stroke="#E0B400" stroke-width="3.2"/><circle cx="84.3" cy="138.3" r="5" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="246.3" cy="138.3" r="5" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="219.3" cy="39.3" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="84.3" y="157.3" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">F₁</text><text x="246.3" y="157.3" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">F₂</text><text x="225.3" y="30.3" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P</text></svg>
<figcaption>The two golden parts of the string are together 2a long.</figcaption>
</figure>

1. The rule for ${P(x,y)}{:}$
$$\begin{aligned}&\sqrt{(x+c)^2+y^2}\\&+\sqrt{(x-c)^2+y^2}=2a\end{aligned}$$
2. Call the second root R. Leave the first root alone and square:
$$(x+c)^2+y^2=4a^2-4aR+R^2$$
3. Since ${R^2=(x-c)^2+y^2}{,}$ nearly everything cancels:
$$4cx=4a^2-4aR$$
4. So R has no root any more:
$$R=a-\frac cax$$
5. Square again:
$$(x-c)^2+y^2=a^2-2cx+\frac{c^2}{a^2}x^2$$
6. The terms with ${2cx}$ cancel. Sort:
$$\frac{a^2-c^2}{a^2}\,x^2+y^2=a^2-c^2$$
7. Divide by ${a^2-c^2=b^2}{:}$
$$\boxed{\frac{x^2}{a^2}+\frac{y^2}{b^2}=1}$$

**The way back:** for a point of this curve the two roots are ${a+\dfrac cax}$ and ${a-\dfrac cax}.$ Both are positive because ${|x|\le a}$ and ${c<a}{,}$ and they add up to 2a.

**Marks examiners look for:** the sketch · the rule with both roots · one root alone before squaring · ${b^2=a^2-c^2}$ named · the final form.

**For the hyperbola** start with a minus in step 1. The same steps give ${R=\dfrac cax-a}$ and, with ${b^2=c^2-a^2}{,}$ the minus between the squares.

## Derivation sheet: Why a dish sends every ray to the focus

*About 10 lines · 7 minutes · for those who ask why.*

**To prove:** a ray parallel to the axis of ${y^2=4ax}$ is thrown to ${F(a,0)}$ from every point of the mirror.

<figure class="fig">
<svg viewBox="0 0 336 244.2" role="img" aria-label="The tangent at P meets the axis at T; triangle FTP has two equal sides" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,151.8 L330,151.8" stroke-width="1.4" stroke-opacity="0.7"/><path d="M324.9,148.7 L330,151.8 L324.9,154.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M130.2,238.2 L130.2,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M127.1,11.1 L130.2,6 L133.3,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="328" y="144.8" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="123.2" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M195.1,235.5 L189.5,231.8 L184.2,228.2 L179.1,224.5 L174.3,220.8 L169.8,217.2 L165.4,213.5 L161.4,209.8 L157.6,206.2 L154,202.5 L150.7,198.8 L147.6,195.2 L144.8,191.5 L142.2,187.8 L139.9,184.2 L137.8,180.5 L136,176.8 L134.4,173.2 L133.1,169.5 L132,165.8 L131.2,162.2 L130.6,158.5 L130.3,154.8 L130.2,151.1 L130.4,147.5 L130.8,143.8 L131.5,140.1 L132.4,136.5 L133.5,132.8 L135,129.1 L136.6,125.5 L138.5,121.8 L140.7,118.1 L143.1,114.5 L145.8,110.8 L148.7,107.1 L151.8,103.5 L155.2,99.8 L158.9,96.1 L162.8,92.5 L167,88.8 L171.4,85.1 L176,81.5 L180.9,77.8 L186.1,74.1 L191.5,70.5 L197.1,66.8 L203,63.1 L209.2,59.5 L215.5,55.8 L222.2,52.1 L229.1,48.5 L236.2,44.8 L243.6,41.1 L251.3,37.5 L259.2,33.8 L267.3,30.1 L275.7,26.5 L284.3,22.8 L293.2,19.1 L302.3,15.4" class="u" stroke-width="2.8"/><path d="M11.4,157.2 L308.4,8.7" stroke-width="1.6" stroke-dasharray="6 4"/><path d="M327.3,43.8 L240.9,43.8" stroke="#E0B400" stroke-width="3"/><path d="M246,46.9 L240.9,43.8 L246,40.7" stroke="#E0B400" stroke-width="3"/><path d="M238.2,43.8 L157.2,151.8" stroke="#E0B400" stroke-width="3"/><path d="M22.2,151.8 L157.2,151.8" stroke-width="3"/><circle cx="238.2" cy="43.8" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="157.2" cy="151.8" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="22.2" cy="151.8" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="238.2" y="31.8" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">P</text><text x="163.2" y="168.8" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F</text><text x="22.2" y="169.8" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">T</text><text x="89.7" y="168.8" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1 + x₁</text><text x="211.8" y="112.5" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">1 + x₁</text></svg>
<figcaption>The dashed line touches the curve at P. The angles at T and at P are the same.</figcaption>
</figure>

1. Let ${P(x_1,y_1)}$ be a point of the curve, not O, and ${T(-x_1,0)}.$
2. The line TP has the slope ${\dfrac{y_1}{2x_1}}.$ Put it into the curve, with ${x=\dfrac{y^2}{4a}}{:}$
$$y^2-2y_1y+y_1^2=0$$
3. So ${(y-y_1)^2=0}{:}$ only P is common. The line TP **touches** the curve. It is the mirror at P.
4. From T to F: ${FT=a+x_1}.$
5. From P to F, by the rule of the parabola: ${FP=a+x_1}.$
6. Two equal sides, so the angles at T and P are equal:
$$\angle FTP=\angle FPT$$
7. The ray is parallel to the axis, so it makes the **same angle** with TP as the axis does at T.
8. Ray and FP make equal angles with the mirror. That is the law of reflection:
$$\boxed{\text{the ray goes to }F}$$

**Marks examiners look for:** the touching line shown by a double root · both lengths ${a+x_1}$ · the two equal angles · the closing sentence.

## Famous problem: Twice the cube

An old story: a city in distress asks an oracle for help. The answer: double the cube-shaped altar. Twice the side? That makes eight times the volume. Which side gives exactly **twice** the volume? Ruler and compass cannot do it. About 350 BCE Menaechmus did it with two parabolas.

<figure class="fig">
<svg viewBox="0 0 285.6 278.4" role="img" aria-label="The parabolas x squared equals y and y squared equals 2x meet in P; its distance from the y-axis is the cube root of 2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,200.4 L279.6,200.4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M274.5,197.3 L279.6,200.4 L274.5,203.5" stroke-width="1.4" stroke-opacity="0.7"/><path d="M92.4,272.4 L92.4,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M89.3,11.1 L92.4,6 L95.5,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="277.6" y="193.4" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="85.4" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M24,135.4 L28.6,143.9 L33.3,151.8 L37.9,159.1 L42.5,165.8 L47.1,171.9 L51.8,177.5 L56.4,182.4 L61,186.7 L65.6,190.4 L70.3,193.6 L74.9,196.1 L79.5,198.1 L84.1,199.5 L88.8,200.2 L93.4,200.4 L98,200 L102.6,198.9 L107.3,197.3 L111.9,195.1 L116.5,192.3 L121.1,188.9 L125.8,184.9 L130.4,180.3 L135,175.2 L139.7,169.4 L144.3,163 L148.9,156.1 L153.5,148.5 L158.2,140.4 L162.8,131.6 L167.4,122.3 L172,112.3 L176.7,101.8 L181.3,90.7 L185.9,79 L190.5,66.6 L195.2,53.7 L199.8,40.2 L204.4,26.1 L209,11.4" class="u" stroke-width="2.8"/><path d="M124.9,268.8 L119.7,263.1 L115,257.5 L110.7,251.8 L106.9,246.1 L103.5,240.5 L100.6,234.8 L98.1,229.1 L96.1,223.4 L94.5,217.8 L93.4,212.1 L92.7,206.4 L92.4,200.8 L92.6,195.1 L93.2,189.4 L94.3,183.8 L95.9,178.1 L97.8,172.4 L100.3,166.7 L103.1,161.1 L106.5,155.4 L110.2,149.7 L114.4,144.1 L119.1,138.4 L124.2,132.7 L129.8,127 L135.8,121.4 L142.2,115.7 L149.1,110 L156.4,104.4 L164.2,98.7 L172.5,93 L181.1,87.4 L190.3,81.7 L199.8,76 L209.9,70.3 L220.3,64.7 L231.2,59 L242.6,53.3 L254.4,47.7 L266.6,42" class="u" stroke-width="2.8"/><path d="M92.4,200.4 L183.1,200.4" stroke="#E0B400" stroke-width="3.6"/><path d="M183.1,200.4 L183.1,86.1" stroke-width="1.5" stroke-dasharray="4 4"/><circle cx="183.1" cy="86.1" r="5" fill="currentColor" stroke="none" stroke-width="1"/><text x="172.1" y="82.1" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">P</text><text x="165.1" y="219.4" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x = ?</text><text x="25.6" y="114.1" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">x² = y</text><text x="270.6" y="76" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">y² = 2x</text></svg>
<figcaption>Two parabolas, one meeting point besides O.</figcaption>
</figure>

**Try on paper:** draw ${y=x^2}$ and ${y^2=2x}$ on squared paper and read x at the meeting point. Then find it by calculation.

<details><summary>Our worked solution</summary>

At P both equations hold. Put ${y=x^2}$ into the second:

$$x^4=2x$$

O is not wanted, so divide by x:

$$\boxed{x^3=2,\quad x=\sqrt[3]2\approx1.26}$$

An altar with the side 1.26 in place of 1 has exactly twice the volume.

**Why this is beautiful.** ${\sqrt[3]2}$ cannot be built with lines and circles alone; that was proved only in 1837. With one parabola more it is a single crossing. Conics were probably found while people hunted for this very number.

</details>

## Famous problem: Two balls in a cone

The cut of a cone and the curve of the gardener's string: why are they the same? In 1822 the Belgian mathematician Dandelin put two balls into the cone.

<figure class="fig">
<svg viewBox="0 0 360 415" role="img" aria-label="Side view of a cone with two balls touching it and the cutting plane at F1 and F2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3.2,407.2 L180,10 L356.8,407.2" stroke-width="2"/><ellipse cx="180" cy="95.5" rx="34.8" ry="34.8" class="uf" fill-opacity="0.18" stroke="none"/><ellipse cx="180" cy="95.5" rx="34.8" ry="34.8" stroke-width="1.6"/><ellipse cx="180" cy="292.3" rx="114.8" ry="114.8" class="uf" fill-opacity="0.18" stroke="none"/><ellipse cx="180" cy="292.3" rx="114.8" ry="114.8" stroke-width="1.6"/><path d="M137.7,105 L274.4,221.9" class="u" stroke-width="3.4"/><ellipse cx="180" cy="81.3" rx="31.8" ry="6.4" stroke-width="1.3" stroke-dasharray="4 3"/><ellipse cx="180" cy="245.6" rx="104.9" ry="21" stroke-width="1.3" stroke-dasharray="4 3"/><path d="M211.8,81.3 L284.9,245.6" stroke="#E0B400" stroke-width="3.6"/><circle cx="157.4" cy="121.9" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="254.7" cy="205.1" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="274.4" cy="221.9" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="153.4" y="138.9" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">F₁</text><text x="249.7" y="222.1" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">F₂</text><text x="282.4" y="223.9" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P</text><text x="219.8" y="83.3" font-size="12" text-anchor="start" fill="currentColor" stroke="none">ring 1</text><text x="292.9" y="249.6" font-size="12" text-anchor="start" fill="currentColor" stroke="none">ring 2</text></svg>
<figcaption>From the side: the small ball lies above the plane, the large one below. Each touches the cone in a ring and the plane in one point.</figcaption>
</figure>

**Try on paper:** from a point outside a ball all tangents to it are equally long. Use this at P, twice.

<details><summary>Our worked solution</summary>

Call the points where the balls touch the plane ${F_1}$ and ${F_2}.$ Take any point P on the edge of the cut, and the straight line on the cone through P.

This line touches the small ball on ring 1. ${PF_1}$ touches it too. So

$$PF_1=P\text{ to ring 1}$$

The same with the large ball:

$$PF_2=P\text{ to ring 2}$$

P lies between the rings. Add:

$$\boxed{PF_1+PF_2=\text{ring 1 to ring 2}}$$

This length, gold in the drawing, is the same on **every** line of the cone. So the sum is constant: the cut is an ellipse, and its foci are the points where the balls touch.

</details>

## Famous problem: The comet's timetable

Halley's comet runs on an ellipse with the Sun at one focus. Half its major axis is ${a=17.8}$ times the distance from the Earth to the Sun (1 au), and ${e=0.967}.$

<figure class="fig">
<svg viewBox="0 0 340 112" role="img" aria-label="The long thin ellipse of Halley's comet with the Sun near one end" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="170" cy="56" rx="150" ry="38.2" class="u" stroke-width="2.6"/><circle cx="25" cy="56" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><ellipse cx="25" cy="56" rx="8.4" ry="8.4" stroke-width="1.2"/><path d="M273.7,98.7 L275,90.2 L276,81.7 L276.8,73.1 L277.2,64.6 L277.3,56 L277.2,47.4 L276.8,38.9 L276,30.3 L275,21.8 L273.7,13.3" stroke-width="1.4" stroke-dasharray="4 4"/><text x="39" y="60" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">Sun</text><text x="271.3" y="52" font-size="12" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">Neptune’s path</text></svg>
<figcaption>To scale. The small circle on the left is the path of the Earth.</figcaption>
</figure>

**Try on paper:** how near does it come to the Sun, and how far away does it go? How wide is its path? When does it come back? (For the time use Kepler's law ${T^2=a^3}{,}$ T in years, a in au.)

<details><summary>Our worked solution</summary>

${c=ea=0.967\times17.8\approx17.2}$ au

Nearest: ${a-c\approx0.6}$ au, inside the path of Venus. Farthest: ${a+c\approx35}$ au, beyond Neptune.

$$b=\sqrt{a^2-c^2}\approx4.5\text{ au}$$

So the path is 35.6 au long but only 9 au wide.

$$T=\sqrt{17.8^3}\approx75$$

$$\boxed{T\approx75\text{ years}}$$

Last time near the Sun in 1986, so the next time is about **2061**. The planets pull it a little early or late.

**What it shows.** Two numbers, a and e, hold the whole path. Halley saw that the comets of 1531, 1607 and 1682 had the same ones, and foretold the return.

</details>
