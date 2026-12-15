# Chapter 1 · The Learning Problem — must know

## Most-repeated board questions

No board sets this book. These are the problem types the chapter teaches; stars are our estimate of how often each idea comes back in research papers and interviews. ★★★ almost always · ★★ often · ★ sometimes.

1. ★★★ Derive a loss from a noise model and say what it assumes.
2. ★★★ Derive the normal equations by calculus and by projection.
3. ★★★ Find the step-size limit and the speed of gradient descent from the Hessian's eigenvalues.
4. ★★ Decompose test error into noise, bias and variance and use it to explain a curve.
5. ★★ Explain double descent and the minimum-norm bias of gradient descent.
6. ★ Check a hand-derived gradient numerically and find a bug.

## Must-know lines and definitions

- **Risk of a hypothesis:** its expected loss on fresh data from the same process.
- **Empirical risk:** the average loss on the training examples; the only risk we can compute.
- **Hypothesis class:** the family of functions a learner is allowed to choose from.
- **Inductive bias:** the assumptions that make a learner prefer some fits before seeing data.
- **No free lunch theorem:** averaged over all possible targets, all learners have equal off-training error.
- **Linear model prediction:** a dot product of weights with inputs, plus an intercept.
- **Squared loss assumption:** minimising it is maximum likelihood under Gaussian noise.
- **Absolute loss assumption:** maximum likelihood under Laplace noise; its best constant is the median.
- **Best constant under squared loss:** the mean; the error left is the variance.
- **Normal equations:** $X^\top X\mathbf w=X^\top\mathbf y$; the residual is orthogonal to every feature.
- **Uniqueness of least squares:** unique exactly when the columns of $X$ are linearly independent.
- **Gradient descent update:** $\mathbf w\leftarrow\mathbf w-\eta\nabla L(\mathbf w)$, a step against the gradient.
- **Gradient descent stability limit:** on a quadratic it converges only if $\eta<2/\lambda_{\max}$.
- **Condition number of the Hessian:** $\kappa=\lambda_{\max}/\lambda_{\min}$; steps needed grow roughly like $\kappa$.
- **Effect of standardising inputs:** it improves conditioning, so fewer steps; the optimum's predictions do not change.
- **Implicit bias of gradient descent:** from zero, on least squares, it converges to the minimum-norm fit.
- **Double descent:** test error peaks near parameters equal to examples, then falls again.

## Key formulas

:::formula Risk and empirical risk
$R(h)=\mathbb E[\ell(h(x),y)]$, $\hat R(h)=\frac1n\sum_i\ell(h(x_i),y_i)$. Learning minimises $\hat R$ hoping $R$ follows.
:::

:::formula Least-squares gradient
$\nabla L=\frac2nX^\top(X\mathbf w-\mathbf y)$ for $L=\frac1n\lVert X\mathbf w-\mathbf y\rVert^2$. Slip: forgetting the transpose.
:::

:::formula Normal equations
$X^\top X\mathbf w=X^\top\mathbf y$. Solve the system; never form the inverse in code.
:::

:::formula Stability of gradient descent
$e_{t+1}=(1-\eta\lambda)e_t$ per eigen-direction; need $0<\eta<2/\lambda_{\max}$.
:::

:::formula Bias–variance decomposition
$\mathbb E(y-\hat f)^2=\sigma^2+\text{bias}^2+\text{variance}$, averaged over training sets and noise.
:::

## Answer skeletons

:::skeleton Derive a loss from a noise model
1. Write the noise density $p(y\mid x,\mathbf w)$.
2. Likelihood = product over examples; take $-\log$.
3. Drop terms without $\mathbf w$; what is left is the loss.
4. Say what the loss assumes (tails, constant spread, independence).
:::

:::skeleton Will gradient descent converge, and how fast?
1. Write the Hessian $H$ (least squares: $\frac2nX^\top X$).
2. Find $\lambda_{\max}$, $\lambda_{\min}$; stability needs $\eta<2/\lambda_{\max}$.
3. Steps scale like $\kappa=\lambda_{\max}/\lambda_{\min}$.
4. Fix: standardise inputs, or use a method that sees curvature.
:::

## Quick 1-mark facts (MCQ, A–R)

- **Origin of the word "normal":** it means perpendicular: the residual is normal to the column space.
- **Least squares first published:** Legendre, 1805; Gauss, 1809, with the probabilistic reason.
- **Gradient method proposed:** Cauchy, 1847.
- **Best fixed step on a quadratic:** $\eta=2/(\lambda_{\max}+\lambda_{\min})$, factor $(\kappa-1)/(\kappa+1)$ per step.
- **Central difference error:** of order $h^2$, against $h$ for a one-sided difference.
- **Gradient of softmax cross-entropy:** with respect to the scores it is $q-p$.
- **Uniform guess over V symbols:** costs $\log_2 V$ bits per symbol.

## Mark-losing traps

:::tip Squared loss is not neutral
It encodes Gaussian noise; with outliers it lets one bad point steer the fit.
:::

:::tip Training error is not the goal
Zero training error says nothing by itself; judge on data the model never saw.
:::

:::tip Raw units wreck conditioning
Inputs of very different scales make $\kappa$ huge and gradient descent crawl or explode.
:::

:::tip Do not invert matrices in code
Use a solver or least-squares routine; the explicit inverse is slower and less accurate.
:::
