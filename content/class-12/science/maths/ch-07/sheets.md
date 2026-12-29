# Ch 7 · Integrals — sheets

## Derivation sheet: The integral of a root

*About 11 lines · 7 minutes · by parts, with 1 as the second function.*

**To prove:** $\displaystyle\int\sqrt{x^2+a^2}\,dx=\dfrac x2\sqrt{x^2+a^2}+\dfrac{a^2}{2}\log\left|x+\sqrt{x^2+a^2}\right|+C$

1. Let $I=\displaystyle\int\sqrt{x^2+a^2}\cdot1\,dx$. Take the root as the first function and 1 as the second.
2. By parts:
$$I=x\sqrt{x^2+a^2}-\int\frac{x^2}{\sqrt{x^2+a^2}}\,dx$$
3. The key step: write $x^2=(x^2+a^2)-a^2$ on top.
$$\begin{aligned}I&=x\sqrt{x^2+a^2}-\int\sqrt{x^2+a^2}\,dx\\&\quad+a^2\int\frac{dx}{\sqrt{x^2+a^2}}\end{aligned}$$
4. The middle integral is $I$ again. Bring it to the left:
$$\begin{aligned}2I&=x\sqrt{x^2+a^2}\\&\quad+a^2\log\left|x+\sqrt{x^2+a^2}\right|\end{aligned}$$
5. Divide by 2 and add the constant:
$$\boxed{\begin{aligned}I&=\frac x2\sqrt{x^2+a^2}\\&\quad+\frac{a^2}{2}\log\left|x+\sqrt{x^2+a^2}\right|+C\end{aligned}}$$

**Marks examiners look for:** 1 as the second function · adding and subtracting $a^2$ · recognising $I$ · the standard integral.

**What to notice:** change $+a^2$ to $-a^2$ and only the sign before the log changes. For $\sqrt{a^2-x^2}$ the log becomes $\sin^{-1}\dfrac xa$.

## Derivation sheet: The log of sin x

*About 14 lines · 9 minutes · the mirror property, used twice.*

**To prove:** $\displaystyle\int_0^{\pi/2}\log\sin x\,dx=-\dfrac\pi2\log2$

<figure class="fig">
<svg viewBox="0 0 324 156" role="img" aria-label="Graph of log sin x below the axis, symmetric about pi by 2" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M28,26L316,26" stroke-opacity="0.6"/><path d="M40,150L40,10" stroke-opacity="0.6"/><path d="M42.4,26L42.4,144.7L44,128L45.5,116.9L47.1,108.6L48.6,101.9L50.1,96.3L51.7,91.5L53.2,87.4L54.8,83.7L56.3,80.3L57.8,77.3L59.4,74.5L60.9,72L62.5,69.6L64,67.4L65.5,65.4L67.1,63.5L68.6,61.7L70.2,60L71.7,58.4L73.2,56.8L74.8,55.4L76.3,54L77.9,52.7L79.4,51.5L80.9,50.3L82.5,49.1L84,48L85.6,47L87.1,46L88.6,45L90.2,44.1L91.7,43.2L93.3,42.4L94.8,41.6L96.4,40.8L97.9,40L99.4,39.3L101,38.6L102.5,37.9L104.1,37.3L105.6,36.6L107.1,36.1L108.7,35.5L110.2,34.9L111.8,34.4L113.3,33.9L114.8,33.4L116.4,32.9L117.9,32.5L119.5,32L121,31.6L122.5,31.2L124.1,30.8L125.6,30.5L127.2,30.1L128.7,29.8L130.2,29.4L131.8,29.1L133.3,28.9L134.9,28.6L136.4,28.3L137.9,28.1L139.5,27.9L141,27.6L142.6,27.4L144.1,27.3L145.6,27.1L147.2,26.9L148.7,26.8L150.3,26.6L151.8,26.5L153.3,26.4L154.9,26.3L156.4,26.2L158,26.2L159.5,26.1L161,26.1L162.6,26L164.1,26L165.7,26L165.7,26Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M42.4,144.7L44,128L45.5,116.9L47.1,108.6L48.6,101.9L50.1,96.3L51.7,91.5L53.2,87.4L54.8,83.7L56.3,80.3L57.8,77.3L59.4,74.5L60.9,72L62.5,69.6L64,67.4L65.5,65.4L67.1,63.5L68.6,61.7L70.2,60L71.7,58.4L73.2,56.8L74.8,55.4L76.3,54L77.9,52.7L79.4,51.5L80.9,50.3L82.5,49.1L84,48L85.6,47L87.1,46L88.6,45L90.2,44.1L91.7,43.2L93.3,42.4L94.8,41.6L96.4,40.8L97.9,40L99.4,39.3L101,38.6L102.5,37.9L104.1,37.3L105.6,36.6L107.1,36.1L108.7,35.5L110.2,34.9L111.8,34.4L113.3,33.9L114.8,33.4L116.4,32.9L117.9,32.5L119.5,32L121,31.6L122.5,31.2L124.1,30.8L125.6,30.5L127.2,30.1L128.7,29.8L130.2,29.4L131.8,29.1L133.3,28.9L134.9,28.6L136.4,28.3L137.9,28.1L139.5,27.9L141,27.6L142.6,27.4L144.1,27.3L145.6,27.1L147.2,26.9L148.7,26.8L150.3,26.6L151.8,26.5L153.3,26.4L154.9,26.3L156.4,26.2L158,26.2L159.5,26.1L161,26.1L162.6,26L164.1,26L165.7,26" class="u" stroke-width="2.4"/><path d="M165.7,26L167.2,26L168.7,26L170.3,26.1L171.8,26.1L173.4,26.2L174.9,26.2L176.4,26.3L178,26.4L179.5,26.5L181.1,26.6L182.6,26.8L184.1,26.9L185.7,27.1L187.2,27.3L188.8,27.4L190.3,27.6L191.8,27.9L193.4,28.1L194.9,28.3L196.5,28.6L198,28.9L199.6,29.1L201.1,29.4L202.6,29.8L204.2,30.1L205.7,30.5L207.3,30.8L208.8,31.2L210.3,31.6L211.9,32L213.4,32.5L215,32.9L216.5,33.4L218,33.9L219.6,34.4L221.1,34.9L222.7,35.5L224.2,36.1L225.7,36.6L227.3,37.3L228.8,37.9L230.4,38.6L231.9,39.3L233.4,40L235,40.8L236.5,41.6L238.1,42.4L239.6,43.2L241.1,44.1L242.7,45L244.2,46L245.8,47L247.3,48L248.8,49.1L250.4,50.3L251.9,51.5L253.5,52.7L255,54L256.5,55.4L258.1,56.8L259.6,58.4L261.2,60L262.7,61.7L264.2,63.5L265.8,65.4L267.3,67.4L268.9,69.6L270.4,72L271.9,74.5L273.5,77.3L275,80.3L276.6,83.7L278.1,87.4L279.6,91.5L281.2,96.3L282.7,101.9L284.3,108.6L285.8,116.9L287.3,128L288.9,144.7" stroke-dasharray="6 4" stroke-width="2"/><path d="M165.7,26L165.7,140" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M291.3,26L291.3,140" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="165.7" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">π/2</text><text x="291.3" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">π</text><text x="120" y="110" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y = log sin x</text></svg>
<figcaption>The curve is the same on both sides of π/2. That is step 5.</figcaption>
</figure>

1. Let $I=\displaystyle\int_0^{\pi/2}\log\sin x\,dx$.
2. Replace $x$ by $\dfrac\pi2-x$: $I=\displaystyle\int_0^{\pi/2}\log\cos x\,dx$.
3. Add the two:
$$2I=\int_0^{\pi/2}\log(\sin x\cos x)\,dx$$
4. Since $\sin x\cos x=\dfrac{\sin2x}{2}$:
$$2I=\int_0^{\pi/2}\log\sin2x\,dx-\frac\pi2\log2$$
5. In the first integral put $2x=t$. It becomes $\dfrac12\displaystyle\int_0^{\pi}\log\sin t\,dt$. The graph folds at $\dfrac\pi2$, so this is $\displaystyle\int_0^{\pi/2}\log\sin t\,dt=I$.
6. So $2I=I-\dfrac\pi2\log2$, and

$$\boxed{I=-\frac\pi2\log2\approx-1.089}$$

**Marks examiners look for:** naming the property · adding · the split of the log · new limits 0 and $\pi$ · folding back · the value.

**What to notice:** you never found an antiderivative. The answer is negative because $\sin x<1$, so its log is below the axis.

## Famous problem: The map that waited for an integral

Sailors want a map on which a straight line is a steady compass direction. Gerardus Mercator drew one in 1569. To keep directions true, every place must be stretched upwards exactly as much as it is stretched sideways. At latitude $\theta$ a circle of latitude is $\cos\theta$ times as long as the equator, yet the map draws it just as wide. So the map stretches it by $\sec\theta$.

<figure class="fig">
<svg viewBox="0 0 334 218" role="img" aria-label="Height on the Mercator map against latitude: it runs away upwards near the pole" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,176L300,176" stroke-opacity="0.6"/><path d="M40,186L40,10" stroke-opacity="0.6"/><path d="M40,176L42.8,175.1L45.6,174.1L48.3,173.2L51.1,172.3L53.9,171.3L56.7,170.4L59.5,169.5L62.2,168.5L65,167.6L67.8,166.6L70.6,165.7L73.3,164.7L76.1,163.8L78.9,162.8L81.7,161.8L84.5,160.9L87.2,159.9L90,158.9L92.8,157.9L95.6,156.9L98.4,155.9L101.1,154.9L103.9,153.9L106.7,152.8L109.5,151.8L112.2,150.7L115,149.7L117.8,148.6L120.6,147.5L123.4,146.4L126.1,145.3L128.9,144.2L131.7,143.1L134.5,141.9L137.3,140.8L140,139.6L142.8,138.4L145.6,137.2L148.4,135.9L151.2,134.7L153.9,133.4L156.7,132.1L159.5,130.7L162.3,129.4L165,128L167.8,126.6L170.6,125.2L173.4,123.7L176.2,122.2L178.9,120.6L181.7,119L184.5,117.4L187.3,115.7L190.1,114L192.8,112.2L195.6,110.4L198.4,108.5L201.2,106.6L203.9,104.6L206.7,102.5L209.5,100.3L212.3,98L215.1,95.6L217.8,93.2L220.6,90.6L223.4,87.8L226.2,85L229,81.9L231.7,78.7L234.5,75.2L237.3,71.6L240.1,67.6L242.8,63.3L245.6,58.6L248.4,53.4L251.2,47.6L254,41.1L256.7,33.6L259.5,24.8L262.3,14.2" class="u" stroke-width="2.4"/><path d="M40,176L151.2,138.7L262.3,101.4" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M118,176L118,148.5" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="118" cy="148.5" r="4" fill="#E0B400" stroke="none"/><text x="118" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">30°</text><path d="M196,176L196,110.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="196" cy="110.2" r="4" fill="#E0B400" stroke="none"/><text x="196" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">60°</text><path d="M248,176L248,54.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="248" cy="54.2" r="4" fill="#E0B400" stroke="none"/><text x="248" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">80°</text><text x="170" y="210" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">latitude</text><text x="48" y="18" text-anchor="start" font-size="13" fill="currentColor" stroke="none">height on the map</text><text x="263.8" y="109" text-anchor="start" font-size="13" fill="currentColor" stroke="none">true</text><text x="263.8" y="124" text-anchor="start" font-size="13" fill="currentColor" stroke="none">distance</text></svg>
<figcaption>Solid: height on the map. Dashed: the real distance from the equator.</figcaption>
</figure>

**Try it on paper.** Take the radius of the globe as 1, with $\theta$ in radians. (a) Write the height $y$ on the map of the place at latitude $\theta$ as an integral. (b) Find it. (c) Work out $y$ for 30°, 60° and 80°. (d) Why does the map never show the pole?

<details><summary>Our worked solution</summary>

**(a)** A small step $d\theta$ northwards is drawn $\sec\theta\,d\theta$ long. Add up the steps:

$$y=\int_0^\theta\sec t\,dt$$

**(b)** 

$$\boxed{y=\log|\sec\theta+\tan\theta|}$$

**(c)** 30°: $\log\sqrt3\approx0.549$. 60°: $\log(2+\sqrt3)\approx1.317$. 80°: about $2.436$.

The real distances are 0.524, 1.047 and 1.396. Near 60° everything is drawn twice as long and twice as wide, so *four* times too large in area. That is why Greenland looks so huge.

**(d)** As $\theta\to90°$, $\sec\theta+\tan\theta\to\infty$, and so does its log. The pole would be infinitely far up the paper.

**What really happened:** nobody could do this integral when the map was made. In 1599 Edward Wright added up thin strips by hand and printed a table. In the 1640s Henry Bond compared that table with a table of logarithms and saw that the numbers agreed. He guessed the formula without being able to prove it. James Gregory proved it in 1668, and Isaac Barrow gave a clearer proof in 1670, with one of the first uses of partial fractions in an integral.

**The idea:** sailors were using an integral for decades before mathematics could write it down. You can now do it in one line.

</details>

## Famous problem: Is 22/7 bigger than π?

You have used $\dfrac{22}{7}$ for π since Class 7. It is not equal to π. But is it a little too big or a little too small? No calculator, please: one integral decides.

<figure class="fig">
<svg viewBox="0 0 334 166" role="img" aria-label="A tiny hump of area between 0 and 1" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M36,140L36,140L40.5,140L45,140L49.5,139.9L54,139.6L58.5,139.1L63,138.3L67.5,137.1L72,135.4L76.5,133.3L81,130.6L85.5,127.4L90,123.6L94.5,119.4L99,114.7L103.5,109.8L108,104.5L112.5,99.1L117,93.6L121.5,88.2L126,82.9L130.5,78L135,73.3L139.5,69.2L144,65.6L148.5,62.7L153,60.4L157.5,58.9L162,58.1L166.5,58L171,58.8L175.5,60.2L180,62.3L184.5,65.1L189,68.4L193.5,72.3L198,76.6L202.5,81.2L207,86L211.5,91L216,96.1L220.5,101.1L225,106.1L229.5,110.8L234,115.3L238.5,119.4L243,123.2L247.5,126.6L252,129.6L256.5,132.2L261,134.3L265.5,136L270,137.4L274.5,138.4L279,139.1L283.5,139.5L288,139.8L292.5,139.9L297,140L301.5,140L306,140L306,140Z" fill="#E0B400" fill-opacity="0.4" stroke="none"/><path d="M22,140L322,140" stroke-opacity="0.6"/><path d="M36,150L36,12" stroke-opacity="0.6"/><path d="M36,140L40.5,140L45,140L49.5,139.9L54,139.6L58.5,139.1L63,138.3L67.5,137.1L72,135.4L76.5,133.3L81,130.6L85.5,127.4L90,123.6L94.5,119.4L99,114.7L103.5,109.8L108,104.5L112.5,99.1L117,93.6L121.5,88.2L126,82.9L130.5,78L135,73.3L139.5,69.2L144,65.6L148.5,62.7L153,60.4L157.5,58.9L162,58.1L166.5,58L171,58.8L175.5,60.2L180,62.3L184.5,65.1L189,68.4L193.5,72.3L198,76.6L202.5,81.2L207,86L211.5,91L216,96.1L220.5,101.1L225,106.1L229.5,110.8L234,115.3L238.5,119.4L243,123.2L247.5,126.6L252,129.6L256.5,132.2L261,134.3L265.5,136L270,137.4L274.5,138.4L279,139.1L283.5,139.5L288,139.8L292.5,139.9L297,140L301.5,140L306,140" class="u" stroke-width="2.4"/><text x="36" y="158" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="306" y="158" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="171" y="40" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">height only 0.003</text></svg>
<figcaption>The curve of the integral below: a small hump, never under the axis.</figcaption>
</figure>

**Try it on paper.** Let $J=\displaystyle\int_0^1\dfrac{x^4(1-x)^4}{1+x^2}\,dx$. (a) Without working it out, say whether $J$ is positive or negative. (b) Expand the top, divide by $1+x^2$ and find $J$. (c) What does that say about $\dfrac{22}{7}$? (d) The bottom lies between 1 and 2. Use this to trap π.

<details><summary>Our worked solution</summary>

**(a)** For $0<x<1$ every factor is positive. So $J>0$.

**(b)** $x^4(1-x)^4=x^8-4x^7+6x^6-4x^5+x^4$. Dividing by $1+x^2$:

$$\begin{aligned}&x^6-4x^5+5x^4-4x^2\\&\quad+4-\frac{4}{1+x^2}\end{aligned}$$

Integrate from 0 to 1:

$$\begin{aligned}J&=\frac17-\frac23+1-\frac43+4-4\cdot\frac\pi4\\&=\boxed{\frac{22}{7}-\pi}\end{aligned}$$

**(c)** $J>0$, so $\dfrac{22}{7}>\pi$. It is too big.

**(d)** Without the bottom, $\displaystyle\int_0^1x^4(1-x)^4\,dx=\dfrac15-\dfrac46+\dfrac67-\dfrac48+\dfrac19=\dfrac{1}{630}$. The bottom is between 1 and 2, so $J$ is between $\dfrac{1}{1260}$ and $\dfrac{1}{630}$. That gives

$$3.1412<\pi<3.1421$$

D. P. Dalzell published this integral in 1944.

**The idea:** an integral can prove an inequality. A positive curve has a positive area, and that one fact decided a question about π.

</details>
