# Ch 2 · Relations and Functions — sheets

## Derivation sheet: A × (B ∩ C) = (A × B) ∩ (A × C)

*About 8 lines · 6 minutes · the same steps prove the law with ∪: only “and” becomes “or”.*

**To prove:** for any sets $A$, $B$, $C$ both sides hold the same ordered pairs.

<figure class="fig">
<svg viewBox="0 0 330 184" role="img" aria-label="Over the interval A on the x axis stand two bands, A times B and A times C, that overlap in a gold rectangle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30.0,150.0L310.0,150.0M304.6,147.4L310.0,150.0L304.6,152.6"/><path d="M50.0,166.0L50.0,8.0M47.4,13.4L50.0,8.0L52.6,13.4"/><rect x="100" y="70" width="130" height="64" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="100" y="34" width="130" height="66" rx="0" fill="currentColor" fill-opacity="0.08" stroke="none"/><rect x="100" y="70" width="130" height="30" rx="0" fill="#E0B400" fill-opacity="0.6" stroke="none"/><rect x="100" y="70" width="130" height="64" rx="0" class="u" stroke-width="2"/><rect x="100" y="34" width="130" height="66" rx="0" stroke-dasharray="5 4"/><path d="M100,150L230,150" stroke-width="4"/><text x="165" y="172" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><path d="M56,70L56,134" class="u" stroke-width="4"/><path d="M43,34L43,100" stroke-width="3" stroke-dasharray="5 4"/><text x="24" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">C</text><text x="70" y="122" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="270" y="56" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">A × C</text><text x="270" y="124" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">A × B</text><text x="279" y="90" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">A × (B ∩ C)</text></svg>
<figcaption>The gold rectangle belongs to both bands.</figcaption>
</figure>

1. Let $(x,y)\in A\times(B\cap C)$.
2. Then $x\in A$ and $y\in B\cap C$, by the definition of a product.
3. So $y\in B$ **and** $y\in C$.
4. $x\in A$, $y\in B$ gives $(x,y)\in A\times B$. $x\in A$, $y\in C$ gives $(x,y)\in A\times C$.
5. So $(x,y)$ is in both, and $A\times(B\cap C)\subset(A\times B)\cap(A\times C)$.
6. Now let $(x,y)\in(A\times B)\cap(A\times C)$. Then $x\in A$, $y\in B$ and $y\in C$.
7. So $y\in B\cap C$, and $(x,y)\in A\times(B\cap C)$.
8. Both inclusions hold:
$$\boxed{\begin{aligned}&A\times(B\cap C)\\&=(A\times B)\cap(A\times C)\end{aligned}}$$

**Marks examiners look for:** starting with a **pair**, not with a single $x$ · splitting it into $x\in A$ and $y\in\dots$ · both inclusions · the conclusion.

## Derivation sheet: The range of x ÷ (1 + x²)

*About 9 lines · 7 minutes · “solve for x” at full strength.*

**To prove:** the range of $f(x)=\dfrac x{1+x^2}$, $x\in\mathbf R$, is $\left[-\dfrac12,\dfrac12\right]$.

<figure class="fig">
<svg viewBox="0 0 310 170" role="img" aria-label="A curve that rises to one half at x equal to 1, falls slowly towards 0, and does the same upside down on the left" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12.0,84.0L294.0,84.0M288.6,81.4L294.0,84.0L288.6,86.6"/><path d="M150.0,161.0L150.0,4.8M147.4,10.2L150.0,4.8L152.6,10.2"/><text x="295" y="78" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="159" y="10.8" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M180,81L180,87"/><text x="180" y="99" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="120" y="78" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−1</text><path d="M18.0,107.8L22.4,108.5L26.8,109.3L31.2,110.1L35.6,111.0L40.0,111.9L44.4,112.9L48.8,114.0L53.2,115.1L57.6,116.3L62.0,117.6L66.4,119.0L70.8,120.4L75.2,122.0L79.6,123.7L84.0,125.4L88.4,127.3L92.8,129.2L97.2,131.2L101.6,133.3L106.0,135.2L110.4,136.9L114.8,138.3L119.2,139.0L123.6,138.6L128.0,136.5L132.4,132.0L136.8,124.5L141.2,113.7L145.6,99.8L150.0,84.0L154.4,68.2L158.8,54.3L163.2,43.5L167.6,36.0L172.0,31.5L176.4,29.4L180.8,29.0L185.2,29.7L189.6,31.1L194.0,32.8L198.4,34.7L202.8,36.8L207.2,38.8L211.6,40.7L216.0,42.6L220.4,44.3L224.8,46.0L229.2,47.6L233.6,49.0L238.0,50.4L242.4,51.7L246.8,52.9L251.2,54.0L255.6,55.1L260.0,56.1L264.4,57.0L268.8,57.9L273.2,58.7L277.6,59.5L282.0,60.2" stroke="#E0B400" stroke-width="2.8"/><circle cx="180" cy="29" r="3.6" fill="#E0B400" stroke="none"/><circle cx="120" cy="139" r="3.6" fill="#E0B400" stroke="none"/><path d="M180,84L180,29" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M120,84L120,139" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="202" y="21" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">(1, ½)</text><text x="94" y="153" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">(−1, −½)</text></svg>
<figcaption>The highest point is reached at x = 1, the lowest at x = −1.</figcaption>
</figure>

1. The denominator is at least 1, so the domain is $\mathbf R$.
2. Let $y=\dfrac x{1+x^2}$. Then $y+yx^2=x$, that is
$$yx^2-x+y=0$$
3. **If $y=0$:** $x=0$. So 0 is in the range.
4. **If $y\ne0$:** this is a quadratic equation in $x$. A real $x$ exists exactly when the discriminant is not negative:
$$1-4y^2\ge0$$
5. So $y^2\le\dfrac14$, that is $-\dfrac12\le y\le\dfrac12$.
6. Every such $y$ has an $x$, and no other $y$ has one:
$$\boxed{\text{Range}=\left[-\tfrac12,\tfrac12\right]}$$

**Marks examiners look for:** the quadratic in $x$ · the separate case $y=0$ · discriminant $\ge0$ · both ends included.

**A check:** $(1-x)^2\ge0$ gives $1+x^2\ge2x$, so $\dfrac x{1+x^2}\le\dfrac12$, with equality only at $x=1$.

## Famous problem: The calendar in square brackets

India became independent on 15 August 1947. Which day of the week was it, if you know only that **1 January 2027 is a Friday**?

The difficulty is the leap years. A year is a leap year if 4 divides it, except the full hundreds, but including the multiples of 400. **Try on paper:** write a formula with $[\ ]$ for the number $L(n)$ of leap years from year 1 to year $n$. Then count the days and keep only the remainder after division by 7.

<details><summary>Our worked solution</summary>

**Counting leap years.** Up to $n$ there are $\left[\frac n4\right]$ multiples of 4, $\left[\frac n{100}\right]$ full hundreds and $\left[\frac n{400}\right]$ multiples of 400:

$$L(n)=\left[\tfrac n4\right]-\left[\tfrac n{100}\right]+\left[\tfrac n{400}\right]$$

**From 1 January 1947 to 1 January 2027** 80 years pass: 1947 to 2026.

$L(2026)=506-20+5=491$ and $L(1946)=486-19+4=471$. So 20 of the 80 years are leap years.

A normal year moves the weekday by 1 ($365=52\times7+1$), a leap year by 2. Together $80+20=100$ steps, and $100=14\times7+2$. So 1 January 1947 was 2 days earlier in the week than a Friday: a Wednesday.

**From 1 January to 15 August 1947:** $31+28+31+30+31+30+31=212$ days to 1 August, and 14 more: 226. Since $226=32\times7+2$, go 2 days on from Wednesday:

$$\boxed{\text{Friday}}$$

**What it shows:** a staircase function is no toy. Every calendar program is built from square brackets.

</details>

## Famous problem: A function nobody can draw

In 1829 Dirichlet wrote down this function:

$$D(x)=\begin{cases}1,&x\text{ rational}\\0,&x\text{ irrational}\end{cases}$$

Is it really a function? What are its domain and range? What would its graph look like? **Try on paper** before you open the solution, and find $D(0.5)$, $D(\sqrt2)$, $D(\pi)$ and $D(D(\sqrt2))$.

<details><summary>Our worked solution</summary>

**It is a function.** Every real number is rational or irrational, and never both. So every $x$ has exactly one image. Domain $\mathbf R$, range $\{0,1\}$.

$D(0.5)=1$, $\ D(\sqrt2)=0$, $\ D(\pi)=0$. And $D(D(\sqrt2))=D(0)=1$, since 0 is rational. In fact $D(D(x))=1$ for **every** $x$.

**The graph.** Between any two real numbers, however close, lie rational and irrational numbers. So the graph looks like two full lines, $y=0$ and $y=1$. Yet over each $x$ there is only one point: both “lines” are full of gaps that no pencil can show.

**What it shows:** a function needs no formula and no curve you can draw. It needs one thing only: exactly one $y$ for every $x$. That is the definition of this chapter.

</details>

## Famous problem: Every function is a mirror plus a turn

$x^2$ is a mirror image of itself in the y-axis: $g(-x)=g(x)$. $x^3$ is mapped to itself by a half turn: $h(-x)=-h(x)$. **Try on paper:** let $f:\mathbf R\to\mathbf R$ be *any* function. Can you always write $f=g+h$ with one function of each kind?

<figure class="fig">
<svg viewBox="0 0 340 168" role="img" aria-label="Three graphs: f, its mirror part which is a parabola, and its turning part which is a cubic" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9.8,84.0L104.4,84.0M99.0,81.4L104.4,84.0L99.0,86.6"/><path d="M56.0,130.8L56.0,8.4M53.4,13.8L56.0,8.4L58.6,13.8"/><path d="M13.1,96.5L14.5,94.2L15.9,92.2L17.3,90.4L18.7,88.8L20.2,87.4L21.6,86.1L23.0,85.0L24.4,84.1L25.8,83.3L27.2,82.7L28.6,82.2L30.0,81.8L31.5,81.5L32.9,81.4L34.3,81.3L35.7,81.3L37.1,81.4L38.5,81.5L39.9,81.7L41.3,81.9L42.7,82.1L44.2,82.4L45.6,82.6L47.0,82.9L48.4,83.2L49.8,83.4L51.2,83.6L52.6,83.8L54.0,83.9L55.4,84.0L56.9,84.0L58.3,83.9L59.7,83.7L61.1,83.4L62.5,83.0L63.9,82.5L65.3,81.9L66.7,81.1L68.2,80.2L69.6,79.1L71.0,77.8L72.4,76.4L73.8,74.8L75.2,72.9L76.6,70.9L78.0,68.6L79.4,66.1L80.9,63.4L82.3,60.4L83.7,57.2L85.1,53.7L86.5,49.9L87.9,45.8L89.3,41.4L90.7,36.7L92.2,31.7L93.6,26.4L95.0,20.7L96.4,14.7L97.8,8.3" stroke="#E0B400" stroke-width="2.8"/><text x="56" y="158" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">f</text><path d="M123.8,84.0L218.4,84.0M213.0,81.4L218.4,84.0L213.0,86.6"/><path d="M170.0,130.8L170.0,8.4M167.4,13.8L170.0,8.4L172.6,13.8"/><path d="M127.1,49.8L128.5,52.0L129.9,54.1L131.3,56.2L132.7,58.2L134.2,60.1L135.6,62.0L137.0,63.7L138.4,65.4L139.8,67.0L141.2,68.6L142.6,70.1L144.0,71.5L145.5,72.8L146.9,74.0L148.3,75.2L149.7,76.3L151.1,77.4L152.5,78.3L153.9,79.2L155.3,80.0L156.7,80.7L158.2,81.4L159.6,82.0L161.0,82.5L162.4,82.9L163.8,83.3L165.2,83.6L166.6,83.8L168.0,83.9L169.4,84.0L170.9,84.0L172.3,83.9L173.7,83.7L175.1,83.5L176.5,83.2L177.9,82.8L179.3,82.4L180.7,81.9L182.2,81.3L183.6,80.6L185.0,79.8L186.4,79.0L187.8,78.1L189.2,77.1L190.6,76.1L192.0,75.0L193.4,73.8L194.9,72.5L196.3,71.2L197.7,69.7L199.1,68.3L200.5,66.7L201.9,65.1L203.3,63.3L204.7,61.6L206.2,59.7L207.6,57.8L209.0,55.8L210.4,53.7L211.8,51.5" stroke="#E0B400" stroke-width="2.8"/><text x="170" y="158" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">mirror part</text><path d="M237.8,84.0L332.4,84.0M327.0,81.4L332.4,84.0L327.0,86.6"/><path d="M284.0,130.8L284.0,8.4M281.4,13.8L284.0,8.4L286.6,13.8"/><path d="M241.1,130.7L242.5,126.3L243.9,122.1L245.3,118.2L246.7,114.6L248.2,111.2L249.6,108.1L251.0,105.3L252.4,102.7L253.8,100.3L255.2,98.1L256.6,96.1L258.0,94.4L259.5,92.8L260.9,91.3L262.3,90.1L263.7,89.0L265.1,88.0L266.5,87.2L267.9,86.5L269.3,85.9L270.7,85.4L272.2,85.0L273.6,84.7L275.0,84.4L276.4,84.3L277.8,84.1L279.2,84.1L280.6,84.0L282.0,84.0L283.4,84.0L284.9,84.0L286.3,84.0L287.7,84.0L289.1,83.9L290.5,83.8L291.9,83.7L293.3,83.5L294.7,83.3L296.2,82.9L297.6,82.5L299.0,82.0L300.4,81.4L301.8,80.7L303.2,79.8L304.6,78.8L306.0,77.7L307.4,76.4L308.9,74.9L310.3,73.3L311.7,71.4L313.1,69.4L314.5,67.2L315.9,64.8L317.3,62.1L318.7,59.2L320.2,56.0L321.6,52.6L323.0,49.0L324.4,45.0L325.8,40.8" stroke="#E0B400" stroke-width="2.8"/><text x="284" y="158" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">turning part</text></svg>
<figcaption>One function and its two parts.</figcaption>
</figure>

<details><summary>Our worked solution</summary>

**Suppose it works.** Then for every $x$

$$\begin{aligned}f(x)&=g(x)+h(x)\\f(-x)&=g(x)-h(x)\end{aligned}$$

Add the two lines, then subtract them:

$$\begin{aligned}g(x)&=\frac{f(x)+f(-x)}2\\[4pt]h(x)&=\frac{f(x)-f(-x)}2\end{aligned}$$

**Check.** Replace $x$ by $-x$: in $g$ the two terms only change places, so $g(-x)=g(x)$. In $h$ the sign turns round, so $h(-x)=-h(x)$. And $g+h=f$. It always works, and in only one way.

**Example:** for $f(x)=\dfrac1{1-x}$ on $\mathbf R-\{-1,1\}$ the parts are

$$g(x)=\frac1{1-x^2},\qquad h(x)=\frac x{1-x^2}$$

**What it shows:** adding functions is a tool to take them apart. The two kinds are called *even* and *odd*; you will meet them again with integrals in Class 12.

</details>
