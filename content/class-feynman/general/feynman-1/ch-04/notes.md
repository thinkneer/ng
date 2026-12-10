# Lecture 4 · Conservation of Energy

**Read the lecture:** [Feynman Lectures, Vol I, Lecture 4](https://www.feynmanlectures.caltech.edu/I_04.html), free on Caltech's site. Read it once straight through, then come back here to understand it, draw it and test yourself.

Of all the laws of physics, one has never been seen to fail: the total energy of a closed system stays the same. Feynman opens his account of mechanics with it, and he does something unusual. Instead of saying what energy *is*, he shows how to *count* it, and how the counting rule alone lets you solve problems about levers, ramps and falling stones without ever thinking about forces. By the end of the lecture you will see that energy is not a substance but a number, worked out by many different formulas, whose total never changes.

:::tip You need from earlier
- Work, kinetic energy and potential energy, $mgh$ and $\tfrac12mv^2$ (Class 9 Science, Work and Energy; Class 11 Physics, Work, Energy and Power)
- Equations of motion, $v^2 = u^2 + 2as$ (Class 11 Physics, Motion in a Straight Line)
- The lever rule and simple machines (Class 9 Science; Class 11 Physics, System of Particles)
- Mass–energy, $E = mc^2$ (Class 12 Physics, Nuclei; Lectures 2 and 3)
:::

## 4-1 · What is energy?

Imagine you want to check that no money ever leaves a house. Some is in a wallet you can count directly. Some is in a bank account, and you only see it on a statement. Some has been lent to a neighbour, some is hidden in coin jars, some sits as a deposit with the electricity company. You cannot see all of it at once, but for each hiding place there is a rule for working out how much is there. Add up every place and the total stays the same day after day. The day it seems to drop, you have not found a new loss; you have found a new hiding place.

That is exactly how physicists treat energy. There is a number we can calculate for a moving body, another for a raised body, another for a stretched spring, another for a warm gas, another for the atoms in a fuel, and so on. **[[Conservation of energy]]** says that when you add all these numbers for a closed system, the sum does not change, whatever happens inside. The law is abstract: it does not tell you what energy looks like or what it is made of. It is a rule about a total.

:::formula Conservation of energy
$E_\text{total} = \text{KE} + \text{PE} + \text{heat} + \ldots = \text{constant}$

Closed system only: nothing flows in or out. Each form has its own formula.
:::

Why is such an abstract law useful? Because it lets you skip the details. If you know the total at the start and all the forms but one at the end, the last one is fixed. You never have to follow the motion step by step.

```ng-explain
id: l04-hidden-places
prompt: In three lines, explain why physicists say energy is "a number we calculate" rather than "a thing we can see".
lines: 3
```

**In one breath:** [[energy]] is a number with many different formulas, one for each form; add them all for a closed system and the total never changes. When the total seems to change, a form has been missed.

## 4-2 · Gravitational potential energy

Feynman's first example is the energy of height. Think of machines that lift one weight by letting another one fall: a seesaw, a pulley, a ramp, a jack. Here is the key idea. Suppose a machine works without friction, so that it can be run backwards just as easily as forwards. Call it a **[[reversible machine]]**. Can any machine lift a weight higher than a reversible one does, with the same falling weight?

No. If some machine could, you could use it to lift a weight extra high, then run the reversible machine backwards to bring everything back to the start, and you would have a weight sitting higher than before for free. Repeat it, and you have lifted weights forever with no fuel: a **[[perpetual motion machine]]**. Nobody has ever built one, and we take it as a law that none can be built. So every machine does at most as well as a reversible one, and all reversible machines do exactly the same.

```ng-steps
id: l04-no-free-lift
title: Why no machine beats a reversible one
step: **Suppose** machine A lifts a weight higher than reversible machine B would, using the same falling weight.
step: **Run A forwards:** the weight goes up extra high.
step: **Run B backwards:** it lowers that weight just enough to lift the falling weight back to where it started.
step: **Look at the end:** everything is back at the start, except the weight is left a little higher. Height has appeared from nothing.
step: **Repeat for ever:** that is perpetual motion, which never happens. So A cannot exist: no machine beats a reversible one.
```

What does a reversible machine actually achieve? Out of this argument comes a simple rule: **weight × height** adds up to the same total before and after. If 2 N falls by 1 m, a reversible machine can lift 1 N by 2 m, or 4 N by half a metre, but no more. This total, weight times height, is the **[[gravitational potential energy]]**. Near the Earth's surface, the weight of mass $m$ is $mg$:

:::formula Gravitational potential energy
$\text{PE} = mgh$

$h$ measured from any level you choose; only changes in PE matter. $g = 9.8$ m/s².
:::

Here is the rule at work on a [[lever]]. A 2 kg load sits 1 m from the pivot and a 1 kg load 2 m from it on the other side. Tip the lever: the near end moves half as far as the far end. When the 2 kg rises by $h$, the 1 kg falls by $2h$, and $2 \times h = 1 \times 2h$. Weight × height is unchanged, so the lever balances, and the familiar lever law drops out of energy alone.

```ng-figure
id: l04-lever
title: A balanced lever, seen through energy
svg:
<svg viewBox="0 0 330 185" role="img" aria-label="A lever on a pivot with a 2 kilogram load 1 metre from the pivot on the left and a 1 kilogram load 2 metres from it on the right; a dashed tilted beam shows the left end rising by h while the right end falls by 2h" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,100 H285" stroke-width="4"/>
<path d="M120,100 L106,130 L134,130 Z" fill="currentColor" fill-opacity="0.15"/>
<path d="M90,130 H150" stroke-width="2"/>
<rect x="30" y="72" width="30" height="28" class="uf" stroke="none"/>
<rect x="260" y="82" width="20" height="18" class="uf" fill-opacity="0.6" stroke="none"/>
<path d="M45,85 L270,130" class="u" stroke-dasharray="5 4"/>
<path d="M18,100 V80 M14,86 L18,80 L22,86" stroke="#E0B400" stroke-width="2"/>
<path d="M298,100 V130 M294,124 L298,130 L302,124" stroke="#E0B400" stroke-width="2"/>
<path d="M45,158 H118 M122,158 H270" stroke-width="1"/>
<path d="M45,152 V164 M120,152 V164 M270,152 V164" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="45" y="60" text-anchor="middle">2 kg</text>
<text x="270" y="66" text-anchor="middle">1 kg</text>
<text x="10" y="74">h</text>
<text x="306" y="120">2h</text>
<text x="150" y="128">pivot</text>
<text x="82" y="178" text-anchor="middle">1 m</text>
<text x="195" y="178" text-anchor="middle">2 m</text>
</g>
</svg>
caption: Our sketch: when the lever tips, the 2 kg load rises by h while the 1 kg load falls by 2h, so weight × height stays the same and the lever balances.
part: 45, 86 | Heavy load, short arm | 2 kg at 1 m: rises by h when the lever tips.
part: 270, 91 | Light load, long arm | 1 kg at 2 m: falls by 2h, twice as far.
part: 116, 118 | Pivot | The fixed point; each end moves in proportion to its distance from it.
part: 200, 116 | Tipped position | Dashed beam: weight × height before = weight × height after.
```

```ng-draw
id: l04-draw-lever
title: Draw the lever and mark h and 2h
svg: ref: notes#l04-lever
time: 3
```

```ng-numerical
id: l04-lever-balance
title: Balance a lever with energy
question: A load of {{W}} N sits {{a}} m from the pivot of a lever. What load placed {{b}} m from the pivot on the other side balances it?
var: W | 100 | 600 | 50
var: a | 0.5 | 1.5 | 0.25
var: b | 2 | 4 | 0.5
answer: W*a/b
unit: N
dp: 1
tol: 2
step: Tip the lever: the ends move in the ratio of their distances, $h_1 : h_2 = {{a}} : {{b}}$
step: Weight × height is unchanged: $W_2 h_2 = W h_1$, so $W_2 = W\dfrac{a}{b} = {{W}}\times\dfrac{ {{a}} }{ {{b}} }$
step: $W_2 =$ **{{W*a/b:1}} N**
```

The same rule works for a ramp, with no talk of components of forces. Push a load of weight $W$ slowly up a smooth ramp of length $L$ that rises a height $h$. The work you do, $F \times L$, must equal the gain in weight × height, $W \times h$. So $F = W h/L$: a ramp ten metres long that rises two metres lets you move a load with one fifth of its weight.

```ng-figure
id: l04-ramp
title: A smooth ramp trades distance for force
svg:
<svg viewBox="0 0 340 160" role="img" aria-label="A ramp 10 metres long rising 2 metres; a block on the ramp is pulled up the slope by a force one fifth of its weight" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,130 L285,130 L285,78 Z" fill="currentColor" fill-opacity="0.08"/>
<g transform="translate(157,104) rotate(-11.5)"><rect x="-14" y="-24" width="28" height="24" class="uf" stroke="none"/></g>
<path d="M172,96 L228,85 M220,83 L228,85 L222,91" stroke="#E0B400" stroke-width="2.2"/>
<g fill="currentColor" stroke="none">
<text x="92" y="100" text-anchor="middle">L = 10 m</text>
<text x="300" y="122">h = 2 m</text>
<text x="240" y="70" text-anchor="middle">F = W/5</text>
</g>
</svg>
caption: Our sketch: pulling the block 10 m along the ramp raises it only 2 m, so the force needed is 2/10 of its weight.
part: 157, 98 | Load of weight W | Rises by h as it slides a length L along the ramp.
part: 80, 120 | Ramp length L | Your force acts over this long distance.
part: 285, 95 | Height h | Gain in PE is W × h.
part: 205, 90 | Pulling force F | F × L = W × h, so F = Wh/L.
```

```ng-mnemonic
id: l04-no-free-lift-trick
title: The reversible machine rule
trick: **No free lunch, no free lift**
meaning: No machine lifts more **weight × height** than a frictionless, reversible one; anything more would be perpetual motion.
prompt: What limits how much any machine can lift with a given falling weight?
```

**In one breath:** because perpetual motion is impossible, no machine beats a reversible one, and for a reversible machine weight × height is conserved. That conserved total, $mgh$, is gravitational potential energy, and it gives the lever and ramp rules with no forces drawn.

## 4-3 · Kinetic energy

Drop a stone. Its height, and so its potential energy, falls. Where does the energy go? Into motion. The faster the stone moves, the more **[[kinetic energy]]** it has, and the two always add up to the same total. We can find the formula for kinetic energy from what we already know, but first let us use it.

:::formula Kinetic energy
$\text{KE} = \tfrac12 mv^2$

$v$ in m/s, $m$ in kg, KE in joules. Doubling the speed makes four times the energy.
:::

Easy example: a 2 kg coconut falls from rest through 5 m. Its PE drops by $mgh = 2 \times 9.8 \times 5 = 98$ J, so its KE at the bottom is 98 J, and $\tfrac12 \times 2 \times v^2 = 98$ gives $v = 9.9$ m/s. The mass cancels in the end: every body dropped from 5 m arrives at the same speed, as Galileo found.

```ng-graph
id: l04-energy-height
title: Potential and kinetic energy as a stone falls
x: distance fallen (m) | 0 | 20
y: energy (J) | 0 | 2000
curve: PE | max(0, m*9.8*(H - x))
curve: KE | m*9.8*min(x, H)
curve: total | m*9.8*H
slider: m | mass $m$ (kg) | 1 | 10 | 1 | 5
slider: H | starting height $H$ (m) | 5 | 20 | 1 | 20
preset: 5 kg from 20 m | m=5, H=20
preset: 10 kg from 10 m | m=10, H=10
note: PE falls in a straight line and KE rises in a straight line; at every height their sum is the flat total line.
```

Now the derivation, which explains where $\tfrac12mv^2$ comes from. It uses only the motion of a falling body.

```ng-derive
id: l04-derive-ke
title: Show that kinetic energy is ½mv²
prompt: A body of mass $m$ falls from rest through a height $h$ with acceleration $g$. Use the equation of motion and conservation of energy to show that the energy of motion it has gained is $\tfrac12mv^2$.
time: 5
check: From rest with acceleration $g$: $v^2 = 2gh$ | 1
check: So $h = v^2/2g$ | 1
check: PE lost $= mgh = mg \cdot v^2/2g$ | 1
check: This equals the KE gained: $\text{KE} = \tfrac12 mv^2$ | 1
```

A swinging pendulum shows the same trade back and forth: at the top of each swing all the energy is potential, at the bottom all is kinetic, and in between it is shared. Feynman adds a warning: $\tfrac12mv^2$ is only an approximation. It is excellent at everyday speeds but fails near the speed of light, where the correct formula comes from relativity.

```ng-numerical
id: l04-fall-speed
title: How fast does it land?
question: A ball is dropped from rest from a height of {{h}} m. Ignoring air, how fast is it moving just before it lands? ($g = 9.8$ m/s²)
var: h | 2 | 45 | 1
answer: sqrt(2*9.8*h)
unit: m/s
dp: 1
tol: 2
step: PE lost = KE gained: $mgh = \tfrac12mv^2$, so $v = \sqrt{2gh}$
step: $v = \sqrt{2\times9.8\times{{h}}} = \sqrt{ {{2*9.8*h:1}} }$
step: $v =$ **{{sqrt(2*9.8*h):1}} m/s**
```

```ng-compare
id: l04-pe-vs-ke
title: Potential energy vs kinetic energy
cols: Potential energy (gravity) | Kinetic energy
row: Depends on | height $h$ | speed $v$
row: Formula | $mgh$ | $\tfrac12mv^2$
row: Zero when | at the level you choose as zero | the body is at rest
row: Can it be negative? | yes, below the zero level | never
row: Falling body | decreases | increases by the same amount
```

**In one breath:** as a body falls, potential energy turns into kinetic energy, $\tfrac12mv^2$, and the sum stays fixed; from $v^2 = 2gh$ the formula follows at once. It is an everyday-speed approximation that relativity corrects.

## 4-4 · Other forms of energy

Height and motion are only two of the hiding places. Stretch a spring and it stores **[[elastic potential energy]]**, $\tfrac12kx^2$. Rub your hands and they warm up: kinetic energy has become **[[thermal energy]]**, which from Lecture 1 is just the random jiggling of atoms, kinetic energy on a tiny scale. Burn fuel and you release **[[chemical energy]]**, which is really electrical energy stored in the way atoms are arranged. Light from the Sun carries **[[radiant energy]]**. Nuclei hold nuclear energy, and in Lecture 3 we saw that mass itself is a form of energy, **[[mass-energy]]**, $E = mc^2$.

:::formula Elastic potential energy of a spring
$\text{PE} = \tfrac12 kx^2$

$k$ = spring constant (N/m), $x$ = stretch from the natural length (m).
:::

```ng-numerical
id: l04-spring
title: Energy in a stretched spring
question: A spring of constant {{k}} N/m is stretched {{x}} cm. How much energy does it store?
var: k | 100 | 800 | 50
var: x | 2 | 15 | 1
answer: 0.5*k*(x/100)^2
unit: J
dp: 3
tol: 2
step: Convert: $x = {{x}}$ cm $= {{x/100}}$ m
step: $\text{PE} = \tfrac12kx^2 = \tfrac12\times{{k}}\times({{x/100}})^2$
step: $\text{PE} =$ **{{0.5*k*(x/100)^2:3}} J**
```

:::formula Mass–energy
$E = mc^2$

$c = 3.00\times10^8$ m/s: one gram of mass is $9\times10^{13}$ J.
:::

```ng-mnemonic
id: l04-forms-of-energy
title: Nine forms of energy
trick: **G**ood **K**ids **S**hare **H**ot **C**hai; **E**very **R**elative **M**ust **N**od
meaning: **G**ravitational, **K**inetic, **S**pring (elastic), **H**eat (thermal), **C**hemical, **E**lectrical, **R**adiant, **M**ass, **N**uclear.
prompt: List nine forms of energy.
```

Here is the strange part. We have formulas for every form, yet nobody can say what energy *is*. There are no little blobs of it. It is simply a quantity that stays constant, like the money total in a house with many hiding places. Physics has a handful of such **[[conserved quantities|conserved-quantity]]**: energy, [[momentum]], **[[angular momentum]]**, **[[electric charge]]**, and the counts of two families of particles, the heavy **[[baryons|baryon]]** (protons and neutrons are examples) and the light **[[leptons|lepton]]** (the electron is one).

```ng-mnemonic
id: l04-conserved-list
title: The conserved quantities
trick: **E**very **M**onday, **A**unty **C**ounts **B**angles **L**ightly
meaning: **E**nergy, **M**omentum, **A**ngular momentum, **C**harge, **B**aryon number, **L**epton number.
prompt: Name six conserved quantities.
```

If energy is never lost, why do people worry about energy shortages? Because energy can be conserved and still be useless. The ocean holds an enormous amount of thermal energy, but we cannot run a ship on it unless there is something colder to let the heat flow into. What runs out is energy in a usable form, such as concentrated fuel; the total stays, spread thinner as heat. Lecture 44 on thermodynamics makes this exact.

How much is food energy worth in physics terms? Here is a Feynman-style estimate.

:::skeleton Estimate: how high can a banana lift you?
**Given:** a banana gives about 100 kcal $\approx 4.2\times10^5$ J; your mass about 60 kg; muscles turn about 25 % of food energy into work.<br>
**To find:** the useful work $W$ and the height $h$ you could climb on one banana.

$$W = 0.25\times4.2\times10^5$$

$$W \approx 1.05\times10^5\ \text{J}$$

$$h = \frac{W}{mg} = \frac{1.05\times10^5}{60\times9.8}$$

$$\boxed{h \approx 180\ \text{m}}$$

About sixty floors of stairs. With perfect muscles it would be about 700 m.
:::

```ng-numerical
id: l04-food-climb
title: Climbing on a snack
question: A snack gives {{E}} kcal (1 kcal = 4184 J). Your muscles turn {{p}} % of it into work. How many metres could a 60 kg person climb on it? ($g = 9.8$ m/s²)
var: E | 50 | 300 | 25
var: p | 20 | 30 | 5
let: W = E*4184*p/100
answer: W/(60*9.8)
unit: m
dp: 0
tol: 2
step: Useful work $= {{E}}\times4184\times{{p/100}} = {{W:0}}$ J
step: $h = \dfrac{W}{mg} = \dfrac{ {{W:0}} }{60\times9.8}$
step: $h \approx$ **{{W/(60*9.8):0}} m**
```

```ng-fill
id: l04-forms-table
title: Where the energy hides
cols: Form | Formula or picture | Example
row: Gravitational | [[$mgh$]] | water behind a dam
row: Kinetic | $\tfrac12mv^2$ | [[a moving cricket ball]]
row: Elastic | [[$\tfrac12kx^2$]] | a drawn bowstring
row: Thermal | [[random jiggling of atoms]] | hot tea
row: Mass | [[$mc^2$]] | the Sun losing mass as it shines
```

:::tip Where Feynman goes next
Lectures 13 and 14 make potential energy precise with work and force fields; Lecture 10 does the same job for momentum; Lecture 16 gives the relativistic energy that corrects $\tfrac12mv^2$; Lectures 44 and 45 explain why heat cannot all be turned back into work.
:::

**In one breath:** energy also hides in springs, heat, chemical bonds, light, nuclei and mass itself, and conservation holds for the total. Nobody knows what energy "is"; it is one of a few conserved numbers, and what runs out is energy in a usable form.

## Explain it to a friend

Feynman's test of understanding: can you explain it simply to someone who has not studied it? Close the app and do this on paper first.

```ng-explain
id: l04-explain-to-a-friend
prompt: Explain to a friend in Class 9, in six lines and without formulas, (a) what it means that energy is conserved, (b) why a seesaw can balance a heavy child against a light one, and (c) why we can still "run out of energy" if energy is never lost.
lines: 6
answer: (a) Energy has many forms, height, motion, heat, chemical and more; add them all up and the total never changes, it only moves from form to form. (b) When the seesaw tips, the end nearer the pivot moves less, so the heavy child rises a little while the light child falls further; weight times height is the same on both sides. (c) What runs out is energy in a useful, concentrated form like fuel; after use it is still there, but spread out as warmth we cannot use.
```

**In one breath:** energy is a single number with many formulas whose total never changes; that one rule explains levers, ramps, falling bodies and the forms of energy, even though nobody can say what energy is.
