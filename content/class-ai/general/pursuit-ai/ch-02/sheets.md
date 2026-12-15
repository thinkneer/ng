## Derivation sheet: Cauchy–Schwarz and the triangle inequality

*About 8 lines on paper, then the shadow figure from memory.*

**To prove:** for any inner product, $\lvert\langle\mathbf a,\mathbf b\rangle\rvert\le\lVert\mathbf a\rVert\lVert\mathbf b\rVert$, with equality exactly when $\mathbf a$ and $\mathbf b$ are parallel; and $\lVert\mathbf a+\mathbf b\rVert\le\lVert\mathbf a\rVert+\lVert\mathbf b\rVert$.

<figure class="fig">
<svg viewBox="0 0 320 160" role="img" aria-label="A vector a casting a shadow onto the line of b; the leftover is at right angles" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,135 L290,135" stroke-width="2"/>
<path d="M30,135 L190,30" stroke-width="2"/>
<path d="M30,135 L190,135" class="u" stroke-width="4"/>
<path d="M190,135 V30" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 3"/>
<path d="M180,135 V125 H190" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="196" y="28">a</text><text x="294" y="139">b</text><text x="80" y="152">shadow t*b</text><text x="198" y="86">a − t*b</text>
</g>
</svg>
<figcaption>Pythagoras on the shadow: the shadow is never longer than a.</figcaption>
</figure>

1. If $\mathbf b=\mathbf 0$, both sides are 0. Otherwise, for every real $t$, by positivity and linearity:
$$0\le\lVert\mathbf a-t\mathbf b\rVert^2=\lVert\mathbf a\rVert^2-2t\langle\mathbf a,\mathbf b\rangle+t^2\lVert\mathbf b\rVert^2$$
2. The right side is smallest at $t^\ast=\langle\mathbf a,\mathbf b\rangle/\lVert\mathbf b\rVert^2$ (derivative zero).
3. Substitute: $0\le\lVert\mathbf a\rVert^2-\langle\mathbf a,\mathbf b\rangle^2/\lVert\mathbf b\rVert^2$.
4. Multiply by $\lVert\mathbf b\rVert^2>0$ and take square roots.
5. Equality forces $\lVert\mathbf a-t^\ast\mathbf b\rVert=0$, so $\mathbf a=t^\ast\mathbf b$ (positivity). Conversely, parallel vectors give equality.
6. Triangle: $\lVert\mathbf a+\mathbf b\rVert^2=\lVert\mathbf a\rVert^2+2\langle\mathbf a,\mathbf b\rangle+\lVert\mathbf b\rVert^2\le(\lVert\mathbf a\rVert+\lVert\mathbf b\rVert)^2$.
$$\boxed{\lvert\langle\mathbf a,\mathbf b\rangle\rvert\le\lVert\mathbf a\rVert\,\lVert\mathbf b\rVert}$$

**What a complete derivation shows:** the zero case · the quadratic · the minimising $t$ · the equality case using positivity · the triangle inequality from the cross term.

## Derivation sheet: Random directions are nearly orthogonal, and lengths concentrate

*About 10 lines on paper.*

**To prove:** for a uniformly random unit vector $\mathbf u\in\mathbb R^d$ and fixed unit $\mathbf v$, $\mathbb E[\mathbf u\cdot\mathbf v]=0$ and $\mathbb E[(\mathbf u\cdot\mathbf v)^2]=1/d$; and for $\mathbf x$ with independent $N(0,1)$ components, $\lVert\mathbf x\rVert\approx\sqrt d$ with spread about $1/\sqrt2$.

1. A rotation maps a uniformly random unit vector to another one, so rotate until $\mathbf v=\mathbf e_1$. Then $\mathbf u\cdot\mathbf v=u_1$.
2. Flipping the sign of the first axis is also a symmetry, so $u_1$ and $-u_1$ have the same distribution: $\mathbb E u_1=0$.
3. Permuting axes is a symmetry, so $\mathbb E u_1^2=\dots=\mathbb E u_d^2$.
4. $\sum_iu_i^2=1$ for every outcome; take expectations: $d\,\mathbb E u_1^2=1$.
$$\mathbb E[(\mathbf u\cdot\mathbf v)^2]=\frac1d$$
5. Gaussian lengths: $\lVert\mathbf x\rVert^2=\sum x_i^2$ with $\mathbb E x_i^2=1$ and $\operatorname{Var}x_i^2=\mathbb Ex_i^4-1=3-1=2$, so mean $d$, variance $2d$.
6. Write $\lVert\mathbf x\rVert^2=d+\delta$; then $\lVert\mathbf x\rVert\approx\sqrt d+\delta/(2\sqrt d)$, whose spread is $\sqrt{2d}/(2\sqrt d)$.
$$\boxed{\lVert\mathbf x\rVert\approx\sqrt d\pm\tfrac1{\sqrt2}}$$
7. Direction and length of a Gaussian vector are independent, and its direction is uniform: this is how the chapter's code draws random unit vectors.

**What a complete derivation shows:** the rotation argument · the sign symmetry · equal second moments summing to 1 · mean and variance of the squared norm · the square-root expansion.

## Famous problem: The orange in a thousand dimensions

Peel an orange whose skin is 1 % of its radius. In three dimensions the peel is a small part of the fruit. What fraction of a $d$-dimensional orange is peel, and what happens to the volume of the unit ball itself as $d$ grows?

*Try it on paper first. Volume scales like radius to the power $d$. For the second part, the volume of the unit ball is $V_d=\pi^{d/2}/\Gamma(\tfrac d2+1)$; compute a few values.*

<details><summary>Our worked solution</summary>

**The peel.** A ball of radius $r$ in $d$ dimensions has volume $V_dr^d$. The part inside radius $0.99$ is a fraction $0.99^d$ of the whole, so the peel is
$$1-0.99^d$$
In 3 dimensions: $1-0.970=3\,\%$. At $d=1000$: $0.99^{1000}=4.3\times10^{-5}$, so
$$\boxed{\text{peel}=99.996\,\%\text{ of the orange}}$$

**The vanishing ball.** $V_2=\pi=3.14$, $V_3=4.19$, $V_5=5.26$ (the largest), $V_{10}=2.55$, $V_{20}=0.026$, and $V_d\to0$. The cube $[-1,1]^d$ that contains the ball has volume $2^d$, so the ball fills a vanishing fraction of it: almost all of a high-dimensional cube is in its corners, at distance up to $\sqrt d$ from the centre.

**Why it matters now:** both facts are the chapter's concentration results in another form. Mass lives at the edge, random points sit on a shell, and grids, histograms and "look at the nearby points" methods that work in 3 dimensions need exponentially many samples in 300. Learning in high dimensions works only because real data occupies a tiny, structured part of the space.

</details>
