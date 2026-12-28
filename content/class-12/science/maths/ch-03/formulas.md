# Ch 3 · Matrices — formulas and key facts

## Basics

- Order $m\times n$: $m$ rows, $n$ columns, $mn$ elements. $A=[a_{ij}]$, $i$ = row, $j$ = column.
- Diagonal: $a_{ij}=0$ for $i\ne j$. Scalar: diagonal with equal diagonal entries. Identity $I$. Zero matrix $O$.
- Equal matrices: same order, equal corresponding elements.
- $AB$ defined only if columns of $A$ = rows of $B$: $(m\times n)(n\times p)=m\times p$.

:::formula Laws of matrix algebra
$A+B=B+A$<br>
$A(BC)=(AB)C$<br>
$A(B+C)=AB+AC$<br>
$AI=IA=A$<br>
Entry of $AB$: $a_{i1}b_{1k}+a_{i2}b_{2k}+\dots+a_{in}b_{nk}$<br>
$AB\ne BA$ in general;  $AB=O\not\Rightarrow A=O$ or $B=O$;  $AB=AC\not\Rightarrow B=C$<br>
$(A+B)^2=A^2+AB+BA+B^2$
:::

## Transpose

:::formula Transpose, symmetric, skew-symmetric
$(A')'=A$<br>
$(kA)'=kA'$<br>
$(A+B)'=A'+B'$<br>
$(AB)'=B'A'$<br>
Symmetric: $A'=A$<br>
Skew-symmetric: $A'=-A$ (diagonal elements are 0)<br>
$A=\dfrac12(A+A')+\dfrac12(A-A')$ = symmetric + skew-symmetric
:::

- For any square $A$: $A+A'$, $AA'$ and $A'A$ are symmetric; $A-A'$ is skew-symmetric.
- $A$, $B$ symmetric: $AB+BA$ symmetric, $AB-BA$ skew-symmetric, $AB$ symmetric $\iff AB=BA$.
- $B'AB$ is symmetric if $A$ is symmetric, skew-symmetric if $A$ is skew-symmetric.

## Inverse

:::formula Invertible matrices
$AB=BA=I\Rightarrow B=A^{-1}$ (unique)<br>
$(AB)^{-1}=B^{-1}A^{-1}$<br>
$(A')^{-1}=(A^{-1})'$<br>
$(A^{-1})^{-1}=A$
:::

| Given relation | Inverse |
|---|---|
| $A^2-pA+qI=O$ | $A^{-1}=\dfrac1q(pI-A)$ |
| $A^2-A+I=O$ | $A^{-1}=I-A$ |
| $A^2=I$ | $A^{-1}=A$ |
| $A^3=I$ | $A^{-1}=A^2$ |

## Powers

| Matrix | Its $n$th power |
|---|---|
| $\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}$ | write $n\theta$ for $\theta$ |
| $\begin{bmatrix}1&k\\0&1\end{bmatrix}$ | $\begin{bmatrix}1&nk\\0&1\end{bmatrix}$ |
| $\begin{bmatrix}a&0\\0&b\end{bmatrix}$ | $\begin{bmatrix}a^n&0\\0&b^n\end{bmatrix}$ |
| $A^2=A$ | $A$ |
| $A^2=I$ | $I$ for even $n$, $A$ for odd $n$ |

## Counting facts

- Possible orders with 12 or 18 elements: 6; with 24: 8; with a prime number: 2.
- Number of $m\times n$ matrices with entries 0 or 1: $2^{mn}$.

Not in boards 2026–27: elementary row and column operations; inverse by elementary operations.
