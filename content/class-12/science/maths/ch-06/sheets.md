# Ch 6 · Application of Derivatives — sheets

## Derivation sheet: The largest cone in a sphere

*About 13 lines · 9 minutes · one figure and one variable.*

**To prove:** the cone of greatest volume inside a sphere of radius $R$ has height $\dfrac{4R}{3}$, and it fills $\dfrac{8}{27}$ of the sphere.

<figure class="fig">
<svg viewBox="0 0 300 206" role="img" aria-label="A cone inside a sphere. The base is a distance x below the centre" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="140" cy="100" r="84" stroke-opacity="0.6"/><path d="M140,16L60.8,128" class="u" stroke-width="2.4"/><path d="M140,16L219.2,128" class="u" stroke-width="2.4"/><path d="M60.8,128A79.2,13 0 0 0 219.2,128" class="u" stroke-width="2.4"/><path d="M60.8,128A79.2,13 0 0 1 219.2,128" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M140,100L140,128L219.2,128Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M140,16L140,128" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M140,100L219.2,128" stroke="#E0B400" stroke-width="3"/><path d="M140,128L219.2,128"/><circle cx="140" cy="100" r="3.2" fill="currentColor" stroke="none"/><text x="133" y="118" text-anchor="end" font-size="13" fill="currentColor" stroke="none">x</text><text x="133" y="68" text-anchor="end" font-size="13" fill="currentColor" stroke="none">R</text><text x="176" y="157" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">r</text><text x="176" y="104" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">R</text><text x="131" y="102" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text></svg>
<figcaption>The gold triangle ties r to x: r² + x² = R².</figcaption>
</figure>

1. Let the base be at a distance $x$ below the centre O, and let its radius be $r$. The height of the cone is $R+x$.
2. In the gold triangle, $r^2=R^2-x^2$.
3. So the volume depends on $x$ alone:
$$V=\frac\pi3(R^2-x^2)(R+x)$$
4. Differentiate as a product and take out $(R+x)$:
$$\begin{aligned}\frac{dV}{dx}&=\frac\pi3\left[-2x(R+x)+(R^2-x^2)\right]\\&=\frac\pi3(R+x)(R-3x)\end{aligned}$$
5. $\dfrac{dV}{dx}=0$ gives $x=\dfrac R3$, since $R+x\ne0$.
6. Test: $\dfrac{d^2V}{dx^2}=-\dfrac{2\pi}{3}(R+3x)<0$, so $V$ is maximum.
7. The height is
$$\boxed{R+\frac R3=\frac{4R}{3}}$$
8. The volume is
$$\begin{aligned}V&=\frac\pi3\cdot\frac{8R^2}{9}\cdot\frac{4R}{3}=\frac{32\pi R^3}{81}\\&=\boxed{\frac{8}{27}\cdot\frac43\pi R^3}\end{aligned}$$

**Marks examiners look for:** the figure with $x$ and $r$ · $V$ in one variable · the factorised derivative · the test · both results.

**What to notice:** you could also put the base *above* the centre ($x$ negative). The same formula then covers it, and it always gives less.

## Famous problem: The ladder that breaks the speed of light

A ladder 5 m long leans on a wall. You pull its foot away at a calm, steady 1 m/s. The method of this chapter gives the speed of its top. Follow the formula to the end and something impossible happens.

<figure class="fig">
<svg viewBox="0 0 320 198" role="img" aria-label="Speed of the top of the ladder against the distance of its foot from the wall: it shoots up near 5 metres" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M36,154L312,154" stroke-opacity="0.6"/><path d="M44,162L44,10" stroke-opacity="0.6"/><path d="M294,154L294,12" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M44,154L45.8,153.9L47.5,153.8L49.3,153.7L51.1,153.6L52.9,153.5L54.6,153.4L56.4,153.3L58.2,153.2L60,153.1L61.7,153L63.5,152.9L65.3,152.8L67.1,152.7L68.8,152.6L70.6,152.5L72.4,152.4L74.1,152.3L75.9,152.2L77.7,152.1L79.5,152L81.2,151.9L83,151.8L84.8,151.7L86.6,151.6L88.3,151.5L90.1,151.4L91.9,151.3L93.6,151.2L95.4,151.1L97.2,151L99,150.8L100.7,150.7L102.5,150.6L104.3,150.5L106.1,150.4L107.8,150.3L109.6,150.2L111.4,150.1L113.2,150L114.9,149.9L116.7,149.7L118.5,149.6L120.2,149.5L122,149.4L123.8,149.3L125.6,149.2L127.3,149L129.1,148.9L130.9,148.8L132.7,148.7L134.4,148.6L136.2,148.4L138,148.3L139.8,148.2L141.5,148.1L143.3,147.9L145.1,147.8L146.8,147.7L148.6,147.5L150.4,147.4L152.2,147.3L153.9,147.1L155.7,147L157.5,146.9L159.3,146.7L161,146.6L162.8,146.4L164.6,146.3L166.4,146.1L168.1,146L169.9,145.8L171.7,145.7L173.4,145.5L175.2,145.4L177,145.2L178.8,145L180.5,144.9L182.3,144.7L184.1,144.5L185.9,144.4L187.6,144.2L189.4,144L191.2,143.8L193,143.6L194.7,143.4L196.5,143.2L198.3,143L200,142.8L201.8,142.6L203.6,142.4L205.4,142.2L207.1,141.9L208.9,141.7L210.7,141.5L212.5,141.2L214.2,141L216,140.7L217.8,140.5L219.5,140.2L221.3,139.9L223.1,139.6L224.9,139.3L226.6,139L228.4,138.7L230.2,138.4L232,138L233.7,137.7L235.5,137.3L237.3,136.9L239.1,136.5L240.8,136.1L242.6,135.7L244.4,135.2L246.1,134.8L247.9,134.3L249.7,133.7L251.5,133.2L253.2,132.6L255,132L256.8,131.3L258.6,130.6L260.3,129.8L262.1,129L263.9,128.1L265.7,127.2L267.4,126.1L269.2,125L271,123.7L272.7,122.3L274.5,120.6L276.3,118.8L278.1,116.7L279.8,114.2L281.6,111.2L283.4,107.5L285.2,102.8L286.9,96.4L288.7,87.1L290.5,71.5L292.2,36.3L292.8,14.5" class="u" stroke-width="2.4"/><text x="94" y="171" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="144" y="171" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><text x="194" y="171" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3</text><text x="244" y="171" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4</text><text x="294" y="171" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">5</text><text x="170" y="187" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">foot from the wall (m)</text><text x="52" y="20" text-anchor="start" font-size="13" fill="currentColor" stroke="none">speed of the top</text><circle cx="194" cy="143.5" r="4.5" fill="#E0B400" stroke="none"/><circle cx="244" cy="135.3" r="4.5" fill="#E0B400" stroke="none"/></svg>
<figcaption>Gold: the foot at 3 m and at 4 m. Then the curve runs away.</figcaption>
</figure>

**Try it on paper.** (a) Find the speed of the top when the foot is $x$ metres from the wall. Work it out for $x=3$ and $x=4$. (b) Where is the top exactly as fast as the foot? (c) How high is the top when the formula says 100 m/s? (d) What does the formula say as $x\to5$? What has gone wrong?

<details><summary>Our worked solution</summary>

**(a)** $x^2+y^2=25$, so $x\dfrac{dx}{dt}+y\dfrac{dy}{dt}=0$. With $\dfrac{dx}{dt}=1$ the top comes down at

$$\frac xy=\frac{x}{\sqrt{25-x^2}}$$

At $x=3$: $\dfrac34=0.75$ m/s. At $x=4$: $\dfrac43\approx1.33$ m/s.

**(b)** $\dfrac xy=1$ means $x=y$, a slope of 45°. Then $2x^2=25$ and $x\approx3.54$ m.

**(c)** $\dfrac xy=100$ means $y=\dfrac{x}{100}$. By then $x$ is almost 5, so $y\approx0.05$ m: the last 5 cm.

**(d)** As $x\to5$, $y\to0$ and

$$\boxed{\frac xy\to\infty}$$

A little above the ground the top would pass the speed of light. The differentiation is correct. The *assumption* is wrong: we wrote $x^2+y^2=25$, which says that the top stays on the wall all the way down. A real wall can push the ladder but cannot pull it. For a uniform ladder without friction, mechanics shows that the top leaves the wall when it is about 1.2 m above the ground. After that the relation, and every rate taken from it, is no longer true.

**The idea:** a derivative is only as good as the equation you differentiate. When an answer runs away to infinity, look again at the first line.

</details>

## Famous problem: Where should an artery branch?

A wide blood vessel runs straight on. A narrower branch must leave it to feed a point C at one side. Leave early, at a small angle, and the blood travels a long way in the narrow branch, where flow is hard. Leave late, at a right angle, and it stays longer in the wide one. In 1926 Cecil Murray asked at what angle the branch should leave so that the heart works least.

<figure class="fig">
<svg viewBox="0 0 320 176" role="img" aria-label="A wide vessel running straight, with a narrower branch leaving it at an angle to reach a point C" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,140L300,140" class="u" stroke-width="13" stroke-opacity="0.35"/><path d="M150,140L222,36" class="u" stroke-width="8" stroke-opacity="0.35"/><path d="M222,36L222,134" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="150" cy="140" r="4" fill="currentColor" stroke="none"/><circle cx="222" cy="36" r="5" fill="#E0B400" stroke="none"/><circle cx="20" cy="140" r="4" fill="currentColor" stroke="none"/><path d="M182,133A32,32 0 0 0 168.3,113.6" stroke="#E0B400" stroke-width="3"/><text x="192" y="118" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">θ</text><text x="20" y="166" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A</text><text x="150" y="166" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">B</text><text x="236" y="34" text-anchor="start" font-size="13" fill="currentColor" stroke="none">C</text><text x="232" y="94" text-anchor="start" font-size="13" fill="currentColor" stroke="none">h</text><text x="74" y="124" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">radius a</text><text x="164" y="72" text-anchor="end" font-size="13" fill="currentColor" stroke="none">radius b</text></svg>
<figcaption>The branch leaves at B, at an angle θ, and reaches C.</figcaption>
</figure>

For smooth flow the resistance of a vessel of length $L$ and radius $r$ is $\dfrac{kL}{r^4}$, where $k$ is a constant. The fourth power is why a slightly narrowed artery is so serious.

**Try it on paper.** Let the vessel have radius $a$, the branch radius $b<a$, and let C be at a distance $h$ from the vessel. (a) Write the resistance along A → B → C in terms of $\theta$. (b) Find $\cos\theta$ for the least resistance. (c) Find $\theta$ when $b=0.8a$ and when $b=0.5a$.

<details><summary>Our worked solution</summary>

**(a)** Let A be a horizontal distance $d$ from C. Then

$BC=\dfrac{h}{\sin\theta}$ and $AB=d-\dfrac{h\cos\theta}{\sin\theta}$

$$\rho=k\left[\frac{d-h\cot\theta}{a^4}+\frac{h\operatorname{cosec}\theta}{b^4}\right]$$

**(b)** Differentiate with respect to $\theta$:

$$\begin{aligned}\frac{d\rho}{d\theta}&=kh\left[\frac{\operatorname{cosec}^2\theta}{a^4}-\frac{\operatorname{cosec}\theta\cot\theta}{b^4}\right]\\&=\frac{kh}{\sin^2\theta}\left[\frac{1}{a^4}-\frac{\cos\theta}{b^4}\right]\end{aligned}$$

It is zero when

$$\boxed{\cos\theta=\frac{b^4}{a^4}}$$

For a smaller angle the bracket is negative, for a larger one positive: $-$ to $+$, so the resistance is least.

**(c)** $b=0.8a$: $\cos\theta=0.4096$, $\theta\approx66°$.

$b=0.5a$: $\cos\theta=0.0625$, $\theta\approx86°$.

**The idea:** neither $h$ nor $d$ is in the answer. Only the two radii matter: a thin side branch should leave at almost a right angle, a thick one at a gentler slope. This is a simple model. Real vessels must also grow round organs and bones, so their angles follow it only roughly.

</details>
