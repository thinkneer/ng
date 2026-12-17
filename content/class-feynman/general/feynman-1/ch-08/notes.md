# Lecture 8 · Motion

**Read the lecture:** [Feynman Lectures, Vol I, Lecture 8](https://www.feynmanlectures.caltech.edu/I_08.html), free on Caltech's site. Read it once straight through, then come back here to understand it, draw it and test yourself.

Before you can ask *why* things move (Lecture 9), you need a sharp way to say *how* they move. This lecture builds that language from scratch: position as a function of time, what "speed at an instant" can possibly mean, and the two great tools that grew out of that question, the derivative and the integral. Newton and Leibniz invented calculus largely to describe motion, and this lecture shows the ideas being born from the physics, not from a maths syllabus.

:::tip You need from earlier
- Speed, velocity and the equations of uniformly accelerated motion (Class 9 Science, Motion; Class 11 Physics, Motion in a Straight Line)
- Reading and drawing graphs, slope of a straight line (Class 9 Maths, Linear Equations; Class 11 Maths, Straight Lines)
- The binomial expansion $(a+b)^2$, $(a+b)^3$ (Class 9 Maths, Polynomials)
- Measuring time and distance (Lecture 5)
:::

## 8-1 · Description of motion

The simplest motion is along a straight line, and the simplest description is a table: at each clock reading, where is the thing? Drop a stone from a tall tower and photograph it with a flash every second. Its distance fallen grows like this:

```ng-fill
id: l08-fall-table
title: A stone dropped from rest (no air)
cols: Time t (s) | Distance fallen s (m) | Rule
row: 0 | 0 | $4.9\times0^2$
row: 1 | 4.9 | $4.9\times1^2$
row: 2 | [[19.6]] | $4.9\times2^2$
row: 3 | [[44.1]] | [[$4.9\times3^2$]]
row: 4 | [[78.4]] | $4.9\times4^2$
```

The table is fine, but a rule is better: $s = 4.9\,t^2$, with $s$ in metres and $t$ in seconds. Better still for the eye is a **graph**, distance up, time across, whose **[[slope]]** (steepness) shows how fast the distance grows. Our stone's graph is a curve that gets steeper and steeper: the stone covers more ground in each second than in the one before. A car moving at a steady speed would give a straight line; a parked car, a flat one.

Notice what the description leaves out. It does not care what the stone is made of or why it falls. Describing motion, **[[kinematics]]**, is pure bookkeeping of where and when. That is its strength: the same tools describe a stone, a train, or a planet.

```ng-figure
id: l08-fall-graph
title: Distance fallen against time
svg:
<svg viewBox="0 0 320 220" role="img" aria-label="Graph of distance fallen against time for a dropped stone: a curve getting steeper, with a chord from 2 s to 3.5 s and a tangent line touching the curve at 2 s" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,195 V20 M35,190 H300" stroke-width="1.2"/>
<path d="M40,190 Q160,190 280,33.2" class="u" stroke-width="2.2"/>
<path d="M160,150.8 L250,69.95" stroke-width="1.6" stroke-dasharray="5 3"/>
<path d="M110,183.5 L230,105.1" stroke="#E0B400" stroke-width="2"/>
<circle cx="160" cy="150.8" r="4" fill="currentColor" stroke="none"/>
<circle cx="250" cy="69.95" r="3.5" fill="currentColor" stroke="none"/>
<path d="M100,190 v4 M160,190 v4 M220,190 v4 M280,190 v4" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="44" y="22">s (m)</text>
<text x="300" y="214" text-anchor="end">t (s)</text>
<text x="100" y="206" text-anchor="middle">1</text>
<text x="160" y="206" text-anchor="middle">2</text>
<text x="220" y="206" text-anchor="middle">3</text>
<text x="150" y="128" text-anchor="end">P (t = 2 s)</text>
<text x="262" y="92">chord</text>
<text x="236" y="122">tangent</text>
</g>
</svg>
caption: Our sketch of $s = 4.9t^2$. The dashed chord's slope is the average speed from 2 s to 3.5 s; the yellow tangent's slope is the speed at the instant 2 s.
part: 160, 151 | Point P at t = 2 s | The stone has fallen 19.6 m.
part: 205, 110 | Chord | Slope = distance gained ÷ time taken = average speed over the interval (27 m/s here).
part: 130, 170 | Tangent at P | Slope = speed at the instant 2 s (19.6 m/s).
part: 268, 48 | The curve steepens | More distance in each later second: the stone is speeding up.
```

```ng-draw
id: l08-draw-fall-graph
title: Draw the distance–time curve with a chord and a tangent
svg: ref: notes#l08-fall-graph
time: 4
```

**In one breath:** motion along a line is described by position as a function of time, given as a table, a rule like $s = 4.9t^2$, or a graph. Kinematics only records where and when; it does not ask why.

## 8-2 · Speed

Speed sounds easy: distance divided by time. That gives the **[[average speed]]** over an interval. Between 2 s and 3 s our stone falls $44.1 - 19.6 = 24.5$ m, so its average speed in that second is 24.5 m/s. But a speedometer does not show an average over a second or an hour; it shows the speed *now*. What could "speed at an instant" mean, when in an instant the stone goes nowhere?

The ancient Greeks tied themselves in knots over questions like this. **[[Zeno's paradox|zenos-paradox]]** goes: fast Achilles gives a tortoise a head start. By the time he reaches where the tortoise was, it has crept ahead; by the time he reaches that point, it has crept ahead again, forever. So he never catches it? The trap is to think that infinitely many steps must take infinitely long. Put numbers in: Achilles runs 10 m/s, the tortoise 1 m/s, head start 100 m. The steps take 10 s, 1 s, 0.1 s, 0.01 s, … and these add up to $11.111\ldots$ s, a perfectly finite time. Directly: Achilles gains 9 m every second, so he closes 100 m in $100/9 = 11.1$ s.

```ng-explain
id: l08-zeno
prompt: In three lines, say exactly where Zeno's argument goes wrong, using the numbers above.
lines: 3
answer: Zeno splits the chase into infinitely many stages, but the stages take 10 s, 1 s, 0.1 s, … which shrink so fast that their sum is finite, 11.1 s. Infinitely many steps do not need infinite time. Achilles closes the gap at 9 m/s and catches the tortoise after 100/9 s.
```

The same idea rescues speed at an instant. Take average speeds over shorter and shorter intervals starting at 2 s, and watch where they head:

```ng-fill
id: l08-shrinking-interval
title: Average speed from t = 2 s over a shrinking interval
cols: Interval Δt (s) | Distance Δs (m) | Average speed Δs/Δt (m/s)
row: 1 | 24.5 | [[24.5]]
row: 0.1 | 2.009 | [[20.09]]
row: 0.01 | 0.19649 | [[19.649]]
row: 0.001 | 0.0196049 | [[19.6049]]
```

The answers settle down towards 19.6 m/s. That settling value, the **[[limit]]** as the interval shrinks to nothing, is what we *mean* by the speed at the instant 2 s, the **[[instantaneous speed]]**. No single measurement gives it; it is defined by the trend.

```ng-mnemonic
id: l08-zoom-in
title: Speed at an instant
trick: **Zoom in until the curve looks straight**
meaning: On a tiny enough piece of the distance–time graph the curve is a straight line; its slope is the **speed at that instant**.
prompt: How do you find the speed at an instant from a distance–time graph?
```

**In one breath:** average speed is distance ÷ time over an interval. Speed at an instant is the limit of average speeds as the interval shrinks; like Zeno's shrinking stages, infinitely many smaller and smaller pieces settle on a finite answer (19.6 m/s for our stone at 2 s).

## 8-3 · Speed as a derivative

Let us do the limit with algebra instead of a table. Call the small time step $\epsilon$. At time $t$ the stone has fallen $4.9t^2$; at $t + \epsilon$ it has fallen $4.9(t+\epsilon)^2 = 4.9t^2 + 9.8t\epsilon + 4.9\epsilon^2$. The extra distance is $9.8t\epsilon + 4.9\epsilon^2$, and the average speed over the step is

$$\frac{\Delta s}{\Delta t} = 9.8t + 4.9\epsilon$$

Now let $\epsilon$ shrink to nothing: the last term vanishes and the speed is exactly $v = 9.8t$. At $t = 2$ s that is 19.6 m/s, the number the table was creeping towards. The ratio of a vanishing change in $s$ to a vanishing change in $t$ is called the **[[derivative]]** of $s$ with respect to $t$, written $ds/dt$. The quantities $ds$ and $dt$ are **[[infinitesimal]]**: smaller than any size you name, but with a definite ratio.

:::formula Speed as a derivative
$v = \dfrac{ds}{dt} = \lim\limits_{\Delta t\to0}\dfrac{\Delta s}{\Delta t}$

On a graph: the slope of the **[[tangent]]** to the distance–time curve.
:::

Doing this once for each kind of formula gives a few rules you can then use without repeating the limit:

```ng-fill
id: l08-derivative-rules
title: Derivatives worth knowing by heart
cols: Function of t | Its derivative | Why
row: a constant $c$ | [[0]] | it never changes
row: $t$ | [[1]] | grows one for one
row: $t^2$ | [[$2t$]] | the step above
row: $t^3$ | [[$3t^2$]] | expand $(t+\epsilon)^3$
row: $t^n$ | [[$nt^{n-1}$]] | binomial: only the $\epsilon$ term survives
row: $c\,f(t)$ | [[$c\,f'(t)$]] | constants come along
row: $f + g$ | [[$f' + g'$]] | changes add
```

```ng-derive
id: l08-derive-power-rule
title: The derivative of t to the n
prompt: Starting from the definition $\dfrac{ds}{dt} = \lim\limits_{\epsilon\to0}\dfrac{s(t+\epsilon)-s(t)}{\epsilon}$, show that the derivative of $s = t^n$ is $nt^{n-1}$ for a whole number $n$.
time: 6
check: Expand $(t+\epsilon)^n = t^n + nt^{n-1}\epsilon + (\text{terms in }\epsilon^2, \epsilon^3, \ldots)$ | 1
check: Subtract $t^n$: the change is $nt^{n-1}\epsilon + (\epsilon^2\text{ terms})$ | 1
check: Divide by $\epsilon$: $nt^{n-1} + (\text{terms with at least one }\epsilon)$ | 1
check: Let $\epsilon\to0$: every leftover term vanishes, leaving $nt^{n-1}$ | 1
```

```ng-graph
id: l08-distance-and-speed
title: Distance and speed of a falling stone
x: time t (s) | 0 | 4
y: s (m) or v (m/s) | 0 | 80
curve: distance s | g/2*x^2
curve: speed v = ds/dt | g*x
slider: g | g (m/s²) | 1 | 25 | 0.1 | 9.8
preset: Earth | g=9.8
preset: Moon | g=1.6
preset: Jupiter | g=24.8
note: At every moment the straight line's height equals the steepness of the curve: speed is the slope of distance. On the Moon both are about six times smaller.
```

```ng-numerical
id: l08-speed-from-rule
title: Speed from a rule for position
question: A toy rocket on a track has position $x = {{A}}t^3$ metres ($t$ in seconds). Find its speed at $t = {{T}}$ s.
var: A | 0.5 | 3 | 0.5
var: T | 1 | 5 | 1
answer: 3*A*T^2
unit: m/s
dp: 1
tol: 1
step: $v = \dfrac{dx}{dt} = 3\times{{A}}\,t^2$
step: At $t = {{T}}$ s: $v = 3\times{{A}}\times{{T}}^2 =$ **{{3*A*T^2:1}} m/s**
```

**In one breath:** the speed at an instant is the derivative $ds/dt$: the change in distance over a vanishing time step, the slope of the tangent. Expand, divide by the step, let it vanish: $t^2$ gives $2t$, and $t^n$ gives $nt^{n-1}$.

## 8-4 · Distance as an integral

Now turn the problem round. Your car has no odometer, only a speedometer, and a friend writes down its reading every second. How far did you go? In one second at roughly constant speed $v$, you go about $v\,\Delta t$. Add these pieces for every second; for a better answer, read the speedometer more often and add more, thinner pieces. In the limit of vanishing steps the sum becomes the **[[integral]]**:

:::formula Distance as an integral
$s = \displaystyle\int_{t_1}^{t_2} v\,dt$

On a graph: the area under the speed–time curve between the two times.
:::

Each piece $v\,\Delta t$ is a thin strip of the speed–time graph, height $v$ and width $\Delta t$, so the total is the **[[area under the curve|area-under-the-curve]]**. For our stone, $v = 9.8t$ is a straight line from the origin, so the area up to time $t$ is a triangle: $\tfrac12 \times t \times 9.8t = 4.9t^2$. We are back exactly where we started. Integration undoes differentiation; the two halves of **[[calculus]]** are inverses of each other.

```ng-figure
id: l08-area-strips
title: Adding up strips under the speed graph
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Speed against time for a falling stone, a straight line from the origin; three vertical strips, each as tall as the line at the strip's middle, fill the area under the line" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="50" y="150.4" width="70" height="19.6" class="uf" fill-opacity="0.3" stroke-width="1"/>
<rect x="120" y="111.2" width="70" height="58.8" class="uf" fill-opacity="0.3" stroke-width="1"/>
<rect x="190" y="72" width="70" height="98" class="uf" fill-opacity="0.3" stroke-width="1"/>
<path d="M50,175 V20 M45,170 H300" stroke-width="1.2"/>
<path d="M50,170 L260,52.4" stroke="#E0B400" stroke-width="2.2"/>
<path d="M120,170 v4 M190,170 v4 M260,170 v4" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="54" y="22">v (m/s)</text>
<text x="300" y="194" text-anchor="end">t (s)</text>
<text x="120" y="186" text-anchor="middle">1</text>
<text x="190" y="186" text-anchor="middle">2</text>
<text x="260" y="186" text-anchor="middle">3</text>
<text x="206" y="34">v = 9.8t</text>
<text x="70" y="60">area = distance</text>
</g>
</svg>
caption: Our sketch: each strip is as tall as the speed at the middle of its second. The triangles it cuts off and adds on are equal, so the three strips give exactly the area under the line: 4.9 + 14.7 + 24.5 = 44.1 m in 3 s.
part: 155, 111 | Top of a strip | Taken at the middle of the second; the line crosses it exactly there.
part: 225, 125 | One strip | Speed × time = the distance gone in that second (24.5 m in the third second).
part: 85, 160 | First strip | Only 4.9 m: the stone starts from rest.
part: 245, 61 | The speed line | A straight line because the speed grows at a steady rate.
```

```ng-draw
id: l08-draw-area-strips
title: Draw the speed graph and shade the strips
svg: ref: notes#l08-area-strips
time: 3
```

Midpoint strips are a good trick to remember: they are exact for a straight-line graph and very accurate for gentle curves. Lecture 9 uses the very same trick to work out motion step by step.

```ng-numerical
id: l08-distance-from-speed
title: Distance from a speed rule
question: A cart starts from rest and its speed grows as $v = {{k}}t^2$ m/s. How far does it go in the first {{T}} s?
var: k | 0.5 | 2 | 0.5
var: T | 2 | 6 | 1
answer: k*T^3/3
unit: m
dp: 1
tol: 1
step: $s = \displaystyle\int_0^{T}{{k}}\,t^2\,dt = \dfrac{ {{k}}\,T^3}{3}$ (since the derivative of $t^3/3$ is $t^2$)
step: $s = \dfrac{ {{k}}\times{{T}}^3}{3} =$ **{{k*T^3/3:1}} m**
```

**In one breath:** to get distance from speed, add up speed × time over many thin slices; in the limit that sum is the integral, the area under the speed–time graph. Integration undoes differentiation: the area under $v = 9.8t$ gives back $s = 4.9t^2$.

## 8-5 · Acceleration

Speed itself can change, and so can direction. The rate at which the **[[velocity]]** (speed together with direction) changes is the **[[acceleration]]**:

:::formula Acceleration
$a = \dfrac{dv}{dt} = \dfrac{d^2s}{dt^2}$

The derivative of the speed, or the second derivative of position. Unit m/s².
:::

For our stone, $v = 9.8t$, so $a = 9.8$ m/s² at every moment: the same in every second. That is **[[free fall|free-fall]]** without air: the acceleration $g$. A motion whose acceleration never changes is **[[uniform acceleration]]**, and integrating twice gives the equations you met in school, now derived instead of memorised.

:::formula Uniform acceleration
$v = u + at$

$s = ut + \tfrac12at^2$

$v^2 = u^2 + 2as$

$u$ = speed at $t = 0$. The third comes from eliminating $t$ from the first two.
:::

The first is the integral of the constant $a$; the second is the integral of the first; the third, which has no time in it, is the one to reach for when a question gives distances and speeds but no clock. For a stone dropped from rest, $s = \tfrac12gt^2$ draws a **[[parabola]]** on the distance–time graph, which is our curve.

When all you have is a table of positions, you find acceleration from differences of differences:

```ng-steps
id: l08-table-to-acceleration
title: From a table of positions to the acceleration
step: **Write the positions** at equal time steps $\Delta t$, for example a video frame by frame.
step: **Subtract neighbours:** each difference ÷ $\Delta t$ is the average velocity in that step, belonging to the middle of the step.
step: **Subtract neighbouring velocities:** each difference ÷ $\Delta t$ is the average acceleration.
step: **If the second differences are all equal,** the acceleration is uniform; that is the signature of free fall or a steady push.
```

Real motion happens in three dimensions. Then we describe it with three numbers, $x(t)$, $y(t)$, $z(t)$, and each **[[component]]** has its own velocity and acceleration: $v_x = dx/dt$, and so on. The distance moved in a tiny step is $\sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}$ (Pythagoras), so the speed is

:::formula Speed in three dimensions
$v = \sqrt{v_x^2 + v_y^2 + v_z^2}$

Each component found separately by differentiating $x$, $y$ and $z$.
:::

A ball thrown sideways is the neat example: across, its speed never changes; downwards, it falls exactly like a dropped stone. Put together, its path is a parabola in space.

```ng-mnemonic
id: l08-slope-and-area
title: Climbing and descending the ladder
trick: **Slope goes up the ladder, area comes back down**
meaning: Position → (slope) → velocity → (slope) → acceleration. Going back: acceleration → (area) → velocity → (area) → position.
prompt: How are position, velocity and acceleration linked by slopes and areas?
```

```ng-numerical
id: l08-braking-distance
title: How far does a car take to stop?
question: A car moving at {{V}} km/h brakes with a steady deceleration of {{a}} m/s². How far does it travel before stopping?
var: V | 36 | 108 | 18
var: a | 4 | 8 | 1
let: u = V/3.6
answer: u^2/(2*a)
unit: m
dp: 1
tol: 1
step: $u = {{V}}\div3.6 = {{u:2}}$ m/s; final speed $v = 0$
step: $v^2 = u^2 - 2as \Rightarrow s = \dfrac{u^2}{2a} = \dfrac{ {{u:2}}^2}{2\times{{a}} }$
step: $s =$ **{{u^2/(2*a):1}} m**. Double the speed and this distance becomes four times as long.
```

:::skeleton Estimate: a raindrop with no air
**Given:** a cloud base about 1 km up; $g = 9.8$ m/s²; ignore the air.<br>
**To find:** the drop's speed at the ground.

$$v = \sqrt{2gh} = \sqrt{2\times9.8\times1000}$$

$$\boxed{v \approx 140\ \text{m/s} \approx 500\ \text{km/h}}$$

Real large raindrops land at about 9 m/s. The air must hold them back hugely: without it every shower would hit like gunfire, with about $(140/9)^2 \approx 240$ times the kinetic energy per drop. Kinematics told us what *would* happen; the gap tells us a force is missing (Lecture 9).
:::

**In one breath:** acceleration is the rate of change of velocity, $a = dv/dt = d^2s/dt^2$. Uniform acceleration integrates to $v = u + at$ and $s = ut + \tfrac12at^2$; in three dimensions each direction has its own components, and speed is $\sqrt{v_x^2+v_y^2+v_z^2}$.

:::tip Where Feynman goes next
Lecture 9 explains what *causes* acceleration, $F = ma$, and uses the step-by-step idea of 8-4 to predict motion; Lecture 11 makes the three components into vectors; Lecture 15 asks what happens to time and distance for a fast-moving observer.
:::

## Explain it to a friend

Feynman's test of understanding: can you explain it simply to someone who has not studied it? Close the app and do this on paper first.

```ng-explain
id: l08-explain-to-a-friend
prompt: Explain to a friend in Class 9, in six lines and without the word "derivative", (a) what a speedometer reading of 60 km/h means when you have only been driving for two minutes, and (b) how you could work out the distance travelled if all you had were the speedometer readings taken every few seconds.
lines: 6
answer: (a) 60 km/h means that if you kept going exactly as you are going right now, you would cover 60 km in an hour; it is how fast the distance is growing at this moment, found by looking at a very short stretch of time. (b) Multiply each reading by the few seconds until the next one, which gives the distance in that little stretch, and add them all up. Take readings more often and the answer gets more exact.
```

**In one breath:** motion is position as a function of time; speed is how fast that position changes at an instant (the slope, the derivative), distance is the sum of speed × tiny times (the area, the integral), and acceleration is how fast the speed changes. Calculus was invented to say exactly this.
