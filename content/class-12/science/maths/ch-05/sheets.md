# Ch 5 · Continuity and Differentiability — sheets

## Derivation sheet: Differentiable means continuous

*About 12 lines · 6 minutes · one proof and one counter-example.*

**To prove:** if $f$ is differentiable at $c$, then $f$ is continuous at $c$. The converse is false.

<figure class="fig">
<svg viewBox="0 0 300 140" role="img" aria-label="Graph of mod of x minus 4, a V with its corner at x = 4" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10,112L290,112" stroke-opacity="0.6"/><path d="M60,26L150,112L240,26" class="u" stroke-width="2.4"/><circle cx="150" cy="112" r="4.5" fill="#E0B400" stroke="none"/><text x="150" y="130" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4</text><text x="80" y="82" text-anchor="end" font-size="13" fill="currentColor" stroke="none">slope −1</text><text x="222" y="82" text-anchor="start" font-size="13" fill="currentColor" stroke="none">slope +1</text></svg>
<figcaption>y = |x − 4|: joined at 4, with two slopes.</figcaption>
</figure>

1. $f$ is differentiable at $c$, so this limit exists and is a finite number:
$$\lim_{x\to c}\frac{f(x)-f(c)}{x-c}=f'(c)$$
2. For $x\ne c$, multiply and divide by $x-c$:
$$f(x)-f(c)=\frac{f(x)-f(c)}{x-c}\cdot(x-c)$$
3. Take the limit. The limit of a product is the product of the limits:
$$\lim_{x\to c}\,[f(x)-f(c)]=f'(c)\times0=0$$
4. So
$$\boxed{\lim_{x\to c}f(x)=f(c)}$$
and $f$ is continuous at $c$.
5. **Converse.** Take $f(x)=|x-4|$ at 4. LHL = RHL = $f(4)=0$: continuous.
6. LHD $=\displaystyle\lim_{h\to0^-}\frac{-h}{h}=-1$ and RHD $=\displaystyle\lim_{h\to0^+}\frac hh=1$. They differ, so $f$ is not differentiable at 4.

**Marks examiners look for:** the product in step 2 · $x\ne c$ stated · the limit $f'(c)\times0$ · a counter-example with both one-sided derivatives.

**What to notice:** where was the word *finite* used? In step 3. "Infinity times 0" would have proved nothing.

## Derivation sheet: The slope of the inverse sine

*About 9 lines · 5 minutes · the other inverse functions follow the same path.*

**To prove:** $\dfrac{d}{dx}\sin^{-1}x=\dfrac{1}{\sqrt{1-x^2}}$ for $-1<x<1$.

<figure class="fig">
<svg viewBox="0 0 300 178" role="img" aria-label="Right triangle with angle y, hypotenuse 1, opposite side x and adjacent side root of 1 minus x squared" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,146L222,146L222,28L40,146" class="u" stroke-width="2.4"/><path d="M210,146L210,134L222,134"/><path d="M76,146L75.9,143.9L75.8,141.9L75.5,139.8L75.1,137.8L74.5,135.8L73.9,133.8L73.1,131.9L72.3,130L71.3,128.2L70.2,126.4" stroke="#E0B400" stroke-width="3"/><text x="90" y="137" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y</text><text x="122" y="76" text-anchor="end" font-size="15" fill="currentColor" stroke="none">1</text><text x="232" y="92" text-anchor="start" font-size="15" fill="currentColor" stroke="none">x</text><text x="131" y="168" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">√(1 − x²)</text></svg>
<figcaption>sin y = x, so the third side is cos y.</figcaption>
</figure>

1. Let $y=\sin^{-1}x$. Then $x=\sin y$, with $-\dfrac\pi2\le y\le\dfrac\pi2$.
2. Differentiate both sides with respect to $x$:
$$1=\cos y\,\frac{dy}{dx}$$
3. For $-1<x<1$ the angle lies strictly between $-\dfrac\pi2$ and $\dfrac\pi2$, so $\cos y>0$ and we may divide:
$$\frac{dy}{dx}=\frac{1}{\cos y}$$
4. $\cos^2y=1-\sin^2y=1-x^2$. Since $\cos y>0$, take the positive root:
$$\boxed{\frac{dy}{dx}=\frac{1}{\sqrt{1-x^2}}}$$

**Marks examiners look for:** $x=\sin y$ · the chain rule on $\sin y$ · the reason for the positive root.

**What to notice:** do $\tan^{-1}x$ the same way. $1=\sec^2y\,\dfrac{dy}{dx}$ and $\sec^2y=1+\tan^2y$, so no root and no question of sign ever appears.

## Famous problem: The money that grows every instant

In 1683 Jacob Bernoulli asked a banker's question. You lend ₹1 for a year at 100 % interest. Paid once, at the end, you get ₹2. But if half the interest is added after six months, that half earns interest as well. What if it is added every month? Every day? Every *instant*?

<figure class="fig">
<svg viewBox="0 0 330 176" role="img" aria-label="One rupee after a year: 2, then 2.25, 2.44, 2.61, 2.71, closing in on e" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,146L322,146" stroke-opacity="0.6"/><path d="M14,29L322,29" stroke="#E0B400" stroke-width="2" stroke-dasharray="6 4"/><rect x="29" y="98" width="34" height="48" class="uf" fill-opacity="0.3" stroke="none"/><text x="46" y="164" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="46" y="140" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2</text><rect x="87" y="74" width="34" height="72" class="uf" fill-opacity="0.3" stroke="none"/><text x="104" y="164" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><text x="104" y="140" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2.25</text><rect x="145" y="55.6" width="34" height="90.4" class="uf" fill-opacity="0.3" stroke="none"/><text x="162" y="164" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4</text><text x="162" y="140" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2.44</text><rect x="203" y="39.1" width="34" height="106.9" class="uf" fill-opacity="0.3" stroke="none"/><text x="220" y="164" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">12</text><text x="220" y="140" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2.61</text><rect x="261" y="29.4" width="34" height="116.6" class="uf" fill-opacity="0.3" stroke="none"/><text x="278" y="164" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">365</text><text x="278" y="140" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2.71</text><text x="322" y="20" text-anchor="end" font-size="13" fill="currentColor" stroke="none">e = 2.718…</text></svg>
<figcaption>What ₹1 becomes in a year at 100 %, against the number of times interest is added.</figcaption>
</figure>

**Try it on paper.** (a) Find the amount if interest is added 1, 2 and 4 times a year. (b) Show that it can never pass ₹3, however often it is added. (c) Find the exact limit. (Hint: take the log of $\left(1+\dfrac1n\right)^n$ and look for a slope.)

<details><summary>Our worked solution</summary>

**(a)** Added $n$ times, each step multiplies the money by $1+\dfrac1n$, so the amount is $\left(1+\dfrac1n\right)^n$.

$n=1$: ₹2. $\ n=2$: $1.5^2=$ ₹2.25. $\ n=4$: $1.25^4\approx$ ₹2.44.

**(b)** Open it by the binomial theorem. The term with $k$ is at most $\dfrac{1}{k!}$, because the factors $\dfrac{n(n-1)\cdots}{n\cdot n\cdots}$ are at most 1. And $k!\ge2^{k-1}$. So

$$\begin{aligned}\left(1+\tfrac1n\right)^n&\le1+1+\tfrac12+\tfrac14+\cdots\\&<1+2=3\end{aligned}$$

**(c)** Write $h=\dfrac1n$. Then

$$\begin{aligned}\log\left(1+\tfrac1n\right)^n&=\frac{\log(1+h)}{h}\\&=\frac{\log(1+h)-\log1}{h}\end{aligned}$$

That is the slope of a chord of $\log x$ starting at $x=1$. As $n$ grows, $h\to0$ and the slope goes to the derivative, $\dfrac11=1$. If the log goes to 1, the amount goes to $e$:

$$\boxed{\lim_{n\to\infty}\left(1+\frac1n\right)^n=e\approx2.718}$$

**The idea:** growing "every instant" does not make you infinitely rich. It brings you to one particular number, the base whose curve is its own slope. Bernoulli showed that the limit lies between 2 and 3; the letter $e$ came later, from Euler.

</details>

## Famous problem: A curve made only of corners

A joined curve can have one corner, or two. How many can it have? In 1872 Karl Weierstrass showed a curve that is joined everywhere and has a slope *nowhere*. Many mathematicians were shocked. In 1901 Teiji Takagi of Japan found a simpler one, built from tents.

<figure class="fig">
<svg viewBox="0 0 330 186" role="img" aria-label="Three tents of halving height and their sum, a curve full of corners" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,160L318,160" stroke-opacity="0.6"/><path d="M22,160L26.5,156.9L30.9,153.8L35.4,150.6L39.9,147.5L44.3,144.4L48.8,141.2L53.3,138.1L57.8,135L62.2,131.9L66.7,128.8L71.2,125.6L75.6,122.5L80.1,119.4L84.6,116.2L89,113.1L93.5,110L98,106.9L102.4,103.8L106.9,100.6L111.4,97.5L115.8,94.4L120.3,91.2L124.8,88.1L129.2,85L133.7,81.9L138.2,78.8L142.7,75.6L147.1,72.5L151.6,69.4L156.1,66.2L160.5,63.1L165,60L169.5,63.1L173.9,66.2L178.4,69.4L182.9,72.5L187.3,75.6L191.8,78.8L196.3,81.9L200.8,85L205.2,88.1L209.7,91.2L214.2,94.4L218.6,97.5L223.1,100.6L227.6,103.8L232,106.9L236.5,110L241,113.1L245.4,116.2L249.9,119.4L254.4,122.5L258.8,125.6L263.3,128.8L267.8,131.9L272.2,135L276.7,138.1L281.2,141.2L285.7,144.4L290.1,147.5L294.6,150.6L299.1,153.8L303.5,156.9L308,160" stroke-opacity="0.45"/><path d="M22,160L26.5,156.9L30.9,153.8L35.4,150.6L39.9,147.5L44.3,144.4L48.8,141.2L53.3,138.1L57.8,135L62.2,131.9L66.7,128.8L71.2,125.6L75.6,122.5L80.1,119.4L84.6,116.2L89,113.1L93.5,110L98,113.1L102.4,116.2L106.9,119.4L111.4,122.5L115.8,125.6L120.3,128.8L124.8,131.9L129.2,135L133.7,138.1L138.2,141.2L142.7,144.4L147.1,147.5L151.6,150.6L156.1,153.8L160.5,156.9L165,160L169.5,156.9L173.9,153.8L178.4,150.6L182.9,147.5L187.3,144.4L191.8,141.2L196.3,138.1L200.8,135L205.2,131.9L209.7,128.8L214.2,125.6L218.6,122.5L223.1,119.4L227.6,116.2L232,113.1L236.5,110L241,113.1L245.4,116.2L249.9,119.4L254.4,122.5L258.8,125.6L263.3,128.8L267.8,131.9L272.2,135L276.7,138.1L281.2,141.2L285.7,144.4L290.1,147.5L294.6,150.6L299.1,153.8L303.5,156.9L308,160" stroke-opacity="0.45"/><path d="M22,160L26.5,156.9L30.9,153.8L35.4,150.6L39.9,147.5L44.3,144.4L48.8,141.2L53.3,138.1L57.8,135L62.2,138.1L66.7,141.2L71.2,144.4L75.6,147.5L80.1,150.6L84.6,153.8L89,156.9L93.5,160L98,156.9L102.4,153.8L106.9,150.6L111.4,147.5L115.8,144.4L120.3,141.2L124.8,138.1L129.2,135L133.7,138.1L138.2,141.2L142.7,144.4L147.1,147.5L151.6,150.6L156.1,153.8L160.5,156.9L165,160L169.5,156.9L173.9,153.8L178.4,150.6L182.9,147.5L187.3,144.4L191.8,141.2L196.3,138.1L200.8,135L205.2,138.1L209.7,141.2L214.2,144.4L218.6,147.5L223.1,150.6L227.6,153.8L232,156.9L236.5,160L241,156.9L245.4,153.8L249.9,150.6L254.4,147.5L258.8,144.4L263.3,141.2L267.8,138.1L272.2,135L276.7,138.1L281.2,141.2L285.7,144.4L290.1,147.5L294.6,150.6L299.1,153.8L303.5,156.9L308,160" stroke-opacity="0.45"/><path d="M22,160L23.1,153.8L24.2,149.1L25.4,144.4L26.5,141.2L27.6,136.6L28.7,133.4L29.8,130.3L30.9,128.8L32.1,124.1L33.2,120.9L34.3,117.8L35.4,116.2L36.5,113.1L37.6,111.6L38.8,110L39.9,110L41,105.3L42.1,102.2L43.2,99.1L44.3,97.5L45.5,94.4L46.6,92.8L47.7,91.2L48.8,91.2L49.9,88.1L51,86.6L52.2,85L53.3,85L54.4,83.4L55.5,83.4L56.6,83.4L57.8,85L58.9,80.3L60,77.2L61.1,74.1L62.2,72.5L63.3,69.4L64.5,67.8L65.6,66.2L66.7,66.2L67.8,63.1L68.9,61.6L70,60L71.2,60L72.3,58.4L73.4,58.4L74.5,58.4L75.6,60L76.7,56.9L77.9,55.3L79,53.8L80.1,53.8L81.2,52.2L82.3,52.2L83.4,52.2L84.6,53.8L85.7,52.2L86.8,52.2L87.9,52.2L89,53.8L90.1,53.8L91.3,55.3L92.4,56.9L93.5,60L94.6,55.3L95.7,52.2L96.9,49.1L98,47.5L99.1,44.4L100.2,42.8L101.3,41.2L102.4,41.2L103.6,38.1L104.7,36.6L105.8,35L106.9,35L108,33.4L109.1,33.4L110.3,33.4L111.4,35L112.5,31.9L113.6,30.3L114.7,28.8L115.8,28.8L117,27.2L118.1,27.2L119.2,27.2L120.3,28.8L121.4,27.2L122.5,27.2L123.7,27.2L124.8,28.8L125.9,28.8L127,30.3L128.1,31.9L129.2,35L130.4,31.9L131.5,30.3L132.6,28.8L133.7,28.8L134.8,27.2L136,27.2L137.1,27.2L138.2,28.8L139.3,27.2L140.4,27.2L141.5,27.2L142.7,28.8L143.8,28.8L144.9,30.3L146,31.9L147.1,35L148.2,33.4L149.4,33.4L150.5,33.4L151.6,35L152.7,35L153.8,36.6L154.9,38.1L156.1,41.2L157.2,41.2L158.3,42.8L159.4,44.4L160.5,47.5L161.6,49.1L162.8,52.2L163.9,55.3L165,60L166.1,55.3L167.2,52.2L168.4,49.1L169.5,47.5L170.6,44.4L171.7,42.8L172.8,41.2L173.9,41.2L175.1,38.1L176.2,36.6L177.3,35L178.4,35L179.5,33.4L180.6,33.4L181.8,33.4L182.9,35L184,31.9L185.1,30.3L186.2,28.8L187.3,28.8L188.5,27.2L189.6,27.2L190.7,27.2L191.8,28.8L192.9,27.2L194,27.2L195.2,27.2L196.3,28.8L197.4,28.8L198.5,30.3L199.6,31.9L200.8,35L201.9,31.9L203,30.3L204.1,28.8L205.2,28.8L206.3,27.2L207.5,27.2L208.6,27.2L209.7,28.8L210.8,27.2L211.9,27.2L213,27.2L214.2,28.8L215.3,28.8L216.4,30.3L217.5,31.9L218.6,35L219.7,33.4L220.9,33.4L222,33.4L223.1,35L224.2,35L225.3,36.6L226.4,38.1L227.6,41.2L228.7,41.2L229.8,42.8L230.9,44.4L232,47.5L233.1,49.1L234.3,52.2L235.4,55.3L236.5,60L237.6,56.9L238.7,55.3L239.9,53.8L241,53.8L242.1,52.2L243.2,52.2L244.3,52.2L245.4,53.8L246.6,52.2L247.7,52.2L248.8,52.2L249.9,53.8L251,53.8L252.1,55.3L253.3,56.9L254.4,60L255.5,58.4L256.6,58.4L257.7,58.4L258.8,60L260,60L261.1,61.6L262.2,63.1L263.3,66.2L264.4,66.2L265.5,67.8L266.7,69.4L267.8,72.5L268.9,74.1L270,77.2L271.1,80.3L272.2,85L273.4,83.4L274.5,83.4L275.6,83.4L276.7,85L277.8,85L279,86.6L280.1,88.1L281.2,91.2L282.3,91.2L283.4,92.8L284.5,94.4L285.7,97.5L286.8,99.1L287.9,102.2L289,105.3L290.1,110L291.2,110L292.4,111.6L293.5,113.1L294.6,116.2L295.7,117.8L296.8,120.9L297.9,124.1L299.1,128.8L300.2,130.3L301.3,133.4L302.4,136.6L303.5,141.2L304.6,144.4L305.8,149.1L306.9,153.8L308,160" class="u" stroke-width="2"/><text x="22" y="178" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="165" y="178" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">½</text><text x="308" y="178" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text></svg>
<figcaption>Grey: the first three tents. Purple: the sum of eight.</figcaption>
</figure>

Let $d(x)$ be the distance from $x$ to the nearest whole number: a row of tents of height $\dfrac12$. Add tents that are half as wide and half as high, again and again:

$$T(x)=d(x)+\frac{d(2x)}{2}+\frac{d(4x)}{4}+\cdots$$

**Try it on paper.** (a) Find $T\left(\frac12\right)$, $T\left(\frac14\right)$ and $T\left(\frac18\right)$. (b) Find the slope of the chord from $(0,0)$ to each of these points. (c) What does the pattern say about the slope at 0? (d) How high is the curve at $x=\frac13$?

<details><summary>Our worked solution</summary>

**(a)** $T\left(\frac12\right)=\frac12+0+\cdots=\frac12$

$T\left(\frac14\right)=\frac14+\frac12\cdot\frac12=\frac12$

$T\left(\frac18\right)=\frac18+\frac12\cdot\frac14+\frac14\cdot\frac12=\frac38$

**(b)** The chord slopes are

$$\frac{1/2}{1/2}=1,\quad\frac{1/2}{1/4}=2,\quad\frac{3/8}{1/8}=3$$

**(c)** Each time you halve the distance, one more tent joins in and adds exactly 1 to the slope. At distance $\dfrac{1}{2^m}$ the chord has slope $m$. The slopes grow past every number:

$$\boxed{\text{no finite slope at }0}$$

With more work one can show that the same trouble waits at *every* point.

**(d)** $d\left(\frac13\right)=\frac13$, $d\left(\frac23\right)=\frac13$, $d\left(\frac43\right)=\frac13$, and so on. So

$$T\left(\tfrac13\right)=\tfrac13\left(1+\tfrac12+\tfrac14+\cdots\right)=\tfrac23$$

That is the highest the curve ever gets.

**Why it is still joined:** after $n$ tents, everything still to be added is at most $\dfrac{1}{2^n}$ high. A curve that can only move by so little cannot jump.

**The idea:** "continuous" promises much less than we feel it does. Under the magnifying glass a parabola becomes calm. This curve never does.

</details>
