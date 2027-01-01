# Ch 12 · Limits and Derivatives

## Limits

:::formula Existence
$$\lim_{x\to a^-}f=\lim_{x\to a^+}f$$
f(a) does not matter
:::

:::formula Algebra of limits
$$\begin{aligned}\lim(f\pm g)&=\lim f\pm\lim g\\\lim fg&=\lim f\cdot\lim g\\\lim\tfrac fg&=\tfrac{\lim f}{\lim g}\end{aligned}$$
last one: lower limit not 0
:::

:::formula Power quotient
$$\lim_{x\to a}\frac{x^n-a^n}{x-a}=na^{n-1}$$
:::

:::formula Trigonometric limits
$$\lim_{x\to0}\frac{\sin x}x=1,\quad\lim_{x\to0}\frac{\tan x}x=1$$
$$\lim_{x\to0}\frac{1-\cos x}{x^2}=\frac12$$
:::

:::formula Limits with e and ln
$$\lim_{x\to0}\frac{e^x-1}x=1$$
$$\lim_{x\to0}\frac{\ln(1+x)}x=1$$
:::

## Derivatives

:::formula First principle
$$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}h$$
slope of the tangent, rate at a moment
:::

:::formula Tangent at x = a
$$y-f(a)=f'(a)\,(x-a)$$
:::

:::formula Powers
$$(x^n)'=nx^{n-1}$$
$$(\sqrt x)'=\frac1{2\sqrt x},\quad\left(\frac1x\right)'=-\frac1{x^2}$$
:::

:::formula Rules
$$\begin{aligned}(u\pm v)'&=u'\pm v'\\(cu)'&=c\,u'\\(uv)'&=u'v+uv'\\\left(\tfrac uv\right)'&=\tfrac{u'v-uv'}{v^2}\end{aligned}$$
:::

:::formula Trigonometric functions
$$\begin{aligned}(\sin x)'&=\cos x\\(\cos x)'&=-\sin x\\(\tan x)'&=\sec^2x\\(\cot x)'&=-\text{cosec}^2x\\(\sec x)'&=\sec x\tan x\\(\text{cosec}\,x)'&=-\text{cosec}\,x\cot x\end{aligned}$$
:::
