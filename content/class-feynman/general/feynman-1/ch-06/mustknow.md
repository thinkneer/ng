# Lecture 6 · Probability — must know

## Most-repeated board questions

No board sets this book. The ideas worth being able to reason about (★★★ central to much of physics · ★★ used often · ★ good to know; our estimate):

1. ★★★ Typical fluctuation of a count in N random trials grows as √N; the fraction steadies as 1/√N.
2. ★★★ Random walk: typical distance ℓ√N, and why diffusion is slow.
3. ★★★ The uncertainty principle as a limit on two probability spreads, and why atoms are stable.
4. ★★ Probability as a fraction of many trials; adding exclusive events, multiplying independent ones.
5. ★★ Binomial counting: the chance of k heads in N tosses.
6. ★★ Probability density and the normal distribution: 68 – 95 – 99.7.

## Must-know lines and definitions

- **Probability of an event:** the fraction of very many trials in which it happens.
- **Range of a probability:** from 0 (never) to 1 (certain).
- **Expected number of events:** N trials times the probability, NP.
- **Exclusive events rule:** chance of either is the sum of their chances.
- **Independent events rule:** chance of both is the product of their chances.
- **Probability and knowledge:** in classical physics a probability reflects what we do not know.
- **Fluctuation in a count:** the departure of a result from its expected value.
- **Standard deviation σ:** root-mean-square departure of results from the mean.
- **Coin-toss scatter:** σ = √N/2 heads for N fair tosses.
- **Law of large numbers:** the fraction of successes settles to the probability as N grows.
- **Random walk result:** mean square distance grows by one step² per step.
- **Typical random-walk distance:** step length times √N.
- **Diffusion of molecules:** spreading by many random molecular steps; slow over large distances.
- **Probability density p(x):** chance per unit range; area under it gives probability.
- **Normal distribution:** the bell curve made by adding many small random parts.
- **Uncertainty principle:** spreads in position and momentum obey Δx·Δp ≥ ħ/2.
- **Quantum probability:** fundamental, not ignorance; no experiment can beat it.
- **Electron cloud picture:** the probability density of where an electron is found.

## Key formulas

:::formula Probability as a fraction of trials
$P(A) \approx N_A/N$ for large $N$

Expected count $= NP$.
:::

:::formula Chance of k heads in N tosses
$P(k) = \dbinom{N}{k}\left(\tfrac12\right)^{N}$

Slip: forgetting the number of orderings.
:::

:::formula Standard deviation of a count
$\sigma = \sqrt{Np(1-p)}$

Fair coin: $\sigma = \sqrt{N}/2$.
:::

:::formula Random-walk distance
$D_\text{rms} = \ell\sqrt{N}$

Not $\ell N$: that is the path length.
:::

:::formula Normal distribution
$p(x) = \dfrac{e^{-x^2/2\sigma^2}}{\sigma\sqrt{2\pi}}$

68 % within ±σ, 95 % within ±2σ.
:::

:::formula Uncertainty principle
$\Delta x\,\Delta p \ge \hbar/2$

$\hbar = 1.055\times10^{-34}$ J s.
:::

## Answer skeletons

:::skeleton Random walk from scratch
1. $D_{N+1} = D_N \pm \ell$; square it.
2. Average: the cross term $\pm2\ell D_N$ vanishes.
3. Each step adds $\ell^2$: $\langle D_N^2\rangle = N\ell^2$.
4. $D_\text{rms} = \ell\sqrt{N}$; compare with the path length $N\ell$.
:::

:::skeleton Is this result a fluke?
1. Expected count $NP$.
2. Standard deviation $\sqrt{Np(1-p)}$.
3. How many σ away is the result?
4. Within 2σ: ordinary. Beyond 3σ: suspicious.
:::

## Quick 1-mark facts (MCQ, A–R)

- Sequences of 10 coin tosses: 2¹⁰ = 1024.
- Chance of exactly 5 heads in 10 tosses: about 24.6 %.
- Two sixes with two dice: 1/36.
- Most likely sum of two dice: 7, with probability 1/6.
- Steps for a random walker to get 10 steps away: about 100.
- Air molecule's mean free path: about 7 × 10⁻⁸ m.
- Reduced Planck constant ħ: 1.055 × 10⁻³⁴ J s.
- Electron in an atom: speed spread about 6 × 10⁵ m/s.

## Mark-losing traps

:::tip Expected is not guaranteed
NP is the average count, not the count you will get; expect a scatter of about √N.
:::

:::tip Mean distance zero, walker not home
A random walk's average displacement is zero, but its rms distance grows as √N.
:::

:::tip Adding non-exclusive events
P(A or B) = P(A) + P(B) only if A and B cannot both happen.
:::

:::tip Uncertainty is not clumsy measurement
Δx·Δp ≥ ħ/2 holds for perfect instruments; it is a property of the particle.
:::
