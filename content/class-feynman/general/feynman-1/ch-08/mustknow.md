# Lecture 8 · Motion — must know

## Most-repeated board questions

No board sets this book. The ideas worth being able to reason about (★★★ central to much of physics · ★★ used often · ★ good to know; our estimate):

1. ★★★ Speed at an instant as the limit of average speeds: the derivative.
2. ★★★ Distance as the area under the speed–time graph: the integral.
3. ★★★ Deriving $v = u + at$, $s = ut + \tfrac12at^2$ and $v^2 = u^2 + 2as$ instead of memorising them.
4. ★★ Finding velocity and acceleration from a table by differences.
5. ★★ Motion in three dimensions: components and $v = \sqrt{v_x^2+v_y^2+v_z^2}$.
6. ★ Zeno's paradox: why infinitely many steps can take a finite time.

## Must-know lines and definitions

- **Kinematics meaning:** describing where and when things move, without asking why.
- **Average speed:** distance covered divided by the time taken over an interval.
- **Instantaneous speed:** the limit of average speeds as the interval shrinks to zero.
- **Derivative ds/dt:** ratio of a vanishing change in s to a vanishing change in t.
- **Slope of a tangent:** on a distance–time graph it gives the speed at that instant.
- **Slope of a chord:** on a distance–time graph it gives the average speed.
- **Infinitesimal quantity:** smaller than any size you name, yet with definite ratios.
- **Integral of speed:** the sum of v Δt over vanishing steps; the area under the curve.
- **Calculus link:** integration undoes differentiation.
- **Acceleration meaning:** rate of change of velocity, the second derivative of position.
- **Free fall without air:** acceleration g = 9.8 m/s², the same every second.
- **Uniform acceleration:** acceleration that never changes; position grows as a parabola.
- **Zeno's paradox answer:** infinitely many shrinking stages can add to a finite time.
- **Motion in three dimensions:** x, y and z each have their own velocity and acceleration.

## Key formulas

:::formula Speed as a derivative
$v = \dfrac{ds}{dt}$

Slope of the tangent. Slip: using a chord's slope (an average) for an instant.
:::

:::formula Power rule for derivatives
$\dfrac{d}{dt}t^n = nt^{n-1}$

$t^2 \to 2t$, $t^3 \to 3t^2$; a constant $\to 0$.
:::

:::formula Distance from speed
$s = \displaystyle\int v\,dt$

Area under the v–t graph; area below the axis counts negative.
:::

:::formula Equations of uniform acceleration
$v = u + at$, $s = ut + \tfrac12at^2$

Only when $a$ is constant.
:::

:::formula Speed and distance without time
$v^2 = u^2 + 2as$

Braking distance $u^2/2a$: double speed, four times the distance.
:::

:::formula Speed from components
$v = \sqrt{v_x^2 + v_y^2 + v_z^2}$

Find each component first, then combine.
:::

## Answer skeletons

:::skeleton Speed at an instant from a rule
1. Write $s(t+\epsilon)$ and expand.
2. Subtract $s(t)$ and divide by $\epsilon$.
3. Let $\epsilon \to 0$; read off $v$.
4. Check against a short-interval average.
:::

:::skeleton Acceleration from a position table
1. First differences ÷ Δt: velocities at mid-steps.
2. Second differences ÷ Δt: accelerations.
3. Equal second differences: uniform acceleration.
:::

## Quick 1-mark facts (MCQ, A–R)

- Distance fallen from rest in t seconds: 4.9 t² metres.
- Speed of a stone 2 s after release: 19.6 m/s.
- Derivative of t³: 3t².
- Area under a speed–time graph: the distance travelled.
- Slope of a speed–time graph: the acceleration.
- Free fall from 1 km with no air: about 140 m/s at the ground.
- Achilles at 10 m/s catches a 1 m/s tortoise 100 m ahead in 11.1 s.

## Mark-losing traps

:::tip Chord is not tangent
A chord's slope is an average speed; only the tangent gives the speed at an instant.
:::

:::tip Zero speed is not zero acceleration
At the top of a throw the speed is zero but the acceleration is still g.
:::

:::tip Uniform-acceleration formulas
$s = ut + \tfrac12at^2$ fails when acceleration changes; integrate instead.
:::

:::tip Kilometres per hour
Divide km/h by 3.6 to get m/s before using $v^2 = u^2 + 2as$.
:::
