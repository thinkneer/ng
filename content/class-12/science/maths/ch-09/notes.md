# Ch 9 · Differential Equations

You know how fast a cup of tea is cooling, and you want its temperature. You know the slope of a path at every point, and you want the path. That is a [[differential equation|differential-equation]]: *it tells you how $y$ changes, and you find $y$.* So keep one question in hand through the chapter: ***what does the equation say about the slope, and which curve obeys it?***

*Read beside the book:* [NCERT Mathematics Part II, Chapter 9](https://ncert.nic.in/textbook.php?lemh2=3-7).

:::tip You need from earlier
- **Integration:** standard integrals, substitution, by parts, partial fractions (Class 12 Ch 7).
- **Product and chain rules**, for $y=vx$ and for checking an answer (Class 12 Ch 5).
- **Laws of logarithms:** $\log a+\log b=\log ab$ and $e^{\log x}=x$ (Class 12 Ch 5).
- **Slope of a [[tangent]]** as $\dfrac{dy}{dx}$ (Class 12 Ch 6).
:::

Here $\log$ always means the natural logarithm, base $e$, as in the book.

## A rule for the slope

*NCERT 9.1*

Take the equation $\dfrac{dy}{dx}=x-y$. It does not give you $y$. It gives a slope at every point you ask about. At $(3,1)$ the slope is 2. At $(1,1)$ it is 0. Draw a short dash with the right slope at many points, and you have a [[slope field|slope-field]].

```ng-figure
id: ch09-field
title: The rule dy/dx = x − y as a picture
svg: <svg viewBox="0 0 320 232" role="img" aria-label="Short dashes showing the slope x minus y at many points, with the curve that starts at (0, 2) and follows them" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24,199L40,199M24.8,172.4L39.2,179.6M26.3,147.3L37.7,158.7M27.6,123.3L36.4,136.7M28.4,99.8L35.6,114.2M29,76.6L35,91.4M29.5,53.4L34.5,68.6M29.8,30.3L34.2,45.7M30.1,7.2L33.9,22.8M52.8,202.6L67.2,195.4M52,176L68,176M52.8,149.4L67.2,156.6M54.3,124.3L65.7,135.7M55.6,100.3L64.4,113.7M56.4,76.8L63.6,91.2M57,53.6L63,68.4M57.5,30.4L62.5,45.6M57.8,7.3L62.2,22.7M82.3,204.7L93.7,193.3M80.8,179.6L95.2,172.4M80,153L96,153M80.8,126.4L95.2,133.6M82.3,101.3L93.7,112.7M83.6,77.3L92.4,90.7M84.4,53.8L91.6,68.2M85,30.6L91,45.4M85.5,7.4L90.5,22.6M111.6,205.7L120.4,192.3M110.3,181.7L121.7,170.3M108.8,156.6L123.2,149.4M108,130L124,130M108.8,103.4L123.2,110.6M110.3,78.3L121.7,89.7M111.6,54.3L120.4,67.7M112.4,30.8L119.6,45.2M113,7.6L119,22.4M140.4,206.2L147.6,191.8M139.6,182.7L148.4,169.3M138.3,158.7L149.7,147.3M136.8,133.6L151.2,126.4M136,107L152,107M136.8,80.4L151.2,87.6M138.3,55.3L149.7,66.7M139.6,31.3L148.4,44.7M140.4,7.8L147.6,22.2M169,206.4L175,191.6M168.4,183.2L175.6,168.8M167.6,159.7L176.4,146.3M166.3,135.7L177.7,124.3M164.8,110.6L179.2,103.4M164,84L180,84M164.8,57.4L179.2,64.6M166.3,32.3L177.7,43.7M167.6,8.3L176.4,21.7M197.5,206.6L202.5,191.4M197,183.4L203,168.6M196.4,160.2L203.6,145.8M195.6,136.7L204.4,123.3M194.3,112.7L205.7,101.3M192.8,87.6L207.2,80.4M192,61L208,61M192.8,34.4L207.2,41.6M194.3,9.3L205.7,20.7M225.8,206.7L230.2,191.3M225.5,183.6L230.5,168.4M225,160.4L231,145.6M224.4,137.2L231.6,122.8M223.6,113.7L232.4,100.3M222.3,89.7L233.7,78.3M220.8,64.6L235.2,57.4M220,38L236,38M220.8,11.4L235.2,18.6M254.1,206.8L257.9,191.2M253.8,183.7L258.2,168.3M253.5,160.6L258.5,145.4M253,137.4L259,122.6M252.4,114.2L259.6,99.8M251.6,90.7L260.4,77.3M250.3,66.7L261.7,55.3M248.8,41.6L263.2,34.4M248,15L264,15M282.3,206.8L285.7,191.2M282.1,183.8L285.9,168.2M281.8,160.7L286.2,145.3M281.5,137.6L286.5,122.4M281,114.4L287,99.6M280.4,91.2L287.6,76.8M279.6,67.7L288.4,54.3M278.3,43.7L289.7,32.3M276.8,18.6L291.2,11.4" class="u" stroke-width="1.8" stroke-opacity="0.75"/><path d="M20.8,176L309.2,176" stroke-opacity="0.5"/><path d="M60,212.8L60,5.8" stroke-opacity="0.5"/><path d="M60,84L63.9,90.1L67.8,95.6L71.8,100.5L75.7,104.8L79.6,108.7L83.5,112L87.4,114.9L91.4,117.4L95.3,119.5L99.2,121.3L103.1,122.7L107,123.8L111,124.6L114.9,125.1L118.8,125.4L122.7,125.5L126.6,125.3L130.6,124.9L134.5,124.3L138.4,123.6L142.3,122.7L146.2,121.6L150.2,120.4L154.1,119L158,117.5L161.9,115.9L165.8,114.2L169.8,112.4L173.7,110.5L177.6,108.5L181.5,106.4L185.4,104.3L189.4,102L193.3,99.7L197.2,97.4L201.1,95L205,92.5L209,90L212.9,87.4L216.8,84.8L220.7,82.2L224.6,79.5L228.6,76.7L232.5,74L236.4,71.2L240.3,68.4L244.2,65.5L248.2,62.6L252.1,59.8L256,56.8L259.9,53.9L263.8,50.9L267.8,48L271.7,45L275.6,42L279.5,38.9L283.4,35.9L287.4,32.9L291.3,29.8L295.2,26.7" stroke="#E0B400" stroke-width="3"/><circle cx="60" cy="84" r="4.5" fill="currentColor" stroke="none"/><text x="309.2" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="46" y="14" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y</text></svg>
caption: Each dash has slope x − y. The gold curve starts at (0, 2) and follows the dashes all the way.
part: 60, 84 | The start (0, 2) | The rule says 0 − 2 = −2, so the curve leaves steeply downwards.
part: 122, 125 | The lowest point | Here the slope is 0, so x = y. The lowest point must lie on that line.
part: 228, 77 | Later | The curve climbs and its slope settles near 1.
```

A **solution** is a curve that obeys the rule at every point it passes. Pick a starting point, and follow the dashes. Two things are already clear before any integration: there are many such curves, and one starting point chooses one of them.

Where exactly is the lowest point of the gold curve? We cannot say yet. Keep the question; the linear method answers it.

```ng-draw
id: draw-slope-field
title: Draw the slope field and one curve
svg: ref: notes#ch09-field
time: 5
```

```ng-video
id: video-slope-field
title: Drawing a slope field, dash by dash
youtube: https://www.youtube.com/watch?v=8Amgakx5aII
channel: Khan Academy
note: Pause after the first three dashes. On squared paper draw the dashes for $\dfrac{dy}{dx}=\dfrac xy$ at eight more points, then compare.
```

```ng-fill
id: fill-slopes
title: Read the slope from the rule dy/dx = x − y
cols: Point | Slope there
row: (2, 1) | [[1]]
row: (0, 0) | [[0]]
row: (1, 3) | [[−2]]
row: any point with $y=x-1$ | [[1, always]]
```

**In one breath:** A differential equation gives a slope at each point. A solution is a curve that follows those slopes everywhere.

## Order and degree

*NCERT 9.2, 9.2.1, 9.2.2 · Example 1 · Exercise 9.1*

The [[**order**|order-of-a-differential-equation]] is the order of the highest [[derivative]] in the equation. The [[**degree**|degree-of-a-differential-equation]] is the power of that highest derivative, once the equation is a [[polynomial]] in its derivatives.

- $\left(\dfrac{d^2y}{dx^2}\right)^3+\left(\dfrac{dy}{dx}\right)^4+y=0$: order 2, degree 3. The 4 does not matter; it sits on a lower derivative.
- $\left[1+\left(\dfrac{dy}{dx}\right)^2\right]^{3/2}=\dfrac{d^2y}{dx^2}$: square both sides first. Then order 2, degree 2.
- $\dfrac{d^2y}{dx^2}+\sin\left(\dfrac{dy}{dx}\right)=0$: order 2. It is not a polynomial in $\dfrac{dy}{dx}$, so its degree is **not defined**.

:::tip What spoils the degree
Only a *derivative* inside $\sin$, $\log$ or a power of $e$ does. In $\dfrac{dy}{dx}+\sin y=0$ it is $y$ that sits inside, so the degree is 1.
:::

```ng-mnemonic
id: boss-and-its-power
title: Order and degree
trick: **Order = the boss; degree = the boss's power**
meaning: **Order:** the highest derivative present (the boss).
meaning: **Degree:** the power of that highest derivative, once the equation is a polynomial in derivatives. If it is not ($\sin y'$, $e^{y''}$), the degree is not defined.
prompt: How do you read the order and the degree of a differential equation?
```

```ng-fill
id: fill-order-degree
title: Order and degree
cols: Equation | Order | Degree
row: $\tfrac{d^2y}{dx^2}+5\left(\tfrac{dy}{dx}\right)^3=0$ | [[2]] | [[1]]
row: $\left(\tfrac{dy}{dx}\right)^2+y=x$ | [[1]] | [[2]]
row: $\left(\tfrac{d^2y}{dx^2}\right)^3+\left(\tfrac{dy}{dx}\right)^4+y=0$ | [[2]] | [[3]]
row: $\tfrac{dy}{dx}+\sin\left(\tfrac{dy}{dx}\right)=0$ | [[1]] | [[not defined]]
row: $\tfrac{dy}{dx}+\cos y=0$ | [[1]] | [[1]]
```

**In one breath:** Order is the highest derivative. Degree is its power after roots and fractions are cleared, if the equation is a polynomial in derivatives at all.

## Is this a solution? Put it back

*NCERT 9.3 · Examples 2, 3, 19 · Exercise 9.2*

An answer to $x^2=9$ is checked by putting it back. A solution of a differential equation is checked the same way: differentiate it, put everything in, and see whether both sides agree.

:::skeleton Worked example: verify a solution (2 marks)
*Verify that $y=Ax^2+\dfrac Bx$ is a solution of $x^2\dfrac{d^2y}{dx^2}=2y$ for $x\ne0$.*

$\dfrac{dy}{dx}=2Ax-\dfrac{B}{x^2}$, and $\dfrac{d^2y}{dx^2}=2A+\dfrac{2B}{x^3}$ [1]

LHS $=x^2\left(2A+\dfrac{2B}{x^3}\right)=2\left(Ax^2+\dfrac Bx\right)=2y=$ RHS. Verified. [1]
:::

If the relation is [[implicit|implicit-function]], do not solve for $y$. Differentiate as it stands. For $y^2=x^2+Cx$ we get $2y\dfrac{dy}{dx}=2x+C$. Multiply by $x$ and use $Cx=y^2-x^2$: the constant goes, and $2xy\dfrac{dy}{dx}=x^2+y^2$ is left.

:::tip One value is not a proof
$y=x$ satisfies $\dfrac{dy}{dx}=x$ at $x=1$ only. A solution must obey the equation at *every* $x$ in its interval.
:::

```ng-video
id: video-verify
title: Test five candidates by putting them back
youtube: https://www.youtube.com/watch?v=KZqg4L--YC0
channel: Khan Academy
note: Before each verdict, pause and do the substitution yourself on paper.
```

```ng-fill
id: fill-verify
title: Does it obey the rule?
cols: Function | Equation | Verdict
row: $y=e^{3x}$ | $y'=3y$ | [[yes]]
row: $y=\sin2x$ | $y''=-4y$ | [[yes]]
row: $y=x^2$ | $xy'=y$ | [[no: $2x^2\ne x^2$]]
row: $y=5x$ | $xy'=y$ | [[yes]]
```

**In one breath:** Differentiate the function as often as the order says, substitute, and show LHS = RHS for every $x$.

## A family of curves, and one of them

*NCERT 9.3 · Exercise 9.2, Q 11, 12*

Integrating brings in a constant, and every value of it is allowed. So the [[**general solution**|general-solution]] is a whole family. It has as many [[arbitrary constants|arbitrary-constant]] as the order. A [[**particular solution**|particular-solution]] has none: a given point, the [[initial condition|initial-condition]], has chosen one curve.

```ng-figure
id: ch09-family
title: The family of dy/dx = x − y
svg: <svg viewBox="0 0 320 236" role="img" aria-label="Several curves of one family closing in on a dashed straight line; the one through (0, 2) is gold" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M19.6,166L298,166" stroke-opacity="0.5"/><path d="M66,226.8L66,18.8" stroke-opacity="0.5"/><path d="M64.8,231.3L68.6,227.1L72.4,223.1L76.2,219.2L80,215.4L83.8,211.7L87.6,208.2L91.4,204.7L95.2,201.3L98.9,198L102.7,194.7L106.5,191.6L110.3,188.5L114.1,185.4L117.9,182.5L121.7,179.5L125.5,176.7L129.3,173.9L133,171.1L136.8,168.4L140.6,165.7L144.4,163L148.2,160.4L152,157.8L155.8,155.3L159.6,152.7L163.4,150.3L167.2,147.8L170.9,145.3L174.7,142.9L178.5,140.5L182.3,138.1L186.1,135.8L189.9,133.4L193.7,131.1L197.5,128.8L201.3,126.5L205,124.2L208.8,121.9L212.6,119.7L216.4,117.4L220.2,115.2L224,112.9L227.8,110.7L231.6,108.5L235.4,106.3L239.1,104.1L242.9,101.9L246.7,99.7L250.5,97.5L254.3,95.4L258.1,93.2L261.9,91L265.7,88.9L269.5,86.7L273.3,84.6L277,82.4L280.8,80.3L284.6,78.1L288.4,76L292.2,73.8" class="u" stroke-width="2.4"/><path d="M45.7,163.8L49.8,164.6L53.9,165.3L58,165.7L62.1,165.9L66.2,166L70.3,165.9L74.5,165.7L78.6,165.3L82.7,164.8L86.8,164.2L90.9,163.4L95,162.6L99.1,161.7L103.2,160.6L107.3,159.5L111.4,158.3L115.5,157L119.7,155.7L123.8,154.3L127.9,152.9L132,151.3L136.1,149.8L140.2,148.2L144.3,146.5L148.4,144.8L152.5,143.1L156.6,141.3L160.7,139.5L164.8,137.6L168.9,135.8L173.1,133.9L177.2,132L181.3,130L185.4,128L189.5,126.1L193.6,124.1L197.7,122L201.8,120L205.9,117.9L210,115.9L214.1,113.8L218.2,111.7L222.4,109.6L226.5,107.5L230.6,105.3L234.7,103.2L238.8,101L242.9,98.9L247,96.7L251.1,94.6L255.2,92.4L259.3,90.2L263.4,88L267.6,85.8L271.7,83.6L275.8,81.4L279.9,79.2L284,77L288.1,74.8L292.2,72.6" class="u" stroke-width="2.4"/><path d="M45.7,118.4L49.8,122.3L53.9,125.8L58,129L62.1,131.7L66.2,134.1L70.3,136.2L74.5,138L78.6,139.5L82.7,140.8L86.8,141.8L90.9,142.6L95,143.2L99.1,143.6L103.2,143.8L107.3,143.8L111.4,143.7L115.5,143.4L119.7,143L123.8,142.5L127.9,141.8L132,141.1L136.1,140.2L140.2,139.3L144.3,138.2L148.4,137.1L152.5,135.9L156.6,134.6L160.7,133.2L164.8,131.8L168.9,130.4L173.1,128.8L177.2,127.3L181.3,125.6L185.4,124L189.5,122.3L193.6,120.5L197.7,118.7L201.8,116.9L205.9,115.1L210,113.2L214.1,111.3L218.2,109.4L222.4,107.4L226.5,105.4L230.6,103.5L234.7,101.4L238.8,99.4L242.9,97.4L247,95.3L251.1,93.2L255.2,91.1L259.3,89.1L263.4,86.9L267.6,84.8L271.7,82.7L275.8,80.5L279.9,78.4L284,76.2L288.1,74.1L292.2,71.9" class="u" stroke-width="2.4"/><path d="M63.1,65L66.9,71.5L70.7,77.4L74.6,82.8L78.4,87.8L82.2,92.2L86,96.3L89.8,100L93.6,103.3L97.5,106.2L101.3,108.9L105.1,111.2L108.9,113.2L112.7,115L116.6,116.6L120.4,117.9L124.2,119L128,119.8L131.8,120.5L135.6,121.1L139.5,121.4L143.3,121.6L147.1,121.6L150.9,121.5L154.7,121.3L158.6,121L162.4,120.5L166.2,120L170,119.3L173.8,118.6L177.6,117.7L181.5,116.8L185.3,115.8L189.1,114.8L192.9,113.6L196.7,112.4L200.6,111.2L204.4,109.9L208.2,108.5L212,107.1L215.8,105.7L219.7,104.2L223.5,102.6L227.3,101.1L231.1,99.5L234.9,97.8L238.7,96.2L242.6,94.5L246.4,92.8L250.2,91L254,89.3L257.8,87.5L261.7,85.7L265.5,83.8L269.3,82L273.1,80.1L276.9,78.3L280.7,76.4L284.6,74.5L288.4,72.5L292.2,70.6" class="u" stroke-width="2.4"/><path d="M37,214L292.2,73.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M54.4,87.1L58.4,92.7L62.3,97.8L66.3,102.3L70.3,106.4L74.2,110.1L78.2,113.5L82.1,116.4L86.1,119L90.1,121.3L94,123.3L98,125.1L102,126.5L105.9,127.7L109.9,128.7L113.8,129.5L117.8,130.1L121.8,130.5L125.7,130.8L129.7,130.8L133.7,130.8L137.6,130.6L141.6,130.2L145.6,129.8L149.5,129.2L153.5,128.5L157.4,127.7L161.4,126.8L165.4,125.9L169.3,124.8L173.3,123.7L177.3,122.5L181.2,121.3L185.2,119.9L189.2,118.6L193.1,117.1L197.1,115.7L201,114.1L205,112.6L209,111L212.9,109.3L216.9,107.6L220.9,105.9L224.8,104.2L228.8,102.4L232.7,100.6L236.7,98.8L240.7,96.9L244.6,95L248.6,93.1L252.6,91.2L256.5,89.3L260.5,87.3L264.5,85.4L268.4,83.4L272.4,81.4L276.3,79.4L280.3,77.4L284.3,75.3L288.2,73.3L292.2,71.3" stroke="#E0B400" stroke-width="3"/><circle cx="66" cy="102" r="4.5" fill="currentColor" stroke="none"/><text x="298" y="182" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="52" y="26" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y</text></svg>
caption: The curves y = x − 1 + Ce⁻ˣ. The dashed line is the member with C = 0.
part: 66, 102 | The given point (0, 2) | It fixes C = 3 and picks the gold curve.
part: 124, 178 | C = −1 | A member that comes up from below the line.
part: 257, 92 | Old age | As x grows, Ce⁻ˣ dies away and every member closes in on the line y = x − 1.
```

A third-order equation needs three facts to fix its three constants. Its particular solution has none left. Both counts are favourite 1-mark questions.

```ng-graph
id: graph-solution-family
title: One equation, a family of curves
x: x | -3 | 3
y: height y | -6 | 6
curve: y = C·e^(kx) | C*exp(k*x)
slider: C | constant $C$ | -3 | 3 | 0.5 | 1
slider: k | $k$ | -1 | 1 | 0.25 | 0.5
preset: through (0, 1) | C=1
preset: through (0, −2) | C=-2
note: Every curve satisfies $\dfrac{dy}{dx}=ky$: that is the general solution. A given point such as $y(0)=1$ fixes $C$ and picks one curve: the particular solution.
```

```ng-fill
id: fill-constants
title: How many constants?
cols: Equation of order | General solution | Particular solution
row: 1 | [[1]] | [[0]]
row: 2 | [[2]] | [[0]]
row: 4 | [[4]] | [[0]]
```

**In one breath:** The general solution is the family, with one constant for each order. A condition picks one member, and no constant is left.

## Each variable to its own side

*NCERT 9.4.1 · Examples 4 to 6 · Exercise 9.3, Q 1 to 14*

If $\dfrac{dy}{dx}$ is a function of $x$ times a function of $y$, move all the $y$ to $dy$ and all the $x$ to $dx$. Then [[integrate|integration]] both sides. The [[variables are separable|variables-separable]].

:::formula Variable separable
$$\begin{aligned}f(y)\,dy&=g(x)\,dx\\\Rightarrow\ \int f(y)\,dy&=\int g(x)\,dx+C\end{aligned}$$
:::

:::skeleton Worked example: general solution (3 marks)
*Solve $x\sqrt{1+y^2}\,dx+y\sqrt{1+x^2}\,dy=0$.*

Divide by $\sqrt{1+x^2}\,\sqrt{1+y^2}$:

$$\frac{y\,dy}{\sqrt{1+y^2}}=-\frac{x\,dx}{\sqrt{1+x^2}}$$

One mark for separating. Integrate both sides:

$$\sqrt{1+y^2}=-\sqrt{1+x^2}+C$$

One and a half marks. So $\boxed{\sqrt{1+x^2}+\sqrt{1+y^2}=C}$ [½]
:::

:::skeleton Worked example: particular solution (3 marks)
*Find the particular solution of $\dfrac{dy}{dx}=-6xy^2$, given $y=\dfrac15$ when $x=1$.*

Separate: $-\dfrac{dy}{y^2}=6x\,dx$ [1]

Integrate: $\dfrac1y=3x^2+C$ [1]

$x=1$, $y=\dfrac15$ gives $5=3+C$, so $C=2$ and $\boxed{y=\dfrac{1}{3x^2+2}}$ [1]
:::

:::tip Factor first
$1+x+y+xy$ does not look separable. It is $(1+x)(1+y)$. Look for a common factor before you give up. $\dfrac{dy}{dx}=x+y$ has none: it needs another method.
:::

```ng-video
id: video-separable
title: Separate, integrate, use the condition
youtube: https://www.youtube.com/watch?v=DL-ozRGDlkY
channel: Khan Academy
note: The curve in the video must pass through $(0, 1)$. When the variables are separated, pause and finish the integration on paper yourself.
```

```ng-numerical
id: num-separable-value
title: Separate, then use the condition
question: Solve $\dfrac{dy}{dx}=-{{2*a:0}}xy^2$, given $y=\dfrac{1}{ {{c}} }$ when $x=0$. What is $\dfrac1y$ when $x={{b}}$?
var: a | 1 | 5 | 1
var: c | 2 | 7 | 1
var: b | 1 | 4 | 1
answer: a*b^2+c
dp: 0
tol: 1
step: Separate: $-\dfrac{dy}{y^2}={{2*a:0}}x\,dx$.
step: Integrate: $\dfrac1y={{a}}x^2+C$. At $x=0$: $C={{c}}$.
step: At $x={{b}}$: $\dfrac1y={{a}}\times{{b^2:0}}+{{c}}=$ **{{a*b^2+c:0}}**
```

**In one breath:** All $y$ with $dy$, all $x$ with $dx.$ Integrate both sides, one constant, then the condition.

## The constant, and a solution you can lose

*NCERT 9.4.1 · used in Example 9 and Exercise 9.3, Q 3, 7, 8*

Solve $\dfrac{dy}{dx}=y$ slowly, once.

$$\begin{aligned}\log|y|&=x+c\\|y|&=e^c\,e^x\\y&=\pm e^c\,e^x\end{aligned}$$

Now $\pm e^c$ is just some number, so call it $C$: $y=Ce^x$. That is why the [[logarithm]] and the modulus vanish in one line.

But $e^c$ is never 0. We divided by $y$, so we threw away the case $y=0$. Is it a solution? Put it back: slope 0 and height 0. Yes. Allowing $C=0$ brings it home.

:::tip When both sides are logs
Write the constant as $\log C$. Then $\log|y|=\log|x|+\log C$ becomes $y=Cx$ at once.
:::

:::tip One constant, at the right moment
Add $C$ in the line where you integrate. From $\dfrac1y=x+C$ comes $y=\dfrac{1}{x+C}$. Adding it at the end, $y=\dfrac1x+C$, is a different and wrong family.
:::

```ng-fill
id: fill-lost-solution
title: What did you divide by?
cols: Equation | Divided by | Solution to check
row: $\tfrac{dy}{dx}=y^2$ | [[$y^2$]] | [[$y=0$, not in $y=\tfrac{-1}{x+C}$]]
row: $\tfrac{dy}{dx}=2xy$ | [[$y$]] | [[$y=0$, inside $y=Ce^{x^2}$]]
row: $\tfrac{dy}{dx}=1+y^2$ | [[$1+y^2$]] | [[none: it is never 0]]
```

**In one breath:** $\pm e^c$ becomes one constant $C$. After dividing by something in $y,$ ask whether it could be zero.

## A curve from its slope

*NCERT Examples 7, 8, 13, 18 · Exercise 9.3, Q 15 to 18*

"The slope of the tangent at $(x,y)$ is …" is already a differential equation. Write $\dfrac{dy}{dx}=$ in front of it. A harder question describes the tangent in words, and you must find its slope first.

```ng-figure
id: ch09-tangent-halves
title: A tangent cut into two equal halves
svg: <svg viewBox="0 0 320 220" role="img" aria-label="The curve xy = 6 with a tangent whose two halves, from P to each axis, are equal" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M28,196L304,196" stroke-opacity="0.5"/><path d="M40,206.4L40,11.4" stroke-opacity="0.5"/><path d="M74.4,14.6L78,31.9L81.7,46.2L85.3,58.2L88.9,68.4L92.5,77.2L96.2,84.9L99.8,91.6L103.4,97.6L107,102.9L110.7,107.7L114.3,112L117.9,115.9L121.5,119.5L125.2,122.7L128.8,125.7L132.4,128.5L136.1,131L139.7,133.4L143.3,135.6L146.9,137.6L150.6,139.6L154.2,141.4L157.8,143L161.4,144.6L165.1,146.1L168.7,147.5L172.3,148.8L175.9,150.1L179.6,151.3L183.2,152.4L186.8,153.5L190.5,154.5L194.1,155.5L197.7,156.4L201.3,157.3L205,158.2L208.6,159L212.2,159.8L215.8,160.5L219.5,161.2L223.1,161.9L226.7,162.6L230.3,163.2L234,163.8L237.6,164.4L241.2,165L244.9,165.5L248.5,166.1L252.1,166.6L255.7,167.1L259.4,167.6L263,168L266.6,168.5L270.2,168.9L273.9,169.3L277.5,169.7L281.1,170.1L284.7,170.5L288.4,170.9L292,171.2" class="u" stroke-width="2.4"/><path d="M40,40L200,196" stroke-width="2"/><circle cx="120" cy="118" r="4.5" fill="#E0B400" stroke="none"/><path d="M74,83L86,75" stroke="#E0B400" stroke-width="2.4"/><path d="M154,161L166,153" stroke="#E0B400" stroke-width="2.4"/><text x="32" y="45" text-anchor="end" font-size="13" fill="currentColor" stroke="none">2k</text><text x="200" y="213" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2h</text><text x="130" y="112" text-anchor="start" font-size="13" fill="currentColor" stroke="none">P(h, k)</text><text x="32" y="211" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="278" y="156.9" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">xy = 6</text></svg>
caption: P is the middle of the piece of tangent between the axes. Which curve does this at every point?
part: 60, 60 | Upper half | It ends on the y-axis at height 2k, because P is the midpoint.
part: 180, 177 | Lower half | It ends on the x-axis at 2h, twice as far out as P.
part: 240, 165 | The curve | xy = C: the same at every one of its points.
```

:::skeleton Worked example: a curve from a tangent (3 marks)
*The piece of every tangent between the axes is bisected at the point of contact. Find the curve through $(2,3)$ with this property.*

If $P$ is $(x,y)$, the tangent meets the axes at $(2x,0)$ and $(0,2y)$. Its slope is $-\dfrac{2y}{2x}$, so $\dfrac{dy}{dx}=-\dfrac yx$ [1]

$\dfrac{dy}{y}=-\dfrac{dx}{x}$, so $\log|y|=-\log|x|+\log C$ and $xy=C$ [1]

Through $(2,3)$: $C=6$. The curve is $\boxed{xy=6}$ [1]
:::

```ng-draw
id: draw-tangent-halves
title: Draw the curve, the tangent and its equal halves
svg: ref: notes#ch09-tangent-halves
time: 4
```

```ng-fill
id: fill-slope-words
title: From words to a slope
cols: At every point $(x,y)$ | The equation
row: slope is the sum of the coordinates | [[$\tfrac{dy}{dx}=x+y$]]
row: slope is twice that of the line from the origin | [[$\tfrac{dy}{dx}=\tfrac{2y}{x}$]]
row: the normal passes through the origin | [[$\tfrac{dy}{dx}=-\tfrac xy$]]
row: slope times ordinate equals abscissa | [[$y\tfrac{dy}{dx}=x$]]
```

**In one breath:** Turn the sentence about the tangent into $\dfrac{dy}{dx}$, solve, and let the given point fix $C$.

## Equal times, equal ratios

*NCERT Example 9 · Exercise 9.3, Q 19 to 22*

"Rate proportional to the amount" means $\dfrac{dN}{dt}=kN$. Separate and you get $N=N_0e^{kt}$. If $k>0$ it is [[growth|exponential-growth]]; if $k<0$, [[decay|exponential-decay]]. What does it look like? In equal times, the amount is multiplied by the *same number*.

```ng-figure
id: ch09-halving
title: A medicine leaving the blood
svg: <svg viewBox="0 0 320 200" role="img" aria-label="Amount against time: 120, 60, 30, 15 at equal steps of 3 hours" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,176L304,176" stroke-opacity="0.5"/><path d="M44,182L44,15.2" stroke-opacity="0.5"/><rect x="39" y="32" width="10" height="144" class="uf" fill-opacity="0.3" stroke="none"/><rect x="99" y="104" width="10" height="72" class="uf" fill-opacity="0.3" stroke="none"/><rect x="159" y="140" width="10" height="36" class="uf" fill-opacity="0.3" stroke="none"/><rect x="219" y="158" width="10" height="18" class="uf" fill-opacity="0.3" stroke="none"/><path d="M44,32L48.2,38.8L52.4,45.3L56.6,51.5L60.8,57.4L65,63L69.2,68.4L73.4,73.5L77.6,78.3L81.8,83L86,87.4L90.2,91.6L94.4,95.6L98.6,99.4L102.8,103L107,106.5L111.2,109.7L115.4,112.9L119.6,115.9L123.8,118.7L128,121.4L132.2,124L136.4,126.5L140.6,128.8L144.8,131.1L149,133.2L153.2,135.2L157.4,137.1L161.6,139L165.8,140.7L170,142.4L174.2,144L178.4,145.5L182.6,147L186.8,148.3L191,149.6L195.2,150.9L199.4,152.1L203.6,153.2L207.8,154.3L212,155.3L216.2,156.3L220.4,157.2L224.6,158.1L228.8,159L233,159.8L237.2,160.5L241.4,161.3L245.6,162L249.8,162.6L254,163.3L258.2,163.9L262.4,164.4L266.6,165L270.8,165.5L275,166L279.2,166.5L283.4,166.9L287.6,167.4L291.8,167.8L296,168.2" class="u" stroke-width="2.4"/><circle cx="44" cy="32" r="4" fill="#E0B400" stroke="none"/><text x="54" y="26" text-anchor="start" font-size="13" fill="currentColor" stroke="none">120</text><text x="44" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><circle cx="104" cy="104" r="4" fill="#E0B400" stroke="none"/><text x="113" y="98" text-anchor="start" font-size="13" fill="currentColor" stroke="none">60</text><text x="104" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3</text><circle cx="164" cy="140" r="4" fill="#E0B400" stroke="none"/><text x="173" y="134" text-anchor="start" font-size="13" fill="currentColor" stroke="none">30</text><text x="164" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">6</text><circle cx="224" cy="158" r="4" fill="#E0B400" stroke="none"/><text x="233" y="152" text-anchor="start" font-size="13" fill="currentColor" stroke="none">15</text><text x="224" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">9</text><text x="292" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">hours</text><text x="48" y="12" text-anchor="start" font-size="13" fill="currentColor" stroke="none">mg in the blood</text></svg>
caption: Every 3 hours the amount halves, wherever you start counting. That time is the half-life.
part: 44, 104 | 120 mg at the start | Large amount, so it leaves fast.
part: 104, 141 | Half | 60 mg after 3 hours.
part: 164, 159 | Half again | 30 mg, not zero, after 6 hours.
```

:::skeleton Worked example: decay without a calculator (3 marks)
*A medicine leaves the blood at a rate proportional to the amount present. 120 mg falls to 90 mg in 2 hours. How much is left after 6 hours?*

$\dfrac{dN}{dt}=-kN$ gives $N=120e^{-kt}$ [1]

At $t=2$: $90=120e^{-2k}$, so $e^{-2k}=\dfrac34$ [1]

At $t=6$: $N=120\left(e^{-2k}\right)^3=120\times\dfrac{27}{64}$, so $\boxed{N\approx50.6\text{ mg}}$ [1]
:::

You never needed $k$ itself. Money in a bank that adds interest at every instant behaves the same way: at 8 % a year $\dfrac{dP}{dt}=\dfrac{8P}{100}$, and it doubles in about 8.7 years, since $e^{0.08t}=2$ there.

:::tip A balloon is not growth
"Volume changes at a constant rate" means $\dfrac{dV}{dt}=k$, not $kV$. Then $V=kt+C$, and only after that put $V=\dfrac43\pi r^3$.
:::

```ng-numerical
id: num-growth-triple
title: Growth problem
question: A bacteria culture grows at a rate proportional to the number present. It doubles in {{T}} hours. In how many hours will it become three times the original number?
var: T | 2 | 8 | 1
answer: T*ln(3)/ln(2)
unit: hours
dp: 2
step: $\dfrac{dN}{dt}=kN\Rightarrow\log N=kt+C\Rightarrow N=N_0e^{kt}$
step: $N=2N_0$ at $t={{T}}$: $k=\dfrac{\log2}{\,{{T}}\,}$
step: $N=3N_0$: $t=\dfrac{\log3}{k}=\dfrac{\,{{T}}\log3}{\log2}=$ **{{T*ln(3)/ln(2):2}} hours**
```

**In one breath:** Rate proportional to amount gives $N=N_0e^{kt}$. Equal times multiply the amount by equal ratios.

## The gap that closes

*Beyond the book's examples; the same method, and a favourite of case questions*

Hot tea does not cool to zero. It cools to the room. What shrinks is the *gap* between the tea and the room, at a rate proportional to the gap. This is [[Newton's law of cooling|newtons-law-of-cooling]].

:::formula Newton's law of cooling
$$\begin{aligned}\frac{dT}{dt}&=-k(T-T_0)\\\Rightarrow\ T-T_0&=Ce^{-kt}\end{aligned}$$
$T_0$ is the temperature of the room. It never changes.
:::

<figure class="fig" id="ch09-cooling">
<svg viewBox="0 0 320 214" role="img" aria-label="A cup cooling from 90 to a room at 30 degrees; the gaps 60, 40, 26.7, 17.8 each two thirds of the one before" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M48,190L313.2,190" stroke-opacity="0.5"/><path d="M48,193.7L48,16.1" stroke-opacity="0.5"/><path d="M48,153L313.2,153" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M48,42L52.4,44.5L56.7,46.9L61.1,49.3L65.5,51.6L69.8,53.9L74.2,56.1L78.6,58.3L82.9,60.4L87.3,62.5L91.7,64.5L96,66.5L100.4,68.5L104.8,70.4L109.2,72.2L113.5,74L117.9,75.8L122.3,77.5L126.6,79.2L131,80.9L135.4,82.5L139.7,84.1L144.1,85.6L148.5,87.2L152.8,88.6L157.2,90.1L161.6,91.5L165.9,92.9L170.3,94.2L174.7,95.5L179,96.8L183.4,98.1L187.8,99.3L192.1,100.5L196.5,101.7L200.9,102.9L205.2,104L209.6,105.1L214,106.2L218.4,107.2L222.7,108.2L227.1,109.2L231.5,110.2L235.8,111.2L240.2,112.1L244.6,113L248.9,113.9L253.3,114.8L257.7,115.7L262,116.5L266.4,117.3L270.8,118.1L275.1,118.9L279.5,119.7L283.9,120.4L288.2,121.2L292.6,121.9L297,122.6L301.3,123.3L305.7,123.9L310.1,124.6" class="u" stroke-width="2.4"/><path d="M48,42L48,153" stroke="#E0B400" stroke-width="3"/><text x="56" y="102.5" text-anchor="start" font-size="13" fill="currentColor" stroke="none">60</text><text x="48" y="206" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><path d="M126,79L126,153" stroke="#E0B400" stroke-width="3"/><text x="134" y="121" text-anchor="start" font-size="13" fill="currentColor" stroke="none">40</text><text x="126" y="206" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">5</text><path d="M204,103.7L204,153" stroke="#E0B400" stroke-width="3"/><text x="212" y="133.3" text-anchor="start" font-size="13" fill="currentColor" stroke="none">26.7</text><text x="204" y="206" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">10</text><path d="M282,120.1L282,153" stroke="#E0B400" stroke-width="3"/><text x="290" y="141.6" text-anchor="start" font-size="13" fill="currentColor" stroke="none">17.8</text><text x="282" y="206" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">15</text><text x="42" y="47" text-anchor="end" font-size="13" fill="currentColor" stroke="none">90</text><text x="42" y="158" text-anchor="end" font-size="13" fill="currentColor" stroke="none">30</text><text x="244.6" y="170" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">room 30 °C</text><text x="305" y="206" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">min</text></svg>
<figcaption>Room 30 °C. The gold gaps are 60, 40, 26.7, 17.8: each is two thirds of the one before.</figcaption>
</figure>

:::skeleton Worked example: a cup of tea (3 marks)
*Tea at 90 °C stands in a room at 30 °C. After 5 minutes it is at 70 °C. What is its temperature after 10 minutes?*

$\dfrac{dT}{T-30}=-k\,dt$ gives $T-30=Ce^{-kt}$, and $C=60$ [1½]

At $t=5$: $40=60e^{-5k}$, so $e^{-5k}=\dfrac23$ [½]

At $t=10$: $T-30=60\left(\dfrac23\right)^2=\dfrac{80}{3}$, so $\boxed{T\approx56.7\ ^\circ\text{C}}$ [1]
:::

It fell 20 degrees in the first five minutes and only 13.3 in the next five. The temperature does not fall by equal steps, nor by equal ratios. Only the gap does.

```ng-video
id: video-cooling
title: Separating the law of cooling
youtube: https://www.youtube.com/watch?v=IICR-w1jYcA
channel: Khan Academy
note: Pause when the law is written. Separate and integrate on paper, then compare your general solution with the one in the video.
```

```ng-numerical
id: num-cooling
title: The gap after two equal times
question: Soup at {{r+g}} °C is left in a room at {{r}} °C. After 10 minutes it is at {{r+g*p/10:1}} °C. Find its temperature after 20 minutes, in °C.
var: r | 20 | 30 | 1
var: g | 40 | 60 | 10
var: p | 5 | 8 | 1
answer: r+g*p^2/100
dp: 1
step: The gap at the start is {{g}}, and after 10 minutes it is {{g*p/10:1}}. The ratio is {{p/10:1}}.
step: $T-{{r}}={{g}}e^{-kt}$ with $e^{-10k}={{p/10:1}}$.
step: After 20 minutes the gap is ${{g}}\times({{p/10:1}})^2={{g*p^2/100:1}}$, so $T=$ **{{r+g*p^2/100:1}} °C**
```

**In one breath:** Write the law for the gap $T-T_0$. The gap decays; the room temperature is added back at the end.

## The same slope along every ray

*NCERT 9.4.2, the test · Exercise 9.4, Q 17*

$\dfrac{dy}{dx}=\dfrac{y^2-x^2}{2xy}$ will not separate. But try it at $(1,2)$, $(2,4)$ and $(3,6)$. The slope is 0.75 each time. On a ray through the [[origin]] $\dfrac yx$ does not change, and here the slope depends on nothing else.

<figure class="fig" id="ch09-rays">
<svg viewBox="0 0 320 224" role="img" aria-label="Three circles through O touching the y-axis, cut by one ray; the three tangents on the ray are parallel" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,112L310,112" stroke-opacity="0.5"/><path d="M34,218L34,6" stroke-opacity="0.5"/><circle cx="70" cy="112" r="36" class="u" stroke-width="2.4"/><circle cx="102" cy="112" r="68" class="u" stroke-width="2.4"/><circle cx="138" cy="112" r="104" class="u" stroke-width="2.4"/><path d="M34,112L200.2,8.1" stroke="#E0B400" stroke-width="2.4"/><path d="M68.7,71.3L102.9,88" stroke-width="2.6"/><circle cx="85.8" cy="79.6" r="3.5" fill="currentColor" stroke="none"/><path d="M114.7,42.6L148.9,59.2" stroke-width="2.6"/><circle cx="131.8" cy="50.9" r="3.5" fill="currentColor" stroke="none"/><path d="M166.5,10.2L200.7,26.9" stroke-width="2.6"/><circle cx="183.6" cy="18.5" r="3.5" fill="currentColor" stroke="none"/><text x="26" y="127" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="304" y="128" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="24" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y</text></svg>
<figcaption>Three solutions of this equation, circles through O. One ray cuts them all at the same slope.</figcaption>
</figure>

Such an equation is [[**homogeneous**|homogeneous-differential-equation]]. Its solution curves are enlargements of one another. The test says exactly this: go $\lambda$ times as far out, and nothing changes.

:::formula The test for homogeneous
$\dfrac{dy}{dx}=F(x,y)$ is homogeneous if $F(\lambda x,\lambda y)=F(x,y)$, for every $\lambda\ne0$.
:::

:::tip Function or equation?
$x^2+3xy$ is a homogeneous *function* of degree 2, because $\lambda^2$ comes out. For the *equation*, $F$ must have degree 0. So top and bottom must be homogeneous of the *same* degree.
:::

```ng-fill
id: fill-is-homogeneous
title: Homogeneous or not?
cols: $\tfrac{dy}{dx}=$ | Verdict | Why
row: $\tfrac{x^2+xy}{y^2}$ | [[yes]] | [[degree 2 over 2]]
row: $\tfrac{x^2+y}{xy}$ | [[no]] | [[$y$ has degree 1]]
row: $\tfrac yx+\sin\tfrac yx$ | [[yes]] | [[only $\tfrac yx$]]
row: $\sin x+\cos y$ | [[no]] | [[$\lambda$ stays inside]]
```

**In one breath:** Homogeneous means the slope depends only on $\dfrac yx$: the same all along a ray. Replace $x,y$ by $\lambda x,\lambda y$ and $\lambda$ must cancel.

## Put y = vx, and it separates

*NCERT 9.4.2 · Examples 11, 13 · Exercise 9.4*

Since only $\dfrac yx$ matters, give it a name: $v=\dfrac yx.$ Then $y=vx$ is a product, and the [[product rule|product-rule]] gives its derivative.

:::formula Homogeneous equation
Put $y=vx$, so $\dfrac{dy}{dx}=v+x\dfrac{dv}{dx}$

The equation becomes separable in $v$ and $x$.
:::

:::skeleton Worked example: a polynomial one (3 marks)
*Solve $2xy\dfrac{dy}{dx}=x^2+3y^2$.*

$\dfrac{dy}{dx}=\dfrac{x^2+3y^2}{2xy}$. Top and bottom have degree 2, so it is homogeneous [½]

Put $y=vx$: $v+x\dfrac{dv}{dx}=\dfrac{1+3v^2}{2v}$, so $\dfrac{2v\,dv}{1+v^2}=\dfrac{dx}{x}$ [1]

$\log(1+v^2)=\log|x|+\log C$, so $1+v^2=Cx$ [1]

Put $v=\dfrac yx$: $\boxed{x^2+y^2=Cx^3}$ [½]
:::

:::skeleton Worked example: a trigonometric one (3 marks)
*Solve $x\dfrac{dy}{dx}=y-x\tan\dfrac yx$.*

$\dfrac{dy}{dx}=\dfrac yx-\tan\dfrac yx$: only $\dfrac yx$, so homogeneous [½]

Put $y=vx$: $v+x\dfrac{dv}{dx}=v-\tan v$, so $\cot v\,dv=-\dfrac{dx}{x}$ [1]

$\log|\sin v|=-\log|x|+\log C$, so $x\sin v=C$ [1]

Replace $v$ by $\dfrac yx$: $\boxed{x\sin\dfrac yx=C}$ [½]
:::

:::tip Finish the substitution
The answer must be in $x$ and $y$. Leaving $v$ in the final line loses the last ½ mark.
:::

```ng-video
id: video-homogeneous
title: The substitution that makes it separable
youtube: https://www.youtube.com/watch?v=TI1yYO_8LoI
channel: Khan Academy India - English
note: Afterwards solve $\dfrac{dy}{dx}=\dfrac{x+y}{x}$ on paper with $y=vx$. You should reach $y=x\log\lvert x\rvert+Cx$.
```

```ng-steps
id: steps-homogeneous
title: Solving a homogeneous equation
step: Write it as $\dfrac{dy}{dx}=F(x,y)$ and show $F(\lambda x,\lambda y)=F(x,y)$: that line earns a mark.
step: Put $y=vx$, so $\dfrac{dy}{dx}=v+x\dfrac{dv}{dx}$.
step: Simplify: the equation becomes variable separable in $v$ and $x$.
step: Separate and integrate both sides.
step: Replace $v$ by $\dfrac yx$ and tidy up.
```

```ng-numerical
id: num-homogeneous-curve
title: Follow the curve to the next point
question: A curve with $y>0$ satisfies $\dfrac{dy}{dx}=\dfrac{x^2+y^2}{xy}$ and passes through $(1, {{a}})$. Find $y$ when $x={{b}}$.
var: a | 1 | 4 | 1
var: b | 2 | 6 | 1
answer: b*sqrt(2*ln(b)+a^2)
dp: 2
step: Homogeneous, so put $y=vx$: $v+x\dfrac{dv}{dx}=\dfrac{1+v^2}{v}$, which gives $v\,dv=\dfrac{dx}{x}$.
step: Integrate: $\dfrac{v^2}{2}=\log x+C$. At $x=1$, $v={{a}}$, so $C={{a^2/2:1}}$.
step: Put $v=\dfrac yx$ back: $y^2=x^2(2\log x+{{a^2:0}})$.
step: At $x={{b}}$: $y={{b}}\sqrt{2\log{{b}}+{{a^2:0}}}=$ **{{b*sqrt(2*ln(b)+a^2):2}}**
```

**In one breath:** Show it is homogeneous, put $y=vx$, let the lone $v$ cancel, separate, integrate, and put $\dfrac yx$ back.

## A curve that meets every ray alike

*NCERT Example 10 · Exercise 9.4, Q 3, 5, 11*

When a sum sits over a difference, the integral splits into an inverse tangent and a logarithm. Such answers look ugly. The curve is not.

:::skeleton Worked example: tan inverse and log together (5 marks)
*Solve $\dfrac{dy}{dx}=\dfrac{4x+y}{x-4y}$.*

Every term has degree 1, so it is homogeneous [1]

Put $y=vx$: $v+x\dfrac{dv}{dx}=\dfrac{4+v}{1-4v}$, so $x\dfrac{dv}{dx}=\dfrac{4(1+v^2)}{1-4v}$ [1]

Separate and split the left side [1]

$$\left(\frac{1}{1+v^2}-\frac{4v}{1+v^2}\right)dv=\frac{4\,dx}{x}$$

$\tan^{-1}v-2\log(1+v^2)=4\log|x|+C$ [1]

Put $v=\dfrac yx$. Since $x^2(1+v^2)=x^2+y^2$ [1]

$$\boxed{\tan^{-1}\frac yx=2\log(x^2+y^2)+C}$$
:::

Read the answer in words. The left side is the angle of the ray, and $x^2+y^2$ is the distance squared. Each time the angle grows by a fixed step, the distance is multiplied by a fixed ratio.

<figure class="fig" id="ch09-spiral">
<svg viewBox="0 0 320 216" role="img" aria-label="A spiral that crosses every ray from the centre at the same angle" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M170,108L272.2,49" stroke-opacity="0.5"/><path d="M170,108L170,7.7" stroke-opacity="0.5"/><path d="M170,108L67.8,49" stroke-opacity="0.5"/><path d="M170,108L67.8,167" stroke-opacity="0.5"/><path d="M170,108L170,208.3" stroke-opacity="0.5"/><path d="M170,108L272.2,167" stroke-opacity="0.5"/><path d="M179,108L179.2,107.3L179.2,106.5L179.3,105.8L179.3,105L179.2,104.2L179,103.4L178.8,102.6L178.5,101.8L178.2,101L177.7,100.3L177.3,99.5L176.7,98.8L176.1,98.1L175.4,97.4L174.6,96.8L173.8,96.3L172.9,95.8L172,95.3L171,95L170,94.7L168.9,94.4L167.8,94.3L166.7,94.3L165.5,94.3L164.4,94.4L163.2,94.6L162,95L160.8,95.4L159.7,95.9L158.5,96.5L157.4,97.3L156.4,98.1L155.3,99L154.4,100L153.5,101.2L152.6,102.4L151.9,103.7L151.3,105L150.7,106.5L150.3,108L149.9,109.6L149.7,111.2L149.6,112.9L149.7,114.6L149.9,116.3L150.2,118.1L150.7,119.8L151.3,121.6L152.1,123.3L153,125L154.1,126.6L155.3,128.2L156.7,129.7L158.2,131.2L159.9,132.5L161.6,133.7L163.6,134.8L165.6,135.8L167.8,136.6L170,137.2L172.3,137.7L174.8,138L177.2,138.2L179.8,138.1L182.3,137.8L184.9,137.3L187.5,136.6L190.1,135.7L192.7,134.5L195.2,133.2L197.6,131.6L199.9,129.7L202.2,127.7L204.3,125.5L206.3,123L208.1,120.4L209.7,117.5L211.1,114.5L212.3,111.3L213.3,108L214,104.5L214.5,101L214.7,97.3L214.5,93.5L214.1,89.7L213.4,85.9L212.4,82L211,78.2L209.3,74.4L207.3,70.7L204.9,67.1L202.2,63.7L199.2,60.4L195.9,57.2L192.2,54.3L188.3,51.6L184.1,49.2L179.6,47.1L174.9,45.3L170,43.9L164.9,42.8L159.6,42.1L154.1,41.9L148.6,42L142.9,42.7L137.3,43.7L131.6,45.3L125.9,47.3L120.3,49.8L114.8,52.8L109.5,56.3L104.3,60.3L99.4,64.8L94.8,69.7L90.5,75.1L86.5,80.9L82.9,87.1L79.8,93.7L77.2,100.7L75,108L73.5,115.6L72.5,123.4L72.1,131.5L72.3,139.7L73.2,148.1L74.8,156.5L77.1,164.9L80.1,173.3L83.8,181.6L88.3,189.7L93.5,197.6" class="u" stroke-width="2.4"/><path d="M150.6,132.4L189.4,142.1" stroke="#E0B400" stroke-width="3"/><circle cx="170" cy="137.2" r="3.2" fill="currentColor" stroke="none"/><path d="M218.2,102.6L207.2,64.1" stroke="#E0B400" stroke-width="3"/><circle cx="212.7" cy="83.3" r="3.2" fill="currentColor" stroke="none"/><path d="M111.8,52L84,80.7" stroke="#E0B400" stroke-width="3"/><circle cx="97.9" cy="66.3" r="3.2" fill="currentColor" stroke="none"/><path d="M70.8,142.9L81.8,181.3" stroke="#E0B400" stroke-width="3"/><circle cx="76.3" cy="162.1" r="3.2" fill="currentColor" stroke="none"/></svg>
<figcaption>The solution is a spiral. It crosses every ray at the same angle, as many snail shells nearly do.</figcaption>
</figure>

```ng-fill
id: fill-split-integral
title: Split it before you integrate
cols: Integral | Result
row: $\int\tfrac{dv}{1+v^2}$ | [[$\tan^{-1}v$]]
row: $\int\tfrac{v\,dv}{1+v^2}$ | [[$\tfrac12\log(1+v^2)$]]
row: $\int\tfrac{3-2v}{1+v^2}dv$ | [[$3\tan^{-1}v-\log(1+v^2)$]]
```

**In one breath:** Over $1+v^2$, a number gives $\tan^{-1}v$ and a $v$ gives a log. Combine the logs with $x^2(1+v^2)=x^2+y^2$.

## When x/y is inside

*NCERT Example 12 · Exercise 9.4, Q 10, 16*

If you see $e^{x/y}$, the natural name is $v=\dfrac xy$. Turn the equation over, and put $x=vy$ with $\dfrac{dx}{dy}=v+y\dfrac{dv}{dy}$.

:::skeleton Worked example: x = vy (3 marks)
*Solve $y\,dx=\left(x+ye^{-x/y}\right)dy$, given $x=0$ when $y=1$.*

$\dfrac{dx}{dy}=\dfrac xy+e^{-x/y}$: only $\dfrac xy$, so homogeneous [½]

Put $x=vy$: $v+y\dfrac{dv}{dy}=v+e^{-v}$, so $e^v\,dv=\dfrac{dy}{y}$ [1]

$e^v=\log|y|+C$, that is $e^{x/y}=\log|y|+C$ [1]

$x=0$, $y=1$: $C=1$, so $\boxed{e^{x/y}=1+\log|y|}$ [½]
:::

```ng-fill
id: fill-which-substitution
title: y = vx or x = vy?
cols: You see | Put
row: $\sin\tfrac yx$ | [[$y=vx$]]
row: $e^{x/y}$ | [[$x=vy$]]
row: $\log\tfrac xy$ with $dy$ in many terms | [[$x=vy$]]
row: $\tfrac{x^2+y^2}{xy}$ | [[$y=vx$ (either works)]]
```

**In one breath:** $\dfrac yx$ inside: $y=vx$. $\dfrac xy$ inside: turn the equation over and put $x=vy.$

## Make the left side one derivative

*NCERT 9.4.3, the method*

An equation is [[**linear**|linear-differential-equation]] when $y$ and $\dfrac{dy}{dx}$ appear only to the first power and never multiplied together: $\dfrac{dy}{dx}+Py=Q$, with $P$ and $Q$ functions of $x$ only.

Look at $x\dfrac{dy}{dx}+y=x^3$. The left side is already the derivative of $xy$. So in one step, $xy=\dfrac{x^4}{4}+C.$ Most equations are not so kind. But we may multiply the whole equation by some $g(x)$ and *make* it happen. We want

$$g\frac{dy}{dx}+gPy=\frac{d}{dx}(g\,y)=g\frac{dy}{dx}+\frac{dg}{dx}y$$

So we need $\dfrac{dg}{dx}=Pg$. That is separable, and $g=e^{\int P\,dx}$. This is the [[integrating factor|integrating-factor]].

:::formula Linear equation in y
Standard form: $\dfrac{dy}{dx}+Py=Q$

Integrating factor: $\text{I.F.}=e^{\int P\,dx}$

Solution:

$y\cdot(\text{I.F.})=\displaystyle\int Q\cdot(\text{I.F.})\,dx+C$
:::

:::tip Standard form first
The [[coefficient]] of $\dfrac{dy}{dx}$ must be 1 *before* you read $P$. In $x\dfrac{dy}{dx}+2y=x^2\log x$, $P$ is $\dfrac2x$, not 2.
:::

```ng-mnemonic
id: p-up-q-in
title: Linear equation dy/dx + Py = Q
trick: **P goes up, Q goes in**
meaning: **P goes up** into the power: I.F. $=e^{\int P\,dx}$.
meaning: **Q goes in** to the integral: $y\cdot(\text{I.F.})=\int Q\cdot(\text{I.F.})\,dx+C$.
meaning: First make the coefficient of $\dfrac{dy}{dx}$ equal to 1.
prompt: Where do P and Q go in the solution of a linear differential equation?
```

```ng-video
id: video-integrating-factor
title: Where the integrating factor comes from
youtube: https://www.youtube.com/watch?v=2H6BZHlD_3g
channel: Dr. Trefor Bazett
note: Watch for the moment the left side becomes one derivative of a product. Then write that single line on paper for $\dfrac{dy}{dx}+\dfrac yx=x^2$.
```

```ng-fill
id: fill-integrating-factors
title: P to integrating factor
cols: $P$ | I.F.
row: $\tfrac3x$ | [[$x^3$]]
row: $-\tfrac1x$ | [[$\tfrac1x$]]
row: $\cot x$ | [[$\sin x$]]
row: $-\tan x$ | [[$\cos x$]]
row: $\tfrac{2x}{1+x^2}$ | [[$1+x^2$]]
row: $\tfrac{1}{x\log x}$ | [[$\log x$]]
```

**In one breath:** Multiply by $e^{\int P\,dx}$ and the left side becomes the derivative of $y\times\text{I.F.}$ Then integrate once.

## A linear equation from start to finish

*NCERT Examples 14, 15, 17 · Exercise 9.5*

:::skeleton Worked example: particular solution (3 marks)
*Solve $\dfrac{dy}{dx}+y\cot x=2\cos x$, given $y=3$ when $x=\dfrac\pi2$.*

$P=\cot x$, $Q=2\cos x$. I.F. $=e^{\int\cot x\,dx}=e^{\log\sin x}=\sin x$ [1]

$y\sin x=\displaystyle\int2\sin x\cos x\,dx=\sin^2x+C$ [1]

$x=\dfrac\pi2$, $y=3$: $C=2$ [½]

$\boxed{y=\sin x+2\operatorname{cosec}x}$ [½]
:::

Now the opening puzzle, $\dfrac{dy}{dx}=x-y$ from $(0,2)$. Write it as $\dfrac{dy}{dx}+y=x$. Here $P=1$, so I.F. $=e^x$.

$$\begin{aligned}ye^x&=\int xe^x\,dx=(x-1)e^x+C\\y&=x-1+Ce^{-x}\end{aligned}$$

From $(0,2)$, $C=3$. At the lowest point the slope is 0, so $1=3e^{-x}$ and $x=\log3\approx1.10.$ There $y=\log3$ too, exactly on the line $y=x$, as the dashes promised.

:::tip Divide C as well
From $ye^x=(x-1)e^x+C$, every term is divided by $e^x$. Writing $y=x-1+C$ is the commonest slip in this method.
:::

```ng-steps
id: steps-linear
title: Solving a linear equation
step: Divide through so that the equation reads $\dfrac{dy}{dx}+Py=Q$; write down $P$ and $Q$.
step: Integrating factor: I.F. $=e^{\int P\,dx}$, simplified (for example $e^{\log x}=x$).
step: Write the solution: $y\cdot(\text{I.F.})=\int Q\cdot(\text{I.F.})\,dx+C$.
step: Integrate the right-hand side.
step: For a particular solution, use the given condition to find $C$.
```

```ng-derive
id: derive-linear-solve
title: Solve a linear equation
prompt: Solve $x\dfrac{dy}{dx}+y=x^3$, $x>0$.
time: 4
check: Standard form $\dfrac{dy}{dx}+\dfrac yx=x^2$; $P=\dfrac1x$, $Q=x^2$ | 0.5
check: I.F. $=e^{\int\frac1x dx}=e^{\log x}=x$ | 1
check: $y\cdot x=\displaystyle\int x^2\cdot x\,dx+C$ | 0.5
check: $xy=\dfrac{x^4}{4}+C$, that is $y=\dfrac{x^3}{4}+\dfrac Cx$ | 1
```

```ng-numerical
id: num-linear-value
title: Linear equation, particular value
question: Solve $x\dfrac{dy}{dx}+2y={{4*m:0}}x^2$ for $x>0$, given $y={{a}}$ when $x=1$. What is $y$ when $x={{b}}$?
var: m | 1 | 3 | 1
var: a | 4 | 8 | 1
var: b | 2 | 4 | 1
answer: m*b^2+(a-m)/b^2
dp: 2
step: Divide by $x$: $\dfrac{dy}{dx}+\dfrac2xy={{4*m:0}}x$, so $P=\dfrac2x$ and I.F. $=e^{2\log x}=x^2$.
step: $yx^2=\displaystyle\int{{4*m:0}}x^3\,dx={{m}}x^4+C$. At $x=1$, $y={{a}}$: $C={{a-m:0}}$.
step: $y={{m}}x^2+\dfrac{ {{a-m:0}} }{x^2}$
step: At $x={{b}}$: $y=$ **{{m*b^2+(a-m)/b^2:2}}**
```

**In one breath:** Standard form, I.F., multiply, integrate once, divide *everything* by the I.F., then use the condition.

## Turn it over

*NCERT Examples 16, 22 · Exercise 9.5, Q 10 to 12, 19*

$\dfrac{dy}{dx}=\dfrac{y}{5y^2-3x}$ is hopeless in $y$. Turn it over, and $x$ becomes the unknown: $\dfrac{dx}{dy}=5y-\dfrac{3x}{y}.$ That is linear in $x$.

:::formula Linear equation in x
Standard form: $\dfrac{dx}{dy}+Px=Q$, with $P$ and $Q$ functions of $y$

$\text{I.F.}=e^{\int P\,dy}$

$x\cdot(\text{I.F.})=\displaystyle\int Q\cdot(\text{I.F.})\,dy+C$
:::

:::skeleton Worked example: linear in x (3 marks)
*Solve $y\,dx+(3x-5y^2)\,dy=0$, $y>0$.*

$\dfrac{dx}{dy}+\dfrac{3x}{y}=5y$: linear in $x$, with $P=\dfrac3y$, $Q=5y$ [1]

I.F. $=e^{3\log y}=y^3$ [½]

$xy^3=\displaystyle\int5y^4\,dy=y^5+C$ [1]

$\boxed{x=y^2+\dfrac{C}{y^3}}$ [½]
:::

:::tip Which unknown?
Look at which letter appears *only to the first power*. Here $y^2$ is present but $x$ is alone: solve for $x$.
:::

```ng-explain
id: why-turn-over
prompt: A friend says $(x+y^3)\dfrac{dy}{dx}=y$ is not linear, so it cannot be solved. In three lines, show how to begin.
lines: 3
answer: Turn it over: $\dfrac{dx}{dy}=\dfrac{x+y^3}{y}$, that is $\dfrac{dx}{dy}-\dfrac xy=y^2$. It is linear in $x$, with $P=-\dfrac1y$ and $Q=y^2$. The I.F. is $\dfrac1y$, and $x=\dfrac{y^3}{2}+Cy$.
```

**In one breath:** If $y$ is squared or inside a function but $x$ is alone, write $\dfrac{dx}{dy}+Px=Q$ and let $y$ do the integrating.

## What comes in, what goes out

*A use of 9.4.3*

A drip puts a medicine into the blood at a steady 12 mg an hour. The body removes it at a rate proportional to the amount there, with $k=0.3$ per hour. So

$$\frac{dA}{dt}=12-0.3A$$

*Change = in − out.* Tanks, savings with a monthly deposit and a warming room give the same shape. It is linear, and also separable. With $A=0$ at the start,

$$A=40\left(1-e^{-0.3t}\right)$$

```ng-figure
id: ch09-drip
title: A drip that levels off
svg: <svg viewBox="0 0 320 200" role="img" aria-label="Amount of medicine during a drip, rising quickly and levelling off at 40 mg" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M41.5,176L310,176" stroke-opacity="0.5"/><path d="M46,182.8L46,16.2" stroke-opacity="0.5"/><path d="M46,40L307,40" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M46,176L50.2,164.9L54.5,154.7L58.8,145.4L63,136.8L67.2,128.9L71.5,121.7L75.8,115L80,108.9L84.2,103.3L88.5,98.1L92.8,93.4L97,89L101.2,85L105.5,81.4L109.8,78L114,74.9L118.2,72.1L122.5,69.4L126.8,67L131,64.8L135.2,62.8L139.5,61L143.8,59.3L148,57.7L152.2,56.2L156.5,54.9L160.8,53.7L165,52.6L169.2,51.6L173.5,50.6L177.8,49.8L182,49L186.2,48.2L190.5,47.6L194.8,46.9L199,46.4L203.2,45.9L207.5,45.4L211.8,44.9L216,44.5L220.2,44.2L224.5,43.8L228.8,43.5L233,43.2L237.2,43L241.5,42.7L245.8,42.5L250,42.3L254.2,42.1L258.5,41.9L262.8,41.8L267,41.6L271.2,41.5L275.5,41.4L279.8,41.3L284,41.2L288.2,41.1L292.5,41L296.8,40.9L301,40.8" class="u" stroke-width="2.4"/><path d="M46,176L96,40" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="80.7" cy="108" r="4.5" fill="#E0B400" stroke="none"/><path d="M80.7,176L80.7,108" stroke="#E0B400" stroke-width="2"/><path d="M46,108L80.7,108" stroke="#E0B400" stroke-width="2"/><text x="40" y="45" text-anchor="end" font-size="13" fill="currentColor" stroke="none">40</text><text x="40" y="113" text-anchor="end" font-size="13" fill="currentColor" stroke="none">20</text><text x="80.7" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2.3</text><text x="292" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">hours</text><text x="52" y="14" text-anchor="start" font-size="13" fill="currentColor" stroke="none">mg</text></svg>
caption: The dashed slanting line is the start: 12 mg every hour. If nothing were removed, it would go on for ever.
part: 81, 108 | Half-way | 20 mg after 2.3 hours, which is one half-life.
part: 196, 47 | Nearly level | At 10 hours the amount is 38 mg. What comes in almost equals what goes out.
part: 120, 81 | Bending | The more there is, the faster it leaves, so the climb slows.
```

It never passes 40 mg. You can see that without solving: the amount stops changing when $12=0.3A$. This is the [[steady state|steady-state]].

```ng-graph
id: graph-in-out
title: In at a steady rate, out in proportion
x: hours t | 0 | 24
y: amount (mg) | 0 | 100
curve: amount A | r/k*(1-exp(-k*x))
curve: steady state | r/k
slider: r | rate in (mg/h) | 4 | 20 | 1 | 12
slider: k | $k$ (per hour) | 0.2 | 0.6 | 0.05 | 0.3
note: Double the rate in: the level doubles, but the *time* to reach half of it does not change. Only $k$ sets the time, $\dfrac{\log2}{k}$.
```

```ng-numerical
id: num-steady
title: Level and time
question: A drip gives {{r}} mg of a medicine per hour. The amount $A$ in the blood obeys $\dfrac{dA}{dt}={{r}}-{{k:2}}A$, with $A=0$ at first. Find $A$ after {{t}} hours, in mg.
var: r | 6 | 18 | 2
var: k | 0.2 | 0.5 | 0.05
var: t | 2 | 8 | 1
answer: r/k*(1-exp(-k*t))
unit: mg
dp: 1
step: Steady state: ${{r}}={{k:2}}A$, so $A={{r/k:2}}$ mg.
step: Linear with I.F. $e^{ {{k:2}}t}$: $A={{r/k:2}}\left(1-e^{-{{k:2}}t}\right)$.
step: At $t={{t}}$: $A={{r/k:2}}(1-{{exp(-k*t):4}})=$ **{{r/k*(1-exp(-k*t)):1}} mg**
```

**In one breath:** In minus out gives $\dfrac{dA}{dt}=r-kA.$ The amount climbs to $\dfrac rk$, where the two are equal.

## One letter for the whole bracket

*NCERT Example 20 · Miscellaneous Exercise, Q 9*

Some equations are of the first type in disguise. Take off the disguise.

- $\log\dfrac{dy}{dx}=2x-3y$ means $\dfrac{dy}{dx}=e^{2x}\cdot e^{-3y}$. Now it separates: $e^{3y}\,dy=e^{2x}\,dx.$
- $\dfrac{dy}{dx}=(4x+y)^2$ repeats one bracket. Call the bracket $t$.

:::skeleton Worked example: a bracket (3 marks)
*Solve $\dfrac{dy}{dx}=(4x+y)^2$. (Hint: put $4x+y=t$.)*

$t=4x+y$ gives $\dfrac{dt}{dx}=4+\dfrac{dy}{dx}=4+t^2$ [1]

$\dfrac{dt}{4+t^2}=dx$, so $\dfrac12\tan^{-1}\dfrac t2=x+c$ [1]

$\boxed{4x+y=2\tan(2x+C)}$ [1]
:::

In the exam such a substitution usually comes with a hint.

```ng-fill
id: fill-disguise
title: Take off the disguise
cols: Equation | First move
row: $\tfrac{dy}{dx}=e^{x-y}$ | [[$e^y\,dy=e^x\,dx$]]
row: $\tfrac{dy}{dx}=1+x+y+xy$ | [[$(1+x)(1+y)$]]
row: $\tfrac{dy}{dx}=\cos(x+y)$ | [[put $x+y=t$]]
row: $\tfrac{dy}{dx}=\sin^{-1}x$ | [[integrate directly]]
```

**In one breath:** Undo a log, factor a sum, or name a repeated bracket $t$. Then the variables separate.

## Which type is it?

*NCERT 9.4 · Miscellaneous Exercise*

Look at what the slope depends on.

<figure class="fig" id="ch09-patterns">
<svg viewBox="0 0 324 154" role="img" aria-label="Three slope pictures: slopes equal down each column, along each row, and along each ray from the origin" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6,62L106,62" stroke-opacity="0.5"/><path d="M56,112L56,12" stroke-opacity="0.5"/><path d="M11.9,96.3L20.1,107.7M11.9,76.3L20.1,87.7M11.9,56.3L20.1,67.7M11.9,36.3L20.1,47.7M11.9,16.3L20.1,27.7M30.3,98L41.7,106M30.3,78L41.7,86M30.3,58L41.7,66M30.3,38L41.7,46M30.3,18L41.7,26M49,102L63,102M49,82L63,82M49,62L63,62M49,42L63,42M49,22L63,22M70.3,106L81.7,98M70.3,86L81.7,78M70.3,66L81.7,58M70.3,46L81.7,38M70.3,26L81.7,18M91.9,107.7L100.1,96.3M91.9,87.7L100.1,76.3M91.9,67.7L100.1,56.3M91.9,47.7L100.1,36.3M91.9,27.7L100.1,16.3" class="u" stroke-width="2.2"/><text x="56" y="132" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">only x in F</text><text x="56" y="147" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">columns match</text><path d="M112,62L212,62" stroke-opacity="0.5"/><path d="M162,112L162,12" stroke-opacity="0.5"/><path d="M117.9,96.3L126.1,107.7M116.3,78L127.7,86M115,62L129,62M116.3,46L127.7,38M117.9,27.7L126.1,16.3M137.9,96.3L146.1,107.7M136.3,78L147.7,86M135,62L149,62M136.3,46L147.7,38M137.9,27.7L146.1,16.3M157.9,96.3L166.1,107.7M156.3,78L167.7,86M155,62L169,62M156.3,46L167.7,38M157.9,27.7L166.1,16.3M177.9,96.3L186.1,107.7M176.3,78L187.7,86M175,62L189,62M176.3,46L187.7,38M177.9,27.7L186.1,16.3M197.9,96.3L206.1,107.7M196.3,78L207.7,86M195,62L209,62M196.3,46L207.7,38M197.9,27.7L206.1,16.3" class="u" stroke-width="2.2"/><text x="162" y="132" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">only y in F</text><text x="162" y="147" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">rows match</text><path d="M218,62L318,62" stroke-opacity="0.5"/><path d="M268,112L268,12" stroke-opacity="0.5"/><path d="M221,102L235,102M221.2,80.3L234.8,83.7M221.7,58.9L234.3,65.1M222.4,37.8L233.6,46.2M223.1,17.1L232.9,26.9M241.7,105.1L254.3,98.9M241,82L255,82M241.7,58.9L254.3,65.1M243.1,37.1L252.9,46.9M244.1,16.2L251.9,27.8M284.1,96.2L291.9,107.8M283.1,77.1L292.9,86.9M281.7,58.9L294.3,65.1M281,42L295,42M281.7,25.1L294.3,18.9M303.1,97.1L312.9,106.9M302.4,77.8L313.6,86.2M301.7,58.9L314.3,65.1M301.2,40.3L314.8,43.7M301,22L315,22" class="u" stroke-width="2.2"/><text x="268" y="132" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">only y/x in F</text><text x="268" y="147" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">rays match</text><path d="M268,62L318,12" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="3 4"/><path d="M268,62L318,37" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="3 4"/></svg>
<figcaption>Three rules, F = dy/dx. Columns and rows are separable; rays are homogeneous.</figcaption>
</figure>

1. Can the $x$'s and $y$'s be separated? Factor, then **separate**.
2. Is every term of the same degree, or only $\dfrac yx$ present? **Homogeneous**: $y=vx$.
3. Are $y$ and $\dfrac{dy}{dx}$ only to the first power? **Linear in $y$**.
4. If not, turn it over: **linear in $x$**?

Some equations pass two tests. $x\dfrac{dy}{dx}=x+y$ is homogeneous and linear. Both methods are right; choose the shorter integral.

*Forming* a differential equation from a family of curves is not in the 2026–27 syllabus. You are only asked to solve.

```ng-fill
id: three-types
title: The three types at a glance
cols: Looks like | Key step | Do not miss
row: $f(y)\,dy=g(x)\,dx$ | [[separate, integrate]] | one $+C$
row: $\tfrac{dy}{dx}=F\left(\tfrac yx\right)$ | [[put $y=vx$]] | the $\lambda$ check
row: $\tfrac{dy}{dx}+Py=Q$ | [[multiply by I.F.]] | state $P$, $Q$
```

```ng-mnemonic
id: s-h-l
title: The order of the three tests
trick: **S**ome **H**ills are **L**ow
meaning: **S**eparable first, **H**omogeneous second, **L**inear third. Then turn it over and try linear in $x$.
prompt: In what order do you test a first-order equation?
```

```ng-fill
id: fill-name-the-type
title: Name the type before you solve
cols: Equation | Type and first step
row: $\tfrac{dy}{dx}=e^{x+y}$ | [[separable: $e^{-y}dy=e^x dx$]]
row: $\tfrac{dy}{dx}=\tfrac{x^2+y^2}{2xy}$ | [[homogeneous: $y=vx$]]
row: $\tfrac{dy}{dx}+y\cot x=\cos x$ | [[linear in $y$: I.F. $=\sin x$]]
row: $(x+3y^2)\tfrac{dy}{dx}=y$ | [[linear in $x$: I.F. $=\tfrac1y$]]
row: $\tfrac{dy}{dx}=\tfrac{1+y^2}{1+x^2}$ | [[separable: two $\tan^{-1}$]]
```

**In one breath:** Separable first, homogeneous second, linear third, then turn it over. Name the type in your first line.

## Check it backwards

*For every question in the chapter*

Few chapters let you be *sure* of an answer. This one does. Differentiate it, put it back, and test the given point.

Take $y=\dfrac{1}{3x^2+2}$, our answer to $\dfrac{dy}{dx}=-6xy^2$ with $y=\dfrac15$ at $x=1$.

- **The slope:** $\dfrac{dy}{dx}=\dfrac{-6x}{(3x^2+2)^2}=-6xy^2$. Yes.
- **The point:** at $x=1$, $y=\dfrac{1}{3+2}=\dfrac15$. Yes.

A general solution is quicker still. Bring $C$ alone to one side and differentiate: the constant vanishes, and the equation you began with should be left. In the exam it takes about thirty seconds, and it finds a wrong sign or a lost constant every time.

```ng-explain
id: explain-check
prompt: A student solves $\dfrac{dy}{dx}+\dfrac yx=3x$ and writes $y=x^2+C$. In three lines, show by checking that it is wrong, and repair it.
lines: 3
answer: Put it back: $2x+x+\dfrac Cx=3x+\dfrac Cx$, which is $3x$ only when $C=0$. The constant was not divided by the I.F. From $xy=x^3+C$ the answer is $y=x^2+\dfrac Cx$.
```

**In one breath:** Differentiate the answer, substitute, test the point. If all three agree, the answer is right.
