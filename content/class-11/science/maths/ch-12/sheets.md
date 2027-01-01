# Ch 12 · Limits and Derivatives — sheets

## Derivation sheet: Why sin x and x become equal

*About 14 lines · 8 minutes.*

**To prove:** ${\dfrac{\sin x}x}$ tends to 1 as x tends to 0, with x in radians.

<figure class="fig">
<svg viewBox="0 0 340 250" role="img" aria-label="Unit circle with a small triangle, a sector and a big triangle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,206 L240,206 L240,49.7 Z" fill="currentColor" fill-opacity="0.07" stroke="none"/><path d="M40,206 L240,206 L240,201.6 L239.8,197.2 L239.6,192.7 L239.2,188.3 L238.8,183.9 L238.2,179.5 L237.6,175.2 L236.9,170.8 L236.1,166.5 L235.1,162.1 L234.1,157.8 L233,153.6 L231.8,149.3 L230.5,145.1 L229.1,140.9 L227.6,136.7 L226,132.6 L224.4,128.5 L222.6,124.4 L220.8,120.4 L218.8,116.4 L216.8,112.5 L214.7,108.6 L212.5,104.8 L210.2,101 L207.9,97.3 L205.4,93.6 L202.9,90 L200.3,86.4 L197.6,82.9 Z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M40,206 L240,206 L197.6,82.9 Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M40,206 L240,206 L240,49.7 Z" stroke-width="1.8"/><path d="M240,206 L240,201.6 L239.8,197.2 L239.6,192.7 L239.2,188.3 L238.8,183.9 L238.2,179.5 L237.6,175.2 L236.9,170.8 L236.1,166.5 L235.1,162.1 L234.1,157.8 L233,153.6 L231.8,149.3 L230.5,145.1 L229.1,140.9 L227.6,136.7 L226,132.6 L224.4,128.5 L222.6,124.4 L220.8,120.4 L218.8,116.4 L216.8,112.5 L214.7,108.6 L212.5,104.8 L210.2,101 L207.9,97.3 L205.4,93.6 L202.9,90 L200.3,86.4 L197.6,82.9" class="u" stroke-width="3"/><path d="M240,206 L197.6,82.9" stroke="#E0B400" stroke-width="2.4"/><path d="M197.6,82.9 L197.6,206" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M231,206 L231,197 L240,197" stroke-width="1.1"/><path d="M74,206 L73.9,204.1 L73.8,202.2 L73.5,200.4 L73.2,198.5 L72.7,196.7 L72.1,194.9 L71.5,193.2 L70.7,191.5 L69.9,189.8 L68.9,188.2 L67.9,186.6 L66.8,185.1" stroke-width="1.4"/><text x="28" y="212" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">O</text><text x="244" y="223" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="244" y="42.7" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="188.6" y="73.9" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><text x="197.6" y="223" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">D</text><text x="88" y="197" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x</text><text x="134" y="223" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="250" y="117.9" font-size="13" text-anchor="start" fill="currentColor" stroke="none">tan x</text><text x="189.6" y="164.4" font-size="13" text-anchor="end" fill="currentColor" stroke="none">sin x</text></svg>
<figcaption>Unit circle: OA = OC = 1, CD ⊥ OA, AB ⊥ OA.</figcaption>
</figure>

1. Let ${0<x<\frac\pi2}.$ In the unit circle ${CD=\sin x}$ and ${AB=\tan x}.$
2. Triangle OAC lies inside the sector, and the sector lies inside triangle OAB. So for the areas:
$$\tfrac12\sin x<\tfrac12x<\tfrac12\tan x$$
3. Multiply by 2 and divide by ${\sin x>0}{:}$
$$1<\frac x{\sin x}<\frac1{\cos x}$$
4. All three are positive. Turn them over; the signs turn too:
$$\cos x<\frac{\sin x}x<1$$
5. For negative x nothing changes, because
$$\frac{\sin(-x)}{-x}=\frac{\sin x}x,\quad\cos(-x)=\cos x$$
6. As ${x\to0}{,}$ cos x tends to 1, and the right wall is 1. By the sandwich theorem:
$$\boxed{\lim_{x\to0}\frac{\sin x}x=1}$$

**Where do the radians come in?** In step 2. The sector with angle x has the area ${\frac12x}$ only if x is in radians.

**Marks examiners look for:** the labelled figure · the three areas · the turned inequality · the word *sandwich theorem* · a line on negative x.

## Derivation sheet: The power rule, two ways

*About 12 lines · 7 minutes.*

**To prove:** ${(x^n)'=n\,x^{n-1}}$ for n = 1, 2, 3, …

<figure class="fig">
<svg viewBox="0 0 340 208" role="img" aria-label="A square of side x with two gold strips of width h and a tiny corner" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M92,60 L222,60 L222,190 L92,190 Z" class="uf" fill-opacity="0.15" stroke="none"/><path d="M92,60 L222,60 L222,190 L92,190 Z" class="u" stroke-width="2"/><path d="M92,34 L222,34 L222,60 L92,60 Z" fill="#E0B400" fill-opacity="0.55" stroke="none"/><path d="M92,34 L222,34 L222,60 L92,60 Z" stroke-width="1.3"/><path d="M222,60 L248,60 L248,190 L222,190 Z" fill="#E0B400" fill-opacity="0.55" stroke="none"/><path d="M222,60 L248,60 L248,190 L222,190 Z" stroke-width="1.3"/><path d="M222,34 L248,34 L248,60 L222,60 Z" stroke-width="1.3"/><text x="157" y="130" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x²</text><text x="157" y="52" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x · h</text><text transform="translate(230.5,125.0) rotate(90)" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x · h</text><text x="258" y="51" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">h²</text><text x="80" y="130" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="80" y="52" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">h</text><text x="157" y="205" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="235" y="205" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">h</text></svg>
<figcaption>The case n = 2: two strips count, the corner fades.</figcaption>
</figure>

**First way, with the binomial theorem.**

1. By the definition:
$$f'(x)=\lim_{h\to0}\frac{(x+h)^n-x^n}h$$
2. Expand. Every term after the second has ${h^2}$ or more:
$$(x+h)^n=x^n+nx^{n-1}h+h^2(\dots)$$
3. Subtract and divide:
$$\frac{(x+h)^n-x^n}h=nx^{n-1}+h\,(\dots)$$
4. Let h go to 0:
$$\boxed{f'(x)=n\,x^{n-1}}$$

**Second way, with the power quotient.** Put ${y=x+h}.$ Then ${h=y-x}{,}$ and ${h\to0}$ means ${y\to x}{:}$
$$\lim_{y\to x}\frac{y^n-x^n}{y-x}=n\,x^{n-1}$$

So the limit “for all powers” and the power rule are **the same statement** in two dresses.

**Marks examiners look for:** the definition first · the second term of the expansion with its coefficient n · a word on the terms that vanish.

## Famous problem: The arrow that cannot move

Zeno of Elea, about 450 BC, thought like this. Look at a flying arrow at one single moment. In that moment it is at one place and covers no distance. So it stands still. The same is true for every moment. So the arrow never moves.

<figure class="fig">
<svg viewBox="0 0 340 104" role="img" aria-label="An arrow at three moments of its flight" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M22,44 L96,44" class="u" stroke-width="3"/><path d="M88,38 L97,44 L88,50" class="u" stroke-width="3"/><path d="M22,44 L16,38" stroke-width="1.6"/><path d="M22,44 L16,50" stroke-width="1.6"/><text x="58" y="76" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1 − h</text><path d="M130,44 L204,44" stroke="#E0B400" stroke-width="3"/><path d="M196,38 L205,44 L196,50" stroke="#E0B400" stroke-width="3"/><path d="M130,44 L124,38" stroke-width="1.6"/><path d="M130,44 L124,50" stroke-width="1.6"/><text x="166" y="76" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><path d="M238,44 L312,44" class="u" stroke-width="3"/><path d="M304,38 L313,44 L304,50" class="u" stroke-width="3"/><path d="M238,44 L232,38" stroke-width="1.6"/><path d="M238,44 L232,50" stroke-width="1.6"/><text x="274" y="76" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1 + h</text><text x="170" y="97" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">three moments, in seconds</text></svg>
<figcaption>A picture of one moment shows no motion at all.</figcaption>
</figure>

Centuries later the trouble was still there. In 1734 George Berkeley mocked the new calculus: first it divides by h, so h is not 0; then it throws h away, so h is 0. He called such things “ghosts of departed quantities”.

**Try on paper:** the arrow flies ${s=40t-5t^2}$ metres. What exactly is meant by its speed at ${t=1}$? Answer Zeno and Berkeley in two sentences each.

<details><summary>Our worked solution</summary>

Between 1 and ${1+h}$ seconds, with ${h\ne0}{,}$ the distance is

$$\begin{aligned}&40h-5(2h+h^2)\\&=30h-5h^2\end{aligned}$$

and the average speed is ${30-5h}.$

$$\boxed{\text{speed at }1=\lim_{h\to0}(30-5h)=30\text{ m/s}}$$

**To Zeno:** speed is not something you can see in one moment. It is a statement about all short times around it, and they all agree on 30.

**To Berkeley:** h is never 0. Nobody puts ${h=0}$ into a fraction with h below. We ask which number the results are heading for, and that question never touches ${h=0}.$

**What it shows.** The idea of a limit was made exact only in the 19th century, by Cauchy and Weierstrass. For more than a hundred years people used calculus correctly and could not say why it worked.

</details>

## Famous problem: Leibniz's wrong guess

In November 1675 Leibniz was building his new calculus. In his papers he asks whether the derivative of a product might simply be the **product of the derivatives**. He tests it, finds it wrong, and later has the right rule.

<figure class="fig">
<svg viewBox="0 0 340 190" role="img" aria-label="A rectangle u by v that grows on two sides" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M70,52 L240,52 L240,156 L70,156 Z" class="uf" fill-opacity="0.15" stroke="none"/><path d="M70,52 L240,52 L240,156 L70,156 Z" class="u" stroke-width="2"/><path d="M70,30 L240,30 L240,52 L70,52 Z" fill="#E0B400" fill-opacity="0.55" stroke="none"/><path d="M70,30 L240,30 L240,52 L70,52 Z" stroke-width="1.3"/><path d="M240,52 L270,52 L270,156 L240,156 Z" fill="#E0B400" fill-opacity="0.55" stroke="none"/><path d="M240,52 L270,52 L270,156 L240,156 Z" stroke-width="1.3"/><path d="M240,30 L270,30 L270,52 L240,52 Z" stroke-width="1.3"/><text x="155" y="109" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">u · v</text><text x="155" y="46" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">u · Δv</text><text transform="translate(250.5,104.0) rotate(90)" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">v · Δu</text><text x="155" y="173" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">u</text><text x="255" y="173" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">Δu</text><text x="58" y="109" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">v</text><text x="56" y="46" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">Δv</text><text x="276" y="45" font-size="12" text-anchor="start" fill="currentColor" stroke="none">tiny</text></svg>
<figcaption>The right rule in one picture.</figcaption>
</figure>

**Try on paper:** (1) Find the simplest example that kills the guess. (2) Harder: find two functions, not constant, for which the wrong rule **does** give the right answer. Take ${u=x}$ and try fractions for v.

<details><summary>Our worked solution</summary>

**(1)** ${u=v=x}{:}$ the product ${x^2}$ has the derivative 2x, the guess says ${1\cdot1=1}.$

**(2)** With ${u=x}$ the wrong rule is right if

$$v+x\,v'=v'$$

that is ${v'\,(1-x)=v}.$ Try ${v=\dfrac1{1-x}}.$ The quotient rule gives

$$v'=\frac{0-(-1)}{(1-x)^2}=\frac1{(1-x)^2}$$

and ${v'\,(1-x)=\dfrac1{1-x}=v}.$ It fits. Check the product:

$$\left(\frac x{1-x}\right)'=\frac{(1-x)+x}{(1-x)^2}$$

$$\boxed{\frac1{(1-x)^2}=u'\cdot v'}$$

**What it shows.** One example where a rule works proves nothing. One example where it fails is enough.

</details>

## Famous problem: Why the skin is the derivative

The area of a disc is ${\pi r^2}.$ Its derivative is ${2\pi r}{,}$ the length of the edge. The volume of a ball is ${\frac43\pi r^3}.$ Its derivative is ${4\pi r^2}{,}$ the surface. Is that chance? And why does it fail for a square with side a: the area ${a^2}$ has the derivative 2a, but the edge is 4a long?

<figure class="fig">
<svg viewBox="0 0 340 170" role="img" aria-label="A disc with a thin gold ring of width h; the ring rolled out as a strip" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="82" cy="82" r="58" class="uf" fill-opacity="0.16" stroke="none"/><circle cx="82" cy="82" r="62.5" stroke="#E0B400" stroke-width="9"/><path d="M82,82 L140,82" stroke-width="1.5"/><text x="110" y="75" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">r</text><circle cx="82" cy="82" r="3" fill="currentColor" stroke="none"/><path d="M176,78 L326,78 L326,88 L176,88 Z" fill="#E0B400" fill-opacity="1" stroke="none"/><path d="M176,78 L326,78 L326,88 L176,88 Z" stroke-width="1"/><text x="251" y="68" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">about 2πr long</text><text x="251" y="106" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">h wide</text><text x="82" y="164" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">area πr²</text></svg>
<figcaption>Let r grow by h: a thin gold ring is added.</figcaption>
</figure>

**Try on paper:** explain the disc with the ring. Then find the right letter for the square.

<details><summary>Our worked solution</summary>

If r grows by h, a ring is added. Cut it open and roll it out: nearly a strip, ${2\pi r}$ long and h wide. So

$$\frac{\text{new area}}h\approx2\pi r$$

and exactly it is ${2\pi r+\pi h\to2\pi r}.$ For the ball the new layer is a skin of thickness h: surface times h.

**The square.** If the side a grows by h, the square grows only on **two** edges. That gives 2a. To grow on all four edges, measure from the middle: half the side, ${r=\frac a2}.$ Then

$$\text{area}=4r^2,\quad\text{derivative}=8r$$

$$\boxed{8r=4a=\text{the whole edge}}$$

**What it shows.** A derivative depends on **which** quantity grows. Measured from the centre, every new layer is as large as the skin.

**With numbers:** a balloon with ${r=10}$ cm has the surface ${400\pi\approx1257}$ cm². One more millimetre of radius needs about ${1257\cdot0.1\approx126}$ cm³ of air.

</details>
