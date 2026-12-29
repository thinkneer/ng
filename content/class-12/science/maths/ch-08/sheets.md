# Ch 8 · Application of Integrals — sheets

## Derivation sheet: The area of an ellipse

*About 11 lines · 7 minutes · one figure.*

**To prove:** the area enclosed by $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ is $\pi ab$.

<figure class="fig">
<svg viewBox="0 0 300 204" role="img" aria-label="The ellipse with semi-axes 6 and 4 inside the circle of radius 6. At the same x the strip is two thirds as tall" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M36,102L276,102" stroke-opacity="0.6"/><path d="M150,200L150,4" stroke-opacity="0.6"/><text x="274" y="118" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><circle cx="150" cy="102" r="90" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M150,42L151.9,42L153.8,42.1L155.6,42.1L157.5,42.2L159.4,42.3L161.2,42.5L163.1,42.6L165,42.8L166.9,43.1L168.8,43.3L170.6,43.6L172.5,43.9L174.4,44.2L176.2,44.6L178.1,45L180,45.4L181.9,45.9L183.8,46.4L185.6,46.9L187.5,47.5L189.4,48L191.2,48.7L193.1,49.3L195,50L196.9,50.8L198.8,51.6L200.6,52.4L202.5,53.3L204.4,54.2L206.2,55.2L208.1,56.2L210,57.3L211.9,58.4L213.8,59.6L215.6,60.9L217.5,62.3L219.4,63.8L221.2,65.3L223.1,67L225,68.8L226.9,70.8L228.8,73L230.6,75.3L232.5,78L234.4,81.1L236.2,84.9L238.1,89.8L240,102L240,102L150,102Z" class="uf" fill-opacity="0.16" stroke="none"/><rect x="191" y="24.1" width="8" height="26" stroke="#E0B400" stroke-width="1.2"/><rect x="191" y="50" width="8" height="52" fill="#E0B400" fill-opacity="0.85" stroke="none"/><ellipse cx="150" cy="102" rx="90" ry="60" class="u" stroke-width="2.4"/><text x="143" y="118" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="247" y="118" text-anchor="start" font-size="13" fill="currentColor" stroke="none">6</text><text x="143" y="37" text-anchor="end" font-size="13" fill="currentColor" stroke="none">4</text><text x="195" y="118" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">dx</text><text x="216" y="21" text-anchor="start" font-size="12" fill="currentColor" stroke="none">radius 6</text></svg>
<figcaption>Drawn for a = 6, b = 4. The dashed circle has radius a.</figcaption>
</figure>

1. In the first quadrant $y$ is positive, so
$$y=\frac ba\sqrt{a^2-x^2}$$
2. The ellipse is symmetric about both axes. So its area is 4 times the first-quadrant area:
$$A=4\int_0^a\frac ba\sqrt{a^2-x^2}\,dx$$
3. Integrate:
$$A=\frac{4b}{a}\left[\frac x2\sqrt{a^2-x^2}+\frac{a^2}{2}\sin^{-1}\frac xa\right]_0^a$$
4. At $x=a$ the first term is 0 and $\sin^{-1}1=\dfrac\pi2$. At $x=0$ both terms are 0:
$$A=\frac{4b}{a}\cdot\frac{a^2}{2}\cdot\frac\pi2$$
5. So
$$\boxed{A=\pi ab\ \text{sq. units}}$$

**Marks examiners look for:** the figure with a strip · $y$ with the $+$ root · "by symmetry" and the 4 · the integration · both limits.

**What to notice:** put $b=a$ and you have the circle. The factor $\dfrac ba$ came through the whole proof untouched, because it squashes every strip alike.

## Derivation sheet: The parabola and its latus rectum

*About 9 lines · 6 minutes · one figure.*

**To prove:** the parabola $y^2=4ax$ and its latus rectum enclose an area $\dfrac83a^2$, two thirds of the rectangle around it.

<figure class="fig">
<svg viewBox="0 0 300 204" role="img" aria-label="A parabola opening right, cut by its latus rectum x = a, inside its enclosing box" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24,102L290,102" stroke-opacity="0.6"/><path d="M50,196L50,10" stroke-opacity="0.6"/><path d="M50,102L52.2,90.5L54.5,85.7L56.8,82L59,78.9L61.2,76.2L63.5,73.7L65.8,71.4L68,69.3L70.2,67.4L72.5,65.5L74.8,63.7L77,62L79.2,60.4L81.5,58.8L83.8,57.3L86,55.8L88.2,54.4L90.5,53L92.8,51.7L95,50.4L97.2,49.1L99.5,47.8L101.8,46.6L104,45.4L106.2,44.3L108.5,43.1L110.8,42L113,40.9L115.2,39.8L117.5,38.8L119.8,37.7L122,36.7L124.2,35.7L126.5,34.7L128.8,33.7L131,32.7L133.2,31.8L135.5,30.8L137.8,29.9L140,29L142.2,28.1L144.5,27.2L146.8,26.3L149,25.4L151.2,24.5L153.5,23.7L155.8,22.8L158,22L158,182L155.8,181.2L153.5,180.3L151.2,179.5L149,178.6L146.8,177.7L144.5,176.8L142.2,175.9L140,175L137.8,174.1L135.5,173.2L133.2,172.2L131,171.3L128.8,170.3L126.5,169.3L124.2,168.3L122,167.3L119.8,166.3L117.5,165.2L115.2,164.2L113,163.1L110.8,162L108.5,160.9L106.2,159.7L104,158.6L101.8,157.4L99.5,156.2L97.2,154.9L95,153.6L92.8,152.3L90.5,151L88.2,149.6L86,148.2L83.8,146.7L81.5,145.2L79.2,143.6L77,142L74.8,140.3L72.5,138.5L70.2,136.6L68,134.7L65.8,132.6L63.5,130.3L61.2,127.8L59,125.1L56.8,122L54.5,118.3L52.2,113.5L50,102Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M50,22L158,22L158,182L50,182Z" stroke-opacity="0.7"/><rect x="110.8" y="40" width="8" height="62" fill="#E0B400" fill-opacity="0.85" stroke="none"/><path d="M186.7,192L171.9,187L158,182L144.9,177L132.7,172L121.3,167L110.8,162L101,157L92.2,152L84.2,147L77,142L70.7,137L65.2,132L60.5,127L56.8,122L53.8,117L51.7,112L50.4,107L50,102L50.4,97L51.7,92L53.8,87L56.8,82L60.5,77L65.2,72L70.7,67L77,62L84.2,57L92.2,52L101,47L110.8,42L121.3,37L132.7,32L144.9,27L158,22L171.9,17L186.7,12" class="u" stroke-width="2.4"/><circle cx="158" cy="102" r="4" fill="#E0B400" stroke="none"/><text x="166" y="118" text-anchor="start" font-size="13" fill="currentColor" stroke="none">(a, 0)</text><text x="166" y="36" text-anchor="start" font-size="13" fill="currentColor" stroke="none">(a, 2a)</text><text x="42" y="118" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="198.5" y="10" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y² = 4ax</text><path d="M158,22L158,182" stroke-width="2"/></svg>
<figcaption>The latus rectum is the line x = a through the focus.</figcaption>
</figure>

1. In the upper half
$$y=2\sqrt a\,\sqrt x,\quad 0\le x\le a$$
2. By symmetry about the $x$-axis:
$$A=2\int_0^a2\sqrt a\,\sqrt x\,dx$$
3. Integrate:
$$A=4\sqrt a\cdot\frac23\left[x^{3/2}\right]_0^a=\frac83\sqrt a\cdot a^{3/2}$$
4. So
$$\boxed{A=\frac83a^2\ \text{sq. units}}$$
5. At $x=a$, $y=\pm2a$. The rectangle is $a$ wide and $4a$ tall: area $4a^2$, and
$$\frac83a^2\div4a^2=\frac23$$

**Marks examiners look for:** the figure with $x=a$ · the factor 2 · the integration · the final value.

**What to notice:** the ratio does not contain $a$. All parabolas have one shape. Only the scale changes.

## Famous problem: How Archimedes filled the arch

About 250 BCE there was no integral. Archimedes wanted the exact area under a parabolic arch. He put in the largest triangle, then a triangle in each gap, then one in each new gap, and never stopped.

<figure class="fig">
<svg viewBox="0 0 300 190" role="img" aria-label="A parabolic arch filled by one large triangle and then two small ones" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,166L284,166" stroke-opacity="0.6"/><path d="M34,166L150,30L266,166Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M150,30L208,64L266,166Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M150,30L92,64L34,166Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M34,166L150,30L266,166" stroke-opacity="0.7"/><path d="M150,30L208,64L266,166" stroke-opacity="0.7"/><path d="M150,30L92,64L34,166" stroke-opacity="0.7"/><path d="M34,166L38.8,154.9L43.7,144.3L48.5,134.1L53.3,124.4L58.2,115.2L63,106.5L67.8,98.2L72.7,90.4L77.5,83.1L82.3,76.3L87.2,69.9L92,64L96.8,58.6L101.7,53.6L106.5,49.1L111.3,45.1L116.2,41.6L121,38.5L125.8,35.9L130.7,33.8L135.5,32.1L140.3,30.9L145.2,30.2L150,30L154.8,30.2L159.7,30.9L164.5,32.1L169.3,33.8L174.2,35.9L179,38.5L183.8,41.6L188.7,45.1L193.5,49.1L198.3,53.6L203.2,58.6L208,64L212.8,69.9L217.7,76.3L222.5,83.1L227.3,90.4L232.2,98.2L237,106.5L241.8,115.2L246.7,124.4L251.5,134.1L256.3,144.3L261.2,154.9L266,166" class="u" stroke-width="2.4"/><text x="34" y="184" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−2</text><text x="266" y="184" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><text x="160" y="28" text-anchor="start" font-size="13" fill="currentColor" stroke="none">4</text><text x="150" y="125.2" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">8</text><text x="256.1" y="74.2" text-anchor="start" font-size="13" fill="currentColor" stroke="none">1</text><text x="43.9" y="74.2" text-anchor="end" font-size="13" fill="currentColor" stroke="none">1</text></svg>
<figcaption>The arch y = 4 − x². First one triangle of area 8, then two of area 1.</figcaption>
</figure>

**Try it on paper.** The arch is $y=4-x^2$ above the $x$-axis. (a) Find the area of the triangle with corners $(-2,0)$, $(0,4)$, $(2,0)$. (b) In the right-hand gap the new corner is on the curve at $x=1$. Find the area of that triangle, and of the two together. (c) Each round adds one quarter of the round before. Add up all the rounds. (d) Check with an integral.

<details><summary>Our worked solution</summary>

**(a)** $\dfrac12\times4\times4=8$.

**(b)** The corners are $(0,4)$, $(1,3)$, $(2,0)$. Under the two short sides: $\dfrac{4+3}{2}+\dfrac{3+0}{2}=5$. Under the long side: $\dfrac12\times2\times4=4$. The triangle has area $5-4=1$. Two of them: 2, one quarter of 8.

**(c)** The rounds are $8,\ 2,\ \dfrac12,\ \dfrac18,\ \dots$, a geometric series with ratio $\dfrac14$:

$$8\left(1+\frac14+\frac1{16}+\cdots\right)=\frac{8}{1-\frac14}=\boxed{\frac{32}{3}}$$

**(d)** 

$$\int_{-2}^2(4-x^2)\,dx=2\left[4x-\frac{x^3}{3}\right]_0^2=\frac{32}{3}$$

The same. After three rounds he already had 10.5 out of 10.667.

Archimedes did not write an endless sum. He proved that the area could be neither more nor less than $\dfrac43$ of the first triangle, and so it had to be equal.

**The idea:** fill a curved shape with pieces you can measure, and show that what is left over goes to nothing. A strip is only one kind of piece.

</details>

## Famous problem: The moon that equals a triangle

A curved shape usually brings $\pi$ into the answer. About 440 BCE Hippocrates of Chios (not the physician of the oath) found a moon with two curved edges whose area is *exactly* that of a triangle.

<figure class="fig">
<svg viewBox="0 0 300 200" role="img" aria-label="A quarter circle, the triangle inside it and the lune outside it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M180,176A77.8,77.8 0 0 0 70,66A110,110 0 0 1 180,176Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M70,176L180,176L70,66Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M180,176A77.8,77.8 0 0 0 70,66" class="u" stroke-width="2.4"/><path d="M70,66A110,110 0 0 1 180,176" class="u" stroke-width="2.4"/><path d="M70,176L180,176"/><path d="M70,176L70,66"/><path d="M70,66L180,176"/><text x="62" y="182" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="188" y="182" text-anchor="start" font-size="13" fill="currentColor" stroke="none">A</text><text x="62" y="70" text-anchor="end" font-size="13" fill="currentColor" stroke="none">B</text><text x="62" y="125" text-anchor="end" font-size="13" fill="currentColor" stroke="none">a</text><text x="125" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a</text><text x="212" y="60" text-anchor="start" font-size="13" fill="currentColor" stroke="none">the lune</text><text x="100" y="146" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">triangle</text></svg>
<figcaption>Inner edge: an arc of the circle with centre O. Outer edge: a semicircle on AB.</figcaption>
</figure>

$OA=OB=a$, with a right angle at O. The inner arc is a quarter of the circle about O. The outer arc is a semicircle with diameter AB.

**Try it on paper.** (a) Find the area between the chord AB and the inner arc, by integration. (b) Find the area of the semicircle on AB. (c) Subtract, and name what you see.

<details><summary>Our worked solution</summary>

**(a)** The quarter disc is $\displaystyle\int_0^a\sqrt{a^2-x^2}\,dx=\dfrac{\pi a^2}{4}$. Under the chord $y=a-x$ lies $\displaystyle\int_0^a(a-x)\,dx=\dfrac{a^2}{2}$. So the segment has area

$$\frac{\pi a^2}{4}-\frac{a^2}{2}$$

**(b)** $AB=a\sqrt2$, so the semicircle has radius $\dfrac{a}{\sqrt2}$ and area

$$\frac12\pi\cdot\frac{a^2}{2}=\frac{\pi a^2}{4}$$

It is equal to the quarter disc.

**(c)** The moon is the semicircle without the segment:

$$\frac{\pi a^2}{4}-\left(\frac{\pi a^2}{4}-\frac{a^2}{2}\right)=\boxed{\frac{a^2}{2}}$$

That is the area of triangle OAB. The $\pi$ has gone.

This gave people hope that a whole circle could be turned into a square with ruler and compasses. The hope lasted more than 2,000 years. In 1882 Ferdinand Lindemann proved that $\pi$ is not the root of any equation with whole-number coefficients, and so it cannot be done.

**The idea:** before you put in decimals, keep $\pi$ as a letter. Sometimes it leaves.

</details>
