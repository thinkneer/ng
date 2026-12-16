# Chapter 3 · Linear Maps, Rank and Projection

Chapter 2 measured single vectors: their lengths, angles and shadows. A learning system does something else with them: it **transforms** them. Every layer of a neural network, every regression, every change of units and every sensor calibration takes a vector in and sends a vector out, and the simplest such machines are linear. A matrix is two things at once: a table of data, and a machine that moves space. Seeing it as a machine answers three questions this chapter is about: what can the machine produce, what does it destroy, and how do we find the output closest to a target it cannot hit. The last question is Chapter 1's least squares, now seen whole.

:::tip You need from earlier
- Solving simultaneous linear equations and matrix multiplication (Class 12 Maths, Matrices)
- Least squares and the normal equations $X^\top X\mathbf w=X^\top\mathbf y$ (Chapter 1)
- Projection onto a line, orthonormal vectors and Gram–Schmidt (Chapter 2)
- The cosine and Cauchy–Schwarz (Chapter 2)
:::

## A matrix is a machine that moves space

A map $f$ from $\mathbb R^n$ to $\mathbb R^m$ is **linear** if it respects the two vector operations: $f(\mathbf a+\mathbf b)=f(\mathbf a)+f(\mathbf b)$ and $f(c\mathbf a)=cf(\mathbf a)$. That single demand has a large consequence. Any $\mathbf x$ is $x_1\mathbf e_1+\dots+x_n\mathbf e_n$, so

$$f(\mathbf x)=x_1f(\mathbf e_1)+\dots+x_nf(\mathbf e_n)$$

The whole map is fixed by where the $n$ basis vectors land. Write those landing points as the columns of a table and you have the matrix.

:::formula Matrix–vector product, column view
$$A\mathbf x=x_1\mathbf a_1+x_2\mathbf a_2+\dots+x_n\mathbf a_n$$

$\mathbf a_j$ = column $j$ of $A$ = where $\mathbf e_j$ lands. The output is always a weighted sum of the columns.
:::

So the usual rule "row times column" is a bookkeeping device; the meaning is "mix the columns with weights $\mathbf x$". Doing one map after another is again linear, and its matrix is the product: $B(A\mathbf x)=(BA)\mathbf x$. That is *why* matrix multiplication is defined the way it is, and why order matters: rotating then stretching is not stretching then rotating.

```ng-figure
id: c03-map-grid
title: Where the unit square goes
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="The unit square with sides e1 and e2, and its image under A, a parallelogram with sides A e1 = (2, 0) and A e2 = (1, 1)" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,170 L160,170 L220,110 L100,110 Z" class="uf" fill-opacity="0.18" stroke="none"/>
<path d="M40,170 L100,170 L100,110 L40,110 Z" stroke-dasharray="4 3"/>
<path d="M40,170 L160,170" class="u" stroke-width="3"/><path d="M151,165 l9,5 l-9,5" class="u" stroke-width="2"/>
<path d="M40,170 L100,110" class="u" stroke-width="3"/><path d="M90,113 l10,-3 l-3,10" class="u" stroke-width="2"/>
<path d="M160,170 L220,110 L100,110" stroke-width="1"/>
<path d="M40,170 L40,110" stroke="#E0B400" stroke-width="2"/>
<path d="M40,170 L100,170" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none">
<circle cx="40" cy="170" r="3"/>
<text x="62" y="188">e₁</text><text x="150" y="188">Ae₁</text>
<text x="18" y="106">e₂</text><text x="98" y="100">Ae₂</text>
<text x="196" y="40">A = [2 1; 0 1]</text>
<text x="196" y="56">columns = Ae₁, Ae₂</text>
</g>
</svg>
caption: The dashed unit square (sides e₁, e₂) is carried to the shaded parallelogram. The columns of A are exactly where e₁ and e₂ land; the area doubles.
part: 120, 170 | Image of e₁ | $A\mathbf e_1=(2,0)$, the first column.
part: 70, 140 | Image of e₂ | $A\mathbf e_2=(1,1)$, the second column.
part: 172, 136 | Image of the square | Every point $\mathbf x$ of the square goes to $x_1\mathbf a_1+x_2\mathbf a_2$.
```

Here is the column view and the order of composition, checked:

```python
import numpy as np
A = np.array([[2., 1.],
              [0., 1.]])
e1, e2 = np.eye(2)
print("A e1:", A @ e1, "A e2:", A @ e2)   # the columns
x = np.array([1., 2.])
print("A x:", A @ x, "= 1*col1 + 2*col2:", A[:, 0] + 2 * A[:, 1])
R = np.array([[0., -1.],
              [1., 0.]])                # turn 90 degrees
print("R(Ax):", R @ (A @ x), "(RA)x:", (R @ A) @ x)
print("AR == RA?", np.allclose(A @ R, R @ A))
```

It prints the columns $(2,0)$ and $(1,1)$, $A\mathbf x=(4,2)$ both ways, $R(A\mathbf x)=(RA)\mathbf x=(-2,4)$, and `False`: the order matters.

A linear layer of a network, $\mathbf h=W\mathbf x$, is this machine. Stack two of them with nothing in between and you get $W_2W_1\mathbf x$, one matrix again: depth adds nothing until a non-linearity sits between the layers (Chapter 17).

<aside class="discovery"><span class="discovery__kicker">Discovery · London, 1850–1858</span><b class="discovery__title">A table becomes an object</b><p>James Joseph Sylvester first used the word "matrix" in 1850, for an oblong arrangement of numbers from which determinants could be formed. In 1858 his friend Arthur Cayley, then working as a lawyer, published <i>A Memoir on the Theory of Matrices</i>: the first abstract definition of a matrix, with addition, multiplication and inverses, treating the whole table as one quantity you can calculate with.</p><p class="discovery__why"><b>Why it matters here:</b> once a table is a single object, "apply this map, then that one" becomes one multiplication, which is what every network layer does.</p></aside>

```ng-numerical
id: c03-image
title: Where does the map send x?
question: $A=\begin{pmatrix}{{a}}&{{b}}\\{{c}}&{{d}}\end{pmatrix}$ and $\mathbf x=({{p}},{{q}})$. Find the second component of $A\mathbf x$ using the column view.
var: a | 1 | 5 | 1
var: b | -3 | 3 | 1
var: c | -2 | 4 | 1
var: d | 1 | 5 | 1
var: p | -2 | 4 | 1
var: q | 1 | 5 | 1
answer: p*c+q*d
dp: 0
step: $A\mathbf x={{p}}\cdot({{a}},{{c}})+{{q}}\cdot({{b}},{{d}})$
step: Second component: ${{p}}\cdot{{c}}+{{q}}\cdot{{d}}=$ **{{p*c+q*d}}**
```

```ng-video
id: watch-linear-maps
title: Linear transformations and matrices | Chapter 3, Essence of linear algebra
youtube: https://www.youtube.com/watch?v=kYB8IZa5AuE
channel: 3Blue1Brown
note: Matrices as maps that keep grid lines straight and evenly spaced. Afterwards, draw on paper where the unit square goes under the matrix with columns (1, 2) and (−1, 1).
```

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/stevenstrogatz/status/762444315746406401">Linear transformations and matrices</a> · Steven Strogatz (@stevenstrogatz), 2016. A mathematician recommending the animated lesson that shows a matrix as "where the basis vectors land". After it, write the column view of $A\mathbf x$ from memory. <i>Opens X in a new tab.</i></aside>

**In one breath:** a linear map is fixed by where the basis vectors go, and those images are the columns of its matrix. $A\mathbf x$ mixes the columns with weights $\mathbf x$; a product of matrices is one map after another.

## What a map can reach, and what it destroys

Two sets decide everything about $A$ ($m\times n$).

- The **column space** $C(A)$: every output $A\mathbf x$, that is, every combination of the columns. It is where the machine can reach.
- The **null space** $N(A)$: every input with $A\mathbf x=\mathbf 0$. It is what the machine destroys.

Both are subspaces (closed under adding and scaling). The **rank** $r$ is the dimension of the column space: the number of independent columns, the number of genuinely different directions the output can take.

Why should an engineer care? Take three sensors in a chilled-water loop: supply temperature $s$, return temperature $r$, and a third channel the controller computes as $\Delta T=r-s$. Put 50 readings of each in the columns of $X$. The three columns are not independent: $s-r+\Delta T=0$ for every row, so $\mathbf n=(1,-1,1)$ is in the null space and the rank is 2, not 3. Now fit a load model $\mathbf y\approx X\mathbf w$. If $\mathbf w$ fits, so does $\mathbf w+t\mathbf n$ for every $t$: **the data cannot tell those weights apart**. Any story you tell about "the weight on supply temperature" is fiction.

```python
rng = np.random.default_rng(3)
s = 7 + rng.normal(0, 0.5, 50)          # supply, deg C
r = s + 5 + rng.normal(0, 0.8, 50)      # return, deg C
X = np.column_stack([s, r, r - s])      # 50 x 3
print("rank:", np.linalg.matrix_rank(X), "of", X.shape[1])
n = np.array([1., -1., 1.])             # s - r + (r - s) = 0
print("X n =", np.abs(X @ n).max())
y = 3 * (r - s) + rng.normal(0, 0.2, 50)  # kW, say
w1 = np.array([0., 0., 3.])
w2 = w1 + 2 * n                         # another answer
print("same fit:", np.allclose(X @ w1, X @ w2), w2)

def rank_by_elimination(M, tol=1e-9):
    M = M.astype(float).copy()
    r = 0
    for c in range(M.shape[1]):
        p = r + np.argmax(np.abs(M[r:, c]))   # best pivot
        if abs(M[p, c]) < tol:
            continue                          # no pivot here
        sw = [r, p]
        M[sw] = M[sw[::-1]]                  # swap rows
        M[r + 1:] -= np.outer(M[r + 1:, c] / M[r, c], M[r])
        r += 1
        if r == M.shape[0]:
            break
    return r
print("by elimination:", rank_by_elimination(X, 1e-8))
```

It prints rank 2 of 3, $X\mathbf n=0$, and `same fit: True` for $\mathbf w=(0,0,3)$ and $(2,-2,5)$: two different "explanations", identical predictions. Elimination counts the same rank by counting pivots. (`matrix_rank` uses a different method, the SVD of Chapter 4, which is how it decides what "zero" means in floating point.)

Counting pivots also proves the central fact. Elimination turns $A\mathbf x=\mathbf 0$ into $r$ pivot equations; each of the $n-r$ free variables can be chosen at will and the pivots are then fixed. So the solutions form a space of dimension $n-r$:

:::formula Rank–nullity theorem
$$\dim C(A)+\dim N(A)=n$$

Rank plus nullity = number of inputs. Every input direction is either passed on (rank) or destroyed (nullity); none is lost in between.
:::

A cleaner proof without elimination is on the derivation sheet. The theorem is a conservation law for dimensions: a $3\times 5$ matrix has rank at most 3, so it destroys at least 2 input directions, always.

<aside class="discovery"><span class="discovery__kicker">Discovery · Berlin, 1878</span><b class="discovery__title">Frobenius names the rank</b><p>In a long 1878 paper on linear substitutions and bilinear forms, Georg Frobenius defined the rank of a matrix and used it to classify them. He did not even use the word "matrix" there; he began to only in 1896, after reading Cayley's memoir.</p><p class="discovery__why"><b>Why it matters here:</b> one integer tells you how many independent things a data table really says.</p></aside>

```ng-mnemonic
id: c03-rank-nullity
title: Rank plus nullity is…
trick: **Every input direction is either passed on or crushed**
meaning: rank (passed on) + nullity (crushed to zero) = $n$, the number of columns.
prompt: State rank–nullity in words.
```

```ng-derive
id: c03-derive-rank-nullity
title: Prove rank–nullity
prompt: For an $m\times n$ matrix $A$, prove $\dim C(A)+\dim N(A)=n$ by extending a basis of the null space.
time: 10
check: Take a basis $\mathbf v_1,\dots,\mathbf v_k$ of $N(A)$ and extend it to a basis of $\mathbb R^n$ with $\mathbf u_1,\dots,\mathbf u_{n-k}$ | 1
check: The images $A\mathbf u_i$ span $C(A)$, because $A\mathbf v_j=\mathbf 0$ | 1
check: They are independent: $\sum c_iA\mathbf u_i=\mathbf 0$ puts $\sum c_i\mathbf u_i$ in $N(A)$, forcing all $c_i=0$ | 2
check: So $\dim C(A)=n-k$ | 1
```

```ng-fill
id: c03-rank-check
title: Rank and nullity at a glance
cols: Matrix | Rank | Nullity
row: $5\times8$ with 3 independent columns | 3 | [[5]]
row: Columns $s$, $r$, $r-s$ (50 rows) | [[2]] | [[1]]
row: $4\times4$, invertible | [[4]] | [[0]]
```

**Before you read on.** The next section builds the matrix $P=X(X^\top X)^{-1}X^\top$ that projects onto the column space of a $100\times3$ data matrix $X$ of rank 3. $P$ is $100\times100$, so its diagonal has 100 entries. Guess their sum, $\operatorname{tr}P$, before the section tells you.

```ng-video
id: watch-column-null
title: Inverse matrices, column space and null space | Chapter 7, Essence of linear algebra
youtube: https://www.youtube.com/watch?v=uQhTuRlWMxw
channel: 3Blue1Brown
note: Rank as "how many dimensions survive" and the null space as what gets squashed to the origin. Afterwards, write a 3 × 3 matrix of rank 1 and its null space.
```

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/MITOCW/status/1485655814476115969">Finding the nullspace</a> · MIT OpenCourseWare (@MITOCW), 2022. A short board lecture by Gilbert Strang on solving $A\mathbf x=\mathbf 0$ by elimination. Follow it, then find the null space of the sensor matrix by hand. <i>Opens X in a new tab.</i></aside>

**In one breath:** the column space is what a map can reach, the null space what it crushes, and rank + nullity = number of inputs. Dependent columns put a direction in the null space, and then the data cannot pin down the weights.

## The four fundamental subspaces

Every $m\times n$ matrix carries four subspaces, two in the input space and two in the output space:

| Space | Lives in | Dimension |
|---|---|---|
| Row space $C(A^\top)$ | $\mathbb R^n$ | $r$ |
| Null space $N(A)$ | $\mathbb R^n$ | $n-r$ |
| Column space $C(A)$ | $\mathbb R^m$ | $r$ |
| Left null space $N(A^\top)$ | $\mathbb R^m$ | $m-r$ |

They meet at right angles in pairs. $A\mathbf x=\mathbf 0$ says exactly that every row of $A$ has zero dot product with $\mathbf x$: the null space is precisely the set of vectors orthogonal to the whole row space. So the two split $\mathbb R^n$, and the row space has dimension $n-(n-r)=r$: **row rank = column rank**, a fact that is far from obvious when you look at a table of numbers. The same argument on $A^\top$ splits $\mathbb R^m$ into the column space and the left null space.

```ng-figure
id: c03-four-subspaces
title: The four subspaces of A
svg:
<svg viewBox="0 0 340 210" role="img" aria-label="Left: the input space split into row space and null space at right angles. Right: the output space split into column space and left null space. A carries the row space onto the column space and the null space to zero." fill="none" stroke="currentColor" stroke-width="1.5" font-size="10">
<g fill="currentColor" stroke="none"><text x="34" y="16">ℝⁿ (inputs)</text><text x="226" y="16">ℝᵐ (outputs)</text></g>
<rect x="20" y="26" width="110" height="84" class="u" stroke-width="2"/>
<rect x="20" y="128" width="110" height="64"/>
<rect x="210" y="26" width="110" height="84" class="u" stroke-width="2"/>
<rect x="210" y="128" width="110" height="64"/>
<path d="M130,68 L208,68" stroke-width="2"/><path d="M199,63 l9,5 l-9,5" stroke-width="2"/>
<path d="M130,160 L258,122" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none">
<circle cx="264" cy="120" r="3.5"/><text x="272" y="123">0</text>
<text x="26" y="42">Row space C(Aᵀ)</text><text x="26" y="56">dim r</text>
<text x="26" y="144">Null space N(A)</text><text x="26" y="158">dim n − r</text>
<text x="216" y="42">Column space C(A)</text><text x="216" y="56">dim r</text>
<text x="216" y="144">Left null N(Aᵀ)</text><text x="216" y="158">dim m − r</text>
<text x="146" y="60">Ax = b</text><text x="160" y="178">Ax = 0</text>
<text x="66" y="123">⊥</text><text x="300" y="123">⊥</text>
</g>
</svg>
caption: A carries the row space one-to-one onto the column space and crushes the null space to 0. Each pair of subspaces is orthogonal and fills its space.
part: 75, 88 | Row space | Combinations of the rows; dimension $r$. $A$ is one-to-one here.
part: 100, 182 | Null space | Inputs sent to $\mathbf 0$; dimension $n-r$; orthogonal to every row.
part: 265, 88 | Column space | Everything $A$ can reach; dimension $r$.
part: 292, 182 | Left null space | Directions no output can have; dimension $m-r$. Residuals of least squares live here.
```

```ng-draw
id: c03-draw-four
title: Draw the big picture from memory
svg: ref: notes#c03-four-subspaces
time: 4
```

This picture settles when $A\mathbf x=\mathbf b$ can be solved: exactly when $\mathbf b$ lies in the column space, which is the same as $\mathbf b$ being orthogonal to the left null space. With a tall data matrix ($m=50$ rows, $n=3$ columns) the column space is a thin 3-dimensional slice of $\mathbb R^{50}$, and a noisy $\mathbf y$ is almost never in it. Least squares then does the only sensible thing: it splits $\mathbf y$ into a part in $C(X)$ and a part in $N(X^\top)$. The second part is the residual, and "residual orthogonal to every column", $X^\top\mathbf e=\mathbf 0$, is exactly the normal equations of Chapter 1.

```ng-explain
id: c03-explain-solvable
prompt: In three lines, explain using the four subspaces why a noisy target with 50 readings can almost never be fitted exactly by 3 features, and what least squares does instead.
lines: 3
answer: Three columns reach only a 3-dimensional slice of the 50-dimensional space of targets, and noise pushes y out of it. Least squares splits y into its projection on the column space and a residual in the left null space, orthogonal to every column.
```

```ng-video
id: watch-four-subspaces
title: 10. The Four Fundamental Subspaces
youtube: https://www.youtube.com/watch?v=nHlE7EgJFds
channel: MIT OpenCourseWare
note: Gilbert Strang introduces the four subspaces and their dimensions. Afterwards, write the dimensions of all four for a 5 × 3 matrix of rank 2.
```

**In one breath:** row space and null space split the inputs, column space and left null space split the outputs, at right angles, with dimensions $r$, $n-r$, $r$, $m-r$. $A\mathbf x=\mathbf b$ is solvable when $\mathbf b$ is in the column space; least-squares residuals live in the left null space.

## Projection matrices

Chapter 2 projected onto one line. Projection onto the whole column space of $X$ ($n$ rows, $p$ independent columns) follows from the same requirement: the leftover must be orthogonal to every column. Write the projection as $X\hat{\mathbf w}$; orthogonality says $X^\top(\mathbf y-X\hat{\mathbf w})=\mathbf 0$, so $\hat{\mathbf w}=(X^\top X)^{-1}X^\top\mathbf y$ and

:::formula Projection onto the column space (hat matrix)
$$P=X(X^\top X)^{-1}X^\top,\qquad\hat{\mathbf y}=P\mathbf y$$

$P^2=P$, $P^\top=P$, $\operatorname{tr}P=p$. $I-P$ projects onto the left null space: $\mathbf e=(I-P)\mathbf y$.
:::

$X^\top X$ is invertible exactly when the columns are independent, because $N(X^\top X)=N(X)$ (Problem 7). Each property has a one-line reason:

- **Idempotent**, $P^2=P$: projecting a second time changes nothing. Algebra: the middle $X^\top X$ cancels one inverse.
- **Symmetric**, $P^\top=P$: this is what makes the projection *orthogonal* rather than oblique.
- **Trace = rank**: $\operatorname{tr}\big(X(X^\top X)^{-1}X^\top\big)=\operatorname{tr}\big((X^\top X)^{-1}X^\top X\big)=\operatorname{tr}I_p=p$, using $\operatorname{tr}(AB)=\operatorname{tr}(BA)$.

That answers the question before this section: $\operatorname{tr}P=3$, whatever the 100 rows are. The trace counts the directions the fit can use, the model's **degrees of freedom**; $n-p$ are left for the residual, which is why the noise variance is estimated as $\lVert\mathbf e\rVert^2/(n-p)$ and not $/n$. Each diagonal entry $h_{ii}$ is the **leverage** of row $i$: how strongly $y_i$ pulls its own fitted value. They average $p/n$; one far larger than that marks a point that controls the fit.

```python
X2 = np.column_stack([np.ones(50), s, r])   # 1, supply, return
P = X2 @ np.linalg.inv(X2.T @ X2) @ X2.T    # the hat matrix
print("P@P = P:", np.allclose(P @ P, P),
      " P^T = P:", np.allclose(P, P.T))
print("trace P:", round(np.trace(P), 6))
e = y - P @ y                               # residual
print("X^T e:", np.abs(X2.T @ e).max().round(12))
h = np.diag(P)                              # leverages
print("leverage: mean", h.mean().round(3),
      "max", h.max().round(3))
```

Dropping the dependent column makes $X^\top X$ invertible. The run confirms $P^2=P$, $P^\top=P$, $\operatorname{tr}P=3$, and $X^\top\mathbf e\approx2\times10^{-10}$ (zero up to rounding: forming an explicit inverse costs digits, which is the next section's subject). Leverages average $3/50=0.06$, and the largest is 0.204, more than three times the average: that reading deserves a look.

```ng-derive
id: c03-derive-hat
title: The hat matrix and its properties
prompt: Starting from "the residual is orthogonal to every column of $X$", derive $P=X(X^\top X)^{-1}X^\top$, then prove $P^2=P$, $P^\top=P$ and $\operatorname{tr}P=p$.
time: 10
check: $X^\top(\mathbf y-X\hat{\mathbf w})=\mathbf 0$ gives $\hat{\mathbf w}=(X^\top X)^{-1}X^\top\mathbf y$ | 1
check: $P^2=X(X^\top X)^{-1}(X^\top X)(X^\top X)^{-1}X^\top=P$ | 1
check: $P^\top=P$ using $\big((X^\top X)^{-1}\big)^\top=(X^\top X)^{-1}$ | 1
check: $\operatorname{tr}P=\operatorname{tr}I_p=p$ by the cyclic property | 1
```

```ng-numerical
id: c03-noise-estimate
title: Degrees of freedom left for the noise
question: A fit with $p={{p}}$ columns on $n={{n}}$ readings leaves a residual with $\lVert\mathbf e\rVert^2={{rss}}$. Estimate the noise variance $\hat\sigma^2$.
var: p | 2 | 6 | 1
var: n | 20 | 60 | 5
var: rss | 10 | 90 | 5
answer: rss/(n-p)
dp: 3
step: The residual lives in $n-p={{n-p}}$ dimensions ($\operatorname{tr}(I-P)=n-p$)
step: $\hat\sigma^2={{rss}}/{{n-p}}=$ **{{rss/(n-p):3}}**
```

```ng-video
id: watch-projections
title: 15. Projections onto Subspaces
youtube: https://www.youtube.com/watch?v=Y_Ac6KiQ1t0
channel: MIT OpenCourseWare
note: Strang derives the projection matrix from orthogonality. Afterwards, derive $P$ on paper without looking and check $P^2=P$.
```

**In one breath:** the projection onto the column space is $P=X(X^\top X)^{-1}X^\top$: symmetric, idempotent, with trace equal to the number of columns. The trace counts the fit's degrees of freedom; its diagonal measures each reading's leverage.

## QR: least squares without squaring the trouble

The formula for $P$ is right and the way to compute with it is wrong. Forming $X^\top X$ squares the **condition number** $\kappa$, the factor by which relative errors in the data can grow in the answer: $\kappa(X^\top X)=\kappa(X)^2$ (proved in Chapter 4). In double precision about 16 digits are available, so the normal equations can lose $2\log_{10}\kappa$ of them where a careful method loses about $\log_{10}\kappa$.

The careful method is Chapter 2's Gram–Schmidt, written as matrices. Orthonormalising the columns of $X$ gives $Q$ ($n\times p$, $Q^\top Q=I$); the shadows recorded along the way form an upper-triangular $R$, because column $j$ only needs $\mathbf q_1,\dots,\mathbf q_j$:

:::formula QR factorisation and least squares
$$X=QR,\qquad R\hat{\mathbf w}=Q^\top\mathbf y$$

$R_{ij}=\mathbf q_i\cdot\mathbf x_j$ for $i<j$, $R_{jj}$ = length of what is left. Solve by back substitution; $X^\top X$ is never formed.
:::

Substitute $X=QR$ into the normal equations: $R^\top Q^\top QR\hat{\mathbf w}=R^\top Q^\top\mathbf y$, and $Q^\top Q=I$ with $R^\top$ invertible leaves $R\hat{\mathbf w}=Q^\top\mathbf y$. The projection becomes $P=QQ^\top$, Chapter 2's orthonormal expansion.

```ng-steps
id: c03-ls-by-qr
title: Least squares by QR
step: **Factor** $X=QR$ (modified Gram–Schmidt, or Householder reflections in a library).
step: **Rotate the target:** $\mathbf z=Q^\top\mathbf y$, the coordinates of $\mathbf y$'s shadow in the orthonormal basis.
step: **Back-substitute** $R\hat{\mathbf w}=\mathbf z$ from the last row up: $\hat w_p=z_p/R_{pp}$, then $\hat w_{p-1}$, and so on.
step: **Check:** $X^\top(\mathbf y-X\hat{\mathbf w})\approx\mathbf 0$, and $\lVert\mathbf y\rVert^2-\lVert\mathbf z\rVert^2$ equals the squared residual.
```

```python
def qr_gs(X):                     # Gram-Schmidt, as matrices
    m, n = X.shape
    Q, R = np.zeros((m, n)), np.zeros((n, n))
    for j in range(n):
        v = X[:, j].copy()
        for i in range(j):
            R[i, j] = Q[:, i] @ v  # shadow on q_i
            v -= R[i, j] * Q[:, i]
        R[j, j] = np.linalg.norm(v)
        Q[:, j] = v / R[j, j]
    return Q, R

def back_sub(R, z):               # solve R w = z, R upper
    w = np.zeros(len(z))
    for i in range(len(z) - 1, -1, -1):
        w[i] = (z[i] - R[i, i + 1:] @ w[i + 1:]) / R[i, i]
    return w

Q, Rm = qr_gs(X2)
print("QR = X:", np.allclose(Q @ Rm, X2),
      " R upper:", np.allclose(Rm, np.triu(Rm)))
w_qr = back_sub(Rm, Q.T @ y)
w_ne = np.linalg.solve(X2.T @ X2, X2.T @ y)
print("weights QR:", w_qr.round(4), "NE:", w_ne.round(4))

eps = 1e-8                        # Lauchli's matrix
L = np.array([[1., 1.], [eps, 0.], [0., eps]])
b = np.array([2., eps, eps])      # exact answer w = (1, 1)
G = L.T @ L
print("L^T L:", G.ravel(), " 1 + eps^2 == 1:", 1 + eps**2 == 1)
try:
    print("normal eqs:", np.linalg.solve(G, L.T @ b))
except np.linalg.LinAlgError as err:
    print("normal eqs fail:", err)
Qh, Rh = np.linalg.qr(L)          # Householder QR
print("QR:", back_sub(Rh, Qh.T @ b))
print("cond(L):", f"{np.linalg.cond(L):.2e}")
```

On the sensor data both routes agree to four decimals, weights $(-0.3298,-2.9978,3.0288)$ for intercept, supply and return: the model has rediscovered $3(r-s)$ almost exactly. The second test is Läuchli's matrix (1961), whose columns differ only in entries of size $\varepsilon=10^{-8}$. Its exact $X^\top X$ has diagonal $1+\varepsilon^2$, but $\varepsilon^2=10^{-16}$ is below the rounding level of double precision, so the computer stores a matrix of four 1s: singular. The normal equations fail outright. QR never forms $\varepsilon^2$ and returns $(1,1)$ exactly. $\kappa(L)=1.41\times10^8$: modest for real data, fatal once squared.

```ng-graph
id: c03-digits
title: Digits you keep: QR against the normal equations
x: log10 of the condition number of X | 0 | 12
y: correct digits (rule of thumb) | 0 | 16
curve: QR | max(0, u - x)
curve: normal equations | max(0, u - 2*x)
slider: u | digits the arithmetic carries | 7 | 16 | 1 | 16
preset: double precision | u=16
preset: single precision | u=7
note: A rule of thumb from worst-case bounds, not a law: real errors are often smaller. QR also picks up a $\kappa^2$ term when the residual is large, so its advantage is greatest when the model fits well.
```

```ng-mnemonic
id: c03-never-square
title: Why not just solve the normal equations?
trick: **Square the matrix, square the trouble**
meaning: $\kappa(X^\top X)=\kappa(X)^2$: forming $X^\top X$ can double the digits lost. Factor $X=QR$ instead.
prompt: What happens to the condition number when you form $X^\top X$?
```

<aside class="discovery"><span class="discovery__kicker">Discovery · Oak Ridge and Stanford, 1958–1965</span><b class="discovery__title">Reflections instead of formulas</b><p>Alston Householder showed in 1958 (<i>Journal of the ACM</i>) how to triangularise a matrix with a sequence of reflections, each one a mirror that zeroes a column below the diagonal. In 1965 Gene Golub used those reflections to solve least-squares problems without forming $X^\top X$ (<i>Numerische Mathematik</i>). Library least-squares routines have worked this way ever since.</p><p class="discovery__why"><b>Why it matters here:</b> the algebra of the normal equations was 150 years old; the stable way to compute it is barely sixty.</p></aside>

```ng-numerical
id: c03-back-sub
title: Back substitution by hand
question: Solve $R\mathbf w=\mathbf z$ with $R=\begin{pmatrix}{{a}}&{{b}}\\0&{{c}}\end{pmatrix}$ and $\mathbf z=({{p}},{{q}})$. Give $w_1$.
var: a | 1 | 5 | 1
var: b | -2 | 3 | 1
var: c | 1 | 4 | 1
var: p | 2 | 9 | 1
var: q | 1 | 8 | 1
let: w2 = q/c
answer: (p - b*w2)/a
dp: 3
step: Last row first: $w_2={{q}}/{{c}}={{w2:3}}$
step: Then $w_1=({{p}}-({{b}})({{w2:3}}))/{{a}}=$ **{{(p - b*w2)/a:3}}**
```

**In one breath:** QR is Gram–Schmidt as a factorisation, $X=QR$, and least squares becomes $R\hat{\mathbf w}=Q^\top\mathbf y$ by back substitution. It avoids forming $X^\top X$, which squares the condition number and, in Läuchli's example, destroys the problem completely.

## Low rank: a matrix as a sum of simple pieces

The simplest non-zero matrix is an **outer product** $\mathbf u\mathbf v^\top$: every column is a multiple of $\mathbf u$, so its rank is 1. It stores $m+n$ numbers instead of $mn$. Any rank-$k$ matrix can be written as a sum of $k$ such pieces,

:::formula Rank-k as a sum of outer products
$$M=\sum_{i=1}^k\mathbf u_i\mathbf v_i^\top=UV^\top$$

$U$ is $m\times k$, $V$ is $n\times k$: $(m+n)k$ numbers instead of $mn$. Every column of $M$ lies in the span of the $\mathbf u_i$.
:::

Why that is true follows from this chapter: pick $k$ independent columns $\mathbf u_1,\dots,\mathbf u_k$ of $M$; every other column is a combination of them, and the weights fill the rows of $V$.

This is the idea behind **LoRA** (Hu and colleagues, 2021). To adapt a trained layer $W$ ($4096\times4096$) to a new task, learn only a correction of rank $k=8$, $\Delta W=BA$ with $B$ of size $4096\times8$ and $A$ of size $8\times4096$:

```python
u, v = np.array([1., 2., 3.]), np.array([4., 5.])
print("uv^T:\n", np.outer(u, v), "rank",
      np.linalg.matrix_rank(np.outer(u, v)))
d, k = 4096, 8                    # a layer, a LoRA rank
full, low = d * d, 2 * d * k
print(f"full {full:,}  low-rank {low:,}  ratio {low/full:.4%}")
```

The outer product of $(1,2,3)$ and $(4,5)$ has rank 1; the full layer has 16 777 216 weights and the rank-8 correction 65 536, which is 0.39 % of them.

<aside class="side-note"><b>Established:</b> a rank-$k$ matrix is exactly a sum of $k$ outer products, and LoRA-style updates cut trainable parameters by orders of magnitude. <b>Open:</b> <i>why</i> small-rank updates so often suffice. Aghajanyan and colleagues (2020) measured a low "intrinsic dimension" for fine-tuning; Biderman and colleagues (2024) found that full fine-tuning learns updates of rank 10–100 times larger than typical LoRA settings, and that LoRA learns less on code and maths but forgets less. Whether the needed rank is a property of the task, the model or the training method is not settled.</aside>

But real data is almost never *exactly* low rank: noise makes every column a little independent, and `matrix_rank` will report full rank (the dragon below shows it). The useful question is how *close* a matrix is to low rank, and which rank-$k$ matrix is closest. That needs the singular value decomposition, Chapter 4's subject.

```ng-numerical
id: c03-lora-count
title: What a low-rank update costs
question: A layer is ${{d}}\times{{d}}$. A rank-${{k}}$ correction $BA$ is trained instead of the whole layer. What percentage of the layer's weights does it train?
var: d | 512 | 8192 | 512
var: k | 2 | 64 | 2
answer: 2*k/d*100
dp: 3
step: Full layer: $d^2$; correction: $dk+kd=2dk$
step: Ratio $2k/d=2\cdot{{k}}/{{d}}=$ **{{2*k/d*100:3}} %**
```

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/cwolferesearch/status/1736795049579491751">LoRA and its variants</a> · Cameron R. Wolfe (@cwolferesearch), 2023. An overview thread on low-rank adaptation and the many versions built on it. Read it, then write on paper which variants change the rank and which only change how $B$ and $A$ are trained. <i>Opens X in a new tab.</i></aside>

**In one breath:** a rank-$k$ matrix is a sum of $k$ outer products and needs only $(m+n)k$ numbers. LoRA trains such a correction; why low rank suffices is still argued, and measuring "nearly low rank" needs Chapter 4.

## Train your dragon: what rank does your bigram matrix have?

No new model this chapter. Ask instead how much independent structure your corpus's bigram counts contain. Save as `dragon/rank.py` and run `python dragon/rank.py dragon/corpus.txt`:

```python
import numpy as np, sys
text = open(sys.argv[1], encoding="utf-8").read().lower()
chars = sorted(set(text))
ix = {c: i for i, c in enumerate(chars)}
ids = np.array([ix[c] for c in text])
V = len(chars)
C = np.zeros((V, V))
np.add.at(C, (ids[:-1], ids[1:]), 1)  # C[a, b]: a, then b
r = np.linalg.matrix_rank(C)
print("characters:", V, " rank of C:", r,
      " null space dimension:", V - r)
seen = C.sum(1) >= 20                 # drop rare characters
Cs = C[np.ix_(seen, seen)]
print("characters seen 20+ times:", seen.sum(),
      " rank:", np.linalg.matrix_rank(Cs))
P = Cs / Cs.sum(1, keepdims=True)     # each row sums to 1
print("rank of the bigram model:", np.linalg.matrix_rank(P))
```

On the English rule file we tested it with: 129 distinct characters, rank 110, so a null space of dimension 19. Almost all of it comes from rare characters seen once or twice, whose rows are copies of each other or empty. Keep the 69 characters seen at least 20 times and the rank is 69: **full**. Exact rank says the common-character statistics have no exact dependencies at all, which is true and nearly useless. Whether a few directions carry most of the structure is the question Chapter 4 answers with the SVD. Write down your corpus's three numbers before then.

```ng-explain
id: c03-dragon-rank
prompt: In two lines, explain why a character that appears only once in your corpus can lower the rank of the count matrix.
lines: 2
answer: Its row holds a single 1, so it equals the row of any other rare character with the same one follower (and a character never followed by anything gives a zero row). Repeated or zero rows lower the rank without saying anything about language.
```

**In one breath:** the dragon's count matrix is rank-deficient only because of rare characters; its common part is full rank. Exact rank is the wrong question for noisy data; "how close to low rank" is the right one.

## What is known, what is open

| Claim | Status |
|---|---|
| Rank–nullity, four subspaces | Established (proofs) |
| Least squares = projection | Established |
| QR more stable than normal equations | Established (error analysis) |
| Fine-tuning updates are low rank | **Open**: task-dependent |
| Why small LoRA ranks suffice | **Open** |

<aside class="side-note"><b>Connections.</b> *Control engineering:* a system $\dot{\mathbf x}=A\mathbf x+B\mathbf u$ is controllable exactly when the matrix $[B,AB,\dots,A^{n-1}B]$ has full rank (Kalman, 1960): rank decides whether your actuators can steer every state. *Statistics:* the dummy-variable trap is a null space; degrees of freedom are a trace. *Physics and chemistry:* the null space of a stoichiometry matrix gives the conserved quantities of a reaction network. *Signal processing:* compressed sensing recovers a signal from fewer measurements than unknowns because sparsity rules out most of the null space. *Neuroscience:* motor-cortex activity during movement occupies a low-dimensional subspace of all possible firing patterns, one reading of "neural manifolds".</aside>

**Read, critically.** Each adds something this chapter could not:
- [Golub, *Numerical Methods for Solving Linear Least Squares Problems* (Numerische Mathematik, 1965)](https://doi.org/10.1007/BF01436075). Ask: what exactly does the method avoid computing, and what does it cost in operations?
- [Hu et al., *LoRA: Low-Rank Adaptation of Large Language Models* (2021)](https://arxiv.org/abs/2106.09685). Ask: which experiment tests the low-rank *hypothesis*, and which only shows the method works?
- [Aghajanyan, Zettlemoyer and Gupta, *Intrinsic Dimensionality Explains the Effectiveness of Language Model Fine-Tuning* (2020)](https://arxiv.org/abs/2012.13255). Ask: is a random projection of 200 parameters a measure of the task or of the projection?
- [Biderman et al., *LoRA Learns Less and Forgets Less* (TMLR, 2024)](https://arxiv.org/abs/2405.09673). Ask: which result would change if the rank were allowed to grow with the data?
- Book: [Trefethen and Bau, *Numerical Linear Algebra* (SIAM, 1997)](https://people.maths.ox.ac.uk/trefethen/text.html), lectures 7–11 and 18–19, for QR and the conditioning of least squares.

```ng-fill
id: c03-known-open
title: Established or open?
cols: Claim | Status
row: Rank plus nullity equals the number of columns | [[established (proof)]]
row: Forming $X^\top X$ squares the condition number | [[established]]
row: Rank 8 is enough to adapt any language model to any task | [[open, and doubtful]]
```

**In one breath:** the linear algebra here is proven; the claim that learning in large models happens in low-rank subspaces is an active, unsettled research question.

## The mastery gate

Pass these on paper and in code without the notes, then tick **L**.

1. **Derive without notes.** Rank–nullity; the orthogonality of row space and null space; $P=X(X^\top X)^{-1}X^\top$ with $P^2=P$, $P^\top=P$, $\operatorname{tr}P=p$; $R\hat{\mathbf w}=Q^\top\mathbf y$ from $X=QR$.
2. **Rebuild from a blank file.** QR by modified Gram–Schmidt and back substitution; least squares through them, tested against the normal equations on well-conditioned data and against Läuchli's matrix.
3. **Find the failure.** A colleague models a plant's power with an intercept plus one 0/1 column for each of its three chiller types. Every row belongs to exactly one type. The library returns weights without complaint, and they change wildly when one month of data is added. Find the null space vector, explain what the library did, and give two fixes. (Problem 18 works it.)

```ng-derive
id: c03-derive-orthogonal
title: Row space is orthogonal to null space
prompt: Prove that every vector in $N(A)$ is orthogonal to every vector in $C(A^\top)$, and deduce that $A\mathbf x=\mathbf b$ has a solution only if $\mathbf b$ is orthogonal to $N(A^\top)$.
time: 6
check: $A\mathbf x=\mathbf 0$ means each row $\cdot\,\mathbf x=0$ | 1
check: A combination of rows, $A^\top\mathbf c$, has $(A^\top\mathbf c)\cdot\mathbf x=\mathbf c\cdot A\mathbf x=0$ | 1
check: If $A\mathbf x=\mathbf b$ and $A^\top\mathbf z=\mathbf 0$ then $\mathbf z\cdot\mathbf b=(A^\top\mathbf z)\cdot\mathbf x=0$ | 1
```

**Mentor check.** Answer on paper. If you study with a mentor or teacher, send them a photo of your answers.

- Prove that $N(X^\top X)=N(X)$, and use it to say exactly when the normal equations have one solution.
- **Predict before you run:** change $\varepsilon$ in Läuchli's matrix to $10^{-6}$ and then $10^{-7}$. For each, predict whether the normal equations fail and how many correct digits each method gives. Then run it and explain any surprise.
- The controller's $\Delta T$ channel is replaced by a separate, noisy $\Delta T$ sensor. Now the rank is 3. What happens to the fitted weights, and why is a rank of 3 here not good news?
- **Your own idea:** using only projections and QR (no SVD), design a number that says how *nearly* dependent the dragon's bigram rows are. What value would show its statistics are simple?

```ng-explain
id: c03-explain-friend
prompt: Explain to a friend, without symbols, why two different sets of weights can give exactly the same predictions, and why that should make you distrust any single weight.
lines: 5
```

**In one breath:** the gate asks you to prove the dimension laws, rebuild least squares by QR, and diagnose a hidden null space in a real model. Your answers to the mentor check decide the next step.
