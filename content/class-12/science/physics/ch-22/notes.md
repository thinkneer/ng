# Practical · Refractive index of glass and of a liquid

Look down into a glass of water: the bottom seems raised. The more a material slows light, the more it lifts the picture, so the lift **measures** the [[refractive index|refractive-index]]. This page covers Experiments 6, 7 and 8 of Section B in the 2026–27 list: a glass slab with a travelling microscope, and a liquid with a convex lens and with a concave mirror.

:::tip You need from earlier
- **Apparent depth:** $n=\dfrac{\text{real depth}}{\text{apparent depth}}$, seen from straight above (Ch 9).
- **Lens maker's formula** and **thin lenses in contact:** $\frac1F=\frac1{f_1}+\frac1{f_2}$ (Ch 9).
- **No parallax:** the focal-length practical (Ch 19).
- **Vernier reading:** main scale + division × least count (Class 11 Physics).
:::

## Glass slab: focus three times

**Aim 1.** To determine the refractive index of a glass slab using a travelling microscope.

**Apparatus.** Travelling microscope, glass slab, white paper with a small ink cross, fine chalk or lycopodium powder, magnifying glass for the scale.

A [[travelling microscope|travelling-microscope]] is a microscope that slides along a scale with a [[vernier|vernier-scale]]. Its own focusing is left alone. You raise or lower the **whole tube**, so each sharp view means "the thing I see is a fixed distance below me". The scale then records heights.

```ng-figure
id: slab-microscope
title: Three heights of the microscope
svg:
<svg viewBox="0 0 360 244" role="img" aria-label="Travelling microscope in three positions: on the mark, on the mark through the slab, and on the powder on top of the slab" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="2.4" d="M22,206h88"/><path stroke-width="2" d="M61,203l10,-6M61,197l10,6"/><path d="M58,140v-34h16v34Z"/><path d="M54,106v-12h24v12"/><path class="u" d="M58,140L66,200L74,140"/><text x="66" y="232" text-anchor="middle" fill="currentColor" stroke="none">a₁: the mark</text><path stroke-width="2.4" d="M136,206h88"/><path class="u" d="M146,206V146h68V206"/><path stroke-width="2" d="M175,203l10,-6M175,197l10,6"/><path d="M172,119.5v-34h16v34Z"/><path d="M168,85.5v-12h24v12"/><path class="u" d="M172,119.5L175.2,146"/><path class="u" d="M188,119.5L184.8,146"/><path class="u" d="M175.2,146L180,200"/><path class="u" d="M184.8,146L180,200"/><path stroke-dasharray="5 4" d="M175.2,146L180,185.5L184.8,146"/><circle cx="180" cy="185.5" r="3.6" fill="#E0B400" stroke="none"/><text x="180" y="232" text-anchor="middle" fill="currentColor" stroke="none">a₂: through slab</text><path stroke-width="2.4" d="M250,206h88"/><path class="u" d="M260,206V146h68V206"/><path stroke-width="2" d="M289,203l10,-6M289,197l10,6"/><path d="M286,80v-34h16v34Z"/><path d="M282,46v-12h24v12"/><path class="u" d="M286,80L294,146L302,80"/><circle cx="276" cy="144.5" r="1.8" fill="#E0B400" stroke="none"/><circle cx="285" cy="144.5" r="1.8" fill="#E0B400" stroke="none"/><circle cx="294" cy="144.5" r="1.8" fill="#E0B400" stroke="none"/><circle cx="303" cy="144.5" r="1.8" fill="#E0B400" stroke="none"/><circle cx="312" cy="144.5" r="1.8" fill="#E0B400" stroke="none"/><text x="294" y="232" text-anchor="middle" fill="currentColor" stroke="none">a₃: the powder</text><path d="M232,206L232,146"/><path fill="currentColor" stroke="none" d="M232,140L235.6,150.8L228.4,150.8Z"/><text x="238" y="171" text-anchor="start" fill="currentColor" stroke="none">t</text></svg>
caption: The tube is raised to focus the mark through the slab (the image is lifted, gold dot), and raised again to focus the powder on top.
part: 34, 140 | First reading a₁ | On the ink mark, no slab.
part: 148, 128 | Second reading a₂ | On the same mark, seen through the slab.
part: 262, 100 | Third reading a₃ | On the powder on the top surface.
```

```ng-draw
id: draw-slab-microscope
title: Draw the three positions
svg: ref: notes#slab-microscope
time: 4
```

From $a_3-a_1$ you get the real thickness of the slab. From $a_3-a_2$ you get its **[[apparent thickness|apparent-depth]]**, from the top surface down to the lifted image.

:::formula Refractive index of a slab
$$n=\frac{\text{real thickness}}{\text{apparent thickness}}=\frac{a_3-a_1}{a_3-a_2}$$
:::

```ng-steps
id: ri-slab-procedure
title: Slab and microscope, step by step
step: Find the **least count** of the microscope, usually 0.001 cm. Make its base level and the tube vertical.
step: Focus on the **ink cross** on the paper. Read $a_1$.
step: Put the **slab** on the cross. Do not touch the eyepiece. Raise the tube until the cross is sharp again. Read $a_2$.
step: Sprinkle a **little powder** on the slab. Raise the tube until the grains are sharp. Read $a_3$.
step: Turn the slab over and repeat.
```

**Sample readings** (cm; made up to show the working)

| a₁ | a₂ | a₃ |
|---|---|---|
| 5.124 | 5.759 | 6.975 |
| 5.131 | 5.761 | 6.979 |

:::skeleton Worked calculation (sample readings, row 1)
**Real thickness:** $6.975-5.124=1.851$ cm

**Apparent thickness:** $6.975-5.759=1.216$ cm

$$\begin{aligned}n&=\frac{1.851}{1.216}\\&=1.522\end{aligned}$$

**Row 2:** 1.517. **Mean:** $\boxed{n=1.52}$
:::

```ng-numerical
id: ri-slab
title: Three readings, one index
question: The microscope reads {{a:3}} cm on the mark, {{a+t-t/n:3}} cm on the mark through the slab and {{a+t:3}} cm on the powder. Find the refractive index of the slab.
var: a | 4.500 | 5.500 | 0.125
var: t | 1.200 | 2.400 | 0.150
var: n | 1.48 | 1.66 | 0.02
answer: n
dp: 2
tol: 1
step: Real thickness $={{a+t:3}}-{{a:3}}={{t:3}}$ cm
step: Apparent thickness $={{a+t:3}}-{{a+t-t/n:3}}={{t/n:3}}$ cm
step: $n=\dfrac{ {{t:3}} }{ {{t/n:3}} }=$ **{{n:2}}**
```

**Result.** The refractive index of the glass is 1.52 *(sample readings)*. It has no unit.

**In one breath:** Mark, mark through slab, powder: three heights; real thickness over apparent thickness is (a₃ − a₁)/(a₃ − a₂).

## Convex lens on a plane mirror: f without a bench

**Aim 2.** To determine the refractive index of a liquid using a convex lens and a [[plane mirror|plane-mirror]].

**Apparatus.** Convex lens (about 15–20 cm), plane mirror, stand with a clamped pin, plumb line, scale, [[spherometer]], dropper, water or another clear liquid.

Lay a convex lens on a plane mirror and hold a pin above it. If the pin is at the **focus**, its rays leave the lens parallel, strike the mirror normally, return parallel, and meet at the focus again. So the image falls **on the pin itself**. Find that height and you have $f$.

```ng-figure
id: lens-on-mirror
title: Convex lens on a plane mirror
svg:
<svg viewBox="0 0 360 262" role="img" aria-label="Convex lens on a plane mirror: pin at the focus, first with air below the lens, then with water below it" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M46,206Q92,186 138,206Q92,226 46,206Z"/><path stroke-width="3" d="M36,217L148,217"/><path stroke-opacity="0.6" d="M40,218L35,224"/><path stroke-opacity="0.6" d="M50,218L45,224"/><path stroke-opacity="0.6" d="M60,218L55,224"/><path stroke-opacity="0.6" d="M70,218L65,224"/><path stroke-opacity="0.6" d="M80,218L75,224"/><path stroke-opacity="0.6" d="M90,218L85,224"/><path stroke-opacity="0.6" d="M100,218L95,224"/><path stroke-opacity="0.6" d="M110,218L105,224"/><path stroke-opacity="0.6" d="M120,218L115,224"/><path stroke-opacity="0.6" d="M130,218L125,224"/><path stroke-opacity="0.6" d="M140,218L135,224"/><path class="u" d="M92,102L62,206"/><path class="uf" stroke="none" d="M75.3,159.8L74.9,148.4L81.8,150.4Z"/><path class="uf" stroke="none" d="M82.3,135.8L82.7,147.1L75.8,145.1Z"/><path class="u" d="M62,206L62,217"/><path class="u" d="M92,102L122,206"/><path class="uf" stroke="none" d="M108.7,159.8L102.2,150.4L109.1,148.4Z"/><path class="uf" stroke="none" d="M101.7,135.8L108.2,145.1L101.3,147.1Z"/><path class="u" d="M122,206L122,217"/><path stroke-width="2.6" d="M48,102L86,102"/><path fill="currentColor" stroke="none" d="M92,102l-10,-3.5v7Z"/><path d="M150,102L150,206"/><path d="M146,102L154,102"/><path d="M146,206L154,206"/><text x="92" y="250" text-anchor="middle" fill="currentColor" stroke="none">air below: f₁</text><path class="u" d="M216,206Q262,186 308,206Q262,226 216,206Z"/><path stroke-width="3" d="M206,217L318,217"/><path stroke-opacity="0.6" d="M210,218L205,224"/><path stroke-opacity="0.6" d="M220,218L215,224"/><path stroke-opacity="0.6" d="M230,218L225,224"/><path stroke-opacity="0.6" d="M240,218L235,224"/><path stroke-opacity="0.6" d="M250,218L245,224"/><path stroke-opacity="0.6" d="M260,218L255,224"/><path stroke-opacity="0.6" d="M270,218L265,224"/><path stroke-opacity="0.6" d="M280,218L275,224"/><path stroke-opacity="0.6" d="M290,218L285,224"/><path stroke-opacity="0.6" d="M300,218L295,224"/><path stroke-opacity="0.6" d="M310,218L305,224"/><path class="u" d="M262,50L232,206"/><path class="uf" stroke="none" d="M245.9,133.9L244.4,122.6L251.4,124Z"/><path class="uf" stroke="none" d="M251.7,103.4L253.2,114.7L246.2,113.3Z"/><path class="u" d="M232,206L232,217"/><path class="u" d="M262,50L292,206"/><path class="uf" stroke="none" d="M278.1,133.9L272.6,124L279.6,122.6Z"/><path class="uf" stroke="none" d="M272.3,103.4L277.8,113.3L270.8,114.7Z"/><path class="u" d="M292,206L292,217"/><path stroke-width="2.6" d="M218,50L256,50"/><path fill="currentColor" stroke="none" d="M262,50l-10,-3.5v7Z"/><path d="M320,50L320,206"/><path d="M316,50L324,50"/><path d="M316,206L324,206"/><text x="262" y="250" text-anchor="middle" fill="currentColor" stroke="none">water below: F</text><path stroke="#E0B400" stroke-width="2" d="M218,206Q262,226 306,206L306,216.5H218Z"/><text x="158" y="158" text-anchor="start" fill="currentColor" stroke="none">f₁</text><text x="326" y="132" text-anchor="start" fill="currentColor" stroke="none">F</text><text x="58" y="92" text-anchor="middle" fill="currentColor" stroke="none">pin and image</text><text x="238" y="40" text-anchor="middle" fill="currentColor" stroke="none">pin and image</text></svg>
caption: Left: pin and image coincide at f₁. Right: with water under the lens they coincide higher up, at F.
part: 62, 128 | Pin at the focus | The image lands on the pin, inverted, same size.
part: 24, 206 | Convex lens | Rays below it run straight down to the mirror and back.
part: 204, 182 | Water lens (gold) | Hollow on top, flat below: it spreads the light.
part: 288, 78 | Rays | Weaker bending, so the pin must stand higher.
```

```ng-draw
id: draw-lens-on-mirror
title: Draw both cases
svg: ref: notes#lens-on-mirror
time: 5
```

```ng-explain
id: ri-why-returns
prompt: Explain in three lines why the image falls on the pin when the pin is at the focus of the lens.
lines: 3
answer: Rays from the focus leave the lens parallel to the axis. They strike the plane mirror normally, so they return along the same paths. Passing through the lens again, parallel rays meet at the focus, where the pin is.
```

**In one breath:** Pin at the focus, rays parallel, back along the same path: image on the pin; its distance from the lens is the focal length.

## Now slip a drop of liquid under it

Put a few drops of the liquid between lens and mirror. It fills the gap and becomes a thin **plano-concave liquid lens**, with the curve of the glass lens on top and a flat bottom. A plano-concave lens diverges, so the pair is weaker and the pin has to be raised to a new distance $F$.

:::formula The liquid lens
$$\begin{aligned}\frac1{f_2}&=\frac1F-\frac1{f_1}\\[4pt]f_2&=\frac{f_1F}{f_1-F}\end{aligned}$$

$f_1$ = glass lens alone, $F$ = lens with liquid. Since $F>f_1$, $f_2$ is **negative**.
:::

:::formula Refractive index of the liquid
$$n=1+\frac{R}{|f_2|}$$

$R$ = radius of curvature of the lens surface that touches the liquid.
:::

```ng-derive
id: derive-liquid-index
title: From F and f₁ to the liquid's n
prompt: A convex lens of focal length $f_1$ has a thin layer of liquid between it and a plane mirror. The pair has focal length $F$. The lower face of the glass lens has radius $R$. Obtain the refractive index $n$ of the liquid.
time: 6
check: Lenses in contact: $\dfrac1F=\dfrac1{f_1}+\dfrac1{f_2}$, so $f_2=\dfrac{f_1F}{f_1-F}$ | 1
check: The liquid lens is plano-concave: radii $-R$ and $\infty$ | 1
check: Lens maker's formula: $\dfrac1{f_2}=(n-1)\left(-\dfrac1R\right)$ | 1
check: So $n=1+\dfrac{R}{\lvert f_2\rvert}$ | 1
```

Find $R$ with a [[spherometer]]: $R=\dfrac{l^2}{6h}+\dfrac h2$, where $l$ is the mean distance between two legs and $h$ the height of the middle leg.

```ng-steps
id: ri-liquid-procedure
title: Liquid under the lens, step by step
step: Measure $l$ and $h$ with the spherometer on the **face that will touch the liquid**.
step: Lay the plane mirror flat, lens on it. Clamp the pin **horizontally**, tip above the centre of the lens.
step: Raise the pin until its inverted image has **no parallax** with it.
step: Measure from the tip to the **top of the lens** and to the **mirror**, and take the mean. This is $f_1$.
step: Put a **few drops** of liquid under the lens, without air bubbles.
step: **Raise** the pin until image and pin coincide again. Measure as before. This is $F$.
step: Dry the lens and repeat twice.
```

**Sample readings** ($l=4.00$ cm, $h=0.175$ cm, so $R=15.3$ cm)

| f₁ (cm) | F (cm) | f₂ (cm) |
|---|---|---|
| 15.1 | 22.6 | −45.5 |
| 15.0 | 22.8 | −43.8 |
| 15.2 | 22.7 | −46.0 |

:::skeleton Worked calculation (sample readings)
**Row 1:**

$$\begin{aligned}f_2&=\frac{15.1\times22.6}{15.1-22.6}\\&=-45.5\ \text{cm}\end{aligned}$$

**Mean:** $f_2=-45.1$ cm

$$\begin{aligned}n&=1+\frac{15.3}{45.1}\\&=\boxed{1.34}\end{aligned}$$
:::

**Result.** The refractive index of water is 1.34 *(sample readings)*; the standard value is 1.33.

```ng-numerical
id: ri-liquid
title: Another liquid under the lens
question: A convex lens has f₁ = {{f}} cm. With a liquid below it the pin must be at {{F}} cm. The lower face has R = {{R}} cm. Find the refractive index of the liquid.
var: f | 14 | 16 | 1
var: F | 21 | 25 | 1
var: R | 14 | 17 | 1
let: g = f*F/(F-f)
answer: 1+R/g
dp: 2
tol: 1
step: Size of $f_2=\dfrac{ {{f}}\times{{F}} }{ {{F}}-{{f}} }={{g:1}}$ cm (it is negative)
step: $n=1+\dfrac{ {{R}} }{ {{g:1}} }=$ **{{1+R/g:2}}**
```

:::tip Up, not down
With liquid the pin goes **up**: F is larger than f₁. If your second reading is smaller, you have mixed up the two columns.
:::

**In one breath:** The liquid makes a diverging lens, the pin goes up from f₁ to F; f₂ = f₁F/(f₁ − F) and n = 1 + R/|f₂|.

## Concave mirror: one ratio

**Aim 3.** To find the refractive index of a liquid using a concave mirror.

Lay a concave mirror on the table, hollow side up. A pin at its centre of curvature C has its image on itself, because every ray strikes the mirror normally. Pour in a **little** liquid. Now a ray bends as it enters the liquid. To strike the mirror normally it must still be heading for C **inside the liquid**, so in air it must come from a lower point C′.

```ng-figure
id: liquid-mirror
title: Concave mirror, empty and with liquid
svg:
<svg viewBox="0 0 360 246" role="img" aria-label="Concave mirror facing up: the pin and its image meet at C without liquid and at a lower point C prime with liquid" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="3" d="M160.4,170.4L152.2,174.5L143.8,178L135.1,181.1L126.3,183.5L117.3,185.5L108.3,186.9L99.2,187.7L90,188L80.8,187.7L71.7,186.9L62.7,185.5L53.7,183.5L44.9,181.1L36.2,178L27.8,174.5L19.6,170.4"/><path stroke-dasharray="5 4" stroke-opacity="0.5" d="M90,38L90,188"/><path class="u" d="M90,38L56.3,184.2"/><path class="uf" stroke="none" d="M73.5,109.6L72.4,98.3L79.4,99.9Z"/><path class="uf" stroke="none" d="M71.1,119.8L72.2,131.2L65.2,129.6Z"/><path class="u" d="M90,38L123.7,184.2"/><path class="uf" stroke="none" d="M106.5,109.6L100.6,99.9L107.6,98.3Z"/><path class="uf" stroke="none" d="M108.9,119.8L114.8,129.6L107.8,131.2Z"/><path stroke-width="2.6" d="M40,38L84,38"/><path fill="currentColor" stroke="none" d="M90,38l-10,-3.5v7Z"/><text x="102" y="42" text-anchor="start" fill="currentColor" stroke="none">C</text><path d="M156,38L156,188"/><path d="M152,38L160,38"/><path d="M152,188L160,188"/><text x="164" y="117" text-anchor="start" fill="currentColor" stroke="none">R</text><text x="90" y="210" text-anchor="middle" fill="currentColor" stroke="none">P</text><text x="90" y="238" text-anchor="middle" fill="currentColor" stroke="none">empty mirror</text><path stroke-width="3" d="M332.4,170.4L324.2,174.5L315.8,178L307.1,181.1L298.3,183.5L289.3,185.5L280.3,186.9L271.2,187.7L262,188L252.8,187.7L243.7,186.9L234.7,185.5L225.7,183.5L216.9,181.1L208.2,178L199.8,174.5L191.6,170.4"/><path stroke-dasharray="5 4" stroke-opacity="0.5" d="M262,38L262,188"/><path class="u" d="M262,73L229.4,179"/><path class="uf" stroke="none" d="M245.6,126.4L245.3,115L252.2,117.2Z"/><path class="uf" stroke="none" d="M244.2,130.9L244.5,142.2L237.6,140.1Z"/><path class="u" d="M229.4,179L228.3,184.2"/><path stroke-dasharray="5 4" d="M229.4,179L262,38"/><path class="u" d="M262,73L294.6,179"/><path class="uf" stroke="none" d="M278.4,126.4L271.8,117.2L278.7,115Z"/><path class="uf" stroke="none" d="M279.8,130.9L286.4,140.1L279.5,142.2Z"/><path class="u" d="M294.6,179L295.7,184.2"/><path stroke-dasharray="5 4" d="M294.6,179L262,38"/><path stroke="#E0B400" stroke-width="2" d="M313.2,179L307,181.1L300.7,182.9L294.4,184.5L288,185.7L281.5,186.7L275,187.4L268.5,187.9L262,188L255.5,187.9L249,187.4L242.5,186.7L236,185.7L229.6,184.5L223.3,182.9L217,181.1L210.8,179"/><path stroke="#E0B400" stroke-width="2.4" d="M210.8,179L313.2,179"/><circle cx="262" cy="38" r="2.6" fill="currentColor" stroke="none"/><text x="274" y="42" text-anchor="start" fill="currentColor" stroke="none">C</text><path stroke-width="2.6" d="M212,73L256,73"/><path fill="currentColor" stroke="none" d="M262,73l-10,-3.5v7Z"/><text x="274" y="71" text-anchor="start" fill="currentColor" stroke="none">C′</text><path d="M328,73L328,188"/><path d="M324,73L332,73"/><path d="M324,188L332,188"/><text x="336" y="134.5" text-anchor="start" fill="currentColor" stroke="none">R′</text><text x="262" y="210" text-anchor="middle" fill="currentColor" stroke="none">P</text><text x="262" y="238" text-anchor="middle" fill="currentColor" stroke="none">with liquid</text></svg>
caption: Inside the liquid the rays aim at C (dashed); above it they pass through C′. The pin must come down.
part: 54, 60 | Pin at C | Object and image coincide: distance R.
part: 226, 94 | Pin at C′ | They coincide again, lower down: distance R′.
part: 330, 178 | Liquid (gold) | A shallow layer only.
```

:::formula Refractive index with a concave mirror
$$n=\frac{R}{R'}$$

$R$ = PC without liquid, $R'$ = PC′ with a thin layer of liquid.
:::

**Sample readings** (cm)

| R | R′ | n |
|---|---|---|
| 40.2 | 30.1 | 1.336 |
| 40.0 | 30.2 | 1.325 |
| 40.1 | 30.0 | 1.337 |

**Result.** The mean is $n=1.33$ for water *(sample readings)*.

The 2026–27 list names a plane mirror along with the concave mirror in this experiment. NCERT's laboratory manual does it with the concave mirror alone, as shown here. Follow the arrangement your teacher uses in your record.

```ng-numerical
id: ri-mirror
title: Where will the pin come down to?
question: A concave mirror has R = {{R}} cm. A shallow layer of liquid of refractive index {{n:2}} is poured in. At what distance from the mirror will pin and image coincide?
var: R | 30 | 50 | 2
var: n | 1.33 | 1.47 | 0.02
answer: R/n
unit: cm
dp: 1
tol: 1
step: $n=\dfrac{R}{R'}$, so $R'=\dfrac Rn$
step: $R'=\dfrac{ {{R}} }{ {{n:2}} }=$ **{{R/n:1}} cm**
```

**In one breath:** Empty mirror: the pin sits at C; with a shallow liquid it comes down to C′, and n = R/R′.

## Precautions and errors

**Microscope.** Turn the screw in **one direction only**, to avoid [[backlash error|backlash-error]]. Leave the eyepiece focusing alone after $a_1$. Use very little powder: a thick layer is higher than the glass.

**Pin methods.** Keep the pin horizontal, its tip exactly above the pole or the centre of the lens. Keep the eye at least 25 cm above it. Use a thin lens, no air bubbles, and only a shallow layer in the mirror.

**Sources of error.** The microscope tube may not be vertical; the lens has some thickness; the two faces of the lens may not have the same radius; the table may not be level.

<aside class="side-note"><b>Side note:</b> Refractive index is a quick test in a clinical laboratory. One drop of blood serum or urine goes into a small instrument called a refractometer. More dissolved protein or salt means a slightly larger index, so the reading shows how concentrated the liquid is.</aside>

```ng-fill
id: ri-up-or-down
title: Up or down?
cols: What you do | The pin or tube moves
row: Slab put on the mark | [[tube up]]
row: Liquid under the convex lens | [[pin up, F > f₁]]
row: Liquid in the concave mirror | [[pin down, R′ < R]]
row: Liquid of larger n in the mirror | [[pin down further]]
```

```ng-mnemonic
id: ri-real-over-apparent
title: Which goes on top?
trick: **Real rides on top**
meaning: $n=\dfrac{\text{real}}{\text{apparent}}$, for the slab and for $R/R'$. The answer must be more than 1.
prompt: In the ratio for refractive index, which goes on top, the real or the apparent thickness?
```

```ng-mnemonic
id: ri-mmp
title: The three focusings
trick: **M**y **S**harp **P**icture: **M**ark, through **S**lab, **P**owder
meaning: $a_1$ on the mark, $a_2$ on the mark through the slab, $a_3$ on the powder on top.
prompt: Name the three things you focus on, in order, with the travelling microscope.
```

**In one breath:** One screw direction, very little powder, pin tip above the centre, shallow liquid without bubbles; n is always more than 1.
