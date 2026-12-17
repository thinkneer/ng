# Lecture 9 · Newton's Laws of Dynamics — must know

## Most-repeated board questions

No board sets this book. The ideas worth being able to reason about (★★★ central to much of physics · ★★ used often · ★ good to know; our estimate):

1. ★★★ Force as the rate of change of momentum, and impulse problems: catches, crashes, belts.
2. ★★★ Newton's law in components: projectiles and inclined forces.
3. ★★★ Solving motion step by step with the half-step method.
4. ★★ Why $F = ma$ needs separate laws of force to say anything.
5. ★★ The mass on a spring: $x = A\cos\omega t$, $T = 2\pi\sqrt{m/k}$.
6. ★★ Determinism: position and velocity now fix the whole future.
7. ★ Mass growing with speed, and why $F = dp/dt$ survives it.

## Must-know lines and definitions

- **Principle of inertia:** with no force, a body keeps its velocity unchanged.
- **Mass as inertia:** mass measures how hard a body's motion is to change.
- **Momentum definition:** momentum is mass times velocity, p = mv.
- **Newton's second law:** force equals the rate of change of momentum.
- **Velocity versus speed:** velocity is speed together with its direction.
- **Circular motion at steady speed:** velocity changes, so a force acts towards the centre.
- **Newton's law in components:** each direction obeys its own equation, Fₓ = maₓ and so on.
- **Projectile motion:** steady speed across, free fall downwards; the path is a parabola.
- **Content of F = ma:** it predicts only together with an independent law of force.
- **Hooke's law:** a spring pulls back with force proportional to its stretch, F = −kx.
- **Initial conditions:** position and velocity at one moment.
- **Determinism in classical physics:** initial conditions plus force laws fix the whole future.
- **Simple harmonic motion:** a swing x = A cos ωt from a force proportional to displacement.
- **Leapfrog method:** velocities at half steps move positions at whole steps.
- **Relativistic mass growth:** m = m₀/√(1 − v²/c²), tiny except near light speed.

## Key formulas

:::formula Newton's second law
$F = \dfrac{dp}{dt}$

Fixed mass: $F = ma$. Slip: forgetting that turning is a change of velocity.
:::

:::formula Impulse form
$F\,\Delta t = \Delta p$

Same $\Delta p$ over a longer time: a smaller force.
:::

:::formula Period of a mass on a spring
$T = 2\pi\sqrt{m/k}$

Does not depend on the amplitude.
:::

:::formula Velocity components
$v_x = v\cos\theta$, $v_y = v\sin\theta$

$\theta$ measured from the $x$ axis.
:::

:::formula Range of a projectile
$R = \dfrac{u^2\sin2\theta}{g}$

Level ground, no air; largest at 45°.
:::

:::formula Half-step update
$v_{n+\frac12} = v_{n-\frac12} + \epsilon a_n$

Then $x_{n+1} = x_n + \epsilon v_{n+\frac12}$.
:::

## Answer skeletons

:::skeleton Motion from forces, step by step
1. Force law → acceleration at the current position.
2. Update velocity to the next half step.
3. Move position with the half-step velocity.
4. Repeat; check against energy or an exact solution.
:::

:::skeleton Average force in a collision
1. Momentum before and after (with signs).
2. Change of momentum.
3. Divide by the contact time.
4. Compare with the body's weight.
:::

## Quick 1-mark facts (MCQ, A–R)

- Cricket ball 0.16 kg at 30 m/s stopped in 0.1 s: average force 48 N.
- Unit of force: newton = kg m/s².
- Mass growth at 0.9c: 2.3 times the rest mass.
- Mass growth of a jet at 300 m/s: about 5 parts in 10¹³.
- Period of 2 kg on a 50 N/m spring: 1.26 s.
- Best launch angle for range on level ground, no air: 45°.
- Planet started at r = 1 with speed 0.8 (GM = 1): closest 0.47, period 3.96.

## Mark-losing traps

:::tip Motion does not need force
A moving body needs no force to keep moving; force changes motion.
:::

:::tip Constant speed is not zero force
Turning at steady speed is acceleration and needs a force.
:::

:::tip Start-of-step velocity
Moving with the velocity at the start of a step makes a swing grow; use the half step.
:::

:::tip Components do not add as numbers
Combine components with Pythagoras, not by adding them.
:::
