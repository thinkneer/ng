# Ch 13 · Statistics — must know

## Most-repeated board questions

School year: stars are estimates of what school papers ask. ★★★ most years · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ Mean, variance and σ of classes by the shortcut method. [5]
2. ★★★ Mean deviation about the mean or median, list or table. [2–3]
3. ★★★ What happens to mean and σ for ax + b. [1–3]
4. ★★ Two observations are missing. [3–5]
5. ★★ A wrong observation is corrected or left out. [3–5]
6. ★★ Mean deviation about the median for classes. [5]
7. ★ Variance of the first n natural numbers. [1–3]

## Must-know lines and definitions

- **Measure of dispersion:** one number for the scatter of the data.
- **Four measures of dispersion:** range, quartile deviation, mean deviation, standard deviation.
- **Range of data:** largest value minus smallest value.
- **Deviation from the mean:** value minus mean, with its sign.
- **Sum of the deviations from the mean:** always 0.
- **Mean deviation:** mean of the distances from a centre, without signs.
- **Smallest mean deviation:** the one about the median.
- **Variance in words:** mean of the squared deviations from the mean.
- **Standard deviation in words:** positive square root of the variance.
- **Unit of the variance:** the unit of the data, squared.
- **Variance equal to 0:** all observations are equal.
- **Class mark:** mid-point of a class; it stands for all its values.
- **Cumulative frequency:** running total of the frequencies.
- **Classes with gaps:** ½ unit off the lower limit, ½ onto the upper.

## Key formulas

:::formula Mean deviation of a list
$$\text{M.D.}(a)=\frac1n\sum|x_i-a|$$
a = mean or median
:::

:::formula Mean deviation of a table
$$\text{M.D.}(a)=\frac1N\sum f_i|x_i-a|$$
N = ∑f, not the number of rows
:::

:::formula Median of classes
$$M=l+\frac{\frac N2-C}f\cdot h$$
C = c.f. **before** the median class
:::

:::formula Variance from the definition
$$\sigma^2=\frac1N\sum f_i(x_i-\bar x)^2$$
for a list: f = 1, N = n
:::

:::formula Variance, short formula
$$\sigma^2=\frac{\sum f_ix_i^2}N-\bar x^2$$
mean of the squares minus square of the mean
:::

:::formula Mean by step-deviation
$$\bar x=A+h\cdot\frac{\sum f_iy_i}N$$
with ${y_i=\dfrac{x_i-A}h}$
:::

:::formula Variance by step-deviation
$$\sigma^2=h^2\left[\frac{\sum f_iy_i^2}N-\left(\frac{\sum f_iy_i}N\right)^2\right]$$
do not forget h²
:::

:::formula Shift and stretch
$$y=ax+b:\quad\bar y=a\bar x+b$$
$$\sigma_y=|a|\,\sigma_x$$
:::

:::formula First n natural numbers
$$\bar x=\frac{n+1}2,\quad\sigma^2=\frac{n^2-1}{12}$$
:::

## Answer skeletons

:::skeleton Mean deviation from a table (3 marks)
Centre (mean or median) [1] → column f × distance [1] → divide by N [1]
:::

:::skeleton Shortcut method for classes (5 marks)
Mid-points and y [1] → ∑fy and ∑fy² [1] → mean [1] → variance with h² [1] → root [1]
:::

:::skeleton Two missing observations (5 marks)
Sum from the mean [1] → ∑x² from the variance [1] → x² + y² [1] → xy [1] → both values [1]
:::

:::skeleton Correct a wrong observation (4 marks)
Old ∑x and ∑x² [1] → repair both [1] → new mean [1] → new σ [1]
:::

## Quick 1-mark facts (MCQ, A–R)

- Add b to every value: mean + b, σ unchanged.
- Multiply every value by −3: σ becomes 3 times as large.
- Variance of kx: k² times the variance of x.
- Variance of 1 to 10: 8.25.
- σ and mean deviation about the mean: σ is never the smaller one.
- Variance can be negative: never, it is a mean of squares.
- One extreme value changes: range and mean strongly, median hardly.
- Mean deviation by the assumed mean: distances from the true mean.

## Mark-losing traps

:::tip Dividing by the number of rows
In a table divide by N = ∑f.
:::

:::tip Unsorted list
Put the values in order before you take the median.
:::

:::tip Squaring f
In ∑fx² only x is squared.
:::

:::tip Stopping at the variance
Read the question again: σ needs one more step, the root.
:::

:::tip Forgetting the width squared
The shortcut variance has h², the mean has h.
:::

:::tip Repairing only one sum
A wrong value sits in ∑x and in ∑x².
:::
