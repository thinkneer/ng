# Practical · Convex mirror and concave lens

A convex mirror and a concave lens spread light out. Alone, they give only a [[virtual image|virtual-image]], and you cannot catch that on a screen or simply mark it with a pin. So you give them a **helper**: a convex lens that makes the light converge first. This page covers Experiments 2 and 4 of Section B in the 2026–27 list.

:::tip You need from earlier
- **No parallax** and the **index correction:** the focal-length practical before this one.
- **Lens formula with signs:** $\frac1v-\frac1u=\frac1f$ (Ch 9).
- **Spherical mirror:** $f=R/2$ (Ch 9).
- **A ray along the normal** is reflected back along its own path (Class 10 Science).
:::

## Why a helper lens?

**Aim 1.** To find the focal length of a [[convex mirror|convex-mirror]] using a convex lens.

**Aim 2.** To find the focal length of a [[concave lens|concave-lens]] using a convex lens.

**Apparatus.** Optical bench with uprights, convex lens (about 15 cm), convex mirror, concave lens, two pins, index needle, metre scale, spirit level.

A real object always sends out spreading rays. A convex mirror or a concave lens spreads them even more, so they never meet. But if the rays are **already converging** when they arrive, the point they were heading for can act as the object. It is called a [[virtual object|virtual-object]], and now a real result is possible.

```ng-fill
id: hl-who-needs-help
title: Alone, or with a helper?
cols: Device | Real image of a pin?
row: Concave mirror | [[yes, if the pin is outside F]]
row: Convex lens | [[yes, if the pin is outside F]]
row: Convex mirror | [[never: use a convex lens]]
row: Concave lens | [[never: use a convex lens]]
```

**In one breath:** Convex mirrors and concave lenses give no real image of a real object; a convex lens first makes the rays converge, and then a pin can do the measuring.

## Convex mirror: send the light back home

Look at one ray. If it strikes the mirror **along the normal**, it returns along its own path, through the lens, to where it started. The normal of a spherical mirror always points at its [[centre of curvature|centre-of-curvature]] C. So when **every** ray returns to the pin, every ray was heading for C.

```ng-figure
id: convex-mirror-bench
title: Convex mirror with a convex lens
svg:
<svg viewBox="0 0 360 264" role="img" aria-label="Convex mirror with a convex lens: above, rays meet the mirror normally and return to the object pin; below, mirror removed, the image pin finds the centre of curvature" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-opacity="0.55" d="M14,66L346,66"/><path class="u" d="M110,24Q128,66 110,108Q92,66 110,24Z"/><path stroke-width="2.6" d="M36,104L36,68"/><path fill="currentColor" stroke="none" d="M36,65L32.5,74L39.5,74Z"/><path class="u" d="M36,66L110,34"/><path class="uf" stroke="none" d="M85.9,44.4L77.4,52L74.6,45.4Z"/><path class="uf" stroke="none" d="M58.6,56.2L67.1,48.6L70,55.2Z"/><path class="u" d="M110,34L213.2,50"/><path class="uf" stroke="none" d="M179.9,44.9L168.7,46.8L169.8,39.7Z"/><path class="uf" stroke="none" d="M143.3,39.2L154.5,37.3L153.4,44.4Z"/><path stroke-dasharray="5 4" d="M213.2,50L316,66"/><path class="u" d="M36,66L110,98"/><path class="uf" stroke="none" d="M85.9,87.6L74.6,86.6L77.4,80Z"/><path class="uf" stroke="none" d="M58.6,75.8L70,76.8L67.1,83.4Z"/><path class="u" d="M110,98L213.2,82"/><path class="uf" stroke="none" d="M179.9,87.1L169.8,92.3L168.7,85.2Z"/><path class="uf" stroke="none" d="M143.3,92.8L153.4,87.6L154.5,94.7Z"/><path stroke-dasharray="5 4" d="M213.2,82L316,66"/><text x="110" y="18" text-anchor="middle" fill="currentColor" stroke="none">convex lens</text><path stroke-opacity="0.55" d="M14,196L346,196"/><path class="u" d="M110,154Q128,196 110,238Q92,196 110,154Z"/><path stroke-width="2.6" d="M36,234L36,198"/><path fill="currentColor" stroke="none" d="M36,195L32.5,204L39.5,204Z"/><path class="u" d="M36,196L110,164L316,196"/><path class="uf" stroke="none" d="M82.2,176L73.7,183.6L70.9,177Z"/><path class="uf" stroke="none" d="M229.2,182.5L218,184.4L219.1,177.3Z"/><path class="u" d="M36,196L110,228L316,196"/><path class="uf" stroke="none" d="M82.2,216L70.9,215L73.7,208.4Z"/><path class="uf" stroke="none" d="M229.2,209.5L219.1,214.7L218,207.6Z"/><text x="110" y="148" text-anchor="middle" fill="currentColor" stroke="none">convex lens</text><path stroke-width="3" d="M224.2,114.8L221.4,109.1L218.9,103.3L216.8,97.3L215.1,91.2L213.7,85L212.8,78.7L212.2,72.3L212,66L212.2,59.7L212.8,53.3L213.7,47L215.1,40.8L216.8,34.7L218.9,28.7L221.4,22.9L224.2,17.2"/><path stroke-opacity="0.6" d="M221,108.3L228,104.3"/><path stroke-opacity="0.6" d="M216,94.7L223,90.7"/><path stroke-opacity="0.6" d="M213,80.5L220,76.5"/><path stroke-opacity="0.6" d="M212,66L219,62"/><path stroke-opacity="0.6" d="M213,51.5L220,47.5"/><path stroke-opacity="0.6" d="M216,37.3L223,33.3"/><path stroke-opacity="0.6" d="M221,23.7L228,19.7"/><circle cx="316" cy="66" r="3.4" fill="#E0B400" stroke="none"/><path stroke="#E0B400" stroke-width="2.6" d="M316,234L316,198"/><path fill="#E0B400" stroke="none" d="M316,195L312.5,204L319.5,204Z"/><text x="316" y="54" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="204" y="80" text-anchor="end" fill="currentColor" stroke="none">P</text><text x="226" y="14" text-anchor="middle" fill="currentColor" stroke="none">convex mirror</text><path d="M212,104L316,104"/><path d="M212,100L212,108"/><path d="M316,100L316,108"/><text x="264" y="120" text-anchor="middle" fill="currentColor" stroke="none">PC = R = 2f</text><text x="316" y="250" text-anchor="middle" fill="currentColor" stroke="none">image pin</text><text x="36" y="122" text-anchor="middle" fill="currentColor" stroke="none">O</text><text x="36" y="250" text-anchor="middle" fill="currentColor" stroke="none">O</text><path stroke-dasharray="5 4" stroke-opacity="0.5" d="M212,140L212,232"/><text x="212" y="246" text-anchor="middle" fill="currentColor" stroke="none">P was here</text></svg>
caption: Above: the rays hit the mirror normally, and the image falls back on the object pin. Below: the mirror is taken away, and the image pin finds C.
part: 62, 84 | Object pin O | Its image comes back to the same place, inverted.
part: 246, 34 | Convex mirror | Moved until object and image coincide.
part: 336, 82 | Centre C | The point the rays were heading for.
part: 336, 214 | Image pin | Placed at C after the mirror is removed.
```

```ng-draw
id: draw-convex-mirror
title: Draw both stages
svg: ref: notes#convex-mirror-bench
time: 6
```

Now remove the mirror and touch nothing else. The rays run on and really meet at C. An image pin finds that point. The distance from the mirror's place P to the image pin is the radius $R$.

:::formula Focal length of the convex mirror
$$f=\frac R2=\frac{PC}{2}$$

$PC$ = (image pin reading) − (mirror reading), after the index correction. $f$ is positive.
:::

```ng-derive
id: derive-convex-mirror
title: Why is PC the radius?
prompt: A convex lens and a convex mirror form an image that coincides with the object pin. Explain why the distance from the mirror to the image formed by the lens alone is the radius of curvature, and write $f$.
time: 5
check: Object and image coincide, so every ray retraces its path | 1
check: A ray retraces its path only if it strikes the mirror normally | 1
check: Normals of a spherical mirror meet at its centre of curvature, so the lens alone would form its image at C | 1
check: $PC=R$, so $f=\dfrac{R}{2}$ | 1
```

```ng-steps
id: hl-mirror-procedure
title: Convex mirror, step by step
step: Set the object pin, lens and mirror on the bench, all at **one height**. Put the pin a little **beyond the focus** of the lens.
step: Look from behind the object pin. Move the **mirror** until the inverted image comes back to the pin with **no parallax**.
step: Read the object pin, lens and **mirror**.
step: Take away the mirror only. Put the **image pin** in its upright.
step: Look from the image side. Move the image pin until it has no parallax with the image formed by the **lens alone**. Read it.
step: Change the distance between object pin and lens and repeat, **five times**.
```

```ng-explain
id: hl-dont-touch
prompt: After removing the mirror, why must you not move the lens or the object pin?
lines: 3
answer: The point C was fixed by the rays leaving the lens. If the lens or the object pin moves, the lens forms its image somewhere else, and the image pin no longer marks the centre of curvature of the mirror.
```

**In one breath:** Image back on the object pin means every ray hits the mirror normally, aiming at C; take the mirror away, find C with a pin, and f is half of PC.

## Convex mirror: readings and result

The numbers are **sample readings**, made up to show the working. Use your own in the record.

**Sample readings** (cm; object pin at 10.0, lens moved from 32.0 to 36.0 in steps of 1.0; index correction 0)

| Mirror | Image pin | R |
|---|---|---|
| 55.0 | 79.2 | 24.2 |
| 52.3 | 76.0 | 23.7 |
| 50.0 | 74.1 | 24.1 |
| 48.5 | 72.4 | 23.9 |
| 47.3 | 71.5 | 24.2 |

:::skeleton Worked calculation (sample readings)
**Row 1:** $R=79.2-55.0=24.2$ cm

**Mean of five rows:** $R=24.0$ cm

$$\begin{aligned}f&=\frac R2\\&=\boxed{+12.0\ \text{cm}}\end{aligned}$$
:::

**Result.** The focal length of the convex mirror is 12.0 cm *(sample readings)*. Notice that the lens moved each time, yet $R$ stayed the same: it belongs to the mirror alone.

```ng-numerical
id: hl-mirror-f
title: One row for the convex mirror
question: The mirror upright is at {{m:1}} cm and the image pin at {{p:1}} cm. The index correction is {{e:1}} cm. Find the focal length of the mirror.
var: m | 46 | 56 | 0.5
var: p | 70 | 82 | 0.5
var: e | -0.4 | 0.4 | 0.2
answer: (p-m+e)/2
unit: cm
dp: 2
tol: 1
step: $R=({{p:1}}-{{m:1}})+({{e:1}})={{p-m+e:1}}$ cm
step: $f=\dfrac R2=$ **{{(p-m+e)/2:2}} cm**
```

:::tip The lens must reach past C
The lens must form its image farther than $R$ beyond itself, or there is no room for the mirror between them. If you find no position for the mirror, bring the object pin **nearer to the focus** of the lens: its image then moves away.
:::

**In one breath:** R is image pin minus mirror, corrected; the mean R halved is f, and it does not depend on the lens.

## Concave lens: push the image further

First let the convex lens $L_1$ make its real image at $I_1$. Mark it with the image pin. Now slide the concave lens $L_2$ in, just before $I_1$. It weakens the convergence, so the rays meet later, at $I_2$.

```ng-figure
id: concave-lens-bench
title: Concave lens with a convex lens
svg:
<svg viewBox="0 0 360 206" role="img" aria-label="Concave lens placed before the image of a convex lens: the image moves from I1 to I2" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-opacity="0.55" d="M10,84L350,84"/><path class="u" d="M100,36Q118,84 100,132Q82,84 100,36Z"/><path class="u" d="M188,48L204,48Q192,84 204,120L188,120Q200,84 188,48Z"/><path stroke-width="2.6" d="M26,120L26,86"/><path fill="currentColor" stroke="none" d="M26,83L22.5,92L29.5,92Z"/><path class="u" d="M26,84L100,48"/><path class="uf" stroke="none" d="M72.1,61.6L63.9,69.5L60.8,63.1Z"/><path class="u" d="M100,48L196,71.7"/><path class="uf" stroke="none" d="M158.6,62.5L147.3,63.4L149,56.4Z"/><path class="u" d="M196,71.7L300,84"/><path class="uf" stroke="none" d="M259.2,79.2L248,81.5L248.8,74.3Z"/><path stroke-dasharray="5 4" d="M196,71.7L246,84"/><path class="u" d="M26,84L100,120"/><path class="uf" stroke="none" d="M72.1,106.4L60.8,104.9L63.9,98.5Z"/><path class="u" d="M100,120L196,96.3"/><path class="uf" stroke="none" d="M158.6,105.5L149,111.6L147.3,104.6Z"/><path class="u" d="M196,96.3L300,84"/><path class="uf" stroke="none" d="M259.2,88.8L248.8,93.7L248,86.5Z"/><path stroke-dasharray="5 4" d="M196,96.3L246,84"/><circle cx="246" cy="84" r="3.4" fill="currentColor" stroke="none"/><path stroke="#E0B400" stroke-width="2.6" d="M300,120L300,87"/><path fill="#E0B400" stroke="none" d="M300,84L296.5,93L303.5,93Z"/><text x="100" y="28" text-anchor="middle" fill="currentColor" stroke="none">convex L₁</text><text x="196" y="38" text-anchor="middle" fill="currentColor" stroke="none">concave L₂</text><text x="246" y="72" text-anchor="middle" fill="currentColor" stroke="none">I₁</text><text x="306" y="72" text-anchor="middle" fill="currentColor" stroke="none">I₂</text><text x="26" y="136" text-anchor="start" fill="currentColor" stroke="none">object pin</text><text x="300" y="136" text-anchor="middle" fill="currentColor" stroke="none">image pin</text><path d="M196,166L246,166"/><path d="M196,190L300,190"/><path d="M196,162L196,170"/><path d="M246,162L246,170"/><path d="M196,186L196,194"/><path d="M300,186L300,194"/><text x="221" y="160" text-anchor="middle" fill="currentColor" stroke="none">u</text><text x="262" y="184" text-anchor="middle" fill="currentColor" stroke="none">v</text></svg>
caption: I₁ is a virtual object for the concave lens; the real image moves out to I₂. Both u and v are measured from L₂.
part: 220, 108 | Concave lens L₂ | Placed between L₁ and I₁, close to I₁.
part: 262, 106 | I₁, first image | Formed by L₁ alone; the virtual object for L₂.
part: 322, 100 | I₂, final image | Real; found with the image pin.
part: 124, 148 | Convex lens L₁ | Not moved once I₁ has been read.
```

```ng-draw
id: draw-concave-lens
title: Draw the concave-lens set-up
svg: ref: notes#concave-lens-bench
time: 5
```

Both $I_1$ and $I_2$ lie on the side where the light is going, so both $u=L_2I_1$ and $v=L_2I_2$ are **positive**.

:::formula Focal length of the concave lens
$$f=\frac{uv}{u-v}$$

$u=L_2I_1$, $v=L_2I_2$, both positive. Since $v>u$, $f$ comes out **negative**, as it must.
:::

A real $I_2$ needs $u$ **smaller than** the focal length of the concave lens. At $u=|f|$ the rays leave parallel and there is nothing to find.

```ng-graph
id: hl-concave-graph
title: How far does the image run?
x: u (cm) | 1 | 24
y: v (cm) | 0 | 100
curve: image distance v | min(200, x*f/max(0.05, f-x))
slider: f | size of $f$ (cm) | 15 | 30 | 1 | 20
preset: f = 20 cm | f=20
preset: Weaker lens | f=30
note: As $u$ comes near the focal length, $v$ runs off the end of the bench. Keep $L_2$ close to $I_1$, at about half the focal length.
```

```ng-steps
id: hl-lens-procedure
title: Concave lens, step by step
step: Put the object pin beyond the focus of the **convex lens** and find its image $I_1$ with the image pin. Read $I_1$.
step: Do not move the object pin or $L_1$ again.
step: Put the **concave lens** between $L_1$ and $I_1$, near $I_1$, at the same height. Read $L_2$.
step: The image has moved away. Find it at $I_2$ by **removing parallax** again. Read $I_2$.
step: Repeat for **five** positions. Work out $u=L_2I_1$ and $v=L_2I_2$ and correct them.
```

```ng-video
id: video-concave-lens
title: Concave Lens Focal Length - MeitY OLabs
youtube: https://www.youtube.com/watch?v=KFSLFvo8ytg
channel: amritacreate
note: Watch which upright moves in each stage. Then write the two distances you would measure from the concave lens.
```

```ng-explain
id: hl-virtual-object
prompt: The examiner points at I₁ and asks: "There is no image there now. Why do you still measure u to that point?" Answer in three lines.
lines: 3
answer: The rays that reach the concave lens are converging towards I₁. They never get there, but the lens treats the point they are heading for as its object. It is a virtual object, so u is measured from the lens to I₁ and is positive.
```

**In one breath:** The convex lens makes I₁, the concave lens pushes it out to I₂; measure both from the concave lens, both positive, and f = uv/(u − v) comes out negative.

## Concave lens: readings and result

**Sample readings** (corrected, measured from L₂)

| u (cm) | v (cm) | f (cm) |
|---|---|---|
| 9.0 | 16.5 | −19.8 |
| 10.0 | 19.8 | −20.2 |
| 11.0 | 24.6 | −19.9 |
| 12.0 | 29.7 | −20.1 |
| 13.0 | 37.4 | −19.9 |

:::skeleton Worked calculation (sample readings, row 2)
**Given:** $u=+10.0$ cm, $v=+19.8$ cm

$$\begin{aligned}f&=\frac{uv}{u-v}\\&=\frac{10.0\times19.8}{10.0-19.8}\\&=-20.2\ \text{cm}\end{aligned}$$

**Mean of five rows:** $\boxed{f=-20.0\ \text{cm}}$
:::

**Result.** The focal length of the concave lens is −20.0 cm *(sample readings)*, a power of −5.0 dioptres.

```ng-numerical
id: hl-lens-f
title: One row for the concave lens
question: The concave lens is {{u}} cm in front of I₁, and the final image is {{v}} cm from the lens. Find the focal length, with its sign.
var: u | 8 | 14 | 1
var: v | 18 | 36 | 2
answer: u*v/(u-v)
unit: cm
dp: 1
tol: 1
step: $u=+{{u}}$ cm, $v=+{{v}}$ cm
step: $f=\dfrac{ {{u}}\times{{v}} }{ {{u}}-{{v}} }=$ **{{u*v/(u-v):1}} cm**
```

<aside class="side-note"><b>Side note:</b> A lens for short sight is a concave lens. An optician can find its power without a bench: hold known convex lenses against it until a distant object no longer seems to shift when the pair is moved. The two powers then add up to zero, so −5 D is matched by +5 D.</aside>

**In one breath:** Every row gives a negative f near the same value; the mean is the result, and 100/f in centimetres is the power in dioptres.

## Precautions and errors

1. All tips, optical centres and the pole at **one height**.
2. Do not move the object pin or the convex lens between the two stages.
3. Use a **thin, well-lit** object pin: the image at $I_2$ is large and a little blurred.
4. Keep the concave lens close to $I_1$, or the image leaves the bench.
5. Use a front-coated mirror if you can: a back-coated one shows extra images.
6. Apply the index correction to $R$, $u$ and $v$.

**Sources of error.** Parallax not fully removed because the image is large and faint; lens and mirror not exactly upright; thick lenses.

:::tip Faint second image
The curved surface of the concave lens also reflects a little light and may show a small, weak image. Follow the **bright** one.
:::

```ng-fill
id: hl-fault-finder
title: Find the fault
cols: What you see | Likely reason
row: No image on the object pin | [[the heights differ, or the mirror is too far]]
row: Image pin finds nothing beyond L₂ | [[L₂ is too far from I₁]]
row: f of the concave lens is positive | [[u and v are mixed up]]
row: R changes from row to row | [[parallax not removed carefully]]
```

```ng-mnemonic
id: hl-normal-home
title: What does "image on the object" mean?
trick: **Normal rays go home**
meaning: A ray that hits a mirror along the **normal** returns to where it started, and all normals meet at C.
prompt: Object and image coincide in the convex mirror experiment. How do the rays strike the mirror?
```

```ng-mnemonic
id: hl-divergers-need
title: Which two need a helper?
trick: **Divergers Depend**
meaning: The two **diverging** devices, convex mirror and concave lens, **depend** on a convex lens.
prompt: Which two optical devices need a convex lens to have their focal length measured, and why?
```

**In one breath:** One height, stage one left untouched, a bright thin pin, the concave lens near I₁, index corrections applied.
