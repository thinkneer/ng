## Derivation sheet: Rank–nullity and row rank equals column rank

*About 10 lines on paper, then the four-subspace picture from memory.*

**To prove:** for an $m\times n$ matrix $A$, $\dim C(A)+\dim N(A)=n$; and the row space has the same dimension as the column space.

<figure class="fig">
<svg viewBox="0 0 320 150" role="img" aria-label="A basis of the input space split into null-space vectors v, sent to zero, and the remaining vectors u, whose images form a basis of the column space" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="20" y="20" width="110" height="110"/>
<rect x="200" y="20" width="100" height="110"/>
<path d="M20,75 H130" stroke-dasharray="4 3"/>
<path d="M130,48 L198,48" class="u" stroke-width="2"/><path d="M189,43 l9,5 l-9,5" class="u" stroke-width="2"/>
<path d="M130,104 L240,118" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none">
<text x="28" y="44">u₁ … uₙ₋ₖ</text><text x="28" y="60">(extend)</text>
<text x="28" y="98">v₁ … vₖ</text><text x="28" y="114">basis of N(A)</text>
<text x="208" y="44">Au₁ … Auₙ₋ₖ</text><text x="208" y="60">basis of C(A)</text>
<circle cx="246" cy="118" r="3"/><text x="254" y="122">0</text>
<text x="40" y="146">ℝⁿ</text><text x="236" y="146">ℝᵐ</text>
</g>
</svg>
<figcaption>Extend a basis of the null space; the images of the new vectors are a basis of the column space.</figcaption>
</figure>

1. Let $\mathbf v_1,\dots,\mathbf v_k$ be a basis of $N(A)$. Extend it with $\mathbf u_1,\dots,\mathbf u_{n-k}$ to a basis of $\mathbb R^n$.
2. **Spanning.** Any $\mathbf x=\sum a_j\mathbf v_j+\sum c_i\mathbf u_i$, so $A\mathbf x=\sum c_iA\mathbf u_i$ (each $A\mathbf v_j=\mathbf 0$). The $A\mathbf u_i$ span $C(A)$.
3. **Independence.** Suppose $\sum c_iA\mathbf u_i=\mathbf 0$. Then $A(\sum c_i\mathbf u_i)=\mathbf 0$, so $\sum c_i\mathbf u_i\in N(A)$ and equals some $\sum a_j\mathbf v_j$.
4. That gives a combination of the whole basis equal to zero, so every $c_i=0$ (and every $a_j=0$).
5. Hence $\dim C(A)=n-k$:
$$\boxed{\dim C(A)+\dim N(A)=n}$$
6. **Row rank.** $A\mathbf x=\mathbf 0$ says $\mathbf x$ is orthogonal to every row, so $N(A)$ is exactly the orthogonal complement of the row space in $\mathbb R^n$.
7. A subspace and its orthogonal complement have dimensions adding to $n$, so $\dim C(A^\top)=n-\dim N(A)=\dim C(A)$.

**What a complete derivation shows:** the extended basis · spanning, using $A\mathbf v_j=\mathbf 0$ · independence through the null space · the boxed count · the orthogonal-complement step for row rank.

## Derivation sheet: The hat matrix and least squares by QR

*About 12 lines on paper.*

**To prove:** with independent columns, $P=X(X^\top X)^{-1}X^\top$ is the orthogonal projection onto $C(X)$, with $P^2=P$, $P^\top=P$, $\operatorname{tr}P=p$; and if $X=QR$ then $R\hat{\mathbf w}=Q^\top\mathbf y$ and $P=QQ^\top$.

<figure class="fig">
<svg viewBox="0 0 320 150" role="img" aria-label="A target vector y above a shaded plane, the column space; its foot P y in the plane and the residual e standing at right angles" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M20,120 L210,120 L300,70 L110,70 Z" class="uf" fill-opacity="0.15" stroke="none"/>
<path d="M20,120 L210,120 L300,70 L110,70 Z" stroke-width="1"/>
<path d="M80,105 L190,20" stroke-width="2"/>
<path d="M80,105 L190,96" class="u" stroke-width="3"/>
<path d="M190,96 L190,20" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 3"/>
<path d="M180,97 V87 H190" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="196" y="18">y</text><text x="120" y="114">Py = Xŵ</text><text x="196" y="58">e = (I − P)y</text><text x="230" y="134">C(X)</text>
</g>
</svg>
<figcaption>The fit is the foot of the perpendicular; the residual is orthogonal to the whole column space.</figcaption>
</figure>

1. Require the residual to be orthogonal to every column: $X^\top(\mathbf y-X\hat{\mathbf w})=\mathbf 0$.
2. $X^\top X$ is invertible ($N(X^\top X)=N(X)=\{\mathbf 0\}$), so $\hat{\mathbf w}=(X^\top X)^{-1}X^\top\mathbf y$ and $\hat{\mathbf y}=P\mathbf y$.
3. $P^2=X(X^\top X)^{-1}X^\top X(X^\top X)^{-1}X^\top=P$.
4. $P^\top=X\big((X^\top X)^{-1}\big)^\top X^\top=P$, since $X^\top X$ is symmetric.
5. $\operatorname{tr}P=\operatorname{tr}\big((X^\top X)^{-1}X^\top X\big)=\operatorname{tr}I_p=p$.
6. Now let $X=QR$ with $Q^\top Q=I_p$ and $R$ upper triangular with non-zero diagonal.
7. The normal equations become $R^\top Q^\top QR\hat{\mathbf w}=R^\top Q^\top\mathbf y$, that is $R^\top R\hat{\mathbf w}=R^\top Q^\top\mathbf y$.
8. $R^\top$ is invertible, so
$$\boxed{R\hat{\mathbf w}=Q^\top\mathbf y}$$
9. Then $P=QR(R^\top R)^{-1}R^\top Q^\top=QRR^{-1}R^{-\top}R^\top Q^\top=QQ^\top$.

**What a complete derivation shows:** orthogonality as the starting point · why the inverse exists · the three properties with reasons · the QR substitution · cancelling $R^\top$ · $P=QQ^\top$.

## Famous problem: Läuchli's matrix

Peter Läuchli (1961) gave a three-row, two-column least-squares problem that breaks the normal equations:
$$X=\begin{pmatrix}1&1\\\varepsilon&0\\0&\varepsilon\end{pmatrix},\qquad\mathbf y=\begin{pmatrix}2\\\varepsilon\\\varepsilon\end{pmatrix}$$
For which $\varepsilon$ does forming $X^\top X$ in double precision destroy the problem, and why does QR survive?

*Try it on paper first. Write $X^\top X$ exactly. Double precision cannot tell $1+\delta$ from 1 when $\delta$ is below about $1.1\times10^{-16}$.*

<details><summary>Our worked solution</summary>

**The exact problem is easy.** $X\,(1,1)^\top=(2,\varepsilon,\varepsilon)^\top=\mathbf y$, so the fit is perfect and $\hat{\mathbf w}=(1,1)$ for every $\varepsilon\ne0$.

**The normal equations.**
$$X^\top X=\begin{pmatrix}1+\varepsilon^2&1\\1&1+\varepsilon^2\end{pmatrix}$$
Its determinant is $2\varepsilon^2+\varepsilon^4$: all the information sits in $\varepsilon^2$. Rounding $1+\varepsilon^2$ to the nearest double loses $\varepsilon^2$ completely once $\varepsilon^2\le2^{-53}\approx1.1\times10^{-16}$, that is
$$\boxed{\varepsilon\lesssim1.05\times10^{-8}}$$
Then the stored matrix has four equal entries and is exactly singular. Above that threshold the matrix is stored, but $\varepsilon^2$ keeps only part of its digits: at $\varepsilon=10^{-6}$ our run gave the normal equations an error of $5\times10^{-13}$ and QR one of $1\times10^{-16}$.

**QR.** The first column has length $\sqrt{1+\varepsilon^2}$ and the second column's leftover after removing its shadow is about $(0,-\varepsilon,\varepsilon)$, of length $\sqrt2\,\varepsilon$. Both are computed from $\varepsilon$, never from $\varepsilon^2$ added to 1, so $R$ keeps $\varepsilon$ to full relative precision and back substitution returns $(1,1)$.

**Why it matters now:** $\kappa(X)=\sqrt{2}/\varepsilon\cdot(1+O(\varepsilon^2))$, about $1.4\times10^8$ at $\varepsilon=10^{-8}$: an ordinary number for data with two nearly duplicated features (two sensors on the same pipe). Squaring it to $2\times10^{16}$ crosses the limit of double precision. Every serious least-squares routine factors $X$ instead.

</details>
