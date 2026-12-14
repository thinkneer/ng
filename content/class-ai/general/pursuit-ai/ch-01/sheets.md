## Derivation sheet: The normal equations, by calculus and by geometry

*About 10 lines on paper, then one figure from memory.*

**To prove:** the weights minimising $L(\mathbf w)=\frac1n\lVert X\mathbf w-\mathbf y\rVert^2$ satisfy $X^\top X\mathbf w=X^\top\mathbf y$, and the solution is unique exactly when the columns of $X$ are independent.

<figure class="fig">
<svg viewBox="0 0 320 170" role="img" aria-label="A plane for the column space, the data vector rising out of it, its foot in the plane and the residual at right angles" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M20,150 L210,150 L290,95 L100,95 Z" class="uf" fill-opacity="0.18" stroke-width="1"/>
<path d="M80,138 L220,124" class="u" stroke-width="2"/>
<path d="M80,138 L220,30" stroke-width="2"/>
<path d="M220,124 V30" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 3"/>
<path d="M220,114 L229,113 L229,123" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="228" y="26">y</text><text x="232" y="140">Xw</text><text x="230" y="78">r</text><text x="110" y="166">column space of X</text>
</g>
</svg>
<figcaption>The best prediction is the foot of the perpendicular from y to the column space.</figcaption>
</figure>

1. Expand: $n L=\mathbf w^\top X^\top X\mathbf w-2\mathbf w^\top X^\top\mathbf y+\mathbf y^\top\mathbf y$.
2. Differentiate (Chapter 5 proves $\nabla(\mathbf w^\top A\mathbf w)=2A\mathbf w$ for symmetric $A$ and $\nabla(\mathbf w^\top\mathbf b)=\mathbf b$):
$$n\nabla L=2X^\top X\mathbf w-2X^\top\mathbf y$$
3. Set it to zero: $X^\top X\mathbf w=X^\top\mathbf y$.
4. Minimum, not maximum: the Hessian $\frac2nX^\top X$ satisfies $\mathbf v^\top X^\top X\mathbf v=\lVert X\mathbf v\rVert^2\ge0$.
5. Geometry: every $X\mathbf w$ lies in the column space. For the closest one, the residual $\mathbf r=\mathbf y-X\mathbf w$ must be perpendicular to every column $\mathbf x_j$, otherwise a small move along $\mathbf x_j$ would shorten it.
6. Perpendicular to every column means $X^\top\mathbf r=\mathbf 0$, which is step 3 again.
7. Uniqueness: if $X\mathbf v=\mathbf 0$ for some $\mathbf v\ne\mathbf 0$, then $\mathbf w+\mathbf v$ gives the same predictions; otherwise $X^\top X$ is positive definite and invertible.
$$\boxed{X^\top X\mathbf w=X^\top\mathbf y}$$

**What a complete derivation shows:** the expansion · the gradient · why it is a minimum · the perpendicular argument · the uniqueness condition.

## Derivation sheet: Gradient descent from zero finds the minimum-norm fit

*About 8 lines on paper.*

**To prove:** if $X$ is $n\times d$ with $n<d$ and full row rank, gradient descent on $\frac12\lVert X\mathbf w-\mathbf y\rVert^2$ from $\mathbf w_0=\mathbf 0$ with $0<\eta<2/\lambda_{\max}(X^\top X)$ converges to the exact fit of smallest norm, $\mathbf w^\dagger=X^\top(XX^\top)^{-1}\mathbf y$.

1. The gradient is $X^\top(X\mathbf w-\mathbf y)$: always $X^\top$ times a vector, a combination of the rows of $X$.
2. By induction from $\mathbf w_0=\mathbf 0$: $\mathbf w_t=X^\top\mathbf a_t$ for some $\mathbf a_t\in\mathbb R^n$.
3. Then $X\mathbf w_t-\mathbf y=K\mathbf a_t-\mathbf y$ with $K=XX^\top$, invertible because the rows are independent.
4. The residual evolves as $\mathbf e_{t+1}=(I-\eta K)\mathbf e_t$, and $K$ has the same non-zero eigenvalues as $X^\top X$, so the stable step drives $\mathbf e_t\to\mathbf 0$.
5. The limit is $\mathbf a_\infty=K^{-1}\mathbf y$, so $\mathbf w_\infty=X^\top(XX^\top)^{-1}\mathbf y$.
6. Any other exact fit is $\mathbf w^\dagger+\mathbf v$ with $X\mathbf v=\mathbf 0$; such $\mathbf v$ is perpendicular to every row and so to $\mathbf w^\dagger$.
7. Pythagoras: $\lVert\mathbf w^\dagger+\mathbf v\rVert^2=\lVert\mathbf w^\dagger\rVert^2+\lVert\mathbf v\rVert^2$.
$$\boxed{\mathbf w_\infty=\mathbf w^\dagger,\ \text{the minimum-norm interpolant}}$$

**What a complete derivation shows:** the gradient lies in the row space · iterates stay there · the residual converges · the null-space split · Pythagoras · and where the start point $\mathbf w_0=\mathbf 0$ was used.

## Famous problem: Gauss's law of errors

In 1809 Gauss turned the question round. Everyone already averaged repeated measurements. Suppose that habit is exactly right: for every set of measurements of one quantity, the most probable true value is their arithmetic mean. What must the law of errors be?

*Try it on paper first. Let the errors have a smooth, symmetric density $f$, and write $g=f'/f$. What equation must $g$ satisfy if the maximum-likelihood estimate is always the mean?*

<details><summary>Our worked solution</summary>

**Set-up:** measurements $x_1,\dots,x_n$ of a true value $\mu$; independent errors with density $f$. The likelihood is $\prod_i f(x_i-\mu)$. Its log has derivative, with respect to $\mu$,
$$-\sum_i g(x_i-\mu),\qquad g=\frac{f'}{f}$$

**The condition:** the maximum sits at $\mu=\bar x$ for every sample, so
$$\sum_i g(x_i-\bar x)=0\quad\text{whenever}\quad\sum_i(x_i-\bar x)=0$$

**Two points:** take $x_1-\bar x=u$, $x_2-\bar x=-u$. Then $g(u)+g(-u)=0$: $g$ is odd.

**$n$ points:** take $x_1-\bar x=(n-1)u$ and the other $n-1$ deviations equal to $-u$; they add to zero. Then
$$g\big((n-1)u\big)+(n-1)g(-u)=0\ \Rightarrow\ g(mu)=m\,g(u)$$
for every whole number $m$. With continuity this forces $g$ to be linear: $g(u)=-ku$.

**Integrate:** $(\ln f)'=-ku$ gives
$$\boxed{f(u)\propto e^{-ku^2/2}}$$
with $k>0$ so that $f$ can be normalised. The mean is the right summary exactly when the errors are Gaussian.

**Why it matters now:** this is the deepest reason squared loss and Gaussian noise travel together. It also tells you when to stop averaging: if your errors are not Gaussian (faulty sensors, heavy tails), the mean is no longer the best summary, and squared loss is no longer the right loss.

</details>
