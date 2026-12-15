# Chapter 2 · Vectors, Inner Products and the Geometry of Meaning — must know

## Most-repeated board questions

No board sets this book. These are the problem types the chapter teaches; stars are our estimate of how often each idea comes back in research papers and interviews. ★★★ almost always · ★★ often · ★ sometimes.

1. ★★★ Prove Cauchy–Schwarz and its equality case, and deduce the triangle inequality.
2. ★★★ Project a vector onto a line or a subspace and check the leftover is orthogonal.
3. ★★★ Explain why random high-dimensional vectors are nearly orthogonal, and use it (attention's √d, nearest neighbours).
4. ★★ Orthonormalise vectors by Gram–Schmidt, and say why the modified form is safer.
5. ★★ Choose between dot product, cosine and distance for a similarity task.
6. ★ Build word or character vectors from counts, weight them by PMI and critique analogy results.

## Must-know lines and definitions

- **Vector space:** a set whose elements can be added and scaled under the usual rules.
- **Inner product properties:** symmetric, linear in each argument, positive for non-zero vectors.
- **Norm from an inner product:** the square root of a vector's inner product with itself.
- **Cosine similarity:** the inner product divided by both lengths; blind to length.
- **Orthogonal vectors:** vectors whose inner product is zero.
- **Cauchy–Schwarz inequality:** the absolute inner product never exceeds the product of the lengths.
- **Cauchy–Schwarz equality case:** equality holds exactly when the vectors are parallel.
- **Projection onto a line:** $(\mathbf a\cdot\mathbf b/\mathbf b\cdot\mathbf b)\,\mathbf b$; the leftover is orthogonal to $\mathbf b$.
- **Orthonormal basis:** unit vectors, pairwise orthogonal; coordinates are plain inner products.
- **Gram–Schmidt process:** subtract each vector's shadows on the finished ones, then normalise.
- **Correlation as a cosine:** Pearson's r is the cosine between centred data columns.
- **Distributional hypothesis:** words used in similar contexts tend to have similar meanings.
- **Pointwise mutual information:** log of how much more often two items co-occur than chance.
- **Random directions in d dimensions:** expected squared cosine is $1/d$; nearly orthogonal.
- **Gaussian norm concentration:** length about $\sqrt d$, spread about 0.71 whatever $d$.
- **Distance concentration:** for random points, farthest and nearest neighbours become almost equally far.
- **Johnson–Lindenstrauss lemma:** n points keep distances within 1 ± ε in about log n / ε² dimensions.

## Key formulas

:::formula Cosine similarity
$\cos\theta=\dfrac{\mathbf a\cdot\mathbf b}{\lVert\mathbf a\rVert\lVert\mathbf b\rVert}$. Slip: using it on uncentred data and calling it correlation.
:::

:::formula Cauchy–Schwarz inequality
$\lvert\mathbf a\cdot\mathbf b\rvert\le\lVert\mathbf a\rVert\lVert\mathbf b\rVert$, equality iff parallel.
:::

:::formula Projection onto a line
$\operatorname{proj}_{\mathbf b}\mathbf a=\dfrac{\mathbf a\cdot\mathbf b}{\mathbf b\cdot\mathbf b}\mathbf b$; for unit $\mathbf q$ the matrix is $\mathbf q\mathbf q^\top$.
:::

:::formula Distance between unit vectors
$\lVert\mathbf a-\mathbf b\rVert^2=2-2\cos\theta$: cosine and distance rank alike.
:::

:::formula Random directions
$\mathbb E[\cos\theta]=0$, $\mathbb E[\cos^2\theta]=1/d$; typical angle $90^\circ\pm57.3^\circ/\sqrt d$.
:::

:::formula Scaled attention score
$\mathbf q\cdot\mathbf k/\sqrt d$: unit-variance components give score variance $d$ before scaling.
:::

## Answer skeletons

:::skeleton Prove an inequality about inner products
1. Write a squared length that must be non-negative, with a free parameter $t$.
2. Expand by linearity.
3. Minimise over $t$ (or use the discriminant).
4. Read off the equality case from "length zero".
:::

:::skeleton Is this similarity search trustworthy?
1. Are the vectors normalised? If not, length (frequency) is in the score.
2. Are they centred? A shared component pushes every cosine up.
3. Compare the top cosines with the random level $1/\sqrt d$.
4. Test on held-out pairs against a baseline.
:::

## Quick 1-mark facts (MCQ, A–R)

- **Cauchy's inequality for sums:** published in 1821; Bunyakovsky (1859) and Schwarz (1888) gave integral versions.
- **Gram and Schmidt:** Gram published in 1883, Schmidt in 1907; Laplace used the idea earlier.
- **Vector space model of retrieval:** Salton, Wong and Yang, 1975.
- **Word2vec paper:** Mikolov and colleagues, 2013.
- **Johnson–Lindenstrauss lemma:** 1984.
- **Count vectors' cosines:** never negative, because all counts are non-negative.
- **Unit-ball volume in high dimension:** largest at d = 5, then tends to zero.

## Mark-losing traps

:::tip Cosine is not correlation
Only centred columns give Pearson's r; raw cosines are inflated by the means.
:::

:::tip Normalise rows, not the matrix
`np.linalg.norm(X)` is one number; use `axis=1, keepdims=True` for cosines.
:::

:::tip Classical Gram–Schmidt is fragile
Project the updated vector (modified form) or use QR; check $Q^\top Q=I$.
:::

:::tip Analogy scores need controls
Excluding the input words can inflate them; always report a baseline.
:::
