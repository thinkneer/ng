# Ch 4 · Laws of Motion

Chapters 2 and 3 described motion. This one asks for its cause, with two questions that solve every problem here: **who pushes on it, and what is left over when all the pushes are added?** If nothing is left over, the velocity stays. If something is left over, the velocity changes that way.

:::tip You need from earlier
- **Adding and splitting arrows** (Chapter 3).
- **v = v₀ + at and its partners** (Chapter 2).
- **a = v²/R towards the centre** (Chapter 3).
- **Slope and area of a graph** (Chapter 2).
:::

*Read alongside [NCERT Physics Part I, Chapter 4](https://ncert.nic.in/textbook/pdf/keph104.pdf). Gold is always what is left over: the net force. As in the book's exercises, g = 10 m s⁻².*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 230" role="img" aria-label="Six puzzles: a truck and a fly, a scale in a lift, a box that does not move, a horse and cart, a bag on a line, a wet bend" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="19" cy="19" r="9" fill="currentColor" stroke="none"/><text x="19" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><path d="M16,83.3L17,78.3L27.4,77.4L33.7,72.4L52.4,72.4L58.6,77.7L67,79L68,83.3Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="26.4" cy="86.4" r="3.6" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><circle cx="57.6" cy="86.4" r="3.6" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><path d="M12,90L104,90" stroke-width="1.2"/><circle cx="84" cy="72" r="2.6" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><path d="M82,70q-6,-8 0,-8M85,70q6,-8 1,-8" stroke-width="1"/><text x="64" y="36" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">who is hit</text><text x="64" y="49" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">harder?</text><rect x="118" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="131" cy="19" r="9" fill="currentColor" stroke="none"/><text x="131" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><rect x="152" y="28" width="42" height="64" rx="3" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.1"/><rect x="162" y="86" width="22" height="5" rx="1" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.8"/><circle cx="173" cy="46" r="4" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M173,49.9L173,66.2" stroke-width="2"/><path d="M173,66.2L168.6,86" stroke-width="2"/><path d="M173,66.2L177.4,86" stroke-width="2"/><path d="M173,28L173,14" stroke-width="1.2"/><path d="M208,82L208,47.4" stroke-width="2.4"/><path d="M208,42L212.1,51L203.9,51Z" stroke="none" fill="currentColor"/><text x="172" y="106" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">steady: more?</text><rect x="230" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="243" cy="19" r="9" fill="currentColor" stroke="none"/><text x="243" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><path d="M238,90L328,90" stroke-width="1.2"/><rect x="278" y="50" width="42" height="40" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="265.5" cy="48.1" r="4.1" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M265.5,52.3L259.2,69.3" stroke-width="2"/><path d="M259.2,69.3L249.4,90" stroke-width="2"/><path d="M259.2,69.3L258.6,90" stroke-width="2"/><path d="M263.2,54.1L278,60" stroke-width="2"/><text x="288" y="26" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">100 N push,</text><text x="288" y="39" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">friction = ?</text><text x="299" y="74" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">stuck</text><rect x="6" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="19" cy="131" r="9" fill="currentColor" stroke="none"/><text x="19" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><path d="M14,202L104,202" stroke-width="1.2"/><rect x="16" y="174" width="36" height="18" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="24" cy="196" r="6" stroke-width="1.2"/><circle cx="44" cy="196" r="6" stroke-width="1.2"/><path d="M58,184L74.6,184" stroke-width="2"/><path d="M80,184L71,188.1L71,179.9Z" stroke="none" fill="currentColor"/><path d="M98,168L81.4,168" stroke-width="2"/><path d="M76,168L85,163.9L85,172.1Z" stroke="none" fill="currentColor"/><text x="68" y="146" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+F and −F:</text><text x="62" y="218" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">why does it go?</text><rect x="118" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="131" cy="131" r="9" fill="currentColor" stroke="none"/><text x="131" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><path d="M130,148L130,208" stroke-width="2"/><path d="M212,148L212,208" stroke-width="2"/><path d="M130,156L171,166" stroke-width="1.6"/><path d="M171,166L212,156" stroke-width="1.6"/><path d="M156,172L186,172L191,194L151,194Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><path d="M171,166L171,172" stroke-width="1.2"/><text x="171" y="187" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">10 kg</text><text x="180" y="140" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">pull it level?</text><text x="171" y="218" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">how hard?</text><rect x="230" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="243" cy="131" r="9" fill="currentColor" stroke="none"/><text x="243" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><path d="M242,212V192Q242,152 282,152H328" stroke-width="1.2"/><path d="M270,212V198Q270,178 290,178H328" stroke-width="1.2"/><g transform="rotate(-45 258 169)"><rect x="247" y="163" width="22" height="12" rx="3" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/></g><text x="302" y="196" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">wet: ¼</text><text x="302" y="210" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">the grip</text><text x="294" y="140" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">how fast?</text>
</svg>
<figcaption>Six puzzles. Guess first.</figcaption>
</figure>

1. A truck hits a fly. Which of the two feels the larger force?
2. You stand on a scale in a lift that goes up at a **steady** speed. Does it show more than usual?
3. You push a heavy box with 100 N and it does not move. How large is the friction?
4. A horse pulls a cart, and the cart pulls back just as hard. Why do they move at all?
5. A 10 kg bag hangs in the middle of a line. How hard must you pull to make the line almost level?
6. Rain leaves a road with a quarter of its grip. What happens to the safe speed in a bend?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The section “The six puzzles, answered” returns to all of them.
```

**In one breath:** Who pushes, and what is left over?

## Every push has a pusher

<figure class="fig" id="kinds">
<svg viewBox="0 0 340 130" role="img" aria-label="A foot pushes a ball by touching it; the Earth pulls a stone and a magnet pulls a nail from a distance" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M8,100L108,100" stroke-width="1.6"/><path d="M10,106L16,100M22,106L28,100M34,106L40,100M46,106L52,100M58,106L64,100M70,106L76,100M82,106L88,100M94,106L100,100" stroke-width="0.7"/><circle cx="62" cy="84" r="14" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M10,50L28,84L44,88L46,96L20,96" stroke-width="2"/><path d="M78,84L98.6,84" stroke-width="2.4"/><path d="M104,84L95,88L95,80Z" stroke="none" fill="currentColor"/><text x="56" y="122" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">touch</text><path d="M118,14L118,112" stroke-width="0.8" stroke-dasharray="2 4"/><circle cx="170" cy="34" r="9" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M170,46L170,76.6" stroke-width="2.4"/><path d="M170,82L165.9,73L174.1,73Z" stroke="none" fill="currentColor"/><path d="M130,110Q170,86 210,110" stroke-width="1.6"/><text x="170" y="122" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">distance</text><path d="M224,14L224,112" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M282,42L258,42L248,52L248,76L258,86L282,86L282,74L262,74L260,70L260,58L262,54L282,54Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M312,52L312,76" stroke-width="2.6"/><path d="M307,52L317,52" stroke-width="2"/><path d="M306,64L293.4,64" stroke-width="2.4"/><path d="M288,64L297,60L297,68Z" stroke="none" fill="currentColor"/><text x="280" y="122" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">distance</text>
</svg>
<figcaption>Some forces need touch. Gravity and magnetism reach across a distance.</figcaption>
</figure>

A **[[force]]** is a push or a pull **on** one body **by** another. If you cannot name the other body, the force is not there.

**[[Contact forces|contact-force]]** need touch: a kick, the floor, a rope, friction, air. Gravity, electric and magnetic forces act **at a distance**.

```ng-fill
id: by-whom
title: On what, by what?
cols: Force | on … by …
row: Weight of a stone | [[on the stone by the Earth]]
row: A swimmer’s push backwards | [[on the water by the hand]]
row: Drag on a falling drop | [[on the drop by the air]]
row: A nail jumps to a magnet | [[on the nail by the magnet]]
```

**In one breath:** Write every force as “on A by B”.

## Why does the toy car stop?

<figure class="fig" id="stop">
<svg viewBox="0 0 340 150" role="img" aria-label="A toy car pulled at steady speed: pull and friction cancel. Released, only friction is left and the car slows down" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M10,104L160,104" stroke-width="1.6"/><path d="M12,110L18,104M24,110L30,104M36,110L42,104M48,110L54,104M60,110L66,104M72,110L78,104M84,110L90,104M96,110L102,104M108,110L114,104M120,110L126,104M132,110L138,104M144,110L150,104" stroke-width="0.7"/><path d="M48,96.2L49.3,90.1L62.1,88.9L69.8,82.8L92.8,82.8L100.5,89.3L110.7,90.9L112,96.2Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="60.8" cy="99.5" r="4.5" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><circle cx="99.2" cy="99.5" r="4.5" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><path d="M114,92L148.6,92" stroke-width="2.4"/><path d="M154,92L145,96L145,88Z" stroke="none" fill="currentColor"/><path d="M46,92L13.4,92" stroke-width="2.4"/><path d="M8,92L17,88L17,96Z" stroke="none" fill="currentColor"/><text x="140" y="80" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">pull</text><text x="26" y="80" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">friction</text><text x="84" y="34" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">steady speed</text><text x="84" y="50" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">left over: 0</text><path d="M172,20L172,130" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M182,104L332,104" stroke-width="1.6"/><path d="M184,110L190,104M196,110L202,104M208,110L214,104M220,110L226,104M232,110L238,104M244,110L250,104M256,110L262,104M268,110L274,104M280,110L286,104M292,110L298,104M304,110L310,104M316,110L322,104" stroke-width="0.7"/><path d="M232,96.2L233.3,90.1L246.1,88.9L253.8,82.8L276.8,82.8L284.5,89.3L294.7,90.9L296,96.2Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="244.8" cy="99.5" r="4.5" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><circle cx="283.2" cy="99.5" r="4.5" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><path d="M230,92L197.4,92" stroke-width="3" stroke="#E0B400"/><path d="M192,92L201,88L201,96Z" stroke="none" fill="#E0B400"/><text x="206" y="80" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">friction</text><text x="262" y="34" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">let go: slower</text><text x="262" y="50" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">left over: friction</text><text x="172" y="144" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">Same car, same floor.</text>
</svg>
<figcaption>Left: two pushes, nothing left over. Right: only friction is left.</figcaption>
</figure>

Let go of the string and a toy car stops. Aristotle concluded that motion **needs** a force. A natural guess, and wrong.

The car does not stop because the pull has ended. It stops because **[[friction]]** is still there. While you pulled at a steady speed, pull and friction added up to zero.

```ng-explain
id: aristotle-check
prompt: A car keeps a steady 60 km/h on a level road with the engine running. What is the net force on it, and what is the engine for?
lines: 2
answer: Zero. The forward push only cancels friction and air drag.
```

**In one breath:** Force is not needed for motion, only to cancel friction.

## Galileo takes friction away

```ng-steps
id: slopes
title: Two slopes and one thought
svg:
<svg viewBox="0 0 340 160" role="img" aria-label="A ball rolls down one slope and climbs a second one to the same height; the flatter the second slope, the longer the way" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><path d="M20,30L100,130" stroke-width="1.8"/><path d="M100,130L116,130" stroke-width="1.8"/><circle cx="28" cy="28" r="7" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M20,36L330,36" stroke-width="1" stroke-dasharray="3 4"/><text x="300" y="28" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">same height</text><path d="M116,130L160,36" stroke-width="1.8"/><circle cx="160" cy="36" r="3" fill="currentColor" stroke="none"/></g><g data-step="2"><path d="M116,130L224,36" stroke-width="1.6" class="u"/><circle cx="224" cy="36" r="3" fill="currentColor" stroke="none"/></g><g data-step="3"><path d="M116,130L312,36" stroke-width="1.6" class="u"/><circle cx="312" cy="36" r="3" fill="currentColor" stroke="none"/></g><g data-step="4"><path d="M116,130H318" stroke-width="3" stroke="#E0B400"/><path d="M290,130L324.6,130" stroke-width="3" stroke="#E0B400"/><path d="M330,130L321,134.1L321,126Z" stroke="none" fill="#E0B400"/><text x="236" y="150" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">level: never stops</text></g>
</svg>
step: A ball runs down a smooth slope and climbs the next one to the **same height**.
step: Make the second slope flatter. Same height, but a longer way.
step: Flatter still: longer still.
step: **Now make it level.** The height is never reached, so the ball never stops.
```

So **rest and steady motion in a straight line are the same thing** to nature: in both, nothing is left over. The unwillingness of a body to change its velocity is its **[[inertia]]**.

```ng-explain
id: galileo-check
prompt: Down a slope a ball speeds up, up a slope it slows down. What must it do on a level, smooth floor, and why?
lines: 2
answer: Neither: the level floor lies between the two, so the velocity stays constant.
```

**In one breath:** Without friction, moving things simply go on.

## Newton’s first law

:::formula First law of motion
A body stays at rest or in uniform motion in a straight line **unless a net external force acts on it**.

If $\vec F_{\text{net}}=0$, then $\vec a=0$.
:::

It works both ways. No [[net force|net-force]]: no acceleration. No acceleration: no net force, even if you do not know the single forces.

An astronaut leaves a ship that accelerates at 100 m s⁻². At that moment the astronaut’s own acceleration is **zero**: nobody pushes any more.

```ng-mnemonic
id: rest-steady
title: What does a body do when left alone?
trick: **R**est stays **R**est, **S**teady stays **S**traight
meaning: With no net force the velocity does not change: neither its size nor its direction.
prompt: The net force on a moving body becomes zero. What does it do?
```

```ng-fill
id: net-zero
title: Is the net force zero?
cols: Body | Net force
row: a kite held still in the sky | [[zero]]
row: a car turning at steady speed | [[not zero: the direction changes]]
row: a drop falling at steady speed | [[zero]]
row: a ball at the top of its flight | [[its weight, down]]
```

**In one breath:** No net force, no change of velocity.

## A book lies still

```ng-figure
id: book
title: The two forces on a book
svg:
<svg viewBox="0 0 340 190" role="img" aria-label="A book at rest on a table: weight W down, normal force R up, equal in size" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M50,120L290,120" stroke-width="2"/><path d="M70,120L70,176" stroke-width="2"/><path d="M270,120L270,176" stroke-width="2"/><rect x="120" y="98" width="100" height="22" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="170" cy="109" r="3" fill="currentColor" stroke="none"/><path d="M170,109L170,164.6" stroke-width="2.4"/><path d="M170,170L165.9,161L174.1,161Z" stroke="none" fill="currentColor"/><path d="M170,109L170,53.4" stroke-width="2.4" class="u"/><path d="M170,48L174.1,57L165.9,57Z" stroke="none" class="uf" fill="currentColor"/><text x="182" y="56" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">R by the table</text><text x="182" y="174" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">W by Earth</text><text x="60" y="40" font-size="12" text-anchor="start" fill="currentColor" stroke="none">at rest:</text><text x="60" y="56" font-size="12" text-anchor="start" fill="currentColor" stroke="none">left over = 0</text>
</svg>
caption: The Earth pulls down, the table pushes up.
part: 170, 82 | Normal force R | A push by the table. It adjusts itself to what is needed.
part: 170, 146 | Weight W | The pull of the Earth, mg.
part: 132, 109 | The book | It is at rest, so R and W must add up to zero.
```

The push of a surface, at right angles to it, is the **[[normal force|normal-force]]**.

:::tip Which way does the reasoning go?
Not: “R = W, so the book rests.” But: “the book **is seen** at rest, so by the first law R = W.” In an accelerating lift R and W differ.
:::

```ng-explain
id: book-check
prompt: You press down on the book (weight 8 N) with 5 N. How large is the normal force now?
lines: 1
answer: 13 N. The book is still at rest, so R must balance both.
```

**In one breath:** Rest tells you that the forces cancel, not the other way round.

## In the bus

<figure class="fig" id="bus">
<svg viewBox="0 0 340 172" role="img" aria-label="In a starting bus the passenger falls backwards, in a braking bus forwards" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="12" y="30" width="146" height="86" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.08"/><path d="M10,126L160,126" stroke-width="1.6"/><path d="M12,132L18,126M24,132L30,126M36,132L42,126M48,132L54,126M60,132L66,126M72,132L78,126M84,132L90,126M96,132L102,126M108,132L114,126M120,132L126,126M132,132L138,126M144,132L150,126" stroke-width="0.7"/><circle cx="42" cy="118" r="9" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><circle cx="128" cy="118" r="9" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><circle cx="67" cy="53.4" r="5.4" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M67,58.8L76.9,81" stroke-width="2"/><path d="M76.9,81L79,108" stroke-width="2"/><path d="M76.9,81L91,108" stroke-width="2"/><path d="M20,108L150,108" stroke-width="1"/><path d="M100,44L140.6,44" stroke-width="3" stroke="#E0B400"/><path d="M146,44L137,48L137,40Z" stroke="none" fill="#E0B400"/><text x="85" y="150" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">bus starts</text><text x="85" y="166" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">body stays behind</text><rect x="182" y="30" width="146" height="86" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.08"/><path d="M180,126L330,126" stroke-width="1.6"/><path d="M182,132L188,126M194,132L200,126M206,132L212,126M218,132L224,126M230,132L236,126M242,132L248,126M254,132L260,126M266,132L272,126M278,132L284,126M290,132L296,126M302,132L308,126M314,132L320,126" stroke-width="0.7"/><circle cx="212" cy="118" r="9" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><circle cx="298" cy="118" r="9" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><circle cx="273" cy="53.4" r="5.4" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M273,58.8L263.1,81" stroke-width="2"/><path d="M263.1,81L249,108" stroke-width="2"/><path d="M263.1,81L261,108" stroke-width="2"/><path d="M190,108L320,108" stroke-width="1"/><path d="M240,44L199.4,44" stroke-width="3" stroke="#E0B400"/><path d="M194,44L203,40L203,48Z" stroke="none" fill="#E0B400"/><text x="255" y="150" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">bus brakes</text><text x="255" y="166" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">body goes on</text>
</svg>
<figcaption>Gold: the net force on the bus. The feet go with the floor, the body lags.</figcaption>
</figure>

The bus starts. Friction takes your **feet** along, but nothing yet pulls the rest of you: it stays where it was, and seems to fall backwards. When the bus brakes, the body goes on. Nobody pushed it.

A headrest does the same job for the head when a car is hit from behind: without it the body goes forward and the head stays, and the neck has to pull it along.

```ng-video
id: video-cloth
title: INERTIA tablecloth tug
youtube: https://www.youtube.com/watch?v=f3FDidsjJnA
channel: PHYSICSstudentsISU
note: Then write two lines: which force acts on the dishes, on them by what, and why is its effect so small?
```

```ng-explain
id: bus-check
prompt: Dust flies out of a carpet when you beat it. Explain with inertia.
lines: 2
answer: The carpet is pushed away suddenly. The dust is hardly pulled along and stays where it was, so the two separate.
```

**In one breath:** The part that is not pushed keeps its old velocity.

## How hard is it to stop?

A cricket ball at 30 m s⁻¹ hurts, and so does a slow cart full of bricks. Mass counts and velocity counts:

:::formula Momentum
$$\vec p=m\vec v$$

Unit: kg m s⁻¹. A vector, along the velocity.
:::

```ng-video
id: video-momentum
title: Introduction to momentum | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=fV1OneBHtyI
channel: Khan Academy India - English
note: Then estimate your own momentum when you run, and that of a bus at 36 km/h.
```

```ng-numerical
id: p-num
title: Runner or ball?
question: At what speed would a {{m}} kg child have the momentum of a 0.16 kg cricket ball at {{v}} m s⁻¹?
var: m | 20 | 40 | 4
var: v | 20 | 40 | 5
answer: 0.16*v/m
unit: m s⁻¹
dp: 3
tol: 2
step: Ball: $p=0.16\times{{v}}={{0.16*v:2}}$ kg m s⁻¹
step: Child: $v=\dfrac{ {{0.16*v:2}} }{ {{m}} }=$ **{{0.16*v/m:3}} m s⁻¹**
```

**In one breath:** [[Momentum]] is mass times velocity, and has a direction.

## Same push, same time

<figure class="fig" id="same">
<svg viewBox="0 0 340 176" role="img" aria-label="The same force for the same time on 1 kg and on 3 kg: speeds 6 and 2, equal momentum 6" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M10,74L330,74" stroke-width="1.6"/><path d="M12,80L18,74M24,80L30,74M36,80L42,74M48,80L54,74M60,80L66,74M72,80L78,74M84,80L90,74M96,80L102,74M108,80L114,74M120,80L126,74M132,80L138,74M144,80L150,74M156,80L162,74M168,80L174,74M180,80L186,74M192,80L198,74M204,80L210,74M216,80L222,74M228,80L234,74M240,80L246,74M252,80L258,74M264,80L270,74M276,80L282,74M288,80L294,74M300,80L306,74M312,80L318,74" stroke-width="0.7"/><rect x="24" y="52" width="22" height="22" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="35" y="68" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1</text><path d="M48,63L72.6,63" stroke-width="2.4" class="u"/><path d="M78,63L69,67L69,59Z" stroke="none" class="uf" fill="currentColor"/><rect x="210" y="52" width="22" height="22" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.1"/><path d="M236,63L320.6,63" stroke-width="2.4"/><path d="M326,63L317,67L317,59Z" stroke="none" fill="currentColor"/><text x="280" y="52" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">6 m/s</text><text x="120" y="56" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">6 N for 1 s</text><path d="M10,150L330,150" stroke-width="1.6"/><path d="M12,156L18,150M24,156L30,150M36,156L42,150M48,156L54,150M60,156L66,150M72,156L78,150M84,156L90,150M96,156L102,150M108,156L114,150M120,156L126,150M132,156L138,150M144,156L150,150M156,156L162,150M168,156L174,150M180,156L186,150M192,156L198,150M204,156L210,150M216,156L222,150M228,156L234,150M240,156L246,150M252,156L258,150M264,156L270,150M276,156L282,150M288,156L294,150M300,156L306,150M312,156L318,150" stroke-width="0.7"/><rect x="18" y="116" width="34" height="34" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="35" y="138" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3</text><path d="M54,133L78.6,133" stroke-width="2.4" class="u"/><path d="M84,133L75,137.1L75,128.9Z" stroke="none" class="uf" fill="currentColor"/><rect x="204" y="116" width="34" height="34" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.1"/><path d="M242,133L266.6,133" stroke-width="2.4"/><path d="M272,133L263,137.1L263,128.9Z" stroke="none" fill="currentColor"/><text x="270" y="120" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2 m/s</text><text x="126" y="128" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">6 N for 1 s</text><text x="170" y="20" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mass × speed = 6 in both</text>
</svg>
<figcaption>Different speeds, the same momentum.</figcaption>
</figure>

Push a light and a heavy cart equally hard for equally long. The light one ends up faster, but **the momenta are equal**. So a force hands out momentum at a fixed rate: 6 N gives 6 kg m s⁻¹ in every second.

```ng-explain
id: same-check
prompt: Two boats, 200 kg and 500 kg, are each pushed with 100 N for 4 s from rest. Find their momenta and speeds. (Neglect the water.)
lines: 2
answer: Both 400 kg m s⁻¹. Speeds 2 m s⁻¹ and 0.8 m s⁻¹.
```

**In one breath:** Force is momentum handed over per second.

## Newton’s second law

:::formula Second law of motion
The rate of change of momentum is proportional to the net force, and takes place in its direction.

$$\vec F=\frac{d\vec p}{dt}$$

For a fixed mass: $\vec F=m\vec a$
:::

The step from one to the other is one line:

$$\frac{d(m\vec v)}{dt}=m\frac{d\vec v}{dt}=m\vec a$$

In general F = k ma. We choose the unit of force so that k = 1: **one [[newton]]** gives 1 kg an acceleration of 1 m s⁻².

:::skeleton A bullet in wood
**Given:** m = 0.02 kg, u = 200 m s⁻¹, v = 0, s = 0.10 m

**Find a:** $v^2=u^2+2as$

$$a=\frac{0-200^2}{2\times0.10}=-2\times10^5\ \text{m s}^{-2}$$

**Then F = ma:**

$$\boxed{F=4000\ \text{N, backwards}}$$

This is the **average** force.
:::

```ng-numerical
id: brake-num
title: Stopping an auto-rickshaw
question: An auto-rickshaw of {{m}} kg, driver included, goes at {{v}} m s⁻¹ and stops in {{t}} s. What is the average braking force?
var: m | 400 | 600 | 50
var: v | 6 | 12 | 2
var: t | 2 | 5 | 0.5
answer: m*v/t
unit: N
dp: 0
tol: 1
step: $a=\dfrac{ {{v}} }{ {{t}} }={{v/t:2}}$ m s⁻², backwards
step: $F={{m}}\times{{v/t:2}}=$ **{{m*v/t:0}} N**
```

**In one breath:** Net force = rate of change of momentum = ma.

## The left-over arrow

<figure class="fig" id="across">
<svg viewBox="0 0 340 150" role="img" aria-label="Two forces of 12 and 5 newtons at right angles on 4 kilograms: together 13 newtons" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="38" y="78" width="40" height="36" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="58" y="101" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4 kg</text><path d="M78,96L192.6,96" stroke-width="2.4"/><path d="M198,96L189,100L189,92Z" stroke="none" fill="currentColor"/><path d="M58,78L58,51.4" stroke-width="2.4"/><path d="M58,46L62,55L54,55Z" stroke="none" fill="currentColor"/><text x="140" y="114" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">12 N</text><text x="40" y="58" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">5 N</text><path d="M58,46L198,46" stroke-width="0.8" stroke-dasharray="3 4"/><path d="M198,96L198,46" stroke-width="0.8" stroke-dasharray="3 4"/><path d="M78,96L190,50" stroke-width="3" stroke="#E0B400"/><path d="M195,48L188.2,55.2L185.1,47.7Z" stroke="none" fill="#E0B400"/><text x="134" y="62" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">13 N</text><text x="216" y="64" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">a = 13 ÷ 4</text><text x="216" y="82" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">= 3.25 m s⁻²</text><text x="170" y="140" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">a points where the gold arrow points</text>
</svg>
<figcaption>First add the forces. Then divide by the mass.</figcaption>
</figure>

The F in the law is the **net external** force. Forces between parts of the body do not count: you cannot lift yourself by your own hair.

One law for each axis: $F_x=ma_x$ and $F_y=ma_y$. A force changes only the velocity along itself. That is why gravity never touches the sideways speed of a ball.

```ng-numerical
id: two-forces
title: Two forces at right angles
question: Forces of {{a}} N and {{b}} N act at right angles on a body of {{m}} kg. What is its acceleration?
var: a | 3 | 12 | 1
var: b | 3 | 12 | 1
var: m | 2 | 8 | 1
answer: sqrt(a*a+b*b)/m
unit: m s⁻²
dp: 2
tol: 1
step: $F=\sqrt{ {{a}}^2+{{b}}^2 }={{sqrt(a*a+b*b):2}}$ N
step: $a=\dfrac{ {{sqrt(a*a+b*b):2}} }{ {{m}} }=$ **{{sqrt(a*a+b*b)/m:2}} m s⁻²**
```

**In one breath:** Add all the forces first; the sum decides the acceleration.

## Force has no memory

<figure class="fig" id="memory">
<svg viewBox="0 0 340 160" role="img" aria-label="Before release the hand gives the stone the acceleration of the train; just after release only the weight is left" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="84" y="20" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">in the hand</text><circle cx="84" cy="84" r="9" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M84,84L84,130.6" stroke-width="2.4"/><path d="M84,136L80,127L88,127Z" stroke="none" fill="currentColor"/><path d="M84,84L84,41.4" stroke-width="2.4"/><path d="M84,36L88,45L80,45Z" stroke="none" fill="currentColor"/><path d="M84,84L140.6,84" stroke-width="3" stroke="#E0B400"/><path d="M146,84L137,88L137,80Z" stroke="none" fill="#E0B400"/><text x="94" y="132" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg</text><text x="94" y="44" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">hand</text><text x="150" y="76" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hand</text><path d="M172,14L172,150" stroke-width="0.8" stroke-dasharray="2 4"/><text x="254" y="20" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">just after</text><circle cx="254" cy="84" r="9" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M254,84L254,130.6" stroke-width="3" stroke="#E0B400"/><path d="M254,136L249.9,127L258.1,127Z" stroke="none" fill="#E0B400"/><text x="264" y="132" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg</text><text x="254" y="60" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">nothing forwards</text><text x="254" y="46" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">speed kept,</text>
</svg>
<figcaption>A stone in an accelerating train, before and after it is let go.</figcaption>
</figure>

The acceleration **here and now** depends on the forces **here and now**. Let go of a stone in an accelerating train: from that instant only gravity acts, and a = g, straight down.

It keeps its **velocity**, because that is inertia. It does not keep its **acceleration**, because that needs a force.

```ng-explain
id: memory-check
prompt: A pebble of 0.05 kg is thrown up at an angle. Give the net force on it going up, at the top and coming down (no air).
lines: 2
answer: Always the same: 0.05 × 10 = 0.5 N, straight down. The throw is over; the hand no longer acts.
```

**In one breath:** Velocity is kept, acceleration is not.

## Give it time

<figure class="fig" id="catch">
<svg viewBox="0 0 340 172" role="img" aria-label="Force against time: a short tall hump and a long low hump with the same area" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,140L321.8,140" stroke-width="1.4"/><path d="M326,140L319,143.2L319,136.8Z" stroke="none" fill="currentColor"/><path d="M40,140L40,20.2" stroke-width="1.4"/><path d="M40,16L43.1,23L36.9,23Z" stroke="none" fill="currentColor"/><text x="318" y="158" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">time</text><text x="50" y="20" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">force</text><path d="M50,140L52,138.1L54,132.6L56,123.9L58,112.5L60,99.2L62,85L64,70.8L66,57.5L68,46.1L70,37.4L72,31.9L74,30L76,31.9L78,37.4L80,46.1L82,57.5L84,70.8L86,85L88,99.2L90,112.5L92,123.9L94,132.6L96,138.1L98,140Z" fill="#E0B400" fill-opacity="0.3" stroke-width="2"/><path d="M50,140L59.6,139.6L69.2,138.5L78.8,136.6L88.3,134.3L97.9,131.5L107.5,128.5L117.1,125.6L126.7,122.8L136.2,120.4L145.8,118.6L155.4,117.4L165,117L174.6,117.4L184.2,118.6L193.8,120.4L203.3,122.8L212.9,125.6L222.5,128.5L232.1,131.5L241.7,134.3L251.2,136.6L260.8,138.5L270.4,139.6L280,140Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke-width="2"/><text x="104" y="48" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">stiff hands</text><text x="190" y="104" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hands drawn back</text><text x="180" y="158" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">equal areas</text>
</svg>
<figcaption>Both areas are the momentum of the ball.</figcaption>
</figure>

To stop a ball you must take away its momentum. Fast, with a large force, or slowly, with a small one. The product is fixed:

:::formula Impulse
$$\text{impulse}=F\,\Delta t=\Delta p$$

Unit: N s, the same as kg m s⁻¹. It is the **area** under the force–time graph.
:::

That is why a fielder draws the hands back, and why we bend our knees when we land. A helmet’s foam and an airbag buy milliseconds. A large force for a short time is an **[[impulsive force|impulsive-force]]**.

```ng-video
id: video-egg
title: Throwing Eggs! An Egg-cellent Impulse Demonstration
youtube: https://www.youtube.com/watch?v=K0ra7479zBs
channel: Science Hutch
note: Then sketch both force–time curves on one pair of axes, wall and sheet, with equal areas.
```

```ng-numerical
id: land-num
title: Bend your knees
question: A {{m}} kg athlete lands at {{v}} m s⁻¹. What average net force stops the body in {{t}} s?
var: m | 40 | 70 | 5
var: v | 3 | 6 | 1
var: t | 0.05 | 0.3 | 0.05
answer: m*v/t
unit: N
dp: 0
tol: 1
step: $\Delta p={{m}}\times{{v}}={{m*v}}$ kg m s⁻¹
step: $F=\dfrac{ {{m*v}} }{ {{t:2}} }=$ **{{m*v/t:0}} N**
step: Landing stiff, in 0.01 s: {{m*v/0.01:0}} N
```

**In one breath:** [[Impulse]] = force × time = change of momentum.

## Stopping and bouncing

<figure class="fig" id="bounce">
<svg viewBox="0 0 340 170" role="img" aria-label="A ball that stops, a ball that bounces straight back, and one that bounces at an angle" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M114,12L114,120" stroke-width="3"/><circle cx="100" cy="60" r="7" fill="currentColor" stroke="none"/><path d="M40,60L82.6,60" stroke-width="2.4"/><path d="M88,60L79,64L79,56Z" stroke="none" fill="currentColor"/><text x="60" y="48" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">u</text><text x="60" y="140" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">stops</text><text x="60" y="156" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">impulse mu</text><path d="M224,12L224,120" stroke-width="3"/><circle cx="210" cy="60" r="7" fill="currentColor" stroke="none"/><path d="M150,50L192.6,50" stroke-width="2.4"/><path d="M198,50L189,54L189,46Z" stroke="none" fill="currentColor"/><path d="M198,72L155.4,72" stroke-width="2.4"/><path d="M150,72L159,68L159,76Z" stroke="none" fill="currentColor"/><text x="168" y="38" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">u</text><text x="168" y="92" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">u</text><text x="172" y="140" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">bounces</text><text x="172" y="156" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2mu</text><path d="M330,12L330,120" stroke-width="3"/><circle cx="318" cy="66" r="7" fill="currentColor" stroke="none"/><path d="M262,34L303.3,56.4" stroke-width="2.4"/><path d="M308,59L298.2,58.3L302,51.1Z" stroke="none" fill="currentColor"/><path d="M308,73L266.7,95.4" stroke-width="2.4"/><path d="M262,98L268,90.1L271.8,97.3Z" stroke="none" fill="currentColor"/><path d="M312,66L250,66" stroke-width="0.8" stroke-dasharray="3 4"/><text x="272" y="58" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="284" y="140" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">at an angle</text><text x="284" y="156" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2mu cos θ</text>
</svg>
<figcaption>Bouncing straight back costs twice the impulse of stopping.</figcaption>
</figure>

Count the change with signs. Towards the wall +mu, back −mu:

$$\Delta p=-mu-mu=-2mu$$

At an angle θ to the normal only the part **into** the wall turns round: 2mu cos θ. The part along the wall stays, so on a smooth wall the push is always **at right angles** to it.

```ng-numerical
id: bounce-num
title: Off the bat
question: A ball of 0.16 kg arrives at {{u}} m s⁻¹ and goes straight back at {{v}} m s⁻¹. What impulse did the bat give?
var: u | 15 | 35 | 5
var: v | 20 | 40 | 5
answer: 0.16*(u+v)
unit: N s
dp: 1
tol: 1
step: The velocity changes by ${{u}}+{{v}}={{u+v}}$ m s⁻¹, because the direction turns
step: $0.16\times{{u+v}}=$ **{{0.16*(u+v):1}} N s**
```

**In one breath:** Turning back needs more impulse than stopping.

## Forces come in pairs

<figure class="fig" id="pair">
<svg viewBox="0 0 340 180" role="img" aria-label="Two skaters push each other: equal and opposite forces, the lighter one gets the larger acceleration" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M10,140L330,140" stroke-width="1.6"/><path d="M12,146L18,140M24,146L30,140M36,146L42,140M48,146L54,140M60,146L66,140M72,146L78,140M84,146L90,140M96,146L102,140M108,146L114,140M120,146L126,140M132,146L138,140M144,146L150,140M156,146L162,140M168,146L174,140M180,146L186,140M192,146L198,140M204,146L210,140M216,146L222,140M228,146L234,140M240,146L246,140M252,146L258,140M264,146L270,140M276,146L282,140M288,146L294,140M300,146L306,140M312,146L318,140" stroke-width="0.7"/><circle cx="134.2" cy="61.6" r="7.6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M134.2,69.1L131.9,100.2" stroke-width="2"/><path d="M131.9,100.2L121.6,138" stroke-width="2"/><path d="M131.9,100.2L138.4,138" stroke-width="2"/><path d="M133.4,72.5L166,76" stroke-width="2"/><circle cx="203" cy="83.4" r="5.4" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M203,88.8L204.7,111" stroke-width="2"/><path d="M204.7,111L200,138" stroke-width="2"/><path d="M204.7,111L212,138" stroke-width="2"/><path d="M203.6,91.2L170,84" stroke-width="2"/><path d="M116,84L75.4,84" stroke-width="2.4" class="u"/><path d="M70,84L79,80L79,88Z" stroke="none" class="uf" fill="currentColor"/><path d="M218,98L258.6,98" stroke-width="2.4" class="u"/><path d="M264,98L255,102L255,94Z" stroke="none" class="uf" fill="currentColor"/><text x="74" y="72" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">on A by B</text><text x="276" y="86" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">on B by A</text><text x="130" y="164" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A: 60 kg</text><text x="214" y="164" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B: 40 kg</text><text x="170" y="22" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">forces equal, accelerations 2 : 3</text>
</svg>
<figcaption>Only one of them pushes, yet both move.</figcaption>
</figure>

:::formula Third law of motion
To every action there is an equal and opposite reaction:

$$\vec F_{AB}=-\vec F_{BA}$$

The force on A by B is equal and opposite to the force on B by A.
:::

Neither comes first, and neither is the cause of the other. A stone pulls the Earth up as hard as the Earth pulls it down; only the Earth’s mass hides the effect.

:::tip A pair is never on one body
Same kind of force, **two different bodies**. The weight of a book and the normal force on it are *not* a pair: both act on the book.
:::

```ng-fill
id: partner
title: Find the partner
cols: This force | Its partner
row: foot pushes ground back | [[ground pushes foot forwards]]
row: Earth pulls book down | [[book pulls Earth up]]
row: table pushes book up | [[book pushes table down]]
row: rocket pushes gas down | [[gas pushes rocket up]]
```

```ng-mnemonic
id: ab-ba
title: Which force is the partner?
trick: **A by B** ↔ **B by A**
meaning: Swap the two names and turn the arrow. Nothing else changes.
prompt: What is the third-law partner of the pull of the Earth on the Moon?
```

**In one breath:** Swap the names, turn the arrow, keep the size.

## Horse and cart

<figure class="fig" id="horse">
<svg viewBox="0 0 340 196" role="img" aria-label="Horse and cart: on the cart the pull forwards and friction backwards; on the horse the ground pushes forwards and the cart pulls back" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M8,150L332,150" stroke-width="1.6"/><path d="M10,156L16,150M22,156L28,150M34,156L40,150M46,156L52,150M58,156L64,150M70,156L76,150M82,156L88,150M94,156L100,150M106,156L112,150M118,156L124,150M130,156L136,150M142,156L148,150M154,156L160,150M166,156L172,150M178,156L184,150M190,156L196,150M202,156L208,150M214,156L220,150M226,156L232,150M238,156L244,150M250,156L256,150M262,156L268,150M274,156L280,150M286,156L292,150M298,156L304,150M310,156L316,150M322,156L328,150" stroke-width="0.7"/><rect x="26" y="96" width="84" height="28" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="46" cy="138" r="12" stroke-width="1.2"/><circle cx="92" cy="138" r="12" stroke-width="1.2"/><circle cx="46" cy="138" r="2" fill="currentColor" stroke="none"/><circle cx="92" cy="138" r="2" fill="currentColor" stroke="none"/><path d="M110,114L186,114" stroke-width="1.4"/><path d="M186,116L192,110L222,110L234,106L244,88L250,84L258,94L254,100L248,100L244,120L236,126L194,126Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M194,124L188,138L184,150" stroke-width="2.2"/><path d="M200,124L200,138L204,150" stroke-width="2.2"/><path d="M232,124L230,138L226,150" stroke-width="2.2"/><path d="M240,124L246,138L248,150" stroke-width="2.2"/><path d="M186,116Q178,122 179,136" stroke-width="1.6"/><path d="M112,106L146.6,106" stroke-width="2.4" class="u"/><path d="M152,106L143,110L143,102Z" stroke="none" class="uf" fill="currentColor"/><path d="M40,160L19.4,160" stroke-width="2.4"/><path d="M14,160L23,155.9L23,164.1Z" stroke="none" fill="currentColor"/><text x="52" y="176" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">friction on cart</text><path d="M196,160L250.6,160" stroke-width="3" stroke="#E0B400"/><path d="M256,160L247,164.1L247,155.9Z" stroke="none" fill="#E0B400"/><text x="240" y="176" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ground on horse</text><text x="150" y="99" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">on cart</text><path d="M204,84L171.4,84" stroke-width="2.4" class="u"/><path d="M166,84L175,80L175,88Z" stroke="none" class="uf" fill="currentColor"/><text x="190" y="74" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">on horse</text>
</svg>
<figcaption>Four forces along the road. Two on the cart, two on the horse.</figcaption>
</figure>

“The cart pulls back as hard, so nothing can move.” The mistake: adding forces on **different** bodies. Ask for one body at a time.

- **Cart:** pull forwards minus friction. It starts if the pull is larger.
- **Horse:** the ground’s push minus the cart’s pull.

The horse pushes the ground back, and the **ground pushes the horse forwards**. In empty space, or on ice, there is no such push.

```ng-draw
id: draw-horse
title: Draw horse and cart with their forces
svg: ref: notes#horse
time: 5
```

```ng-explain
id: horse-check
prompt: A 200 kg cart is pulled with 300 N against a friction of 100 N. Find its acceleration, and the force the ground must give a 400 kg horse.
lines: 3
answer: Cart: 200/200 = 1 m s⁻². Horse: F − 300 = 400 × 1, so F = 700 N. (Friction on the horse’s hooves.)
```

**In one breath:** Choose one body and count only the forces on it.

## What one loses, the other gains

<figure class="fig" id="consA">
<svg viewBox="0 0 340 170" role="img" aria-label="Before the hit A moves faster than B; during the hit equal and opposite forces; afterwards B is faster; the total momentum stays" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="8" y="32" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">before</text><path d="M74,44L332,44" stroke-width="1.2"/><circle cx="120" cy="34" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M132,34L172.6,34" stroke-width="2.4"/><path d="M178,34L169,38L169,29.9Z" stroke="none" fill="currentColor"/><circle cx="220" cy="34" r="10" stroke-width="1.2"/><path d="M232,34L246.6,34" stroke-width="2.4"/><path d="M252,34L243,38L243,29.9Z" stroke="none" fill="currentColor"/><text x="8" y="84" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">touching</text><path d="M74,96L332,96" stroke-width="1.2"/><circle cx="190" cy="86" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><circle cx="210" cy="86" r="10" stroke-width="1.2"/><path d="M178,86L141.4,86" stroke-width="2.4" class="u"/><path d="M136,86L145,82L145,90Z" stroke="none" class="uf" fill="currentColor"/><path d="M222,86L258.6,86" stroke-width="2.4" class="u"/><path d="M264,86L255,90L255,82Z" stroke="none" class="uf" fill="currentColor"/><text x="120" y="80" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−F</text><text x="280" y="80" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+F</text><text x="8" y="136" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">after</text><path d="M74,148L332,148" stroke-width="1.2"/><circle cx="180" cy="138" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M192,138L206.6,138" stroke-width="2.4"/><path d="M212,138L203,142.1L203,133.9Z" stroke="none" fill="currentColor"/><circle cx="260" cy="138" r="10" stroke-width="1.2"/><path d="M272,138L312.6,138" stroke-width="2.4"/><path d="M318,138L309,142.1L309,133.9Z" stroke="none" fill="currentColor"/><text x="170" y="166" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">what A loses, B gains</text>
</svg>
<figcaption>Equal and opposite pushes, for the same time.</figcaption>
</figure>

Two bodies collide. The forces on them are equal and opposite at every moment, and last equally long. So the impulses are equal and opposite: one loses the momentum that the other gains.

:::formula Conservation of momentum
The total momentum of an **isolated system** is constant.

$$\vec p_A+\vec p_B=\vec p_A{}'+\vec p_B{}'$$
:::

An **[[isolated system|isolated-system]]** feels no net external force. The [[conservation of momentum|conservation-of-momentum]] holds for every kind of collision, bouncing or sticking.

```ng-derive
id: derive-cons
title: Derive the conservation of momentum
prompt: Two bodies A and B collide. Using the second and the third law, show that their total momentum does not change.
time: 5
check: Second law for A: $\vec F_{AB}\,\Delta t=\vec p_A{}'-\vec p_A$ | 1
check: Second law for B, for the same Δt: $\vec F_{BA}\,\Delta t=\vec p_B{}'-\vec p_B$ | 1
check: Third law: $\vec F_{AB}=-\vec F_{BA}$, so the two changes are equal and opposite | 1
check: $\vec p_A{}'+\vec p_B{}'=\vec p_A+\vec p_B$, if no external force acts | 1
```

**In one breath:** Inside an isolated system momentum only changes hands.

## Flying apart

<figure class="fig" id="recoil">
<svg viewBox="0 0 340 176" role="img" aria-label="A gun and a shell fly apart; a rocket throws gas down and is pushed up; the heart throws blood up and the body moves down a little" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="60" y="18" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">gun</text><rect x="30" y="70" width="44" height="14" rx="3" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><path d="M76,77L106.6,77" stroke-width="2.4"/><path d="M112,77L103,81L103,73Z" stroke="none" fill="currentColor"/><path d="M28,77L17.4,77" stroke-width="2.4"/><path d="M12,77L21,73L21,81Z" stroke="none" fill="currentColor"/><text x="94" y="64" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">light, fast</text><text x="38" y="102" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">heavy, slow</text><path d="M120,14L120,164" stroke-width="0.8" stroke-dasharray="2 4"/><text x="172" y="18" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">rocket</text><path d="M172,34L182,52L182,92L162,92L162,52Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M162,80L152,98L162,92M182,80L192,98L182,92" stroke-width="1.4"/><path d="M172,98L172,130.6" stroke-width="2.4"/><path d="M172,136L167.9,127L176.1,127Z" stroke="none" fill="currentColor"/><path d="M200,84L200,45.4" stroke-width="3" stroke="#E0B400"/><path d="M200,40L204.1,49L195.9,49Z" stroke="none" fill="#E0B400"/><text x="172" y="152" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">gas down</text><path d="M226,14L226,164" stroke-width="0.8" stroke-dasharray="2 4"/><text x="284" y="18" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">heartbeat</text><circle cx="270" cy="46" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M258,60H282L286,104H278V146H262V104H254Z" stroke-width="1.4"/><path d="M268,74q-6,-8 4,-6q10,-2 4,6l-4,6z" stroke-width="1.4" class="u" style="fill:none"/><path d="M300,92L300,63.4" stroke-width="2.4"/><path d="M300,58L304.1,67L295.9,67Z" stroke="none" fill="currentColor"/><path d="M300,104L300,116.6" stroke-width="2.4"/><path d="M300,122L295.9,113L304.1,113Z" stroke="none" fill="currentColor"/><text x="284" y="164" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">blood up, body down</text>
</svg>
<figcaption>Nothing at the start, so nothing in total afterwards.</figcaption>
</figure>

At rest the total is zero, and it stays zero: 0 = mv + MV. So the parts must fly in **opposite** directions, a nucleus that splits as well as a gun and its shell. The backward kick is the **[[recoil]]**:

$$V=-\frac{mv}{M}$$

Your own body does it with every heartbeat: blood shoots up towards the head, and a sensitive scale sees you become heavier and lighter by a few newtons.

```ng-numerical
id: gun-num
title: How fast does the gun go back?
question: A gun of {{M}} kg fires a shell of {{m}} kg at {{v}} m s⁻¹. What is its recoil speed?
var: M | 200 | 1000 | 100
var: m | 1 | 5 | 1
var: v | 200 | 500 | 50
answer: m*v/M
unit: m s⁻¹
dp: 2
tol: 2
step: Shell: ${{m}}\times{{v}}={{m*v}}$ kg m s⁻¹
step: The gun has as much, backwards: $V=\dfrac{ {{m*v}} }{ {{M}} }=$ **{{m*v/M:2}} m s⁻¹**
```

**In one breath:** From zero, equal and opposite momenta.

## Sticking together

:::skeleton A trolley catches a bag
**Given:** 20 kg trolley at 3 m s⁻¹; a 10 kg bag dropped straight into it

**Along the road** no external force acts:

$20\times3+0=(20+10)\,v$

$$\boxed{v=2\ \text{m s}^{-1}}$$

The bag gained 20 kg m s⁻¹, the trolley lost 20.
:::

```ng-numerical
id: stick-num
title: Coupled wagons
question: A wagon of {{a}} t at {{v}} m s⁻¹ runs into a standing wagon of {{b}} t and couples to it. What is their common speed?
var: a | 10 | 30 | 5
var: b | 10 | 30 | 5
var: v | 1 | 4 | 0.5
answer: a*v/(a+b)
unit: m s⁻¹
dp: 2
tol: 1
step: Before: ${{a}}\times{{v}}={{a*v}}$ t m s⁻¹
step: After: $({{a}}+{{b}})\,V={{a*v}}$, so $V=$ **{{a*v/(a+b):2}} m s⁻¹**
```

**In one breath:** Same momentum, more mass, less speed.

## Three pulls, nothing left

<figure class="fig" id="tri">
<svg viewBox="0 0 340 190" role="img" aria-label="Three pulls on one knot in balance, and the same three arrows drawn head to tail: a closed triangle" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="100" cy="90" r="4" fill="currentColor" stroke="none"/><path d="M100,90L174.6,90" stroke-width="2.4"/><path d="M180,90L171,94L171,86Z" stroke="none" fill="currentColor"/><path d="M100,90L100,144.6" stroke-width="2.4"/><path d="M100,150L96,141L104,141Z" stroke="none" fill="currentColor"/><path d="M100,90L24.3,33.2" stroke-width="2.4" class="u"/><path d="M20,30L29.6,32.2L24.8,38.6Z" stroke="none" class="uf" fill="currentColor"/><text x="170" y="80" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">80 N</text><text x="114" y="146" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">60 N</text><text x="52" y="30" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">100 N</text><path d="M196,14L196,176" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M226,60L300.6,60" stroke-width="2.4"/><path d="M306,60L297,64L297,56Z" stroke="none" fill="currentColor"/><path d="M306,60L306,114.6" stroke-width="2.4"/><path d="M306,120L301.9,111L310.1,111Z" stroke="none" fill="currentColor"/><path d="M306,120L230.3,63.2" stroke-width="2.4" class="u"/><path d="M226,60L235.6,62.2L230.8,68.6Z" stroke="none" class="uf" fill="currentColor"/><text x="264" y="50" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">80</text><text x="318" y="94" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">60</text><text x="256" y="104" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">100</text><text x="266" y="150" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">closed: sum 0</text>
</svg>
<figcaption>Drawn head to tail, forces in balance close up.</figcaption>
</figure>

A particle is in **[[equilibrium]]** when the net force on it is zero: at rest or in steady motion. Two forces must be equal and opposite. Three must form a **closed triangle**:

:::formula Equilibrium of a particle
$$\vec F_1+\vec F_2+\vec F_3=0$$

In parts: $\sum F_x=0$ and $\sum F_y=0$.
:::

A leg in traction hangs like this: two cords and a weight, meeting at one knot.

:::skeleton A load pulled aside
**Given:** 8 kg on a rope; its point P is pulled sideways with 60 N

**Point P:** up–down: T cos θ = 80

across: T sin θ = 60

**Divide:** $\tan\theta=\dfrac{60}{80}$

$$\boxed{\theta=37^\circ,\quad T=100\ \text{N}}$$

The length of the rope does not matter.
:::

```ng-explain
id: tri-check
prompt: Can forces of 3 N, 4 N and 8 N be in equilibrium? And 3 N, 4 N and 5 N?
lines: 2
answer: Not the first three: 3 + 4 is less than 8, so no triangle closes. The second set can, with 90° between 3 N and 4 N.
```

**In one breath:** Balanced forces make a closed figure.

## A bag on a line

<figure class="fig" id="line">
<svg viewBox="0 0 340 176" role="img" aria-label="A bag in the middle of a washing line: two slanting pulls T carry the weight W" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,20L24,170" stroke-width="3"/><path d="M316,20L316,170" stroke-width="3"/><path d="M24,50L170,89" stroke-width="1.6"/><path d="M316,50L170,89" stroke-width="1.6"/><path d="M24,50L316,50" stroke-width="0.8" stroke-dasharray="3 4"/><path d="M170,89L92.1,68.2" stroke-width="2.4" class="u"/><path d="M86.9,66.8L96.7,65.2L94.6,73Z" stroke="none" class="uf" fill="currentColor"/><path d="M170,89L247.9,68.2" stroke-width="2.4" class="u"/><path d="M253.1,66.8L245.4,73L243.3,65.2Z" stroke="none" class="uf" fill="currentColor"/><path d="M152,103L188,103L194,137L146,137Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><path d="M170,89L170,103" stroke-width="1.2"/><path d="M170,137L170,159.6" stroke-width="2.4"/><path d="M170,165L165.9,156L174.1,156Z" stroke="none" fill="currentColor"/><circle cx="170" cy="89" r="3" fill="currentColor" stroke="none"/><text x="96" y="92" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="244" y="92" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="170" y="125" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">bag</text><text x="184" y="163" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">W</text><path d="M66,50Q68,56 64,61" stroke-width="1.2"/><text x="78" y="62" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text>
</svg>
<figcaption>Only the upward parts of the two pulls carry the bag.</figcaption>
</figure>

Both halves of the line pull with the same [[tension]] T. Their upward parts carry the weight:

:::formula Load in the middle of a line
$$2T\sin\theta=W$$

θ = angle of the line with the horizontal
:::

The flatter the line, the smaller sin θ, and the larger T. **Perfectly level is impossible**: T would have to be infinite.

```ng-graph
id: line-graph
title: Make it flatter
x: angle θ (degrees) | 0 | 90
y: tension T (N) | 0 | 1000
curve: tension | min(1000, W/(2*sin(max(x,0.5)*pi/180)))
slider: W | load (N) | 20 | 200 | 10 | 100
preset: 10 kg bag | W=100
preset: 2 kg shirt | W=20
note: From 90° down to 30° hardly anything happens. Below 10° the tension shoots up.
```

```ng-numerical
id: line-num
title: How hard does the line pull?
question: A bag of {{m}} kg hangs in the middle of a line that makes {{q}}° with the horizontal on both sides. What is the tension?
var: m | 2 | 12 | 1
var: q | 3 | 30 | 3
answer: m*10/(2*sin(q*pi/180))
unit: N
dp: 0
tol: 2
step: $W={{m*10}}$ N, and $\sin{{q}}^\circ={{sin(q*pi/180):3}}$
step: $T=\dfrac{ {{m*10}} }{ 2\times{{sin(q*pi/180):3}} }=$ **{{m*10/(2*sin(q*pi/180)):0}} N**
```

**In one breath:** The flatter the line, the harder it pulls.

## Floor, string, spring

<figure class="fig" id="contact">
<svg viewBox="0 0 340 170" role="img" aria-label="Contact force of the floor split into a normal part and a friction part; a string pulls; a spring pushes back" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M8,120L112,120" stroke-width="1.6"/><path d="M10,126L16,120M22,126L28,120M34,126L40,120M46,126L52,120M58,126L64,120M70,126L76,120M82,126L88,120M94,126L100,120" stroke-width="0.7"/><rect x="34" y="84" width="48" height="36" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><path d="M58,120L58,61.4" stroke-width="2.4" class="u"/><path d="M58,56L62,65L54,65Z" stroke="none" class="uf" fill="currentColor"/><path d="M34,112L13.4,112" stroke-width="2.4"/><path d="M8,112L17,108L17,116Z" stroke="none" fill="currentColor"/><text x="70" y="64" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">N</text><text x="18" y="102" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">f</text><text x="60" y="152" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">floor on box</text><path d="M122,14L122,160" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M136,24L212,24" stroke-width="1.6"/><path d="M138,24L144,18M150,24L156,18M162,24L168,18M174,24L180,18M186,24L192,18M198,24L204,18" stroke-width="0.7"/><path d="M174,24L174,84" stroke-width="1.6"/><rect x="158" y="84" width="32" height="28" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><path d="M174,84L174,51.4" stroke-width="2.4" class="u"/><path d="M174,46L178.1,55L169.9,55Z" stroke="none" class="uf" fill="currentColor"/><text x="188" y="62" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><path d="M174,112L174,134.6" stroke-width="2.4"/><path d="M174,140L169.9,131L178.1,131Z" stroke="none" fill="currentColor"/><text x="188" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">W</text><text x="176" y="160" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">string</text><path d="M226,14L226,160" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M238,60L238,120" stroke-width="3"/><path d="M238,92L246,84L254,100L262,84L270,100L278,84L284,92H290" stroke-width="1.6"/><rect x="290" y="78" width="26" height="26" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><path d="M303,72L267.4,72" stroke-width="2.4" class="u"/><path d="M262,72L271,68L271,76Z" stroke="none" class="uf" fill="currentColor"/><text x="284" y="62" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F = −kx</text><path d="M292,118L320.6,118" stroke-width="2.4"/><path d="M326,118L317,122L317,114Z" stroke="none" fill="currentColor"/><text x="309" y="136" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="282" y="160" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">spring</text>
</svg>
<figcaption>Three ways of holding a body.</figcaption>
</figure>

- A **surface** gives one contact force. Its part at right angles is the normal force N; its part along the surface is friction f.
- A **string** can only pull, along itself. If it is light, the tension T is the same everywhere.
- A **spring** pulls or pushes back: F = −kx, for small changes of length.

Fluids do it too: [[buoyant force|buoyant-force]], drag. Underneath, all contact forces are electric: electrons of one surface keep those of the other away.

```ng-explain
id: spring-check
prompt: A spring stretches 2 cm under 10 N. Find its force constant and the stretch under 25 N.
lines: 2
answer: k = 10/0.02 = 500 N m⁻¹. Stretch 25/500 = 0.05 m = 5 cm.
```

**In one breath:** Surfaces push and rub, strings pull, springs answer in proportion.

## In the lift

<figure class="fig" id="lift">
<svg viewBox="0 0 340 172" role="img" aria-label="A 60 kilogram man on a scale in a lift: steady 600 newtons, speeding up 720, slowing down on the way up 480, falling 0" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="8" y="34" width="70" height="92" rx="3" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.08"/><path d="M43,34L43,14" stroke-width="1.4"/><circle cx="36" cy="65.2" r="5.2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M36,70.4L36,91.9" stroke-width="2"/><path d="M36,91.9L30.2,118" stroke-width="2"/><path d="M36,91.9L41.8,118" stroke-width="2"/><rect x="22" y="119" width="28" height="5" rx="1" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.8"/><text x="43" y="146" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">steady</text><text x="43" y="162" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">600 N</text><text x="43" y="182" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none"></text><rect x="92" y="34" width="70" height="92" rx="3" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.08"/><path d="M127,34L127,14" stroke-width="1.4"/><circle cx="120" cy="65.2" r="5.2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M120,70.4L120,91.9" stroke-width="2"/><path d="M120,91.9L114.2,118" stroke-width="2"/><path d="M120,91.9L125.8,118" stroke-width="2"/><rect x="106" y="119" width="28" height="5" rx="1" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.8"/><path d="M152,96L152,65.4" stroke-width="2.4"/><path d="M152,60L156.1,69L147.9,69Z" stroke="none" fill="currentColor"/><text x="127" y="146" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a = 2 up</text><text x="127" y="162" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">720 N</text><text x="127" y="182" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none"></text><rect x="176" y="34" width="70" height="92" rx="3" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.08"/><path d="M211,34L211,14" stroke-width="1.4"/><circle cx="204" cy="65.2" r="5.2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M204,70.4L204,91.9" stroke-width="2"/><path d="M204,91.9L198.2,118" stroke-width="2"/><path d="M204,91.9L209.8,118" stroke-width="2"/><rect x="190" y="119" width="28" height="5" rx="1" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.8"/><path d="M236,60L236,90.6" stroke-width="2.4"/><path d="M236,96L231.9,87L240.1,87Z" stroke="none" fill="currentColor"/><text x="211" y="146" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a = 2 down</text><text x="211" y="162" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">480 N</text><text x="211" y="182" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none"></text><rect x="260" y="34" width="70" height="92" rx="3" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.08"/><path d="M295,34L295,14" stroke-width="1.4"/><circle cx="288" cy="65.2" r="5.2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M288,70.4L288,91.9" stroke-width="2"/><path d="M288,91.9L282.2,118" stroke-width="2"/><path d="M288,91.9L293.8,118" stroke-width="2"/><rect x="274" y="119" width="28" height="5" rx="1" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.8"/><path d="M320,60L320,90.6" stroke-width="2.4"/><path d="M320,96L315.9,87L324.1,87Z" stroke="none" fill="currentColor"/><text x="295" y="146" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">rope cut</text><text x="295" y="162" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">0</text><text x="295" y="182" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none"></text>
</svg>
<figcaption>A 60 kg person. The scale shows the normal force.</figcaption>
</figure>

A scale does not feel your weight. It shows how hard it pushes you. Take up as positive:

:::formula Reading in a lift
$$N-mg=ma\quad\Rightarrow\quad N=m(g+a)$$

a upwards: +a. a downwards: −a.
:::

**Speed does not matter**, only acceleration. If the rope breaks, N = 0: you float, though your weight mg is still there.

Your blood feels it too. In a fast lift or a turning aircraft it becomes “heavier”, and the heart must work harder to lift it to the brain.

```ng-numerical
id: lift-num
title: What does the scale show?
question: A {{m}} kg person stands in a lift that accelerates downwards at {{a}} m s⁻². What force does the scale show?
var: m | 40 | 80 | 5
var: a | 0.5 | 5 | 0.5
answer: m*(10-a)
unit: N
dp: 0
tol: 1
step: $N=m(g-a)={{m}}\times(10-{{a}})$
step: $=$ **{{m*(10-a):0}} N**, instead of {{m*10}} N
```

**In one breath:** The scale shows m(g + a), whichever way the lift moves.

## Friction that answers back

```ng-figure
id: fself
title: Friction against push
svg:
<svg viewBox="0 0 340 184" role="img" aria-label="Friction against applied force: it rises equal to the push up to a peak, then drops to a lower constant value" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,150L323.8,150" stroke-width="1.4"/><path d="M328,150L321,153.2L321,146.8Z" stroke="none" fill="currentColor"/><path d="M44,150L44,20.2" stroke-width="1.4"/><path d="M44,16L47.1,23L40.9,23Z" stroke="none" fill="currentColor"/><path d="M44,150L154,50" stroke-width="2.6" class="u"/><path d="M154,50Q160,74 170,75L322,75" stroke-width="2.6"/><path d="M154,150L154,50" stroke-width="0.8" stroke-dasharray="3 4"/><path d="M44,50L154,50" stroke-width="0.8" stroke-dasharray="3 4"/><text x="286" y="168" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">push F</text><text x="52" y="20" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">friction f</text><text x="98" y="176" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">at rest</text><text x="210" y="176" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">sliding</text><text x="56" y="74" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">f = F</text><text x="256" y="112" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">kinetic: smaller</text>
</svg>
caption: The same box, pushed harder and harder.
part: 116, 84 | At rest | Static friction equals the push, whatever it is.
part: 154, 50 | The limit | The largest static friction, μₛN. A little more and the box slips.
part: 278, 75 | Sliding | Kinetic friction, smaller and nearly constant.
```

Push a box with 20 N and it stays: friction is 20 N. Push with 50 N: friction is 50 N. No push: none. **[[Static friction|static-friction]]** adjusts itself, up to a limit.

:::formula Laws of friction
Static: $f_s\le\mu_sN$

Kinetic: $f_k=\mu_kN$, with $\mu_k<\mu_s$

Nearly independent of the area of contact, and $f_k$ of the speed.
:::

μ, the [[coefficient of friction|coefficient-of-friction]], has no unit.

:::tip Do not use the limit at once
First ask whether the body is at its limit. If it rests under a push of 30 N, friction is 30 N, even if μₛN is 80 N.
:::

```ng-graph
id: fric-graph
title: Push harder
x: push (N) | 0 | 150
y: friction (N) | 0 | 100
curve: friction | x*(1-min(1,max(0,(x-10*m*s)*1000)))+0.75*10*m*s*min(1,max(0,(x-10*m*s)*1000))
slider: m | mass (kg) | 5 | 20 | 1 | 15
slider: s | static μ | 0.1 | 0.6 | 0.05 | 0.5
preset: wooden box | m=15, s=0.5
preset: on ice | m=15, s=0.1
note: Kinetic friction is taken as three quarters of the limit. The cliff is why a stuck box suddenly jerks forwards.
```

```ng-video
id: video-friction
title: Intuition on static and kinetic friction comparisons | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=J9BWNiOSGlc
channel: Khan Academy
note: Then draw the friction–push graph from memory and name its three parts.
```

```ng-numerical
id: fric-num
title: Will it move?
question: A {{m}} kg box has μₛ = 0.5 and μₖ = 0.4 with the floor. It is pushed with {{F}} N. How large is the friction?
var: m | 10 | 20 | 2
var: F | 20 | 140 | 10
let: lim = 5*m
let: s = min(1,max(0,(F-lim)*1000))
answer: F*(1-s)+4*m*s
unit: N
dp: 0
tol: 1
step: Limit: $\mu_sN=0.5\times{{10*m}}={{lim}}$ N
step: Compare it with the push of {{F}} N. Not above the limit: friction equals the push. Above it: $\mu_kN={{4*m}}$ N.
step: Friction: **{{F*(1-s)+4*m*s:0}} N**
```

**In one breath:** Static friction gives what is needed, up to μₛN; sliding friction is less.

## Push or pull?

<figure class="fig" id="pushpull">
<svg viewBox="0 0 340 180" role="img" aria-label="Pushing a roller presses it into the ground, pulling it lifts it a little" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M8,138L160,138" stroke-width="1.6"/><path d="M10,144L16,138M22,144L28,138M34,144L40,138M46,144L52,138M58,144L64,138M70,144L76,138M82,144L88,138M94,144L100,138M106,144L112,138M118,144L124,138M130,144L136,138M142,144L148,138" stroke-width="0.7"/><circle cx="110" cy="114" r="24" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="110" cy="114" r="3" fill="currentColor" stroke="none"/><path d="M110,114L40,60" stroke-width="2"/><path d="M56,72L93.8,101.7" stroke-width="2.4" class="u"/><path d="M98,105L88.4,102.6L93.4,96.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M126,84L126,106.6" stroke-width="2.4"/><path d="M126,112L122,103L130.1,103Z" stroke="none" fill="currentColor"/><text x="140" y="80" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">down part</text><text x="84" y="40" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">push</text><text x="84" y="166" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">N larger</text><path d="M170,14L170,170" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M180,138L332,138" stroke-width="1.6"/><path d="M182,144L188,138M194,144L200,138M206,144L212,138M218,144L224,138M230,144L236,138M242,144L248,138M254,144L260,138M266,144L272,138M278,144L284,138M290,144L296,138M302,144L308,138M314,144L320,138" stroke-width="0.7"/><circle cx="222" cy="114" r="24" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="222" cy="114" r="3" fill="currentColor" stroke="none"/><path d="M222,114L300,54" stroke-width="2"/><path d="M234,105L287.7,63.3" stroke-width="2.4" class="u"/><path d="M292,60L287.4,68.7L282.4,62.3Z" stroke="none" class="uf" fill="currentColor"/><path d="M198,100L198,77.4" stroke-width="2.4"/><path d="M198,72L202.1,81L193.9,81Z" stroke="none" fill="currentColor"/><text x="206" y="62" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">up part</text><text x="260" y="40" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">pull</text><text x="256" y="166" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">N smaller</text>
</svg>
<figcaption>The slanting force also presses down, or lifts.</figcaption>
</figure>

A slanting **push** has a part that presses the roller into the ground: N = mg + F sin θ. A slanting **pull** lifts a little: N = mg − F sin θ. Less N, less friction. So a lawn mower, a suitcase and a wheelchair on sand are easier to pull.

```ng-explain
id: mower-check
prompt: A 20 kg suitcase, μₖ = 0.2, is moved with 50 N at 37° to the ground (sin = 0.6). Compare the friction when it is pushed and pulled.
lines: 3
answer: Push: N = 200 + 30 = 230 N, f = 46 N. Pull: N = 170 N, f = 34 N.
```

**In one breath:** N is not always mg; find it from the up-and-down balance.

## Tilt until it slips

```ng-figure
id: tilt
title: A block at rest on a slope
svg:
<svg viewBox="0 0 340 200" role="img" aria-label="A block at rest on a slope: weight mg, normal force N, friction f up the slope; mg split into mg sin theta and mg cos theta" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,160L300,160L300,16.4Z" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.08"/><path d="M159.1,91.4L197.9,70.7L183.8,44.2L145,64.9Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M171.5,67.8L171.5,134.4" stroke-width="2.4"/><path d="M171.5,139.8L167.4,130.8L175.5,130.8Z" stroke="none" fill="currentColor"/><path d="M171.5,67.8L144.1,16.4" stroke-width="2.4" class="u"/><path d="M141.6,11.7L149.4,17.7L142.3,21.5Z" stroke="none" class="uf" fill="currentColor"/><path d="M190.9,57.5L216,44.1" stroke-width="2.4"/><path d="M220.7,41.6L214.7,49.4L210.9,42.2Z" stroke="none" fill="currentColor"/><path d="M171.5,67.8L141.6,83.7" stroke-width="1.4" stroke-dasharray="4 3"/><path d="M141.6,83.7L171.5,139.8" stroke-width="1" stroke-dasharray="3 3"/><path d="M171.5,67.8L201.3,123.9" stroke-width="1.4" stroke-dasharray="4 3"/><path d="M201.3,123.9L171.5,139.8" stroke-width="1" stroke-dasharray="3 3"/><circle cx="171.5" cy="67.8" r="3" fill="currentColor" stroke="none"/><path d="M70,160A40,40 0 0 0 65.3,141.2" stroke-width="1.2"/><text x="82" y="152" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="127.7" y="26.2" font-size="14" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">N</text><text x="177.5" y="151.8" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mg</text><text x="214.3" y="29.1" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">f</text><text x="94" y="96" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mg sin θ</text><text x="258" y="150" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mg cos θ</text>
</svg>
caption: Dashed: the weight split along the slope and into it.
part: 150, 28 | Normal force N | It balances mg cos θ.
part: 171, 112 | Weight mg | Straight down, always.
part: 262, 96 | The slope | Static friction f, up the slope, balances mg sin θ.
```

At rest: f = mg sin θ and N = mg cos θ. Tilt more, and friction grows, until it reaches its limit μₛN:

$$mg\sin\theta=\mu_s\,mg\cos\theta$$

:::formula Angle at which a body begins to slide
$$\tan\theta_{\max}=\mu_s$$

The mass drops out.
:::

This **[[angle of repose|angle-of-repose]]** is also the slope of a heap of sand or grain.

```ng-draw
id: draw-tilt
title: Draw the block on a slope
svg: ref: notes#tilt
time: 4
```

```ng-derive
id: derive-tilt
title: Find μ with a tilted board
prompt: A block lies on a board that is slowly tilted. It begins to slide at the angle θ. Show that μₛ = tan θ.
time: 5
check: Figure with mg, N and f; mg split into two parts | 1
check: $f=mg\sin\theta$ and $N=mg\cos\theta$, since the block is at rest | 1
check: At the point of slipping $f=\mu_sN$, so $\mu_s=\tan\theta$, whatever the mass | 1
```

```ng-numerical
id: tilt-num
title: How rough is the board?
question: A coin on a book begins to slide at {{q}}°. What is the coefficient of static friction?
var: q | 10 | 40 | 2
answer: tan(q*pi/180)
dp: 2
tol: 2
step: $\mu_s=\tan{{q}}^\circ=$ **{{tan(q*pi/180):2}}**, a plain number
```

**In one breath:** The slipping angle measures the friction: μₛ = tan θ.

## Down the slope

<figure class="fig" id="slide">
<svg viewBox="0 0 340 190" role="img" aria-label="A block sliding down a slope: mg sin theta down the slope, friction up the slope, the difference is left over" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,160L300,160L300,16.4Z" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.08"/><path d="M159.1,91.4L197.9,70.7L183.8,44.2L145,64.9Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M152,78.1L105.6,102.8" stroke-width="2.4"/><path d="M100.8,105.4L106.9,97.6L110.7,104.7Z" stroke="none" fill="currentColor"/><path d="M190.9,57.5L209.1,47.8" stroke-width="2.4" class="u"/><path d="M213.8,45.3L207.8,53.1L204,45.9Z" stroke="none" class="uf" fill="currentColor"/><text x="88" y="86" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mg sin θ</text><text x="206.3" y="31.1" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">f</text><path d="M70,160A40,40 0 0 0 65.3,141.2" stroke-width="1.2"/><text x="82" y="152" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text>
</svg>
<figcaption>Once it slides, mg sin θ wins and friction is kinetic.</figcaption>
</figure>

What is left over is mg sin θ − μₖ mg cos θ. Divide by m:

:::formula Sliding down a slope
$$a=g(\sin\theta-\mu_k\cos\theta)$$

Smooth slope: a = g sin θ
:::

```ng-numerical
id: slide-num
title: How fast down?
question: A crate slides down a 37° ramp (sin 0.6, cos 0.8). The coefficient of kinetic friction is {{k}}. What is its acceleration?
var: k | 0.05 | 0.6 | 0.05
answer: 10*(0.6-0.8*k)
unit: m s⁻²
dp: 1
tol: 2
step: $a=10\,(0.6-{{k:2}}\times0.8)=$ **{{10*(0.6-0.8*k):1}} m s⁻²**
```

**In one breath:** Slope pull minus friction, divided by the mass.

## Friction that drives

<figure class="fig" id="train">
<svg viewBox="0 0 340 150" role="img" aria-label="A box on the floor of an accelerating train: friction pushes it forwards. A walking foot pushes the ground back and is pushed forwards" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="10" y="30" width="150" height="66" rx="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.08"/><path d="M10,92L160,92" stroke-width="2"/><circle cx="36" cy="106" r="9" stroke-width="1.2"/><circle cx="132" cy="106" r="9" stroke-width="1.2"/><rect x="66" y="62" width="34" height="30" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><path d="M100,86L132.6,86" stroke-width="3" stroke="#E0B400"/><path d="M138,86L129,90L129,82Z" stroke="none" fill="#E0B400"/><text x="120" y="76" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">f</text><path d="M60,20L110.6,20" stroke-width="2.4"/><path d="M116,20L107,24.1L107,15.9Z" stroke="none" fill="currentColor"/><text x="130" y="24" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a</text><text x="84" y="140" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">box in a train</text><path d="M172,14L172,146" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M182,112L332,112" stroke-width="1.6"/><path d="M184,118L190,112M196,118L202,112M208,118L214,112M220,118L226,112M232,118L238,112M244,118L250,112M256,118L262,112M268,118L274,112M280,118L286,112M292,118L298,112M304,118L310,112M316,118L322,112" stroke-width="0.7"/><path d="M224,28L240,66L226,104" stroke-width="3"/><path d="M226,104L250,110L228,111Z" stroke-width="2"/><path d="M232,122L199.4,122" stroke-width="2.4"/><path d="M194,122L203,118L203,126Z" stroke="none" fill="currentColor"/><path d="M256,104L294.6,104" stroke-width="3" stroke="#E0B400"/><path d="M300,104L291,108L291,100Z" stroke="none" fill="#E0B400"/><text x="206" y="138" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">on ground</text><text x="292" y="94" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">on foot</text><text x="284" y="138" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">one step</text>
</svg>
<figcaption>Gold: friction, pointing forwards.</figcaption>
</figure>

Friction does not oppose motion. It opposes **slipping**.

The box in a train would be left behind, so friction pushes it **forwards** with the train. A foot pushes the ground back, so friction pushes the walker forwards. No friction, no walking, no driving.

But it has its limit: ma ≤ μₛmg.

:::formula Largest acceleration without slipping
$$a_{\max}=\mu_sg$$
:::

```ng-numerical
id: train-num
title: When does the box slip?
question: A box lies on the floor of a truck; μₛ = {{u}}. What is the largest acceleration of the truck at which it stays in place?
var: u | 0.1 | 0.6 | 0.05
answer: 10*u
unit: m s⁻²
dp: 1
tol: 1
step: Only friction can accelerate the box: $ma\le\mu_smg$
step: $a_{\max}={{u:2}}\times10=$ **{{10*u:1}} m s⁻²**, for any mass
```

**In one breath:** Friction opposes slipping, and so it can push forwards.

## Making it smaller

A wheel hardly rubs. It only presses a small dent into the road as it goes, and this **[[rolling friction|rolling-friction]]** is often a hundred times smaller than sliding. Hence wheels and ball bearings.

A [[lubricant]] keeps two surfaces apart. So does a cushion of air. In a healthy knee, cartilage and a film of fluid bring μ down to about 0.01, less than steel on ice.

```ng-fill
id: less-friction
title: Wanted or not?
cols: Where | Friction is
row: brakes on a wheel | [[wanted]]
row: axle in its bearing | [[unwanted: oil, balls]]
row: shoe on the floor | [[wanted]]
row: bone on bone in a joint | [[unwanted: cartilage, fluid]]
```

**In one breath:** Roll instead of slide, or slip in a film of oil or air.

## The free-body diagram

```ng-figure
id: fbd
title: From scene to diagram
svg:
<svg viewBox="0 0 340 190" role="img" aria-label="From the picture to the free-body diagram: a lamp hung by two cords, then only a dot with three arrows" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,20L150,20" stroke-width="1.6"/><path d="M16,20L22,14M28,20L34,14M40,20L46,14M52,20L58,14M64,20L70,14M76,20L82,14M88,20L94,14M100,20L106,14M112,20L118,14M124,20L130,14M136,20L142,14" stroke-width="0.7"/><path d="M34,20L82,84" stroke-width="1.6"/><path d="M130,20L82,84" stroke-width="1.6"/><path d="M82,84L82,100" stroke-width="1.6"/><path d="M66,124L74,100L90,100L98,124Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="82" cy="128" r="5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.8"/><text x="82" y="160" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">the scene</text><path d="M160,90L181.8,90" stroke-width="1.6"/><path d="M186,90L179,93.2L179,86.8Z" stroke="none" fill="currentColor"/><circle cx="256" cy="96" r="5" fill="currentColor" stroke="none"/><path d="M256,96L296,42.7" stroke-width="2.4" class="u"/><path d="M299.2,38.4L297,48L290.6,43.2Z" stroke="none" class="uf" fill="currentColor"/><path d="M256,96L216,42.7" stroke-width="2.4" class="u"/><path d="M212.8,38.4L221.4,43.2L215,48Z" stroke="none" class="uf" fill="currentColor"/><path d="M256,96L256,148.6" stroke-width="2.4"/><path d="M256,154L251.9,145L260.1,145Z" stroke="none" fill="currentColor"/><text x="200" y="34" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">by cord 1</text><text x="306" y="34" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">by cord 2</text><text x="276" y="140" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">by lamp</text><text x="250" y="176" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">the free-body diagram</text>
</svg>
caption: The knot becomes a dot. Only forces **on** it are drawn.
part: 82, 84 | The knot | We choose this one point as our body.
part: 236, 69 | Pull of cord 1 | Along the cord, away from the knot.
part: 276, 69 | Pull of cord 2 | Along the other cord.
part: 256, 122 | Pull of the lamp | As large as its weight.
```

One drawing solves most problems, the **[[free-body diagram|free-body-diagram]]**:

1. Sketch the scene.
2. **Choose one body.** Draw it as a dot.
3. Draw every force **on** it, by others: the Earth first, then all that touches it.
4. Choose axes; put one along the acceleration.
5. Write ΣF = ma for each axis. Then the next body, using the third law.

:::tip Three things that do not belong there
Forces the body exerts on others; **ma**, which is the result and not a force; and a “force of motion”.
:::

```ng-video
id: video-fbd
title: Types of forces and free body diagrams | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=IgycQzEypWM
channel: Khan Academy India - English
note: Then draw the free-body diagram of your phone lying on this table, and of the table.
```

```ng-draw
id: draw-fbd
title: Draw the lamp and its diagram
svg: ref: notes#fbd
time: 4
```

```ng-explain
id: stack-check
prompt: A 3 kg box lies on the floor with a 5 kg box on top. List the forces on the lower box, with their sizes.
lines: 3
answer: Weight 30 N down (Earth), 50 N down (upper box), 80 N up (floor). The 50 N is a contact force, not the weight of the upper box.
```

**In one breath:** One body, one dot, all forces on it, then ΣF = ma.

## Two blocks, one string

<figure class="fig" id="two">
<svg viewBox="0 0 340 176" role="img" aria-label="Two blocks of 5 and 15 kilograms joined by a string and pulled by 100 newtons: together, and the left block alone" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M10,62L330,62" stroke-width="1.6"/><path d="M12,68L18,62M24,68L30,62M36,68L42,62M48,68L54,62M60,68L66,62M72,68L78,62M84,68L90,62M96,68L102,62M108,68L114,62M120,68L126,62M132,68L138,62M144,68L150,62M156,68L162,62M168,68L174,62M180,68L186,62M192,68L198,62M204,68L210,62M216,68L222,62M228,68L234,62M240,68L246,62M252,68L258,62M264,68L270,62M276,68L282,62M288,68L294,62M300,68L306,62M312,68L318,62" stroke-width="0.7"/><rect x="40" y="32" width="42" height="30" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="61" y="52" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">5 kg</text><path d="M82,47L150,47" stroke-width="1.4"/><rect x="150" y="24" width="60" height="38" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="180" y="48" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">15 kg</text><path d="M210,47L278.6,47" stroke-width="2.4"/><path d="M284,47L275,51L275,43Z" stroke="none" fill="currentColor"/><text x="262" y="38" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">100 N</text><text x="116" y="38" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="14" y="90" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">both:</text><text x="60" y="90" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">100 = 20 a, so a = 5 m s⁻²</text><path d="M10,160L160,160" stroke-width="1.6"/><path d="M12,166L18,160M24,166L30,160M36,166L42,160M48,166L54,160M60,166L66,160M72,166L78,160M84,166L90,160M96,166L102,160M108,166L114,160M120,166L126,160M132,166L138,160M144,166L150,160" stroke-width="0.7"/><rect x="40" y="130" width="42" height="30" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="61" y="150" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">5 kg</text><path d="M82,145L134.6,145" stroke-width="2.4" class="u"/><path d="M140,145L131,149.1L131,140.9Z" stroke="none" class="uf" fill="currentColor"/><text x="116" y="134" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="176" y="140" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">left block:</text><text x="176" y="158" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">T = 5 × 5 = 25 N</text>
</svg>
<figcaption>First everything together, then one part alone.</figcaption>
</figure>

**All together** gives a, because the tension is inside and cancels. **One part alone** gives T. Choose the part with fewer forces.

```ng-explain
id: two-check
prompt: Now the 100 N pull on the 5 kg block instead. Find a and T, and say why T changed.
lines: 3
answer: a = 100/20 = 5 m s⁻², as before. T = 15 × 5 = 75 N: now the string must pull the heavier block.
```

**In one breath:** The whole for a, a part for T.

## Over a pulley

<figure class="fig" id="pulley">
<svg viewBox="0 0 340 200" role="img" aria-label="Two masses of 4 and 6 kilograms over a pulley, and the forces on each" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,18L140,18" stroke-width="1.6"/><path d="M62,18L68,12M74,18L80,12M86,18L92,12M98,18L104,12M110,18L116,12M122,18L128,12" stroke-width="0.7"/><path d="M100,18L100,44" stroke-width="1.2"/><circle cx="100" cy="60" r="18" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.15"/><circle cx="100" cy="60" r="2.5" fill="currentColor" stroke="none"/><path d="M82,60L82,120" stroke-width="1.6"/><path d="M118,60L118,136" stroke-width="1.6"/><rect x="68" y="120" width="28" height="26" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="82" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4</text><rect x="102" y="136" width="34" height="32" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="119" y="157" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">6</text><path d="M52,144L52,117.4" stroke-width="2"/><path d="M52,112L56,121L48,121Z" stroke="none" fill="currentColor"/><path d="M152,130L152,156.6" stroke-width="2"/><path d="M152,162L147.9,153L156.1,153Z" stroke="none" fill="currentColor"/><text x="44" y="132" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a</text><text x="162" y="150" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a</text><path d="M184,14L184,186" stroke-width="0.8" stroke-dasharray="2 4"/><rect x="212" y="88" width="28" height="26" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="226" y="106" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4</text><path d="M226,88L226,45.4" stroke-width="2.4" class="u"/><path d="M226,40L230.1,49L221.9,49Z" stroke="none" class="uf" fill="currentColor"/><path d="M226,114L226,144.6" stroke-width="2.4"/><path d="M226,150L221.9,141L230.1,141Z" stroke="none" fill="currentColor"/><text x="212" y="56" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="226" y="166" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">40 N</text><rect x="284" y="85" width="34" height="32" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="301" y="106" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">6</text><path d="M301,85L301,45.4" stroke-width="2.4" class="u"/><path d="M301,40L305.1,49L296.9,49Z" stroke="none" class="uf" fill="currentColor"/><path d="M301,117L301,164.6" stroke-width="2.4"/><path d="M301,170L296.9,161L305.1,161Z" stroke="none" fill="currentColor"/><text x="287" y="56" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="301" y="186" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">60 N</text>
</svg>
<figcaption>One string: the same T, the same a, one up and one down.</figcaption>
</figure>

A light string over a smooth [[pulley]] only turns the direction of the pull.

:::skeleton Two loads on one string
**6 kg, down positive:** 60 − T = 6a

**4 kg, up positive:** T − 40 = 4a

**Add:** 20 = 10a

$$\boxed{a=2\ \text{m s}^{-2},\quad T=48\ \text{N}}$$

**Check:** T lies between 40 N and 60 N.
:::

:::formula Two masses over a pulley
$$a=\frac{(m_2-m_1)\,g}{m_1+m_2}$$

$$T=\frac{2m_1m_2\,g}{m_1+m_2}$$
:::

<figure class="fig" id="trolley">
<svg viewBox="0 0 340 170" role="img" aria-label="A trolley on a table pulled by a string over a pulley with a hanging load" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,86L250,86" stroke-width="2"/><path d="M40,86L40,160" stroke-width="2"/><path d="M236,86L236,160" stroke-width="2"/><rect x="70" y="50" width="70" height="26" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><circle cx="86" cy="81" r="5" stroke-width="1.2"/><circle cx="124" cy="81" r="5" stroke-width="1.2"/><text x="105" y="68" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">M</text><path d="M140,62L258,62" stroke-width="1.4"/><circle cx="258" cy="74" r="12" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.15"/><circle cx="258" cy="74" r="2.5" fill="currentColor" stroke="none"/><path d="M270,74L270,112" stroke-width="1.4"/><rect x="256" y="112" width="28" height="26" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="270" y="130" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">m</text><path d="M140,62L180.6,62" stroke-width="2.4" class="u"/><path d="M186,62L177,66L177,58Z" stroke="none" class="uf" fill="currentColor"/><path d="M70,72L39.4,72" stroke-width="2.4"/><path d="M34,72L43,68L43,76Z" stroke="none" fill="currentColor"/><text x="176" y="52" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="46" y="62" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">f</text><path d="M270,138L270,156.6" stroke-width="2.4"/><path d="M270,162L265.9,153L274.1,153Z" stroke="none" fill="currentColor"/><text x="298" y="160" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mg</text><text x="284" y="98" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text>
</svg>
<figcaption>The same idea with a trolley: mg − T = ma and T − f = Ma.</figcaption>
</figure>

```ng-numerical
id: trolley-num
title: Pulled by a falling load
question: A trolley of {{M}} kg on a smooth table is pulled by a load of {{m}} kg hanging over a pulley. What is the acceleration?
var: M | 6 | 18 | 2
var: m | 1 | 5 | 1
answer: 10*m/(M+m)
unit: m s⁻²
dp: 2
tol: 1
step: Only the load’s weight drives, but it must move **both** masses
step: $a=\dfrac{ {{10*m}} }{ {{M}}+{{m}} }=$ **{{10*m/(M+m):2}} m s⁻²**
step: $T={{M}}a={{10*m*M/(M+m):1}}$ N, less than {{10*m}} N
```

**In one breath:** One equation per body, then add them and T is gone.

## Who pulls you round?

<figure class="fig" id="whirl">
<svg viewBox="0 0 340 160" role="img" aria-label="A stone on a string seen from above: tension inwards; when the string breaks it flies along the tangent" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="90" cy="80" r="56" stroke-width="1.2"/><circle cx="90" cy="80" r="3" fill="currentColor" stroke="none"/><path d="M90,80L146,80" stroke-width="1.4"/><circle cx="146" cy="80" r="6" fill="currentColor" stroke="none"/><path d="M140,80L109.4,80" stroke-width="3" stroke="#E0B400"/><path d="M104,80L113,76L113,84Z" stroke="none" fill="#E0B400"/><path d="M146,74L146,29.4" stroke-width="2.4"/><path d="M146,24L150.1,33L141.9,33Z" stroke="none" fill="currentColor"/><text x="120" y="70" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="158" y="40" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="90" y="154" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">string whole</text><path d="M186,14L186,150" stroke-width="0.8" stroke-dasharray="2 4"/><circle cx="246" cy="80" r="50" stroke-width="1.2"/><circle cx="246" cy="80" r="3" fill="currentColor" stroke="none"/><circle cx="296" cy="80" r="4" fill="currentColor" stroke="none"/><path d="M296,74L296,19.4" stroke-width="2.4"/><path d="M296,14L300.1,23L291.9,23Z" stroke="none" fill="currentColor"/><path d="M246,80L262,86" stroke-width="1.4"/><text x="282" y="34" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="250" y="154" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">string snapped</text>
</svg>
<figcaption>Gold: the net force, towards the centre. Without it the stone goes straight on.</figcaption>
</figure>

On a circle a = v²/R towards the centre. So something must be left over in that direction:

:::formula Centripetal force
$$f_c=\frac{mv^2}{R}=m\omega^2R$$

Towards the centre.
:::

**[[Centripetal force|centripetal-force]]** is not a new force. It is a **job**, and some real force has to do it.

```ng-fill
id: who-pulls
title: Who does the job?
cols: Motion | Centripetal force
row: stone on a string | [[tension]]
row: planet round the Sun | [[gravity]]
row: car on a level bend | [[static friction]]
row: electron in an atom (Bohr) | [[electric force]]
```

:::tip Nothing pushes you outwards
In a bend you feel pressed against the door. It is the door that pushes you **inwards**; your body only wants to go straight on.
:::

```ng-video
id: video-circle
title: Centripetal force and acceleration intuition | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=vZOk8NnjILg
channel: Khan Academy
note: Then draw the stone at four places on its circle, with v and the net force at each.
```

```ng-numerical
id: string-num
title: Will the string hold?
question: A {{m}} kg stone moves in a circle of radius {{r}} m at {{v}} m s⁻¹ on a smooth table. What is the tension in the string?
var: m | 0.1 | 0.5 | 0.1
var: r | 0.5 | 2 | 0.5
var: v | 2 | 8 | 1
answer: m*v*v/r
unit: N
dp: 1
tol: 2
step: $T=\dfrac{mv^2}{R}=\dfrac{ {{m}}\times{{v}}^2 }{ {{r}} }=$ **{{m*v*v/r:1}} N**
```

**In one breath:** Turning needs a net force mv²/R, supplied by something real.

## The level bend

<figure class="fig" id="level">
<svg viewBox="0 0 340 176" role="img" aria-label="A car on a level bend seen from behind: weight down, normal force up, friction towards the centre" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,136L324,136" stroke-width="2"/><path d="M153,127.7L153,105.5L163.4,80.5L216.6,80.5L227,105.5L227,127.7Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><rect x="156" y="126" width="13.3" height="10" rx="1" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><rect x="210.7" y="126" width="13.3" height="10" rx="1" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><circle cx="190" cy="108" r="3" fill="currentColor" stroke="none"/><path d="M190,108L190,45.4" stroke-width="2.4" class="u"/><path d="M190,40L194.1,49L185.9,49Z" stroke="none" class="uf" fill="currentColor"/><path d="M190,108L190,162.6" stroke-width="2.4"/><path d="M190,168L185.9,159L194.1,159Z" stroke="none" fill="currentColor"/><path d="M152,128L89.4,128" stroke-width="3" stroke="#E0B400"/><path d="M84,128L93,124L93,132.1Z" stroke="none" fill="#E0B400"/><text x="204" y="50" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">N</text><text x="206" y="166" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mg</text><text x="116" y="118" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">friction f</text><path d="M60,100L32.2,100" stroke-width="1.6"/><path d="M28,100L35,96.8L35,103.2Z" stroke="none" fill="currentColor"/><text x="56" y="90" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">to the centre</text>
</svg>
<figcaption>Seen from behind. Only friction points to the centre.</figcaption>
</figure>

Up and down: N = mg. Towards the centre there is only **static** friction, because the tyre does not slip sideways:

$$\frac{mv^2}{R}\le\mu_s\,mg$$

:::formula Safe speed on a level bend
$$v_{\max}=\sqrt{\mu_sRg}$$

The mass drops out: the same for a bus and a scooter.
:::

```ng-graph
id: bend-graph
title: How fast round the bend?
x: radius (m) | 0 | 200
y: safe speed (km/h) | 0 | 160
curve: dry | 3.6*sqrt(d*10*x)
curve: wet | 3.6*sqrt(w*10*x)
slider: d | μ dry | 0.5 | 1 | 0.05 | 0.8
slider: w | μ wet or icy | 0.05 | 0.5 | 0.05 | 0.2
preset: rain | d=0.8, w=0.2
preset: ice | d=0.8, w=0.05
note: At a quarter of the grip the curve is half as high, at every radius.
```

```ng-numerical
id: bend-num
title: Will the cyclist slip?
question: What is the largest speed for a cyclist in a bend of radius {{r}} m if μₛ = {{u}}?
var: r | 5 | 30 | 5
var: u | 0.1 | 0.8 | 0.1
answer: sqrt(u*r*10)
unit: m s⁻¹
dp: 1
tol: 2
step: $v_{\max}=\sqrt{ {{u}}\times{{r}}\times10 }=$ **{{sqrt(u*r*10):1}} m s⁻¹**
step: That is {{3.6*sqrt(u*r*10):0}} km/h
```

**In one breath:** v² can be at most μₛRg.

## Lean the road

```ng-figure
id: bank
title: A banked road
svg:
<svg viewBox="0 0 340 200" role="img" aria-label="A car on a banked road without friction: the normal force leans inwards; its level part N sin theta points to the centre" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,184L300,184L300,70.9Z" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.08"/><g transform="rotate(-22 182.4 118.4)"><path d="M154.4,112.1L154.4,95.3L162.2,76.4L202.6,76.4L210.4,95.3L210.4,112.1Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><rect x="156.6" y="110.8" width="10.1" height="7.6" rx="1" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><rect x="198.1" y="110.8" width="10.1" height="7.6" rx="1" stroke-width="1.2" fill="currentColor" fill-opacity="1"/></g><path d="M174.2,98L145.5,27" stroke-width="2.4" class="u"/><path d="M143.4,22L150.6,28.8L143.1,31.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M174.2,98L174.2,168.6" stroke-width="2.4"/><path d="M174.2,174L170.1,165L178.2,165Z" stroke="none" fill="currentColor"/><path d="M174.2,98L148.8,98" stroke-width="3" stroke="#E0B400"/><path d="M143.4,98L152.4,93.9L152.4,102Z" stroke="none" fill="#E0B400"/><path d="M143.4,98L143.4,22" stroke-width="1" stroke-dasharray="3 3"/><path d="M174.2,98L174.2,22" stroke-width="1.2" stroke-dasharray="4 3"/><path d="M174.2,22L143.4,22" stroke-width="1" stroke-dasharray="3 3"/><circle cx="174.2" cy="98" r="3" fill="currentColor" stroke="none"/><path d="M64,184A44,44 0 0 0 60.8,167.5" stroke-width="1.2"/><text x="76" y="177" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="133.4" y="26" font-size="14" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">N</text><text x="186.2" y="162.2" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg</text><text x="134.2" y="102" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">N sin θ</text><text x="182.2" y="42" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">N cos θ</text><path d="M56,40L26.2,40" stroke-width="1.6"/><path d="M22,40L29,36.9L29,43.1Z" stroke="none" fill="currentColor"/><text x="16" y="28" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">to the centre</text>
</svg>
caption: No friction here. The road itself pushes the car round.
part: 152, 36 | Normal force N | Leans inwards with the road. Larger than mg.
part: 171, 138 | Weight mg | Balanced by N cos θ.
part: 262, 140 | The road | Raised at the outer edge by the angle θ.
```

Raise the outer edge (**[[banking]]**), and N leans towards the centre:

- up and down: N cos θ = mg
- to the centre: N sin θ = mv²/R

Divide the second by the first:

:::formula Best speed on a banked road
$$\tan\theta=\frac{v_0^2}{Rg}\qquad v_0=\sqrt{Rg\tan\theta}$$

At v₀ no friction is needed, and the tyres last longer.
:::

```ng-draw
id: draw-bank
title: Draw a car on a banked road
svg: ref: notes#bank
time: 5
```

```ng-numerical
id: bank-num
title: At what speed is friction idle?
question: A bend of radius {{r}} m is banked at {{q}}°. What is the best speed?
var: r | 50 | 300 | 50
var: q | 5 | 20 | 1
answer: sqrt(r*10*tan(q*pi/180))
unit: m s⁻¹
dp: 1
tol: 2
step: $\tan{{q}}^\circ={{tan(q*pi/180):3}}$
step: $v_0=\sqrt{ {{r}}\times10\times{{tan(q*pi/180):3}} }=$ **{{sqrt(r*10*tan(q*pi/180)):1}} m s⁻¹**
```

**In one breath:** On a banked road N itself does the turning.

## Banking and friction together

<figure class="fig" id="bankf">
<svg viewBox="0 0 340 200" role="img" aria-label="A fast car on a banked road: friction points down the slope and helps the normal force" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,184L300,184L300,70.9Z" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.08"/><g transform="rotate(-22 182.4 118.4)"><path d="M154.4,112.1L154.4,95.3L162.2,76.4L202.6,76.4L210.4,95.3L210.4,112.1Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><rect x="156.6" y="110.8" width="10.1" height="7.6" rx="1" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><rect x="198.1" y="110.8" width="10.1" height="7.6" rx="1" stroke-width="1.2" fill="currentColor" fill-opacity="1"/></g><path d="M174.2,98L145.5,27" stroke-width="2.4" class="u"/><path d="M143.4,22L150.6,28.8L143.1,31.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M174.2,98L174.2,168.6" stroke-width="2.4"/><path d="M174.2,174L170.1,165L178.2,165Z" stroke="none" fill="currentColor"/><path d="M154.9,125.2L111.7,142.6" stroke-width="2.4"/><path d="M106.7,144.6L113.6,137.5L116.6,145Z" stroke="none" fill="currentColor"/><circle cx="174.2" cy="98" r="3" fill="currentColor" stroke="none"/><path d="M64,184A44,44 0 0 0 60.8,167.5" stroke-width="1.2"/><text x="76" y="177" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="133.4" y="26" font-size="14" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">N</text><text x="186.2" y="162.2" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg</text><text x="104" y="130" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">f</text><path d="M56,40L26.2,40" stroke-width="1.6"/><path d="M22,40L29,36.9L29,43.1Z" stroke="none" fill="currentColor"/><text x="16" y="28" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">to the centre</text>
</svg>
<figcaption>Faster than v₀: the car tends to slide up, so friction points down the slope.</figcaption>
</figure>

With friction at its limit f = μₛN the two equations are

- N cos θ = mg + f sin θ
- N sin θ + f cos θ = mv²/R

:::formula Largest speed on a banked road
$$v_{\max}=\sqrt{Rg\,\frac{\mu_s+\tan\theta}{1-\mu_s\tan\theta}}$$
:::

Test it: θ = 0 gives √(μₛRg), and μₛ = 0 gives v₀. **Slower** than v₀ friction turns round and points up the slope; a parked car stays only if tan θ ≤ μₛ.

```ng-derive
id: derive-bank
title: Derive the largest speed
prompt: A car goes round a bend of radius R, banked at θ, with coefficient of static friction μₛ. Derive the largest safe speed.
time: 9
check: Figure with N, mg and f down the slope | 1
check: $N\cos\theta=mg+f\sin\theta$ | 1
check: $N\sin\theta+f\cos\theta=\dfrac{mv^2}{R}$ | 1
check: $f=\mu_sN$, then the second equation divided by the first | 1
check: Top and bottom divided by cos θ: $v_{\max}^2=Rg\,\dfrac{\mu_s+\tan\theta}{1-\mu_s\tan\theta}$ | 1
```

```ng-explain
id: bankf-check
prompt: R = 50 m, tan θ = 0.2, μₛ = 0.8. Compare v₀, the limit on a level road and the limit on this road.
lines: 3
answer: v₀ = √100 = 10 m s⁻¹. Level: √400 = 20 m s⁻¹. Banked: √(500 × 1.0/0.84) = 24.4 m s⁻¹.
```

**In one breath:** Above v₀ friction helps down the slope, below v₀ up the slope.

## The six puzzles, answered

1. **Truck and fly:** equal forces. The accelerations differ, because the masses do.
2. **Steady lift:** no change. Only acceleration changes the scale.
3. **The stuck box:** exactly 100 N. It answers the push, whatever μₛN may be.
4. **Horse and cart:** the pair acts on two bodies. The ground pushes the horse forwards.
5. **The bag:** at 5° the line pulls with 100 ÷ (2 sin 5°) = 574 N, almost six times the bag’s weight. Level: never.
6. **Wet road:** v goes as √μ. A quarter of the grip, **half** the speed.

```ng-explain
id: friend
prompt: Explain to a friend why a book lying on a table does not show Newton’s third law, although its two forces are equal and opposite.
lines: 3
answer: Both forces act on the book, so they cannot be a pair. They are equal because the book is at rest (first law). The partner of the weight is the book’s pull on the Earth.
```

**In one breath:** Name the pushers, add the arrows, and what is left over is ma.
