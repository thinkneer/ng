# Lecture 10 · Conservation of Momentum

**Read the lecture:** [Feynman Lectures, Vol I, Lecture 10](https://www.feynmanlectures.caltech.edu/I_10.html), free on Caltech's site. Read it once straight through, then come back here to understand it, draw it and test yourself.

Lecture 9 gave us $F = dp/dt$ for one body. Real problems have many bodies pushing on each other: two carts, a gun and its bullet, a rocket and its exhaust, a billiard ball and the ball it hits. Newton's third law turns all of these into one simple statement: the total momentum of a group of bodies that nothing outside is pushing on never changes. This lecture shows where that law comes from, why it can even be argued from the way motion looks to different observers, how it differs from conservation of energy, and how it survives relativity.

:::tip You need from earlier
- Newton's third law: action and reaction (Class 9 Science, Force and Laws of Motion)
- Momentum $p = mv$ and $F = dp/dt$ (Lecture 9)
- Kinetic energy $\tfrac12mv^2$ and its conservation (Lecture 4; Class 11 Physics, Work, Energy and Power)
- Relative velocity: how speeds look from a moving car (Class 11 Physics, Motion in a Straight Line)
:::

## 10-1 · Newton's third law

Newton's second law tells us how one body responds to a force. The third law tells us something about forces themselves: they always come in pairs. If body 1 pushes on body 2 with a force $F_{21}$, then body 2 pushes back on body 1 with a force $F_{12}$ that is equal in size and opposite in direction. This is **[[Newton's third law|newtons-third-law]]**. The pair never acts on the same body, which is why the two forces do not simply cancel and leave everything still.

:::formula Newton's third law
$F_{12} = -F_{21}$

The two forces act on different bodies, along the line joining them.
:::

Easy example: two skaters on ice, 50 kg and 75 kg, push each other apart with a steady 150 N for 0.4 s. Each receives the same push for the same time, so each gains $150\times0.4 = 60$ kg m/s of momentum, in opposite directions. The lighter skater moves off at $60/50 = 1.2$ m/s, the heavier at $60/75 = 0.8$ m/s.

Now think of a whole group of bodies: a box of gas, a car, a galaxy. Every force between two members of the group, an **[[internal force]]**, comes with its partner. When we add up the rates of change of momentum of all the members, the internal forces cancel in pairs, and only the pushes from outside, the **[[external forces|external-force]]**, are left:

:::formula Total momentum and outside forces
$\dfrac{dP_\text{total}}{dt} = F_\text{external}$

Internal forces cancel in pairs; only outside pushes change the total.
:::

This has a lovely consequence. Define the **[[centre of mass]]** of the group as the mass-weighted average position, $X = (m_1x_1 + m_2x_2 + \ldots)/M$. Then $P_\text{total} = M\,dX/dt$, so the centre of mass moves exactly as a single body of mass $M$ would under the outside forces alone. A shell that bursts in mid-air scatters its pieces, but their centre of mass carries on along the same parabola until the first piece lands.

```ng-explain
id: l10-horse-and-cart
prompt: A horse pulls a cart. By the third law the cart pulls back on the horse just as hard. In three lines, explain why they move forward at all.
lines: 3
answer: The two equal and opposite forces act on different bodies, so they do not cancel for either one. The horse moves forward because the ground pushes it forward harder (through its hooves) than the cart pulls it back; the cart moves because the horse pulls it harder than friction holds it. For horse and cart together the pair is internal and cancels: only the ground's push moves the pair.
```

**In one breath:** forces come in equal and opposite pairs acting on different bodies. Inside any group the pairs cancel, so only outside forces change the total momentum, and the centre of mass moves as if all the mass were there and only outside forces acted.

## 10-2 · Conservation of momentum

Take a group with no outside force at all, an **[[isolated system]]**. Then $dP_\text{total}/dt = 0$: the total momentum never changes. This is **[[conservation of momentum]]**. Two bodies is enough to see it.

```ng-derive
id: l10-derive-conservation
title: From the third law to conservation of momentum
prompt: Two bodies interact only with each other. Starting from Newton's second and third laws, show that $p_1 + p_2$ stays constant.
time: 5
check: Second law for each: $dp_1/dt = F_{12}$ and $dp_2/dt = F_{21}$ | 1
check: Third law: $F_{12} = -F_{21}$ | 1
check: Add: $\dfrac{d}{dt}(p_1 + p_2) = F_{12} + F_{21} = 0$ | 1
check: So $p_1 + p_2$ is constant, whatever the forces are and however they change | 1
```

Notice what the argument does *not* need: we never had to know the force. A spring, an explosion, a magnet, a collision that crumples metal, all give the same rule. That is why conservation laws are so powerful: they answer questions about the before and after without the messy details in between.

The simplest test is two carts held together with a squeezed spring between them, then released. They start at rest, so the total momentum is zero and must stay zero: $m_1v_1 + m_2v_2 = 0$. The carts fly apart with speeds in the inverse ratio of their masses. Turn this round and it becomes a way to *measure* mass with no scales and no gravity: let an unknown body and a standard kilogram push apart, and compare their speeds. It works just as well on a space station.

```ng-figure
id: l10-recoil
title: Two carts pushed apart by a spring
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Top: a small cart of mass m and a large cart of mass 2m at rest with a squeezed spring between them. Bottom: the small cart moves left with an arrow twice as long as the large cart's arrow to the right" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M10,80 H310 M10,170 H310" stroke-width="1"/>
<rect x="100" y="52" width="40" height="24" class="u"/>
<circle cx="110" cy="77" r="3"/><circle cx="130" cy="77" r="3"/>
<path d="M140,64 l3,-6 l5,12 l5,-12 l5,12 l5,-12 l5,12 l5,-12 l5,12 l5,-12 l5,12 l2,-6" stroke="#E0B400" stroke-width="2"/>
<rect x="190" y="42" width="70" height="34" class="u"/>
<circle cx="205" cy="77" r="3"/><circle cx="245" cy="77" r="3"/>
<rect x="40" y="142" width="40" height="24" class="u"/>
<circle cx="50" cy="167" r="3"/><circle cx="70" cy="167" r="3"/>
<rect x="200" y="132" width="70" height="34" class="u"/>
<circle cx="215" cy="167" r="3"/><circle cx="255" cy="167" r="3"/>
<path d="M80,130 H30 M30,130 l8,-4 M30,130 l8,4" stroke="#E0B400" stroke-width="2"/>
<path d="M210,120 H235 M235,120 l-8,-4 M235,120 l-8,4" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none">
<text x="165" y="30" text-anchor="middle">spring, squeezed</text>
<text x="120" y="69" text-anchor="middle">m</text>
<text x="225" y="64" text-anchor="middle">2m</text>
<text x="10" y="100">Before: at rest, total momentum 0</text>
<text x="66" y="124" text-anchor="middle">2v</text>
<text x="244" y="116">v</text>
<text x="10" y="192">After: m(−2v) + 2m(v) = 0</text>
</g>
</svg>
caption: Our sketch: the spring pushes both carts equally for the same time, so they get equal and opposite momenta. The lighter cart goes twice as fast.
part: 165, 64 | Squeezed spring | Pushes both carts with equal and opposite forces (third law).
part: 245, 50 | Heavy cart before | At rest: the total momentum is zero and must stay zero.
part: 60, 154 | Light cart after | Mass $m$ moving at $2v$: momentum $-2mv$.
part: 235, 149 | Heavy cart after | Mass $2m$ moving at $v$: momentum $+2mv$. The two cancel.
```

```ng-draw
id: l10-draw-recoil
title: Draw the carts before and after
svg: ref: notes#l10-recoil
time: 3
```

A gun is the same picture with a very uneven pair. The bullet leaves forward and the gun **[[recoils|recoil]]** backward with the same momentum.

```ng-numerical
id: l10-rifle-recoil
title: Recoil of a rifle
question: A {{mb}} g bullet leaves a {{M}} kg rifle at {{vb}} m/s. How fast does the rifle recoil?
var: mb | 5 | 20 | 5
var: vb | 400 | 1000 | 100
var: M | 2 | 6 | 1
let: p = mb/1000*vb
answer: p/M
unit: m/s
dp: 2
tol: 1
step: Bullet's momentum $= {{mb}}\times10^{-3}\times{{vb}} = {{p:2}}$ kg m/s
step: Rifle's momentum is equal and opposite: $v = \dfrac{ {{p:2}} }{ {{M}} } =$ **{{p/M:2}} m/s**
```

A rocket is a gun that fires all the time. It throws out exhaust at speed $u$ relative to itself, at a rate $\mu$ kilograms per second. Each second it gives the exhaust a backward momentum $\mu u$, so it gains the same forward momentum each second: a steady push, the **[[thrust]]**. A rocket needs nothing to push against; it pushes against its own exhaust.

:::formula Rocket thrust
$F = \mu u$

$\mu$ = mass of exhaust thrown out per second (kg/s), $u$ = **[[exhaust velocity]]** relative to the rocket (m/s).
:::

```ng-numerical
id: l10-rocket-thrust
title: Thrust of a rocket engine
question: An engine burns {{mu}} kg of propellant each second and throws it out at {{u}} m/s. What is its thrust, in kilonewtons?
var: mu | 100 | 1000 | 50
var: u | 2000 | 4000 | 500
answer: mu*u/1000
unit: kN
dp: 0
tol: 1
step: $F = \mu u = {{mu}}\times{{u}}$ N
step: $F =$ **{{mu*u/1000:0}} kN**
```

```ng-mnemonic
id: l10-inside-the-box
title: Internal forces cannot move the total
trick: **You cannot lift yourself by your own bootstraps**
meaning: Pushes between parts of a system cancel in pairs; only something outside can change its total momentum. A rocket is no exception: the exhaust is part of the system.
prompt: Why can no internal force change a system's total momentum?
```

**In one breath:** with no outside force, total momentum stays fixed, whatever the forces inside are. Two bodies pushed apart from rest get equal and opposite momenta, which lets us compare masses by their recoil; guns recoil and rockets fly for the same reason, with thrust $\mu u$.

## 10-3 · Momentum is conserved!

Is momentum conservation something extra we must check by experiment, or can we see *why* it should hold? Feynman shows that a large part of it follows from two simple ideas: symmetry, and the principle that the laws of physics look the same to anyone moving at a steady velocity, **[[Galilean relativity]]**. (Each such observer uses their own **[[frame of reference]]**.)

```ng-steps
id: l10-frame-argument
title: Momentum from symmetry and a moving observer
step: **Symmetry.** Two identical blocks are pushed apart by a spring. Nothing tells left from right, so they must leave with equal and opposite speeds.
step: **Sticky collision, seen from a car.** Two identical blocks move towards each other at speed $v$ each and stick. By the same symmetry the joined pair cannot prefer either side: it ends at rest.
step: **The same event, seen from the ground.** The car was moving at $v$. From the ground, one block was at rest and the other came in at $2v$; the joined pair moves off at $v$.
step: **Read off the rule.** A mass $m$ at $2v$ turned into a mass $2m$ at $v$: $m(2v) = (2m)v$. The product mass × velocity was the same before and after.
step: **Build up.** Repeating such steps with blocks of 2, 3, … units, in different frames, gives conservation of $\sum mv$ for any masses that are whole multiples of one block.
```

```ng-figure
id: l10-two-frames
title: One sticky collision, two observers
svg:
<svg viewBox="0 0 320 220" role="img" aria-label="Top row, seen from a car: two equal blocks approach each other at speed v and end stuck together at rest. Bottom row, seen from the ground: one block at speed 2v hits a block at rest and the stuck pair moves on at v" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M10,75 H310 M10,175 H310" stroke-width="1"/>
<path d="M160,30 V190" stroke-width="1" stroke-dasharray="4 3"/>
<rect x="20" y="50" width="24" height="24" class="uf" fill-opacity="0.35"/>
<rect x="110" y="50" width="24" height="24" class="uf" fill-opacity="0.35"/>
<path d="M46,62 H70 M70,62 l-7,-4 M70,62 l-7,4"/>
<path d="M108,62 H84 M84,62 l7,-4 M84,62 l7,4"/>
<rect x="215" y="50" width="48" height="24" fill="#E0B400" fill-opacity="0.35" stroke="#E0B400"/>
<path d="M239,50 V74" stroke="#E0B400"/>
<rect x="20" y="150" width="24" height="24" class="uf" fill-opacity="0.35"/>
<rect x="110" y="150" width="24" height="24" class="uf" fill-opacity="0.35"/>
<path d="M46,162 H96 M96,162 l-7,-4 M96,162 l-7,4"/>
<rect x="200" y="150" width="48" height="24" fill="#E0B400" fill-opacity="0.35" stroke="#E0B400"/>
<path d="M224,150 V174" stroke="#E0B400"/>
<path d="M250,162 H275 M275,162 l-7,-4 M275,162 l-7,4"/>
<g fill="currentColor" stroke="none">
<text x="10" y="20">Seen from a car moving at v</text>
<text x="10" y="120">Seen from the ground</text>
<text x="58" y="48" text-anchor="middle">v</text>
<text x="96" y="48" text-anchor="middle">v</text>
<text x="239" y="92" text-anchor="middle">at rest</text>
<text x="71" y="146" text-anchor="middle">2v</text>
<text x="122" y="192" text-anchor="middle">at rest</text>
<text x="262" y="146" text-anchor="middle">v</text>
<text x="80" y="214" text-anchor="middle">before</text>
<text x="240" y="214" text-anchor="middle">after</text>
</g>
</svg>
caption: Our sketch of the argument: two equal blocks stick together. From the car the event is symmetric and the pair stops; from the ground the same event shows $m$ at $2v$ becoming $2m$ at $v$.
part: 122, 62 | Right block, car's view | Comes in at $v$ from the right: a mirror image of the left block.
part: 239, 62 | Pair, car's view | Symmetry leaves it nowhere to go: it stops.
part: 32, 162 | Moving block, ground's view | Speed $v + v = 2v$: the car's speed is added back.
part: 224, 162 | Pair, ground's view | Mass $2m$ at $v$: the same momentum $2mv$ as before.
```

```ng-fill
id: l10-frame-table
title: The same collision in two frames (equal masses m)
cols: Quantity | Car's view | Ground's view
row: Left block before | $+v$ | [[$+2v$]]
row: Right block before | $-v$ | [[$0$]]
row: Stuck pair after | [[$0$]] | $+v$
row: Total momentum before and after | [[$0$ and $0$]] | $2mv$ and $2mv$
```

The argument does not prove everything; it assumes, for instance, that the blocks really are identical and that sticking does not change mass. But it shows that conservation of momentum is not an accident. It is tied to the fact that no place and no steady velocity is special.

```ng-numerical
id: l10-sticky
title: A sticky collision
question: A {{m1}} kg trolley moving at {{u}} m/s runs into a {{m2}} kg trolley at rest, and they lock together. How fast do they move off?
var: m1 | 1 | 5 | 0.5
var: m2 | 1 | 5 | 0.5
var: u | 1 | 6 | 0.5
let: p = m1*u
answer: p/(m1+m2)
unit: m/s
dp: 2
tol: 1
step: Momentum before $= {{m1}}\times{{u}} = {{p:2}}$ kg m/s
step: After, the same momentum is shared by $ {{m1}} + {{m2}} $ kg: $v = \dfrac{ {{p:2}} }{ {{m1+m2}} } =$ **{{p/(m1+m2):2}} m/s**
```

**In one breath:** two equal blocks that stick from a symmetric approach must stop; seen from a moving frame the same event says $m$ at $2v$ becomes $2m$ at $v$. Symmetry plus the sameness of physics for steadily moving observers makes $\sum mv$ conserved.

## 10-4 · Momentum and energy

Momentum and kinetic energy are both about mass and speed, so it is easy to mix them up. They behave very differently in collisions. Momentum is conserved in *every* collision. Kinetic energy is conserved only in an **[[elastic collision]]**, where the bodies bounce off like hard steel balls. In an **[[inelastic collision]]** some kinetic energy turns into heat, sound and bent metal; in the extreme, sticky case it loses as much as momentum allows.

Take the sticky collision of 10-3: mass $m$ at $2v$ hits $m$ at rest. Kinetic energy before: $\tfrac12m(2v)^2 = 2mv^2$. After: $\tfrac12(2m)v^2 = mv^2$. Half has gone into heat, while the momentum is exactly the same. Energy is still conserved, of course (Lecture 4); it has only moved into the jiggling of atoms (Lecture 1).

```ng-compare
id: l10-elastic-vs-inelastic
title: Elastic and inelastic collisions
cols: Elastic | Inelastic
row: Momentum | conserved | conserved
row: Kinetic energy | conserved | partly turned into heat and sound
row: Bodies afterwards | separate, bounce apart | may stick together (perfectly inelastic)
row: Examples | steel balls, snooker balls, gas molecules | clay, crashing cars, a bullet in wood
row: Equal masses, one at rest | they swap velocities | they move off together at half speed
```

For an elastic head-on collision of $m_1$ at speed $u$ with $m_2$ at rest, conserving both momentum and kinetic energy fixes the outcome:

:::formula Elastic collision with a body at rest
$v_1 = \dfrac{m_1 - m_2}{m_1 + m_2}\,u$

$v_2 = \dfrac{2m_1}{m_1 + m_2}\,u$

Head-on, $m_2$ at rest. Equal masses: $v_1 = 0$, $v_2 = u$.
:::

A neat way to see it: in the centre-of-mass frame each body simply reverses its velocity. Equal masses swap motions completely, which is why in snooker a straight hit leaves the cue ball dead still. A heavy ball hitting a light one sends it off at nearly $2u$; a light ball hitting a heavy one bounces straight back.

```ng-graph
id: l10-elastic-outcomes
title: After an elastic collision: who goes where
x: mass ratio m₁/m₂ | 0 | 10
y: speed after ÷ u | -1 | 2
curve: hitting body v₁/u | (x-1)/(x+1)
curve: hit body v₂/u | 2*x/(x+1)
note: At $m_1 = m_2$ the hitting body stops and the other takes all of $u$. A very heavy body sends the light one off at almost $2u$; a very light one bounces back at almost $-u$.
```

```ng-numerical
id: l10-energy-lost
title: Kinetic energy lost when bodies stick
question: A {{m1}} kg car at {{u}} m/s hits a {{m2}} kg car at rest and they lock together. How much kinetic energy, in kJ, turns into heat and bent metal?
var: m1 | 800 | 2000 | 100
var: m2 | 800 | 2000 | 100
var: u | 10 | 25 | 1
let: v = m1*u/(m1+m2)
let: K0 = 0.5*m1*u^2
let: K1 = 0.5*(m1+m2)*v^2
answer: (K0-K1)/1000
unit: kJ
dp: 1
tol: 1
step: Common speed $v = \dfrac{ {{m1}}\times{{u}} }{ {{m1+m2}} } = {{v:2}}$ m/s
step: $K_\text{before} = {{K0/1000:1}}$ kJ, $K_\text{after} = {{K1/1000:1}}$ kJ
step: Lost: **{{(K0-K1)/1000:1}} kJ**, a fraction $m_2/(m_1+m_2)$ of the start
```

```ng-mnemonic
id: l10-always-sometimes
title: Which one is conserved?
trick: **Momentum always, kinetic energy only when it bounces**
meaning: Every collision keeps total momentum. Only elastic collisions also keep kinetic energy; sticky ones turn part of it into heat.
prompt: In which collisions is kinetic energy conserved, and in which is momentum?
```

**In one breath:** momentum is conserved in every collision, kinetic energy only in elastic ones. Sticky collisions turn the most kinetic energy into heat (half, for equal masses). In an elastic head-on hit on a body at rest, $v_1 = \frac{m_1-m_2}{m_1+m_2}u$ and $v_2 = \frac{2m_1}{m_1+m_2}u$: equal masses swap.

## 10-5 · Relativistic momentum

At speeds near light, $\sum mv$ with fixed masses is *not* conserved: a collision that balances in one frame fails to balance in another. The rescue is the mass that grows with speed from Lecture 9. With $m = m_0/\sqrt{1 - v^2/c^2}$, where $m_0$ is the **[[rest mass]]**, the **[[relativistic momentum]]** is conserved in every frame:

:::formula Relativistic momentum
$p = \dfrac{m_0 v}{\sqrt{1 - v^2/c^2}}$

Reduces to $m_0v$ at everyday speeds; grows without limit as $v \to c$.
:::

So a steady push keeps adding momentum at the same rate for ever, yet the speed only creeps closer to $c$. When $p = m_0c$ the speed is $0.71c$; when $p = 10\,m_0c$ it is still only $0.995c$.

```ng-numerical
id: l10-rel-momentum
title: Momentum of a fast particle
question: A particle moves at {{b}} of the speed of light. By what factor is its momentum larger than the everyday $m_0v$?
var: b | 0.1 | 0.99 | 0.01
answer: 1/sqrt(1-b^2)
unit: times
dp: 3
tol: 1
step: $\gamma = \dfrac{1}{\sqrt{1 - {{b}}^2}}$
step: $p = \gamma m_0 v$, so the factor is **{{1/sqrt(1-b^2):3}}**
```

Light, which has no rest mass at all, also carries momentum: a flash of energy $E$ carries $p = E/c$. Sunlight falling on a black surface pushes on it with a pressure $I/c$, where $I$ is the power per square metre; a mirror gets twice that, because the light bounces back. This **[[radiation pressure]]** is tiny, about $9\times10^{-6}$ Pa for a mirror in sunlight near the Earth, but in space nothing opposes it, and a large, very light **[[solar sail]]** can use it to sail without fuel.

There is one more subtlety. Two charges far apart act on each other through the electromagnetic field, and the field's news travels at the speed of light. When one charge moves suddenly, the other does not feel the change at once, so for a while the forces on the two are *not* equal and opposite: Newton's third law fails. Momentum conservation is saved by giving the field itself momentum, **[[field momentum]]**, which carries the missing amount across the gap. Conservation of momentum is deeper than the third law it was first derived from.

```ng-explain
id: l10-third-law-fails
prompt: In three lines, explain why Newton's third law can fail for two distant charges, and what keeps total momentum conserved anyway.
lines: 3
answer: Electric and magnetic influences take time to cross the gap, so when one charge moves the other still feels the old force for a while: the two forces are not equal and opposite at each moment. The field between them carries momentum, and counting it makes the total momentum of charges plus field constant.
```

:::skeleton Estimate: how far the Earth recoils when you jump
**Given:** a 60 kg person jumps straight up, leaving the ground at 3 m/s. Earth's mass $6.0\times10^{24}$ kg.<br>
**To find:** the Earth's recoil speed, and how far it moves while you are in the air.

Momentum is shared: you go up with $60\times3 = 180$ kg m/s, the Earth goes down with the same.

$$v_E = \frac{180}{6.0\times10^{24}} = 3\times10^{-23}\ \text{m/s}$$

Time in the air:

$$t = \frac{2\times3}{9.8} \approx 0.6\ \text{s}$$

$$\boxed{\text{Earth moves less than } 2\times10^{-23}\ \text{m}}$$

That is about a hundred-millionth of the width of a proton. Then gravity pulls you both back together and the centre of mass of you plus the Earth never moved at all.
:::

:::tip Where Feynman goes next
Lecture 11 makes momentum a vector and checks that the laws do not care which way the axes point; Lecture 16 derives relativistic momentum and energy properly; Lecture 18 brings angular momentum, the rotating cousin of this law; Lecture 52 links each conservation law to a symmetry.
:::

**In one breath:** at high speed the conserved momentum is $p = m_0v/\sqrt{1-v^2/c^2}$; light carries momentum $E/c$ and pushes on what it hits. When forces travel with a delay, the third law fails, but momentum is still conserved once the field's own momentum is counted.

## Explain it to a friend

Feynman's test of understanding: can you explain it simply to someone who has not studied it? Close the app and do this on paper first.

```ng-explain
id: l10-explain-to-a-friend
prompt: Explain to a friend in Class 9, in six lines, (a) why a rocket can speed up in empty space where there is nothing to push against, and (b) why, when a snooker ball hits an identical ball head-on, the first one stops dead.
lines: 6
answer: (a) The rocket throws exhaust backwards; the push between rocket and exhaust is equal and opposite, so the exhaust gains backward momentum and the rocket gains the same amount forwards. Total momentum stays the same, so nothing outside is needed. (b) In a bounce both momentum and kinetic energy are kept. With equal masses the only way to keep both is for the moving ball to hand over all its speed, so it stops and the other goes on at its speed.
```

**In one breath:** forces come in pairs, so a group's total momentum changes only through outside forces. Momentum is conserved in every collision, energy only in bouncy ones; the law follows from symmetry and moving frames, and survives relativity and fields.
