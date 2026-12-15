# Chapter 1 · The Learning Problem: From Data to a Function

Every system in this book, from a two-number line fit to a frontier language model, does the same three things. It picks a **family of functions**, it measures how wrong each member of the family is on data it has seen, and it searches the family for one that is less wrong, hoping the answer will also be right on data it has not seen. This chapter builds that loop from nothing and then asks the question the rest of the book keeps returning to: why should doing well on the past say anything about the future?

:::tip You need from earlier
- Derivatives, the chain rule and finding a minimum by setting $f'(x)=0$ (Class 11–12 Maths)
- Vectors and the dot product $\mathbf a\cdot\mathbf b=\lvert\mathbf a\rvert\lvert\mathbf b\rvert\cos\theta$ (Class 12 Maths, Vector Algebra)
- Matrices, transpose and inverse (Class 12 Maths, Matrices and Determinants)
- Python: lists, loops, functions; install NumPy (`pip install numpy`)
:::

## What it means for a machine to learn

Write down what we actually have. There is a process in the world that produces pairs $(x, y)$: an input and the right output. We never see the process itself, only $n$ examples drawn from it. We choose a **hypothesis class** $\mathcal H$, a family of functions $h$ we are willing to consider, and a **loss** $\ell(h(x), y)$ that says how bad one prediction is. What we care about is the **risk**, the average loss on fresh data from the same process:

:::formula Risk and empirical risk
$$R(h)=\mathbb E_{(x,y)}\big[\ell(h(x),y)\big]$$

$$\hat R(h)=\frac1n\sum_{i=1}^n \ell(h(x_i),y_i)$$

$R$ is what we want small; $\hat R$ is all we can compute.
:::

Learning is the act of choosing $h$ by making $\hat R$ small while hoping that $R$ is small too. Everything difficult in machine learning lives in the gap between those two numbers.

This is the old **problem of induction**. David Hume argued in 1748 that no number of observed cases logically proves anything about an unobserved one. In 1996 David Wolpert made it precise for learning machines: averaged over every possible way the world could label unseen inputs, every learning algorithm has exactly the same expected error off the training set. A learner that wins somewhere must lose somewhere else.

So a learner cannot be assumption-free. The choice of $\mathcal H$, of the loss and of the search method together form its **inductive bias**: what it believes about the world before seeing data. A large part of this book is learning to see the inductive bias inside each architecture, and asking whether it matches the world.

<aside class="side-note"><b>Side note:</b> "no free lunch" does not say all learners are equally good on real problems. Real data is not drawn from every possible world equally. It says that whatever works, works because of an assumption that happens to be true.</aside>

```ng-explain
id: c01-why-bias
prompt: Without symbols, explain to an engineer colleague why a machine that learns from examples must carry assumptions, and name one assumption a straight-line fit makes.
lines: 4
answer: Examples only cover the cases you saw; for the cases you did not see, any answer is logically possible, so the learner must prefer some answers over others before it sees data. A straight-line fit assumes that equal changes in the input cause equal changes in the output everywhere, including outside the range of the data.
```

**In one breath:** learning means choosing a function from a family by doing well on examples, in the hope of doing well on new cases. That hope is only justified by assumptions, so every learner carries an inductive bias.

## The simplest learner: a weighted sum

Take a problem you know physically. A chiller's electrical power rises as the outdoor temperature rises. Four readings from one afternoon (illustrative numbers):

| Outdoor $x$ (°C) | Chiller $y$ (kW) |
|---|---|
| 30 | 310 |
| 35 | 352 |
| 40 | 401 |
| 45 | 437 |

The simplest family is straight lines, $\hat y = b + wx$. With several inputs (temperature, humidity, load) it becomes a weighted sum, which is a dot product:

:::formula Linear model
$$\hat y=b+\sum_j w_jx_j=\mathbf w\cdot\mathbf x+b$$

Put a 1 in front of $\mathbf x$ and fold $b$ into $\mathbf w$: $\hat y=\mathbf w\cdot\mathbf x$. For all $n$ examples at once, $\hat{\mathbf y}=X\mathbf w$, one row of $X$ per example.
:::

Two ways to see it. **Algebra:** each weight says how much the output moves per unit of its input. **Geometry:** the dot product measures how far $\mathbf x$ points along $\mathbf w$; inputs with the same $\mathbf w\cdot\mathbf x$ lie on a flat sheet (a hyperplane), so the model can only express "more of this direction, more output". That is its inductive bias, and it is why the same machinery reappears inside every neuron, every attention score and every embedding.

```ng-figure
id: c01-chiller-fit
title: Four readings and the least-squares line
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Scatter of four points of chiller power against outdoor temperature with a straight fitted line; short highlighted bars show the gap between each point and the line" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,170 H305 M40,170 V10"/>
<path d="M40,166.9 L300,13.9" class="u" stroke-width="2"/>
<g stroke="#E0B400" stroke-width="2.5"><path d="M67.4,152.7 V150.8 M135.8,116.1 V110.5 M204.2,53.3 V70.2 M272.6,39.2 V29.8"/></g>
<g fill="currentColor" stroke="none">
<circle cx="67.4" cy="152.7" r="4"/><circle cx="135.8" cy="116.1" r="4"/><circle cx="204.2" cy="53.3" r="4"/><circle cx="272.6" cy="39.2" r="4"/>
<text x="67" y="185" text-anchor="middle">30</text><text x="136" y="185" text-anchor="middle">35</text><text x="204" y="185" text-anchor="middle">40</text><text x="273" y="185" text-anchor="middle">45</text>
<text x="172" y="198" text-anchor="middle">outdoor temperature (°C)</text>
<text x="34" y="164" text-anchor="end">300</text><text x="34" y="71" text-anchor="end">400</text>
<text x="46" y="14">kW</text>
<text x="196" y="142">ŷ = 52.5 + 8.6x</text>
</g>
</svg>
caption: The line that makes the sum of squared vertical gaps smallest. The gaps (residuals) are −0.5, −1.5, +4.5 and −2.5 kW, drawn four times larger here so you can see them.
part: 67, 153 | Measured reading | 30 °C, 310 kW: the line passes 0.5 kW above it.
part: 108, 127 | Fitted line | Slope 8.6 kW per °C, intercept 52.5 kW.
part: 284, 22 | Residual | At 45 °C: 437 − 439.5 = −2.5 kW, the part of the reading the line fails to explain.
```

```ng-fill
id: c01-weighted-sum
title: A weighted sum, by hand
cols: Inputs $(1, x_1, x_2)$ | Weights $(w_0, w_1, w_2)$ | Prediction $\mathbf w\cdot\mathbf x$
row: $(1, 2, 3)$ | $(0.5, 1, -1)$ | [[−0.5]]
row: $(1, 40, 0.6)$ | $(52.5, 8.6, 0)$ | [[396.5]]
row: $(1, 0, 0)$ | any $\mathbf w$ | [[$w_0$, the intercept]]
```

**In one breath:** a linear model predicts with a dot product between weights and inputs. Geometrically it can only say "more of this direction gives more output", which is a strong and often useful assumption.

## Measuring wrongness: where loss functions come from

Why add up *squared* gaps? The usual answer, "squares are positive and smooth", hides the real one. Suppose the world is a line plus noise, $y=\mathbf w\cdot\mathbf x+\varepsilon$, with Gaussian noise of spread $\sigma$:

$$p(y\mid\mathbf x,\mathbf w)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\!\left(-\frac{(y-\mathbf w\cdot\mathbf x)^2}{2\sigma^2}\right)$$

The **likelihood** of the weights is the probability they give to all the data we saw. Taking minus its logarithm turns a product into a sum:

$$\begin{aligned}-\log L(\mathbf w)&=\frac{1}{2\sigma^2}\sum_i (y_i-\mathbf w\cdot\mathbf x_i)^2\\&\quad+n\log(\sqrt{2\pi}\,\sigma)\end{aligned}$$

The second term does not depend on $\mathbf w$. So **minimising squared error is maximum likelihood under Gaussian noise.** Squared loss is not a convenience; it is a claim about the noise. Change the claim and the loss changes: Laplace noise $p\propto e^{-\lvert\varepsilon\rvert/s}$ gives absolute error. Chapter 7 makes this a general recipe: every loss is a noise model in disguise.

The two losses want different things. Fit a single constant $c$ to numbers $y_1,\dots,y_n$. For squared loss, $\frac{d}{dc}\sum(y_i-c)^2=-2\sum(y_i-c)=0$ gives $c=\bar y$, the **mean**. For absolute loss the derivative of $\sum\lvert y_i-c\rvert$ is (number of points below $c$) minus (number above), which is zero at the **median**. One faulty sensor reading of 9 999 kW drags the mean anywhere it likes; the median barely moves.

```ng-compare
id: c01-squared-vs-absolute
title: Squared loss vs absolute loss
cols: Squared loss | Absolute loss
row: Noise it assumes | Gaussian | Laplace (heavier tails)
row: Best constant | mean | median
row: One huge outlier | dominates the fit | barely moves it
row: Gradient near zero error | shrinks smoothly to 0 | stays $\pm1$, kinks at 0
row: Exact solution | a linear system (next section) | a linear program
```

The Huber loss is the engineer's compromise: squared for small residuals, linear beyond a threshold $\delta$. Move $\delta$ and watch it slide between the two.

```ng-graph
id: c01-loss-shapes
title: Three ways to charge for an error
x: residual r | -3 | 3
y: loss | 0 | 4.5
curve: squared | x^2
curve: absolute | abs(x)
curve: Huber | 0.5*min(abs(x),d)^2 + d*(abs(x)-min(abs(x),d))
slider: d | Huber threshold $\delta$ | 0.2 | 3 | 0.1 | 1
note: Huber is $\tfrac12 r^2$ inside $\lvert r\rvert\le\delta$ and grows like $\delta\lvert r\rvert$ outside, so a wild point pulls with a capped force.
```

```ng-numerical
id: c01-best-constant
title: The best single guess under squared loss
question: Three readings are {{a}}, {{b}} and {{c}} kW. Which single number minimises the mean squared error, and what mean squared error does it leave?
var: a | 300 | 320 | 2
var: b | 330 | 350 | 2
var: c | 360 | 400 | 4
let: m = (a+b+c)/3
answer: ((a-m)^2+(b-m)^2+(c-m)^2)/3
unit: kW²
dp: 1
step: Best constant = mean: $m=({{a}}+{{b}}+{{c}})/3={{m:2}}$ kW
step: Leftover error = the variance of the readings: $\tfrac13\sum(y_i-m)^2=$ **{{((a-m)^2+(b-m)^2+(c-m)^2)/3:1}} kW²**
```

```ng-video
id: watch-max-likelihood
title: Maximum Likelihood, clearly explained!!!
youtube: https://www.youtube.com/watch?v=XepXtl9YKwc
channel: StatQuest with Josh Starmer
note: The idea behind the loss, shown with a normal curve sliding over data. Afterwards, write the Gaussian likelihood of three points on paper and take its log until squared error appears.
```

**In one breath:** squared error is what maximum likelihood gives when the noise is Gaussian, and its best constant is the mean. Different noise, different loss: absolute error assumes heavier tails and gives the median.

## The exact answer: normal equations and projection

Write the mean squared error for all data at once:

$$\begin{aligned}L(\mathbf w)&=\frac1n\lVert X\mathbf w-\mathbf y\rVert^2\\&=\frac1n(X\mathbf w-\mathbf y)^\top(X\mathbf w-\mathbf y)\end{aligned}$$

Its gradient (each component is a partial derivative; Chapter 5 derives the matrix rules properly) is

$$\nabla L(\mathbf w)=\frac2n X^\top(X\mathbf w-\mathbf y)$$

Setting it to zero gives the **normal equations**:

:::formula Normal equations (least squares)
$$X^\top X\,\mathbf w=X^\top\mathbf y$$

If $X^\top X$ is invertible: $\mathbf w=(X^\top X)^{-1}X^\top\mathbf y$. Never compute the inverse in code: solve the system.
:::

The geometry is the real content. The vector of all predictions $X\mathbf w$ can only lie in the **column space** of $X$, the flat set of all weighted sums of its columns. The data vector $\mathbf y$ usually sticks out of it. The closest point $\hat{\mathbf y}$ is the foot of the perpendicular, so the residual $\mathbf r=\mathbf y-\hat{\mathbf y}$ is at right angles to every column: $X^\top\mathbf r=\mathbf 0$. That *is* the normal equation. "Normal" means perpendicular.

```ng-figure
id: c01-projection
title: Least squares is a perpendicular drop
svg:
<svg viewBox="0 0 320 210" role="img" aria-label="A tilted plane standing for the column space of X; a vector y rises out of it from the origin; its shadow y-hat lies in the plane; the residual joins them at a right angle" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M20,180 L220,180 L300,120 L100,120 Z" class="uf" fill-opacity="0.18" stroke-width="1"/>
<path d="M90,165 L170,176 M90,165 L140,128" stroke-width="1" stroke-dasharray="4 3"/>
<path d="M90,165 L230,150" class="u" stroke-width="2"/>
<path d="M222,147 l8,3 l-7,5" class="u" stroke-width="2"/>
<path d="M90,165 L230,45" stroke-width="2"/>
<path d="M220,48 l10,-3 l-4,10" stroke-width="2"/>
<path d="M230,150 V45" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 3"/>
<path d="M230,140 L239,139 L239,149" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<circle cx="90" cy="165" r="3"/>
<text x="76" y="162">O</text>
<text x="240" y="38">y (data)</text>
<text x="244" y="166">ŷ = Xw</text>
<text x="242" y="92">r = y − ŷ</text>
<text x="176" y="174">x₁</text>
<text x="122" y="124">x₂</text>
<text x="120" y="200">column space of X</text>
</g>
</svg>
caption: Every prediction $X\mathbf w$ lives in the plane of the columns. The best one is the shadow of $\mathbf y$, and the leftover $\mathbf r$ is perpendicular to the plane.
part: 209, 63 | Data vector y | All $n$ measured outputs as one point in $n$-dimensional space.
part: 190, 154 | Prediction ŷ = Xw | The closest point the model can reach.
part: 230, 118 | Residual r | At right angles to every column: $X^\top\mathbf r=\mathbf 0$.
part: 130, 142 | Column space | Everything a linear model with these features can say.
```

```ng-draw
id: c01-draw-projection
title: Draw the projection picture from memory
svg: ref: notes#c01-projection
time: 4
```

```ng-derive
id: c01-derive-normal
title: Derive the normal equations two ways
prompt: Starting from $L(\mathbf w)=\frac1n\lVert X\mathbf w-\mathbf y\rVert^2$, derive $X^\top X\mathbf w=X^\top\mathbf y$ by calculus, then again by geometry alone, and say when the solution is unique.
time: 10
check: Expand $(X\mathbf w-\mathbf y)^\top(X\mathbf w-\mathbf y)=\mathbf w^\top X^\top X\mathbf w-2\mathbf w^\top X^\top\mathbf y+\mathbf y^\top\mathbf y$ | 1
check: Gradient $\frac2n(X^\top X\mathbf w-X^\top\mathbf y)$ set to zero | 1
check: Geometry: residual perpendicular to every column, $X^\top(\mathbf y-X\mathbf w)=\mathbf 0$ | 1
check: Unique exactly when the columns of $X$ are linearly independent ($X^\top X$ invertible) | 1
```

```ng-mnemonic
id: c01-right-angle
title: What makes a fit "least squares"?
trick: **Right angle, right answer**
meaning: The best fit leaves a residual at right angles to every feature: $X^\top\mathbf r=\mathbf 0$.
prompt: What condition on the residual defines the least-squares fit?
```

:::skeleton Worked example: the chiller line by hand
**Approach:** one input, so centre the data and the normal equations reduce to two sums.

**Given:** $x=30,35,40,45$; $y=310,352,401,437$.

**Model:** $\hat y=b+wx$; $w=\dfrac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2}$, $b=\bar y-w\bar x$.

**Solution:** $\bar x=37.5$, $\bar y=375$.

$\sum(x_i-\bar x)^2=56.25+6.25+6.25+56.25=125$

$\sum(x_i-\bar x)(y_i-\bar y)=487.5+57.5+65+465=1075$

$w=1075/125=8.6$ kW/°C, $\;b=375-8.6\times37.5=52.5$ kW

$$\boxed{\hat y=52.5+8.6x}$$

**Check:** residuals $-0.5,-1.5,+4.5,-2.5$ add to zero (perpendicular to the column of 1s) and $\sum x_ir_i=0$ (perpendicular to the $x$ column). Mean squared error $=29/4=7.25$ kW².
:::

When does it go wrong? If two columns are copies (temperature in °C and in °F), the columns are dependent, $X^\top X$ has no inverse and infinitely many weight vectors give the same predictions. The same happens whenever there are more weights than examples, which is the normal state of a modern neural network. Hold on to this: which of the infinitely many exact fits a learner picks turns out to decide how well it generalises (later in this chapter).

```ng-numerical
id: c01-three-points
title: A three-point fit with fresh numbers
question: Fit $\hat y=b+wx$ to $(1, {{a}})$, $(2, {{p}})$, $(3, {{c}})$ by least squares and predict $\hat y$ at $x=4$.
var: a | 2 | 6 | 1
var: p | 4 | 9 | 1
var: c | 7 | 14 | 1
let: w = (c-a)/2
let: m = (a+p+c)/3
answer: m + 2*w
dp: 2
step: With $\bar x=2$: $w=\dfrac{(-1)({{a}})+0+(1)({{c}})}{2}={{w:2}}$ (the middle point does not affect the slope)
step: $b=\bar y-2w={{m:3}}-2({{w:2}})={{m-2*w:3}}$
step: $\hat y(4)=b+4w=$ **{{m+2*w:2}}**
```

Cost: forming $X^\top X$ takes about $nd^2$ operations and solving takes about $d^3$. At $d$ = a few thousand that is fine. At $d=10^9$ parameters it is hopeless, and for a nonlinear model there is no formula at all. We need a method that only ever asks "which way is downhill?"

```ng-video
id: watch-projection-least-squares
title: 16. Projection Matrices and Least Squares
youtube: https://www.youtube.com/watch?v=osh80YCg_GM
channel: MIT OpenCourseWare
note: Gilbert Strang's lecture on the same projection picture. Afterwards, derive $X^\top X w = X^\top y$ from a blank page and draw the residual at right angles to the column space.
```

**In one breath:** least squares picks the prediction that is the perpendicular shadow of the data on the space the model can reach, so the residual is orthogonal to every feature. That gives the normal equations, unique only when the features are independent.

## Walking downhill: gradient descent

<aside class="discovery"><span class="discovery__kicker">Discovery · Paris, 1847</span><b class="discovery__title">Cauchy's general method</b><p>Augustin-Louis Cauchy, facing astronomical equations too large to solve directly, proposed in a short note to the Paris Academy to reduce a positive function step by step by moving against its derivatives. It is the method every neural network is trained with today.</p><p class="discovery__why"><b>Why it matters here:</b> the update you are about to derive is older than electricity in homes, and still unbeaten at scale.</p></aside>

Near a point $\mathbf w$, a smooth loss looks like a tilted plane: $L(\mathbf w+\Delta)\approx L(\mathbf w)+\nabla L\cdot\Delta$. Among all small steps of a fixed length, the dot product is most negative when $\Delta$ points exactly opposite to $\nabla L$ (Cauchy–Schwarz). So:

:::formula Gradient descent
$$\mathbf w_{t+1}=\mathbf w_t-\eta\,\nabla L(\mathbf w_t)$$

$\eta$ is the step size (learning rate). For least squares, $\nabla L=\frac2nX^\top(X\mathbf w-\mathbf y)$.
:::

How large may $\eta$ be? Do the whole analysis on the simplest bowl, $L(w)=\frac a2(w-w^\ast)^2$, with curvature $a=L''$. Then $\nabla L=a(w-w^\ast)$ and the error $e_t=w_t-w^\ast$ obeys

$$e_{t+1}=(1-\eta a)\,e_t\quad\Rightarrow\quad e_t=(1-\eta a)^t e_0$$

:::formula Stability of gradient descent on a quadratic
Converges if and only if $0<\eta<\dfrac{2}{a}$. Fastest at $\eta=1/a$ (one step). For $1/a<\eta<2/a$ it overshoots and oscillates while shrinking.

Many dimensions: $a\to$ eigenvalues $\lambda_i$ of the Hessian. Need $\eta<2/\lambda_{\max}$; the slowest direction shrinks by $1-\eta\lambda_{\min}$ per step, so the number of steps grows like the **condition number** $\kappa=\lambda_{\max}/\lambda_{\min}$.
:::

```ng-graph
id: c01-gd-factor
title: Error after t steps on a bowl of curvature a
x: step t | 0 | 30
y: error, as a fraction of the start | 0 | 1.5
curve: error | abs(1 - eta*a)^x
slider: eta | step size $\eta$ | 0.01 | 1.2 | 0.01 | 0.2
slider: a | curvature $a$ | 0.5 | 4 | 0.1 | 2
preset: One step (η = 1/a) | eta=0.5, a=2
preset: Oscillating | eta=0.9, a=2
preset: Diverging (η > 2/a) | eta=1.05, a=2
preset: Too timid | eta=0.03, a=2
note: The curve is $\lvert 1-\eta a\rvert^t$. Above $\eta=2/a$ the base exceeds 1 and every step makes things worse.
```

Now the chiller data teaches the most practical lesson in this chapter. With raw temperatures, the Hessian $\frac2nX^\top X$ has eigenvalues $2877$ and $0.0434$: $\kappa\approx66\,000$. The largest safe step is set by the steep direction, $\eta<2/2877$, and at that step the shallow direction shrinks by only $1-1.9/66\,215\approx0.99997$ per step. Starting from zero, gradient descent needs about **298 000 steps** to get the weights within 0.01. After 1 000 steps it still says $b=1.7$, $w=9.9$, far from $52.5$ and $8.6$.

Standardise the input ($z=(x-\bar x)/s$) and the Hessian becomes $2I$: $\kappa=1$, and one step with $\eta=0.5$ lands exactly on the answer. Same data, same model, same algorithm; the only change is the coordinate system. That is why every serious training pipeline normalises its inputs, and why Chapters 11 and 19 return to conditioning.

```ng-steps
id: c01-gd-loop
title: One turn of the training loop
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Contour ellipses of a long narrow valley; gradient descent starts on the outer contour and zigzags across the valley while creeping toward the minimum" fill="none" stroke="currentColor" stroke-width="1.2" font-size="11">
<ellipse cx="185" cy="100" rx="125" ry="60"/><ellipse cx="185" cy="100" rx="92" ry="44"/><ellipse cx="185" cy="100" rx="58" ry="28"/><ellipse cx="185" cy="100" rx="27" ry="13"/>
<g data-step="1"><circle cx="100" cy="61" r="4" fill="currentColor" stroke="none"/><text x="58" y="40" fill="currentColor" stroke="none">start</text></g>
<g data-step="2"><path d="M100,61 L106,95 M101,89 l5,6 l3,-7" stroke="#E0B400" stroke-width="2"/></g>
<g data-step="3"><path class="flow u" d="M100,61 L112,135" stroke-width="2"/></g>
<g data-step="4"><path class="flow u" d="M112,135 L124,70 L136,128 L148,76 L160,122 L170,84 L178,110 L182,98" stroke-width="2"/></g>
<g data-step="5"><circle cx="185" cy="100" r="4" fill="#E0B400" stroke="none"/><text x="314" y="186" text-anchor="end" fill="currentColor" stroke="none">slow along the valley</text></g>
</svg>
step: **Predict** with the current weights: $\hat{\mathbf y}=X\mathbf w$.
step: **Measure** the residual $\mathbf r=\hat{\mathbf y}-\mathbf y$ and turn it into the gradient $\mathbf g=\frac2nX^\top\mathbf r$. It points uphill, across the steep walls.
step: **Step** against it: $\mathbf w\leftarrow\mathbf w-\eta\mathbf g$. Too big a step overshoots the narrow direction.
step: **Repeat.** In a long valley the path zigzags across the steep walls and creeps along the floor: that is a large condition number.
step: **Stop** when the gradient is tiny. Standardised inputs would have made the contours circles and the path a straight line.
```

Here is the whole thing in NumPy. Type it, do not paste it.

```python
import numpy as np
# Outdoor temperature (°C) and chiller power (kW)
x = np.array([30., 35., 40., 45.])
y = np.array([310., 352., 401., 437.])
X = np.column_stack([np.ones_like(x), x])   # a column of 1s for b

w_exact = np.linalg.solve(X.T @ X, X.T @ y)
print("exact b, w:", w_exact)               # [52.5, 8.6]

def loss(w, X, y):
    r = X @ w - y
    return r @ r / len(y)

def grad(w, X, y):
    return 2 * X.T @ (X @ w - y) / len(y)

def descend(X, y, eta, steps):
    w = np.zeros(X.shape[1])
    for _ in range(steps):
        w = w - eta * grad(w, X, y)
    return w

lam = np.linalg.eigvalsh(2 * X.T @ X / len(y))
print("kappa:", lam[-1] / lam[0])           # about 66 000
print(descend(X, y, 1.9 / lam[-1], 1000))   # still far off

z = (x - x.mean()) / x.std()                # standardise
Z = np.column_stack([np.ones_like(z), z])
c, m = descend(Z, y, 0.5, 1)                # one step
print(c - m * x.mean() / x.std(), m / x.std())  # 52.5 8.6
```

Never trust a gradient you derived by hand until a machine has checked it. The central difference $\frac{L(w+h)-L(w-h)}{2h}$ has error of order $h^2$; compare it with your formula:

```python
def grad_check(f, g, w, h=1e-5):
    num = np.zeros_like(w)
    for i in range(len(w)):
        e = np.zeros_like(w); e[i] = h
        num[i] = (f(w + e) - f(w - e)) / (2 * h)
    a = g(w)
    return np.abs(num - a).max() / (np.abs(num).max() + np.abs(a).max())

f = lambda v: loss(v, X, y)
print(grad_check(f, lambda v: grad(v, X, y), np.array([1., 2.])))
# about 3e-11: the formula is right
```

```ng-numerical
id: c01-one-step
title: One gradient step by hand
question: One example, $x={{x}}$, $y={{y}}$, model $\hat y=wx$, loss $(wx-y)^2$. Starting at $w=0$ with step size $\eta={{eta}}$, what is $w$ after one step?
var: x | 1 | 3 | 0.5
var: y | 2 | 10 | 1
var: eta | 0.01 | 0.1 | 0.01
answer: 2*eta*x*y
dp: 3
step: Gradient $\dfrac{dL}{dw}=2x(wx-y)=2({{x}})(0-{{y}})={{-2*x*y:3}}$
step: $w_1=0-{{eta}}\times({{-2*x*y:3}})=$ **{{2*eta*x*y:3}}**
```

```ng-mnemonic
id: c01-speed-limit
title: What limits gradient descent?
trick: **The steepest sets the speed limit; the flattest sets the journey time**
meaning: $\eta<2/\lambda_{\max}$ keeps it stable; the number of steps grows like $\lambda_{\max}/\lambda_{\min}$.
prompt: Which eigenvalue limits the step size, and which sets the number of steps?
```

```ng-video
id: watch-gradient-descent
title: Gradient Descent, Step-by-Step
youtube: https://www.youtube.com/watch?v=sDv4f4s2SB8
channel: StatQuest with Josh Starmer
note: Gradient descent fitting a line, one step at a time. Afterwards, do three steps by hand on a two-point data set and check the loss falls each time.
```

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/gabrielpeyre/status/1636245914665865216">Steepest descent with the best step zig-zags at right angles</a> · Gabriel Peyré (@gabrielpeyre), 2023. A CNRS mathematician known for one-picture explanations. His animation shows why exact line search makes each step perpendicular to the last one. After you watch it, sketch the zig-zag on an elongated bowl on paper and say why it is slow. <i>Opens X in a new tab.</i></aside>

**In one breath:** gradient descent steps against the gradient because that is the steepest way down. On a quadratic it is stable only for $\eta<2/\lambda_{\max}$, and its speed is ruled by the condition number, which rescaling the inputs can fix.

## Fitting is not learning: generalisation

Now the real question. Take a smooth curve, $\sin 2\pi x$, add noise of spread 0.2, sample 12 training points, and fit polynomials of growing degree by least squares. Measure the error on 500 fresh points:

| Degree | Training error | Test error |
|---|---|---|
| 0 | 0.344 | 0.608 |
| 1 | 0.211 | 0.380 |
| 3 | 0.036 | 0.052 |
| 5 | 0.028 | 0.049 |
| 9 | 0.015 | 0.233 |
| 11 | 0.000 | 600 |

(Our run, NumPy seed 0; your numbers will differ but the shape will not.) Training error only falls. Test error falls, bottoms out, then explodes: degree 11 passes through all 12 points and is useless between them. The noise floor here is $0.2^2=0.04$; the best models get close to it, never below.

The classical explanation splits the expected test error at a point into three parts (derived on the Derivation sheet):

:::formula Bias–variance decomposition (squared loss)
$$\begin{aligned}\mathbb E\big[(y-\hat f(x))^2\big]&=\underbrace{\sigma^2}_{\text{noise}}\\&+\underbrace{\big(f(x)-\mathbb E\hat f(x)\big)^2}_{\text{bias}^2}\\&+\underbrace{\operatorname{Var}\hat f(x)}_{\text{variance}}\end{aligned}$$

Expectations over fresh training sets and fresh noise.
:::

Simple families are biased (they cannot bend to the truth); flexible ones have high variance (they bend to the noise of the particular sample). Hence the textbook U-curve and the classical advice: choose a model just complex enough, judged on held-out data. Keep three piles: train on the training set, choose on the validation set, and touch the test set once.

**Then the curve broke.** In 2017 Zhang and colleagues showed that standard image networks could fit completely *random* labels perfectly, so their capacity was enormous, yet on real labels the same networks generalised well. Classical capacity arguments could not explain both. In 2019 Belkin and colleagues showed the **double descent** curve: as the number of parameters passes the number of examples, test error peaks and then falls again, often below the classical minimum.

You can see it in twenty lines. Use 40 examples with 5 inputs, map them through $p$ random ReLU features, and fit the **minimum-norm** least-squares solution (`pinv`) when the fit is not unique:

```python
rng = np.random.default_rng(1)
n, d = 40, 5
w_true = rng.normal(size=d)
def data(m):
    A = rng.normal(size=(m, d))
    return A, A @ w_true + rng.normal(0, 0.5, m)
A_tr, y_tr = data(n); A_te, y_te = data(2000)

def test_error(p, trials=20):
    errs = []
    for _ in range(trials):
        V = rng.normal(size=(d, p)) / np.sqrt(d)
        phi = lambda A: np.maximum(A @ V, 0)   # random ReLU features
        a = np.linalg.pinv(phi(A_tr)) @ y_tr   # minimum-norm fit
        errs.append(np.mean((phi(A_te) @ a - y_te) ** 2))
    return np.median(errs)

for p in [5, 20, 36, 40, 44, 100, 400, 2000]:
    print(p, round(test_error(p), 3))
```

Our run gave test error 2.27 at $p=5$, a classical minimum of 0.84 at $p=20$, a spike of **19.1 at $p=40=n$**, then 1.13 at $p=100$ and **0.85 at $p=2000$**: back level with the classical best, with fifty times more parameters than examples. (The noise floor is $0.5^2=0.25$.) At $p=n$ there is exactly one interpolating solution and it must contort itself to hit every noisy point; with many more features there are infinitely many, and the minimum-norm one is smooth.

Why minimum norm? Because that is what gradient descent finds. Start at $\mathbf w=\mathbf 0$. Every gradient $\frac2nX^\top\mathbf r$ is a combination of the rows of $X$, so the iterate never leaves the row space. The only exact fit inside the row space is the minimum-norm one (proof on the Derivation sheet). The algorithm itself carries an inductive bias nobody wrote down: an **implicit bias**.

<aside class="side-note"><b>Established:</b> for least squares and random-feature models, double descent and the minimum-norm bias of gradient descent from zero are proven (for example Hastie, Montanari, Rosset and Tibshirani, 2019). <b>Open:</b> why deep networks trained by SGD generalise as well as they do. Implicit bias, flat minima, compression and data structure are all partial stories; none is accepted as complete.</aside>

```ng-compare
id: c01-two-views
title: Two views of generalisation
cols: Classical view | Modern view
row: More parameters than data | overfits, avoid | can generalise well
row: Zero training error | a warning sign | normal for large networks
row: What controls test error | number of parameters | which fit the algorithm picks (its implicit bias), and the data
row: Where the peak sits | — | near parameters ≈ examples
```

```ng-fill
id: c01-generalisation-check
title: Read the experiment
cols: Situation | What happens to test error | Why
row: Degree 0 polynomial on a sine | [[high]] | [[bias: a constant cannot bend]]
row: Degree 11 through 12 points | [[explodes]] | [[variance: the fit chases noise]]
row: Random features $p=n$ | [[peaks]] | [[only one exact fit, forced to contort]]
row: $p\gg n$, minimum-norm fit | [[falls again]] | [[many exact fits; the smoothest is chosen]]
```

```ng-video
id: watch-bias-variance
title: Machine Learning Fundamentals: Bias and Variance
youtube: https://www.youtube.com/watch?v=EuBBz3bI-aA
channel: StatQuest with Josh Starmer
note: The classical U-shaped picture. Afterwards, sketch training and test error against model size, then add the double-descent tail from this section and mark where the classical picture stops.
```

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/akshay_pachaar/status/1703757251474063861">The bias vs variance tradeoff, clearly explained</a> · Akshay Pachaar (@akshay_pachaar), 2023. A visual thread on underfitting and overfitting. Compare its classic U-shaped curve with this section and note what it leaves out: the curve is a rule of thumb, and very large models can break it (double descent). <i>Opens X in a new tab.</i></aside>

**In one breath:** low training error does not mean learning; test error on fresh data is the judge. Classical theory predicts a U-curve, but heavily overparameterised models can generalise because the algorithm quietly picks a simple fit, and why this works for deep networks is still open.

## Train your dragon: the egg

This book also builds you a language model of your own, a small one that you understand to the last line. Call it your dragon. It grows chapter by chapter: today the egg, then a bigram hatchling, an autograd engine, a tiny Transformer trained on your own text, a tokenizer, fine-tuning, preference training, retrieval over your own documents, evaluation, and finally a model that runs on your own machine.

Step 1 is data and the training loop. Make a folder `dragon/`. Collect your own text into `dragon/corpus.txt`: notes, reports, letters, anything you wrote, at least a megabyte if you can (plain UTF-8). Then predict the next character with the dumbest possible model, one that ignores context, and train it with this chapter's loop:

```python
import numpy as np, sys
text = open(sys.argv[1], encoding="utf-8").read()
chars = sorted(set(text))
index = {c: i for i, c in enumerate(chars)}
ids = np.array([index[c] for c in text])
V = len(chars)
p = np.bincount(ids, minlength=V) / len(ids)
print(len(text), "characters, vocabulary", V)
print("entropy:", -(p * np.log2(p)).sum(), "bits")

z = np.zeros(V)                       # one score per character
for step in range(2001):
    q = np.exp(z - z.max()); q /= q.sum()   # softmax
    loss = -(p * np.log2(q)).sum()          # cross-entropy, bits
    z -= 1.0 * (q - p)                      # gradient (in nats): q - p
    if step % 500 == 0:
        print(step, round(loss, 3), "bits per character")
```

Run `python dragon/egg.py dragon/corpus.txt`. On one 76 000-character English file we tried, the loss started at $\log_2 155=7.28$ bits (every character equally likely), fell to 5.01 by step 500, and was still creeping toward the entropy, 4.95 bits, at step 2 000. Rare characters have tiny probabilities, which means tiny curvature in their direction: the condition number again, now in your own model. Write down your corpus's entropy. Every later dragon must beat it, and the size of the gap is how much your dragon has learned about context.

```ng-numerical
id: c01-egg-start
title: Where the egg's loss starts
question: Your corpus has {{V}} distinct characters. With all scores zero, every character gets probability $1/{{V}}$. What is the cross-entropy at step 0, in bits per character?
var: V | 40 | 200 | 10
answer: log(V)/log(2)
dp: 2
step: Uniform guess: $q_i=1/{{V}}$, so the loss is $-\log_2(1/{{V}})=\log_2 {{V}}$
step: $=$ **{{log(V)/log(2):2}} bits**, whatever the text says
```

```ng-video
id: watch-makemore
title: The spelled-out intro to language modeling: building makemore
youtube: https://www.youtube.com/watch?v=PaCmpygFfXo
channel: Andrej Karpathy
note: One step past the egg: a character model that looks at the previous character (a bigram), first counted, then trained by gradient descent on the same cross-entropy loss. Afterwards, write from memory why the counted model and the trained one end at the same loss.
```

**In one breath:** the dragon starts as a context-free character predictor trained by gradient descent on cross-entropy. Its best possible loss is the entropy of your text, which every later and smarter dragon has to beat.

## What is known, what is open

| Claim | Status |
|---|---|
| Least squares = maximum likelihood under Gaussian noise | Established (a derivation) |
| Gradient descent on a quadratic converges iff $\eta<2/\lambda_{\max}$ | Established (a proof) |
| From zero, gradient descent on least squares finds the minimum-norm fit | Established (a proof) |
| Double descent occurs in linear and random-feature models | Established, with theory |
| Double descent in deep networks | Observed widely; its causes still debated |
| Why overparameterised deep networks generalise | **Open** |
| Whether any single inductive bias explains deep learning | **Open** |

<aside class="side-note"><b>Connections.</b> *Physics:* least squares is the rest position of springs tied from each point to the line, and gradient descent with small steps is overdamped motion down a potential (Chapter 15). *Statistics:* Gauss and Markov proved that among unbiased linear estimators, least squares has the smallest variance; Chapter 7 shows why being biased on purpose (regularisation) can be better. *Control:* recursive least squares and the Kalman filter (1960) update a fit one measurement at a time, the same idea as online learning, and familiar to anyone who has tuned a building-management loop. *Neuroscience:* the Widrow–Hoff rule of 1960, "change each weight in proportion to its input times the error", is gradient descent on squared error for one example at a time, and it looks a lot like how synapses are often modelled. *Philosophy:* Hume's problem has not been solved; machine learning works around it with assumptions it can test.</aside>

<aside class="discovery"><span class="discovery__kicker">Discovery · Paris and Göttingen, 1805–1809</span><b class="discovery__title">Who invented least squares?</b><p>Adrien-Marie Legendre published the method of least squares in 1805, in an appendix on finding the orbits of comets. Carl Friedrich Gauss published his account in 1809 and said he had used it since 1795; he had used a version of it to predict where the lost asteroid Ceres would reappear, and it was found again at the end of 1801 close to his prediction. Gauss also gave the probabilistic reason: least squares is what Gaussian errors call for.</p><p class="discovery__why"><b>Why it matters here:</b> the first learning algorithm was born from noisy data and a prediction that could be checked against the sky.</p></aside>

**Read, critically.** Each of these adds something the chapter could not:
- [Zhang et al., *Understanding deep learning requires rethinking generalization* (2017)](https://arxiv.org/abs/1611.03530). Read the random-labels experiment and ask: what exactly does it rule out?
- [Belkin et al., *Reconciling modern machine learning practice and the bias-variance trade-off* (2019)](https://arxiv.org/abs/1812.11118). Compare their curve with yours.
- [Nakkiran et al., *Deep Double Descent* (2019)](https://arxiv.org/abs/1912.02292). Double descent in epochs and data size, not only parameters.
- [Hastie, Montanari, Rosset, Tibshirani, *Surprises in High-Dimensional Ridgeless Least Squares Interpolation* (2019)](https://arxiv.org/abs/1903.08560). The proof for the linear case; read the introduction and the main theorem only.
- Book: Deisenroth, Faisal and Ong, *Mathematics for Machine Learning* (Cambridge, 2020; free online from its authors), chapter 9, for a second derivation of everything here.

```ng-fill
id: c01-known-open
title: Established or open?
cols: Claim | Status
row: Squared loss assumes Gaussian noise | [[established]]
row: Gradient descent from zero picks the minimum-norm fit (least squares) | [[established]]
row: Deep networks generalise because of flat minima | [[open: one hypothesis among several]]
row: Every learner needs an inductive bias | [[established (no free lunch)]]
```

**In one breath:** the derivations of this chapter are settled mathematics; the reason deep networks generalise is not. Keep the two apart in your notebook, and read the papers above for what they measured, not for their conclusions.

## The mastery gate

Reading this chapter is not mastery. Pass these three on paper and in code, without opening the notes, then tick **L**.

1. **Derive without notes.** The normal equations by calculus and by geometry; the stability limit $\eta<2/\lambda_{\max}$; the bias–variance decomposition.
2. **Rebuild from a blank file.** Linear regression by gradient descent in NumPy, with a gradient check, on data you generate yourself with known weights. It must recover the weights.
3. **Find the failure.** A colleague fits chiller power (kW) against condenser pressure in raw kilopascals (600 to 1 400 kPa) by gradient descent with $\eta=0.01$. The loss is about $10^{57}$ after six steps and `inf` by step 35. Say exactly why, predict the largest safe $\eta$ from the data, and give two different fixes. (Problem 23 works it.)

```ng-derive
id: c01-derive-stability
title: Why gradient descent can explode
prompt: For $L(\mathbf w)=\frac12(\mathbf w-\mathbf w^\ast)^\top H(\mathbf w-\mathbf w^\ast)$ with $H$ symmetric positive definite, show that gradient descent converges for every start if and only if $0<\eta<2/\lambda_{\max}(H)$, and find how many steps reduce the error by a factor $e$ at the best fixed $\eta$.
time: 12
check: Error recursion $\mathbf e_{t+1}=(I-\eta H)\mathbf e_t$ | 1
check: In the eigenbasis each component scales by $1-\eta\lambda_i$ | 1
check: All $\lvert1-\eta\lambda_i\rvert<1 \iff 0<\eta<2/\lambda_{\max}$ | 1
check: Best $\eta=2/(\lambda_{\max}+\lambda_{\min})$ gives factor $\frac{\kappa-1}{\kappa+1}$ | 1
check: Steps per factor $e$ about $\kappa/2$ for large $\kappa$ | 1
```

**Mentor check.** Answer on paper. If you study with a mentor or teacher, send them a photo. Your answers decide whether the next chapter moves on, goes deeper, or goes back.

- Why is "squared loss is just convenient" wrong? Give the full reason in three lines.
- Your raw chiller fit has $\kappa\approx66\,000$. Without computing, would adding the humidity column (values 0.3–0.8) make $\kappa$ better or worse, and why?
- In the double-descent run, the spike sits at $p=n$. Predict what happens to the spike if the noise is set to zero, then run it and explain what you see.
- Propose one experiment, of your own design, that would test whether the minimum-norm bias explains generalisation in a small neural network. Say what result would prove you wrong.

```ng-explain
id: c01-explain-friend
prompt: Explain to a friend who has never studied machine learning why a model that is perfect on its training data can still be useless, and why, surprisingly, a model far bigger than its data sometimes is not.
lines: 6
```

**In one breath:** a chapter is mastered when you can derive it, rebuild it and break it on purpose. The mentor check turns your answers into the next step of the book.
