# Ch 7 · Work, Energy, and Simple Machines

Book: NCERT *Exploration*, Grade 9, Chapter 7 ([ncert.nic.in](https://ncert.nic.in/textbook.php)). Read the book's figures and activities beside this guide.

Picture three slides in a park, one short and steep, one long and gentle, one curly. Which one sends a child out fastest at the bottom? With Newton's laws alone you would need the force at every point of every curve. With **energy** you need one number: the height of the slide. That is the power of this chapter. **Work** tells you how energy is passed on, **energy** is the stock that is passed, **power** tells you how fast it is passed, and **simple machines** let you pass it with a smaller push.

:::tip You need from earlier
- **Force, mass and $F=ma$** (Ch 6, How Forces Affect Motion): force in newtons, $1\ \text{N}=1\ \text{kg m s}^{-2}$.
- **Kinematic equation $v^2=u^2+2as$** (Ch 4, Describing Motion Around Us).
- **Weight $=mg$**, with $g\approx10\ \text{m s}^{-2}$ near the Earth (Ch 6; Grade 8 *Curiosity*).
- **Simple pendulum and forms of energy** (Grade 7 *Curiosity*): bob, oscillation, heat and light from a bulb.
:::

## Work done by a constant force

Lift one 5 kg bag of rice onto a 1 m shelf, then three such bags. You feel three times the effort, and a motor would burn three times the fuel. Lift one bag three times as high and the same thing happens. So the "work" grows with the **force** and with the **distance moved along that force**. Science turns this into a definition:

:::formula Work done by a constant force
$W=F\times s$

$s$ = [[displacement|displacement]] **in the direction of the force**. Unit: [[joule|joule]] (J), $1\ \text{J}=1\ \text{N}\times1\ \text{m}=1\ \text{kg m}^2\,\text{s}^{-2}$.
:::

One joule is the work done when a 1 N force moves an object 1 m along the force. Lifting a 100 g apple by 1 m takes about 1 J. Always say **which force** does the work and **on which object**: "the work done by the porter on the suitcase".

Work has no direction; it is a number with a sign. On a force–displacement graph, work is the **area under the graph**, and that idea works even when the force changes.

<figure class="fig" id="area-under-graph">
<svg viewBox="0 0 320 180" role="img" aria-label="Two force-displacement graphs: a rectangle of height 20 newtons and width 3 metres, and a triangle rising to 40 newtons over 0.5 metres" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M30,150 V20 M30,150 H150"/>
<rect x="30" y="80" width="105" height="70" class="uf" fill-opacity="0.25" stroke="none"/>
<path d="M30,80 H135 V150" class="u"/>
<text x="14" y="84" font-size="11" fill="currentColor" stroke="none">20</text>
<text x="128" y="166" font-size="11" fill="currentColor" stroke="none">3</text>
<text x="56" y="122" font-size="12" fill="currentColor" stroke="none">W = 60 J</text>
<text x="34" y="16" font-size="11" fill="currentColor" stroke="none">F (N)</text>
<text x="70" y="178" font-size="11" fill="currentColor" stroke="none">s (m)</text>
<path d="M190,150 V20 M190,150 H310"/>
<path d="M190,150 L295,40 V150 Z" class="uf" fill-opacity="0.25" stroke="none"/>
<path d="M190,150 L295,40" class="u"/>
<text x="172" y="44" font-size="11" fill="currentColor" stroke="none">40</text>
<text x="284" y="166" font-size="11" fill="currentColor" stroke="none">0.5</text>
<text x="238" y="132" font-size="12" fill="currentColor" stroke="none">W = 10 J</text>
<text x="194" y="16" font-size="11" fill="currentColor" stroke="none">F (N)</text>
<text x="230" y="178" font-size="11" fill="currentColor" stroke="none">s (m)</text>
</svg>
<figcaption>Work = area under the force–displacement graph. Left: a constant 20 N over 3 m gives 60 J. Right: a force growing from 0 to 40 N over 0.5 m gives ½ × 0.5 × 40 = 10 J.</figcaption>
</figure>

:::skeleton Worked example: a porter and a shelf
**Given:** suitcase $m=20$ kg, raised slowly by $h=1.5$ m; $g=10\ \text{m s}^{-2}$
**To find:** work done by the porter on the suitcase
**Force needed:** $F=mg=20\times10=200$ N (upward, along the displacement) · 1 mark
**Work:** $W=F\times s=200\times1.5$ · 1 mark
**Answer:** $\boxed{W=300\ \text{J}}$ · 1 mark
:::

```ng-video
id: video-work-energy-intro
title: Introduction to work and energy
youtube: https://www.youtube.com/watch?v=2WS1sG9fhOk
channel: Khan Academy
note: Pause when the force and the displacement are drawn. On paper, sketch a box pushed 4 m by a 10 N force and write the work done with its unit; then say why carrying a bag along a flat corridor does no work on it.
```

```ng-numerical
id: work-lift
title: Quick check: work in lifting
question: A crate of mass {{m}} kg is lifted slowly through {{h}} m. How much work is done on it by the lifting force? (Take $g=10\ \text{m s}^{-2}$.)
var: m | 5 | 50 | 5
var: h | 1 | 4 | 0.5
answer: m*10*h
unit: J
step: Force needed $F=mg={{m}}\times10={{m*10}}$ N, upward, along the displacement
step: $W=F\times s={{m*10}}\times{{h}}=$ **{{m*10*h}} J**
```

**In one breath:** Work = force × displacement along the force, measured in joules ($1\ \text{J}=1\ \text{N m}$). On a force–displacement graph it is the area under the line.

## Zero, positive and negative work

Push hard against a classroom wall for a minute. You are tired, yet the wall has not moved, so **you did no work on the wall** ($s=0$). Your muscles used up energy inside your body by tensing and relaxing again and again; none of it went into the wall.

Work is also zero when the force is **perpendicular** to the motion. Carry a school bag along a flat corridor: your hand pushes up, the bag moves sideways, so your upward force does no work on the bag. And of course no force means no work.

When force and displacement point the **same way**, work is **positive**: pushing a wheelchair forward. When they point **opposite** ways, work is **negative**: a fielder's hands pulling back on a ball to stop it. Put a minus sign on the displacement when it is against the force.

:::tip Two objects, two works
In a catch, the ball pushes the hands and the hands push the ball (Newton's third law). The ball does **positive** work on the hands; the hands do **negative** work on the ball. Name the pair before you give a sign.
:::

:::skeleton Worked example: stopping a ball
**Given:** fielder's hands apply $F=160$ N against the ball's motion; hands move back $0.25$ m with the ball
**To find:** work done by the fielder on the ball
**Sign:** force opposite to displacement, so take $s=-0.25$ m · 1 mark
**Work:** $W=160\times(-0.25)$ · 1 mark
**Answer:** $\boxed{W=-40\ \text{J}}$ (the ball loses 40 J) · 1 mark
:::

```ng-fill
id: work-sign-check
title: Quick check: sign of the work done
cols: Situation | Sign
row: A girl lifts a dumbbell (her work on it) | [[positive]]
row: She lowers it slowly | [[negative]]
row: A lifter holds a barbell still | [[zero]]
row: Hand's upward force, bag on level road | [[zero]]
row: Friction on coins sliding to a stop | [[negative]]
```

**In one breath:** Work is zero if there is no force, no displacement, or force perpendicular to motion. It is positive when force and displacement agree and negative when they oppose.

## Energy and the work-energy theorem

A thrown cricket ball can knock the stumps over; a flowerpot on a high ledge can crack a scooter seat if it falls. Each has a **capacity to do work**, and that capacity is called [[energy|energy]]. Where did it come from? From the work done on them: the bowler's arm on the ball, the person who lifted the pot.

So doing positive work on an object **gives** it energy, and the object can then do work on something else and **pass** the energy on. This link is the [[work-energy theorem|work-energy-theorem]]:

:::formula Work-energy theorem
Work done on an object $=$ change in its energy

Holds for a system of objects too, and even when the force is not constant. Energy is measured in joules, like work.
:::

Mechanical work is one way to transfer energy. Energy also flows as **heat** from a hot object to a cold one, as **radiation** (sunlight crossing empty space), along **electric circuits**, with **sound waves**, and in **nuclear reactions** inside the Sun.

In a carrom shot, the striker does positive work on the first coin (the coin gains energy) and the coin does negative work on the striker (the striker loses energy). The same happens at the next collision. Energy moves along the chain of hits.

```ng-explain
id: why-pot-has-energy
prompt: In three lines, explain where a flowerpot on a high ledge got its energy, and how it could pass that energy on.
lines: 3
```

**In one breath:** Energy is the capacity to do work, measured in joules. Work done on an object equals the change in its energy (the work-energy theorem).

## Forms of energy

Energy comes in many forms: **mechanical** (motion or position), **thermal** (makes things warm), **light**, **sound** (vibrations of particles), **electrical** (charges moving or placed), **chemical** (stored in the bonds of food and fuel) and **nuclear** (stored in the nuclei of atoms). The key fact is that energy **changes form**: a bulb turns electrical energy into light and heat; your muscles turn chemical energy from food into mechanical energy; a ringing bell turns mechanical energy into sound.

```ng-fill
id: energy-change-check
title: Quick check: which change?
cols: Event | Main change
row: Water heater | [[electrical → thermal]]
row: Cycling | [[chemical → mechanical]]
row: Green leaf in sunlight | [[light → chemical]]
row: Burning match | [[chemical → heat, light]]
row: Dam turbine | [[kinetic → electrical]]
```

**In one breath:** Energy exists as mechanical, thermal, light, sound, electrical, chemical and nuclear energy, and keeps changing from one form to another. Mechanical energy is the form tied to forces and motion.

## Kinetic energy

[[Kinetic energy|kinetic-energy]] is the energy an object has **because it moves**: a rolling ball, a moving bicycle. An object at rest has zero kinetic energy.

How much? Let a constant force $F$ act on a mass $m$ moving with velocity $u$, so that after a displacement $s$ its velocity is $v$. The work done changes its energy, and the kinematic equation finishes the job.

```ng-derive
id: derive-kinetic-energy
title: Derive the kinetic energy formula
prompt: Using $W=F\times s$, $F=ma$ and $v^2=u^2+2as$, show that the work done on a mass $m$ that speeds up from $u$ to $v$ is $\tfrac12m(v^2-u^2)$, and hence that $K=\tfrac12mv^2$.
time: 6
check: Write $W=F\times s$ and $F=ma$, so $W=ma\times s$ | 1
check: From $v^2=u^2+2as$: $s=\dfrac{v^2-u^2}{2a}$ | 1
check: Substitute: $W=ma\times\dfrac{v^2-u^2}{2a}=\tfrac12m(v^2-u^2)$ | 1
check: By the work-energy theorem this is the change in energy; with $u=0$ it is all kinetic energy, so $K=\tfrac12mv^2$ | 1
check: Unit joule; no direction | 1
```

:::formula Kinetic energy
$K=\dfrac12mv^2$

Work done $=\tfrac12m(v^2-u^2)$ = change in kinetic energy. Unit: J. Kinetic energy is never negative and has no direction. **Convert km/h to m/s first** (divide by 3.6).
:::

Because $v$ is **squared**, speed matters far more than mass. Double the speed and the kinetic energy becomes **four times**; that is why a car at 80 km/h needs about four times the braking distance it needs at 40 km/h. Slide the mass below and watch the curve.

```ng-graph
id: ke-graph
title: Kinetic energy grows as the square of speed
x: v (m/s) | 0 | 20
y: K (J) | 0 | 4000
curve: K | 0.5*m*x^2
slider: m | mass $m$ (kg) | 1 | 20 | 1 | 10
preset: cricket ball (scaled ×50) | m=8
preset: 20 kg child | m=20
note: At 10 m/s a 10 kg mass has 500 J; at 20 m/s it has 2000 J: double the speed, four times the energy.
```

:::skeleton Worked example: a scooter's kinetic energy
**Given:** scooter + rider $m=120$ kg, $v=54$ km/h
**To find:** kinetic energy
**Convert:** $v=54\div3.6=15$ m/s · 1 mark
**Formula:** $K=\tfrac12mv^2=\tfrac12\times120\times15^2$ · 1 mark
**Answer:** $\boxed{K=13\,500\ \text{J}=13.5\ \text{kJ}}$ · 1 mark
:::

:::skeleton Worked example: braking distance from energy
**Given:** car $m=800$ kg at $20$ m/s; brakes give a constant backward force of $8000$ N
**To find:** distance to stop
**Energy to remove:** $K=\tfrac12\times800\times20^2=160\,000$ J · 1 mark
**Work-energy theorem:** work by brakes $=-8000\times d=0-160\,000$ · 1 mark
**Answer:** $\boxed{d=20\ \text{m}}$ · 1 mark
:::

:::tip Speed in km/h
Putting 54 km/h straight into $\tfrac12mv^2$ gives an answer about 13 times too big. Divide by 3.6 before squaring.
:::

```ng-numerical
id: ke-fresh
title: Quick check: kinetic energy
question: A ball of mass {{m}} kg moves at {{v}} m/s. Find its kinetic energy.
var: m | 0.2 | 2 | 0.2
var: v | 2 | 20 | 2
answer: 0.5*m*v^2
unit: J
step: $K=\tfrac12mv^2=\tfrac12\times{{m}}\times{{v}}^2$
step: $K=$ **{{0.5*m*v^2}} J**
```

**In one breath:** Kinetic energy is energy of motion, $K=\tfrac12mv^2$, found from $W=Fs$, $F=ma$ and $v^2=u^2+2as$. Doubling the speed makes it four times bigger.

## Potential energy

Stretch a catapult (*gulel*) and let go: the stone flies. Bend a bow and release: the arrow shoots off. The stretched band and the bent bow had a capacity to do work **because of their changed shape** ([[deformation|deformation]]). The work you did in stretching was **stored** in them.

Energy can also be stored in the **arrangement of a system**. Pull two magnets apart (north facing south) and release them: they rush together. Pull apart two opposite charges: the same. Lift a ball above the ground: the ball and the Earth attract, and when you let go the ball falls and gains speed. Whenever objects pull or push on each other through gravitational, electric or magnetic forces, the system stores energy in their **relative positions**.

:::formula Potential energy (definition)
Energy stored in an object because of its deformation, or in a system because of the relative positions of its parts. Unit: J.
:::

**Gravitational potential energy.** The Earth is so heavy that it hardly moves, so we simply call the stored energy of the Earth–ball system "the [[gravitational potential energy|gravitational-potential-energy]] of the ball". To lift mass $m$ slowly through height $h$ you push up with force $mg$, doing work $mg\times h$. That work is stored:

:::formula Gravitational potential energy
$U=mgh$

$h$ = height above the level you call zero (usually the ground). Valid near the Earth's surface, where $g$ is nearly constant.
:::

A ball dropped from 2 m into sand makes a deeper pit than one dropped from 1 m: the higher ball had more stored energy to spend.

:::tip The path does not matter
Lifting a box 3 m straight up or carrying it 3 m up a staircase gives the **same** $mgh$. Only the height gained counts, not the route.
:::

```ng-numerical
id: pe-fresh
title: Quick check: potential energy
question: A {{m}} kg bag is lifted onto a loft {{h}} m above the floor. Find the gain in its potential energy. ($g=10\ \text{m s}^{-2}$)
var: m | 2 | 30 | 2
var: h | 1 | 5 | 0.5
answer: m*10*h
unit: J
step: $U=mgh={{m}}\times10\times{{h}}$
step: $U=$ **{{m*10*h}} J**
```

**In one breath:** Potential energy is stored energy, from a change of shape or from the positions of interacting objects. Near the Earth, an object raised through $h$ gains $U=mgh$, whatever path it takes.

## Conservation of mechanical energy

[[Mechanical energy|mechanical-energy]] is kinetic plus potential energy. Drop a ball of mass $m$ from height $h$. At the top it has $mgh$ and no kinetic energy. After time $t$ it has fallen $\tfrac12gt^2$, so it has **lost** $\tfrac12mg^2t^2$ of potential energy; its speed is $gt$, so it has **gained** $\tfrac12m(gt)^2=\tfrac12mg^2t^2$ of kinetic energy. Exactly the same amount! The total stays $mgh$ all the way down.

:::formula Conservation of mechanical energy
$K+U=\text{constant}$ (no friction or other outside force)

From height $h$ (starting at rest): speed at the bottom $v=\sqrt{2gh}$, the same for any mass and any smooth path.
:::

This is the [[conservation of mechanical energy|conservation-of-mechanical-energy]]. It answers the slide puzzle: without friction, $\tfrac12mv^2=mgh$ gives $v=\sqrt{2gh}$. The mass cancels and the shape never enters. Every slide of the same height gives the same speed at the bottom.

A pendulum shows it best. Pull the bob to P and let go: at P it has only potential energy; at the lowest point Q only kinetic energy; it climbs to R, almost exactly as high as P, and stops for an instant.

```ng-figure
id: pendulum-energy
title: Energy in a swinging pendulum
svg:
<svg viewBox="0 0 320 210" role="img" aria-label="A pendulum swinging from P through the lowest point Q to R, with a dashed line showing P and R at the same height h above Q" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M110,20 H210" stroke-width="3"/>
<path d="M160,20 L80,135" stroke-dasharray="4 3"/>
<path d="M160,20 V160"/>
<path d="M160,20 L240,135" stroke-dasharray="4 3"/>
<circle cx="80" cy="135" r="9" class="uf" fill-opacity="0.5"/>
<circle cx="160" cy="160" r="9" fill="#E0B400"/>
<circle cx="240" cy="135" r="9" class="uf" fill-opacity="0.5"/>
<path d="M40,135 H280" stroke-dasharray="2 4"/>
<path d="M295,135 V160 M290,135 H300 M290,160 H300"/>
<text x="304" y="152" font-size="12" fill="currentColor" stroke="none">h</text>
<text x="44" y="126" font-size="13" fill="currentColor" stroke="none">P</text>
<text x="155" y="196" font-size="13" fill="currentColor" stroke="none">Q</text>
<text x="268" y="126" font-size="13" fill="currentColor" stroke="none">R</text>
</svg>
caption: P and R are at the same height; Q is the lowest point.
part: 80, 135 | P: extreme point | Only potential energy ($mgh$); speed zero.
part: 160, 160 | Q: lowest point | Only kinetic energy; speed is greatest, $v=\sqrt{2gh}$.
part: 240, 135 | R: other extreme | Back to only potential energy; it rises almost to P's height.
part: 120, 78 | Halfway down | Half potential, half kinetic; the total is still $mgh$.
```

```ng-draw
id: draw-pendulum
title: Draw the pendulum and mark the energy at P, Q and R
svg: ref: notes#pendulum-energy
time: 3
```

In real life the swings slowly get smaller and a ball on a science-park track never climbs back to its starting height. Friction and air resistance take a little mechanical energy each time and turn it into heat and sound. The **total** energy, counting every form, is still conserved.

:::skeleton Worked example: a slide
**Given:** slide height $h=3.2$ m, child starts from rest, friction neglected; $g=10\ \text{m s}^{-2}$
**To find:** speed at the bottom
**Energy:** $\tfrac12mv^2=mgh$ · 1 mark
**So:** $v=\sqrt{2gh}=\sqrt{2\times10\times3.2}=\sqrt{64}$ · 1 mark
**Answer:** $\boxed{v=8\ \text{m s}^{-1}}$, for any child and any slide shape of this height · 1 mark
:::

:::skeleton Worked example: a truck escape ramp
**Given:** truck $m=5000$ kg at $72$ km/h $=20$ m/s runs up a sand ramp; it rises 1 m for every 2 m along the ramp; sand pushes back with $25\,000$ N; $g=10$
**To find:** distance $d$ along the ramp to stop
**Start:** $K=\tfrac12\times5000\times20^2=10^6$ J, $U=0$ · 1 mark
**End:** $K=0$, $U=mg\times\tfrac d2=25\,000\,d$ · 1 mark
**Work-energy theorem:** $-25\,000\,d=25\,000\,d-10^6$ · 1 mark
**Answer:** $\boxed{d=20\ \text{m}}$ · 1 mark
:::

```ng-video
id: video-conservation-energy
title: Conservation of energy
youtube: https://www.youtube.com/watch?v=kw_4Loo1HR4
channel: Khan Academy
note: After the falling-object example, draw a ball dropped from 5 m in your notebook and write its PE, KE and total energy at the top, halfway and just before the ground (take g = 10 m/s², m = 1 kg).
```

```ng-numerical
id: drop-speed
title: Quick check: speed after a fall
question: A stone is dropped from a height of {{h}} m. Ignoring air resistance, find its speed just before it hits the ground. ($g=10\ \text{m s}^{-2}$)
var: h | 5 | 45 | 5
answer: sqrt(2*10*h)
unit: m/s
dp: 1
step: $\tfrac12mv^2=mgh\Rightarrow v=\sqrt{2gh}=\sqrt{2\times10\times{{h}}}$
step: $v=$ **{{sqrt(2*10*h):1}} m/s**
```

**In one breath:** Kinetic plus potential energy stays constant when only gravity acts; what one loses the other gains. So $v=\sqrt{2gh}$ at the bottom of any smooth drop, whatever the mass or path.

## Power

Carry your bag up three floors in one minute, then in five. The work is the same ($mgh$), but the first feels much harder. The difference is [[power|power]], the **rate** of doing work.

:::formula Power
$P=\dfrac Wt$

Unit: [[watt|watt]] (W), $1\ \text{W}=1\ \text{J s}^{-1}$. $1$ kW $=1000$ W. $1$ [[horsepower|horsepower]] (hp) $=746$ W.
:::

More work in the same time, or the same work in less time, both need more power. Horsepower is an old unit from the days when steam engines were compared with the horses that pulled carriages; it is still used for car engines and water pumps.

:::skeleton Worked example: climbing stairs
**Given:** student $m=50$ kg climbs $6$ m of stairs in $12$ s; $g=10$
**To find:** power
**Work:** $W=mgh=50\times10\times6=3000$ J · 1 mark
**Power:** $P=\dfrac{3000}{12}$ · 1 mark
**Answer:** $\boxed{P=250\ \text{W}}$ · 1 mark
:::

:::skeleton Worked example: a car's start
**Given:** car $m=1200$ kg goes from rest to $54$ km/h $=15$ m/s in $9$ s
**To find:** average power of the engine (ignore friction)
**Work = gain in KE:** $\tfrac12\times1200\times15^2=135\,000$ J · 1 mark
**Power:** $P=135\,000\div9$ · 1 mark
**Answer:** $\boxed{P=15\,000\ \text{W}=15\ \text{kW}}$ · 1 mark
:::

```ng-video
id: video-work-energy-power-cc
title: Work, Energy, and Power: Crash Course Physics #9
youtube: https://www.youtube.com/watch?v=w4QFJb9a8vo
channel: CrashCourse
audience: admin
note: Goes beyond Class 9 (variable forces and calculus). On paper, write the three definitions it uses (work, energy, power) with their units, and mark which one Class 9 asks you to calculate.
```

```ng-numerical
id: power-pump
title: Quick check: power of a pump
question: A pump lifts {{m}} kg of water to a tank {{h}} m high in {{t}} s. Find its power. ($g=10\ \text{m s}^{-2}$)
var: m | 100 | 500 | 50
var: h | 10 | 20 | 2
var: t | 20 | 100 | 10
answer: m*10*h/t
unit: W
step: $W=mgh={{m}}\times10\times{{h}}={{m*10*h}}$ J
step: $P=\dfrac Wt=\dfrac{ {{m*10*h}} }{ {{t}} }=$ **{{m*10*h/t}} W**
```

**In one breath:** Power is work done per second, $P=W/t$, in watts ($1\ \text{W}=1\ \text{J s}^{-1}$). One horsepower is 746 W.

## Simple machines and the pulley

You cannot reduce the work a job needs, but you can change **how big** the push is or **which way** it goes. Devices that do this are [[simple machines|simple-machine]]. The force you apply is the [[effort|effort]]; the force you overcome is the [[load|load]].

:::formula Mechanical advantage
$\text{MA}=\dfrac{\text{load}}{\text{effort}}$

MA $>1$: the machine multiplies your force. MA $=1$: same force, only a more convenient direction. No unit (a ratio).
:::

A [[pulley|pulley]] is a wheel with a groove that guides a rope. A **fixed pulley** at the top of a flagpole lets you pull **down** to raise the flag **up**. Effort equals load, so $\text{MA}=1$; the gain is convenience, because pulling down (with your weight helping) is easier than lifting up.

<figure class="fig" id="fixed-pulley">
<svg viewBox="0 0 260 190" role="img" aria-label="A fixed pulley hanging from a beam; the rope goes over it, a load hangs on the left and a hand pulls down on the right" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M70,14 H190" stroke-width="3"/>
<path d="M130,14 V40"/>
<circle cx="130" cy="58" r="20" class="u"/>
<circle cx="130" cy="58" r="3" fill="currentColor"/>
<path d="M110,58 V120 M150,58 V140"/>
<rect x="92" y="120" width="36" height="32" class="uf" fill-opacity="0.35"/>
<path d="M150,140 V170" class="u" stroke-width="2"/>
<path d="M144,162 L150,172 L156,162" class="u" stroke-width="2"/>
<path d="M84,150 V112" stroke-width="2"/>
<path d="M78,120 L84,110 L90,120" stroke-width="2"/>
<text x="20" y="140" font-size="12" fill="currentColor" stroke="none">Load up</text>
<text x="164" y="168" font-size="12" fill="currentColor" stroke="none">Effort down</text>
<text x="160" y="50" font-size="12" fill="currentColor" stroke="none">Fixed pulley</text>
</svg>
<figcaption>A fixed pulley only turns the direction of the force: effort = load, MA = 1.</figcaption>
</figure>

A **movable pulley**, or a system of fixed and movable pulleys, can give an MA greater than 1, which is how cranes and lifts raise heavy loads with small motors (the effort end then moves through a longer length of rope).

```ng-fill
id: pulley-check
title: Quick check: pulleys
cols: Pulley | MA | Gain
row: Fixed | [[1]] | [[direction only]]
row: Movable system | [[more than 1]] | [[less effort]]
```

**In one breath:** Simple machines change the size or direction of a force; MA = load ÷ effort. A fixed pulley has MA = 1 and only turns the force round; movable pulley systems have MA greater than 1.

## The inclined plane

Loading a heavy drum onto a truck? Roll it up a plank. An [[inclined plane|inclined-plane]] is a slope that lets you raise a load with a smaller force. Find its MA from energy. Pushing the load (weight $mg$) at steady speed up a smooth slope of length $L$ to height $h$ needs effort $F'$:

$$F'\times L=mgh$$

:::formula Mechanical advantage of an inclined plane
$\text{MA}=\dfrac{mg}{F'}=\dfrac Lh$

$L$ = length along the slope, $h$ = vertical height (friction neglected). A longer, gentler slope gives a bigger MA.
:::

Small force, long distance; large force, short distance; the work $F'\times L=mgh$ is the same. That is why hill roads wind round in gentle loops instead of going straight up, and why a sloping ladder is easier to climb than a vertical one.

:::skeleton Worked example: a ramp over a step
**Given:** ramp rises $0.6$ m over a length $L=3$ m; load $500$ N
**To find:** MA and effort (no friction)
**MA:** $\dfrac Lh=\dfrac{3}{0.6}=5$ · 1 mark
**Effort:** $\dfrac{\text{load}}{\text{MA}}=\dfrac{500}{5}$ · 1 mark
**Answer:** $\boxed{\text{MA}=5,\ \text{effort}=100\ \text{N}}$ · 1 mark
:::

:::tip Length, not base
MA uses the **sloping length** $L$, not the horizontal base. A ramp 0.3 m high with a 0.4 m base has $L=0.5$ m (3-4-5 triangle), so MA $=0.5/0.3\approx1.67$, not $0.4/0.3$.
:::

```ng-numerical
id: ramp-fresh
title: Quick check: ramp effort
question: A smooth ramp is {{L}} m long and rises {{h}} m. What effort pushes a {{W}} N box up it at steady speed?
var: L | 2 | 6 | 1
var: h | 0.5 | 1.5 | 0.5
var: W | 300 | 900 | 100
answer: W*h/L
unit: N
step: $\text{MA}=\dfrac Lh=\dfrac{ {{L}} }{ {{h}} }={{L/h:2}}$
step: Effort $=\dfrac{\text{load}}{\text{MA}}=$ **{{W*h/L:1}} N**
```

**In one breath:** An inclined plane trades distance for force: $F'L=mgh$, so MA = $L/h$. Longer, gentler slopes need less effort for the same work.

## The lever

Put a ruler over a pencil, a stapler on the short end and erasers on the long end: one or two light erasers lift the heavy stapler. The ruler is a [[lever|lever]], a rigid bar that turns about a fixed point, the [[fulcrum|fulcrum]]. The distance from the fulcrum to the load is the **load arm**; to the effort, the **effort arm**.

```ng-figure
id: lever-parts
title: Parts of a lever
svg:
<svg viewBox="0 0 340 180" role="img" aria-label="A plank resting on a triangular fulcrum near its left end, a box as the load on the left end and a downward effort arrow at the right end; arrows below mark the short load arm and the long effort arm" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M10,140 H330"/>
<path d="M20,100 H320" stroke-width="4"/>
<path d="M110,100 L94,140 H126 Z" class="uf" fill-opacity="0.35"/>
<rect x="34" y="62" width="44" height="38" class="uf" fill-opacity="0.3"/>
<path d="M300,48 V94" class="u" stroke-width="2.5"/>
<path d="M293,84 L300,96 L307,84" class="u" stroke-width="2.5"/>
<path d="M56,158 H110 M300,158 H110 M56,152 V164 M110,152 V164 M300,152 V164"/>
<text x="40" y="52" font-size="12" fill="currentColor" stroke="none">Load</text>
<text x="282" y="38" font-size="12" fill="currentColor" stroke="none">Effort</text>
<text x="136" y="132" font-size="12" fill="currentColor" stroke="none">Fulcrum</text>
<text x="50" y="177" font-size="11" fill="currentColor" stroke="none">load arm</text>
<text x="180" y="177" font-size="11" fill="currentColor" stroke="none">effort arm</text>
</svg>
caption: A first-class lever: the fulcrum is between the load and the effort.
part: 56, 82 | Load | The force to be overcome (here the box's weight).
part: 300, 66 | Effort | The force you apply; small, but it moves a long way.
part: 110, 122 | Fulcrum | The fixed point the bar turns about.
```

The effort end moves a long way ($d_1$) with a small force ($F_1$); the load end moves a short way ($d_2$) with a big force ($F_2$). Work in = work out, so $F_1d_1=F_2d_2$. In balance this becomes the **law of the lever**:

:::formula Law of the lever
$\text{effort}\times\text{effort arm}=\text{load}\times\text{load arm}$

$\text{MA}=\dfrac{\text{load}}{\text{effort}}=\dfrac{\text{effort arm}}{\text{load arm}}$. A longer effort arm means less effort.
:::

:::skeleton Worked example: a crowbar
**Given:** effort arm $1.2$ m, load arm $0.2$ m, rock $900$ N
**To find:** MA and effort
**MA:** $\dfrac{1.2}{0.2}=6$ · 1 mark
**Law of lever:** effort $\times1.2=900\times0.2$ · 1 mark
**Answer:** $\boxed{\text{effort}=150\ \text{N}}$ · 1 mark
:::

On a seesaw, a 30 kg child 1.5 m from the middle balances a 45 kg child 1.0 m from it: $30\times1.5=45\times1.0$. The heavier child sits nearer the fulcrum. Opening a paint tin with a spoon, or cutting a hard twig close to the scissors' hinge, uses the same idea: a long effort arm and a short load arm.

**Three classes of levers** depend on what is in the middle.

```ng-compare
id: lever-classes
title: Classes of levers
cols: Middle | Example
row: Class I | fulcrum | seesaw
row: Class II | load | nutcracker
row: Class III | effort | tongs
```

Mechanical advantage: Class I can have any value; Class II always more than 1 (the effort arm is longer); Class III always less than 1 (it gives speed and control, not force). More examples: scissors, pliers and a beam balance (Class I); a wheelbarrow, bottle opener and lemon squeezer (Class II); tweezers, a fishing rod and your own forearm (Class III).

```ng-mnemonic
id: fle-123
title: What is in the middle?
trick: **F-L-E, 1-2-3**
meaning: Class **1**: **F**ulcrum in the middle. Class **2**: **L**oad in the middle. Class **3**: **E**ffort in the middle.
prompt: Which part is in the middle of a Class II lever?
```

```ng-draw
id: draw-lever
title: Draw a lever and label fulcrum, load, effort and both arms
svg: ref: notes#lever-parts
time: 3
```

```ng-numerical
id: seesaw-fresh
title: Quick check: balance the seesaw
question: A child of mass {{m1}} kg sits {{d1}} m from the fulcrum of a seesaw. How far from the fulcrum must a child of mass {{m2}} kg sit on the other side to balance it?
var: m1 | 20 | 40 | 5
var: d1 | 1 | 2 | 0.5
var: m2 | 30 | 60 | 5
answer: m1*d1/m2
unit: m
dp: 2
step: $m_1d_1=m_2d_2\Rightarrow d_2=\dfrac{ {{m1}}\times{{d1}} }{ {{m2}} }$
step: $d_2=$ **{{m1*d1/m2:2}} m**
```

**In one breath:** A lever is a rigid bar turning about a fulcrum; effort × effort arm = load × load arm, so MA = effort arm ÷ load arm. Class I, II, III have fulcrum, load, effort in the middle.

## In the lab: the law of the lever

This is the book's beam-balance activity written up for your practical record.

- **Aim:** to show that a balanced lever obeys effort × effort arm = load × load arm.
- **Materials:** a 50 cm (or longer) scale, string, a stand or hook, two paper cups, thread, identical coins.
- **Method:** hang the scale from a string tied at its middle (the fulcrum) and level it. Hang a cup near each end and adjust until the empty beam is level. Put 1 coin in the left (effort) cup and leave it at a fixed distance. Put 2, then 4, then 8 coins in the right (load) cup and each time slide the right cup until the beam is level again. Measure both distances from the fulcrum.
- **Observation table** (sample readings, effort cup fixed at 24 cm):

```ng-fill
id: lever-lab-table
title: Observation table (left: 1 coin at 24 cm, so 1 × 24 = 24)
cols: Right coins $n_2$ | Right distance $L_2$ (cm) | $n_2L_2$
row: 1 | 24 | 24
row: 2 | [[12]] | [[24]]
row: 4 | [[6]] | [[24]]
row: 8 | [[3]] | [[24]]
```

- **Result:** in every row $n_1L_1=n_2L_2$: effort × effort arm = load × load arm.
- **Precautions:** level the empty beam first; use identical coins; let the beam stop swinging before you read; measure from the string to the point where each cup hangs.

**In one breath:** A beam balance made from a scale proves the law of the lever: the number of coins times their distance from the fulcrum is the same on both sides whenever the beam is level.

## Machines do not make energy

Many machines combine simple machines: a bicycle has levers (pedals, brake handles) and wheels; scissors are two levers. In every one, **work in = useful work out**, ignoring friction. A machine never creates energy; it only lets us use it more conveniently.

That is why every design for a [[perpetual motion machine|perpetual-motion-machine]], a wheel that keeps turning and doing work forever with no fuel, fails. Friction and air resistance turn a little mechanical energy into heat on every turn, so a real machine slows down and stops unless energy is fed in.

Hill villages in the Himalaya show energy conversion at its simplest in the **gharat** (*panchakki*), a water mill:

```ng-steps
id: gharat-steps
title: How a gharat grinds grain
step: **Water stored high up** in a channel has gravitational potential energy.
step: **It rushes down a sloping wooden chute**, turning potential energy into kinetic energy.
step: **The jet strikes the blades** of a wheel and sets it spinning: kinetic energy of water becomes kinetic energy of the wheel.
step: **The wheel's shaft turns the upper millstone**, and grain is ground into flour; some energy ends as heat and sound.
step: **Hydroelectric dams use the same chain**, but the spinning turbine drives a generator and the end product is electrical energy.
```

```ng-mnemonic
id: ke-pe-hooks
title: Remember the two energy formulas
trick: **"Half Moves Very Very"** and **"My Good Height"**
meaning: $K=\tfrac12\,m\,v\,v$: half × mass × velocity × velocity.
meaning: $U=m\,g\,h$: mass × $g$ × height.
prompt: Which formula is "My Good Height", and what is it?
```

```ng-explain
id: why-perpetual-fails
prompt: In three lines, explain using work and energy why a real machine that is not supplied with energy slows down and stops.
lines: 3
```

**In one breath:** Machines only pass energy on, they never create it, so work in equals work out (less what friction turns into heat). The gharat turns the potential energy of water into kinetic energy that grinds grain.
