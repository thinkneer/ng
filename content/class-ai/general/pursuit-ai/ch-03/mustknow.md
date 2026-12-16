# Chapter 3 · Linear Maps, Rank and Projection — must know

## Most-repeated board questions

No board sets this book. These are the problem types the chapter teaches; stars are our estimate of how often each idea comes back in research papers and interviews. ★★★ almost always · ★★ often · ★ sometimes.

1. ★★★ Find the rank, null space and column space of a matrix, and use rank–nullity.
2. ★★★ Derive the projection matrix from orthogonality and prove its properties.
3. ★★★ Spot a hidden null space in a regression (dependent features) and say what it does to the weights.
4. ★★ Solve least squares by QR and back substitution, and explain why it beats the normal equations.
5. ★★ Use the four subspaces to decide when $A\mathbf x=\mathbf b$ can be solved.
6. ★ Count the parameters of a low-rank update and say what low rank can and cannot claim.

## Must-know lines and definitions

- **Linear map:** respects addition and scaling; fixed by where the basis vectors land.
- **Columns of a matrix:** the images of the basis vectors $\mathbf e_1,\dots,\mathbf e_n$.
- **Matrix–vector product, column view:** a weighted sum of the columns, weights from $\mathbf x$.
- **Matrix product meaning:** $BA$ is the map "first $A$, then $B$".
- **Column space:** every output $A\mathbf x$; what the map can reach.
- **Null space:** every input with $A\mathbf x=\mathbf 0$; what the map destroys.
- **Rank of a matrix:** the number of independent columns, equal to the number of independent rows.
- **Rank–nullity theorem:** rank plus nullity equals the number of columns.
- **Row space and null space:** orthogonal, and together they fill the input space.
- **Column space and left null space:** orthogonal, and together they fill the output space.
- **Solvability of Ax = b:** solvable exactly when $\mathbf b$ is in the column space.
- **Dependent features in regression:** a null-space direction; the weights are not identifiable.
- **Projection (hat) matrix:** $X(X^\top X)^{-1}X^\top$; symmetric, idempotent, trace $p$.
- **Leverage of a reading:** the diagonal entry $h_{ii}$ of the hat matrix; average $p/n$.
- **Residual degrees of freedom:** $n-p$, the trace of $I-P$.
- **QR factorisation:** $X=QR$ with orthonormal $Q$ and upper-triangular $R$.
- **Condition number of the normal matrix:** $\kappa(X^\top X)=\kappa(X)^2$.
- **Rank-one matrix:** an outer product $\mathbf u\mathbf v^\top$; every column a multiple of $\mathbf u$.
- **Low-rank update cost:** $(m+n)k$ numbers instead of $mn$.

## Key formulas

:::formula Rank–nullity theorem
$\dim C(A)+\dim N(A)=n$, the number of columns. Slip: using the number of rows.
:::

:::formula Projection onto the column space
$P=X(X^\top X)^{-1}X^\top$, $\hat{\mathbf y}=P\mathbf y$, $\mathbf e=(I-P)\mathbf y$. Needs independent columns.
:::

:::formula Properties of a projection matrix
$P^2=P$, $P^\top=P$, $\operatorname{tr}P=p$; eigenvalues 0 or 1.
:::

:::formula Noise variance estimate
$\hat\sigma^2=\lVert\mathbf e\rVert^2/(n-p)$: divide by the residual's degrees of freedom.
:::

:::formula Least squares by QR
$X=QR$, then $R\hat{\mathbf w}=Q^\top\mathbf y$ by back substitution; $P=QQ^\top$.
:::

:::formula Low-rank matrix
$M=UV^\top=\sum_{i=1}^k\mathbf u_i\mathbf v_i^\top$: rank at most $k$, $(m+n)k$ numbers.
:::

## Answer skeletons

:::skeleton Find the four subspaces of a matrix
1. Eliminate to find the pivots; their number is the rank $r$.
2. Pivot columns of the original matrix: a basis of the column space.
3. One null-space vector per free variable (set it to 1, the others to 0).
4. Write all four dimensions: $r$, $n-r$, $r$, $m-r$, and check they add up.
:::

:::skeleton Are these regression weights trustworthy?
1. Compute the rank of $X$; compare with the number of columns.
2. If deficient, find the null vector: which combination of features is constant?
3. Only combinations orthogonal to the null space are identifiable.
4. Fix: drop or merge a column, or report only identifiable combinations.
:::

## Quick 1-mark facts (MCQ, A–R)

- **The word "matrix":** first used by Sylvester in 1850.
- **Cayley's memoir on matrices:** 1858, the first abstract definition of a matrix.
- **Frobenius and rank:** defined in his 1878 paper on bilinear forms.
- **Householder reflections for triangularising:** 1958.
- **Golub's least squares by QR:** Numerische Mathematik, 1965.
- **Läuchli's matrix:** 1961; columns differing by $\varepsilon$ break the normal equations.
- **LoRA paper:** Hu and colleagues, 2021.
- **Two linear layers with nothing between:** equal to one linear layer.

## Mark-losing traps

:::tip Order of a matrix product
$AB\ne BA$ in general: $BA$ means apply $A$ first.
:::

:::tip Full rank on noisy data
Exact rank of measured data is almost always full; ask how close it is to low rank.
:::

:::tip Never invert to fit
Forming $(X^\top X)^{-1}$ explicitly loses digits; use QR or a least-squares solver.
:::

:::tip Dummy-variable trap
An intercept plus one 0/1 column per category is rank-deficient; drop one category.
:::
