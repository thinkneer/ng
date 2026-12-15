# Ch 6 · How Forces Affect Motion

Book: NCERT *Exploration*, Grade 9, Chapter 6 ([ncert.nic.in](https://ncert.nic.in/textbook.php)). Keep the book open for its photographs and activities; every drawing here is our own.

A canoeist pushes water **backwards** with a paddle and the canoe goes **forwards**; push harder and it goes faster; add a passenger and the same push gives less speed. In Chapter 4 you learnt to *describe* motion with velocity and acceleration. This chapter asks what *causes* a change in motion, and answers with three short laws that Isaac Newton published in 1687. One question runs through the chapter: *what is the net force, and what does it do?* By the end you can explain the canoe in three lines.

:::tip You need from earlier
- **A force is a push or a pull; contact and non-contact forces; friction; weight measured with a spring balance** (Grade 8 *Curiosity*, Ch 5).
- **Velocity, acceleration and their units** (Class 9 Science, Ch 4).
- **The equations of motion, $v=u+at$, $s=ut+\tfrac12at^2$, $v^2=u^2+2as$** (Class 9 Science, Ch 4).
- **Stopping distance and why seat belts help** (Class 9 Science, Ch 4).
:::

## What a force is, and how we measure it

A [[force|force]] is a push or a pull on an object by another object. You met its effects earlier: a force can **start** a ball moving, **stop** it, **change its speed**, **change its direction** (a bat turns a cricket ball), and **change its shape** (fingers squeezing a lemon).

Push a door near its handle and it swings open; push equally hard on the hinge side and it barely moves; push the other way and it closes. So the effect depends on how big the force is **and** which way it acts. Force is a vector, like displacement and velocity. Its SI unit is the [[newton|newton]] (small n), symbol **N**.

How big is 1 N? Hold a 100 g packet of biscuits on your flat palm: your palm pushes up with about 1 N. A light touch is about a thousandth of a newton; laboratory instruments can now measure forces a billion billion times smaller still.

A [[spring balance|spring-balance]] measures force: the harder you pull its hook, the more the spring stretches, and the scale reads the force in newtons. Hang a bag from it and it reads the bag's [[weight|weight]], the pull of the Earth on the bag.

<aside class="side-note"><b>Side note:</b> Doctors measure hand strength with a <i>dynamometer</i>, a spring-balance-like gauge you squeeze as hard as you can. Grip strength is a quick, honest check of how healthy a person's muscles are, and it is tracked during recovery after an injury or a long illness.</aside>

```ng-fill
id: force-effects-check
title: Quick check: what did the force do?
cols: Event | What the force changed
row: A goalkeeper stops a penalty kick | [[speed (to zero)]]
row: A batter hooks a ball to square leg | [[direction]]
row: You press a ball of dough flat | [[shape]]
row: A push starts a stalled car rolling | [[speed (from zero)]]
```

**In one breath:** A force is a push or a pull that can change an object's speed, direction or shape; it has size and direction, and is measured in newtons (N) with a spring balance.

## Balanced and unbalanced forces

Usually more than one force acts on an object. A ball floating on water is pulled down by the Earth (its weight) and pushed up by the water (the [[buoyant force|buoyant-force]]). What matters for its motion is the single force that would have the same effect as all of them together: the [[net force|net-force]].

For forces along one line:
- **same direction:** add them; the net force points that way;
- **opposite directions:** subtract the smaller from the larger; the net force points along the larger one;
- **equal and opposite:** the net force is zero. Such forces are [[balanced forces|balanced-forces]].

In a tug of war with equal pulls the rope does not move; when one team pulls harder, the forces are [[unbalanced|unbalanced-forces]] and the rope moves towards that team.

```ng-figure
id: net-force-cases
title: Finding the net force on a block
svg:
<svg viewBox="0 0 340 232" role="img" aria-label="Three blocks. Top: 12 newtons and 5 newtons both to the right give 17 newtons to the right. Middle: 12 newtons right and 5 newtons left give 7 newtons right. Bottom: 8 newtons each way give zero" fill="none" stroke="currentColor" stroke-width="1.5">
<rect x="140" y="20" width="50" height="30"/>
<path d="M190,28 H262 M254,23 L262,28 L254,33" class="u" stroke-width="2"/>
<path d="M190,44 H222 M214,39 L222,44 L214,49" class="u" stroke-width="2"/>
<text x="268" y="32" font-size="11" fill="currentColor" stroke="none">12 N</text>
<text x="228" y="56" font-size="11" fill="currentColor" stroke="none">5 N</text>
<text x="40" y="76" font-size="11" fill="currentColor" stroke="none">(a) same way: net 17 N to the right</text>
<rect x="140" y="95" width="50" height="30"/>
<path d="M190,110 H262 M254,105 L262,110 L254,115" class="u" stroke-width="2"/>
<path d="M140,110 H108 M116,105 L108,110 L116,115" class="u" stroke-width="2"/>
<text x="268" y="114" font-size="11" fill="currentColor" stroke="none">12 N</text>
<text x="76" y="114" font-size="11" fill="currentColor" stroke="none">5 N</text>
<text x="40" y="150" font-size="11" fill="currentColor" stroke="none">(b) opposite: net 7 N to the right</text>
<rect x="140" y="170" width="50" height="30"/>
<path d="M190,185 H236 M228,180 L236,185 L228,190" class="u" stroke-width="2"/>
<path d="M140,185 H94 M102,180 L94,185 L102,190" class="u" stroke-width="2"/>
<text x="242" y="189" font-size="11" fill="currentColor" stroke="none">8 N</text>
<text x="64" y="189" font-size="11" fill="currentColor" stroke="none">8 N</text>
<text x="40" y="224" font-size="11" fill="currentColor" stroke="none">(c) equal, opposite: net 0, balanced</text>
</svg>
caption: Along one line, add forces that point the same way and subtract forces that point opposite ways.
part: 165, 35 | Same direction | 12 N + 5 N = 17 N, to the right.
part: 165, 110 | Opposite directions | 12 N − 5 N = 7 N, along the larger force.
part: 165, 185 | Balanced forces | 8 N − 8 N = 0: no change in motion.
```

Two people pushing a stalled car from behind add their forces. Forces at an angle, and equal forces at the two ends of a handlebar that make it **turn**, come in higher classes.

```ng-numerical
id: tug-of-war-net
title: Quick check: who wins the tug of war?
question: Team A has {{a}} students, each pulling with {{p1}} N. Team B has {{b}} students, each pulling the other way with {{p2}} N. What is the net force on the rope?
var: a | 5 | 8 | 1
var: p1 | 300 | 400 | 50
var: b | 3 | 4 | 1
var: p2 | 250 | 300 | 50
answer: a*p1 - b*p2
unit: N (towards Team A)
dp: 0
step: Team A: ${{a}}\times{{p1}}={{a*p1}}$ N; Team B: ${{b}}\times{{p2}}={{b*p2}}$ N
step: Net force $={{a*p1}}-{{b*p2}}=$ **{{a*p1-b*p2}} N**, towards Team A
```

**In one breath:** Only the net force decides the motion: add forces in the same direction, subtract opposite ones. Equal and opposite forces on one object are balanced and leave its motion unchanged.

## Friction: the force that is always there

Push a heavy box on the floor gently and it does not move. Your push is matched by [[friction|friction]] between the box and the floor, acting **opposite** to the way the box would slide. Push harder than the largest friction the surfaces can give and a net force starts the box moving.

Two more forces act on the box. Its weight pulls it down, and the floor pushes it up with the [[normal force|normal-force]] (normal means at right angles to the surface). These two balance, so the box neither sinks into the floor nor rises.

```ng-figure
id: forces-on-box
title: Forces on a box being pushed
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="A box on a floor with four forces: an applied push to the right, friction to the left along the bottom, weight downward and the normal force upward" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M10,150 H310"/>
<path d="M20,150 l-8,8 M50,150 l-8,8 M80,150 l-8,8 M240,150 l-8,8 M270,150 l-8,8 M300,150 l-8,8"/>
<rect x="120" y="90" width="80" height="60"/>
<path d="M30,120 H116 M108,115 L116,120 L108,125" class="u" stroke-width="2"/>
<text x="22" y="98" font-size="11" fill="currentColor" stroke="none">applied force</text>
<path d="M156,162 H76 M84,157 L76,162 L84,167" stroke="#E0B400" stroke-width="2.5"/>
<text x="16" y="188" font-size="11" fill="currentColor" stroke="none">friction</text>
<path d="M160,120 V188 M155,180 L160,188 L165,180" class="u" stroke-width="2"/>
<text x="168" y="194" font-size="11" fill="currentColor" stroke="none">weight</text>
<path d="M160,90 V30 M155,38 L160,30 L165,38" class="u" stroke-width="2"/>
<text x="168" y="30" font-size="11" fill="currentColor" stroke="none">normal force</text>
<path d="M222,74 H286 M278,69 L286,74 L278,79" stroke-dasharray="4 3"/>
<text x="226" y="64" font-size="11" fill="currentColor" stroke="none">motion</text>
</svg>
caption: Weight and normal force balance; the push and friction decide whether the box speeds up, keeps going or slows down.
part: 72, 120 | Applied force | Your push, in the direction you want the box to move.
part: 96, 162 | Friction | Acts along the surfaces in contact, against the sliding.
part: 160, 140 | Weight | The Earth's pull, straight down.
part: 160, 60 | Normal force | The floor's push, at right angles to it; balances the weight here.
```

```ng-draw
id: draw-forces-on-box
title: Draw the four forces on a pushed box
svg: ref: notes#forces-on-box
time: 3
```

Stop pushing a moving box, or stop pedalling a bicycle, and it slows down and stops. Friction, acting against the motion, did that. So you must keep pushing a moving object **only to cancel friction**, not to keep it moving. The book's coin activity shows this: a stack of coins flicked by a stretched rubber band travels farther on smooth marble than on rough cement, because friction there is smaller. Air pushes back too ([[air resistance|air-resistance]]), but at walking speeds it is usually tiny.

```ng-explain
id: friction-vanishes
prompt: In three lines, describe one thing that would become impossible and one that would never stop if friction vanished.
lines: 3
```

**In one breath:** Friction acts along surfaces in contact, against sliding; an object starts moving only when the push beats the largest friction. A moving object slows down because of friction, not because it "runs out" of force.

## Galileo's ramps and inertia

For about two thousand years people believed, with Aristotle, that a moving object needs a force to keep it moving. Everyday life seems to agree: stop pushing and things stop. Galileo saw that friction was hiding the truth, and he removed it in his head with a [[thought experiment|thought-experiment]], an experiment imagined when it cannot be done for real.

```ng-steps
id: galileo-ramps
title: Galileo's thought experiment
svg:
<svg viewBox="0 0 340 160" role="img" aria-label="A ball rolls down a left ramp. With a steep right ramp it rises to the same height; with a gentle right ramp it goes farther to reach that height; with a flat floor it never reaches the height and rolls on" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M20,30 L120,120"/>
<circle cx="24" cy="22" r="6" fill="currentColor"/>
<path d="M14,30 H330" stroke-dasharray="4 4"/>
<text x="230" y="22" font-size="10" fill="currentColor" stroke="none">starting height</text>
<g data-step="1"><path d="M120,120 L170,30"/><circle cx="170" cy="22" r="6" stroke="#E0B400" stroke-width="2"/><text x="92" y="140" font-size="10" fill="currentColor" stroke="none">steep: back to the same height</text></g>
<g data-step="2"><path d="M120,120 L300,30" class="u"/><circle cx="300" cy="22" r="6" stroke="#E0B400" stroke-width="2"/><text x="190" y="104" font-size="10" fill="currentColor" stroke="none">gentle: farther</text></g>
<g data-step="3"><path d="M120,120 H335" class="u" stroke-width="2"/><path class="flow u" d="M200,112 H330"/><text x="140" y="156" font-size="10" fill="currentColor" stroke="none">flat: never gets there, rolls on</text></g>
</svg>
step: **Steep second ramp.** On very smooth ramps a ball released from a height rolls down and up the other side to almost the **same height**.
step: **Gentler second ramp.** It still tries to reach that height, so it rolls **farther** along the slope.
step: **Flat floor.** It can never reach the starting height, so with no friction it would **roll on for ever** at the same speed. No force is needed to keep it moving.
```

The tendency of an object to keep doing what it is doing, at rest or moving steadily in a straight line, is called [[inertia|inertia]]. A heavier object has more inertia: a loaded handcart is harder to start **and** harder to stop than an empty one. The measure of an object's inertia is its [[mass|mass]], in kg.

You feel inertia every day. When a bus brakes suddenly your feet stop with the floor but your body keeps going, so you lurch forward; when it starts, you fall back. Beat a hanging carpet and the carpet moves while the dust stays behind and falls out. A seat belt is there because your body keeps moving at the car's old speed when the car stops; the neck injury called whiplash happens when the head lags behind the body in a jolt.

```ng-mnemonic
id: inertia-lazy
title: What inertia means
trick: **Inertia is the lazy ox: it won't start, and once going it won't stop**
meaning: An object at rest stays at rest; a moving object keeps moving; a bigger ox (more mass) is lazier still.
prompt: Which property makes a loaded cart hard both to start and to stop?
```

```ng-fill
id: inertia-check
title: Quick check: spot the inertia
cols: What happens | Why
row: Passengers lurch forward when a bus brakes | [[body keeps moving]]
row: Dust falls out of a beaten carpet | [[dust stays at rest]]
row: A flicked card flies off a glass; the coin on it drops in | [[coin stays at rest]]
```

**In one breath:** Galileo's ramps show that, without friction, a moving object would keep moving with no force at all. That tendency to keep its state of rest or steady motion is inertia, and mass measures it.

## Newton's first law of motion

Newton turned Galileo's idea into the first of his three laws:

:::formula Newton's first law
An object at rest stays at rest, and a moving object keeps moving with **constant velocity**, unless a **net force** acts on it.

Net force zero ⇔ acceleration zero. Constant velocity means the same speed **and** the same direction.
:::

So "no net force" allows only two things: staying at rest, or moving in a straight line at a steady speed. It never allows speeding up, slowing down or turning. A box pushed with a force exactly equal to friction keeps sliding at a steady velocity; the forces are balanced, not absent.

<figure class="fig" id="no-net-force-graphs">
<svg viewBox="0 0 340 140" role="img" aria-label="Three small graphs. Position-time for an object at rest: a flat line. Position-time for steady motion: a straight sloping line. Velocity-time: a flat line at zero for rest and a flat line above zero for steady motion" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M20,100 V20 M20,100 H105"/>
<path d="M20,65 H100" class="u" stroke-width="2"/>
<text x="20" y="14" font-size="10" fill="currentColor" stroke="none">position</text>
<text x="80" y="114" font-size="10" fill="currentColor" stroke="none">time</text>
<text x="22" y="132" font-size="10" fill="currentColor" stroke="none">(a) at rest</text>
<path d="M130,100 V20 M130,100 H215"/>
<path d="M130,95 L210,30" class="u" stroke-width="2"/>
<text x="130" y="14" font-size="10" fill="currentColor" stroke="none">position</text>
<text x="190" y="114" font-size="10" fill="currentColor" stroke="none">time</text>
<text x="132" y="132" font-size="10" fill="currentColor" stroke="none">(b) steady motion</text>
<path d="M240,100 V20 M240,100 H325"/>
<path d="M240,55 H320" stroke="#E0B400" stroke-width="2.5"/>
<path d="M240,99 H320" class="u" stroke-width="2"/>
<text x="240" y="14" font-size="10" fill="currentColor" stroke="none">velocity</text>
<text x="300" y="114" font-size="10" fill="currentColor" stroke="none">time</text>
<text x="242" y="132" font-size="10" fill="currentColor" stroke="none">(c) moving · at rest</text>
</svg>
<figcaption>No net force: position-time is flat (a) or a straight sloping line (b); velocity-time is always a flat line (c).</figcaption>
</figure>

You can see this on any straight road: a car cruising at a steady 60 km h⁻¹ has its engine's forward push exactly balanced by friction and air resistance. A raindrop falls through the air at a steady speed near the ground for the same reason: air resistance has grown to equal its weight.

```ng-video
id: video-first-law
title: Newton's first law | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=rjkQcfw5fkM
channel: Khan Academy
note: After watching, write the first law in your own words on paper, then draw a puck sliding on ice and mark every force on it (there is no forward force).
```

```ng-fill
id: first-law-check
title: Quick check: no net force acts. Possible or not?
cols: Situation | Possible?
row: A ball at rest stays at rest | [[yes]]
row: A puck slides on ice at steady velocity | [[yes]]
row: A cyclist speeds up steadily | [[no]]
row: A car goes round a bend at steady speed | [[no]]
```

**In one breath:** Newton's first law: with no net force, an object stays at rest or keeps moving at constant velocity. Zero net force means zero acceleration, whether or not the object is moving.

## Newton's second law: F = ma

If a net force does act, what does it do? Everyday experience gives two guesses, each a [[hypothesis|hypothesis]] to test: for the same object, **a bigger force gives a bigger acceleration**; for the same force, **a bigger mass gives a smaller acceleration**.

The book tests both with a cart on a table, pulled by a thread that runs over a pipe (as a pulley) to a hanging cup of coins:

<figure class="fig" id="cart-pulley">
<svg viewBox="0 0 330 170" role="img" aria-label="A cart on a table pulled by a thread over a pulley at the table's edge; a cup of coins hangs from the thread" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M10,90 H268 M268,90 V165"/>
<path d="M40,30 V88" stroke-dasharray="4 3"/>
<text x="16" y="24" font-size="10" fill="currentColor" stroke="none">start line</text>
<rect x="50" y="58" width="70" height="24" rx="3"/>
<circle cx="64" cy="85" r="5"/><circle cx="106" cy="85" r="5"/>
<text x="64" y="50" font-size="11" fill="currentColor" stroke="none">cart</text>
<path d="M120,70 H272" class="u"/>
<circle cx="272" cy="80" r="10"/>
<path d="M282,80 V122" class="u"/>
<path d="M268,122 H296 L292,146 H272 Z"/>
<text x="150" y="62" font-size="10" fill="currentColor" stroke="none">thread</text>
<text x="230" y="44" font-size="10" fill="currentColor" stroke="none">pulley (pipe)</text>
<text x="200" y="150" font-size="10" fill="currentColor" stroke="none">cup + coins</text>
<path d="M135,108 H200 M192,103 L200,108 L192,113" stroke="#E0B400" stroke-width="2.5"/>
<text x="130" y="126" font-size="10" fill="currentColor" stroke="none">steady pull on the cart</text>
</svg>
<figcaption>The weight of the cup pulls the cart with a steady force. Time the run over the same distance from rest.</figcaption>
</figure>

The cart starts from rest and covers the same distance $s$ each time, so from $s=\tfrac12aT^2$:

$$\dfrac{a_1}{a_2}=\dfrac{T_2^{\,2}}{T_1^{\,2}}$$

Double the cup's mass (double the pull) and the time falls; the acceleration rises, nearly doubling. Keep the cup and double the cart's mass instead, and the acceleration roughly halves. "Nearly" because friction at the wheels takes a share of the pull.

```ng-derive
id: derive-cart-ratio
title: Show that a₁/a₂ = T₂²/T₁² for the cart
prompt: A cart starts from rest and covers the same distance $s$ in time $T_1$ with one pull and $T_2$ with another. Show that the accelerations are in the ratio $a_1:a_2=T_2^{\,2}:T_1^{\,2}$.
time: 4
check: $u=0$, so $s=\tfrac12a_1T_1^{\,2}$ and $s=\tfrac12a_2T_2^{\,2}$ | 1
check: Same $s$: $\tfrac12a_1T_1^{\,2}=\tfrac12a_2T_2^{\,2}$ | 1
check: Rearranged: $\dfrac{a_1}{a_2}=\dfrac{T_2^{\,2}}{T_1^{\,2}}$, boxed | 1
```

Both results together give Newton's second law: the acceleration is in the direction of the net force, [[directly proportional|directly-proportional]] to the net force and [[inversely proportional|inversely-proportional]] to the mass.

:::formula Newton's second law
$$a=\dfrac{F}{m}$$
$$F=ma$$

$F$ = **net** force (N), $m$ = mass (kg), $a$ = acceleration (m s⁻²), in the direction of $F$. **1 N** is the force that gives 1 kg an acceleration of 1 m s⁻².
:::

```ng-graph
id: push-cart-live
title: Push a cart: drag its mass and the floor's friction
x: applied force F (N) | 0 | 50
y: acceleration (m s⁻²) | 0 | 10
curve: no friction | x/m
curve: with friction | max(0, x - f)/m
slider: m | mass of the cart $m$ (kg) | 2 | 10 | 1 | 4
slider: f | largest friction $f$ (N) | 0 | 20 | 1 | 8
preset: light cart, smooth floor | m=2, f=2
preset: heavy cart, smooth floor | m=8, f=2
preset: light cart, rough floor | m=2, f=15
note: With no friction the line starts at O with slope $1/m$: double the mass and it is half as steep. With friction nothing moves until $F$ passes $f$; after that the net force $F-f$ gives $a=(F-f)/m$.
```

The fuller form of the law uses [[momentum|momentum]], mass × velocity: the net force equals the rate at which momentum changes. That form works even when the mass changes, as in a rocket burning fuel; you will use it in higher classes.

```ng-video
id: video-newtons-laws
title: Newton's Laws: Crash Course Physics #5
youtube: https://www.youtube.com/watch?v=kKKM8Y-u7ds
channel: CrashCourse
audience: admin
note: Uses free-body diagrams and vectors beyond Class 9. On paper, draw a free-body diagram of a box being pushed across a rough floor and write F = ma for it.
```

```ng-numerical
id: scooter-f-ma
title: Quick check: force on a scooter
question: A scooter and its rider together have a mass of {{m}} kg. The net forward force on them is {{F}} N. What is their acceleration?
var: m | 100 | 150 | 10
var: F | 200 | 600 | 50
answer: F/m
unit: m s⁻²
dp: 2
step: $a=\dfrac{F}{m}=\dfrac{ {{F}} }{ {{m}} }$
step: $a=$ **{{F/m:2}} m s⁻²**, in the direction of the net force
```

**In one breath:** Newton's second law: a net force gives an acceleration in its own direction, a = F/m, so F = ma. Double the net force, double the acceleration; double the mass, half the acceleration.

## Weight: the force of gravity, F = mg

A falling object speeds up by about 9.8 m s⁻¹ every second whatever its mass (Chapter 4). Put this acceleration, $g$, into $F=ma$ and you get the Earth's pull on a mass $m$, its weight:

:::formula Weight
$$W=mg$$

$g\approx9.8\ \text{m s}^{-2}$ near the Earth (use 10 for quick estimates). Weight is a force, in N, pointing down; mass is in kg.
:::

A 50 kg student weighs about 50 × 9.8 = 490 N. Holding still a barbell of total mass 50 kg (a 20 kg bar with 15 kg on each side), a lifter must push up with 490 N; the two forces on the barbell are then balanced. Mass and weight are different quantities, though everyday speech mixes them up:

```ng-compare
id: mass-vs-weight
title: Mass vs weight
cols: Mass | Weight
row: What it is | amount of matter; measure of inertia | the Earth's pull on it
row: Unit | kg | N
row: On the Moon | same | about one-sixth
```

On the Moon $g$ is about 1.6 m s⁻², so a 50 kg astronaut weighs about 80 N there, yet she is just as hard to start or stop: her mass, and so her inertia, has not changed.

```ng-numerical
id: weight-moon
title: Quick check: your weight on the Moon
question: An astronaut has a mass of {{m}} kg. What is her weight on the Moon, where g = 1.6 m s⁻²? (Her weight on Earth, with g = 9.8 m s⁻², is shown in the steps.)
var: m | 45 | 90 | 5
answer: m*1.6
unit: N
dp: 0
step: On Earth: $W=mg={{m}}\times9.8={{m*9.8:0}}$ N
step: On the Moon: $W={{m}}\times1.6=$ **{{m*1.6:0}} N**; her mass stays {{m}} kg
```

**In one breath:** Weight is the Earth's pull, W = mg, in newtons; mass is the amount of matter and the measure of inertia, in kilograms. Mass is the same everywhere; weight changes with g.

## Solving problems with F = ma

Two habits make every problem easy: find the **net** force first, and join $F=ma$ with the equations of motion from Chapter 4.

:::skeleton Worked example: pushing a crate against friction
**Given:** crate 40 kg at rest; largest friction 120 N; pushes of 120 N and then 140 N
**To find:** what happens in each case, and the distance in 4 s for the 140 N push
**120 N push:** push = friction, net force 0, so the crate stays at rest · 1 mark
**140 N push:** net force $=140-120=20$ N, $a=\dfrac{20}{40}=0.5\ \text{m s}^{-2}$ · 1 mark
**Distance:** $s=0+\tfrac12\times0.5\times4^2$ · 1 mark
**Answer:** $\boxed{s=4\ \text{m}}$ · 1 mark
:::

:::skeleton Worked example: force from a velocity-time graph
**Given:** auto-rickshaw with load, 400 kg; 0 → 12 m s⁻¹ in 6 s; steady for 6 s; 12 m s⁻¹ → 0 in 4 s
**To find:** net force in each part
**Speeding up:** $a=\dfrac{12-0}{6}=2\ \text{m s}^{-2}$, $F=400\times2=800$ N forward · 1 mark
**Steady:** $a=0$, so net force $=0$ · 1 mark
**Braking:** $a=\dfrac{0-12}{4}=-3\ \text{m s}^{-2}$, $F=400\times(-3)$ · 1 mark
**Answer:** $\boxed{800\ \text{N},\ 0,\ -1200\ \text{N}}$ (minus: backwards) · 1 mark
:::

:::tip Net force, not applied force
In $F=ma$, $F$ is what is left after friction and every other force are taken into account. Using the applied force alone is the most common slip.
:::

```ng-numerical
id: bullet-in-block
title: Quick check: stopping a bullet
question: A {{m}} g bullet hits a wooden block at {{v}} m s⁻¹ and stops after going {{d}} cm into it. Assuming a constant deceleration, find the stopping force.
var: m | 10 | 30 | 5
var: v | 100 | 300 | 50
var: d | 5 | 20 | 5
let: a = v^2/(2*d/100)
answer: (m/1000)*a
unit: N
dp: 0
step: $v^2=u^2+2as$ with $v=0$: $a=\dfrac{u^2}{2s}=\dfrac{ {{v}}^2 }{2\times{{d/100}} }={{a:0}}\ \text{m s}^{-2}$
step: $F=ma={{m/1000}}\times{{a:0}}=$ **{{(m/1000)*a:0}} N**
```

**In one breath:** Find the net force first, then use F = ma and the equations of motion together. A flat stretch of a velocity-time graph means zero net force; a sloping one means a net force of mass × slope.

## Softer stops: catching, airbags and coconuts

Put $a=\dfrac{v-u}{t}$ into $F=ma$:

:::formula Force to change velocity
$$F=\dfrac{m(v-u)}{t}$$

The same change of velocity needs a **smaller force** if it is spread over a **longer time**.
:::

A fielder catching a 0.16 kg ball at 30 m s⁻¹ with stiff hands stops it in about 0.01 s: the force is 0.16 × 30 ÷ 0.01 = **480 N**, and it stings. Pulling the hands back stretches the stop to about 0.1 s and the force falls to **48 N**. The same idea is behind a high-jump mat or sand pit, bubble wrap and straw around glassware, and the airbag that inflates in front of a driver in a crash, especially with a seat belt.

```ng-graph
id: catch-force-live
title: Stop it slowly: force against stopping time
x: stopping time (s) | 0.01 | 0.3
y: force (N) | 0 | 600
curve: force | m*v/x
slider: m | mass $m$ (kg) | 0.05 | 0.5 | 0.01 | 0.16
slider: v | speed $v$ (m s⁻¹) | 5 | 40 | 1 | 30
preset: cricket ball, fast | m=0.16, v=30
preset: tennis ball | m=0.06, v=25
preset: football | m=0.43, v=20
note: Halve the stopping time and the force doubles. Below about 0.05 s the curve shoots up: that is what stiff hands, a hard floor or a dashboard do.
```

The opposite is useful too. Bring a coconut down hard on a stone and it stops in about two thousandths of a second; a 1.2 kg coconut at 8 m s⁻¹ then feels about 4800 N, and the shell cracks. Your body uses the soft-stop rule: you bend your knees when you land from a jump, which turns a stop over a centimetre into a stop over many centimetres, and the force on your bones falls many times.

<aside class="side-note"><b>Side note:</b> A helmet works the same way. Its foam lining crushes during a crash, so the head stops over a few centimetres instead of a few millimetres, and the force on the skull and brain falls.</aside>

```ng-explain
id: why-bubble-wrap
prompt: In three lines, explain with F = m(v − u)/t why glass bottles are packed in bubble wrap or straw.
lines: 3
```

**In one breath:** The force needed to stop something is m(v − u)/t, so stretching the stopping time lowers the force. Pulled-back hands, mats, airbags, helmets and bent knees all work this way.

## Newton's third law: forces come in pairs

Sit on a chair with wheels and push a heavy table away: **you** roll backwards. Pull it towards you: you roll towards it. Whenever you push on something, it pushes back on you. Hook two spring balances together and pull: both read the **same**, every time.

:::formula Newton's third law
When object A exerts a force on object B, B exerts an **equal and opposite** force on A, at the same instant.

The two forces act on **different objects**, so they never cancel each other.
:::

This is how you walk. Your foot pushes the ground **backwards**; the ground pushes your foot **forwards**, through friction, and you move. On a wet polished floor or ice the friction is small, your foot slips back and you fall. Grooves on shoe soles and treads on tyres increase friction for exactly this reason. Someone climbing a coconut tree presses on the trunk; friction from the trunk pushes them up, which is why a smooth trunk is harder to climb.

```ng-figure
id: walking-forces
title: How walking works
svg:
<svg viewBox="0 0 320 196" role="img" aria-label="A shoe on the ground. The foot pushes the ground backwards; the ground pushes the foot forwards through friction" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M10,140 H310"/>
<path d="M30,140 l-8,8 M60,140 l-8,8 M250,140 l-8,8 M280,140 l-8,8 M310,140 l-8,8"/>
<path d="M150,108 L160,20"/>
<path d="M110,140 L110,122 Q114,106 140,108 L196,118 Q212,124 210,140 Z" fill="currentColor" fill-opacity="0.12"/>
<path d="M118,140 l4,-5 l4,5 l4,-5 l4,5 l4,-5 l4,5 l4,-5 l4,5 l4,-5 l4,5 l4,-5 l4,5 l4,-5 l4,5 l4,-5 l4,5 l4,-5 l4,5 l4,-5 l4,5"/>
<path d="M180,154 H90 M98,149 L90,154 L98,159" class="u" stroke-width="2"/>
<text x="20" y="186" font-size="11" fill="currentColor" stroke="none">foot pushes the ground back</text>
<path d="M160,98 H260 M252,93 L260,98 L252,103" stroke="#E0B400" stroke-width="2.5"/>
<text x="146" y="76" font-size="11" fill="currentColor" stroke="none">ground pushes foot forward</text>
<text x="232" y="132" font-size="10" fill="currentColor" stroke="none">grooves grip</text>
</svg>
caption: An action-reaction pair: equal in size, opposite in direction, acting on two different objects (the ground and the foot).
part: 108, 154 | Push on the ground | The foot pushes the ground backwards (force on the ground).
part: 210, 98 | Push on the foot | Friction from the ground pushes the foot forward (force on you).
part: 192, 136 | Grooves on the sole | Raise friction so the foot does not slip back.
```

```ng-draw
id: draw-walking-forces
title: Draw the two forces when you walk, and say which object each acts on
svg: ref: notes#walking-forces
time: 3
```

Now the canoe from the start: the paddle pushes water backwards, the water pushes the paddle (and canoe) forwards. These two forces are on different objects, the water and the paddle, so they do not cancel; the forward one accelerates the canoe. Push harder and the forward push is larger; add a passenger and the mass is larger, so $a=F/m$ is smaller.

```ng-compare
id: balanced-vs-pair
title: Balanced forces vs a third-law pair
cols: Balanced forces | Third-law pair
row: Act on | the same object | two different objects
row: Cancel? | yes, net force 0 | never
row: Example | book's weight, table's push | foot on ground, ground on foot
```

```ng-mnemonic
id: twins-in-two-houses
title: The third-law pair
trick: **Twins in two houses**
meaning: Born together (same instant), same size, facing opposite ways, but they live in **different houses** (different objects), so they never cancel.
prompt: Why do the two forces of a third-law pair never cancel?
```

```ng-video
id: video-third-law
title: Newton's third law | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=J8mLQQZeIH8
channel: Khan Academy
note: Pause after each example and name the two objects in the pair. Then, on paper, list three third-law pairs from your own day (walking, swimming, a ball hitting a bat).
```

```ng-fill
id: pair-check
title: Quick check: name the partner force
cols: Force | Its third-law partner
row: Paddle pushes water back | [[water pushes paddle forward]]
row: Earth pulls a mango down | [[mango pulls Earth up]]
row: Your hand pushes a wall | [[wall pushes your hand]]
```

**In one breath:** Newton's third law: forces come in equal and opposite pairs acting on two different objects, so they never cancel. Walking, climbing, rowing and swimming all work by pushing something backwards so that it pushes us forwards.

## Rockets, recoil and the falling mango

Blow up a balloon, tape a straw to it, thread a string through the straw, and let the neck go. The stretched rubber squeezes air out backwards; the air pushes the balloon forwards along the string.

<figure class="fig" id="balloon-rocket">
<svg viewBox="0 0 330 120" role="img" aria-label="A balloon taped to a straw on a taut string. Air rushes out of the neck to the left; the balloon moves to the right" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M10,30 H320"/>
<rect x="150" y="26" width="60" height="8"/>
<text x="166" y="20" font-size="10" fill="currentColor" stroke="none">straw</text>
<ellipse cx="185" cy="70" rx="48" ry="28"/>
<path d="M137,70 L126,62 V78 Z"/>
<path d="M120,64 H56 M64,59 L56,64 L64,69 M120,76 H70 M78,71 L70,76 L78,81" class="u"/>
<text x="40" y="100" font-size="10" fill="currentColor" stroke="none">air pushed out backwards</text>
<path d="M240,70 H306 M298,65 L306,70 L298,75" stroke="#E0B400" stroke-width="2.5"/>
<text x="232" y="100" font-size="10" fill="currentColor" stroke="none">air pushes balloon on</text>
</svg>
<figcaption>A balloon rocket: the balloon pushes the air out; the air pushes the balloon the other way.</figcaption>
</figure>

A rocket does the same with hot gas. Its engines force gas down at great speed, and the gas pushes the rocket up with a force called [[thrust|thrust]]. Lift-off happens when the thrust is larger than the rocket's weight, so the net force is upward. In space, firing the engine **forwards** slows a craft down: that is how the Vikram lander of Chandrayaan-3 braked before its soft landing near the Moon's south pole.

<aside class="discovery"><span class="discovery__kicker">Discovery · Mysore, 1780s–1790s</span><b class="discovery__title">Iron rockets of Mysore</b><p>The armies of Hyder Ali and Tipu Sultan fired rockets whose gunpowder was packed in iron tubes rather than bamboo or paper, so they could take more pressure and fly much farther. British officers studied captured ones, and William Congreve's rockets of the early 1800s were developed from them.</p><p class="discovery__why"><b>Why it matters here:</b> Every rocket, from those to Chandrayaan-3, moves by pushing gas one way so that the gas pushes it the other.</p></aside>

<aside class="discovery"><span class="discovery__kicker">Discovery · The Moon's south polar region, 23 August 2023</span><b class="discovery__title">Vikram lands by pushing forwards</b><p>Chandrayaan-3's lander came down from orbit by firing its engines against its motion, slowing from about 1.7 km per second to a gentle touchdown. India became the first country to land a craft near the Moon's south pole.</p><p class="discovery__why"><b>Why it matters here:</b> With no air to brake against, the only way to slow down in space is the third law: throw gas forwards so it pushes you back.</p></aside>

The pair rule works for non-contact forces too: two magnets, two charged balloons, and the Earth and a falling mango pull on each other equally. Why does only the mango move? A 0.25 kg mango feels 2.45 N; the Earth feels the same 2.45 N, but its mass is about $6\times10^{24}$ kg, so its acceleration is about $4\times10^{-25}$ m s⁻², far too small to notice. Equal forces, unequal masses, unequal accelerations. A fire hose and a gun follow the same rule: the water or bullet is pushed forwards, the hose or gun is pushed back ([[recoil|recoil]]).

<aside class="side-note"><b>Side note:</b> Each heartbeat pushes about 70 mL of blood up the main artery, and the blood pushes the body the other way. On a very smooth platform this tiny recoil can be measured; it was one of the first ways of recording the heart's pumping.</aside>

```ng-numerical
id: rifle-recoil
title: Quick check: bullet and rifle
question: The gases in a rifle push a {{mb}} g bullet forwards with {{F}} N and, by the third law, push the {{mg}} kg rifle back with the same force. Find the bullet's acceleration and the rifle's.
var: mb | 10 | 30 | 5
var: mg | 3 | 6 | 0.5
var: F | 500 | 1000 | 100
answer: F/(mb/1000)
unit: m s⁻² (bullet)
dp: 0
step: Bullet: $a=\dfrac{ {{F}} }{ {{mb/1000}} }=$ **{{F/(mb/1000):0}} m s⁻²**
step: Rifle: $a=\dfrac{ {{F}} }{ {{mg}} }={{F/mg:0}}\ \text{m s}^{-2}$, backwards: same force, much larger mass
```

**In one breath:** Rockets, balloons, hoses and guns push something out one way and are pushed the other way. Third-law forces are equal, but accelerations are not: a = F/m, so the bigger mass hardly moves.

## A system of objects

A force $F$ pulls Box 1, which pulls Box 2 by a string. The string's pull is called [[tension|tension]], $T$: it pulls Box 2 forwards and, by the third law, Box 1 backwards.

<figure class="fig" id="two-boxes">
<svg viewBox="0 0 330 140" role="img" aria-label="Box 2 joined by a string to Box 1; a force F pulls Box 1 to the right; the tension T pulls Box 2 right and Box 1 left; a dashed outline around both marks the system" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M10,100 H320"/>
<rect x="30" y="60" width="70" height="40"/>
<text x="44" y="84" font-size="11" fill="currentColor" stroke="none">Box 2</text>
<rect x="160" y="60" width="70" height="40"/>
<text x="174" y="84" font-size="11" fill="currentColor" stroke="none">Box 1</text>
<path d="M100,80 H160"/>
<path d="M102,70 H126 M120,66 L126,70 L120,74" class="u"/>
<path d="M158,70 H134 M140,66 L134,70 L140,74" class="u"/>
<text x="124" y="58" font-size="11" fill="currentColor" stroke="none">T</text>
<path d="M230,80 H300 M292,75 L300,80 L292,85" stroke="#E0B400" stroke-width="2.5"/>
<text x="296" y="70" font-size="12" fill="currentColor" stroke="none">F</text>
<rect x="22" y="44" width="216" height="64" stroke-dasharray="5 4"/>
<text x="40" y="128" font-size="10" fill="currentColor" stroke="none">system: mass m₁ + m₂; T is internal</text>
</svg>
<figcaption>Treat both boxes and the string as one system: only the outside force F accelerates it.</figcaption>
</figure>

You could work out each box separately, but there is a shortcut: draw a boundary round both boxes and the string and call it a **system**. The two tension forces are inside it and cancel in pairs ([[internal forces|internal-force]]); only forces from outside ([[external forces|external-force]]) change the motion of the whole. On a smooth floor:

:::formula Acceleration of a system
$$a=\dfrac{F}{m_1+m_2}$$

Only external forces count. Then the tension on the back box is $T=m_2a$.
:::

With $F=30$ N, $m_1=6$ kg and $m_2=4$ kg: $a=30\div10=3\ \text{m s}^{-2}$, and the string pulls Box 2 with $T=4\times3=12$ N. The same thinking lets you treat a whole train, a tractor with its trolley, or your own body with swinging arms and legs as one object. The weights and the floor's normal forces are external too, but they balance.

```ng-numerical
id: tractor-trolley
title: Quick check: a tractor and its trolley
question: A tractor's wheels get a net forward push of {{F}} N from the road. The tractor has a mass of {{m1}} kg and its trolley {{m2}} kg. Ignoring friction on the trolley, find their acceleration.
var: F | 2000 | 5000 | 500
var: m1 | 1500 | 2500 | 500
var: m2 | 500 | 1500 | 250
answer: F/(m1+m2)
unit: m s⁻²
dp: 2
step: Mass of the system $={{m1}}+{{m2}}={{m1+m2}}$ kg
step: $a=\dfrac{ {{F}} }{ {{m1+m2}} }=$ **{{F/(m1+m2):2}} m s⁻²**; the coupling pulls the trolley with $T={{m2}}\times{{F/(m1+m2):2}}={{m2*F/(m1+m2):0}}$ N
```

**In one breath:** For joined objects, take them together as one system: internal forces like tension cancel in pairs, so a = external force ÷ total mass. Then T = (mass behind the string) × a.

## In the lab: measuring friction with a spring balance

A practical-record write-up of the book's coins and spring-balance activities.

- **Aim:** to compare the friction on a wooden block on different surfaces, and to see whether friction grows when the block presses harder.
- **Materials:** a wooden block with a hook, a spring balance (0–10 N), a second identical block, four surfaces (wooden table, cement floor, laminated table, marble or tiles).
- **Method:** lay the balance flat and check it reads zero. Hook the block and pull **horizontally**, increasing the pull slowly; note the reading at the instant the block just starts to slide. Then pull so it slides at a **steady** speed and note that reading too. Repeat three times on each surface; take the mean. Repeat on one surface with the second block on top.
- **Observation table** (sample means for a 0.5 kg block, weight 4.9 N):

```ng-fill
id: friction-lab
title: Observation table
cols: Surface | Just starts (N) | Steady slide (N)
row: Cement floor | 2.4 | [[2.0]]
row: Wooden table | 1.6 | 1.3
row: Laminated table | 1.0 | 0.8
row: Wood, two blocks | [[3.2]] | 2.6
```

- **Result:** friction is largest on cement and smallest on the laminated top; it is a little larger just before sliding than during steady sliding; with two blocks (twice the weight pressing down) it about doubles. At steady speed the net force is zero (first law), so the reading equals the friction.
- **Precautions:** keep the balance horizontal; pull slowly and steadily; clean, dry surfaces; read at eye level; repeat and average.

<aside class="discovery"><span class="discovery__kicker">Discovery · Paris, 1699</span><b class="discovery__title">Friction follows the load</b><p>Guillaume Amontons pulled loaded blocks across surfaces and found that friction grew in step with how hard the block pressed down, and hardly depended on how large the touching area was. Leonardo da Vinci had sketched similar experiments two centuries earlier in notebooks nobody read.</p><p class="discovery__why"><b>Why it matters here:</b> It explains the two-block row of the table: double the weight pressing down, roughly double the friction.</p></aside>

Friction can be raised or lowered on purpose. Oil, grease and other [[lubricants|lubricant]] reduce it in engines and joints (your knees have a natural lubricant, the fluid inside the joint); ball bearings and wheels replace sliding with rolling, which needs far less force; [[treads|tread]] on tyres raise it where grip matters; and [[magnetic levitation|magnetic-levitation]] trains float above the track so there is no rubbing contact at all. Wrap a rope two or three times round a post and a small pull can hold a heavy load: that is how ships are tied up at a pier.

```ng-numerical
id: friction-from-steady-pull
title: Quick check: the block that slides steadily
question: A spring balance pulls a block across a floor at a steady speed and reads {{R}} N. The pull is then raised to {{P}} N. If the block's mass is {{m}} kg and the friction stays the same, what is its acceleration now?
var: R | 1.0 | 3.0 | 0.5
var: P | 4 | 6 | 0.5
var: m | 0.5 | 2 | 0.5
answer: (P-R)/m
unit: m s⁻²
dp: 2
step: Steady speed: net force 0, so friction $={{R}}$ N
step: Net force $={{P}}-{{R}}={{P-R}}$ N; $a=\dfrac{ {{P-R}} }{ {{m}} }=$ **{{(P-R)/m:2}} m s⁻²**
```

**In one breath:** A spring balance pulling a block at steady speed reads the friction, because the net force is zero. Friction depends on the surfaces and on how hard they press together; lubricants, wheels and smooth surfaces lower it, treads and grooves raise it.
