# Ch 9 · Differential Equations — sheets

## Derivation sheet: Why the integrating factor works

*About 10 lines · 6 minutes · no figure needed.*

**To prove:** the solution of $\dfrac{dy}{dx}+Py=Q,$ where $P$ and $Q$ are functions of $x$, is $y\,e^{\int P\,dx}=\displaystyle\int Q\,e^{\int P\,dx}\,dx+C$.

1. Multiply both sides by a function $g(x)$, not yet known:
$$g\frac{dy}{dx}+gPy=gQ$$
2. Choose $g$ so that the left side is the derivative of $gy$:
$$\frac{d}{dx}(gy)=g\frac{dy}{dx}+\frac{dg}{dx}y$$
3. Compare the two. We need
$$\frac{dg}{dx}=gP$$
4. Separate and integrate:
$$\int\frac{dg}{g}=\int P\,dx\ \Rightarrow\ g=e^{\int P\,dx}$$
5. With this $g$ the equation is
$$\frac{d}{dx}(gy)=gQ$$
6. Integrate both sides:
$$\boxed{y\,e^{\int P\,dx}=\int Q\,e^{\int P\,dx}\,dx+C}$$

**Marks examiners look for:** the product rule in line 2 · the condition on $g$ · $g=e^{\int P\,dx}$ · the constant in the last line.

**What to notice:** no constant is added in line 4. A constant there would multiply *every* term of the equation, and cancel.

## Derivation sheet: Every homogeneous equation can be separated

*About 8 lines · 5 minutes · one figure.*

**To prove:** if $F(\lambda x,\lambda y)=F(x,y)$ for every $\lambda\ne0$, then $y=vx$ always separates $\dfrac{dy}{dx}=F(x,y)$.

<figure class="fig">
<svg viewBox="0 0 320 224" role="img" aria-label="Three circles through O touching the y-axis, cut by one ray; the three tangents on the ray are parallel" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,112L310,112" stroke-opacity="0.5"/><path d="M34,218L34,6" stroke-opacity="0.5"/><circle cx="70" cy="112" r="36" class="u" stroke-width="2.4"/><circle cx="102" cy="112" r="68" class="u" stroke-width="2.4"/><circle cx="138" cy="112" r="104" class="u" stroke-width="2.4"/><path d="M34,112L200.2,8.1" stroke="#E0B400" stroke-width="2.4"/><path d="M68.7,71.3L102.9,88" stroke-width="2.6"/><circle cx="85.8" cy="79.6" r="3.5" fill="currentColor" stroke="none"/><path d="M114.7,42.6L148.9,59.2" stroke-width="2.6"/><circle cx="131.8" cy="50.9" r="3.5" fill="currentColor" stroke="none"/><path d="M166.5,10.2L200.7,26.9" stroke-width="2.6"/><circle cx="183.6" cy="18.5" r="3.5" fill="currentColor" stroke="none"/><text x="26" y="127" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="304" y="128" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="24" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y</text></svg>
<figcaption>What the proof says in a picture: the slope is fixed by the ray, that is, by v = y/x.</figcaption>
</figure>

1. Choose $\lambda=\dfrac1x$. Then
$$F(x,y)=F\left(1,\frac yx\right)$$
2. So $F$ depends on $\dfrac yx$ alone. Call it $\phi(v)$, with $v=\dfrac yx$.
3. From $y=vx$:
$$\frac{dy}{dx}=v+x\frac{dv}{dx}$$
4. The equation becomes
$$v+x\frac{dv}{dx}=\phi(v)$$
5. Separate:
$$\boxed{\frac{dv}{\phi(v)-v}=\frac{dx}{x}}$$

**Marks examiners look for:** the use of the test · the product rule · the separated line.

**What to notice:** if $\phi(v)=v$, line 5 divides by zero. That happens on a ray whose slope is its own direction, and then the straight line $y=vx$ is itself a solution.

## Famous problem: When did it start to snow?

This puzzle is known from an American textbook of 1942 by R. P. Agnew. It seems to give you almost nothing.

*Snow begins to fall in the morning and falls steadily all day. At 12 noon a snowplough starts along a road. It clears 4 km in the first hour, but only 2 km in the second. When did the snow begin?*

<figure class="fig">
<svg viewBox="0 0 320 194" role="img" aria-label="Depth of snow rising in a straight line from an unknown start; the plough starts at 12" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M22,166L306,166" stroke-opacity="0.5"/><path d="M40,166L302.3,32.6" class="u" stroke-width="2.4"/><path d="M93.2,166L93.2,139L179.2,95.2L179.2,166Z" class="uf" fill-opacity="0.18" stroke="none"/><path d="M93.2,166L93.2,139" stroke="#E0B400" stroke-width="3"/><path d="M179.2,166L179.2,95.2" stroke="#E0B400" stroke-width="3"/><path d="M265.2,166L265.2,51.5" stroke="#E0B400" stroke-width="3"/><text x="34" y="184" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">snow starts</text><text x="97.2" y="184" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">12:00</text><text x="179.2" y="184" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1:00</text><text x="265.2" y="184" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2:00</text><text x="156.1" y="53.3" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">depth of snow</text></svg>
<figcaption>The depth of snow grows in a straight line from an unknown start. The plough begins at noon.</figcaption>
</figure>

**Try it on paper.** Assume the plough clears the same *volume* of snow every hour, so its speed is inversely proportional to the depth. (a) Let the snow start $a$ hours before noon. Write $\dfrac{dx}{dt}$, with $t$ in hours after noon. (b) Solve it. (c) The first hour covers twice the distance of the second. Find $a$.

<details><summary>Our worked solution</summary>

**(a)** At time $t$ the snow has fallen for $t+a$ hours, so the depth is proportional to $t+a$:

$$\frac{dx}{dt}=\frac{k}{t+a}$$

**(b)** Separate and integrate, with $x=0$ at $t=0$:

$$x=k\log\frac{t+a}{a}$$

**(c)** First hour: $k\log\dfrac{1+a}{a}$. Second hour: $k\log\dfrac{2+a}{1+a}$. The first is twice the second, so $k$ cancels:

$$\frac{1+a}{a}=\left(\frac{2+a}{1+a}\right)^2$$

Multiply out: $(1+a)^3=a(2+a)^2$. The cubes cancel, and

$$a^2+a-1=0\ \Rightarrow\ a=\frac{\sqrt5-1}{2}\approx0.618$$

That is 0.618 of an hour, about 37 minutes. $\boxed{\text{The snow began at about 11:23.}}$

**Check:** $\log\dfrac{1.618}{0.618}\approx0.962$ and $\log\dfrac{2.618}{1.618}\approx0.481$. Twice, as required.

**The idea:** neither the depth of the snow nor the strength of the plough was given, and neither was needed. The unknown constant $k$ cancelled. And the answer hides the golden ratio.

</details>

## Famous problem: How old is the wood?

Living things take in carbon all the time, and a tiny fixed share of it is the radioactive kind, carbon-14. At death the intake stops and the carbon-14 decays, at a rate proportional to the amount left. In 1949 James Arnold and Willard Libby tested this clock on wood whose age was already known from history. It agreed.

<figure class="fig">
<svg viewBox="0 0 320 194" role="img" aria-label="Share of carbon-14 left against time, halving every 5730 years" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M42.6,170L308.2,170" stroke-opacity="0.5"/><path d="M46,172.9L46,13.4" stroke-opacity="0.5"/><path d="M46,25L50.3,31.4L54.5,37.6L58.8,43.4L63.1,49.1L67.4,54.4L71.7,59.6L75.9,64.4L80.2,69.1L84.5,73.6L88.8,77.9L93,82L97.3,85.9L101.6,89.6L105.8,93.2L110.1,96.6L114.4,99.8L118.7,102.9L123,105.9L127.2,108.8L131.5,111.5L135.8,114.1L140.1,116.5L144.3,118.9L148.6,121.2L152.9,123.4L157.2,125.4L161.4,127.4L165.7,129.3L170,131.1L174.2,132.8L178.5,134.5L182.8,136L187.1,137.5L191.3,139L195.6,140.4L199.9,141.7L204.2,142.9L208.5,144.1L212.7,145.3L217,146.4L221.3,147.4L225.6,148.4L229.8,149.4L234.1,150.3L238.4,151.2L242.7,152L246.9,152.8L251.2,153.6L255.5,154.3L259.8,155L264,155.7L268.3,156.3L272.6,156.9L276.9,157.5L281.1,158L285.4,158.6L289.7,159.1L294,159.6L298.2,160L302.5,160.5" class="u" stroke-width="2.4"/><circle cx="46" cy="25" r="3.8" fill="#E0B400" stroke="none"/><text x="53" y="19" text-anchor="start" font-size="12" fill="currentColor" stroke="none">100 %</text><text x="46" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0</text><circle cx="111.3" cy="97.5" r="3.8" fill="#E0B400" stroke="none"/><text x="118.3" y="91.5" text-anchor="start" font-size="12" fill="currentColor" stroke="none">50 %</text><text x="111.3" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">5730</text><circle cx="176.6" cy="133.8" r="3.8" fill="#E0B400" stroke="none"/><text x="183.6" y="127.8" text-anchor="start" font-size="12" fill="currentColor" stroke="none">25 %</text><text x="176.6" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">11 460</text><circle cx="242" cy="151.9" r="3.8" fill="#E0B400" stroke="none"/><text x="249" y="145.9" text-anchor="start" font-size="12" fill="currentColor" stroke="none">12.5 %</text><text x="242" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">17 190</text><text x="294.5" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">years</text></svg>
<figcaption>The share of carbon-14 left. It halves every 5730 years.</figcaption>
</figure>

**Try it on paper.** The half-life of carbon-14 is 5730 years. (a) A piece of charcoal has 40 % of the carbon-14 of living wood. How old is it? (b) The laboratory can be wrong by one per cent of the living level, so the true value may be 39 % or 41 %. What ages do these give? (c) Why is the method useless for a dinosaur bone 66 million years old? (Take $\log2=0.6931$, $\log0.4=-0.9163$, $\log0.39=-0.9416$, $\log0.41=-0.8916$.)

<details><summary>Our worked solution</summary>

**(a)** $\dfrac{dN}{dt}=-kN$ gives $N=N_0e^{-kt}$, with $k=\dfrac{\log2}{5730}$.

$$\begin{aligned}0.4&=e^{-kt}\\t&=\frac{0.9163}{0.6931}\times5730\end{aligned}$$

$$\boxed{t\approx7575\text{ years}}$$

**(b)** 41 % gives about 7371 years, and 39 % about 7784 years. So the honest answer is "about 7600 years, give or take 200".

**(c)** 66 million years is about 11,500 half-lives. The share left is $\left(\dfrac12\right)^{11500}$: not one atom.

**The idea:** a clock need not tick evenly. It only has to follow a law you can solve. And a good answer carries its error with it.

</details>
