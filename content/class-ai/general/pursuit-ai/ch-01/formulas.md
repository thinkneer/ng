# Chapter 1 · The Learning Problem — key equations

## Learning as an objective

:::formula Risk and empirical risk
$R(h)=\mathbb E[\ell(h(x),y)]$

$\hat R(h)=\frac1n\sum_i\ell(h(x_i),y_i)$
:::

:::formula Linear model
$\hat{\mathbf y}=X\mathbf w$ (a column of 1s carries the intercept)
:::

## Least squares

:::formula Gaussian noise gives squared loss
$-\log L(\mathbf w)=\frac{1}{2\sigma^2}\sum_i(y_i-\mathbf w\cdot\mathbf x_i)^2+\text{const}$
:::

:::formula Normal equations
$X^\top X\mathbf w=X^\top\mathbf y$, residual $X^\top\mathbf r=\mathbf 0$
:::

:::formula One input, centred
$w=\dfrac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2}$, $b=\bar y-w\bar x$
:::

## Gradient descent

:::formula Update
$\mathbf w_{t+1}=\mathbf w_t-\eta\nabla L(\mathbf w_t)$
:::

:::formula Stability and speed
$0<\eta<2/\lambda_{\max}$; steps grow like $\kappa=\lambda_{\max}/\lambda_{\min}$
:::

## Generalisation

:::formula Bias–variance
$\mathbb E(y-\hat f)^2=\sigma^2+\text{bias}^2+\text{variance}$
:::
