# Ch 18 · Neural Control and Coordination

Read this line aloud. Light from the page has just become a signal in your eye. The signal ran to the back of your head, was turned into words, and orders went out to your tongue.  In this chapter you follow such a message from start to end. At every step ask: **where is the message now, and what carries it?**

:::tip You need from earlier
- **A cell membrane lets some things through and pumps others** with ATP (Ch 8, Cell: The Unit of Life).
- **Nervous tissue** is made of neurons and their helper cells (Ch 7, Structural Organisation in Animals).
- **The nerves can speed up the heart or slow it down** (Ch 15, Body Fluids and Circulation).
- **A motor neuron orders a muscle to pull**, with acetylcholine (Ch 17, Locomotion and Movement).
:::

*Read alongside NCERT Biology, Chapter 18 ([ncert.nic.in/textbook/pdf/kebo118.pdf](https://ncert.nic.in/textbook/pdf/kebo118.pdf)). In every drawing gold is the message: the road it takes, or the place where it is now.*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 230" role="img" aria-label="Six puzzles: a numb tooth, a knocked toe, a hot cup, a finger that misses the nose, a still arm with lost words, awake at three in the morning" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,6H102q8,0 8,8V104q0,8 -8,8H14q-8,0 -8,-8V14q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M14,6H102q8,0 8,8V104q0,8 -8,8H14q-8,0 -8,-8V14q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><circle cx="19" cy="19" r="9" fill="currentColor" stroke="none"/><text x="19" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><path d="M126,6H214q8,0 8,8V104q0,8 -8,8H126q-8,0 -8,-8V14q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M126,6H214q8,0 8,8V104q0,8 -8,8H126q-8,0 -8,-8V14q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><circle cx="131" cy="19" r="9" fill="currentColor" stroke="none"/><text x="131" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><path d="M238,6H326q8,0 8,8V104q0,8 -8,8H238q-8,0 -8,-8V14q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M238,6H326q8,0 8,8V104q0,8 -8,8H238q-8,0 -8,-8V14q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><circle cx="243" cy="19" r="9" fill="currentColor" stroke="none"/><text x="243" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><path d="M14,118H102q8,0 8,8V216q0,8 -8,8H14q-8,0 -8,-8V126q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M14,118H102q8,0 8,8V216q0,8 -8,8H14q-8,0 -8,-8V126q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><circle cx="19" cy="131" r="9" fill="currentColor" stroke="none"/><text x="19" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><path d="M126,118H214q8,0 8,8V216q0,8 -8,8H126q-8,0 -8,-8V126q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M126,118H214q8,0 8,8V216q0,8 -8,8H126q-8,0 -8,-8V126q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><circle cx="131" cy="131" r="9" fill="currentColor" stroke="none"/><text x="131" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><path d="M238,118H326q8,0 8,8V216q0,8 -8,8H238q-8,0 -8,-8V126q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M238,118H326q8,0 8,8V216q0,8 -8,8H238q-8,0 -8,-8V126q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><circle cx="243" cy="131" r="9" fill="currentColor" stroke="none"/><text x="243" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><path d="M36,50C36,38 48,40 54,43C60,40 72,38 72,50C72,62 66,66 65,80C64,90 58,90 57,78C56,70 52,70 51,78C50,90 44,90 43,80C42,66 36,62 36,50Z" fill="var(--surface, #fff)" stroke="none"/><path d="M36,50C36,38 48,40 54,43C60,40 72,38 72,50C72,62 66,66 65,80C64,90 58,90 57,78C56,70 52,70 51,78C50,90 44,90 43,80C42,66 36,62 36,50Z" fill="currentColor" fill-opacity="0.1" stroke-width="1.2"/><path d="M104,30L82,56" stroke-width="5"/><path d="M104,30L82,56" stroke="var(--surface, #fff)" stroke-width="3"/><path d="M82,56L72,70M108,34L100,26M106,28L110,23" stroke-width="1.4"/><text x="58" y="106" font-size="10.2" text-anchor="middle" fill="currentColor" stroke="none">drilled, no pain</text><path d="M122,40C132,44 136,56 146,62C160,68 172,66 178,74C182,82 174,86 164,86H128C122,86 120,80 120,74Z" fill="var(--surface, #fff)" stroke="none"/><path d="M122,40C132,44 136,56 146,62C160,68 172,66 178,74C182,82 174,86 164,86H128C122,86 120,80 120,74Z" fill="currentColor" fill-opacity="0.08" stroke-width="1.2"/><path d="M172,72q5,1 5,6" stroke-width="1"/><path d="M186,88L190,72L204,68L214,76L216,88Z" fill="var(--surface, #fff)" stroke="none"/><path d="M186,88L190,72L204,68L214,76L216,88Z" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M184,62l5,-8M178,60l0,-9M190,68l8,-5" stroke-width="1.6"/><text x="170" y="106" font-size="9.8" text-anchor="middle" fill="currentColor" stroke="none">first knock, then ache</text><path d="M250,46H286V70C286,80 280,84 268,84S250,80 250,70Z" fill="var(--surface, #fff)" stroke="none"/><path d="M250,46H286V70C286,80 280,84 268,84S250,80 250,70Z" fill="currentColor" fill-opacity="0.1" stroke-width="1.2"/><path d="M286,52C298,52 298,70 284,70M258,40q-4,-6 0,-10q4,-5 0,-9M270,40q-4,-6 0,-10q4,-5 0,-9" stroke-width="1.3"/><path d="M296,84L320,60M315.2,61.4L320,60L318.6,64.8" stroke="#E0B400" stroke-width="2"/><path d="M326,72L304,96" stroke-width="1.4" stroke-dasharray="3 3"/><path d="M308,78l12,12M320,78l-12,12" stroke-width="1.6"/><text x="276" y="106" font-size="10.2" text-anchor="middle" fill="currentColor" stroke="none">never back</text><path d="M30,214V196C20,186 20,150 48,146C70,146 72,160 72,166L80,178L72,182V192C70,196 64,196 60,196V214" fill="var(--surface, #fff)" stroke="none"/><path d="M30,214V196C20,186 20,150 48,146C70,146 72,160 72,166L80,178L72,182V192C70,196 64,196 60,196V214" fill="currentColor" fill-opacity="0.08" stroke-width="1.2"/><circle cx="62" cy="168" r="2" fill="currentColor" stroke="none"/><path d="M108,204C100,190 92,176 86,162" stroke-width="6"/><path d="M108,204C100,190 92,176 86,162" stroke="var(--surface, #fff)" stroke-width="4"/><path d="M85,158C86,150 92,148 88,140" stroke-width="1.2" stroke-dasharray="2 3"/><text x="92" y="216" font-size="10.2" text-anchor="middle" fill="currentColor" stroke="none">misses</text><path d="M158,144a12,12 0 1 0 24,0a12,12 0 1 0 -24,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M158,144a12,12 0 1 0 24,0a12,12 0 1 0 -24,0Z" fill="currentColor" fill-opacity="0.08" stroke-width="1.2"/><path d="M170,132A12,12 0 0 1 170,156Z" fill="currentColor" fill-opacity=".5" stroke="none"/><path d="M160,158H180C188,160 190,168 192,196L186,197L181,172V206H159V172L154,197L148,196C150,168 152,160 160,158Z" fill="var(--surface, #fff)" stroke="none"/><path d="M160,158H180C188,160 190,168 192,196L186,197L181,172V206H159V172L154,197L148,196C150,168 152,160 160,158Z" fill="currentColor" fill-opacity="0.08" stroke-width="1.2"/><path d="M160,158L159,172L154,197L148,196C150,168 152,160 160,158Z" fill="var(--surface, #fff)" stroke="none"/><path d="M160,158L159,172L154,197L148,196C150,168 152,160 160,158Z" fill="currentColor" fill-opacity="0.6" stroke-width="1.2"/><path d="M188,140h22v14h-15l-5,6v-6h-2z" stroke-width="1.1"/><text x="199" y="151" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">...</text><text x="170" y="218" font-size="9.8" text-anchor="middle" fill="currentColor" stroke="none">arm still, words gone</text><path d="M248,170a22,22 0 1 0 44,0a22,22 0 1 0 -44,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M248,170a22,22 0 1 0 44,0a22,22 0 1 0 -44,0Z" fill="currentColor" fill-opacity="0.06" stroke-width="1.2"/><path d="M270,170V154M270,170L282,170" stroke-width="2"/><circle cx="288" cy="170" r="1" fill="currentColor" stroke="none"/><circle cx="285.588" cy="179" r="1" fill="currentColor" stroke="none"/><circle cx="279" cy="185.588" r="1" fill="currentColor" stroke="none"/><circle cx="270" cy="188" r="1" fill="currentColor" stroke="none"/><circle cx="261" cy="185.588" r="1" fill="currentColor" stroke="none"/><circle cx="254.412" cy="179" r="1" fill="currentColor" stroke="none"/><circle cx="252" cy="170" r="1" fill="currentColor" stroke="none"/><circle cx="254.412" cy="161" r="1" fill="currentColor" stroke="none"/><circle cx="261" cy="154.412" r="1" fill="currentColor" stroke="none"/><circle cx="270" cy="152" r="1" fill="currentColor" stroke="none"/><circle cx="279" cy="154.412" r="1" fill="currentColor" stroke="none"/><circle cx="285.588" cy="161" r="1" fill="currentColor" stroke="none"/><path d="M314,136A14,14 0 1 0 322,158A12,12 0 0 1 314,136Z" fill="var(--surface, #fff)" stroke="none"/><path d="M314,136A14,14 0 1 0 322,158A12,12 0 0 1 314,136Z" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><text x="282" y="208" font-size="10.2" text-anchor="middle" fill="currentColor" stroke="none">3 am, wide awake</text>
</svg>
<figcaption>Six puzzles. In each one a message is blocked, slowed, turned back or sent to the wrong place.</figcaption>
</figure>

1. The dentist gives you an injection and drills. The tooth is alive, the drill is real. **You feel no pain.**
2. You knock your toe against a stone. **You feel the knock at once. The ache comes about a second later.** It is the same toe.
3. A hot cup burns your finger, and the news reaches your brain. **Why does a message never run back** along the same chain of cells to the finger?
4. A man has strong arms and good eyes. Yet when he tries to touch his nose, **his finger misses**.
5. A woman wakes up and cannot move her **right arm**. She has also **lost her words**. Her arm and her tongue are healthy.
6. Your cousin flies from Delhi to New York. For days they are **wide awake at three in the morning**.

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 and guess in a few words where each message is stopped or changed. Leave space for a better answer later.
lines: 3
answer: Keep the page. The last section goes through all six.
```

**In one breath:** Six puzzles, one question: where is the message now, and what carries it?

## Two ways to send an order

You run for a bus. The muscles need more oxygen, so you breathe faster, the heart beats faster and more blood flows. No organ did this alone.

**Coordination** is the process in which two or more organs work together and complement one another. It keeps the inside of the body steady: **[[homeostasis]]**.

Two systems do it jointly:

```ng-compare
id: two-roads
title: Nerves and hormones
cols: Neural system | Endocrine system
row: Carrier | impulses in fibres | hormones in blood
row: Reaches | one exact point | every cell that has the receptor
row: Speed | very fast | slower
row: Effect | short | often long
```

```ng-explain
id: roads-check
prompt: You jerk back from a car horn. Over the next years you grow taller. Which system leads in each, and why does it suit the job?
lines: 2
answer: The horn: neural system, fast and exact. Growth: hormones, slow and acting on the whole body for a long time.
```

**In one breath:** Nerves are fast and point to point, hormones are slower and reach everywhere.

## From a net to a brain

<figure class="fig" id="nets">
<svg viewBox="0 0 340 158" role="img" aria-label="Neural systems of Hydra, an insect and a human" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M12,4H104q8,0 8,8V146q0,8 -8,8H12q-8,0 -8,-8V12q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M12,4H104q8,0 8,8V146q0,8 -8,8H12q-8,0 -8,-8V12q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M124,4H216q8,0 8,8V146q0,8 -8,8H124q-8,0 -8,-8V12q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M124,4H216q8,0 8,8V146q0,8 -8,8H124q-8,0 -8,-8V12q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M236,4H328q8,0 8,8V146q0,8 -8,8H236q-8,0 -8,-8V12q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M236,4H328q8,0 8,8V146q0,8 -8,8H236q-8,0 -8,-8V12q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M50,52C40,46 30,36 26,22M66,52C76,46 86,36 90,22M52,51C54,40 50,28 46,18M64,51C62,40 66,28 70,18" stroke-width="1.2"/><path d="M49,114C43,90 43,62 50,50H66C73,62 73,90 67,114Z" fill="var(--surface, #fff)" stroke="none"/><path d="M49,114C43,90 43,62 50,50H66C73,62 73,90 67,114Z" class="uf" fill="currentColor" fill-opacity="0.1" stroke-width="1.2"/><path d="M52,60L64,62L60,78L50,76L52,60M60,78L67,84L63,98L54,92L50,76M54,92L54,107L63,98M54,92L60,78" stroke="#E0B400" stroke-width="1.3"/><circle cx="52" cy="60" r="2.3" fill="currentColor" stroke="none"/><circle cx="64" cy="62" r="2.3" fill="currentColor" stroke="none"/><circle cx="50" cy="76" r="2.3" fill="currentColor" stroke="none"/><circle cx="60" cy="78" r="2.3" fill="currentColor" stroke="none"/><circle cx="67" cy="84" r="2.3" fill="currentColor" stroke="none"/><circle cx="54" cy="92" r="2.3" fill="currentColor" stroke="none"/><circle cx="63" cy="98" r="2.3" fill="currentColor" stroke="none"/><circle cx="54" cy="107" r="2.3" fill="currentColor" stroke="none"/><path d="M159,30a11,9 0 1 0 22,0a11,9 0 1 0 -22,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M159,30a11,9 0 1 0 22,0a11,9 0 1 0 -22,0Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><path d="M157,52a13,14 0 1 0 26,0a13,14 0 1 0 -26,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M157,52a13,14 0 1 0 26,0a13,14 0 1 0 -26,0Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><path d="M157,68C154,90 160,112 170,120C180,112 186,90 183,68Z" fill="var(--surface, #fff)" stroke="none"/><path d="M157,68C154,90 160,112 170,120C180,112 186,90 183,68Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><path d="M164,22L154,12M176,22L186,12M158,48L140,38M182,48L200,38M157,54L138,60M183,54L202,60M159,60L144,78M181,60L196,78" stroke-width="1.2"/><path d="M170,30V112" stroke="#E0B400" stroke-width="2"/><path d="M170,44L160,48M170,44L180,48M170,56L160,60M170,56L180,60M170,76L161,80M170,76L179,80M170,92L162,96M170,92L178,96" stroke="#E0B400" stroke-width="1.1"/><path d="M163,30a7,4.6 0 1 0 14,0a7,4.6 0 1 0 -14,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M163,30a7,4.6 0 1 0 14,0a7,4.6 0 1 0 -14,0Z" fill="#E0B400" fill-opacity="0.9" stroke-width="1.2"/><path d="M166.6,44a3.4,3.4 0 1 0 6.8,0a3.4,3.4 0 1 0 -6.8,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M166.6,44a3.4,3.4 0 1 0 6.8,0a3.4,3.4 0 1 0 -6.8,0Z" fill="#E0B400" fill-opacity="0.9" stroke-width="1.2"/><path d="M166.6,56a3.4,3.4 0 1 0 6.8,0a3.4,3.4 0 1 0 -6.8,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M166.6,56a3.4,3.4 0 1 0 6.8,0a3.4,3.4 0 1 0 -6.8,0Z" fill="#E0B400" fill-opacity="0.9" stroke-width="1.2"/><path d="M166.6,76a3.4,3.4 0 1 0 6.8,0a3.4,3.4 0 1 0 -6.8,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M166.6,76a3.4,3.4 0 1 0 6.8,0a3.4,3.4 0 1 0 -6.8,0Z" fill="#E0B400" fill-opacity="0.9" stroke-width="1.2"/><path d="M166.6,92a3.4,3.4 0 1 0 6.8,0a3.4,3.4 0 1 0 -6.8,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M166.6,92a3.4,3.4 0 1 0 6.8,0a3.4,3.4 0 1 0 -6.8,0Z" fill="#E0B400" fill-opacity="0.9" stroke-width="1.2"/><path d="M166.6,108a3.4,3.4 0 1 0 6.8,0a3.4,3.4 0 1 0 -6.8,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M166.6,108a3.4,3.4 0 1 0 6.8,0a3.4,3.4 0 1 0 -6.8,0Z" fill="#E0B400" fill-opacity="0.9" stroke-width="1.2"/><path d="M268,28a14,14 0 1 0 28,0a14,14 0 1 0 -28,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M268,28a14,14 0 1 0 28,0a14,14 0 1 0 -28,0Z" class="uf" fill="currentColor" fill-opacity="0.08" stroke-width="1.2"/><path d="M276,42H288V48C304,50 308,58 310,72L316,100L309,102L300,74L299,122H265L264,74L255,102L248,100L254,72C256,58 260,50 276,48Z" fill="var(--surface, #fff)" stroke="none"/><path d="M276,42H288V48C304,50 308,58 310,72L316,100L309,102L300,74L299,122H265L264,74L255,102L248,100L254,72C256,58 260,50 276,48Z" class="uf" fill="currentColor" fill-opacity="0.08" stroke-width="1.2"/><path d="M271,28C270,18 293,16 294,27C295,35 286,36 283,34C278,36 272,34 271,28Z" fill="var(--surface, #fff)" stroke="none"/><path d="M271,28C270,18 293,16 294,27C295,35 286,36 283,34C278,36 272,34 271,28Z" fill="#E0B400" fill-opacity="0.9" stroke-width="1.2"/><path d="M282,34V108" stroke="#E0B400" stroke-width="2.4"/><path d="M282,54L262,61M282,54L302,61M282,64L268,71M282,64L296,71M282,74L270,81M282,74L294,81M282,84L270,91M282,84L294,91M282,94L270,101M282,94L294,101" stroke="#E0B400" stroke-width="1.1"/><path d="M262,61L252,98M302,61L312,98M282,108L272,121M282,108L292,121" stroke="#E0B400" stroke-width="1.1"/><text x="58" y="134" font-size="11" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">Hydra</text><text x="58" y="147" font-size="9.8" text-anchor="middle" fill="currentColor" stroke="none">a net</text><text x="170" y="134" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">insect</text><text x="170" y="147" font-size="9.8" text-anchor="middle" fill="currentColor" stroke="none">brain and ganglia</text><text x="282" y="134" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">human</text><text x="282" y="147" font-size="9.8" text-anchor="middle" fill="currentColor" stroke="none">brain and spinal cord</text>
</svg>
<figcaption>Gold: the road of the messages. It gathers into a cord, and at the front into a brain.</figcaption>
</figure>

All animals with a neural system build it from the same cell: the **[[neuron]]**. It can **detect, receive and transmit** a **[[stimulus]]**. What changes is the plan:

- ***Hydra***: a simple **network** of neurons. No centre.
- **Insects**: a **brain**, a number of **[[ganglia|ganglion]]** and neural tissues.
- **Vertebrates**: a **more developed** system.

A centre can compare what the eyes say with what the ears say.

```ng-explain
id: net-check
prompt: Touch one tentacle of *Hydra* hard, and the whole body shrinks. Why can it not pull in only that tentacle as neatly as you pull back one finger?
lines: 2
answer: Its neurons form a net, so the message spreads in all directions. There is no centre that sends an order to one exact place.
```

**In one breath:** A net, then knots, then a brain.

## In along one road, out along another

<figure class="fig" id="loop">
<svg viewBox="0 4 230 132" role="img" aria-label="A message goes in along an afferent fibre and an order comes out along an efferent fibre" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M134,14H206q16,0 16,16V110q0,16 -16,16H134q-16,0 -16,-16V30q0,-16 16,-16Z" fill="var(--surface, #fff)" stroke="none"/><path d="M134,14H206q16,0 16,16V110q0,16 -16,16H134q-16,0 -16,-16V30q0,-16 16,-16Z" class="uf" fill="currentColor" fill-opacity="0.08" stroke-width="1.2"/><text x="170" y="34" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">CNS</text><text x="176" y="49" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">brain and</text><text x="176" y="61" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">spinal cord</text><text x="176" y="112" font-size="10.5" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">decides</text><path d="M14,14H64q6,0 6,6V48q0,6 -6,6H14q-6,0 -6,-6V20q0,-6 6,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M14,14H64q6,0 6,6V48q0,6 -6,6H14q-6,0 -6,-6V20q0,-6 6,-6Z" class="uf" fill="currentColor" fill-opacity="0.1" stroke-width="1.2"/><text x="39" y="31" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">skin,</text><text x="39" y="44" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">eye, gut</text><path d="M14,88H64q6,0 6,6V122q0,6 -6,6H14q-6,0 -6,-6V94q0,-6 6,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M14,88H64q6,0 6,6V122q0,6 -6,6H14q-6,0 -6,-6V94q0,-6 6,-6Z" class="uf" fill="currentColor" fill-opacity="0.1" stroke-width="1.2"/><text x="39" y="105" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">muscle,</text><text x="39" y="118" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">gland</text><path d="M72,34H150C160,34 160,34 160,40" stroke-width="0.01"/><path d="M72,40H118" stroke="#E0B400" stroke-width="2.6"/><path d="M110.7,37.1L116,40L110.7,42.9" stroke="#E0B400" stroke-width="1.8"/><path d="M118,102H74" stroke="#E0B400" stroke-width="2.6"/><path d="M77.3,104.9L72,102L77.3,99.1" stroke="#E0B400" stroke-width="1.8"/><text x="95" y="30" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">afferent</text><text x="95" y="120" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">efferent</text><path d="M124,40C138,42 138,70 137,78C136,94 132,101 124,102" stroke="#E0B400" stroke-width="1.6" stroke-dasharray="3 3"/>
</svg>
<figcaption>The way in and the way out are different fibres.</figcaption>
</figure>

The human neural system has two parts:

- The **central neural system (CNS)**: **brain and spinal cord**. Here information is processed and orders are made.
- The **peripheral neural system (PNS)**: **all the nerves** of the body that belong to the CNS.

The fibres of the PNS run one way each:

- **[[Afferent|afferent]] fibres**: from tissues and organs **to the CNS**.
- **[[Efferent|efferent]] fibres**: **from the CNS** to muscles, glands and other organs.

```ng-mnemonic
id: aff-eff
title: Which way does it run?
trick: **A**fferent **A**rrives, **E**fferent **E**xits
meaning: Afferent fibres bring impulses to the CNS. Efferent fibres take orders out of it.
prompt: Which fibres run to the CNS, and which run away from it?
```

```ng-fill
id: loop-fill
title: Quick check: afferent or efferent?
cols: Message | Fibre
row: your tongue reports salt | [[afferent]]
row: the calf muscle is told to pull | [[efferent]]
row: the full bladder reports | [[afferent]]
row: a sweat gland is told to work | [[efferent]]
```

**In one breath:** News comes in, orders go out, and the centre lies between.

## Who gets the orders?

<figure class="fig" id="tree">
<svg viewBox="0 0 340 192" role="img" aria-label="Divisions of the human neural system" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M170,30V40M66,52V40H254V52M254,84V94M170,106V94H290V106M290,138V150M236,162V150H304V162" stroke-width="1.2"/><path d="M100,8H240q6,0 6,6V24q0,6 -6,6H100q-6,0 -6,-6V14q0,-6 6,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M100,8H240q6,0 6,6V24q0,6 -6,6H100q-6,0 -6,-6V14q0,-6 6,-6Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.2"/><text x="170.0" y="23" font-size="10.8" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">human neural system</text><path d="M18,52H114q6,0 6,6V78q0,6 -6,6H18q-6,0 -6,-6V58q0,-6 6,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M18,52H114q6,0 6,6V78q0,6 -6,6H18q-6,0 -6,-6V58q0,-6 6,-6Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.2"/><text x="66.0" y="66" font-size="10.8" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">central (CNS)</text><text x="66.0" y="78" font-size="9.6" text-anchor="middle" fill="currentColor" stroke="none">brain, spinal cord</text><path d="M202,52H306q6,0 6,6V78q0,6 -6,6H202q-6,0 -6,-6V58q0,-6 6,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M202,52H306q6,0 6,6V78q0,6 -6,6H202q-6,0 -6,-6V58q0,-6 6,-6Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.2"/><text x="254.0" y="66" font-size="10.8" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">peripheral (PNS)</text><text x="254.0" y="78" font-size="9.6" text-anchor="middle" fill="currentColor" stroke="none">all the nerves</text><path d="M110,106H214q6,0 6,6V132q0,6 -6,6H110q-6,0 -6,-6V112q0,-6 6,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M110,106H214q6,0 6,6V132q0,6 -6,6H110q-6,0 -6,-6V112q0,-6 6,-6Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.2"/><text x="162.0" y="120" font-size="10.8" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">somatic</text><text x="162.0" y="132" font-size="9.6" text-anchor="middle" fill="currentColor" stroke="none">to skeletal muscles</text><path d="M236,106H330q6,0 6,6V132q0,6 -6,6H236q-6,0 -6,-6V112q0,-6 6,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M236,106H330q6,0 6,6V132q0,6 -6,6H236q-6,0 -6,-6V112q0,-6 6,-6Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.2"/><text x="283.0" y="120" font-size="10.8" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">autonomic</text><text x="283.0" y="132" font-size="9.6" text-anchor="middle" fill="currentColor" stroke="none">to inner organs</text><path d="M162,162H236q6,0 6,6V178q0,6 -6,6H162q-6,0 -6,-6V168q0,-6 6,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M162,162H236q6,0 6,6V178q0,6 -6,6H162q-6,0 -6,-6V168q0,-6 6,-6Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.2"/><text x="199.0" y="177" font-size="10.8" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">sympathetic</text><path d="M256,162H332q6,0 6,6V178q0,6 -6,6H256q-6,0 -6,-6V168q0,-6 6,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M256,162H332q6,0 6,6V178q0,6 -6,6H256q-6,0 -6,-6V168q0,-6 6,-6Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.2"/><text x="294.0" y="177" font-size="10.8" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">parasympath.</text>
</svg>
<figcaption>The family tree of the human neural system.</figcaption>
</figure>

The PNS has two divisions, named after **who receives the order**:

- **[[Somatic neural system|somatic-neural-system]]**: orders from the CNS to the **skeletal muscles**.
- **[[Autonomic neural system|autonomic-neural-system]]**: orders from the CNS to the **involuntary organs and smooth muscles**.

The autonomic one has two parts that often pull in opposite directions. The **[[sympathetic]]** nerves ready the body for effort. The **[[parasympathetic]]** nerves work at rest.

The book also names the **visceral nervous system**: the whole complex of nerves, fibres, ganglia and plexuses between the CNS and the **viscera**, the inner organs. Its messages run **both ways**.

```ng-fill
id: auto-fill
title: Quick check: which nerves are at work?
cols: What happens | Nerves
row: heart races before an exam | [[sympathetic]]
row: heart slows in sleep | [[parasympathetic]]
row: you turn a page | [[somatic]]
row: digestion after a meal | [[parasympathetic]]
```

**In one breath:** Somatic for skeletal muscles, autonomic for the organs you do not command.

## One cell, three parts

```ng-figure
id: neuron
title: A neuron
svg:
<svg viewBox="30 0 290 190" role="img" aria-label="A neuron: cell body with dendrites, wrapped axon, synaptic knobs" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M84,52L74,50M86,52L80,43M121,36L114,25M122,36L129,25M121,153L113,164M121,153L128,164M88,137L78,140M88,137L82,148M78,94L68,89M78,94L67,100" class="u" stroke-width="2.4"/><path d="M112,88C104,72 96,62 84,54L90,50C102,56 112,64 120,72C122,60 122,50 118,36L125,35C129,50 130,62 131,72C140,76 148,84 156,90L156,100C146,104 140,114 132,118C132,128 130,140 124,154L117,152C121,140 122,128 120,118C112,126 102,134 90,140L86,134C98,126 108,116 111,104C100,104 90,102 78,98L79,91C90,94 102,94 112,88Z" fill="var(--surface, #fff)" stroke="none"/><path d="M112,88C104,72 96,62 84,54L90,50C102,56 112,64 120,72C122,60 122,50 118,36L125,35C129,50 130,62 131,72C140,76 148,84 156,90L156,100C146,104 140,114 132,118C132,128 130,140 124,154L117,152C121,140 122,128 120,118C112,126 102,134 90,140L86,134C98,126 108,116 111,104C100,104 90,102 78,98L79,91C90,94 102,94 112,88Z" class="uf" fill="currentColor" fill-opacity="0.16" stroke-width="1.2"/><path d="M118,95a9,9 0 1 0 18,0a9,9 0 1 0 -18,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M118,95a9,9 0 1 0 18,0a9,9 0 1 0 -18,0Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke-width="1.2"/><circle cx="127" cy="95" r="2.6" fill="currentColor" stroke="none"/><circle cx="113" cy="96" r="1.5" fill="currentColor" stroke="none"/><circle cx="118" cy="82" r="1.5" fill="currentColor" stroke="none"/><circle cx="138" cy="86" r="1.5" fill="currentColor" stroke="none"/><circle cx="120" cy="110" r="1.5" fill="currentColor" stroke="none"/><circle cx="134" cy="110" r="1.5" fill="currentColor" stroke="none"/><circle cx="144" cy="96" r="1.5" fill="currentColor" stroke="none"/><circle cx="126" cy="66" r="1.5" fill="currentColor" stroke="none"/><circle cx="124" cy="128" r="1.5" fill="currentColor" stroke="none"/><path d="M156,95H262" stroke-width="4.4"/><path d="M156,95H262" stroke="#E0B400" stroke-width="2.4"/><path d="M174,86H184q8,0 8,8V96q0,8 -8,8H174q-8,0 -8,-8V94q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M174,86H184q8,0 8,8V96q0,8 -8,8H174q-8,0 -8,-8V94q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.28" stroke-width="1.2"/><circle cx="179" cy="89.5" r="2" fill="currentColor" stroke="none"/><path d="M205,86H215q8,0 8,8V96q0,8 -8,8H205q-8,0 -8,-8V94q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M205,86H215q8,0 8,8V96q0,8 -8,8H205q-8,0 -8,-8V94q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.28" stroke-width="1.2"/><circle cx="210" cy="89.5" r="2" fill="currentColor" stroke="none"/><path d="M236,86H246q8,0 8,8V96q0,8 -8,8H236q-8,0 -8,-8V94q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M236,86H246q8,0 8,8V96q0,8 -8,8H236q-8,0 -8,-8V94q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.28" stroke-width="1.2"/><circle cx="241" cy="89.5" r="2" fill="currentColor" stroke="none"/><path d="M262,95C272,94 274,74 286,70M262,95H288M262,95C272,96 274,116 286,120" stroke="#E0B400" stroke-width="2.4"/><path d="M285.5,70a5.5,5.5 0 1 0 11,0a5.5,5.5 0 1 0 -11,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M285.5,70a5.5,5.5 0 1 0 11,0a5.5,5.5 0 1 0 -11,0Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke-width="1.2"/><path d="M285.5,95a5.5,5.5 0 1 0 11,0a5.5,5.5 0 1 0 -11,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M285.5,95a5.5,5.5 0 1 0 11,0a5.5,5.5 0 1 0 -11,0Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke-width="1.2"/><path d="M285.5,120a5.5,5.5 0 1 0 11,0a5.5,5.5 0 1 0 -11,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M285.5,120a5.5,5.5 0 1 0 11,0a5.5,5.5 0 1 0 -11,0Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke-width="1.2"/><path d="M66,34L86,50" stroke-width="0.8"/><path d="M62,150L108,112" stroke-width="0.8"/><path d="M196,34L196,82" stroke-width="0.8"/><path d="M150,160L130,100" stroke-width="0.8"/><path d="M228,140L224,97" stroke-width="0.8"/><path d="M290,34L291,62" stroke-width="0.8"/>
</svg>
caption: The gold line is the road of the impulse, away from the cell body.
part: 66, 34 | Dendrites | Short branched fibres. They carry impulses towards the cell body.
part: 62, 150 | Cell body | Cytoplasm with cell organelles and Nissl’s granules (the small dots).
part: 150, 162 | Nucleus | Lies in the cell body.
part: 196, 32 | Schwann cell | Forms the myelin sheath round the axon.
part: 228, 144 | Node of Ranvier | Gap between two adjacent myelin sheaths.
part: 290, 32 | Synaptic knob | Holds synaptic vesicles with neurotransmitter.
```

A neuron has three main parts:

- **Cell body:** cytoplasm with the usual organelles and **[[Nissl’s granules|nissls-granules]]**.
- **[[Dendrites|dendrite]]:** short fibres that branch again and again. They contain Nissl’s granules too. They carry impulses **towards the cell body**.
- **[[Axon|axon]]:** one long fibre, branched at its far end. It carries impulses **away from the cell body**, to a synapse or to a neuromuscular junction. Each branch ends in a bulb, the **[[synaptic knob|synaptic-knob]]**. In it lie **[[synaptic vesicles|synaptic-vesicle]]** filled with **neurotransmitters**.

If the cell body in your lower back were a tennis ball, its axon to the big toe would be more than half a kilometre long.

```ng-video
id: video-neuron
title: Overview of neuron structure (types of neurons) | Grade 11 | biology | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=t3ZtKGcVrDs
channel: Khan Academy India - English
note: Then draw one neuron from memory and mark with an arrow which way the impulse runs.
```

```ng-draw
id: draw-neuron
title: Draw a neuron and label it
svg: ref: notes#neuron
time: 6
```

```ng-explain
id: neuron-check
prompt: You see a thin piece of nerve fibre under the microscope. It has Nissl’s granules. Is it a piece of a dendrite or of an axon?
lines: 1
answer: A dendrite. Nissl’s granules lie in the cell body and the dendrites.
```

**In one breath:** Dendrites listen, the cell body lives, the axon speaks.

## Three shapes of neuron

<figure class="fig" id="shapes">
<svg viewBox="0 0 340 176" role="img" aria-label="Three shapes of neuron: multipolar, bipolar, unipolar" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M12,4H104q8,0 8,8V164q0,8 -8,8H12q-8,0 -8,-8V12q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M12,4H104q8,0 8,8V164q0,8 -8,8H12q-8,0 -8,-8V12q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M58,70V128M58,128l-7,9M58,128l7,9M58,128v10" stroke="#E0B400" stroke-width="2.6"/><path d="M58,60L32,40M44,49L32,54M58,60L84,40M72,49L84,54M58,60V26M58,36l-8,-10M58,36l8,-10M58,62L28,76M58,62L88,76" class="u" stroke-width="2.4"/><path d="M46,64a12,12 0 1 0 24,0a12,12 0 1 0 -24,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M46,64a12,12 0 1 0 24,0a12,12 0 1 0 -24,0Z" class="uf" fill="currentColor" fill-opacity="0.18" stroke-width="1.2"/><path d="M54,64a4,4 0 1 0 8,0a4,4 0 1 0 -8,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M54,64a4,4 0 1 0 8,0a4,4 0 1 0 -8,0Z" class="uf" fill="currentColor" fill-opacity="0.6" stroke-width="1.2"/><text x="58" y="154" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">multipolar</text><text x="58" y="167" font-size="9.8" text-anchor="middle" fill="currentColor" stroke="none">cerebral cortex</text><path d="M124,4H216q8,0 8,8V164q0,8 -8,8H124q-8,0 -8,-8V12q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M124,4H216q8,0 8,8V164q0,8 -8,8H124q-8,0 -8,-8V12q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M170,70V128M170,128l-7,9M170,128l7,9M170,128v10" stroke="#E0B400" stroke-width="2.6"/><path d="M170,60V34M170,34l-9,-11M170,34l9,-11M170,34V20" class="u" stroke-width="2.4"/><path d="M158,64a12,12 0 1 0 24,0a12,12 0 1 0 -24,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M158,64a12,12 0 1 0 24,0a12,12 0 1 0 -24,0Z" class="uf" fill="currentColor" fill-opacity="0.18" stroke-width="1.2"/><path d="M166,64a4,4 0 1 0 8,0a4,4 0 1 0 -8,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M166,64a4,4 0 1 0 8,0a4,4 0 1 0 -8,0Z" class="uf" fill="currentColor" fill-opacity="0.6" stroke-width="1.2"/><text x="170" y="154" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">bipolar</text><text x="170" y="167" font-size="9.8" text-anchor="middle" fill="currentColor" stroke="none">retina of the eye</text><path d="M236,4H328q8,0 8,8V164q0,8 -8,8H236q-8,0 -8,-8V12q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M236,4H328q8,0 8,8V164q0,8 -8,8H236q-8,0 -8,-8V12q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M282,70V128M282,128l-7,9M282,128l7,9M282,128v10" stroke="#E0B400" stroke-width="2.6"/><path d="M270,64a12,12 0 1 0 24,0a12,12 0 1 0 -24,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M270,64a12,12 0 1 0 24,0a12,12 0 1 0 -24,0Z" class="uf" fill="currentColor" fill-opacity="0.18" stroke-width="1.2"/><path d="M278,64a4,4 0 1 0 8,0a4,4 0 1 0 -8,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M278,64a4,4 0 1 0 8,0a4,4 0 1 0 -8,0Z" class="uf" fill="currentColor" fill-opacity="0.6" stroke-width="1.2"/><text x="282" y="154" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">unipolar</text><text x="282" y="167" font-size="9.8" text-anchor="middle" fill="currentColor" stroke="none">mostly in the embryo</text>
</svg>
<figcaption>Count the fibres that leave the cell body. Gold: the axon.</figcaption>
</figure>

Neurons are sorted by the **number of axons and dendrites**:

- **Multipolar:** one axon, **two or more dendrites**. In the **cerebral cortex**.
- **Bipolar:** one axon, **one dendrite**. In the **retina** of the eye.
- **Unipolar:** cell body with **one axon only**. Usually in the **embryonic stage**. More dendrites mean more listeners.

```ng-explain
id: shape-check
prompt: A neuron has five dendrites. How many axons has it, and what type is it?
lines: 1
answer: One axon. It is multipolar.
```

**In one breath:** Every shape has one axon; the dendrites make the difference.

## Wrapped fibres and bare fibres

<figure class="fig" id="wraps">
<svg viewBox="0 0 340 166" role="img" aria-label="A myelinated and a non-myelinated fibre, from the side and in cross section" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M12,4H328q8,0 8,8V72q0,8 -8,8H12q-8,0 -8,-8V12q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M12,4H328q8,0 8,8V72q0,8 -8,8H12q-8,0 -8,-8V12q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M12,86H328q8,0 8,8V154q0,8 -8,8H12q-8,0 -8,-8V94q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M12,86H328q8,0 8,8V154q0,8 -8,8H12q-8,0 -8,-8V94q0,-8 8,-8Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M20,42H232" stroke-width="7"/><path d="M20,42H232" stroke="var(--surface, #fff)" stroke-width="4.6"/><path d="M20,42H232" stroke="#E0B400" stroke-width="3"/><path d="M36,28H60q10,0 10,10V46q0,10 -10,10H36q-10,0 -10,-10V38q0,-10 10,-10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M36,28H60q10,0 10,10V46q0,10 -10,10H36q-10,0 -10,-10V38q0,-10 10,-10Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><circle cx="48" cy="32.5" r="2.6" fill="currentColor" stroke="none"/><path d="M88,28H112q10,0 10,10V46q0,10 -10,10H88q-10,0 -10,-10V38q0,-10 10,-10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M88,28H112q10,0 10,10V46q0,10 -10,10H88q-10,0 -10,-10V38q0,-10 10,-10Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><circle cx="100" cy="32.5" r="2.6" fill="currentColor" stroke="none"/><path d="M140,28H164q10,0 10,10V46q0,10 -10,10H140q-10,0 -10,-10V38q0,-10 10,-10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M140,28H164q10,0 10,10V46q0,10 -10,10H140q-10,0 -10,-10V38q0,-10 10,-10Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><circle cx="152" cy="32.5" r="2.6" fill="currentColor" stroke="none"/><path d="M192,28H216q10,0 10,10V46q0,10 -10,10H192q-10,0 -10,-10V38q0,-10 10,-10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M192,28H216q10,0 10,10V46q0,10 -10,10H192q-10,0 -10,-10V38q0,-10 10,-10Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><circle cx="204" cy="32.5" r="2.6" fill="currentColor" stroke="none"/><text x="24" y="20" font-size="8" text-anchor="middle" fill="currentColor" stroke="none"></text><path d="M266,42a24,24 0 1 0 48,0a24,24 0 1 0 -48,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M266,42a24,24 0 1 0 48,0a24,24 0 1 0 -48,0Z" class="uf" fill="currentColor" fill-opacity="0.1" stroke-width="1.2"/><path d="M270,42a20,20 0 1 0 40,0a20,20 0 1 0 -40,0Z" class="u" stroke-width="1"/><path d="M274,42a16,16 0 1 0 32,0a16,16 0 1 0 -32,0Z" class="u" stroke-width="1"/><path d="M278,42a12,12 0 1 0 24,0a12,12 0 1 0 -24,0Z" class="u" stroke-width="1"/><path d="M284,42a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M284,42a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" fill="#E0B400" fill-opacity="0.9" stroke-width="1.2"/><path d="M284,21.5a6,2.6 0 1 0 12,0a6,2.6 0 1 0 -12,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M284,21.5a6,2.6 0 1 0 12,0a6,2.6 0 1 0 -12,0Z" class="uf" fill="currentColor" fill-opacity="0.9" stroke-width="1.2"/><text x="126" y="72" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">myelinated: wound round many times</text><path d="M20,122H232" stroke-width="7"/><path d="M20,122H232" stroke="var(--surface, #fff)" stroke-width="4.6"/><path d="M20,122H232" stroke="#E0B400" stroke-width="3"/><path d="M30,122C40,106 210,106 222,122C210,136 40,136 30,122Z" fill="var(--surface, #fff)" stroke="none"/><path d="M30,122C40,106 210,106 222,122C210,136 40,136 30,122Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><path d="M22,122H230" stroke="#E0B400" stroke-width="3"/><path d="M118,112.5a8,3 0 1 0 16,0a8,3 0 1 0 -16,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M118,112.5a8,3 0 1 0 16,0a8,3 0 1 0 -16,0Z" class="uf" fill="currentColor" fill-opacity="0.7" stroke-width="1.2"/><path d="M272,124a18,18 0 1 0 36,0a18,18 0 1 0 -36,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M272,124a18,18 0 1 0 36,0a18,18 0 1 0 -36,0Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.2"/><path d="M284,124a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M284,124a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" fill="#E0B400" fill-opacity="0.9" stroke-width="1.2"/><path d="M290,118V106" stroke-width="1"/><path d="M298,132a4,3 0 1 0 8,0a4,3 0 1 0 -8,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M298,132a4,3 0 1 0 8,0a4,3 0 1 0 -8,0Z" class="uf" fill="currentColor" fill-opacity="0.9" stroke-width="1.2"/><text x="126" y="154" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">non-myelinated: only tucked in</text>
</svg>
<figcaption>Side view and cut end. Gold: the axon that carries the message.</figcaption>
</figure>

A **[[Schwann cell|schwann-cell]]** encloses the axon. It can do this in two ways:

- **[[Myelinated|myelin-sheath]] fibre:** the Schwann cell winds round and round and forms a **myelin sheath**. Between two adjacent sheaths a short gap stays free: a **[[node of Ranvier|node-of-ranvier]]**. Found in **spinal and cranial nerves**.
- **Non-myelinated fibre:** a Schwann cell encloses the fibre but **forms no myelin sheath**. Common in the **autonomic and somatic** neural systems.

Myelin is mostly fat. It is white, and it insulates like the plastic round a wire.

```ng-explain
id: wrap-check
prompt: A student writes: “Non-myelinated fibres have no Schwann cells.” Correct the sentence.
lines: 1
answer: They have Schwann cells, but these do not form a myelin sheath around the axon.
```

**In one breath:** Both have Schwann cells; only one kind has a sheath and nodes.

## A nerve is a bundle

One fibre is far too thin to see. A **nerve** is a bundle of many fibres in a common cover. Most nerves hold fibres of both directions, side by side, like the two lanes of a road.

Its name tells where it joins the CNS.

```ng-compare
id: cran-spin
title: Cranial and spinal nerves
cols: Cranial nerves | Spinal nerves
row: Join the | brain | spinal cord
row: Pairs in humans | 12 | 31
row: Serve mainly | head and neck | trunk and limbs
row: Fibres | sensory, motor or both | both
```

<aside class="side-note"><b>Side note:</b> The numbers 12 and 31 are not in this edition of the textbook, but exercise 10 asks you to compare the two kinds. One cranial nerve, the vagus, leaves the head and runs down to heart, lungs and gut.</aside>

```ng-explain
id: nerve-check
prompt: A deep cut at the wrist severs one nerve. The person can no longer feel the little finger and can no longer spread the fingers. What does this tell you about the fibres in that nerve?
lines: 1
answer: It held both afferent (sensory) and efferent (motor) fibres.
```

**In one breath:** Fibres are lanes, a nerve is the road.

## A cell with a battery

```ng-figure
id: rest
title: The membrane at rest
svg:
<svg viewBox="40 6 266 196" role="img" aria-label="The membrane of a resting axon: sodium outside, potassium and proteins inside" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M84,92H262V110H84Z" fill="var(--surface, #fff)" stroke="none"/><path d="M84,92H262V110H84Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M84,92H262M84,110H262" stroke-width="1.2"/><text x="88" y="87" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="134" y="87" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="158" y="87" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="182" y="87" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="206" y="87" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="258" y="87" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="88" y="122" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="134" y="122" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="158" y="122" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="182" y="122" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="206" y="122" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="258" y="122" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><path d="M101,89h18v24h-18Z" fill="var(--surface, #fff)" stroke="none"/><path d="M101,89h6v24h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M101,89h6v24h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M113,89h6v24h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M113,89h6v24h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M106,111L114,111" stroke-width="3"/><path d="M225,89h18v24h-18Z" fill="var(--surface, #fff)" stroke="none"/><path d="M225,89h6v24h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M225,89h6v24h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M237,89h6v24h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M237,89h6v24h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M91.4,24a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M91.4,24a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M113.4,44a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M113.4,44a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M135.4,22a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M135.4,22a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M155.4,48a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M155.4,48a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M179.4,28a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M179.4,28a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M201.4,50a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M201.4,50a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M221.4,26a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M221.4,26a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M243.4,46a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M243.4,46a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M99.4,64a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M99.4,64a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M195.4,70a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M195.4,70a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M245.4,70a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M245.4,70a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M125.4,64a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M125.4,64a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M181.6,53.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M181.6,53.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M181.6,53.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M111.6,19.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M111.6,19.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M111.6,19.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M91.6,145.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M91.6,145.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M91.6,145.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M125.6,157.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M125.6,157.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M125.6,157.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M141.6,135.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M141.6,135.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M141.6,135.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M161.6,159.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M161.6,159.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M161.6,159.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M185.6,137.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M185.6,137.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M185.6,137.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M207.6,161.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M207.6,161.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M207.6,161.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M229.6,139.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M229.6,139.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M229.6,139.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M95.6,171.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M95.6,171.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M95.6,171.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M247.6,165.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M247.6,165.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M247.6,165.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M139.6,177.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M139.6,177.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M139.6,177.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M185.6,179.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M185.6,179.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M185.6,179.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M211.4,136a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M211.4,136a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M113.4,190a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M113.4,190a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M107,146q-2,-8 6,-6q8,-4 10,3q7,3 0,8q-7,5 -11,1q-6,1 -5,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M107,146q-2,-8 6,-6q8,-4 10,3q7,3 0,8q-7,5 -11,1q-6,1 -5,-6Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke-width="1.2"/><path d="M163,190q-2,-8 6,-6q8,-4 10,3q7,3 0,8q-7,5 -11,1q-6,1 -5,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M163,190q-2,-8 6,-6q8,-4 10,3q7,3 0,8q-7,5 -11,1q-6,1 -5,-6Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke-width="1.2"/><path d="M227,186q-2,-8 6,-6q8,-4 10,3q7,3 0,8q-7,5 -11,1q-6,1 -5,-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M227,186q-2,-8 6,-6q8,-4 10,3q7,3 0,8q-7,5 -11,1q-6,1 -5,-6Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke-width="1.2"/><path d="M234,124V82" stroke-width="1.4" stroke-dasharray="3 3"/><path d="M231.6,84.4L234,80L236.4,84.4" stroke-width="1.4"/><path d="M68,36L91,25" stroke-width="0.8"/><path d="M68,97L101,99" stroke-width="0.8"/><path d="M68,160L95,175" stroke-width="0.8"/><path d="M276,36L252,45" stroke-width="0.8"/><path d="M276,100L244,101" stroke-width="0.8"/><path d="M276,160L246,184" stroke-width="0.8"/>
</svg>
caption: Round: Na⁺. Square: K⁺. Cloud: protein with negative charge.
part: 68, 36 | Sodium ion, Na⁺ | Many outside, few inside.
part: 68, 97 | Sodium channel | Shut at rest. The membrane is nearly impermeable to Na⁺.
part: 68, 160 | Potassium ion, K⁺ | Many inside, few outside.
part: 276, 36 | Fluid outside the axon | Rich in Na⁺, positive at the membrane.
part: 276, 100 | Potassium channel | Lets some K⁺ leak out.
part: 276, 160 | Protein, negative | Too big to leave the axoplasm.
```

Before a message can run, the road must be **charged**. The membrane of a resting axon has **[[ion channels|ion-channel]]**, and each lets only certain ions pass.

- For **K⁺** it is **rather permeable**.
- For **Na⁺** it is **nearly impermeable**.
- For the **negative proteins** in the **axoplasm** it is **impermeable**.

So inside there is much K⁺ and negative protein and little Na⁺. Outside it is the other way round. A little K⁺ leaks out and leaves negative charge behind. The result: **outer surface positive, inner surface negative**. The membrane is **[[polarised|polarisation]]**.

> **[[Resting potential|resting-potential]]:** the electrical potential difference across the resting membrane.

```ng-mnemonic
id: salty-banana
title: Which ion lies where?
trick: A **banana** in **salt water**
meaning: The banana (rich in potassium) is the axon: **K⁺ inside**. The salt water (sodium chloride) is the fluid around it: **Na⁺ outside**.
prompt: Which ion is concentrated inside a resting axon, and which outside?
```

```ng-draw
id: draw-rest
title: Draw a piece of resting membrane with ions, channels and charges
svg: ref: notes#rest
time: 5
```

```ng-explain
id: rest-check
prompt: Outside + and inside −. Which of the two sides has more positive ions close to the membrane, and which ion made the difference by leaking?
lines: 1
answer: The outside. K⁺ leaked out and left the negative proteins behind.
```

**In one breath:** Potassium in, sodium out, plus outside, minus inside.

## The pump that never rests

<figure class="fig" id="pump">
<svg viewBox="0 6 340 136" role="img" aria-label="The sodium-potassium pump at work: three sodium out, two potassium in" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,64H320V90H20Z" fill="var(--surface, #fff)" stroke="none"/><path d="M20,64H320V90H20Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M20,64H320M20,90H320" stroke-width="1.2"/><path d="M64,56C56,76 60,90 66,100H84V56ZM116,56C124,76 120,90 114,100H96V56Z" fill="var(--surface, #fff)" stroke="none"/><path d="M64,56C56,76 60,90 66,100H84V56ZM116,56C124,76 120,90 114,100H96V56Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke-width="1.2"/><path d="M224,56C216,76 220,90 226,100H244V56ZM276,56C284,76 280,90 274,100H256V56Z" fill="var(--surface, #fff)" stroke="none"/><path d="M224,56C216,76 220,90 226,100H244V56ZM276,56C284,76 280,90 274,100H256V56Z" class="uf" fill="currentColor" fill-opacity="0.4" stroke-width="1.2"/><path d="M84,40a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M84,40a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M70,22a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M70,22a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M98,20a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M98,20a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M90,94V54" stroke-width="2"/><path d="M87.1,57.3L90,52L92.9,57.3" stroke-width="2"/><path d="M236.4,114.4h11.2v11.2h-11.2Z" fill="var(--surface, #fff)" stroke="none"/><path d="M236.4,114.4h11.2v11.2h-11.2Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M236.4,114.4h11.2v11.2h-11.2Z" stroke-width="1.3"/><path d="M254.4,120.4h11.2v11.2h-11.2Z" fill="var(--surface, #fff)" stroke="none"/><path d="M254.4,120.4h11.2v11.2h-11.2Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M254.4,120.4h11.2v11.2h-11.2Z" stroke-width="1.3"/><path d="M250,60V104" stroke-width="2"/><path d="M252.9,100.7L250,106L247.1,100.7" stroke-width="2"/><text x="140" y="30" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">3 Na⁺ out</text><text x="230" y="132" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">2 K⁺ in</text><path d="M142,88H162q10,0 10,10V102q0,10 -10,10H142q-10,0 -10,-10V98q0,-10 10,-10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M142,88H162q10,0 10,10V102q0,10 -10,10H142q-10,0 -10,-10V98q0,-10 10,-10Z" class="uf" fill="currentColor" fill-opacity="0.9" stroke-width="1.2"/><text x="152" y="104" font-size="11" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">ATP</text><path d="M130,98L122,92" stroke-width="1.4"/><text x="22" y="54" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">outside</text><text x="22" y="112" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">inside</text>
</svg>
<figcaption>Two moments of the same pump.</figcaption>
</figure>

Na⁺ creeps in and K⁺ creeps out. If nothing carried them back, the battery would run down.

The **[[sodium-potassium pump|sodium-potassium-pump]]** carries them back against their gradients. This is **active transport**: it costs **ATP**. Each round it moves

> **3 Na⁺ out and 2 K⁺ in.**

Three positive charges leave and only two return. That adds a little to the minus inside.

```ng-numerical
id: pump-num
title: Keep the pump’s accounts
question: A patch of membrane has pumps that make {{n}} rounds in a second. By how many positive charges does the inside become poorer in that second?
var: n | 100 | 900 | 50
let: a = 3*n
let: b = 2*n
answer: n
unit: charges
dp: 0
tol: 1
step: Na⁺ out: $3\times{{n}}={{a}}$
step: K⁺ in: $2\times{{n}}={{b}}$
step: ${{a}}-{{b}}=$ **{{n}}**
```

Your brain is only about 2 per cent of your body, yet it uses about 20 per cent of the oxygen you breathe at rest. Much of that goes into these pumps.

```ng-explain
id: pump-check
prompt: Cyanide stops the making of ATP in a neuron. Does the resting potential vanish at once or slowly? Why?
lines: 2
answer: Slowly. The ions are still unevenly spread. Without the pump the leaks even them out bit by bit.
```

**In one breath:** Three out, two in, one ATP, all day and all night.

## How strong is the battery?

Hold one tip of a voltmeter outside an axon and push a very fine one inside. It shows about **−70 mV**: the inside is 70 thousandths of a volt below the outside.  But the membrane is only some 7 millionths of a millimetre thick. Over so thin a wall this makes about **ten million volts per metre**.

The main reason is K⁺. The graph shows the voltage a membrane would have if **only** K⁺ could pass.

```ng-graph
id: k-graph
title: Potassium outside sets the battery
x: K⁺ outside (mmol/L) | 1 | 20
y: voltage inside (mV) | -140 | 0
curve: only K⁺ can pass | 61*log(x/K)
slider: K | K⁺ inside (mmol/L) | 100 | 160 | 5 | 140
preset: healthy cell | K=140
note: Healthy blood has about 4 to 5 mmol/L. Move to the right: more K⁺ outside, and the battery grows weaker.
```

Look at the steep left part. A small change of K⁺ outside changes the voltage a lot. That is why hospitals watch the potassium in the blood so closely: if it rises too far, the muscle cells of the heart lose their charge, and the beat fails.

<aside class="side-note"><b>Side note:</b> The figures in millivolts are not in the reprint. For the examination it is enough to say which side is positive and why.</aside>

```ng-explain
id: volt-check
prompt: From the graph, read the voltage for 4 mmol/L K⁺ outside and 140 inside. The real value is about −70 mV. Which ion, creeping in, makes it less negative?
lines: 1
answer: About −94 mV. A little Na⁺ creeps in and makes the inside less negative.
```

**In one breath:** A tiny voltage over a very thin wall is a strong field.

## The gate opens

<figure class="fig" id="spike-fig">
<svg viewBox="0 0 340 202" role="img" aria-label="The voltage across the membrane during one impulse" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M54,10V170H328" stroke-width="1.2"/><path d="M50,20.5H54" stroke-width="1"/><text x="47" y="24.5" font-size="10.5" text-anchor="end" fill="currentColor" stroke="none">+30</text><path d="M50,58.0H54" stroke-width="1"/><text x="47" y="62.0" font-size="10.5" text-anchor="end" fill="currentColor" stroke="none">0</text><path d="M50,126.75H54" stroke-width="1"/><text x="47" y="130.75" font-size="10.5" text-anchor="end" fill="currentColor" stroke="none">−55</text><path d="M50,145.5H54" stroke-width="1"/><text x="47" y="149.5" font-size="10.5" text-anchor="end" fill="currentColor" stroke="none">−70</text><path d="M54,58.0H324" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M54,126.75H324" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M54.0,145.5L97.2,145.5Q106.9,143.0 110.7,126.8C118.8,83.0 124.2,20.5 132.3,20.5C140.4,20.5 144.7,38.0 148.5,58.0C155.5,98.0 160.9,118.0 167.4,135.5C172.8,153.0 183.6,158.0 194.4,158.0C216.0,158.0 226.8,146.8 248.4,146.8L324.0,145.5" stroke="#E0B400" stroke-width="2.6"/><path d="M108,170v4" stroke-width="1"/><text x="108" y="184" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M162,170v4" stroke-width="1"/><text x="162" y="184" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M216,170v4" stroke-width="1"/><text x="216" y="184" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M270,170v4" stroke-width="1"/><text x="270" y="184" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M324,170v4" stroke-width="1"/><text x="324" y="184" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="190" y="197" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">time (ms)</text><text x="16" y="96" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">mV</text><text x="116" y="44" font-size="11" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">Na⁺ in</text><text x="148" y="44" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">K⁺ out</text><text x="84" y="136" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">rest</text><text x="280" y="136" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">rest again</text><text x="322" y="122.75" font-size="10" text-anchor="end" fill="currentColor" stroke="none">threshold</text>
</svg>
<figcaption>One impulse at one point of the axon. The whole story takes a few thousandths of a second.</figcaption>
</figure>

Now a stimulus arrives at a point of the membrane. The **Na⁺ channels open**. The point becomes **freely permeable to Na⁺**.

There is far more Na⁺ outside, and the inside is negative. So it **rushes in**. The charge at this point turns round: **outside negative, inside positive**. This is **[[depolarisation]]**.

> **[[Action potential|action-potential]]:** the potential difference across the membrane at the excited point. It **is** the **[[nerve impulse|nerve-impulse]]**.

So the message is not a current of electrons, as in a wire. It is a place where the charge has turned over.

```ng-video
id: video-ap
title: 2-Minute Neuroscience: Action Potential
youtube: https://www.youtube.com/watch?v=W2hHt_PXe5o
channel: Neuroscientifically Challenged
note: Pause at the graph. Draw the curve on paper and write Na⁺ in and K⁺ out at the right places.
```

```ng-explain
id: gate-check
prompt: Puzzle 1: the dentist’s injection blocks the Na⁺ channels of the nerve fibres of the tooth. Follow the message. Where does it stop?
lines: 2
answer: At the start. Without Na⁺ rushing in there is no depolarisation, so no impulse leaves the tooth. The brain never hears of the drill.
```

**In one breath:** Sodium in, inside positive, and the message is born.

## Back to rest

```ng-steps
id: fire
title: Four moments at one point of the axon
svg:
<svg viewBox="0 0 340 156" role="img" aria-label="Four moments of an impulse: gates of the membrane and the voltage" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><path d="M8,0H332q8,0 8,8V148q0,8 -8,8H8q-8,0 -8,-8V8q0,-8 8,-8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M206,18V136H328" stroke-width="1"/><text x="200" y="57.4" font-size="10" text-anchor="end" fill="currentColor" stroke="none">+30</text><text x="200" y="119.4" font-size="10" text-anchor="end" fill="currentColor" stroke="none">−70</text><path d="M206,72.0H326" stroke-width="0.7" stroke-dasharray="2 4"/><path d="M206.0,115.4L225.2,115.4Q229.5,114.2 231.2,106.1C234.8,84.4 237.2,53.4 240.8,53.4C244.4,53.4 246.3,62.1 248.0,72.0C251.1,91.8 253.5,101.8 256.4,110.4C258.8,119.1 263.6,121.6 268.4,121.6C278.0,121.6 282.8,116.0 292.4,116.0L326.0,115.4" stroke-width="1.2"/><text x="266" y="150" font-size="10" text-anchor="middle" fill="currentColor" stroke="none">time</text><path d="M10,66H170V84H10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M10,66H170V84H10Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M10,66H170M10,84H170" stroke-width="1.2"/><text x="14" y="14" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">outside</text><text x="14" y="148" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">inside</text></g><g data-step="1"><path d="M8,18H172V138H8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M10,66H170V84H10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M10,66H170V84H10Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M10,66H170M10,84H170" stroke-width="1.2"/><path d="M51,63h18v22h-18Z" fill="var(--surface, #fff)" stroke="none"/><path d="M51,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M51,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M63,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M63,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M56,83L64,83" stroke-width="3"/><path d="M115,63h18v22h-18Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M127,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M127,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M120,83L128,83" stroke-width="3"/><text x="18" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="18" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="40" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="40" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="82" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="82" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="102" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="102" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="146" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="146" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="164" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="164" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><path d="M17.4,28a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M17.4,28a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M39.4,40a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M39.4,40a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M61.4,26a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M61.4,26a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M91.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M91.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M115.4,24a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115.4,24a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M143.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M143.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M58,2H186V17H58Z" fill="var(--surface, #fff)" stroke="none"/><text x="120" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">resting</text><path d="M209.6,115.4a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" fill="#E0B400" stroke-width="1"/></g><g data-step="2"><path d="M8,18H172V138H8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M10,66H170V84H10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M10,66H170V84H10Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M10,66H170M10,84H170" stroke-width="1.2"/><path d="M51,63h18v22h-18Z" fill="var(--surface, #fff)" stroke="none"/><path d="M51,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M51,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M63,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M63,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M115,63h18v22h-18Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M127,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M127,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M120,83L128,83" stroke-width="3"/><text x="18" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="18" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="40" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="40" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="82" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="82" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="102" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="102" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="146" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="146" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="164" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="164" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><path d="M17.4,28a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M17.4,28a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M39.4,40a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M39.4,40a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M61.4,26a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M61.4,26a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M91.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M91.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M115.4,24a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115.4,24a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M143.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M143.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M60,36V108" stroke="#E0B400" stroke-width="2.4"/><path d="M62.9,106.7L60,112L57.1,106.7" stroke="#E0B400" stroke-width="2.4"/><path d="M67.4,112a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M67.4,112a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M75.4,130a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M75.4,130a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M58,2H186V17H58Z" fill="var(--surface, #fff)" stroke="none"/><text x="120" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Na⁺ rushes in</text><path d="M230,76.96a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" fill="#E0B400" stroke-width="1"/></g><g data-step="3"><path d="M8,18H172V138H8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M10,66H170V84H10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M10,66H170V84H10Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M10,66H170M10,84H170" stroke-width="1.2"/><path d="M51,63h18v22h-18Z" fill="var(--surface, #fff)" stroke="none"/><path d="M51,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M51,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M63,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M63,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M56,83L64,83" stroke-width="3"/><path d="M115,63h18v22h-18Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M127,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M127,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><text x="18" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="18" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="40" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="40" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="82" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="82" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="102" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="102" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="146" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="146" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="164" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="164" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><path d="M17.4,28a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M17.4,28a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M39.4,40a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M39.4,40a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M61.4,26a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M61.4,26a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M91.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M91.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M115.4,24a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115.4,24a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M143.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M143.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M124,112V46" stroke="#E0B400" stroke-width="2.4"/><path d="M121.1,47.3L124,42L126.9,47.3" stroke="#E0B400" stroke-width="2.4"/><path d="M131.6,41.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M131.6,41.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M131.6,41.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M58,2H186V17H58Z" fill="var(--surface, #fff)" stroke="none"/><text x="120" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">K⁺ flows out</text><path d="M245.12,86.88a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" fill="#E0B400" stroke-width="1"/></g><g data-step="4"><path d="M8,18H172V138H8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M10,66H170V84H10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M10,66H170V84H10Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M10,66H170M10,84H170" stroke-width="1.2"/><path d="M51,63h18v22h-18Z" fill="var(--surface, #fff)" stroke="none"/><path d="M51,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M51,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M63,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M63,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M56,83L64,83" stroke-width="3"/><path d="M115,63h18v22h-18Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M127,63h6v22h-6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M127,63h6v22h-6Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M120,83L128,83" stroke-width="3"/><text x="18" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="18" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="40" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="40" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="82" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="82" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="102" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="102" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="146" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="146" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="164" y="61" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="164" y="99" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><path d="M17.4,28a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M17.4,28a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M39.4,40a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M39.4,40a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M61.4,26a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M61.4,26a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M91.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M91.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M115.4,24a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M115.4,24a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M143.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M143.4,38a4.6,4.6 0 1 0 9.2,0a4.6,4.6 0 1 0 -9.2,0Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke-width="1.2"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M19.6,115.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M45.6,125.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M87.6,115.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M107.6,127.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M135.6,117.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" fill="var(--surface, #fff)" stroke="none"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M155.6,125.6h8.8v8.8h-8.8Z" stroke-width="1.3"/><path d="M58,2H186V17H58Z" fill="var(--surface, #fff)" stroke="none"/><text x="120" y="14" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ready again</text><path d="M300.8,115.71a6,6 0 1 0 12,0a6,6 0 1 0 -12,0Z" fill="#E0B400" stroke-width="1"/></g>
</svg>
step: **Resting.** Na⁺ gate shut. Outside +, inside −.
step: **Depolarisation.** The Na⁺ gate opens and Na⁺ rushes in. Outside −, inside +.
step: **Repolarisation.** The Na⁺ gate shuts, the K⁺ gate opens. K⁺ flows out.
step: **Ready again.** The charge is as before. The pump tidies up the ions.
```

The Na⁺ gates stay open for less than a thousandth of a second. Then the permeability to **K⁺ rises**. K⁺ **diffuses out** and carries positive charge with it. The outside is positive again, the inside negative: **[[repolarisation]]**. The fibre can answer the next stimulus.

:::tip It is not the pump that ends the impulse
**K⁺ flowing out** restores the resting potential, by diffusion. The pump is far too slow for that. Its job is to put the ions back afterwards.
:::

```ng-derive
id: derive-impulse
title: Tell the story of an impulse in five steps
prompt: Describe, for one point of an axon, everything from the resting state through the impulse and back to rest. Name the ion, its direction and the charge on both sides each time.
time: 8
check: Resting: K⁺ inside, Na⁺ outside, kept by the pump (3 Na⁺ out, 2 K⁺ in) | 1
check: Outer surface positive, inner surface negative: polarised, resting potential | 1
check: Stimulus: permeability to Na⁺ rises, rapid influx of Na⁺ | 1
check: Reversal: outside negative, inside positive; depolarisation, action potential | 1
check: K⁺ permeability rises, K⁺ diffuses out, resting potential restored | 1
```

```ng-draw
id: draw-spike
title: Draw the voltage curve of one impulse and mark where Na⁺ and K⁺ move
svg: ref: notes#spike-fig
time: 4
```

```ng-fill
id: fire-fill
title: Quick check: who moves where?
cols: Phase | Ion and direction
row: the curve climbs | [[Na⁺ in]]
row: the curve falls | [[K⁺ out]]
row: the pump, afterwards | [[3 Na⁺ out, 2 K⁺ in]]
```

**In one breath:** Sodium in turns it over, potassium out turns it back.

## All or nothing

Touch the skin with a hair, and nothing may happen. Press harder, and an impulse runs. There is a **[[threshold]]**. Below it, no impulse. Above it, an impulse of **full size**, always the same.

Then how does your brain tell a whisper from a shout? The impulses are not bigger. There are **more of them in a second**, and more fibres take part.

After each impulse the point needs a short rest before it can fire again.

```ng-numerical
id: rate-num
title: The fastest drumbeat
question: After each impulse a fibre cannot fire again for {{r}} ms, counted from the start of the impulse. What is the largest number of impulses it can carry in one second?
var: r | 1 | 5 | 0.5
answer: 1000/r
unit: per second
dp: 0
tol: 2
step: One second has 1000 ms.
step: $1000\div{{r}}=$ **{{1000/r:0}} per second**
```

<aside class="side-note"><b>Side note:</b> Threshold and all-or-nothing are not explained in this edition of the textbook. They answer a question that its text leaves open.</aside>

**In one breath:** Louder does not mean bigger impulses. It means more of them.

## The wave runs on

<figure class="fig" id="wave">
<svg viewBox="0 0 340 194" role="img" aria-label="An impulse passes from point A to point B of an axon" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,32H316q10,0 10,10V60q0,10 -10,10H24q-10,0 -10,-10V42q0,-10 10,-10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M24,32H316q10,0 10,10V60q0,10 -10,10H24q-10,0 -10,-10V42q0,-10 10,-10Z" class="uf" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="30.0" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="30.0" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="30.0" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="30.0" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="55.4" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="55.4" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="55.4" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="55.4" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="80.8" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="80.8" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="80.8" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="80.8" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="106.2" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="106.2" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="106.2" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="106.2" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="131.6" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="131.6" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="131.6" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="131.6" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="157.0" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="157.0" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="157.0" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="157.0" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="182.4" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="182.4" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="182.4" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="182.4" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="207.8" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="207.8" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="207.8" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="207.8" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="233.2" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="233.2" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="233.2" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="233.2" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="258.6" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="258.6" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="258.6" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="258.6" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="284.0" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="284.0" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="284.0" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="284.0" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="309.4" y="28" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="309.4" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="309.4" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="309.4" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><path d="M51,32H111q8,0 8,8V62q0,8 -8,8H51q-8,0 -8,-8V40q0,-8 8,-8Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M105,51L141,51M136.6,48.6L141,51L136.6,53.4" stroke="#E0B400" stroke-width="2.4"/><text x="81" y="55" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="14" y="12" font-size="11" text-anchor="start" fill="currentColor" stroke="none">now: A fires</text><path d="M24,124H316q10,0 10,10V152q0,10 -10,10H24q-10,0 -10,-10V134q0,-10 10,-10Z" fill="var(--surface, #fff)" stroke="none"/><path d="M24,124H316q10,0 10,10V152q0,10 -10,10H24q-10,0 -10,-10V134q0,-10 10,-10Z" class="uf" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><text x="30.0" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="30.0" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="30.0" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="30.0" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="55.4" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="55.4" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="55.4" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="55.4" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="80.8" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="80.8" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="80.8" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="80.8" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="106.2" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="106.2" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="106.2" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="106.2" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="131.6" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="131.6" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="131.6" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="131.6" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="157.0" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="157.0" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="157.0" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="157.0" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="182.4" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="182.4" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="182.4" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="182.4" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="207.8" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="207.8" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="207.8" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="207.8" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="233.2" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="233.2" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="233.2" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="233.2" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="258.6" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="258.6" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="258.6" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="258.6" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="284.0" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="284.0" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="284.0" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="284.0" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="309.4" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="309.4" y="138" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="309.4" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−</text><text x="309.4" y="176" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><path d="M152.6,124H212.8q8,0 8,8V154q0,8 -8,8H152.6q-8,0 -8,-8V132q0,-8 8,-8Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M206.8,143L242.8,143M238.4,140.6L242.8,143L238.4,145.4" stroke="#E0B400" stroke-width="2.4"/><text x="182.6" y="147" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="14" y="104" font-size="11" text-anchor="start" fill="currentColor" stroke="none">a moment later: B fires</text><text x="81" y="147" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="81" y="190" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">rests</text>
</svg>
<figcaption>Gold: the excited place. Behind it the membrane rests for a moment.</figcaption>
</figure>

The impulse is at point **A**. How does it get to point **B**, next to it?

At A the inside is positive. At B it is still negative. Charges flow between them:

- on the **inner** surface the current flows **from A to B**,
- on the **outer** surface it flows **from B to A**. This closes the circuit.

The current reaches B and **turns its polarity over**. B fires. An action potential is now at B, and the same happens at the next point. The sequence repeats along the whole axon.

Think of a wave in a stadium: people stand up and sit down, and nobody leaves the seat.

Why does the wave not turn back? The place it has just left is still resting. It cannot fire again so soon.

```ng-draw
id: draw-wave
title: Draw the axon with charges, first with A excited, then with B excited
svg: ref: notes#wave
time: 5
```

```ng-explain
id: wave-check
prompt: The impulse is at A. In which direction does the current flow on the outer surface, and in which on the inner surface?
lines: 1
answer: Outer: from B to A. Inner: from A to B.
```

**In one breath:** Each point wakes the next one and then rests.

## Jumping from node to node

<figure class="fig" id="jump">
<svg viewBox="0 4 340 170" role="img" aria-label="Conduction in a non-myelinated and in a myelinated fibre" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="12" y="18" font-size="11" text-anchor="start" fill="currentColor" stroke="none">bare: every point in turn</text><text x="12" y="96" font-size="11" text-anchor="start" fill="currentColor" stroke="none">wrapped: from node to node</text><path d="M19,40H321q7,0 7,7V47q0,7 -7,7H19q-7,0 -7,-7V47q0,-7 7,-7Z" fill="var(--surface, #fff)" stroke="none"/><path d="M19,40H321q7,0 7,7V47q0,7 -7,7H19q-7,0 -7,-7V47q0,-7 7,-7Z" class="uf" fill="currentColor" fill-opacity="0.1" stroke-width="1.2"/><path d="M20,34L36,34M32.5,32.1L36,34L32.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M42,34L58,34M54.5,32.1L58,34L54.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M64,34L80,34M76.5,32.1L80,34L76.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M86,34L102,34M98.5,32.1L102,34L98.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M108,34L124,34M120.5,32.1L124,34L120.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M130,34L146,34M142.5,32.1L146,34L142.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M152,34L168,34M164.5,32.1L168,34L164.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M174,34L190,34M186.5,32.1L190,34L186.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M196,34L212,34M208.5,32.1L212,34L208.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M218,34L234,34M230.5,32.1L234,34L230.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M240,34L256,34M252.5,32.1L256,34L252.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M262,34L278,34M274.5,32.1L278,34L274.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M284,34L300,34M296.5,32.1L300,34L296.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M306,34L322,34M318.5,32.1L322,34L318.5,35.9" stroke="#E0B400" stroke-width="1.6"/><path d="M19,128H321q7,0 7,7V135q0,7 -7,7H19q-7,0 -7,-7V135q0,-7 7,-7Z" fill="var(--surface, #fff)" stroke="none"/><path d="M19,128H321q7,0 7,7V135q0,7 -7,7H19q-7,0 -7,-7V135q0,-7 7,-7Z" class="uf" fill="currentColor" fill-opacity="0.1" stroke-width="1.2"/><path d="M41,118H83q12,0 12,12V140q0,12 -12,12H41q-12,0 -12,-12V130q0,-12 12,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M41,118H83q12,0 12,12V140q0,12 -12,12H41q-12,0 -12,-12V130q0,-12 12,-12Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><circle cx="62" cy="123" r="2.6" fill="currentColor" stroke="none"/><path d="M117,118H159q12,0 12,12V140q0,12 -12,12H117q-12,0 -12,-12V130q0,-12 12,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M117,118H159q12,0 12,12V140q0,12 -12,12H117q-12,0 -12,-12V130q0,-12 12,-12Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><circle cx="138" cy="123" r="2.6" fill="currentColor" stroke="none"/><path d="M193,118H235q12,0 12,12V140q0,12 -12,12H193q-12,0 -12,-12V130q0,-12 12,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M193,118H235q12,0 12,12V140q0,12 -12,12H193q-12,0 -12,-12V130q0,-12 12,-12Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><circle cx="214" cy="123" r="2.6" fill="currentColor" stroke="none"/><path d="M269,118H299q12,0 12,12V140q0,12 -12,12H269q-12,0 -12,-12V130q0,-12 12,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M269,118H299q12,0 12,12V140q0,12 -12,12H269q-12,0 -12,-12V130q0,-12 12,-12Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><circle cx="284" cy="123" r="2.6" fill="currentColor" stroke="none"/><path d="M24,116C36,98 88,98 100,114" stroke="#E0B400" stroke-width="2.2"/><path d="M100.9,109.1L100,115L95.5,111.0" stroke="#E0B400" stroke-width="2.2"/><path d="M100,116C112,98 164,98 176,114" stroke="#E0B400" stroke-width="2.2"/><path d="M176.9,109.1L176,115L171.5,111.0" stroke="#E0B400" stroke-width="2.2"/><path d="M176,116C188,98 240,98 252,114" stroke="#E0B400" stroke-width="2.2"/><path d="M252.9,109.1L252,115L247.5,111.0" stroke="#E0B400" stroke-width="2.2"/><path d="M252,116C264,98 304,98 316,114" stroke="#E0B400" stroke-width="2.2"/><path d="M316.9,109.1L316,115L311.5,111.0" stroke="#E0B400" stroke-width="2.2"/><text x="100" y="168" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">node</text><path d="M100,158L100,144" stroke-width="0.8"/>
</svg>
<figcaption>Above, every point fires in turn. Below, only the nodes fire.</figcaption>
</figure>

In a wrapped fibre the myelin insulates. Ions can cross the membrane only at the **nodes of Ranvier**. The current runs under the sheath to the next node, and only there a new action potential arises. The impulse seems to **jump** from node to node: **[[saltatory conduction|saltatory-conduction]]**.

This is **much faster**. It also saves ATP, as fewer ions leak.

Now **puzzle 2**. The news of the knock runs in wrapped fibres, at about 50 metres in a second. Much of the news of the ache runs in thin bare ones, at about 1 metre in a second.

```ng-numerical
id: delay-num
title: How long after the knock does the ache come?
question: From toe to brain it is {{d}} cm. The touch runs at 50 m/s, the ache at {{v}} m/s. How many seconds after the touch does the ache arrive?
var: d | 120 | 180 | 5
var: v | 0.8 | 2 | 0.1
let: m = d/100
let: s = m/v
let: f = m/50
answer: d/100/v - d/100/50
unit: s
dp: 2
tol: 3
step: Ache: ${{m:2}}\div{{v:1}}={{s:2}}$ s
step: Touch: ${{m:2}}\div50={{f:3}}$ s
step: Difference: **{{d/100/v-d/100/50:2}} s**
```

```ng-video
id: video-jump
title: Saltatory conduction in neurons | Human anatomy and physiology | Health & Medicine | Khan Academy
youtube: https://www.youtube.com/watch?v=ikFUv-gdNLQ
channel: Khan Academy
note: Then draw two fibres one below the other and mark where action potentials arise in each.
```

```ng-compare
id: mye-compare
title: Conduction in the two kinds of fibre
cols: Myelinated | Non-myelinated
row: Action potential | only at the nodes | at every point
row: Way | jumps | runs on
row: Speed | fast | slow
row: ATP needed | less | more
```

In multiple sclerosis the body’s own defence attacks the myelin of the CNS. Messages slow down or get lost.

```ng-explain
id: jump-check
prompt: Why would an axon wrapped from end to end, without any node, not conduct?
lines: 2
answer: Nowhere could ions cross the membrane, so no new action potential would arise. The current would fade away.
```

**In one breath:** Myelin makes the message jump, and jumping is fast.

## Where one neuron ends

At the end of the axon the road stops. Between two neurons lies a junction: the **[[synapse]]**. The membrane of the **pre-synaptic neuron** and that of the **post-synaptic neuron** form it. There may or may not be a gap between them.

```ng-compare
id: syn-compare
title: Two kinds of synapse
cols: Electrical synapse | Chemical synapse
row: Membranes | very close together | synaptic cleft between them
row: Carrier | electric current | neuro­transmitter
row: Speed | always faster | slower
row: In our body | rare | common
```

Why use the slower kind so much? A current only passes on what it gets. A chemical can say **go** or **stop**, and it can be made stronger or weaker.

```ng-explain
id: syn-kind
prompt: A crayfish must flick its tail away from a fish within a few thousandths of a second. Which kind of synapse would you expect on that road?
lines: 1
answer: Electrical synapses: they are always faster.
```

**In one breath:** Electrical is faster, chemical can choose.

## Across the gap

```ng-figure
id: synapse
title: A chemical synapse
svg:
<svg viewBox="40 0 266 206" role="img" aria-label="A chemical synapse" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M152,6V46C150,62 116,68 114,92C112,118 134,120 170,120C206,120 230,118 228,92C226,68 192,62 188,46V6Z" fill="var(--surface, #fff)" stroke="none"/><path d="M152,6V46C150,62 116,68 114,92C112,118 134,120 170,120C206,120 230,118 228,92C226,68 192,62 188,46V6Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.2"/><path d="M100,150C120,136 140,136 170,136C200,136 222,136 242,150C252,160 250,186 244,200H98C92,186 90,160 100,150Z" fill="var(--surface, #fff)" stroke="none"/><path d="M100,150C120,136 140,136 170,136C200,136 222,136 242,150C252,160 250,186 244,200H98C92,186 90,160 100,150Z" class="uf" fill="currentColor" fill-opacity="0.07" stroke-width="1.2"/><path d="M170,12L170,44M172.4,39.6L170,44L167.6,39.6" stroke="#E0B400" stroke-width="2.6"/><path d="M133,82a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M133,82a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M133,82a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" stroke-width="1.1"/><circle cx="137.5" cy="80.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="142.5" cy="80.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="140" cy="84.8" r="1.5" fill="currentColor" stroke="none"/><path d="M151,72a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M151,72a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M151,72a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" stroke-width="1.1"/><circle cx="155.5" cy="70.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="160.5" cy="70.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="158" cy="74.8" r="1.5" fill="currentColor" stroke="none"/><path d="M171,80a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M171,80a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M171,80a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" stroke-width="1.1"/><circle cx="175.5" cy="78.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="180.5" cy="78.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="178" cy="82.8" r="1.5" fill="currentColor" stroke="none"/><path d="M193,86a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M193,86a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M193,86a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" stroke-width="1.1"/><circle cx="197.5" cy="84.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="202.5" cy="84.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="200" cy="88.8" r="1.5" fill="currentColor" stroke="none"/><path d="M127,100a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M127,100a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M127,100a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" stroke-width="1.1"/><circle cx="131.5" cy="98.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="136.5" cy="98.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="134" cy="102.8" r="1.5" fill="currentColor" stroke="none"/><path d="M153,94a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M153,94a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M153,94a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" stroke-width="1.1"/><circle cx="157.5" cy="92.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="162.5" cy="92.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="160" cy="96.8" r="1.5" fill="currentColor" stroke="none"/><path d="M179,100a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M179,100a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" class="uf" fill="currentColor" fill-opacity="0.0" stroke-width="1.2"/><path d="M179,100a7,7 0 1 0 14,0a7,7 0 1 0 -14,0Z" stroke-width="1.1"/><circle cx="183.5" cy="98.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="188.5" cy="98.5" r="1.5" fill="currentColor" stroke="none"/><circle cx="186" cy="102.8" r="1.5" fill="currentColor" stroke="none"/><path d="M204,118C200,104 222,104 218,117Z" fill="var(--surface, #fff)" stroke-width="1.1"/><circle cx="208" cy="113" r="1.5" fill="currentColor" stroke="none"/><circle cx="213" cy="114" r="1.5" fill="currentColor" stroke="none"/><circle cx="210" cy="122" r="1.5" fill="currentColor" stroke="none"/><circle cx="216" cy="125" r="1.5" fill="currentColor" stroke="none"/><circle cx="206" cy="128" r="1.5" fill="currentColor" stroke="none"/><circle cx="212" cy="131" r="1.5" fill="currentColor" stroke="none"/><path d="M146,122C142,108 164,108 160,121Z" fill="var(--surface, #fff)" stroke-width="1.1"/><circle cx="150" cy="116" r="1.5" fill="currentColor" stroke="none"/><circle cx="156" cy="116" r="1.5" fill="currentColor" stroke="none"/><circle cx="152" cy="125" r="1.5" fill="currentColor" stroke="none"/><circle cx="158" cy="128" r="1.5" fill="currentColor" stroke="none"/><circle cx="148" cy="130" r="1.5" fill="currentColor" stroke="none"/><path d="M124,133h12v12h-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M124,132q2,5 1,12h-3q-3,-6 2,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M124,132q2,5 1,12h-3q-3,-6 2,-12Z" class="uf" fill="currentColor" fill-opacity="0.7" stroke-width="1.2"/><path d="M136,132q-2,5 -1,12h3q3,-6 -2,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M136,132q-2,5 -1,12h3q3,-6 -2,-12Z" class="uf" fill="currentColor" fill-opacity="0.7" stroke-width="1.2"/><path d="M148,133h12v12h-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M148,132q2,5 1,12h-3q-3,-6 2,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M148,132q2,5 1,12h-3q-3,-6 2,-12Z" class="uf" fill="currentColor" fill-opacity="0.7" stroke-width="1.2"/><path d="M160,132q-2,5 -1,12h3q3,-6 -2,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M160,132q-2,5 -1,12h3q3,-6 -2,-12Z" class="uf" fill="currentColor" fill-opacity="0.7" stroke-width="1.2"/><path d="M174,133h12v12h-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M174,132q2,5 1,12h-3q-3,-6 2,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M174,132q2,5 1,12h-3q-3,-6 2,-12Z" class="uf" fill="currentColor" fill-opacity="0.7" stroke-width="1.2"/><path d="M186,132q-2,5 -1,12h3q3,-6 -2,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M186,132q-2,5 -1,12h3q3,-6 -2,-12Z" class="uf" fill="currentColor" fill-opacity="0.7" stroke-width="1.2"/><path d="M202,133h12v12h-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M202,132q2,5 1,12h-3q-3,-6 2,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M202,132q2,5 1,12h-3q-3,-6 2,-12Z" class="uf" fill="currentColor" fill-opacity="0.7" stroke-width="1.2"/><path d="M214,132q-2,5 -1,12h3q3,-6 -2,-12Z" fill="var(--surface, #fff)" stroke="none"/><path d="M214,132q-2,5 -1,12h3q3,-6 -2,-12Z" class="uf" fill="currentColor" fill-opacity="0.7" stroke-width="1.2"/><path d="M154,140V164" stroke="#E0B400" stroke-width="1.8"/><path d="M156.9,160.7L154,166L151.1,160.7" stroke="#E0B400" stroke-width="1.8"/><path d="M208,140V164" stroke="#E0B400" stroke-width="1.8"/><path d="M210.9,160.7L208,166L205.1,160.7" stroke="#E0B400" stroke-width="1.8"/><path d="M68,24L150,20" stroke-width="0.8"/><path d="M68,72L133,81" stroke-width="0.8"/><path d="M68,128L112,128" stroke-width="0.8"/><path d="M68,182L96,178" stroke-width="0.8"/><path d="M276,50L228,86" stroke-width="0.8"/><path d="M276,104L215,125" stroke-width="0.8"/><path d="M276,150L214,141" stroke-width="0.8"/>
</svg>
caption: The gold arrows: the message as an impulse, before and after the gap.
part: 68, 24 | Axon terminal | The impulse arrives here.
part: 68, 72 | Synaptic vesicle | Filled with neurotransmitter.
part: 68, 128 | Synaptic cleft | Gap filled with fluid.
part: 68, 182 | Post-synaptic neuron | Here a new potential can arise.
part: 276, 50 | Pre-synaptic membrane | Vesicles fuse with it.
part: 276, 104 | Neurotransmitter | Diffuses across the gap.
part: 276, 150 | Receptor | Fits one transmitter and opens an ion channel.
```

```ng-steps
id: cross
title: How the message crosses
step: An impulse arrives at the **axon terminal**.
step: The **synaptic vesicles** move to the membrane and **fuse** with it.
step: They release their **neurotransmitter** into the **synaptic cleft**.
step: It binds to its **receptors** on the post-synaptic membrane.
step: **Ion channels open**, ions enter, and a **new potential** arises in the next neuron.
```

The **[[synaptic cleft|synaptic-cleft]]** is only about 20 millionths of a millimetre wide. An impulse cannot jump even that. So the message changes its carrier: **electrical, then chemical, then electrical again**. One **[[neurotransmitter]]** you know is **[[acetylcholine]]**.

```ng-mnemonic
id: vfrbo
title: Five steps at the synapse
trick: **V**ery **F**ast **R**unners **B**ring **O**rders
meaning: **V**esicles move, **F**use, **R**elease the transmitter; it **B**inds to receptors; ion channels **O**pen.
prompt: Name the five steps at a chemical synapse after the impulse has arrived.
```

```ng-video
id: video-synapse
title: 2-Minute Neuroscience: Synaptic Transmission
youtube: https://www.youtube.com/watch?v=WhowH0kb7n0
channel: Neuroscientifically Challenged
note: Then draw the synapse and number the five steps in your drawing.
```

```ng-draw
id: draw-synapse
title: Draw a chemical synapse and label it
svg: ref: notes#synapse
time: 7
```

```ng-fill
id: carrier-fill
title: Quick check: what carries the message here?
cols: Place | Carrier
row: along the axon | [[a change of charge: ions]]
row: across the synaptic cleft | [[a neurotransmitter]]
row: in the next neuron | [[ions again]]
```

**In one breath:** Vesicle, cleft, receptor, channel: the message swims across.

## Go or stop

The new potential in the next neuron can be of two kinds:

- **Excitatory:** it brings the neuron closer to firing. A **go**.
- **Inhibitory:** it takes the neuron further away from firing. A **stop**.

One neuron of the brain listens to thousands of synapses. It adds up all the *go* and all the *stop*. Only if the sum reaches the threshold does it fire. It is the smallest decision in the world.

```ng-numerical
id: sum-num
title: Does it fire?
question: A neuron rests at −70 mV and fires at −55 mV. In our simple model each excitatory signal lifts it by 1 mV and each inhibitory signal lowers it by 1 mV. {{i}} inhibitory signals arrive. How many excitatory signals must arrive together with them, at least, to make it fire?
var: i | 0 | 20 | 1
answer: 15 + i
unit: signals
dp: 0
tol: 1
step: The gap to the threshold: $70-55=15$ mV.
step: The brakes must be made up for as well: $15+{{i}}=$ **{{15+i}}**
```

```ng-explain
id: stop-check
prompt: Strychnine is a poison that blocks inhibitory synapses in the spinal cord. What happens to the muscles, and why?
lines: 2
answer: They go into violent cramps. The *stop* is missing, so every small stimulus sets off many motor neurons.
```

**In one breath:** A neuron adds up the go and the stop, and then decides.

## A street with one direction

Prick an axon in the middle. The impulse runs to **both** ends. The axon itself has no direction.

The synapse has. **Vesicles lie only on one side, receptors only on the other.** So a message crosses one way, never back. This is **puzzle 3**. Every chain of neurons has such valves in it, so news from the finger can never turn round and run back to it.

The synapse is also the place where the message can be changed from outside. Many medicines and poisons act there: they cover a receptor, or keep the transmitter longer in the cleft.

```ng-explain
id: street-check
prompt: A substance fits the receptor but does not open the channel. What happens to the message at this synapse?
lines: 2
answer: It stops there. The receptor is covered, so the neurotransmitter cannot bind, and no new potential arises.
```

**In one breath:** The axon could run both ways; the synapse allows only one.

## Wrapped in three coats

```ng-figure
id: meninges
title: What lies between your hair and your brain
svg:
<svg viewBox="0 8 300 156" role="img" aria-label="Coverings of the brain from the skull inwards" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,14H250V34H30Z" fill="var(--surface, #fff)" stroke="none"/><path d="M30,14H250V34H30Z" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M30,36H250V62H30Z" fill="var(--surface, #fff)" stroke="none"/><path d="M30,36H250V62H30Z" fill="currentColor" fill-opacity="0.32" stroke-width="1.2"/><circle cx="40" cy="43" r="1.6" fill="currentColor" stroke="none"/><circle cx="55" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="70" cy="44" r="1.6" fill="currentColor" stroke="none"/><circle cx="85" cy="51" r="1.6" fill="currentColor" stroke="none"/><circle cx="100" cy="45" r="1.6" fill="currentColor" stroke="none"/><circle cx="115" cy="52" r="1.6" fill="currentColor" stroke="none"/><circle cx="130" cy="46" r="1.6" fill="currentColor" stroke="none"/><circle cx="145" cy="53" r="1.6" fill="currentColor" stroke="none"/><circle cx="160" cy="47" r="1.6" fill="currentColor" stroke="none"/><circle cx="175" cy="54" r="1.6" fill="currentColor" stroke="none"/><circle cx="190" cy="48" r="1.6" fill="currentColor" stroke="none"/><circle cx="205" cy="55" r="1.6" fill="currentColor" stroke="none"/><circle cx="220" cy="49" r="1.6" fill="currentColor" stroke="none"/><circle cx="235" cy="43" r="1.6" fill="currentColor" stroke="none"/><path d="M30,66H250V78H30Z" fill="var(--surface, #fff)" stroke="none"/><path d="M30,66H250V78H30Z" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1.2"/><path d="M30,82H250V87H30Z" fill="var(--surface, #fff)" stroke="none"/><path d="M30,82H250V87H30Z" class="uf" fill="currentColor" fill-opacity="0.2" stroke-width="1.2"/><path d="M44,87L47,100M60,87L63,103M98,87L101,97M112,87L115,100M150,87L153,102M168,87L171,99M214,87L217,100M236,87L239,101" stroke-width="0.7"/><path d="M30,112C44,96 60,96 66,112C70,132 78,132 82,112C90,94 118,94 124,112C128,134 136,134 140,112C150,94 176,94 182,112C186,132 194,132 198,112C206,96 236,96 250,110V160H30Z" fill="var(--surface, #fff)" stroke="none"/><path d="M30,112C44,96 60,96 66,112C70,132 78,132 82,112C90,94 118,94 124,112C128,134 136,134 140,112C150,94 176,94 182,112C186,132 194,132 198,112C206,96 236,96 250,110V160H30Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M30,112C44,96 60,96 66,112C70,132 78,132 82,112C90,94 118,94 124,112C128,134 136,134 140,112C150,94 176,94 182,112C186,132 194,132 198,112C206,96 236,96 250,110" class="u" stroke-width="2.6"/><path d="M262,48L248,48" stroke-width="0.8"/><path d="M18,72L32,72" stroke-width="0.8"/><path d="M262,86L248,84.5" stroke-width="0.8"/><path d="M18,112L32,110" stroke-width="0.8"/><path d="M262,136L240,136" stroke-width="0.8"/>
</svg>
caption: A cut through the top of the head, from outside to inside.
part: 262, 48 | Skull | The bony box of the cranium.
part: 18, 72 | Dura mater | Outer layer, tough.
part: 262, 86 | Arachnoid | Middle layer, very thin.
part: 18, 112 | Pia mater | Inner layer. It touches the brain and follows every fold.
part: 262, 136 | Brain tissue | The cerebral cortex.
```

The **skull** protects the brain. Inside it lie three **cranial [[meninges]]**:

- outer: **dura mater**,
- middle, very thin: **arachnoid**,
- inner, in contact with the brain: **pia mater**.

Between arachnoid and pia a clear fluid softens every knock. In meningitis the coats are inflamed. Then a little of this fluid is taken from the lower back and tested: the same coats go on around the spinal cord.

```ng-mnemonic
id: dap
title: The three coats in order
trick: **PAD** the brain
meaning: From the brain outwards: **P**ia mater, **A**rachnoid, **D**ura mater.
prompt: Name the three meninges, starting at the brain.
```

```ng-explain
id: men-check
prompt: A needle goes from the skull to the brain. Which coats does it pass, in order?
lines: 1
answer: Dura mater, arachnoid, pia mater.
```

**In one breath:** Bone, dura, arachnoid, pia, brain.

## The brain in one cut

```ng-figure
id: brain
title: The human brain, cut down the middle
svg:
<svg viewBox="30 8 294 236" role="img" aria-label="The human brain cut down the middle, seen from the left" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M100,118C82,104 84,62 112,42C140,20 204,20 234,46C262,72 264,118 242,134C230,142 214,136 203,124C205,98 182,72 156,73C134,74 121,90 124,108C124,118 120,123 114,123C108,124 104,122 100,118Z" fill="var(--surface, #fff)" stroke="none"/><path d="M100,118C82,104 84,62 112,42C140,20 204,20 234,46C262,72 264,118 242,134C230,142 214,136 203,124C205,98 182,72 156,73C134,74 121,90 124,108C124,118 120,123 114,123C108,124 104,122 100,118Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.2"/><path d="M108,60C120,62 122,72 114,80M134,34C132,48 142,54 150,48M164,26C162,40 172,46 180,40M206,34C198,44 204,56 214,54M238,60C226,62 222,72 230,80M252,96C240,92 232,100 238,110M96,92C104,90 110,94 110,102M150,60C160,56 172,58 180,64M200,72C204,80 212,86 218,84M216,108C220,114 224,122 232,122M124,86C120,80 124,72 132,70" stroke-width="1"/><path d="M129,108C124,92 136,79 157,79C179,79 196,94 197,112" stroke-width="8.4"/><path d="M129,108C124,92 136,79 157,79C179,79 196,94 197,112" stroke="var(--surface, #fff)" stroke-width="6"/><path d="M129,108C124,92 136,79 157,79C179,79 196,94 197,112" class="u" stroke-width="6" stroke-opacity="0.35"/><path d="M140,122C134,116 134,110 142,108C150,112 156,118 156,126C152,134 146,134 144,140C143,146 134,146 135,139C137,134 140,130 140,122Z" fill="var(--surface, #fff)" stroke="none"/><path d="M140,122C134,116 134,110 142,108C150,112 156,118 156,126C152,134 146,134 144,140C143,146 134,146 135,139C137,134 140,130 140,122Z" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M160,126C166,122 180,118 188,120C196,118 198,126 194,129C199,130 199,138 192,139C190,142 188,144 187,148L161,142C158,136 158,130 160,126Z" fill="var(--surface, #fff)" stroke="none"/><path d="M160,126C166,122 180,118 188,120C196,118 198,126 194,129C199,130 199,138 192,139C190,142 188,144 187,148L161,142C158,136 158,130 160,126Z" class="uf" fill="currentColor" fill-opacity="0.36" stroke-width="1.2"/><path d="M178,122C180,130 180,138 178,146" stroke-width="1.6"/><path d="M161,142L187,148C190,156 190,164 188,172L164,176C150,172 148,150 161,142Z" fill="var(--surface, #fff)" stroke="none"/><path d="M161,142L187,148C190,156 190,164 188,172L164,176C150,172 148,150 161,142Z" class="uf" fill="currentColor" fill-opacity="0.22" stroke-width="1.2"/><path d="M164,176L188,172C190,186 192,198 192,212H176C174,198 166,190 164,176Z" fill="var(--surface, #fff)" stroke="none"/><path d="M164,176L188,172C190,186 192,198 192,212H176C174,198 166,190 164,176Z" class="uf" fill="currentColor" fill-opacity="0.42" stroke-width="1.2"/><path d="M176,212H192C193,222 193,230 193,240H179C179,230 178,222 176,212Z" fill="var(--surface, #fff)" stroke="none"/><path d="M176,212H192C193,222 193,230 193,240H179C179,230 178,222 176,212Z" class="uf" fill="currentColor" fill-opacity="0.06" stroke-width="1.2"/><path d="M147,105a20,12 0 1 0 40,0a20,12 0 1 0 -40,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M147,105a20,12 0 1 0 40,0a20,12 0 1 0 -40,0Z" class="uf" fill="currentColor" fill-opacity="0.42" stroke-width="1.2"/><path d="M194,148C202,134 232,136 246,146C258,158 250,180 232,186C214,190 196,182 192,168C190,160 190,154 194,148Z" fill="var(--surface, #fff)" stroke="none"/><path d="M194,148C202,134 232,136 246,146C258,158 250,180 232,186C214,190 196,182 192,168C190,160 190,154 194,148Z" class="uf" fill="currentColor" fill-opacity="0.2" stroke-width="1.2"/><path d="M194,160C210,160 220,162 240,158M206,160C212,150 220,146 226,144M222,161C230,154 238,152 244,152M208,161C214,170 222,176 228,180M224,162C232,168 238,172 242,172M200,160C204,168 206,174 210,180" stroke-width="1.1"/><path d="M68,40L106,58" stroke-width="0.8"/><path d="M68,86L142,84" stroke-width="0.8"/><path d="M68,132L138,120" stroke-width="0.8"/><path d="M68,186L156,160" stroke-width="0.8"/><path d="M290,40L176,100" stroke-width="0.8"/><path d="M290,96L193,124" stroke-width="0.8"/><path d="M290,150L248,160" stroke-width="0.8"/><path d="M290,214L190,200" stroke-width="0.8"/>
</svg>
caption: The front is on the left. The darker parts lie deep inside.
part: 68, 40 | Cerebrum | The largest part, in two halves.
part: 68, 86 | Corpus callosum | Tract of fibres that joins the two halves.
part: 68, 132 | Hypothalamus | Below the thalamus.
part: 68, 186 | Pons | Fibre tracts that link parts of the brain.
part: 290, 40 | Thalamus | Centre for sensory and motor signals.
part: 290, 96 | Midbrain | With the four corpora quadrigemina at its back.
part: 290, 150 | Cerebellum | Folded; balance and exact movement.
part: 290, 214 | Medulla oblongata | Goes over into the spinal cord.
```

The brain is the **command and control system** of the body. It looks after movement, balance, the vital organs, body temperature, hunger and thirst, the daily rhythm, several glands and behaviour. In it you see, hear, speak, remember and feel.

It has three major parts:

<figure class="fig" id="three">
<svg viewBox="20 14 284 206" role="img" aria-label="Forebrain, midbrain and hindbrain" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M100,118C82,104 84,62 112,42C140,20 204,20 234,46C262,72 264,118 242,134C230,142 214,136 203,124C205,98 182,72 156,73C134,74 121,90 124,108C124,118 120,123 114,123C108,124 104,122 100,118Z" fill="var(--surface, #fff)" stroke="none"/><path d="M100,118C82,104 84,62 112,42C140,20 204,20 234,46C262,72 264,118 242,134C230,142 214,136 203,124C205,98 182,72 156,73C134,74 121,90 124,108C124,118 120,123 114,123C108,124 104,122 100,118Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><path d="M129,108C124,92 136,79 157,79C179,79 196,94 197,112" class="u" stroke-width="6" stroke-opacity="0.4"/><path d="M147,105a20,12 0 1 0 40,0a20,12 0 1 0 -40,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M147,105a20,12 0 1 0 40,0a20,12 0 1 0 -40,0Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><path d="M140,122C134,116 134,110 142,108C150,112 156,118 156,126C152,134 146,134 144,140C143,146 134,146 135,139C137,134 140,130 140,122Z" fill="var(--surface, #fff)" stroke="none"/><path d="M140,122C134,116 134,110 142,108C150,112 156,118 156,126C152,134 146,134 144,140C143,146 134,146 135,139C137,134 140,130 140,122Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke-width="1.2"/><path d="M160,126C166,122 180,118 188,120C196,118 198,126 194,129C199,130 199,138 192,139C190,142 188,144 187,148L161,142C158,136 158,130 160,126Z" fill="var(--surface, #fff)" stroke="none"/><path d="M160,126C166,122 180,118 188,120C196,118 198,126 194,129C199,130 199,138 192,139C190,142 188,144 187,148L161,142C158,136 158,130 160,126Z" class="uf" fill="currentColor" fill-opacity="0.95" stroke-width="1.2"/><path d="M161,142L187,148C190,156 190,164 188,172L164,176C150,172 148,150 161,142Z" fill="var(--surface, #fff)" stroke="none"/><path d="M161,142L187,148C190,156 190,164 188,172L164,176C150,172 148,150 161,142Z" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1.2"/><path d="M164,176L188,172C190,186 192,198 192,212H176C174,198 166,190 164,176Z" fill="var(--surface, #fff)" stroke="none"/><path d="M164,176L188,172C190,186 192,198 192,212H176C174,198 166,190 164,176Z" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1.2"/><path d="M194,148C202,134 232,136 246,146C258,158 250,180 232,186C214,190 196,182 192,168C190,160 190,154 194,148Z" fill="var(--surface, #fff)" stroke="none"/><path d="M194,148C202,134 232,136 246,146C258,158 250,180 232,186C214,190 196,182 192,168C190,160 190,154 194,148Z" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1.2"/><text x="172" y="56" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">forebrain</text><text x="66" y="136" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">midbrain</text><path d="M96,133L160,134" stroke-width="0.8"/><text x="256" y="212" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hindbrain</text><path d="M250,200L238,182" stroke-width="0.8"/><path d="M224,206L192,196" stroke-width="0.8"/>
</svg>
<figcaption>Three parts. The two lower ones are small and vital.</figcaption>
</figure>

- **Forebrain:** cerebrum, thalamus, hypothalamus.
- **Midbrain.**
- **Hindbrain:** pons, cerebellum, medulla oblongata.

```ng-video
id: video-brain
title: Brain: Parts & functions | Control & Coordination | Class 10 | Biology | Khan Academy
youtube: https://www.youtube.com/watch?v=DtkRGbTp1s8
channel: Khan Academy India - English
note: Then write the parts of the forebrain and the hindbrain from memory, each with one job.
```

```ng-draw
id: draw-brain
title: Draw the brain in section and label eight parts
svg: ref: notes#brain
time: 9
```

```ng-fill
id: brain-fill
title: Quick check: fore, mid or hind?
cols: Part | Belongs to
row: thalamus | [[forebrain]]
row: cerebellum | [[hindbrain]]
row: corpora quadrigemina | [[midbrain]]
row: hypothalamus | [[forebrain]]
row: pons | [[hindbrain]]
```

**In one breath:** Forebrain thinks and feels, midbrain links, hindbrain steadies and keeps you alive.

## Two halves and a bridge

```ng-figure
id: cut
title: The cerebrum cut from ear to ear
svg:
<svg viewBox="0 6 300 160" role="img" aria-label="The cerebrum cut across: grey cortex outside, white matter inside" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M150,30C110,14 60,34 48,78C40,116 58,150 96,156C116,158 128,148 134,138H166C172,148 184,158 204,156C242,150 260,116 252,78C240,34 190,14 150,30Z" fill="var(--surface, #fff)" stroke="none"/><path d="M150,30C110,14 60,34 48,78C40,116 58,150 96,156C116,158 128,148 134,138H166C172,148 184,158 204,156C242,150 260,116 252,78C240,34 190,14 150,30Z" class="uf" fill="currentColor" fill-opacity="0.62" stroke-width="1.2"/><path d="M144,58C142,40 112,34 92,46C96,56 92,62 82,58C66,66 60,82 62,94C72,92 78,98 70,106C68,122 80,140 98,142C96,132 104,128 112,136C120,132 128,120 130,108C134,102 142,100 150,100C158,100 166,102 170,108C172,120 180,132 188,136C196,128 204,132 202,142C220,140 232,122 230,106C222,98 228,92 238,94C240,82 234,66 218,58C208,62 204,56 208,46C188,34 158,40 156,58C156,68 154,74 150,74C146,74 144,68 144,58Z" fill="var(--surface, #fff)" stroke-width=".9"/><path d="M150,30V74" stroke="var(--surface, #fff)" stroke-width="5"/><path d="M147.500,31V72M152.500,31V72" stroke-width="1"/><path d="M96,92C120,84 134,86 150,86S180,84 204,92M100,100C120,92 136,92 150,92S180,92 200,100" stroke="#E0B400" stroke-width="2"/><path d="M126,122a10,8 0 1 0 20,0a10,8 0 1 0 -20,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M126,122a10,8 0 1 0 20,0a10,8 0 1 0 -20,0Z" class="uf" fill="currentColor" fill-opacity="0.42" stroke-width="1.2"/><path d="M154,122a10,8 0 1 0 20,0a10,8 0 1 0 -20,0Z" fill="var(--surface, #fff)" stroke="none"/><path d="M154,122a10,8 0 1 0 20,0a10,8 0 1 0 -20,0Z" class="uf" fill="currentColor" fill-opacity="0.42" stroke-width="1.2"/><path d="M28,56L52,70" stroke-width="0.8"/><path d="M272,56L232,74" stroke-width="0.8"/><path d="M272,118L196,94" stroke-width="0.8"/><path d="M150,14L150,28" stroke-width="0.8"/><path d="M28,128L127,123" stroke-width="0.8"/>
</svg>
caption: Simplified. Dark: grey matter. Pale: white matter.
part: 28, 56 | Cerebral cortex (grey matter) | Cell bodies of neurons lie here.
part: 272, 56 | White matter | Fibres in myelin sheaths.
part: 272, 118 | Corpus callosum | Gold: messages cross from one half to the other.
part: 150, 14 | Deep cleft | Divides the cerebrum lengthwise.
part: 28, 128 | Thalamus | The cerebrum wraps around it.
```

The **[[cerebrum]]** is the largest and **most developed** part of the human brain. A deep cleft divides it into the **left and right cerebral hemispheres**. The **[[corpus callosum|corpus-callosum]]**, a tract of nerve fibres, joins them.

- Outside: the **[[cerebral cortex|cerebral-cortex]]**. The **cell bodies** are concentrated here and make it greyish: **[[grey matter|grey-matter]]**. It is thrown into prominent **folds**.
- Inside: **fibres with myelin sheaths**. Myelin gives an opaque white look: **[[white matter|white-matter]]**.

Why the folds? Spread out, the cortex would cover a large newspaper page. Folded, it fits into your head.

```ng-explain
id: grey-check
prompt: A slice of brain shows a grey rim and a white inside. In which part do neurons receive and work out messages, and in which do they only pass them on?
lines: 2
answer: They work them out in the grey rim, where the cell bodies and synapses are. The white inside is made of fibres.
```

**In one breath:** Grey outside with cell bodies, white inside with cables.

## A map on the cortex

<figure class="fig" id="areas">
<svg viewBox="24 8 288 180" role="img" aria-label="Areas of the cerebral cortex, left side" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M196,136C206,132 232,132 242,140C244,158 222,166 206,160C198,154 194,144 196,136Z" fill="var(--surface, #fff)" stroke="none"/><path d="M196,136C206,132 232,132 242,140C244,158 222,166 206,160C198,154 194,144 196,136Z" class="uf" fill="currentColor" fill-opacity="0.2" stroke-width="1.2"/><path d="M178,146L196,142C198,156 200,168 200,180H188C186,166 182,156 178,146Z" fill="var(--surface, #fff)" stroke="none"/><path d="M178,146L196,142C198,156 200,168 200,180H188C186,166 182,156 178,146Z" class="uf" fill="currentColor" fill-opacity="0.1" stroke-width="1.2"/><path d="M96,120C78,104 78,64 108,42C138,20 200,18 232,44C260,68 262,108 244,126C230,136 212,134 196,136C176,152 134,152 118,136C112,128 104,124 96,120Z" fill="var(--surface, #fff)" stroke="none"/><path d="M96,120C78,104 78,64 108,42C138,20 200,18 232,44C260,68 262,108 244,126C230,136 212,134 196,136C176,152 134,152 118,136C112,128 104,124 96,120Z" class="uf" fill="currentColor" fill-opacity="0.1" stroke-width="1.2"/><path d="M160,25L172,24C170,50 158,80 146,104L134,102C146,78 158,50 160,25Z" fill="var(--surface, #fff)" stroke="none"/><path d="M160,25L172,24C170,50 158,80 146,104L134,102C146,78 158,50 160,25Z" fill="#E0B400" fill-opacity="0.95" stroke-width="1.2"/><path d="M174,24L188,25C186,52 172,84 158,106L148,105C160,82 172,52 174,24Z" fill="var(--surface, #fff)" stroke="none"/><path d="M174,24L188,25C186,52 172,84 158,106L148,105C160,82 172,52 174,24Z" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="1.2"/><path d="M173,24C171,50 160,80 147,105M112,116C130,108 160,112 192,96" stroke-width="1.8"/><path d="M233,46C258,68 262,108 244,126C236,130 230,130 226,130C236,110 238,76 226,40Z" fill="var(--surface, #fff)" stroke="none"/><path d="M233,46C258,68 262,108 244,126C236,130 230,130 226,130C236,110 238,76 226,40Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><path d="M146,118C158,112 176,112 184,108C184,120 164,126 148,126Z" fill="var(--surface, #fff)" stroke="none"/><path d="M146,118C158,112 176,112 184,108C184,120 164,126 148,126Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke-width="1.2"/><text x="115" y="80" font-size="10" text-anchor="middle" fill="currentColor" stroke="none">association</text><text x="205" y="88" font-size="10" text-anchor="middle" fill="currentColor" stroke="none">association</text><text x="110" y="22" font-size="11" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">motor</text><path d="M114,20L158,32" stroke-width="0.8"/><text x="222" y="20" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">sensory</text><path d="M219,18L184,32" stroke-width="0.8"/><text x="272" y="76" font-size="11" text-anchor="start" fill="currentColor" stroke="none">seeing</text><path d="M269,74L252,80" stroke-width="0.8"/><text x="110" y="166" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">hearing</text><path d="M118,155L156,122" stroke-width="0.8"/>
</svg>
<figcaption>The left side of the cerebrum. Gold: here the orders to the muscles start.</figcaption>
</figure>

The cortex contains:

- **motor areas:** orders for voluntary movement start here,
- **sensory areas:** news from the senses arrives here,
- **association areas:** large regions that are neither clearly sensory nor clearly motor. They join the senses with one another and are needed for **memory and communication**.

Now **puzzle 5**. Most fibres **cross over** on their way down. So the left half moves the right arm. In most people the left half also holds the main areas for speech. If a clot blocks a vessel on the left side, the right arm and the words can go together. Doctors can tell the side of the damage from the side of the weakness.

<aside class="side-note"><b>Side note:</b> The crossing of the fibres and the speech areas are not in this edition of the textbook.</aside>

```ng-explain
id: map-check
prompt: You see a mango, smell it, and remember a summer at your grandmother’s house. Which kind of area joins all this?
lines: 1
answer: The association areas: they are responsible for intersensory association and memory.
```

**In one breath:** Sensory areas receive, motor areas order, association areas make sense of it.

## The relay and the thermostat

The cerebrum wraps around the **[[thalamus]]**. It is a **major coordinating centre for sensory and motor signals**. Most news from the senses stops here on its way to the cortex.

At its base lies the **[[hypothalamus]]**. Small as it is, it watches over the whole body:

- centres for **body temperature**, **hunger** and **thirst**,
- **neurosecretory cells**, which make the **hypothalamic hormones**,
- the **24-hour clock**. This is the **master clock**, and the answer to **puzzle 6**: your cousin’s clock is still on Delhi time. Light in the morning turns it by about an hour a day.

```ng-mnemonic
id: five-h
title: What does the hypothalamus look after?
trick: Five **H** for the **H**ypothalamus
meaning: **H**eat, **H**unger, **H**₂O (thirst), **H**ormones, **H**ours (the daily clock).
prompt: Name five things the hypothalamus controls.
```

```ng-compare
id: thal-hypo
title: Thalamus and hypothalamus
cols: Thalamus | Hypothalamus
row: Place | wrapped by the cerebrum | at the base of the thalamus
row: Main work | relays sensory and motor signals | temperature, hunger, thirst
row: Hormones | none | makes several
```

```ng-explain
id: hypo-check
prompt: In fever you shiver although your skin is hot. The hypothalamus has set its target higher. Explain the shivering.
lines: 2
answer: The body is still colder than the new target. The hypothalamus orders the muscles to make heat until the target is reached.
```

**In one breath:** The thalamus passes on, the hypothalamus keeps steady.

## Feeling and remembering

The **inner parts of the cerebral hemispheres** and a group of deep structures, among them the **amygdala** and the **[[hippocampus]]**, form the **limbic lobe** or **[[limbic system|limbic-system]]**. Together with the hypothalamus it is involved in

- **emotional reactions:** excitement, pleasure, rage, fear,
- **motivation**,
- **sexual behaviour**.

The book’s summary adds smell and autonomic responses: fear makes the heart race.

The hippocampus is needed to lay down new memories. In Alzheimer’s disease it is among the first parts to suffer: people forget this morning, but not their childhood.

```ng-explain
id: limbic-check
prompt: A dog growls behind a gate. Name one thing the amygdala, one the hypothalamus and one the motor area might do.
lines: 2
answer: Amygdala: fear. Hypothalamus: the bodily reaction, such as a racing heart. Motor area: the order to the legs to step back.
```

**In one breath:** Deep inside, feeling and memory share a house.

## The narrow bridge in the middle

The **midbrain** lies between the **thalamus and hypothalamus** in front and the **pons** behind.

- a canal, the **cerebral aqueduct**, passes through it,
- its back (dorsal) part is mainly **four round swellings**, the **[[corpora quadrigemina|corpora-quadrigemina]]**.

It **receives and integrates** visual, tactile and auditory inputs: seeing, touch and hearing. A door bangs, and your eyes and head have turned before you think about it.

Some neurons here make the transmitter dopamine. When they die, the hands tremble: Parkinson’s disease.

```ng-explain
id: mid-check
prompt: The cerebral aqueduct is only a millimetre or two wide. What may happen in the brain if it is blocked?
lines: 1
answer: Fluid cannot flow on. It collects in the spaces in front of the block and presses on the brain.
```

**In one breath:** One canal, four hills, and quick turns of the head.

## Three parts that keep you upright and alive

The **hindbrain** has three parts:

- **[[Pons|pons]]:** fibre tracts that **interconnect different regions** of the brain. The name means bridge.
- **[[Cerebellum|cerebellum]]:** a very folded surface, which gives **room for many more neurons**. It puts together what the **semicircular canals of the ear** and the hearing system report, and keeps **balance** and exact movement.
- **[[Medulla oblongata|medulla-oblongata]]:** joined to the spinal cord. It has the centres for **respiration**, **cardiovascular reflexes** and **gastric secretions**.

**Puzzle 4:** the man who misses his nose has a damaged cerebellum. The order to move comes from the cerebrum. The cerebellum compares the order with where the hand really is and corrects the path on the way.

The cerebellum is only a tenth of the brain’s weight, but it holds about four fifths of all its neurons.

```ng-compare
id: cer-cbl
title: Cerebrum and cerebellum
cols: Cerebrum | Cerebellum
row: Part of | forebrain | hindbrain
row: Size | largest | second
row: Work | thought, senses, starting a movement | balance, making a movement exact
row: If damaged | loss of speech, feeling or movement | unsteady walk, missed aim
```

```ng-explain
id: hind-check
prompt: Why can a blow to the back of the neck be more dangerous than one to the forehead?
lines: 1
answer: The medulla lies there. It holds the centres for breathing and for heart and blood vessels.
```

**In one breath:** Pons links, cerebellum steadies, medulla breathes.

## The stalk that holds it all

**Midbrain, pons and medulla oblongata** together make up the **[[brain stem|brain-stem]]**. It forms the connections **between the brain and the spinal cord**. Messages up and orders down pass through this stalk, no thicker than your thumb.

```ng-fill
id: job-fill
title: Quick check: which part is at work?
cols: You… | Part
row: keep breathing in your sleep | [[medulla]]
row: stay upright on a moving bus | [[cerebellum]]
row: feel thirsty | [[hypothalamus]]
row: solve a sum | [[cerebrum]]
row: turn your eyes to a flash | [[midbrain]]
```

**In one breath:** Midbrain, pons, medulla: the stalk between brain and cord.

## One catch, the whole road

A cricket ball flies towards you. Follow the message:

```ng-steps
id: catch
title: From the ball to the hand
step: Light falls on the **retina**. Neurons there are excited: Na⁺ rushes in.
step: Impulses run along **afferent** fibres of a cranial nerve to the brain. At each synapse a **neurotransmitter** takes over.
step: The **thalamus** passes the news on to the **sensory area** of the cortex. You see the ball.
step: **Association areas** compare it with every ball you ever saw and judge where it will land.
step: The **motor area** sends the order. The **cerebellum** corrects the path of the hand.
step: Impulses leave through brain stem, spinal cord and **efferent** fibres, jumping from node to node.
step: At the **neuromuscular junction** acetylcholine crosses, and the fingers close.
```

All this takes about a fifth of a second. Most of that time is spent at synapses and in the brain, not in the wires.

```ng-explain
id: catch-check
prompt: In which steps is the message electrical, and at which places is it chemical?
lines: 1
answer: Electrical (ions) along every fibre. Chemical at every chemical synapse and at the neuromuscular junction.
```

**In one breath:** Ions along the fibre, a chemical across the gap, again and again.

## Six puzzles, six answers

```ng-fill
id: six-answers
title: Where was the message, and what stopped or changed it?
cols: Puzzle | Answer
row: 1 the numb tooth | [[Na⁺ channels are blocked, so no impulse starts]]
row: 2 knock, then ache | [[wrapped fibres are fast, bare ones slow]]
row: 3 never back | [[vesicles on one side of the synapse, receptors on the other]]
row: 4 the missed nose | [[the cerebellum does not correct the path]]
row: 5 right arm and words | [[damage in the left cerebral hemisphere]]
row: 6 awake at three | [[the clock in the hypothalamus is still on Delhi time]]
```

The reflex arc, the eye and the ear used to stand in this chapter. They are not in this year’s textbook and not in the CBSE syllabus for it.

```ng-explain
id: six-last
prompt: In six lines, follow one message from a pin in your finger to the word “ouch”. Name the carrier at every step.
lines: 6
answer: Pin: Na⁺ enters the nerve ending. Impulse along an afferent fibre (ions). Synapse in the spinal cord (neurotransmitter). Impulse up through brain stem and thalamus to the sensory area. Association areas and speech area, many synapses. Motor area, efferent fibres, acetylcholine at the muscles of the mouth: “ouch”.
```

**In one breath:** Ask where the message is and what carries it, and the whole neural system falls into order.
