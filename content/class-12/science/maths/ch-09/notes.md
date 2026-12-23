# Ch 9 · Differential Equations

An ordinary equation asks for a number. A [[differential equation|differential-equation]] asks for a *function*: it tells you something about how $y$ changes, such as "the rate of growth is proportional to the amount present", and you have to find $y$ itself. Solving one always comes down to integrating. The skill this chapter tests is recognising which of three types you are looking at, because each type has its own fixed routine.

:::tip You need from earlier
- **Integration:** standard integrals, substitution and by parts (Class 12 Ch 7).
- **Derivatives of products and quotients**, for $y=vx$ and for checking an answer (Class 12 Ch 5).
- **Laws of logarithms:** $\log a+\log b=\log ab$ and $e^{\log x}=x$ (Class 11, Class 12 Ch 5).
- **Second derivatives** $\dfrac{d^2y}{dx^2}$, for reading the order (Class 12 Ch 5).
:::

## Order, degree and the two kinds of solution

The [[**order**|order-of-a-differential-equation]] of a differential equation is the order of the highest [[derivative]] in it. The [[**degree**|degree-of-a-differential-equation]] is the power of that highest derivative, once the equation has been written as a [[polynomial]] in its derivatives (no roots or fractions involving them).

- $\left(\dfrac{d^2y}{dx^2}\right)^3+\left(\dfrac{dy}{dx}\right)^4+y=0$ has order 2 and degree 3.
- $\left[1+\left(\dfrac{dy}{dx}\right)^2\right]^{3/2}=\dfrac{d^2y}{dx^2}$ must be squared first; then it has order 2 and degree 2.
- $\dfrac{d^2y}{dx^2}+\sin\left(\dfrac{dy}{dx}\right)=0$ has order 2, but it is not a polynomial in $\dfrac{dy}{dx}$, so its degree is **not defined**.

:::tip Degree not defined
If a derivative sits inside $\sin$, $\cos$, $\log$ or an exponent, the degree is "not defined". It is not 1, and it is not 0.
:::

Integrating introduces a constant. The [[**general solution**|general-solution]] contains as many [[arbitrary constants|arbitrary-constant]] as the order. A [[**particular solution**|particular-solution]] has none: you fix the constant using a given condition such as "$y=1$ when $x=0$".

```ng-mnemonic
id: boss-and-its-power
title: Order and degree
trick: **Order = the boss; degree = the boss's power**
meaning: **Order:** the highest derivative present (the boss).
meaning: **Degree:** the power of that highest derivative, once the equation is a polynomial in derivatives. If it is not ($\sin y'$, $e^{y''}$), the degree is not defined.
prompt: How do you read the order and the degree of a differential equation?
```

```ng-fill
id: fill-order-degree
title: Order and degree
cols: Equation | Order | Degree
row: $\tfrac{d^2y}{dx^2}+5\left(\tfrac{dy}{dx}\right)^3=0$ | [[2]] | [[1]]
row: $\left(\tfrac{dy}{dx}\right)^2+y=x$ | [[1]] | [[2]]
row: $\left(\tfrac{d^2y}{dx^2}\right)^3+\left(\tfrac{dy}{dx}\right)^4+y=0$ | [[2]] | [[3]]
row: $\tfrac{dy}{dx}+\sin\left(\tfrac{dy}{dx}\right)=0$ | [[1]] | [[not defined]]
row: Arbitrary constants (order 3) | [[3]] | —
```

**In one breath:** Order = highest derivative; degree = its power when the equation is polynomial in derivatives. General solution has arbitrary constants; a particular solution uses the given condition to remove them.

## Type 1: variables separable

If you can move everything involving $y$ (with $dy$) to one side and everything involving $x$ (with $dx$) to the other, [[integrate|integration]] both sides and you are done. The equation is then said to have its [[variables separable|variables-separable]].

:::formula Variable separable
$$\begin{aligned}f(y)\,dy&=g(x)\,dx\\\Rightarrow\ \int f(y)\,dy&=\int g(x)\,dx+C\end{aligned}$$
:::

:::skeleton Worked example: general solution (3 marks)
*Solve $e^x\tan y\,dx+(1-e^x)\sec^2y\,dy=0$.*

Separate: $\dfrac{\sec^2y}{\tan y}\,dy=\dfrac{-e^x}{1-e^x}\,dx$ [1]

Integrate: $\log|\tan y|=\log|1-e^x|+\log C$ [1½]

$\boxed{\tan y=C(1-e^x)}$ [½]
:::

Writing the constant as $\log C$ when both sides are logs is a neat trick: the [[logs|logarithm]] then combine and disappear.

:::skeleton Worked example: particular solution (3 marks)
*Find the particular solution of $\dfrac{dy}{dx}=-4xy^2$, given $y=1$ when $x=0$.*

Separate: $-\dfrac{dy}{y^2}=4x\,dx$ [1]

Integrate: $\dfrac1y=2x^2+C$ [1]

$x=0$, $y=1$ gives $C=1$, so $\dfrac1y=2x^2+1$, i.e. $\boxed{y=\dfrac{1}{2x^2+1}}$ [1]
:::

:::tip One constant, at the right moment
Add a single $C$ at the integration step, on one side only. Adding it at the very end, after simplifying, usually gives a wrong answer.
:::

[[Growth|exponential-growth]] and [[decay|exponential-decay]] problems are this type. "Rate of change proportional to the amount" means $\dfrac{dP}{dt}=kP$, which separates to give $P=P_0e^{kt}$. For example, a principal growing continuously at 5% per year satisfies $\dfrac{dP}{dt}=\dfrac{P}{20}$, so $P=P_0e^{t/20}$, and it doubles when $e^{t/20}=2$, that is after $20\log2$ years.

```ng-video
id: video-separable
title: Separate, integrate, use the condition
youtube: https://www.youtube.com/watch?v=DL-ozRGDlkY
channel: Khan Academy
note: The curve in the video must pass through $(0, 1)$. When the variables are separated, pause and finish the integration on paper yourself.
```

```ng-graph
id: graph-solution-family
title: One equation, a family of curves
x: x | -3 | 3
y: height y | -6 | 6
curve: y = C·e^(kx) | C*exp(k*x)
slider: C | constant $C$ | -3 | 3 | 0.5 | 1
slider: k | $k$ | -1 | 1 | 0.25 | 0.5
preset: through (0, 1) | C=1
preset: through (0, −2) | C=-2
note: Every curve satisfies $\dfrac{dy}{dx}=ky$: that is the general solution. A given point such as $y(0)=1$ fixes $C$ and picks one curve: the particular solution.
```

```ng-numerical
id: num-growth-triple
title: Growth problem
question: A bacteria culture grows at a rate proportional to the number present. It doubles in {{T}} hours. In how many hours will it become three times the original number?
var: T | 2 | 8 | 1
answer: T*ln(3)/ln(2)
unit: hours
dp: 2
step: $\dfrac{dN}{dt}=kN\Rightarrow\log N=kt+C\Rightarrow N=N_0e^{kt}$
step: $N=2N_0$ at $t={{T}}$: $k=\dfrac{\log2}{\,{{T}}\,}$
step: $N=3N_0$: $t=\dfrac{\log3}{k}=\dfrac{\,{{T}}\log3}{\log2}=$ **{{T*ln(3)/ln(2):2}} hours**
```

**In one breath:** Get $y$-terms with $dy$ and $x$-terms with $dx$, integrate both sides, add one constant, and use the condition if a particular solution is asked.

## Type 2: homogeneous equations

Sometimes the variables refuse to separate, but every term has the same total degree in $x$ and $y$, or the equation is built from the ratio $\dfrac yx$. Then $\dfrac{dy}{dx}=F(x,y)$ where $F$ does not change when $x$ and $y$ are both multiplied by $\lambda$. Such an equation is [[**homogeneous**|homogeneous-differential-equation]], and one substitution always works.

:::formula Homogeneous equation
Check: $F(\lambda x,\lambda y)=F(x,y)$<br>
Substitute $y=vx$, so $\dfrac{dy}{dx}=v+x\dfrac{dv}{dx}$
:::

After the substitution the equation becomes separable in $v$ and $x$.

:::skeleton Worked example: homogeneous equation (3 marks)
*Solve $x\dfrac{dy}{dx}=y-x\tan\dfrac yx$.*

$\dfrac{dy}{dx}=\dfrac yx-\tan\dfrac yx=F(x,y)$, and $F(\lambda x,\lambda y)=F(x,y)$, so the equation is homogeneous [½]

Put $y=vx$: $v+x\dfrac{dv}{dx}=v-\tan v$, so $\cot v\,dv=-\dfrac{dx}{x}$ [1]

Integrate: $\log|\sin v|=-\log|x|+\log C$, so $x\sin v=C$ [1]

Replace $v$ by $\dfrac yx$: $\boxed{x\sin\dfrac yx=C}$ [½]
:::

:::tip Finish the substitution
The answer must be in $x$ and $y$. Leaving $v$ in the final line loses the last ½ mark.
:::

If the equation is easier as $\dfrac{dx}{dy}$ in terms of $\dfrac xy$ (you will see $e^{x/y}$ or $\dfrac xy$ in it), use $x=vy$ with $\dfrac{dx}{dy}=v+y\dfrac{dv}{dy}$ instead.

```ng-video
id: video-homogeneous
title: The substitution that makes it separable
youtube: https://www.youtube.com/watch?v=TI1yYO_8LoI
channel: Khan Academy India - English
note: Afterwards solve $\dfrac{dy}{dx}=\dfrac{x+y}{x}$ on paper with $y=vx$. You should reach $y=x\log\lvert x\rvert+Cx$.
```

```ng-steps
id: steps-homogeneous
title: Solving a homogeneous equation
step: Write it as $\dfrac{dy}{dx}=F(x,y)$ and show $F(\lambda x,\lambda y)=F(x,y)$: that line earns a mark.
step: Put $y=vx$, so $\dfrac{dy}{dx}=v+x\dfrac{dv}{dx}$.
step: Simplify: the equation becomes variable separable in $v$ and $x$.
step: Separate and integrate both sides.
step: Replace $v$ by $\dfrac yx$ and tidy up.
```

```ng-numerical
id: num-homogeneous-curve
title: Follow the curve to the next point
question: A curve with $y>0$ satisfies $\dfrac{dy}{dx}=\dfrac{x^2+y^2}{xy}$ and passes through $(1, {{a}})$. Find $y$ when $x={{b}}$.
var: a | 1 | 4 | 1
var: b | 2 | 6 | 1
answer: b*sqrt(2*ln(b)+a^2)
dp: 2
step: Homogeneous, so put $y=vx$: $v+x\dfrac{dv}{dx}=\dfrac{1+v^2}{v}$, which gives $v\,dv=\dfrac{dx}{x}$.
step: Integrate: $\dfrac{v^2}{2}=\log x+C$. At $x=1$, $v={{a}}$, so $C={{a^2/2:1}}$.
step: Put $v=\dfrac yx$ back: $y^2=x^2(2\log x+{{a^2:0}})$.
step: At $x={{b}}$: $y={{b}}\sqrt{2\log{{b}}+{{a^2:0}}}=$ **{{b*sqrt(2*ln(b)+a^2):2}}**
```

**In one breath:** Same degree in every term, or $\dfrac yx$ everywhere: say it is homogeneous, put $y=vx$, separate $v$ and $x$, integrate, and put $\dfrac yx$ back.

## Type 3: linear equations

A first-order equation is [[**linear**|linear-differential-equation]] when $y$ and $\dfrac{dy}{dx}$ appear only to the first power and are not multiplied together. Its standard form has the [[coefficient]] of $\dfrac{dy}{dx}$ equal to 1.

:::formula Linear equation in $y$
Standard form: $\dfrac{dy}{dx}+Py=Q$, with $P$, $Q$ functions of $x$<br>
Integrating factor: $\text{I.F.}=e^{\int P\,dx}$<br>
Solution: $y\cdot(\text{I.F.})=\displaystyle\int Q\cdot(\text{I.F.})\,dx+C$
:::

The [[integrating factor|integrating-factor]] is chosen so that, by the [[product rule|product-rule]], the left side becomes the derivative of $y\times\text{I.F.}$, which is why the solution has that shape. Because $e^{\log f(x)}=f(x)$, most integrating factors are simple: $P=\dfrac1x$ gives $x$, $P=\cot x$ gives $\sin x$, $P=\tan x$ gives $\sec x$, and $P=\dfrac{2x}{1+x^2}$ gives $1+x^2$.

```ng-video
id: video-integrating-factor
title: Where the integrating factor comes from
youtube: https://www.youtube.com/watch?v=2H6BZHlD_3g
channel: Dr. Trefor Bazett
note: Watch for the moment the left side becomes one derivative of a product. Then write that single line on paper for $\dfrac{dy}{dx}+\dfrac yx=x^2$.
```

:::skeleton Worked example: linear equation, particular solution (3 marks)
*Solve $\dfrac{dy}{dx}+2y\tan x=\sin x$, given $y=0$ when $x=\dfrac\pi3$.*

Here $P=2\tan x$, $Q=\sin x$. I.F. $=e^{\int2\tan x\,dx}=e^{2\log\sec x}=\sec^2x$ [1]

$y\sec^2x=\displaystyle\int\sin x\sec^2x\,dx+C=\int\sec x\tan x\,dx+C=\sec x+C$ [1]

$x=\dfrac\pi3$, $y=0$: $0=2+C$, so $C=-2$ [½]

$y\sec^2x=\sec x-2$, i.e. $\boxed{y=\cos x-2\cos^2x}$ [½]
:::

:::tip Standard form first
Divide through so that the coefficient of $\dfrac{dy}{dx}$ is 1 *before* reading off $P$. In $x\dfrac{dy}{dx}+2y=x^2\log x$, $P$ is $\dfrac2x$, not 2.
:::

Some equations are not linear in $y$ but become linear when you treat $x$ as the unknown. Write them as $\dfrac{dx}{dy}+Px=Q$ with $P$, $Q$ functions of $y$; then $\text{I.F.}=e^{\int P\,dy}$ and $x\cdot(\text{I.F.})=\displaystyle\int Q\cdot(\text{I.F.})\,dy+C$.

:::skeleton Worked example: linear in $x$ (3 marks)
*Solve $y\,dx-(x+2y^2)\,dy=0$.*

$\dfrac{dx}{dy}=\dfrac{x+2y^2}{y}$, so $\dfrac{dx}{dy}-\dfrac xy=2y$: linear in $x$ with $P=-\dfrac1y$, $Q=2y$ [1]

I.F. $=e^{-\log y}=\dfrac1y$ [½]

$\dfrac xy=\displaystyle\int2y\cdot\dfrac1y\,dy+C=2y+C$ [1]

$\boxed{x=2y^2+Cy}$ [½]
:::

```ng-mnemonic
id: p-up-q-in
title: Linear equation dy/dx + Py = Q
trick: **P goes up, Q goes in**
meaning: **P goes up** into the power: I.F. $=e^{\int P\,dx}$.
meaning: **Q goes in** to the integral: $y\cdot(\text{I.F.})=\int Q\cdot(\text{I.F.})\,dx+C$.
meaning: First make the coefficient of $\dfrac{dy}{dx}$ equal to 1.
prompt: Where do P and Q go in the solution of a linear differential equation?
```

```ng-steps
id: steps-linear
title: Solving a linear equation
step: Divide through so that the equation reads $\dfrac{dy}{dx}+Py=Q$; write down $P$ and $Q$.
step: Integrating factor: I.F. $=e^{\int P\,dx}$, simplified (for example $e^{\log x}=x$).
step: Write the solution: $y\cdot(\text{I.F.})=\int Q\cdot(\text{I.F.})\,dx+C$.
step: Integrate the right-hand side.
step: For a particular solution, use the given condition to find $C$.
```

```ng-derive
id: derive-linear-solve
title: Solve a linear equation
prompt: Solve $x\dfrac{dy}{dx}+y=x^3$, $x>0$.
time: 4
check: Standard form $\dfrac{dy}{dx}+\dfrac yx=x^2$; $P=\dfrac1x$, $Q=x^2$ | 0.5
check: I.F. $=e^{\int\frac1x dx}=e^{\log x}=x$ | 1
check: $y\cdot x=\displaystyle\int x^2\cdot x\,dx+C$ | 0.5
check: $xy=\dfrac{x^4}{4}+C$, that is $y=\dfrac{x^3}{4}+\dfrac Cx$ | 1
```

```ng-numerical
id: num-linear-value
title: Linear equation, particular value
question: Solve $x\dfrac{dy}{dx}+2y={{4*m:0}}x^2$ for $x>0$, given $y={{a}}$ when $x=1$. What is $y$ when $x={{b}}$?
var: m | 1 | 3 | 1
var: a | 4 | 8 | 1
var: b | 2 | 4 | 1
answer: m*b^2+(a-m)/b^2
dp: 2
step: Divide by $x$: $\dfrac{dy}{dx}+\dfrac2xy={{4*m:0}}x$, so $P=\dfrac2x$ and I.F. $=e^{2\log x}=x^2$.
step: $yx^2=\displaystyle\int{{4*m:0}}x^3\,dx={{m}}x^4+C$. At $x=1$, $y={{a}}$: $C={{a-m:0}}$.
step: $y={{m}}x^2+\dfrac{ {{a-m:0}} }{x^2}$
step: At $x={{b}}$: $y=$ **{{m*b^2+(a-m)/b^2:2}}**
```

**In one breath:** Standard form, $\text{I.F.}=e^{\int P\,dx}$, then $y\times\text{I.F.}=\int Q\times\text{I.F.}\,dx+C$. If $y$ appears squared or inside a function, try $\dfrac{dx}{dy}$.

## Choosing the method

Run through the three types in this order; it takes a few seconds and saves the question.

1. Can the $x$'s and $y$'s be separated? Then it is **variable separable**.
2. Is every term of the same degree, or does $\dfrac yx$ appear? Then it is **homogeneous**: $y=vx$.
3. Do $y$ and $\dfrac{dy}{dx}$ appear only to the first power? Then it is **linear in $y$**. If not, turn it over and check whether it is **linear in $x$**.

Forming a differential equation from a given family of curves is not in the 2026–27 syllabus; you are only asked to solve.

```ng-fill
id: three-types
title: The three types at a glance
cols: Looks like | Key step | Do not miss
row: $f(y)\,dy=g(x)\,dx$ | [[separate, integrate]] | one $+C$
row: $\tfrac{dy}{dx}=F\left(\tfrac yx\right)$ | [[put $y=vx$]] | the $\lambda$ check
row: $\tfrac{dy}{dx}+Py=Q$ | [[multiply by I.F.]] | state $P$, $Q$
```

```ng-fill
id: fill-name-the-type
title: Name the type before you solve
cols: Equation | Type and first step
row: $\tfrac{dy}{dx}=e^{x+y}$ | [[separable: $e^{-y}dy=e^x dx$]]
row: $\tfrac{dy}{dx}=\tfrac{x^2+y^2}{2xy}$ | [[homogeneous: $y=vx$]]
row: $\tfrac{dy}{dx}+y\cot x=\cos x$ | [[linear in $y$: I.F. $=\sin x$]]
row: $(x+3y^2)\tfrac{dy}{dx}=y$ | [[linear in $x$: I.F. $=\tfrac1y$]]
row: $\tfrac{dy}{dx}=\tfrac{1+y^2}{1+x^2}$ | [[separable: two $\tan^{-1}$]]
```

**In one breath:** Separable first, homogeneous second, linear third. Name the type in your first line, then follow its routine.
