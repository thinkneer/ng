# Practical · Focal length: concave mirror and convex lens

A concave mirror and a convex lens both make a [[real image|real-image]]: light truly meets there, so you can put a pin at the very spot. That is the whole trick of the [[optical bench|optical-bench]]. This page covers Experiments 1 and 3 of Section B in the 2026–27 list: the values of $v$ for different $u$ with a [[concave mirror|concave-mirror]], and the [[focal length|focal-length]] of a [[convex lens|convex-lens]] from graphs.

:::tip You need from earlier
- **Mirror formula:** $\frac1v+\frac1u=\frac1f$, and **lens formula:** $\frac1v-\frac1u=\frac1f$ (Ch 9).
- **Sign convention:** distances against the incoming light are negative (Ch 9).
- **Real and inverted image** when the object is outside F (Class 10 Science).
- **Straight-line graphs:** intercepts and slope (Class 11 Maths).
:::

## First, the rough focal length

**Aim 1.** To find the value of $v$ for different values of $u$ in the case of a concave mirror, and to find its focal length.

**Aim 2.** To find the focal length of a convex lens by plotting graphs between $u$ and $v$, or between $1/u$ and $1/v$.

**Apparatus.** Optical bench with three uprights, concave mirror and convex lens (each of focal length below 20 cm), two sharp pins, index needle, metre scale, spirit level.

Before you touch the bench, stand away from a window and catch the image of a distant tree or building on a wall or a sheet of paper. Its rays arrive almost parallel, so the image forms at the focus. The distance from the mirror (or lens) to the paper is the **rough focal length**. It tells you where to put the pins.

:::tip Never the Sun
Do not use the Sun, and never look at its image. The mirror or lens gathers the heat and light into one point, and that point can burn paper and the eye.
:::

```ng-fill
id: ml-rough
title: Where will the image be? (f = 15 cm, concave mirror)
cols: Object pin at | Image
row: a distant tree | [[at 15 cm: the rough f]]
row: 30 cm (at C) | [[at 30 cm, same size]]
row: between 15 and 30 cm | [[beyond 30 cm, larger]]
row: 10 cm (inside F) | [[virtual: no pin can find it]]
```

**In one breath:** The image of a distant object falls at the focus, so its distance from the mirror or lens is the rough f; work with the object pin between f and 2f.

## No parallax: how a pin finds an image

You cannot measure to an image by looking at it once. Two things that line up may still be at different distances. So you move your head.

Hold up two fingers, one behind the other, and shift your eye to the right. The **farther** finger seems to move right with you; the nearer one slides left. This shift is [[parallax]]. It disappears only when the two are at the same distance.

```ng-figure
id: parallax-test
title: Three views of a pin and an image
svg:
<svg viewBox="0 0 360 262" role="img" aria-label="Three rows of views: only when pin tip and image tip stay together in every eye position is the parallax removed" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-opacity="0.45" d="M28,28h84v56h-84Z"/><path stroke-width="2.6" d="M70,84L70,59"/><path fill="currentColor" stroke="none" d="M70,56L66.5,65L73.5,65Z"/><path stroke="#E0B400" stroke-width="2.6" d="M53,28L53,53"/><path fill="#E0B400" stroke="none" d="M53,56L49.5,47L56.5,47Z"/><path stroke-opacity="0.45" d="M138,28h84v56h-84Z"/><path stroke-width="2.6" d="M180,84L180,59"/><path fill="currentColor" stroke="none" d="M180,56L176.5,65L183.5,65Z"/><path stroke="#E0B400" stroke-width="2.6" d="M180,28L180,53"/><path fill="#E0B400" stroke="none" d="M180,56L176.5,47L183.5,47Z"/><path stroke-opacity="0.45" d="M248,28h84v56h-84Z"/><path stroke-width="2.6" d="M290,84L290,59"/><path fill="currentColor" stroke="none" d="M290,56L286.5,65L293.5,65Z"/><path stroke="#E0B400" stroke-width="2.6" d="M307,28L307,53"/><path fill="#E0B400" stroke="none" d="M307,56L303.5,47L310.5,47Z"/><text x="180" y="99" text-anchor="middle" fill="currentColor" stroke="none">image farther than the pin</text><path stroke-opacity="0.45" d="M28,106h84v56h-84Z"/><path stroke-width="2.6" d="M70,162L70,137"/><path fill="currentColor" stroke="none" d="M70,134L66.5,143L73.5,143Z"/><path stroke="#E0B400" stroke-width="2.6" d="M87,106L87,131"/><path fill="#E0B400" stroke="none" d="M87,134L83.5,125L90.5,125Z"/><path stroke-opacity="0.45" d="M138,106h84v56h-84Z"/><path stroke-width="2.6" d="M180,162L180,137"/><path fill="currentColor" stroke="none" d="M180,134L176.5,143L183.5,143Z"/><path stroke="#E0B400" stroke-width="2.6" d="M180,106L180,131"/><path fill="#E0B400" stroke="none" d="M180,134L176.5,125L183.5,125Z"/><path stroke-opacity="0.45" d="M248,106h84v56h-84Z"/><path stroke-width="2.6" d="M290,162L290,137"/><path fill="currentColor" stroke="none" d="M290,134L286.5,143L293.5,143Z"/><path stroke="#E0B400" stroke-width="2.6" d="M273,106L273,131"/><path fill="#E0B400" stroke="none" d="M273,134L269.5,125L276.5,125Z"/><text x="180" y="177" text-anchor="middle" fill="currentColor" stroke="none">image nearer than the pin</text><path stroke-opacity="0.45" d="M28,184h84v56h-84Z"/><path stroke-width="2.6" d="M70,240L70,215"/><path fill="currentColor" stroke="none" d="M70,212L66.5,221L73.5,221Z"/><path stroke="#E0B400" stroke-width="2.6" d="M70,184L70,209"/><path fill="#E0B400" stroke="none" d="M70,212L66.5,203L73.5,203Z"/><path stroke-opacity="0.45" d="M138,184h84v56h-84Z"/><path stroke-width="2.6" d="M180,240L180,215"/><path fill="currentColor" stroke="none" d="M180,212L176.5,221L183.5,221Z"/><path stroke="#E0B400" stroke-width="2.6" d="M180,184L180,209"/><path fill="#E0B400" stroke="none" d="M180,212L176.5,203L183.5,203Z"/><path stroke-opacity="0.45" d="M248,184h84v56h-84Z"/><path stroke-width="2.6" d="M290,240L290,215"/><path fill="currentColor" stroke="none" d="M290,212L286.5,221L293.5,221Z"/><path stroke="#E0B400" stroke-width="2.6" d="M290,184L290,209"/><path fill="#E0B400" stroke="none" d="M290,212L286.5,203L293.5,203Z"/><text x="180" y="255" text-anchor="middle" fill="currentColor" stroke="none">same place: no parallax</text><text x="70" y="18" text-anchor="middle" fill="currentColor" stroke="none">eye to the left</text><text x="180" y="18" text-anchor="middle" fill="currentColor" stroke="none">eye straight</text><text x="290" y="18" text-anchor="middle" fill="currentColor" stroke="none">eye to the right</text></svg>
caption: Black: the image pin. Gold: the inverted image. Only in the last row do the two tips stay together wherever the eye goes.
part: 125, 62 | Image is farther | It moves the same way as your eye: move the pin away from you.
part: 125, 140 | Image is nearer | It moves against your eye: bring the pin towards you.
part: 125, 218 | Same place | Tips stay together: the pin is at the image. Read the scale.
```

Keep the eye at least 25 cm behind the pin; closer than that, neither tip looks sharp.

```ng-explain
id: ml-parallax-words
prompt: The image and the pin line up when you look straight. You move your head to the left and the image shifts to the left of the pin. Which is farther from you, and what do you do?
lines: 3
answer: The image moved the same way as the eye, so the image is farther than the pin. I move the pin away from me, a little at a time, until the two tips stay together when I move my head from side to side.
```

```ng-mnemonic
id: ml-farther-follows
title: Which one is farther?
trick: **Farther Follows**
meaning: The one that moves the **same way as your eye** is the farther one.
prompt: You move your head and the image moves the same way. Is the image nearer or farther than the pin?
```

**In one breath:** Move the eye from side to side: the farther tip follows the eye; when the two tips stay together there is no parallax, and the pin stands exactly at the image.

## The concave mirror on the bench

```ng-figure
id: mirror-rays
title: Concave mirror, object between F and C
svg:
<svg viewBox="0 0 360 196" role="img" aria-label="Concave mirror: object pin between F and C, real inverted image pin beyond C" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-opacity="0.6" d="M14,92L320,92"/><path stroke-width="2.6" d="M300.6,26.6L305.1,34.1L309,41.8L312.3,49.7L315.1,57.9L317.2,66.3L318.8,74.8L319.7,83.4L320,92L319.7,100.6L318.8,109.2L317.2,117.7L315.1,126.1L312.3,134.3L309,142.2L305.1,149.9L300.6,157.4"/><path stroke-opacity="0.6" d="M303.9,32L310.9,27"/><path stroke-opacity="0.6" d="M312.8,51L319.8,46"/><path stroke-opacity="0.6" d="M318.2,71.2L325.2,66.2"/><path stroke-opacity="0.6" d="M320,92L327,87"/><path stroke-opacity="0.6" d="M318.2,112.8L325.2,107.8"/><path stroke-opacity="0.6" d="M312.8,133L319.8,128"/><path stroke-opacity="0.6" d="M303.9,152L310.9,147"/><path stroke-width="2.6" d="M236,92L236,71"/><path fill="currentColor" stroke="none" d="M236,68L232.5,77L239.5,77Z"/><path stroke="#E0B400" stroke-width="2.6" d="M110,92L110,149"/><path fill="#E0B400" stroke="none" d="M110,152L106.5,143L113.5,143Z"/><path class="u" d="M236,68L317.6,68L110,152"/><path class="uf" stroke="none" d="M286.9,68L276.1,71.6L276.1,64.4Z"/><path class="uf" stroke="none" d="M197.9,116.5L206.5,109.1L209.2,115.7Z"/><path class="u" d="M236,68L320,92L110,152"/><path class="uf" stroke="none" d="M283.8,81.6L272.4,82.1L274.4,75.2Z"/><path class="uf" stroke="none" d="M209.2,123.6L218.6,117.2L220.6,124.1Z"/><circle cx="200" cy="92" r="2.8" fill="currentColor" stroke="none"/><circle cx="260" cy="92" r="2.8" fill="currentColor" stroke="none"/><text x="200" y="108" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="250" y="88" text-anchor="middle" fill="currentColor" stroke="none">F</text><text x="338" y="96" text-anchor="middle" fill="currentColor" stroke="none">P</text><text x="236" y="54" text-anchor="middle" fill="currentColor" stroke="none">object pin</text><text x="96" y="120" text-anchor="end" fill="currentColor" stroke="none">image pin</text><path d="M110,186L320,186"/><path d="M110,182L110,190"/><path d="M320,182L320,190"/><text x="170" y="181" text-anchor="middle" fill="currentColor" stroke="none">v</text><path d="M236,168L320,168"/><path d="M236,164L236,172"/><path d="M320,164L320,172"/><text x="278" y="163" text-anchor="middle" fill="currentColor" stroke="none">u</text></svg>
caption: The object pin stands between F and C; the image pin finds the real, inverted, larger image beyond C.
part: 214, 72 | Object pin | Between F and C, at distance u from the pole.
part: 94, 140 | Image pin | Moved until there is no parallax; distance v.
part: 274, 104 | Focus F | Halfway between the pole and C.
part: 344, 70 | Pole P | All distances are measured from here.
```

```ng-draw
id: draw-mirror-rays
title: Draw the ray diagram for your record
svg: ref: notes#mirror-rays
time: 4
```

By the [[sign convention|sign-convention]] both $u$ and $v$ are negative here, and so is $f$. If you use only the sizes of the three distances, the mirror formula becomes

:::formula Focal length from u and v
$$f=\frac{uv}{u+v}$$

Use the **sizes** of $u$ and $v$. It holds for a concave mirror and for a convex lens when the image is real. Then add the sign: mirror $f$ negative, convex lens $f$ positive.
:::

```ng-steps
id: ml-mirror-procedure
title: The mirror experiment, step by step
step: Make the bench **horizontal** with the spirit level. Clamp the mirror near one end.
step: Bring the tips of both pins to the height of the **pole** of the mirror. Fix a bit of paper on one pin, so that you never mix them up.
step: Put the object pin **between f and 2f**. Look from behind it: an inverted image must be seen.
step: Put the image pin **beyond 2f** and move it until there is **no parallax** between its tip and the tip of the image.
step: Read the three uprights: mirror, object pin, image pin.
step: Move the object pin by 2 cm and repeat, for **at least five** positions.
step: Find the **index correction** for each pin and correct u and v.
```

```ng-video
id: video-concave-mirror
title: Concave Mirror Focal Length by u-v Method - MeitY OLabs
youtube: https://www.youtube.com/watch?v=j8N1Z6338UQ
channel: amritacreate
note: Watch how the eye moves from side to side before each reading. Then draw the ray diagram from memory and mark u and v.
```

```ng-numerical
id: ml-predict-v
title: Where should the image pin go?
question: A concave mirror has a rough focal length of {{f}} cm. The object pin is {{u}} cm from the pole. About how far from the pole should you look for the image?
var: f | 10 | 16 | 1
var: u | 20 | 30 | 1
answer: u*f/(u-f)
unit: cm
dp: 1
tol: 2
step: Sizes only: $\dfrac1v=\dfrac1f-\dfrac1u$, so $v=\dfrac{uf}{u-f}$
step: $v=\dfrac{ {{u}}\times{{f}} }{ {{u-f}} }=$ **{{u*f/(u-f):1}} cm**
```

**In one breath:** Object pin between F and C, image pin beyond C, no parallax, read three uprights, five times; f = uv/(u + v) with the sizes of u and v.

## Index correction

The scale tells you where the **uprights** stand. The formula needs the distance from the **tip of the pin** to the **pole**. The two are not the same, because the mirror does not sit exactly above the mark of its upright.

```ng-figure
id: optical-bench
title: What the scale reads and what you need
svg:
<svg viewBox="0 0 360 200" role="img" aria-label="Optical bench with image pin, object pin and concave mirror on uprights" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-dasharray="5 4" stroke-opacity="0.7" d="M18,68L296,68"/><path d="M12,160H348V174H12Z"/><path stroke-opacity="0.6" d="M18,160L18,171"/><path stroke-opacity="0.6" d="M28,160L28,167"/><path stroke-opacity="0.6" d="M38,160L38,167"/><path stroke-opacity="0.6" d="M48,160L48,167"/><path stroke-opacity="0.6" d="M58,160L58,167"/><path stroke-opacity="0.6" d="M68,160L68,171"/><path stroke-opacity="0.6" d="M78,160L78,167"/><path stroke-opacity="0.6" d="M88,160L88,167"/><path stroke-opacity="0.6" d="M98,160L98,167"/><path stroke-opacity="0.6" d="M108,160L108,167"/><path stroke-opacity="0.6" d="M118,160L118,171"/><path stroke-opacity="0.6" d="M128,160L128,167"/><path stroke-opacity="0.6" d="M138,160L138,167"/><path stroke-opacity="0.6" d="M148,160L148,167"/><path stroke-opacity="0.6" d="M158,160L158,167"/><path stroke-opacity="0.6" d="M168,160L168,171"/><path stroke-opacity="0.6" d="M178,160L178,167"/><path stroke-opacity="0.6" d="M188,160L188,167"/><path stroke-opacity="0.6" d="M198,160L198,167"/><path stroke-opacity="0.6" d="M208,160L208,167"/><path stroke-opacity="0.6" d="M218,160L218,171"/><path stroke-opacity="0.6" d="M228,160L228,167"/><path stroke-opacity="0.6" d="M238,160L238,167"/><path stroke-opacity="0.6" d="M248,160L248,167"/><path stroke-opacity="0.6" d="M258,160L258,167"/><path stroke-opacity="0.6" d="M268,160L268,171"/><path stroke-opacity="0.6" d="M278,160L278,167"/><path stroke-opacity="0.6" d="M288,160L288,167"/><path stroke-opacity="0.6" d="M298,160L298,167"/><path stroke-opacity="0.6" d="M308,160L308,167"/><path stroke-opacity="0.6" d="M318,160L318,171"/><path stroke-opacity="0.6" d="M328,160L328,167"/><path stroke-opacity="0.6" d="M338,160L338,167"/><path stroke-opacity="0.6" d="M348,160L348,167"/><path d="M46,160V150H74V160"/><circle cx="60" cy="155" r="2" fill="currentColor" stroke="none"/><path d="M146,160V150H174V160"/><circle cx="160" cy="155" r="2" fill="currentColor" stroke="none"/><path d="M298,160V150H326V160"/><circle cx="312" cy="155" r="2" fill="currentColor" stroke="none"/><path stroke-width="2.6" d="M60,150L60,76"/><path fill="currentColor" stroke="none" d="M60,68L56,78H64Z"/><path stroke-width="2.6" d="M160,150L160,76"/><path fill="currentColor" stroke="none" d="M160,68L156,78H164Z"/><path d="M312,150L312,112"/><path stroke-width="3" d="M289.7,26.7L292.1,31.5L294.2,36.5L295.9,41.5L297.4,46.7L298.5,52L299.3,57.3L299.8,62.6L300,68L299.8,73.4L299.3,78.7L298.5,84L297.4,89.3L295.9,94.5L294.2,99.5L292.1,104.5L289.7,109.3"/><path stroke-opacity="0.6" d="M300,68L312,68"/><path stroke-opacity="0.6" d="M312,112L312,68"/><path stroke="#E0B400" stroke-width="3" d="M160,58H300"/><text x="230" y="49" text-anchor="middle" fill="currentColor" stroke="none">index needle, length l</text><text x="60" y="54" text-anchor="middle" fill="currentColor" stroke="none">image pin</text><text x="150" y="26" text-anchor="middle" fill="currentColor" stroke="none">object pin</text><path stroke-dasharray="5 4" stroke-opacity="0.6" d="M152,31L159,60"/><text x="330" y="60" text-anchor="middle" fill="currentColor" stroke="none">mirror</text><path d="M160,132L312,132"/><path d="M160,128L160,136"/><path d="M312,128L312,136"/><text x="236" y="127" text-anchor="middle" fill="currentColor" stroke="none">l′ on the scale</text><text x="60" y="192" text-anchor="middle" fill="currentColor" stroke="none">c</text><text x="160" y="192" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="312" y="192" text-anchor="middle" fill="currentColor" stroke="none">a</text></svg>
caption: The gold needle gives the true distance l between pin tip and pole; the scale gives l′ between the uprights.
part: 230, 78 | Index needle | A knitting needle of known length l, touching the tip and the pole.
part: 236, 150 | Scale reading l′ | Difference of the two upright readings, a − b.
part: 80, 100 | Image pin | Same height as the pole.
part: 328, 100 | Mirror upright | The pole is not exactly above its mark.
```

Hold a thin needle of known length $l$ between the pin tip and the pole. Read the uprights: the scale says $l'$. Then

$$e=l-l'$$

Add $e$, **with its sign**, to every distance measured with that pin. For a lens, touch the needle to the lens surface and add half the lens thickness to $l$, because $u$ and $v$ start from the optical centre.

```ng-numerical
id: ml-index
title: Correct one reading
question: An index needle 15.0 cm long fits exactly between the pin and the pole while the uprights are {{p:1}} cm apart on the scale. Later the same uprights are {{o:1}} cm apart. Find the corrected distance.
var: p | 14.4 | 15.6 | 0.2
var: o | 20 | 36 | 0.5
answer: o+15-p
unit: cm
dp: 1
tol: 0.3
step: $e=l-l'=15.0-{{p:1}}={{15-p:1}}$ cm
step: Corrected distance $={{o:1}}+({{15-p:1}})=$ **{{o+15-p:1}} cm**
```

**In one breath:** Index correction = true needle length − scale reading; add it, sign included, to every distance taken with that pin.

## Mirror: readings and result

Rule this table on paper first. The numbers are **sample readings**, made up to show the working. Never copy them into your record.

**Sample readings, concave mirror** (after index correction)

| u (cm) | v (cm) | f (cm) |
|---|---|---|
| 20.0 | 60.4 | 15.02 |
| 22.0 | 46.8 | 14.97 |
| 24.0 | 40.2 | 15.03 |
| 26.0 | 35.7 | 15.04 |
| 28.0 | 32.0 | 14.93 |

:::skeleton Worked calculation (sample readings, row 3)
**Sizes:** $u=24.0$ cm, $v=40.2$ cm

$$\begin{aligned}f&=\frac{uv}{u+v}\\&=\frac{24.0\times40.2}{64.2}\\&=15.0\ \text{cm}\end{aligned}$$

**Mean of the five rows:** 15.0 cm

**With sign:** $\boxed{f=-15.0\ \text{cm}}$
:::

**Result.** As $u$ grows from 20 cm to 28 cm, $v$ falls from 60.4 cm to 32.0 cm. The focal length of the concave mirror is 15.0 cm *(sample readings)*.

:::tip Mean of f, not f of the means
Work out $f$ for each row and then take the mean. Putting the mean $u$ and the mean $v$ into the formula gives a wrong value, because the relation is not a straight line.
:::

```ng-numerical
id: ml-f-row
title: One row of the table
question: With a concave mirror the object pin is {{u}} cm and the image pin {{v}} cm from the pole. Find the size of the focal length.
var: u | 18 | 28 | 1
var: v | 32 | 60 | 1
answer: u*v/(u+v)
unit: cm
dp: 1
tol: 1
step: $f=\dfrac{uv}{u+v}=\dfrac{ {{u}}\times{{v}} }{ {{u+v}} }$
step: $f=$ **{{u*v/(u+v):1}} cm** (write $-$ for a concave mirror)
```

**In one breath:** One f from every row, then the mean; a larger u gives a smaller v, and a concave mirror's f is written with a minus sign.

## Convex lens: let the graph find f

The lens stands in the middle of the bench now, the object pin on one side, the image pin on the other. The steps are the same, and you look from the image side.

```ng-figure
id: convex-lens-rays
title: Convex lens, object between F and 2F
svg:
<svg viewBox="0 0 360 190" role="img" aria-label="Convex lens: object pin between F and 2F, real inverted image pin beyond 2F on the other side" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-opacity="0.6" d="M14,84L346,84"/><path class="u" d="M160,22Q178,84 160,146Q142,84 160,22Z"/><path stroke-width="2.6" d="M80,84L80,61"/><path fill="currentColor" stroke="none" d="M80,58L76.5,67L83.5,67Z"/><path stroke="#E0B400" stroke-width="2.6" d="M280,84L280,120"/><path fill="#E0B400" stroke="none" d="M280,123L276.5,114L283.5,114Z"/><path class="u" d="M80,58L160,58L280,123"/><path class="uf" stroke="none" d="M130,58L119.2,61.6L119.2,54.4Z"/><path class="uf" stroke="none" d="M231.3,96.6L220.1,94.6L223.5,88.3Z"/><path class="u" d="M80,58L280,123"/><path class="uf" stroke="none" d="M145.7,79.4L134.3,79.4L136.5,72.6Z"/><circle cx="112" cy="84" r="2.8" fill="currentColor" stroke="none"/><circle cx="208" cy="84" r="2.8" fill="currentColor" stroke="none"/><circle cx="64" cy="84" r="2.8" fill="currentColor" stroke="none"/><text x="112" y="101" text-anchor="middle" fill="currentColor" stroke="none">F</text><text x="206" y="76" text-anchor="start" fill="currentColor" stroke="none">F′</text><text x="58" y="101" text-anchor="middle" fill="currentColor" stroke="none">2F</text><text x="168" y="100" text-anchor="start" fill="currentColor" stroke="none">O</text><text x="76" y="46" text-anchor="middle" fill="currentColor" stroke="none">object pin</text><text x="290" y="140" text-anchor="middle" fill="currentColor" stroke="none">image pin</text><path d="M80,168L280,168"/><path d="M80,164L80,172"/><path d="M160,164L160,172"/><path d="M280,164L280,172"/><text x="120" y="162" text-anchor="middle" fill="currentColor" stroke="none">u</text><text x="214" y="162" text-anchor="middle" fill="currentColor" stroke="none">v</text></svg>
caption: The real, inverted image forms beyond 2F on the other side; the image pin finds it.
part: 80, 114 | Object pin | Between F and 2F, at distance u from O.
part: 300, 96 | Image pin | On the other side, at distance v.
part: 160, 36 | Convex lens | Distances start from its optical centre O.
part: 224, 96 | Second focus F′ | The parallel ray passes through it.
```

**Sample readings, convex lens** (corrected; 1/u and 1/v in cm⁻¹)

| u, v (cm) | 1/u | 1/v |
|---|---|---|
| 16.0, 48.4 | 0.0625 | 0.0207 |
| 18.0, 35.7 | 0.0556 | 0.0280 |
| 20.0, 30.2 | 0.0500 | 0.0331 |
| 22.0, 26.5 | 0.0455 | 0.0377 |
| 24.0, 23.9 | 0.0417 | 0.0418 |
| 26.0, 22.4 | 0.0385 | 0.0446 |

With sizes only, $\dfrac1v=-\dfrac1u+\dfrac1f$. Compare it with $y=mx+c$: a straight line of [[slope]] $-1$. It cuts **both** axes at $1/f$.

```ng-figure
id: reciprocal-graph
title: Graph of 1/v against 1/u (sample readings)
svg:
<svg viewBox="0 0 340 290" role="img" aria-label="Graph of one over v against one over u: a straight line with equal intercepts of 0.083 per centimetre" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M52,20L52,246L322,246"/><path fill="currentColor" stroke="none" d="M328,246L317.2,249.6L317.2,242.4Z"/><path fill="currentColor" stroke="none" d="M52,14L55.6,24.8L48.4,24.8Z"/><path d="M102,246L102,251"/><path d="M47,200L52,200"/><text x="102" y="265" text-anchor="middle" fill="currentColor" stroke="none">0.02</text><text x="43" y="204" text-anchor="end" fill="currentColor" stroke="none">0.02</text><path d="M152,246L152,251"/><path d="M47,154L52,154"/><text x="152" y="265" text-anchor="middle" fill="currentColor" stroke="none">0.04</text><text x="43" y="158" text-anchor="end" fill="currentColor" stroke="none">0.04</text><path d="M202,246L202,251"/><path d="M47,108L52,108"/><text x="202" y="265" text-anchor="middle" fill="currentColor" stroke="none">0.06</text><text x="43" y="112" text-anchor="end" fill="currentColor" stroke="none">0.06</text><path d="M252,246L252,251"/><path d="M47,62L52,62"/><text x="252" y="265" text-anchor="middle" fill="currentColor" stroke="none">0.08</text><text x="43" y="66" text-anchor="end" fill="currentColor" stroke="none">0.08</text><path d="M302,246L302,251"/><path d="M47,16L52,16"/><path class="u" stroke-width="2.2" d="M52,54.4L260.2,246"/><circle cx="208.2" cy="198.5" r="2.8" fill="currentColor" stroke="none"/><circle cx="103.7" cy="102.2" r="3"/><circle cx="190.9" cy="181.6" r="2.8" fill="currentColor" stroke="none"/><circle cx="122" cy="118.2" r="3"/><circle cx="177" cy="169.8" r="2.8" fill="currentColor" stroke="none"/><circle cx="134.8" cy="131" r="3"/><circle cx="165.6" cy="159.2" r="2.8" fill="currentColor" stroke="none"/><circle cx="146.3" cy="141.5" r="3"/><circle cx="156.2" cy="149.8" r="2.8" fill="currentColor" stroke="none"/><circle cx="156.6" cy="150.2" r="3"/><circle cx="148.2" cy="143.3" r="2.8" fill="currentColor" stroke="none"/><circle cx="163.6" cy="157.5" r="3"/><text x="200" y="284" text-anchor="middle" fill="currentColor" stroke="none">1/u (cm⁻¹)</text><text x="60" y="18" text-anchor="start" fill="currentColor" stroke="none">1/v (cm⁻¹)</text><circle cx="52" cy="54.4" r="4" fill="#E0B400" stroke="none"/><circle cx="260.2" cy="246" r="4" fill="#E0B400" stroke="none"/><text x="76" y="48" text-anchor="start" fill="currentColor" stroke="none">A: 1/f</text><text x="278" y="236" text-anchor="start" fill="currentColor" stroke="none">B: 1/f</text></svg>
caption: Dots: the six readings. Rings: the same readings with u and v exchanged. The line cuts both axes at 0.083 cm⁻¹.
part: 104, 78 | Intercept A | Here 1/u = 0, so 1/v = 1/f.
part: 256, 206 | Intercept B | Here 1/v = 0, so 1/u = 1/f.
part: 178, 124 | The line | Slope −1 when both axes have the same scale.
```

```ng-draw
id: draw-reciprocal-graph
title: Plot the 1/u–1/v graph
svg: ref: notes#reciprocal-graph
time: 7
```

:::formula Focal length from the reciprocal graph
$$f=\frac{2}{OA+OB}$$

$OA$ and $OB$ are the two intercepts, in cm⁻¹. Each should equal $1/f$.
:::

For the sample line $OA=OB=0.0833$ cm⁻¹, so $f=12.0$ cm.

```ng-derive
id: derive-reciprocal-line
title: Why both intercepts are 1/f
prompt: Start from the lens formula. Show that the graph of $1/v$ against $1/u$ (sizes, real image) is a straight line that cuts both axes at $1/f$.
time: 4
check: Lens formula with signs: $\dfrac1v-\dfrac1u=\dfrac1f$, and $u$ is negative | 1
check: In sizes: $\dfrac1v+\dfrac1u=\dfrac1f$, so $\dfrac1v=-\dfrac1u+\dfrac1f$ | 1
check: Form $y=mx+c$: slope $-1$; at $\dfrac1u=0$, $\dfrac1v=\dfrac1f$; at $\dfrac1v=0$, $\dfrac1u=\dfrac1f$ | 1
```

**The u–v graph.** Plot $v$ against $u$ on **equal scales** and you get a curve, a [[hyperbola]]. Draw the line at 45° through the origin. It meets the curve where $u=v$, and that happens only when both are $2f$. So read that point and halve it.

```ng-graph
id: uv-living-graph
title: The u–v curve and the 45° line
x: u (cm) | 5 | 60
y: v (cm) | 0 | 60
curve: image distance v | min(200, x*f/max(0.05, x-f))
curve: v = u | x
slider: f | $f$ (cm) | 8 | 20 | 1 | 12
preset: f = 12 cm | f=12
preset: Stronger lens | f=8
note: The two meet at $u=v=2f$. Near $u=f$ the curve shoots up: a tiny change in $u$ sends the image far away.
```

**Result.** The focal length of the convex lens is 12.0 cm from the $1/u$–$1/v$ graph, and 24.0/2 = 12.0 cm from the $u$–$v$ graph *(sample readings)*.

```ng-numerical
id: ml-intercepts
title: Read f from the intercepts
question: The 1/u–1/v line cuts the axes at {{a:3}} cm⁻¹ and {{b:3}} cm⁻¹. Find the focal length of the lens.
var: a | 0.060 | 0.100 | 0.004
var: b | 0.062 | 0.098 | 0.004
answer: 2/(a+b)
unit: cm
dp: 1
tol: 1
step: Mean intercept $=\dfrac{ {{a:3}}+{{b:3}} }{2}={{(a+b)/2:3}}$ cm⁻¹ $=\dfrac1f$
step: $f=\dfrac{1}{ {{(a+b)/2:3}} }=$ **{{2/(a+b):1}} cm**
```

**In one breath:** 1/v against 1/u is a line of slope −1 that cuts both axes at 1/f; on the u–v curve the point u = v is 2f.

## Precautions and errors

1. Pin tips and the pole (or optical centre) at the **same height**, bench horizontal.
2. The tips must **touch, not overlap**, when you remove parallax.
3. Eye at least 25 cm from the pin.
4. Object pin **between f and 2f**; do not exchange the two pins during the experiment.
5. Apply the index correction before you use the formula.

**Sources of error.** Uprights may lean; parallax may not be fully removed; a thick mirror gives extra faint images.

For a small slip in the readings, $\dfrac{\Delta f}{f^2}=\dfrac{\Delta u}{u^2}+\dfrac{\Delta v}{v^2}$. Report the largest $\Delta f$ with your result.

<aside class="side-note"><b>Side note:</b> A dentist's small mirror is a concave mirror used the other way. The tooth is held inside the focus, so the image is virtual, upright and enlarged. On the bench you need the object outside F; in the mouth, inside it.</aside>

```ng-fill
id: ml-precaution-reason
title: Give the reason
cols: Precaution | Reason
row: Object pin beyond F | [[only then is the image real]]
row: Tips at one height | [[or they will not meet at the axis]]
row: Small aperture | [[edge rays blur the image]]
row: Same two pins throughout | [[each has its own index correction]]
```

```ng-mnemonic
id: ml-plus-for-real
title: Plus or minus below the line?
trick: **Real image, plus sign**
meaning: For a real image, sizes only: $f=\dfrac{uv}{u+v}$, for mirror and lens alike.
prompt: Which formula gives f from the sizes of u and v when the image is real?
```

**In one breath:** Same height, tips just touching, eye well back, pins not exchanged, index correction applied; report the largest Δf with the mean f.
