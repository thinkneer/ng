# Lecture 9 · Newton's Laws of Dynamics

**Read the lecture:** [Feynman Lectures, Vol I, Lecture 9](https://www.feynmanlectures.caltech.edu/I_09.html), free on Caltech's site. Read it once straight through, then come back here to understand it, draw it and test yourself.

Lecture 8 gave us a language for motion: position, velocity, acceleration. This lecture adds the law that says what the motion *will be*. Newton's second law links a body's change of motion to the force on it, and once you also know what the force is, the present state of a body fixes its whole future. The lecture's high point is practical: with nothing but arithmetic, repeated in small time steps, you can work out the swing of a spring or the orbit of a planet yourself, without any clever formula.

:::tip You need from earlier
- Newton's three laws of motion and momentum $p = mv$ (Class 9 Science, Force and Laws of Motion; Class 11 Physics, Laws of Motion)
- Resolving a vector into components (Class 11 Physics, Motion in a Plane)
- Velocity and acceleration as derivatives; distance from small steps (Lecture 8)
- Kepler's laws and $F = GMm/r^2$ (Lecture 7)
:::

## 9-1 · Momentum and force

Galileo found the starting point: a body left alone keeps moving in a straight line at a steady speed. This is the principle of **[[inertia]]**, Newton's first law. It means motion itself needs no cause; only a *change* in motion does.

Newton's second law says how big the change is. Every body has a **[[mass]]**, a measure of how hard it is to change its motion: a loaded truck resists a push far more than a bicycle. Mass times velocity is the **[[momentum]]** $p = mv$, and **[[Newton's second law|newtons-second-law]]** says that the **[[force]]** on a body equals the rate at which its momentum changes:

:::formula Newton's second law
$F = \dfrac{dp}{dt} = \dfrac{d(mv)}{dt}$

If the mass stays fixed: $F = m\dfrac{dv}{dt} = ma$. Force in newtons (kg m/s²).
:::

Easy example: a 0.16 kg cricket ball coming at 30 m/s is stopped in a fielder's hands in 0.1 s. Its momentum falls from $0.16\times30 = 4.8$ kg m/s to zero, so the average force is $4.8/0.1 = 48$ N. Draw the hands back so the catch takes 0.3 s, and the force drops to 16 N: same change in momentum, spread over more time.

```ng-numerical
id: l09-catch-force
title: The force of a catch
question: A 0.16 kg ball arriving at {{v}} m/s is stopped in {{t}} s. Find the average force on the hands.
var: v | 20 | 40 | 2
var: t | 0.05 | 0.3 | 0.05
let: p = 0.16*v
answer: p/t
unit: N
dp: 1
tol: 1
step: Momentum lost $= 0.16\times{{v}} = {{p:2}}$ kg m/s
step: $F = \dfrac{\Delta p}{\Delta t} = \dfrac{ {{p:2}} }{ {{t}} } =$ **{{p/t:1}} N**
```

Why write $F = dp/dt$ rather than $F = ma$? Because mass is not quite constant. Einstein's relativity (Lectures 15–16) shows that the mass of a moving body grows with its speed, $m = m_0/\sqrt{1 - v^2/c^2}$, where $m_0$ is the mass at rest; this growing mass is called the **[[relativistic mass]]**. In the form $F = dp/dt$, Newton's law survives that correction. At everyday speeds the growth is absurdly small: for a jet at 300 m/s the mass rises by about 5 parts in $10^{13}$.

```ng-graph
id: l09-mass-and-speed
title: How mass grows with speed
x: speed as a fraction of light, v/c | 0 | 0.99
y: m / m₀ | 0 | 8
curve: m/m₀ | 1/sqrt(1-x^2)
note: Flat at 1 for all everyday speeds; 1.15 at half the speed of light, 2.3 at 0.9c, 7.1 at 0.99c. No push can bring a body to the speed of light.
```

**In one breath:** inertia says motion needs no cause, only changes do. Newton's second law: force = rate of change of momentum, $F = dp/dt$, which is $ma$ when the mass is fixed. Mass grows with speed (relativity), but only noticeably near the speed of light.

## 9-2 · Speed and velocity

In everyday talk speed and velocity mean the same; in physics they do not. **[[Velocity|velocity]]** is speed *together with its direction*. So a body can keep the same speed and still change its velocity, by turning. A stone whirled on a string at a steady speed is accelerating all the time, towards the centre, and the string must pull to make that happen. Newton's law is about the change of velocity, so turning needs a force just as much as speeding up does.

```ng-compare
id: l09-speed-vs-velocity
title: Speed and velocity
cols: Speed | Velocity
row: What it says | how fast | how fast and which way
row: Kind of quantity | a single number | a direction with a size: a **[[vector]]**
row: Steady circular motion | stays the same | changes all the time
row: Force needed to keep it constant | none | none
row: Force needed to change it | only along the motion | any force at all
```

```ng-explain
id: l09-turning-needs-force
prompt: In three lines, explain why a car going round a roundabout at a steady 30 km/h needs a force on it, and where that force comes from.
lines: 3
answer: The car's direction keeps changing, so its velocity changes even though its speed does not; by Newton's second law a change of velocity needs a force. The force points towards the centre of the turn and comes from the road gripping the tyres sideways (friction).
```

**In one breath:** velocity is speed with a direction. Turning changes velocity, so it needs a force even at constant speed: circular motion is accelerated motion.

## 9-3 · Components of velocity, acceleration and force

How do we handle directions with numbers? Pick three directions at right angles, $x$, $y$ and $z$, and describe a velocity by its three **[[components|component]]**: how fast the body moves along each. The same goes for acceleration and force. Newton's law then splits into three ordinary equations, one for each direction:

:::formula Newton's law in components
$F_x = m\dfrac{dv_x}{dt}$, $F_y = m\dfrac{dv_y}{dt}$, $F_z = m\dfrac{dv_z}{dt}$

Each direction obeys its own law; a force along $y$ does nothing to $v_x$.
:::

In two dimensions, a velocity of size $v$ at an angle $\theta$ to the $x$ axis has components $v_x = v\cos\theta$ and $v_y = v\sin\theta$.

```ng-figure
id: l09-components
title: A velocity and its two components
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="An arrow v from the origin up and to the right at angle theta, with a dashed horizontal component along x and a dashed vertical component up to the arrow's tip" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M60,175 V15 M45,160 H305" stroke-width="1.1"/>
<path d="M60,160 L220,60" class="u" stroke-width="2.4"/>
<path d="M220,60 l-13,1 M220,60 l-6,11" class="u" stroke-width="2.4"/>
<path d="M60,160 H220" stroke="#E0B400" stroke-width="2" stroke-dasharray="6 3"/>
<path d="M220,160 V60" stroke="#E0B400" stroke-width="2" stroke-dasharray="6 3"/>
<path d="M95,160 A35,35 0 0 0 89.7,141.4" stroke-width="1.2"/>
<g fill="currentColor" stroke="none">
<text x="300" y="176" text-anchor="end">x</text>
<text x="66" y="22">y</text>
<text x="112" y="86">v</text>
<text x="100" y="152">θ</text>
<text x="170" y="192" text-anchor="middle">v<tspan font-size="8" dy="3">x</tspan><tspan dy="-3"> = v cos θ</tspan></text>
<text x="230" y="132">v<tspan font-size="8" dy="3">y</tspan><tspan dy="-3"> = v sin θ</tspan></text>
</g>
</svg>
caption: Our sketch: the velocity arrow is the long side of a right-angled triangle; its shadows along $x$ and $y$ are the components, and Pythagoras gives back the speed.
part: 220, 60 | Tip of the velocity | Its length is the speed $v$, its direction the way the body moves.
part: 140, 110 | Velocity arrow | One arrow carries both the size and the direction.
part: 150, 160 | Horizontal component | $v_x = v\cos\theta$: how fast the body moves along $x$.
part: 220, 92 | Vertical component | $v_y = v\sin\theta$: how fast it moves along $y$.
```

```ng-draw
id: l09-draw-components
title: Draw a velocity and its components
svg: ref: notes#l09-components
time: 3
```

```ng-numerical
id: l09-split-velocity
title: Split a velocity into components
question: A ball leaves a bat at {{v}} m/s, {{th}}° above the horizontal. Find its horizontal and vertical components.
var: v | 15 | 40 | 5
var: th | 20 | 70 | 5
let: vx = v*cos(th*pi/180)
let: vy = v*sin(th*pi/180)
answer: vy
unit: m/s (vertical)
dp: 1
tol: 1
step: $v_x = {{v}}\cos{{th}}° = {{vx:1}}$ m/s
step: $v_y = {{v}}\sin{{th}}° =$ **{{vy:1}} m/s**
step: Check: $\sqrt{ {{vx:1}}^2 + {{vy:1}}^2 } \approx {{v}}$ m/s
```

The power of components shows in a thrown ball. Gravity pulls only downwards, so across, there is no force and $v_x$ never changes; downwards, the ball falls exactly like a dropped stone. Two easy motions, put together, give the curved path.

```ng-derive
id: l09-derive-projectile
title: The path of a thrown ball is a parabola
prompt: A ball is thrown at speed $u$ at angle $\theta$ above the horizontal, with no air. Using $F_x = 0$ and $F_y = -mg$, show that its path is $y = x\tan\theta - \dfrac{g\,x^2}{2u^2\cos^2\theta}$, a parabola.
time: 7
check: Across: $F_x = 0$, so $v_x = u\cos\theta$ always and $x = ut\cos\theta$ | 1
check: Up: $a_y = -g$, so $y = ut\sin\theta - \tfrac12gt^2$ | 1
check: Eliminate time: $t = x/(u\cos\theta)$ | 1
check: Substitute: $y = x\tan\theta - \dfrac{gx^2}{2u^2\cos^2\theta}$, of the form $y = bx - cx^2$: a parabola | 1
```

```ng-mnemonic
id: l09-each-direction
title: Components keep to themselves
trick: **Each direction minds its own business**
meaning: $F_x$ changes only $v_x$, $F_y$ only $v_y$. A thrown ball: steady across, free fall down.
prompt: How does Newton's law treat motion in different directions?
```

**In one breath:** describe velocity, acceleration and force by components along $x$, $y$, $z$; Newton's law holds separately in each direction. A thrown ball moves steadily across and falls freely down, so its path is a parabola.

## 9-4 · What is the force?

Here is a worry. If force is *defined* as mass times acceleration, then $F = ma$ says nothing: it is true of any motion at all. Newton's law has real content only because of two more things. First, it says that with **no** force there is no acceleration, and we can recognise "no force": a body far from everything. Second, and more important, there are separate **laws of force** that say, independently, what the force is in a given situation. Then $F = ma$ is a prediction that can fail.

```ng-fill
id: l09-force-laws
title: Laws that say what the force is
cols: Situation | Force law | What it depends on
row: Gravity between masses | [[$F = GMm/r^2$]] | the masses and their distance (Lecture 7)
row: Weight near the ground | [[$F = mg$]] | the mass only
row: A stretched spring | [[$F = -kx$]] | how far it is stretched
row: Charges | $F = kq_1q_2/r^2$ | [[the charges and their distance]]
```

The spring law is **[[Hooke's law|hookes-law]]**: stretch or squeeze a spring by $x$ from its natural length and it pulls back with a force proportional to $x$. The constant $k$ is the **[[spring constant]]**, in N/m; the minus sign means the force always points back towards the natural length. Newton adds one more piece, the third law: forces come in equal and opposite pairs, so the pushes inside a body cancel and only outside forces move it as a whole.

```ng-explain
id: l09-not-a-definition
prompt: In three lines, explain why $F = ma$ would be an empty statement by itself, and what turns it into a law that could be proved wrong.
lines: 3
answer: If we called whatever m times a equals "the force", every motion would obey F = ma and nothing would be predicted. It becomes a real law because separate force laws (gravity, Hooke's law, electric forces) tell us F from the situation alone; then F = ma predicts the acceleration, and experiment can check it.
```

**In one breath:** $F = ma$ has content only together with laws of force, like gravity, $mg$ and Hooke's spring law $F = -kx$, which say what the force is without looking at the motion. Then the law makes predictions that experiments can test.

## 9-5 · Meaning of the dynamical equations

Put a law of force into Newton's law and you get a rule that says what the acceleration is *now*, from where the body is *now*. Take a mass $m$ on a spring:

$$m\frac{d^2x}{dt^2} = -kx$$

This is a **[[differential equation]]**: it links $x$ to its own rate of change. Its meaning is a recipe. If you know where the mass is and how fast it is moving at one moment, the **[[initial conditions]]**, then the equation gives its acceleration, so you know how its velocity will change a moment later, and so where it will be, and so the new acceleration, and so on, for ever. The present fixes the future. This is the clockwork picture of classical physics, called **[[determinism]]** (quantum mechanics, Lecture 37, will spoil it).

For the spring the recipe leads to a smooth back-and-forth swing, **[[simple harmonic motion]]**:

:::formula Mass on a spring
$x = A\cos\omega t$, $\omega = \sqrt{k/m}$, period $T = 2\pi\sqrt{m/k}$

Released from rest at $x = A$. Heavier mass or softer spring: slower swing.
:::

You can check it with Lecture 8's rules: differentiate $\cos\omega t$ twice and you get $-\omega^2\cos\omega t$, so the acceleration is $-\omega^2 x = -(k/m)x$, exactly what the force law demands.

```ng-graph
id: l09-spring-swing
title: A mass swinging on a spring
x: time t (s) | 0 | 6
y: position x (cm) | -12 | 12
curve: x | A*cos(sqrt(k/m)*x)
slider: A | amplitude A (cm) | 2 | 10 | 1 | 8
slider: k | spring constant k (N/m) | 5 | 50 | 1 | 20
slider: m | mass m (kg) | 0.2 | 3 | 0.1 | 1
preset: Stiff spring | A=8, k=50, m=0.5
preset: Heavy mass | A=8, k=10, m=3
note: Changing the amplitude never changes the period: the swing time depends only on $m/k$.
```

```ng-numerical
id: l09-spring-period
title: Period of a mass on a spring
question: A {{m}} kg mass hangs on a spring of stiffness {{k}} N/m. How long does one full swing take?
var: m | 0.2 | 2 | 0.2
var: k | 10 | 100 | 10
answer: 2*pi*sqrt(m/k)
unit: s
dp: 2
tol: 1
step: $T = 2\pi\sqrt{m/k} = 2\pi\sqrt{ {{m}}/{{k}} }$
step: $T =$ **{{2*pi*sqrt(m/k):2}} s**
```

**In one breath:** a force law plus $F = ma$ gives a differential equation: the acceleration now follows from the position now. Knowing the position and velocity at one moment fixes the whole future; for a spring the result is the swing $x = A\cos\omega t$ with $\omega = \sqrt{k/m}$.

## 9-6 · Numerical solution of the equations

You do not need a formula like $\cos\omega t$ to predict the motion. The recipe of 9-5 can be followed with plain arithmetic, a **[[numerical method]]**: chop time into small steps, a **[[time step]]** $\epsilon$, and walk forward. The one trick that makes it accurate is Lecture 8's midpoint idea: use the velocity at the *middle* of each step to move the position, not the velocity at its start.

```ng-steps
id: l09-step-method
title: Working out motion step by step
step: **Start** with the position $x$ at $t = 0$ and the force law, which gives the acceleration $a = F/m$ there.
step: **Half a step:** the velocity at $t = \epsilon/2$ is the starting velocity plus $a\,\epsilon/2$.
step: **Move:** the position at $t = \epsilon$ is the old position plus $\epsilon$ × the half-step velocity.
step: **New force:** from the new position, the force law gives the new acceleration.
step: **Update the velocity** to the next half step: add $a\,\epsilon$. Then move again, and repeat.
```

Try it on a spring with $k/m = 1$, starting at $x = 1$ at rest, with steps of $\epsilon = 0.2$. The acceleration is $a = -x$. The first half-step velocity is $0 + (-1)(0.1) = -0.1$; the new position is $1 + 0.2\times(-0.1) = 0.98$; the new acceleration is $-0.98$; the next half-step velocity is $-0.1 + 0.2\times(-0.98) = -0.296$; and so on. Compare the steps with the exact $\cos t$:

```ng-fill
id: l09-spring-table
title: Step-by-step spring against the exact answer (ε = 0.2)
cols: t | x by steps | exact cos t
row: 0 | 1.000 | 1.000
row: 0.2 | [[0.980]] | 0.980
row: 0.4 | [[0.921]] | 0.921
row: 0.8 | 0.696 | [[0.697]]
row: 1.2 | 0.361 | [[0.362]]
row: 1.6 | [[−0.032]] | −0.029
```

Ten minutes with a pencil, and the answers agree with the exact solution to about two decimal places. A naive version that moves the position with the velocity at the *start* of each step does far worse: after one full swing with the same $\epsilon$ its amplitude has grown by more than 80 %. The half-step version is often called the **[[leapfrog method]]**, because positions and velocities leap over each other.

```ng-mnemonic
id: l09-leapfrog
title: The half-step trick
trick: **Velocities live between the ticks**
meaning: Keep positions at $t = 0, \epsilon, 2\epsilon, \ldots$ and velocities at $\epsilon/2, 3\epsilon/2, \ldots$: each moves the other along, like leapfrog.
prompt: Where does the step method keep the velocities, and why?
```

```ng-numerical
id: l09-one-step
title: One step by hand
question: A mass on a spring with $k/m = 1$ s⁻² is at $x = {{x0}}$ m with half-step velocity {{v0}} m/s. Using a step of 0.2 s, find the next position and the next half-step velocity.
var: x0 | 0.4 | 1.0 | 0.1
var: v0 | -0.5 | 0.5 | 0.1
let: x1 = x0 + 0.2*v0
let: a1 = 0 - x1
answer: v0 + 0.2*a1
unit: m/s
dp: 3
tol: 1
step: New position $x = {{x0}} + 0.2\times({{v0}}) = {{x1:3}}$ m
step: New acceleration $a = -x = {{a1:3}}$ m/s²
step: New half-step velocity $= {{v0}} + 0.2\times({{a1:3}}) =$ **{{v0+0.2*a1:3}} m/s**
```

**In one breath:** any motion can be worked out by small time steps: acceleration from the force law, velocity updated at half steps, position moved with the half-step velocity. With $\epsilon = 0.2$ this pencil method tracks the spring's $\cos t$ to two decimals; using the start-of-step velocity instead makes the swing grow wildly.

## 9-7 · Planetary motions

Now the same arithmetic on the hardest problem of Lecture 7: a planet. Use units in which $GM = 1$ for the Sun. A planet at $(x, y)$, at distance $r = \sqrt{x^2+y^2}$, feels a pull of size $1/r^2$ pointed at the Sun, so its components are

:::formula Planet's acceleration (GM = 1)
$a_x = -\dfrac{x}{r^3}$, $a_y = -\dfrac{y}{r^3}$

The pull $1/r^2$ shared out along $x$ and $y$ in proportion to $x/r$ and $y/r$.
:::

We started a planet at $x = 1$, $y = 0$, moving straight up at speed 0.8, a little slower than the speed 1 that would keep it on a circle, and took steps of $\epsilon = 0.1$. The planet falls inward, swings fast past the Sun at its closest point (about 0.48 from it, at $t = 2.0$), and climbs back out to its start at $t \approx 4.0$. Plotted, the points lie on an **[[ellipse]]** with the Sun at one focus, and equal times sweep equal areas, as Kepler found from Tycho's records: Newton's law and arithmetic reproduce all of it.

```ng-figure
id: l09-orbit-steps
title: An orbit worked out in steps of 0.1
svg:
<svg viewBox="0 0 320 244" role="img" aria-label="Forty-one dots, one per time step, tracing a closed oval orbit round a Sun placed left of centre; the dots are far apart near the Sun and close together far from it; a dashed exact ellipse runs through them" fill="none" stroke="currentColor" stroke-width="1.2" font-size="11">
<ellipse cx="147.1" cy="110" rx="102.9" ry="96.0" stroke-width="1" stroke-dasharray="4 3"/>
<g class="uf" stroke="none"><circle cx="250.0" cy="110.0" r="2.2"/><circle cx="249.3" cy="98.8" r="2.2"/><circle cx="247.2" cy="87.7" r="2.2"/><circle cx="243.7" cy="76.9" r="2.2"/><circle cx="238.8" cy="66.3" r="2.2"/><circle cx="232.5" cy="56.3" r="2.2"/><circle cx="224.8" cy="46.9" r="2.2"/><circle cx="215.6" cy="38.2" r="2.2"/><circle cx="205.1" cy="30.5" r="2.2"/><circle cx="193.3" cy="24.0" r="2.2"/><circle cx="180.0" cy="18.8" r="2.2"/><circle cx="165.6" cy="15.3" r="2.2"/><circle cx="149.9" cy="13.7" r="2.2"/><circle cx="133.3" cy="14.4" r="2.2"/><circle cx="116.1" cy="18.0" r="2.2"/><circle cx="98.6" cy="24.7" r="2.2"/><circle cx="81.6" cy="35.1" r="2.2"/><circle cx="66.1" cy="49.5" r="2.2"/><circle cx="53.5" cy="67.8" r="2.2"/><circle cx="45.4" cy="89.5" r="2.2"/><circle cx="42.9" cy="113.0" r="2.2"/><circle cx="46.5" cy="136.2" r="2.2"/><circle cx="55.5" cy="157.2" r="2.2"/><circle cx="68.5" cy="174.8" r="2.2"/><circle cx="84.0" cy="188.4" r="2.2"/><circle cx="100.7" cy="198.2" r="2.2"/><circle cx="117.8" cy="204.5" r="2.2"/><circle cx="134.7" cy="207.8" r="2.2"/><circle cx="150.9" cy="208.5" r="2.2"/><circle cx="166.2" cy="207.0" r="2.2"/><circle cx="180.4" cy="203.5" r="2.2"/><circle cx="193.3" cy="198.5" r="2.2"/><circle cx="205.0" cy="192.1" r="2.2"/><circle cx="215.4" cy="184.6" r="2.2"/><circle cx="224.5" cy="176.1" r="2.2"/><circle cx="232.2" cy="166.9" r="2.2"/><circle cx="238.5" cy="157.0" r="2.2"/><circle cx="243.4" cy="146.6" r="2.2"/><circle cx="247.0" cy="135.8" r="2.2"/><circle cx="249.1" cy="124.7" r="2.2"/><circle cx="249.9" cy="113.6" r="2.2"/></g>
<circle cx="110" cy="110" r="7" fill="#E0B400" stroke="none"/>
<g fill="currentColor" stroke="none">
<text x="110" y="140" text-anchor="middle">Sun</text>
<text x="318" y="142" text-anchor="end">start, t = 0</text>
<text x="6" y="150">closest, t = 2.0</text>
<text x="6" y="226">one dot every 0.1 time units</text>
<text x="6" y="240">dashed: the exact ellipse</text>
</g>
</svg>
caption: Our own calculation with the half-step method ($GM = 1$, start at $x = 1$ with speed 0.8 upwards). The dots fall on the exact ellipse; they spread out where the planet moves fast.
part: 110, 110 | Sun | At one focus of the ellipse, not at its centre.
part: 250, 110 | Start, farthest point | Moving at 0.8, too slow for a circle, so the planet falls inward.
part: 43, 113 | Closest point | Reached at $t = 2.0$, about 0.48 from the Sun: fastest here.
part: 54, 68 | Dots far apart | Large steps in equal times: the planet is moving fast near the Sun.
```

```ng-draw
id: l09-draw-orbit
title: Draw the orbit and mark where it is fast
svg: ref: notes#l09-orbit-steps
time: 4
```

You can check the result without stepping. Energy (Lecture 4) per unit mass is $\tfrac12v^2 - 1/r = 0.32 - 1 = -0.68$, which for an ellipse means a semi-major axis $a = 1/(2\times0.68) = 0.735$; then the closest distance is $2a - 1 = 0.47$ and Kepler's third law gives the period $T = 2\pi a^{3/2} = 3.96$. The steps gave 0.48 and about 4.0. Arithmetic and theory agree.

:::skeleton Estimate: what a seat belt does in a crash
**Given:** a 70 kg passenger in a car at 50 km/h (13.9 m/s) that hits a wall. With a seat belt and the car's crumple zone, the body stops over about 0.5 m; without one, the head stops against the dashboard in about 2 cm.<br>
**To find:** the average force in each case.

$$a = \frac{v^2}{2d}$$

Belt:

$$a = \frac{13.9^2}{2\times0.5} \approx 190\ \text{m/s}^2 \approx 20g$$

Dashboard:

$$a = \frac{13.9^2}{2\times0.02} \approx 4800\ \text{m/s}^2$$

that is about $490g$.

$$\boxed{F_\text{belt} \approx 13\ \text{kN},\quad F_\text{dash} \approx 340\ \text{kN}}$$

The momentum lost is the same either way; the belt only makes it go away over a longer distance and time, cutting the force by 25 times.
:::

:::tip Where Feynman goes next
Lecture 10 turns the third law into conservation of momentum; Lecture 11 makes components into vectors; Lecture 12 looks at real forces such as friction; Lecture 21 solves the spring exactly; Lectures 15–16 bring in the growth of mass with speed.
:::

**In one breath:** with $GM = 1$ the planet's acceleration is $(-x/r^3, -y/r^3)$. Stepping it forward by hand gives a closed ellipse with the Sun at a focus, speeding up near the Sun, matching Kepler's laws and the energy check (closest 0.47, period 3.96).

## Explain it to a friend

Feynman's test of understanding: can you explain it simply to someone who has not studied it? Close the app and do this on paper first.

```ng-explain
id: l09-explain-to-a-friend
prompt: Explain to a friend in Class 9, in six lines, (a) why a fielder draws the hands back when catching a fast ball, and (b) how you could predict where a ball on a spring will be after three seconds using only multiplication and addition, step by small step.
lines: 6
answer: (a) Stopping the ball takes away a fixed amount of momentum; the force is that amount divided by the time it takes, so stretching the catch over a longer time makes the force on the hands smaller. (b) From where the ball is, the spring's pull tells you its acceleration. Use it to update the speed a little, use the speed to move the ball a little, then find the new pull, and repeat in tiny time steps up to three seconds.
```

**In one breath:** force is the rate of change of momentum; laws of force say what the force is; together they turn the present position and velocity into the whole future, and that future can be computed by small steps for a spring or a planet alike.
