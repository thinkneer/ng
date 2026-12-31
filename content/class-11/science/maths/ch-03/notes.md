# Ch 3 · Trigonometric Functions

In Class 10 the sine lived in a right triangle, so it knew only angles below 90°. Now a point walks round a circle of radius 1, as far as it likes, forwards or backwards. One question runs through the chapter: **you have walked x along the circle: where are you?** How far **across** (cosine) and how **high** (sine)?

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 3](https://ncert.nic.in/textbook.php?kemh1=3-14). The italic line under a heading names the place there. In the drawings gold marks the **height, the sine**; blue marks the **across, the cosine**.

:::tip You need from earlier
- **sin, cos, tan of 30°, 45°, 60°** and $\sin^2\theta+\cos^2\theta=1$ (Class 10, Introduction to Trigonometry).
- **Circumference** $2\pi r$ and arcs (Class 9 and 10, Circles).
- **Distance formula** (Class 10, Coordinate Geometry).
- **Function, domain, range** (Class 11, Relations and Functions).
:::

## Six questions to settle

*NCERT 3.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 206" role="img" aria-label="Six small pictures: an arc as long as the radius, a calculator showing minus 0.988 for sine 30, the heights at 30 and 60 degrees, sine and secant equal to 1.2, a big wheel, two waves" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="17" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="118" y="6" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="129" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><rect x="230" y="6" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="241" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="6" y="108" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="17" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><rect x="118" y="108" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="129" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><rect x="230" y="108" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="241" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><circle cx="48" cy="70" r="30" stroke-opacity="0.35"/><path d="M48,70L78,70"/><path d="M48,70L64.2,44.8"/><path d="M78,70L78,68.4L77.8,66.8L77.6,65.3L77.3,63.7L77,62.2L76.5,60.7L76,59.2L75.4,57.7L74.7,56.3L73.9,54.9L73.1,53.6L72.2,52.3L71.2,51L70.2,49.8L69.1,48.7L68,47.6L66.8,46.6L65.5,45.6L64.2,44.8" stroke="#E0B400" stroke-width="3"/><text x="63" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">r</text><text x="88" y="54" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">r</text><text x="98" y="88" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">60°?</text><rect x="146" y="28" width="52" height="58" rx="6"/><rect x="151" y="33" width="42" height="16" rx="2" stroke-opacity="0.5"/><text x="172" y="45" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">−0.988</text><rect x="152" y="55" width="10" height="8" rx="2" stroke-opacity="0.5"/><rect x="167" y="55" width="10" height="8" rx="2" stroke-opacity="0.5"/><rect x="182" y="55" width="10" height="8" rx="2" stroke-opacity="0.5"/><rect x="152" y="68" width="10" height="8" rx="2" stroke-opacity="0.5"/><rect x="167" y="68" width="10" height="8" rx="2" stroke-opacity="0.5"/><rect x="182" y="68" width="10" height="8" rx="2" stroke-opacity="0.5"/><text x="172" y="97" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">sin 30 = ?</text><path d="M262,82L326,82"/><path d="M262,82L310.5,54"/><path d="M262,82L290,33.5"/><path d="M310.5,82L310.5,54" stroke="#E0B400" stroke-width="3"/><path d="M290,82L290,33.5" stroke="#E0B400" stroke-width="3"/><text x="283" y="97" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">twice as high?</text><text x="59" y="142" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">sin x = 1.2</text><text x="59" y="164" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">sec x = 1.2</text><text x="59" y="190" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">possible?</text><circle cx="171" cy="152" r="26"/><path d="M171,152L197,152" stroke-opacity="0.35"/><path d="M171,152L189.4,133.6" stroke-opacity="0.35"/><path d="M171,152L171,126" stroke-opacity="0.35"/><path d="M171,152L152.6,133.6" stroke-opacity="0.35"/><path d="M171,152L145,152" stroke-opacity="0.35"/><path d="M171,152L152.6,170.4" stroke-opacity="0.35"/><path d="M171,152L171,178" stroke-opacity="0.35"/><path d="M171,152L189.4,170.4" stroke-opacity="0.35"/><circle cx="171" cy="178" r="4" fill="currentColor" stroke="none"/><circle cx="193.5" cy="165" r="4.5" fill="#E0B400" stroke="none"/><path d="M171,185L172.7,185L174.4,184.8L176.2,184.6L177.9,184.3L179.5,183.9L181.2,183.4L182.8,182.8L184.4,182.1L186,181.4L187.5,180.6L189,179.7L190.4,178.7L191.8,177.6L193.1,176.5L194.3,175.3L195.5,174.1L196.6,172.8L197.7,171.4L198.7,170L199.6,168.5"/><path d="M194.2,171.2L199.6,168.5L198.2,174.3"/><text x="171" y="195" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">a third of the way</text><path d="M236,148L332,148" stroke-opacity="0.35"/><path d="M238,148L238.8,147.3L239.5,146.5L240.3,145.8L241,145.1L241.8,144.4L242.6,143.7L243.3,143L244.1,142.3L244.8,141.6L245.6,141L246.4,140.4L247.1,139.8L247.9,139.2L248.6,138.6L249.4,138.1L250.1,137.6L250.9,137.1L251.7,136.7L252.4,136.3L253.2,135.9L253.9,135.5L254.7,135.2L255.5,134.9L256.2,134.7L257,134.5L257.7,134.3L258.5,134.2L259.3,134.1L260,134L260.8,134L261.5,134L262.3,134.1L263.1,134.2L263.8,134.3L264.6,134.5L265.3,134.7L266.1,134.9L266.9,135.2L267.6,135.5L268.4,135.9L269.1,136.3L269.9,136.7L270.6,137.1L271.4,137.6L272.2,138.1L272.9,138.6L273.7,139.2L274.4,139.8L275.2,140.4L276,141L276.7,141.6L277.5,142.3L278.2,143L279,143.7L279.8,144.4L280.5,145.1L281.3,145.8L282,146.5L282.8,147.3L283.6,148L284.3,148.7L285.1,149.5L285.8,150.2L286.6,150.9L287.3,151.6L288.1,152.3L288.9,153L289.6,153.7L290.4,154.4L291.1,155L291.9,155.6L292.7,156.2L293.4,156.8L294.2,157.4L294.9,157.9L295.7,158.4L296.5,158.9L297.2,159.3L298,159.7L298.7,160.1L299.5,160.5L300.3,160.8L301,161.1L301.8,161.3L302.5,161.5L303.3,161.7L304.1,161.8L304.8,161.9L305.6,162L306.3,162L307.1,162L307.8,161.9L308.6,161.8L309.4,161.7L310.1,161.5L310.9,161.3L311.6,161.1L312.4,160.8L313.2,160.5L313.9,160.1L314.7,159.7L315.4,159.3L316.2,158.9L317,158.4L317.7,157.9L318.5,157.4L319.2,156.8L320,156.2L320.8,155.6L321.5,155L322.3,154.4L323,153.7L323.8,153L324.6,152.3L325.3,151.6L326.1,150.9L326.8,150.2L327.6,149.5L328.3,148.7L329.1,148" stroke="#E0B400" stroke-width="3"/><path d="M238,134L238.8,134L239.5,134.1L240.3,134.2L241,134.3L241.8,134.5L242.6,134.7L243.3,134.9L244.1,135.2L244.8,135.5L245.6,135.9L246.4,136.3L247.1,136.7L247.9,137.1L248.6,137.6L249.4,138.1L250.1,138.6L250.9,139.2L251.7,139.8L252.4,140.4L253.2,141L253.9,141.6L254.7,142.3L255.5,143L256.2,143.7L257,144.4L257.7,145.1L258.5,145.8L259.3,146.5L260,147.3L260.8,148L261.5,148.7L262.3,149.5L263.1,150.2L263.8,150.9L264.6,151.6L265.3,152.3L266.1,153L266.9,153.7L267.6,154.4L268.4,155L269.1,155.6L269.9,156.2L270.6,156.8L271.4,157.4L272.2,157.9L272.9,158.4L273.7,158.9L274.4,159.3L275.2,159.7L276,160.1L276.7,160.5L277.5,160.8L278.2,161.1L279,161.3L279.8,161.5L280.5,161.7L281.3,161.8L282,161.9L282.8,162L283.6,162L284.3,162L285.1,161.9L285.8,161.8L286.6,161.7L287.3,161.5L288.1,161.3L288.9,161.1L289.6,160.8L290.4,160.5L291.1,160.1L291.9,159.7L292.7,159.3L293.4,158.9L294.2,158.4L294.9,157.9L295.7,157.4L296.5,156.8L297.2,156.2L298,155.6L298.7,155L299.5,154.4L300.3,153.7L301,153L301.8,152.3L302.5,151.6L303.3,150.9L304.1,150.2L304.8,149.5L305.6,148.7L306.3,148L307.1,147.3L307.8,146.5L308.6,145.8L309.4,145.1L310.1,144.4L310.9,143.7L311.6,143L312.4,142.3L313.2,141.6L313.9,141L314.7,140.4L315.4,139.8L316.2,139.2L317,138.6L317.7,138.1L318.5,137.6L319.2,137.1L320,136.7L320.8,136.3L321.5,135.9L322.3,135.5L323,135.2L323.8,134.9L324.6,134.7L325.3,134.5L326.1,134.3L326.8,134.2L327.6,134.1L328.3,134L329.1,134" class="u" stroke-width="3"/><text x="283" y="194" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">added: up to 2?</text></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. An arc is as long as the radius. Is its angle 60°?
2. Your calculator says sin 30 = −0.988. Is it broken?
3. Is sin 60° twice sin 30°?
4. Can sin x be 1.2? Can sec x?
5. A big wheel takes you from bottom to top in 6 minutes. How high are you after 2 minutes?
6. sin x goes up to 1, and so does cos x. How high does sin x + cos x go?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** Walk x along a circle of radius 1; sine is your height, cosine your distance across.

## An angle is a turn

*NCERT 3.2, Fig 3.1 to 3.3*

<figure class="fig" id="turn">
<svg viewBox="0 0 340 184" role="img" aria-label="Three angles: 130 degrees anticlockwise, minus 50 degrees clockwise, and 420 degrees, more than one full turn" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M62,84L108,84"/><path d="M102.6,81.5L108,84L102.6,86.5"/><path d="M62,84L32.4,48.8" class="u" stroke-width="3"/><path d="M34,54.6L32.4,48.8L37.9,51.3"/><path d="M78,84L78,83.2L77.9,82.3L77.8,81.5L77.6,80.6L77.4,79.8L77.2,79L76.9,78.2L76.6,77.4L76.2,76.7L75.8,75.9L75.4,75.2L74.9,74.5L74.4,73.9L73.8,73.2L73.2,72.6L72.6,72L72,71.5L71.3,71L70.6,70.5L69.9,70.1L69.1,69.7L68.4,69.3L67.6,69L66.8,68.7L66,68.5L65.2,68.3L64.3,68.2L63.5,68.1L62.6,68L61.8,68L61,68L60.1,68.1L59.3,68.2L58.5,68.4L57.6,68.6L56.8,68.9L56,69.2L55.3,69.5L54.5,69.9L53.8,70.3L53.1,70.7L52.4,71.2L51.7,71.7" stroke="#E0B400" stroke-width="3"/><path d="M57.7,71L51.7,71.7L55,66.7"/><circle cx="62" cy="84" r="3" fill="currentColor" stroke="none"/><text x="62" y="160" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">anticlockwise: +</text><text x="62" y="176" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">130°</text><path d="M174,84L220,84"/><path d="M214.6,81.5L220,84L214.6,86.5"/><path d="M174,84L203.6,119.2" class="u" stroke-width="3"/><path d="M202,113.4L203.6,119.2L198.1,116.7"/><path d="M190,84L190,84.9L189.9,85.7L189.8,86.6L189.6,87.5L189.4,88.3L189.2,89.1L188.8,90L188.5,90.8L188.1,91.5L187.7,92.3L187.2,93L186.7,93.7L186.1,94.4L185.6,95.1L184.9,95.7L184.3,96.3" stroke="#E0B400" stroke-width="3"/><path d="M189.8,93.9L184.3,96.3L186,90.5"/><circle cx="174" cy="84" r="3" fill="currentColor" stroke="none"/><text x="174" y="160" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">clockwise: −</text><text x="174" y="176" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">−50°</text><path d="M284,84L330,84"/><path d="M324.6,81.5L330,84L324.6,86.5"/><path d="M284,84L307,44.2" class="u" stroke-width="3"/><path d="M302.1,47.6L307,44.2L306.5,50.1"/><path d="M297,84L297,83.3L297,82.6L297,81.9L296.9,81.2L296.8,80.6L296.7,79.9L296.5,79.2L296.3,78.5L296,77.9L295.8,77.2L295.4,76.6L295.1,76L294.7,75.4L294.3,74.8L293.8,74.2L293.3,73.7L292.8,73.1L292.2,72.7L291.7,72.2L291.1,71.8L290.4,71.3L289.8,71L289.1,70.6L288.4,70.3L287.7,70.1L287,69.8L286.3,69.6L285.5,69.5L284.8,69.4L284,69.3L283.2,69.2L282.4,69.3L281.7,69.3L280.9,69.4L280.1,69.5L279.3,69.7L278.6,69.9L277.8,70.1L277.1,70.4L276.4,70.8L275.6,71.1L274.9,71.5L274.3,72L273.6,72.5L273,73L272.4,73.5L271.8,74.1L271.3,74.7L270.7,75.4L270.3,76.1L269.8,76.8L269.4,77.5L269,78.3L268.7,79L268.4,79.8L268.2,80.6L267.9,81.5L267.8,82.3L267.7,83.1L267.6,84L267.5,84.9L267.5,85.7L267.6,86.6L267.7,87.5L267.9,88.3L268,89.2L268.3,90L268.6,90.9L268.9,91.7L269.3,92.5L269.7,93.3L270.2,94.1L270.7,94.8L271.2,95.5L271.8,96.2L272.4,96.9L273,97.5L273.7,98.1L274.5,98.7L275.2,99.2L276,99.7L276.8,100.2L277.6,100.6L278.5,100.9L279.4,101.2L280.3,101.5L281.2,101.8L282.1,101.9L283.1,102.1L284,102.1L285,102.2L285.9,102.2L286.9,102.1L287.8,102L288.8,101.8L289.7,101.6L290.6,101.3L291.6,101L292.5,100.6L293.4,100.2L294.2,99.7L295.1,99.2L295.9,98.7L296.7,98.1L297.4,97.4L298.2,96.8L298.9,96L299.5,95.3L300.1,94.5L300.7,93.6L301.2,92.8L301.7,91.9L302.2,91L302.6,90L302.9,89.1L303.2,88.1L303.4,87.1L303.6,86.1L303.8,85L303.9,84L303.9,83L303.9,81.9L303.8,80.9L303.6,79.8L303.5,78.8L303.2,77.8L302.9,76.7L302.6,75.7L302.2,74.8L301.7,73.8L301.2,72.8L300.6,71.9L300,71L299.4,70.2L298.6,69.4L297.9,68.6L297.1,67.8L296.3,67.1L295.4,66.4L294.5,65.8" stroke="#E0B400" stroke-width="3"/><path d="M297.2,71.2L294.5,65.8L300.3,67.2"/><circle cx="284" cy="84" r="3" fill="currentColor" stroke="none"/><text x="284" y="160" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">a full turn and 60°</text><text x="284" y="176" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">420°</text><text x="118" y="99" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">initial side</text><text x="62" y="35" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">terminal side</text></svg>
<figcaption>The black ray stays, the coloured ray has turned. The gold arrow shows how.</figcaption>
</figure>

A ray starts on the **[[initial side|initial-side]]** and turns about the **[[vertex]]** to the **[[terminal side|terminal-side]]**. The angle tells how much it has turned and which way: anticlockwise is **positive**, clockwise **negative**.

So an angle can be larger than 360°. 420° and 60° end on the same ray, but the turns differ. Angles that differ by a whole number of full turns are called **[[coterminal|coterminal-angles]]**.

```ng-explain
id: turn-check
prompt: Name one positive and one negative angle that end where 75° ends. Through what angle does the minute hand turn in 20 minutes?
lines: 2
answer: 435° and −285° (add or take away 360°). The minute hand: −120°, because clocks turn clockwise.
```

**In one breath:** Size and direction of a turn: anticlockwise plus, clockwise minus.

## Degrees, minutes, seconds

*NCERT 3.2.1*

One full turn has 360 degrees. For finer work each degree is cut into 60 **[[minutes|arc-minute]]**, each minute into 60 **seconds**:

$$1^\circ=60',\qquad 1'=60''$$

The full Moon is about half a degree wide, $30'$. The sharpest human eye separates two lines about $1'$ apart.

```ng-fill
id: dms-fill
title: Minutes to fractions and back
cols: Minutes and seconds | Degrees
row: $12^\circ30'$ | [[$12.5^\circ$]]
row: $7^\circ15'$ | [[$7.25^\circ$]]
row: [[$22^\circ6'$]] | $22.1^\circ$
row: [[$1^\circ1'12''$]] | $1.02^\circ$
```

:::tip Sixty, not a hundred
40°20′ is $40\frac13$ degrees, not 40.2. Divide the minutes by 60 first.
:::

**In one breath:** Divide minutes by 60 to get a part of a degree.

## The radian: bend the radius

*NCERT 3.2.2, Fig 3.4*

360 is a human choice. The circle offers a unit of its own.

<figure class="fig" id="radian">
<svg viewBox="0 0 310 206" role="img" aria-label="A sector whose arc is as long as its radius: the angle is one radian" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="110" cy="112" r="84" stroke-opacity="0.35"/><path d="M110,112L194,112"/><path d="M110,112L155.4,41.3"/><path d="M194,112L193.9,107.6L193.5,103.2L193,98.8L192.1,94.4L191.1,90.1L189.8,85.9L188.4,81.7L186.7,77.7L184.8,73.7L182.6,69.8L180.3,66L177.8,62.4L175.1,58.9L172.2,55.6L169.2,52.4L165.9,49.3L162.6,46.5L159,43.8L155.4,41.3" stroke="#E0B400" stroke-width="5"/><circle cx="110" cy="112" r="3" fill="currentColor" stroke="none"/><path d="M130,112L130,110.9L129.9,109.9L129.8,108.9L129.6,107.8L129.3,106.8L129,105.8L128.7,104.8L128.3,103.8L127.8,102.9L127.3,102L126.7,101.1L126.1,100.2L125.5,99.4L124.8,98.6L124.1,97.8L123.3,97.1L122.5,96.4L121.7,95.8L120.8,95.2"/><text x="150" y="128" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">r</text><text x="122" y="66" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">r</text><text x="212" y="72" font-size="14" text-anchor="start" fill="currentColor" stroke="none">arc = r</text><text x="143" y="102" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1 rad</text><text x="212" y="172" font-size="12" text-anchor="start" fill="currentColor" stroke="none">about 57.3°</text></svg>
<figcaption>Bend the radius onto the circle. The angle it covers is 1 radian.</figcaption>
</figure>

:::formula One radian
The angle at the centre whose arc is as long as the radius is 1 **[[radian]]**.
:::

How many fit once round? The [[circumference]] is $2\pi r$, so exactly $2\pi$, about 6.28.

<figure class="fig" id="sixradii">
<svg viewBox="0 0 310 200" role="img" aria-label="Six arcs, each as long as the radius, almost fill the circle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="100" cy="100" r="78"/><path d="M100,100L178,100" stroke-width="1"/><path d="M178,98.6L177.8,94.5L177.4,90.3L176.8,86.2L175.9,82.1L174.8,78L173.6,74.1L172.1,70.1L170.4,66.3L168.5,62.6L166.3,59L164.1,55.5L161.6,52.1L158.9,48.9L156.1,45.8L153.1,42.9L150,40.1L146.7,37.5L143.3,35.1" stroke="#E0B400" stroke-width="5"/><text x="145.6" y="79.1" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M100,100L142.1,34.4" stroke-width="1"/><path d="M141,33.6L137.4,31.5L133.7,29.6L129.8,27.9L125.9,26.4L121.9,25.2L117.9,24.1L113.8,23.2L109.7,22.6L105.5,22.2L101.3,22L97.2,22.1L93,22.3L88.8,22.8L84.7,23.5L80.6,24.4L76.6,25.6L72.7,26.9L68.8,28.5" class="u" stroke-width="5"/><text x="103.7" y="52.1" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M100,100L67.5,29.1" stroke-width="1"/><path d="M66.3,29.7L62.6,31.6L59,33.7L55.5,36L52.1,38.4L48.9,41.1L45.8,43.9L42.9,46.9L40.1,50L37.5,53.3L35.1,56.7L32.9,60.3L30.8,63.9L29,67.7L27.4,71.5L26,75.5L24.7,79.5L23.8,83.5L23,87.6" stroke="#E0B400" stroke-width="5"/><text x="58.3" y="72.9" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M100,100L22.8,89" stroke-width="1"/><path d="M22.6,90.3L22.2,94.5L22,98.7L22.1,102.9L22.3,107L22.8,111.2L23.5,115.3L24.4,119.4L25.6,123.4L27,127.4L28.5,131.2L30.3,135L32.3,138.7L34.5,142.3L36.8,145.7L39.4,149.1L42.1,152.2L45,155.3L48,158.1" class="u" stroke-width="5"/><text x="51.3" y="122.2" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M100,100L49,159" stroke-width="1"/><path d="M50.1,159.9L53.3,162.5L56.8,164.9L60.3,167.1L63.9,169.2L67.7,171L71.6,172.6L75.5,174L79.5,175.3L83.6,176.2L87.7,177L91.8,177.6L96,177.9L100.2,178L104.3,177.9L108.5,177.5L112.7,177L116.8,176.2L120.8,175.2" stroke="#E0B400" stroke-width="5"/><text x="89" y="154.8" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">5</text><path d="M100,100L122.1,174.8" stroke-width="1"/><path d="M123.4,174.4L127.4,173L131.3,171.5L135,169.7L138.7,167.7L142.3,165.5L145.7,163.2L149.1,160.6L152.2,157.9L155.3,155L158.1,152L160.8,148.8L163.4,145.5L165.7,142L167.9,138.4L169.8,134.7L171.6,130.9L173.2,127.1L174.5,123.1" class="u" stroke-width="5"/><text x="136.9" y="140.7" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M100,100L174.9,121.8" stroke-width="1"/><text x="196" y="92" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">six radii fit,</text><text x="196" y="110" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">and 0.28 is left</text></svg>
<figcaption>Once round = 2π radians, about 6.28.</figcaption>
</figure>

```ng-video
id: video-radian
title: Introduction to radians | Unit circle definition of trig functions | Trigonometry | Khan Academy
youtube: https://www.youtube.com/watch?v=EnwWxMZVBeg
channel: Khan Academy
note: Then take a cup and a thread. Cut the thread as long as the radius, lay it along the rim and draw the angle.
```

```ng-explain
id: radian-check
prompt: Why is 1 radian a little less than 60°?
lines: 2
answer: At 60° the chord is as long as the radius. The arc bulges out, so it is longer. An arc of just one radius needs a slightly smaller angle.
```

**In one breath:** One radius of arc makes one radian; a full turn has 2π of them.

## From degrees to radians and back

*NCERT 3.2.4 · Examples 1, 2 · Exercise 3.1, Q 1, 2*

:::formula The bridge
$$\pi\text{ radian}=180^\circ$$

To radians: multiply by $\dfrac{\pi}{180}$

To degrees: multiply by $\dfrac{180}{\pi}$
:::

So 1 radian is about $57^\circ16'$, and $1^\circ$ is about 0.01746 radian.

<figure class="fig" id="degrad">
<svg viewBox="0 0 340 232" role="img" aria-label="A circle with the common angles in degrees and radians" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="165" cy="130" r="78"/><path d="M72,130L262,130" stroke-opacity="0.35"/><path d="M256.6,127.5L262,130L256.6,132.5"/><path d="M165,226L165,34" stroke-opacity="0.35"/><path d="M162.5,39.4L165,34L167.5,39.4"/><circle cx="232.5" cy="91" r="3.5" fill="#E0B400" stroke="none"/><path d="M165,130L232.5,91" stroke-opacity="0.35"/><text x="241.2" y="89" font-size="12" text-anchor="start" fill="currentColor" stroke="none">30° = π/6</text><circle cx="220.2" cy="74.8" r="3.5" fill="#E0B400" stroke="none"/><path d="M165,130L220.2,74.8" stroke-opacity="0.35"/><text x="227.2" y="70.8" font-size="12" text-anchor="start" fill="currentColor" stroke="none">45° = π/4</text><circle cx="204" cy="62.5" r="3.5" fill="#E0B400" stroke="none"/><path d="M165,130L204,62.5" stroke-opacity="0.35"/><text x="209" y="56.8" font-size="12" text-anchor="start" fill="currentColor" stroke="none">60° = π/3</text><circle cx="165" cy="52" r="3.5" fill="#E0B400" stroke="none"/><circle cx="87" cy="130" r="3.5" fill="#E0B400" stroke="none"/><circle cx="165" cy="208" r="3.5" fill="#E0B400" stroke="none"/><circle cx="243" cy="130" r="3.5" fill="#E0B400" stroke="none"/><text x="157" y="40" font-size="12" text-anchor="end" fill="currentColor" stroke="none">90° = π/2</text><text x="70" y="134" font-size="12" text-anchor="end" fill="currentColor" stroke="none">180° = π</text><text x="174" y="224" font-size="12" text-anchor="start" fill="currentColor" stroke="none">270° = 3π/2</text><text x="268" y="146" font-size="12" text-anchor="start" fill="currentColor" stroke="none">360° = 2π</text></svg>
<figcaption>Halves, thirds, quarters and sixths of π.</figcaption>
</figure>

:::skeleton Worked example: minutes first (2 marks)
*Write $-37^\circ30'$ in radians.*

$37^\circ30'=\dfrac{75}{2}$ degrees [1]

$$-\frac{75}2\times\frac\pi{180}=\boxed{-\frac{5\pi}{24}}$$ [1]
:::

```ng-numerical
id: num-to-degrees
title: Radians to degrees
question: How many degrees are $\dfrac{ {{k}}\pi}{12}$ radians?
var: k | 1 | 23 | 2
answer: 15*k
unit: °
dp: 0
tol: 0.1
step: Put 180° for $\pi$: $\dfrac{ {{k}}\times180}{12}=$ **{{15*k:0}}°**
```

:::tip No unit means radians
"sin 30" without the degree sign is the sine of 30 **radians**. That is why the calculator in puzzle 2 says −0.988. It was in the mode RAD.
:::

**In one breath:** π radians are 180°; put one in place of the other.

## Arc length: l = rθ

*NCERT 3.2.2 · Examples 3 to 5 · Exercise 3.1, Q 3 to 7*

<figure class="fig" id="arcs">
<svg viewBox="0 0 240 156" role="img" aria-label="Two arcs of the same angle; the outer one has twice the radius and twice the length" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M100,130L99.9,126.7L99.6,123.5L99.2,120.2L98.6,117L97.8,113.8L96.8,110.7L95.7,107.6L94.4,104.6L92.9,101.7L91.3,98.9L89.5,96.1L87.6,93.5L85.5,90.9L83.3,88.5L81,86.2L78.6,84" stroke="#E0B400" stroke-width="3"/><path d="M160,130L159.8,123.5L159.3,116.9L158.4,110.5L157.2,104L155.6,97.7L153.6,91.4L151.4,85.3L148.8,79.3L145.8,73.4L142.6,67.7L139,62.2L135.2,56.9L131.1,51.9L126.7,47L122,42.4L117.1,38.1" stroke="#E0B400" stroke-width="3"/><path d="M40,130L190,130"/><path d="M40,130L136.4,15.1"/><path d="M62,130L62,128.8L61.9,127.6L61.7,126.4L61.5,125.2L61.2,124.1L60.8,122.9L60.4,121.8L59.9,120.7L59.4,119.6L58.8,118.6L58.2,117.6L57.5,116.6L56.7,115.7L55.9,114.8L55,113.9L54.1,113.1"/><text x="70" y="122" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">θ</text><text x="70" y="147" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">r</text><text x="130" y="147" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">r</text><text x="107.1" y="98.7" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-style="italic">l</text><text x="157.8" y="75.1" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-style="italic">2l</text></svg>
<figcaption>Same angle, double radius, double arc.</figcaption>
</figure>

One radian cuts off one radius of arc, so $\theta$ radians cut off $\theta$ radii.

:::formula Arc length
$$l=r\,\theta,\qquad\theta=\frac lr$$
$\theta$ in **radians** only
:::

:::skeleton Worked example: a chord and its arc (3 marks)
*In a circle of radius 12 cm a [[chord]] is 12 cm long. How long is the smaller arc?*

Chord and two radii: an equilateral triangle [1]

$\theta=60^\circ=\dfrac\pi3$ [1]

$$l=12\times\frac\pi3=\boxed{4\pi\text{ cm}}$$ [1]
:::

Equal arcs in two circles: $r_1\theta_1=r_2\theta_2$. The larger circle has the smaller angle.

```ng-numerical
id: num-arc
title: How far does the tip travel?
question: A minute hand is {{r}} cm long. How far does its tip move in {{t}} minutes? (π = 3.14)
var: r | 5 | 15 | 1
var: t | 10 | 50 | 5
let: th = 2*3.14*t/60
answer: r*2*3.14*t/60
unit: cm
dp: 2
tol: 1
step: $\theta=\dfrac{ {{t}} }{60}\times2\pi={{th:3}}$ radian
step: $l=r\theta={{r}}\times{{th:3}}=$ **{{r*2*3.14*t/60:2}} cm**
```

**In one breath:** Arc = radius × angle in radians.

## Every real number is a walk

*NCERT 3.2.3, Fig 3.5*

On the **[[unit circle|unit-circle]]** $r=1$, so $l=\theta$: the length of the walk **is** the angle in radians.

<figure class="fig" id="wind">
<svg viewBox="0 0 330 220" role="img" aria-label="A number line touches the unit circle at A and is wound round it both ways" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="110" cy="110" r="62"/><path d="M172,14L172,206" stroke-width="1.2"/><path d="M168,172L176,172"/><text x="182" y="176" font-size="12" text-anchor="start" fill="currentColor" stroke="none">−1</text><path d="M168,110L176,110"/><text x="182" y="114" font-size="12" text-anchor="start" fill="currentColor" stroke="none">0</text><path d="M168,48L176,48"/><text x="182" y="52" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><circle cx="143.5" cy="57.8" r="4" fill="#E0B400" stroke="none"/><path d="M172,48L169,48.1L166.1,48.3L163.4,48.6L160.9,49.1L158.6,49.6L156.4,50.2L154.4,50.9L152.6,51.6L151,52.3L149.5,53.1L148.3,53.8L147.2,54.5L146.2,55.2L145.4,55.8L144.8,56.4L144.3,56.9L143.9,57.3L143.7,57.6L143.5,57.8L143.5,57.8" stroke-dasharray="4 4" stroke-opacity="0.6"/><circle cx="143.5" cy="162.2" r="4" class="uf" stroke="none"/><path d="M172,172L169,171.9L166.1,171.7L163.4,171.4L160.9,170.9L158.6,170.4L156.4,169.8L154.4,169.1L152.6,168.4L151,167.7L149.5,166.9L148.3,166.2L147.2,165.5L146.2,164.8L145.4,164.2L144.8,163.6L144.3,163.1L143.9,162.7L143.7,162.4L143.5,162.2L143.5,162.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M172,110L171.9,106.7L171.7,103.5L171.2,100.3L170.6,97L169.9,93.9L168.9,90.7L167.8,87.7L166.6,84.7L165.2,81.7L163.6,78.9L161.9,76.1L160,73.4L158,70.8L155.9,68.3L153.7,66L151.3,63.7L148.8,61.6L146.2,59.7L143.5,57.8" stroke="#E0B400" stroke-width="3"/><path d="M172,110L171.9,113.3L171.7,116.5L171.2,119.7L170.6,123L169.9,126.1L168.9,129.3L167.8,132.3L166.6,135.3L165.2,138.3L163.6,141.1L161.9,143.9L160,146.6L158,149.2L155.9,151.7L153.7,154L151.3,156.3L148.8,158.4L146.2,160.3L143.5,162.2" class="u" stroke-width="3"/><text x="110" y="114" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">O</text><text x="164" y="114" font-size="12" text-anchor="end" fill="currentColor" stroke="none">A</text><text x="208" y="46" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">+ : anticlockwise</text><text x="208" y="182" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">− : clockwise</text></svg>
<figcaption>Wind the number line round the unit circle: 1 lands 1 radian up.</figcaption>
</figure>

Think of the number line as a thread fixed at $A$. Wind the positive half round anticlockwise and the negative half clockwise. Then every real number has its point on the circle: 0 stays at $A$, $\pi$ lands opposite, and $2\pi$ is back at $A$.

So $\sin$ needs no triangle any more. It takes a **real number**: it is a function like those of Chapter 2.

```ng-explain
id: wind-check
prompt: In which quadrant does the number 2 land? And 4? And −1?
lines: 2
answer: π/2 ≈ 1.57, π ≈ 3.14, 3π/2 ≈ 4.71. So 2 is in II, 4 in III and −1 in IV.
```

**In one breath:** Wind the number line round the circle: every number gets a point.

## Sine and cosine of any number

*NCERT 3.3, Fig 3.6*

```ng-figure
id: point
title: Where are you after walking x?
svg:
<svg viewBox="0 0 310 226" role="img" aria-label="Unit circle: after an arc x from A the point P has the height sin x and the distance across cos x" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24,118L248,118" stroke-opacity="0.35"/><path d="M242.6,115.5L248,118L242.6,120.5"/><path d="M130,222L130,12" stroke-opacity="0.35"/><path d="M127.5,17.4L130,12L132.5,17.4"/><circle cx="130" cy="118" r="88"/><path d="M218,118L217.9,113.2L217.5,108.4L216.8,103.7L215.9,99L214.7,94.3L213.3,89.7L211.7,85.2L209.8,80.8L207.6,76.5L205.2,72.3L202.6,68.3L199.8,64.4L196.8,60.7L193.6,57.1L190.2,53.8L186.6,50.6" stroke-width="4.5"/><path d="M130,118L186.6,50.6"/><path d="M186.6,118L186.6,50.6" stroke="#E0B400" stroke-width="3"/><path d="M130,118L186.6,118" class="u" stroke-width="3"/><path d="M179.6,118L179.6,111L186.6,111" stroke-width="1"/><circle cx="186.6" cy="50.6" r="4.5" fill="currentColor" stroke="none"/><text x="195.6" y="44.6" font-size="13" text-anchor="start" fill="currentColor" stroke="none">P (cos x, sin x)</text><text x="179.6" y="111" font-size="12" text-anchor="end" fill="currentColor" stroke="none">sin x</text><text x="150" y="145" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">cos x</text><text x="214" y="66" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-style="italic">x</text><text x="144" y="76" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="226" y="134" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="122" y="133" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">O</text></svg>
caption: P has the coordinates (cos x, sin x). Always across first, then up.
part: 186, 84 | sin x | The height of P above the axis. Below the axis it is negative.
part: 141, 118 | cos x | How far across P is. Left of O it is negative.
part: 215, 95 | The walk x | The length of the arc from A to P, which is the angle in radians.
```

:::formula Definition on the unit circle
$$P=(\cos x,\ \sin x)$$
:::

In the first [[quadrant]] this is the old triangle: its [[hypotenuse]] is 1, so the [[sine]], opposite ÷ hypotenuse, is simply the height.

$P$ never leaves the circle. So both numbers stay between −1 and 1, and a sine of 1.2 is impossible.

```ng-video
id: video-unit-circle
title: Unit circle | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=4g7fIpYwsj8
channel: Khan Academy India - English
note: Draw the circle with him and read off cos and sin at each quarter turn.
```

```ng-mnemonic
id: mn-cos-sin-order
title: Which comes first, cos or sin?
trick: **C** before **S**, like **x** before **y**: first **C**ross, then **S**tand up.
meaning: The first coordinate is the cosine: go across.
meaning: The second coordinate is the sine: go up.
prompt: P on the unit circle is (?, ?). Which coordinate is the cosine?
```

```ng-draw
id: draw-point
title: Draw the picture of sine and cosine
svg: ref: notes#point
time: 4
```

**In one breath:** P = (cos x, sin x): across, then up.

## Quarter turns, and where they vanish

*NCERT 3.3, quadrantal angles*

<figure class="fig" id="quarter">
<svg viewBox="0 0 320 206" role="img" aria-label="The four points where the unit circle meets the axes with their coordinates" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M72,104L260,104" stroke-opacity="0.35"/><path d="M254.6,101.5L260,104L254.6,106.5"/><path d="M160,190L160,16" stroke-opacity="0.35"/><path d="M157.5,21.4L160,16L162.5,21.4"/><circle cx="160" cy="104" r="70"/><circle cx="230" cy="104" r="4.5" fill="#E0B400" stroke="none"/><text x="238" y="98" font-size="13" text-anchor="start" fill="currentColor" stroke="none">(1, 0)</text><circle cx="160" cy="34" r="4.5" fill="#E0B400" stroke="none"/><text x="170" y="26" font-size="13" text-anchor="start" fill="currentColor" stroke="none">(0, 1)</text><circle cx="90" cy="104" r="4.5" fill="#E0B400" stroke="none"/><text x="82" y="98" font-size="13" text-anchor="end" fill="currentColor" stroke="none">(−1, 0)</text><circle cx="160" cy="174" r="4.5" fill="#E0B400" stroke="none"/><text x="170" y="190" font-size="13" text-anchor="start" fill="currentColor" stroke="none">(0, −1)</text><text x="238" y="120" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">x = 0, 2π</text><text x="150" y="26" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">π/2</text><text x="82" y="120" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">π</text><text x="150" y="190" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">3π/2</text></svg>
<figcaption>Quarter turns: read cos first, then sin.</figcaption>
</figure>

Multiples of $\dfrac\pi2$ are **[[quadrantal angles|quadrantal-angle]]**. You need no table: go to the point and read. $\cos\pi=-1$, $\sin\dfrac{3\pi}2=-1$.

:::formula Zeros
$\sin x=0$ exactly for $x=n\pi$

$\cos x=0$ exactly for $x=(2n+1)\dfrac\pi2$

$n$ any integer
:::

The sine is 0 on the horizontal axis, the cosine on the vertical one.

```ng-fill
id: quarter-fill
title: Read the point
cols: x | cos x | sin x
row: $0$ | [[1]] | [[0]]
row: $\frac\pi2$ | [[0]] | [[1]]
row: $\pi$ | [[−1]] | [[0]]
row: $\frac{3\pi}2$ | [[0]] | [[−1]]
row: $-\frac\pi2$ | [[0]] | [[−1]]
```

**In one breath:** Sine is zero at nπ, cosine at odd multiples of π/2.

## The values you must own

*NCERT 3.3, table*

<figure class="fig" id="special">
<svg viewBox="0 0 324 146" role="img" aria-label="Three right triangles with hypotenuse 1 and angles 30, 45 and 60 degrees" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10,100L77.5,61"/><path d="M10,100L77.5,100" class="u" stroke-width="3"/><path d="M77.5,100L77.5,61" stroke="#E0B400" stroke-width="3"/><path d="M70.5,100L70.5,93L77.5,93" stroke-width="1"/><text x="43.8" y="118" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">√3/2</text><text x="83.5" y="84.5" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">1/2</text><text x="36.8" y="75.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M26,100L26,99.2L25.9,98.3L25.8,97.5L25.7,96.7L25.5,95.9L25.2,95.1L24.9,94.3L24.6,93.5L24.3,92.7L23.9,92"/><text x="43.8" y="138" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">30° = π/6</text><path d="M120,100L175.2,44.8"/><path d="M120,100L175.2,100" class="u" stroke-width="3"/><path d="M175.2,100L175.2,44.8" stroke="#E0B400" stroke-width="3"/><path d="M168.2,100L168.2,93L175.2,93" stroke-width="1"/><text x="147.6" y="118" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">1/√2</text><text x="181.2" y="76.4" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">1/√2</text><text x="140.6" y="67.4" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M136,100L136,99.2L135.9,98.3L135.8,97.5L135.7,96.7L135.5,95.9L135.2,95.1L134.9,94.3L134.6,93.5L134.3,92.7L133.9,92L133.4,91.3L132.9,90.6L132.4,89.9L131.9,89.3L131.3,88.7"/><text x="147.6" y="138" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">45° = π/4</text><path d="M236,100L275,32.5"/><path d="M236,100L275,100" class="u" stroke-width="3"/><path d="M275,100L275,32.5" stroke="#E0B400" stroke-width="3"/><path d="M268,100L268,93L275,93" stroke-width="1"/><text x="255.5" y="118" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">1/2</text><text x="281" y="70.2" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">√3/2</text><text x="248.5" y="61.2" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M252,100L252,99.2L251.9,98.3L251.8,97.5L251.7,96.7L251.5,95.9L251.2,95.1L250.9,94.3L250.6,93.5L250.3,92.7L249.9,92L249.4,91.3L248.9,90.6L248.4,89.9L247.9,89.3L247.3,88.7L246.7,88.1L246.1,87.6L245.4,87.1L244.7,86.6L244,86.1"/><text x="255.5" y="138" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">60° = π/3</text></svg>
<figcaption>Hypotenuse 1 each time. Gold: sine. Colour: cosine.</figcaption>
</figure>

Half an equilateral triangle gives 30° and 60°, half a square gives 45°.

```ng-fill
id: values-fill
title: Heights that grow like square roots
cols: x | sin x | cos x
row: $\frac\pi6$ | [[$\frac12$]] | [[$\frac{\sqrt3}2$]]
row: $\frac\pi4$ | [[$\frac1{\sqrt2}$]] | [[$\frac1{\sqrt2}$]]
row: $\frac\pi3$ | [[$\frac{\sqrt3}2$]] | [[$\frac12$]]
```

```ng-mnemonic
id: mn-roots
title: The sine table in one line
trick: $\frac{\sqrt0}2,\ \frac{\sqrt1}2,\ \frac{\sqrt2}2,\ \frac{\sqrt3}2,\ \frac{\sqrt4}2$
meaning: Count 0, 1, 2, 3, 4 under the root, always over 2: the sines of 0°, 30°, 45°, 60°, 90°.
meaning: Read it backwards for the cosines.
prompt: Which pattern of roots gives the sines of 0°, 30°, 45°, 60°, 90°?
```

Puzzle 3 is settled as well: $\sin30^\circ=0.5$, but $\sin60^\circ$ is about 0.87, not 1.

<figure class="fig" id="notadd">
<svg viewBox="0 0 330 164" role="img" aria-label="Heights at 30 and 60 degrees: twice the first is more than the second" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12,140L150,140" stroke-opacity="0.35"/><path d="M144.6,137.5L150,140L144.6,142.5"/><path d="M130,140L129.8,134.2L129.4,128.5L128.6,122.8L127.6,117.1L126.3,111.5L124.6,106L122.7,100.6L120.5,95.3L118,90.1L115.3,85L112.3,80.1L109,75.3L105.5,70.8L101.7,66.4L97.8,62.2L93.6,58.3L89.2,54.5L84.7,51L79.9,47.7L75,44.7L69.9,42L64.7,39.5L59.4,37.3L54,35.4L48.5,33.7L42.9,32.4L37.2,31.4L31.5,30.6L25.8,30.2L20,30" stroke-opacity="0.35"/><path d="M20,140L115.3,85"/><path d="M115.3,140L115.3,85" stroke="#E0B400" stroke-width="3"/><circle cx="115.3" cy="85" r="3.5" fill="currentColor" stroke="none"/><path d="M20,140L75,44.7"/><path d="M75,140L75,44.7" stroke="#E0B400" stroke-width="3"/><circle cx="75" cy="44.7" r="3.5" fill="currentColor" stroke="none"/><text x="134" y="122" font-size="12" text-anchor="start" fill="currentColor" stroke="none">0.5</text><text x="84" y="80" font-size="12" text-anchor="start" fill="currentColor" stroke="none">0.87</text><text x="60" y="135" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">30°</text><path d="M190,140L320,140"/><rect x="206" y="85" width="22" height="55" fill="#E0B400" stroke="none"/><rect x="206" y="29" width="22" height="55" fill="#E0B400" fill-opacity="0.5" stroke="none"/><rect x="268" y="44.7" width="22" height="95.3" fill="#E0B400" stroke="none"/><text x="217" y="156" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">2 × sin 30°</text><text x="281" y="156" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">sin 60°</text><text x="217" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="281" y="38" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">0.87</text></svg>
<figcaption>Double the angle, but not double the height.</figcaption>
</figure>

**In one breath:** √0, √1, √2, √3, √4, each over 2.

## The other four functions

*NCERT 3.3*

<figure class="fig" id="tanline">
<svg viewBox="0 0 240 176" role="img" aria-label="Unit circle quarter with the tangent line at A: it cuts off the length tan x" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M52,150L232,150" stroke-opacity="0.35"/><path d="M226.6,147.5L232,150L226.6,152.5"/><path d="M70,166L70,22" stroke-opacity="0.35"/><path d="M67.5,27.4L70,22L72.5,27.4"/><path d="M170,150L169.9,144.8L169.5,139.5L168.8,134.4L167.8,129.2L166.6,124.1L165.1,119.1L163.4,114.2L161.4,109.3L159.1,104.6L156.6,100L153.9,95.5L150.9,91.2L147.7,87.1L144.3,83.1L140.7,79.3L136.9,75.7L132.9,72.3L128.8,69.1L124.5,66.1L120,63.4L115.4,60.9L110.7,58.6L105.8,56.6L100.9,54.9L95.9,53.4L90.8,52.2L85.6,51.2L80.5,50.5L75.2,50.1L70,50"/><path d="M70,150L170,71.9"/><path d="M148.8,150L148.8,88.4" stroke="#E0B400" stroke-width="3"/><path d="M170,24L170,162" stroke-width="1"/><path d="M70,150L148.8,150" class="u" stroke-width="3"/><path d="M170,150L170,71.9" stroke-width="4"/><text x="142.8" y="125" font-size="12" text-anchor="end" fill="currentColor" stroke="none">sin x</text><text x="105" y="167" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">cos x</text><text x="178" y="112" font-size="13" text-anchor="start" fill="currentColor" stroke="none">tan x</text><text x="182" y="164" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="62" y="164" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">O</text><text x="106" y="100" font-size="12" text-anchor="end" fill="currentColor" stroke="none">sec x</text><circle cx="148.8" cy="88.4" r="4" fill="currentColor" stroke="none"/><circle cx="170" cy="71.9" r="4" fill="currentColor" stroke="none"/></svg>
<figcaption>tan x sits on the tangent line at A. The slanted length to it is sec x.</figcaption>
</figure>

:::formula Built from sine and cosine
$$\tan x=\frac{\sin x}{\cos x}\qquad\cot x=\frac{\cos x}{\sin x}$$

$$\sec x=\frac1{\cos x}\qquad\operatorname{cosec}x=\frac1{\sin x}$$
:::

Each fails where its denominator is 0: $\tan$ and $\sec$ at $(2n+1)\dfrac\pi2$, $\cot$ and $\operatorname{cosec}$ at $n\pi$.

The [[tangent]] line at $A$ carries tan x; the **[[secant]]** cuts through the circle to reach it. **Co-** means "of the complement": the [[cosine]] is the sine of $90^\circ-x$.

:::tip Sec goes with cos
The two **c** words do not belong together: sec is 1/cos, **co**sec is 1/sin. One "co" in each pair.
:::

```ng-explain
id: four-check
prompt: sin x = 0.6 and cos x = −0.8. Find the other four.
lines: 2
answer: tan x = −0.75, cot x = −4/3, sec x = −1.25, cosec x = 5/3.
```

**In one breath:** tan is sine over cosine; cot, sec and cosec are the three reciprocals.

## Three identities from one circle

*NCERT 3.3*

$P$ is at distance 1 from the centre. By Pythagoras

$$\cos^2x+\sin^2x=1$$

Divide by $\cos^2x$, then by $\sin^2x$ instead:

:::formula Pythagorean identities
$$\begin{aligned}\sin^2x+\cos^2x&=1\\1+\tan^2x&=\sec^2x\\1+\cot^2x&=\operatorname{cosec}^2x\end{aligned}$$
:::

An **[[identity]]** holds for **every** $x$ for which both sides have a value.

```ng-explain
id: pyth-check
prompt: Simplify (sec x − tan x)(sec x + tan x). If sec x + tan x = 3, find sec x.
lines: 3
answer: It is sec²x − tan²x = 1. So sec x − tan x = 1/3. Adding: 2 sec x = 10/3, sec x = 5/3.
```

**In one breath:** Divide sin² + cos² = 1 by cos² or by sin².

## Signs in the four quadrants

*NCERT 3.3.1, table*

<figure class="fig" id="signs">
<svg viewBox="0 0 340 208" role="img" aria-label="Four quadrants with the functions that are positive in each" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,104L310,104" stroke-opacity="0.35"/><path d="M304.6,101.5L310,104L304.6,106.5"/><path d="M170,200L170,8" stroke-opacity="0.35"/><path d="M167.5,13.4L170,8L172.5,13.4"/><circle cx="170" cy="104" r="62" stroke-opacity="0.35"/><text x="242" y="62" font-size="26" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="242" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">all +</text><text x="294" y="32" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">I</text><text x="98" y="62" font-size="26" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">S</text><text x="98" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">sin, cosec +</text><text x="46" y="32" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">II</text><text x="98" y="146" font-size="26" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">T</text><text x="98" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">tan, cot +</text><text x="46" y="182" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">III</text><text x="242" y="146" font-size="26" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><text x="242" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">cos, sec +</text><text x="294" y="182" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">IV</text></svg>
<figcaption>What is positive where? Everything not named is negative.</figcaption>
</figure>

Do not learn a table of 24 signs. Look at the point: right or left (cos), above or below (sin). tan is their quotient: plus where the signs agree.

```ng-mnemonic
id: mn-astc
title: What is positive where?
trick: **A**dd **S**ugar **T**o **C**offee
meaning: Quadrant I: **A**ll. II: **S**ine. III: **T**an. IV: **C**os.
meaning: The reciprocal always goes with its partner: cosec with sin, sec with cos, cot with tan.
prompt: Which functions are positive in quadrants I, II, III, IV?
```

```ng-video
id: video-signs
title: Sign of trigonometric functions | Trigonometric Functions | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=wk-YlhE5c7Q
channel: Khan Academy India - English
note: Pause before each answer and say left or right, above or below.
```

```ng-explain
id: sign-check
prompt: Where does x lie if tan x > 0 and sin x < 0? What is the sign of cos 200° and of sec 300°?
lines: 2
answer: Quadrant III. cos 200° is negative (III), sec 300° is positive (IV).
```

**In one breath:** Right means cos plus, above means sin plus.

## Walk backwards: −x

*NCERT 3.3.1, Fig 3.7*

<figure class="fig" id="mirror">
<svg viewBox="0 0 270 206" role="img" aria-label="The points for x and minus x are mirror images in the x axis" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24,104L228,104" stroke-opacity="0.35"/><path d="M222.6,101.5L228,104L222.6,106.5"/><path d="M120,198L120,8" stroke-opacity="0.35"/><path d="M117.5,13.4L120,8L122.5,13.4"/><circle cx="120" cy="104" r="78"/><path d="M120,104L181.5,56"/><path d="M120,104L181.5,152"/><path d="M181.5,104L181.5,56" stroke="#E0B400" stroke-width="3"/><path d="M181.5,104L181.5,152" stroke="#E0B400" stroke-width="3" stroke-dasharray="5 4"/><path d="M120,104L181.5,104" class="u" stroke-width="3"/><path d="M146,104L146,102.6L145.8,101.1L145.6,99.7L145.4,98.3L145,96.9L144.6,95.5L144.1,94.2L143.5,92.9L142.8,91.6L142.1,90.4L141.3,89.1L140.5,88"/><path d="M141,94L140.5,88L145.4,91.4"/><path d="M146,104L146,105.4L145.8,106.9L145.6,108.3L145.4,109.7L145,111.1L144.6,112.5L144.1,113.8L143.5,115.1L142.8,116.4L142.1,117.6L141.3,118.9L140.5,120"/><path d="M145.4,116.6L140.5,120L141,114"/><circle cx="181.5" cy="56" r="4" fill="currentColor" stroke="none"/><circle cx="181.5" cy="152" r="4" fill="currentColor" stroke="none"/><text x="189.5" y="54" font-size="13" text-anchor="start" fill="currentColor" stroke="none">(a, b)</text><text x="189.5" y="162" font-size="13" text-anchor="start" fill="currentColor" stroke="none">(a, −b)</text><text x="155" y="96" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="156" y="122" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">−x</text></svg>
<figcaption>x and −x: same across, opposite height.</figcaption>
</figure>

:::formula Negative numbers
$$\begin{aligned}\cos(-x)&=\cos x\\\sin(-x)&=-\sin x\\\tan(-x)&=-\tan x\end{aligned}$$
:::

The cosine does not notice the minus sign. It is an [[even function|even-function]], sine and tangent are [[odd|odd-function]].

```ng-explain
id: minus-check
prompt: Find sin(−π/6), cos(−π/3) and tan(−π/4).
lines: 2
answer: −1/2, 1/2, −1.
```

**In one breath:** cos swallows the minus, sin and tan pass it on.

## Once round changes nothing

*NCERT 3.3 · Examples 8, 9 · Exercise 3.2, Q 6 to 10*

After $2\pi$ you stand on the same point:

:::formula Full turns
$\sin(2n\pi+x)=\sin x$

$\cos(2n\pi+x)=\cos x$

$n$ any integer
:::

So first throw away full turns.

:::skeleton Worked example: large and negative angles (3 marks)
*Find $\cos\dfrac{25\pi}{4}$ and $\operatorname{cosec}(-690^\circ)$.*

$\dfrac{25\pi}4=6\pi+\dfrac\pi4$, so the cosine is $\dfrac1{\sqrt2}$ [1½]

$-690^\circ+2\times360^\circ=30^\circ$, so $\operatorname{cosec}30^\circ=2$ [1½]
:::

:::tip Even multiples only
A full turn is $2\pi$. $\frac{25\pi}4=6\pi+\frac\pi4$ is useful, but $5\pi+\frac{5\pi}4$ is not: $5\pi$ is no whole number of turns. For tan and cot multiples of $\pi$ may go.
:::

```ng-explain
id: turns-check
prompt: Find sin 1125°, tan(13π/3) and cos(−11π).
lines: 2
answer: 1125° = 3 × 360° + 45°: 1/√2. 13π/3 = 4π + π/3: √3. −11π + 12π = π: −1.
```

**In one breath:** Add or remove full turns until the angle is familiar.

## One value given, find the others

*NCERT Examples 6, 7 · Exercise 3.2, Q 1 to 5*

<figure class="fig" id="choice">
<svg viewBox="0 0 270 216" role="img" aria-label="Two points of the unit circle have the same cosine minus 12 over 13. The quadrant decides" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M36,104L236,104" stroke-opacity="0.35"/><path d="M230.6,101.5L236,104L230.6,106.5"/><path d="M130,196L130,10" stroke-opacity="0.35"/><path d="M127.5,15.4L130,10L132.5,15.4"/><circle cx="130" cy="104" r="76"/><path d="M59.8,14L59.8,196" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M130,104L59.8,74.8" stroke-opacity="0.35"/><path d="M130,104L59.8,133.2"/><path d="M130,104L59.8,104" class="u" stroke-width="3"/><path d="M59.8,104L59.8,133.2" stroke="#E0B400" stroke-width="3"/><circle cx="59.8" cy="74.8" r="4" fill="currentColor" stroke="none"/><circle cx="59.8" cy="133.2" r="5" fill="#E0B400" stroke="none"/><text x="49.8" y="68.8" font-size="12" text-anchor="end" fill="currentColor" stroke="none">II: sin +</text><text x="49.8" y="147.2" font-size="12" text-anchor="end" fill="currentColor" stroke="none">III: sin −</text><text x="66" y="211" font-size="12" text-anchor="start" fill="currentColor" stroke="none">cos x = −12/13</text><text x="108" y="140" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text></svg>
<figcaption>Two points have this cosine. The quadrant picks one.</figcaption>
</figure>

One value leaves two points. The quadrant tells which one, that is, **which sign to take after the root**.

:::skeleton Worked example: five from one (3 marks)
*$\cos x=-\dfrac{12}{13}$ and $x$ lies in quadrant III.*

$\sin^2x=1-\dfrac{144}{169}=\dfrac{25}{169}$ [1]

Quadrant III: sine negative, $\sin x=-\dfrac5{13}$ [½]

$\tan x=\dfrac5{12}$, $\ \cot x=\dfrac{12}5$ [½]

$\sec x=-\dfrac{13}{12}$, $\ \operatorname{cosec}x=-\dfrac{13}5$ [1]
:::

If tan is given, take these in order:

$$\begin{aligned}\sec^2x&=1+\tan^2x\\\cos x&=\frac1{\sec x}\\\sin x&=\tan x\cos x\end{aligned}$$

```ng-explain
id: five-check
prompt: tan x = −3/4 and x lies in quadrant II. Find sec x, cos x and sin x.
lines: 3
answer: sec²x = 1 + 9/16 = 25/16. In II sec x = −5/4, cos x = −4/5, sin x = (−3/4)(−4/5) = 3/5.
```

**In one breath:** Identity gives the size, quadrant gives the sign.

## Unroll the circle: the sine curve

*NCERT 3.3.2, Fig 3.8*

Put the length of the walk on the x-axis and the height of the point above it.

```ng-steps
id: unroll
title: From the circle to the curve
svg:
<svg viewBox="0 0 346 146" role="img" aria-label="The height of a point walking round the unit circle, carried over to a graph" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="62" cy="82" r="46"/><path d="M8,82L118,82" stroke-opacity="0.35"/><path d="M112.6,79.5L118,82L112.6,84.5"/><path d="M118,82L330,82" stroke-opacity="0.35"/><path d="M324.6,79.5L330,82L324.6,84.5"/><path d="M124,30L124,134" stroke-opacity="0.35"/><path d="M172.7,79L172.7,85"/><text x="172.7" y="97" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π/2</text><path d="M221.4,79L221.4,85"/><text x="230.4" y="76" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π</text><path d="M270.1,79L270.1,85"/><text x="270.1" y="76" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3π/2</text><path d="M318.8,79L318.8,85"/><text x="327.8" y="76" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2π</text><g data-step="1"><path d="M108,82L107.9,79.6L107.7,77.2L107.4,74.8L107,72.4L106.4,70.1L105.7,67.8L104.9,65.5L104,63.3L103,61.1L101.8,59" stroke-width="4"/><path d="M101.8,82L101.8,59" stroke="#E0B400" stroke-width="3"/><circle cx="101.8" cy="59" r="4" fill="currentColor" stroke="none"/><path d="M101.8,59L140.2,59" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M140.2,82L140.2,59" stroke="#E0B400" stroke-width="3"/><path d="M124,82L124.8,80.8L125.6,79.6L126.4,78.4L127.2,77.2L128.1,76L128.9,74.8L129.7,73.6L130.5,72.4L131.3,71.3L132.1,70.1L132.9,68.9L133.7,67.8L134.6,66.6L135.4,65.5L136.2,64.4L137,63.3L137.8,62.2L138.6,61.1L139.4,60.1L140.2,59" stroke="#E0B400" stroke-width="2.6"/></g><g data-step="2"><path d="M101.8,59L100.6,56.9L99.2,55L97.7,53.1L96.2,51.2L94.5,49.5L92.8,47.8L90.9,46.3L89,44.8L87.1,43.4L85,42.2L82.9,41L80.7,40L78.5,39.1L76.2,38.3L73.9,37.6L71.6,37L69.2,36.6L66.8,36.3L64.4,36.1L62,36" stroke-width="4"/><path d="M62,82L62,36" stroke="#E0B400" stroke-width="3"/><circle cx="62" cy="36" r="4" fill="currentColor" stroke="none"/><path d="M62,36L172.7,36" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M172.7,82L172.7,36" stroke="#E0B400" stroke-width="3"/><path d="M140.2,59L141.9,56.9L143.5,55L145.1,53.1L146.7,51.2L148.3,49.5L150,47.8L151.6,46.3L153.2,44.8L154.8,43.4L156.5,42.2L158.1,41L159.7,40L161.3,39.1L163,38.3L164.6,37.6L166.2,37L167.8,36.6L169.4,36.3L171.1,36.1L172.7,36" stroke="#E0B400" stroke-width="2.6"/></g><g data-step="3"><path d="M62,36L59.6,36.1L57.2,36.3L54.8,36.6L52.4,37L50.1,37.6L47.8,38.3L45.5,39.1L43.3,40L41.1,41L39,42.2L36.9,43.4L35,44.8L33.1,46.3L31.2,47.8L29.5,49.5L27.8,51.2L26.3,53.1L24.8,55L23.4,56.9L22.2,59L21,61.1L20,63.3L19.1,65.5L18.3,67.8L17.6,70.1L17,72.4L16.6,74.8L16.3,77.2L16.1,79.6L16,82" stroke-width="4"/><path d="M22.2,82L22.2,59" stroke="#E0B400" stroke-width="3"/><circle cx="22.2" cy="59" r="4" fill="currentColor" stroke="none"/><path d="M22.2,59L205.2,59" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M205.2,82L205.2,59" stroke="#E0B400" stroke-width="3"/><path d="M172.7,36L175.1,36.1L177.6,36.6L180,37.3L182.4,38.3L184.9,39.5L187.3,41L189.7,42.8L192.2,44.8L194.6,47L197,49.5L199.5,52.1L201.9,55L204.3,58L206.8,61.1L209.2,64.4L211.7,67.8L214.1,71.3L216.5,74.8L219,78.4L221.4,82" stroke="#E0B400" stroke-width="2.6"/></g><g data-step="4"><path d="M16,82L16.1,84.4L16.3,86.8L16.6,89.2L17,91.6L17.6,93.9L18.3,96.2L19.1,98.5L20,100.7L21,102.9L22.2,105L23.4,107.1L24.8,109L26.3,110.9L27.8,112.8L29.5,114.5L31.2,116.2L33.1,117.7L35,119.2L36.9,120.6L39,121.8L41.1,123L43.3,124L45.5,124.9L47.8,125.7L50.1,126.4L52.4,127L54.8,127.4L57.2,127.7L59.6,127.9L62,128L64.4,127.9L66.8,127.7L69.2,127.4L71.6,127L73.9,126.4L76.2,125.7L78.5,124.9L80.7,124L82.9,123L85,121.8L87.1,120.6L89,119.2L90.9,117.7L92.8,116.2L94.5,114.5L96.2,112.8L97.7,110.9L99.2,109L100.6,107.1L101.8,105L103,102.9L104,100.7L104.9,98.5L105.7,96.2L106.4,93.9L107,91.6L107.4,89.2L107.7,86.8L107.9,84.4L108,82" stroke-width="4"/><path d="M62,82L62,128" stroke="#E0B400" stroke-width="3"/><circle cx="62" cy="128" r="4" fill="currentColor" stroke="none"/><path d="M62,128L270.1,128" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M270.1,82L270.1,128" stroke="#E0B400" stroke-width="3"/><path d="M221.4,82L226.3,89.2L231.1,96.2L236,102.9L240.9,109L245.7,114.5L250.6,119.2L255.5,123L260.3,125.7L265.2,127.4L270.1,128L275,127.4L279.8,125.7L284.7,123L289.6,119.2L294.4,114.5L299.3,109L304.2,102.9L309,96.2L313.9,89.2L318.8,82" stroke="#E0B400" stroke-width="2.6"/></g></svg>
step: After $\frac\pi6$ the height is already **half** of the greatest.
step: At $\frac\pi2$ the point is at the top: height 1.
step: On the way down the same heights return in reverse order. At $\pi$ the height is 0.
step: Below the axis everything repeats with a minus sign, down to −1 at $\frac{3\pi}2$.
```

<figure class="fig" id="sinegraph">
<svg viewBox="0 0 350 128" role="img" aria-label="The sine curve over two full turns" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18,70L339.6,70" stroke-opacity="0.35"/><path d="M334.2,67.5L339.6,70L334.2,72.5"/><path d="M24,118L24,20" stroke-opacity="0.35"/><path d="M21.5,25.4L24,20L26.5,25.4"/><path d="M61.7,67L61.7,73"/><text x="61.7" y="86" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π/2</text><path d="M99.4,67L99.4,73"/><text x="110.4" y="64" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π</text><path d="M137.1,67L137.1,73"/><text x="137.1" y="62" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3π/2</text><path d="M174.8,67L174.8,73"/><text x="186.8" y="86" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2π</text><path d="M250.2,67L250.2,73"/><text x="262.2" y="64" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3π</text><path d="M325.6,67L325.6,73"/><text x="327.6" y="62" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4π</text><path d="M21,28L27,28"/><text x="18" y="32" font-size="11" text-anchor="end" fill="currentColor" stroke="none">1</text><path d="M21,112L27,112"/><text x="18" y="116" font-size="11" text-anchor="end" fill="currentColor" stroke="none">−1</text><path d="M24,70L26.5,65.6L29,61.3L31.5,57L34.1,52.9L36.6,49L39.1,45.3L41.6,41.9L44.1,38.8L46.6,36L49.1,33.6L51.6,31.6L54.2,30.1L56.7,28.9L59.2,28.2L61.7,28L64.2,28.2L66.7,28.9L69.2,30.1L71.8,31.6L74.3,33.6L76.8,36L79.3,38.8L81.8,41.9L84.3,45.3L86.8,49L89.3,52.9L91.9,57L94.4,61.3L96.9,65.6L99.4,70L101.9,74.4L104.4,78.7L106.9,83L109.5,87.1L112,91L114.5,94.7L117,98.1L119.5,101.2L122,104L124.5,106.4L127,108.4L129.6,109.9L132.1,111.1L134.6,111.8L137.1,112L139.6,111.8L142.1,111.1L144.6,109.9L147.2,108.4L149.7,106.4L152.2,104L154.7,101.2L157.2,98.1L159.7,94.7L162.2,91L164.7,87.1L167.3,83L169.8,78.7L172.3,74.4L174.8,70L177.3,65.6L179.8,61.3L182.3,57L184.8,52.9L187.4,49L189.9,45.3L192.4,41.9L194.9,38.8L197.4,36L199.9,33.6L202.4,31.6L205,30.1L207.5,28.9L210,28.2L212.5,28L215,28.2L217.5,28.9L220,30.1L222.5,31.6L225.1,33.6L227.6,36L230.1,38.8L232.6,41.9L235.1,45.3L237.6,49L240.1,52.9L242.7,57L245.2,61.3L247.7,65.6L250.2,70L252.7,74.4L255.2,78.7L257.7,83L260.2,87.1L262.8,91L265.3,94.7L267.8,98.1L270.3,101.2L272.8,104L275.3,106.4L277.8,108.4L280.4,109.9L282.9,111.1L285.4,111.8L287.9,112L290.4,111.8L292.9,111.1L295.4,109.9L297.9,108.4L300.5,106.4L303,104L305.5,101.2L308,98.1L310.5,94.7L313,91L315.5,87.1L318.1,83L320.6,78.7L323.1,74.4L325.6,70" stroke="#E0B400" stroke-width="3"/><path d="M69.7,16L212.5,16"/><path d="M207.1,13.5L212.5,16L207.1,18.5"/><path d="M67.1,18.5L61.7,16L67.1,13.5"/><path d="M69.7,16L61.7,16"/><text x="137.1" y="12" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">one period: 2π</text></svg>
<figcaption>y = sin x: up to 1, down to −1, and again after 2π.</figcaption>
</figure>

The curve repeats after $2\pi$. The smallest such length is the **[[period]]**. Tides and the current in a wall socket follow such curves.

```ng-graph
id: graph-wave
title: Stretch the wave
x: x (radians) | -6.28 | 6.28
y: height | -3 | 3
curve: a sin (bx + c) | a*sin(b*x+c)
slider: a | height $a$ | 0.5 | 3 | 0.5 | 1
slider: b | speed $b$ | 0.5 | 3 | 0.5 | 1
slider: c | start $c$ | -1.57 | 1.57 | 0.157 | 0
preset: sin x | a=1, b=1, c=0
preset: cos x | a=1, b=1, c=1.57
preset: sin 2x | a=1, b=2, c=0
note: $a$ is the greatest height, the period is $\frac{2\pi}b$, and $c$ shifts the curve.
```

```ng-video
id: video-sine-graph
title: Graph of the sine function
youtube: https://www.youtube.com/watch?v=2zoiW4PdVKo
channel: Khan Academy
note: Afterwards draw one period with ruler and compass: circle on the left, curve on the right.
```

```ng-draw
id: draw-sine
title: Draw y = sin x from 0 to 4π
svg: ref: notes#sinegraph
time: 5
```

**In one breath:** The sine curve is the height of a point that walks round and round.

## The cosine curve: a quarter turn ahead

*NCERT Fig 3.9*

<figure class="fig" id="cosgraph">
<svg viewBox="0 0 330 132" role="img" aria-label="Cosine curve solid, sine curve dashed: the cosine is the sine moved a quarter turn to the left" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M7.7,70L319.3,70" stroke-opacity="0.35"/><path d="M313.8,67.5L319.3,70L313.8,72.5"/><path d="M64,118L64,20" stroke-opacity="0.35"/><path d="M61.5,25.4L64,20L66.5,25.4"/><path d="M13.7,67L13.7,73"/><text x="27.7" y="86" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−π/2</text><path d="M114.3,67L114.3,73"/><text x="100.3" y="86" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π/2</text><path d="M164.5,67L164.5,73"/><text x="175.5" y="64" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π</text><path d="M214.8,67L214.8,73"/><text x="230.8" y="86" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3π/2</text><path d="M265.1,67L265.1,73"/><text x="277.1" y="86" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2π</text><path d="M13.7,70L16.2,66.8L18.6,63.6L21,60.5L23.5,57.4L25.9,54.4L28.3,51.5L30.7,48.7L33.2,46L35.6,43.5L38,41.1L40.5,38.9L42.9,36.8L45.3,35L47.7,33.3L50.2,31.9L52.6,30.6L55,29.6L57.5,28.9L59.9,28.3L62.3,28.1L64.8,28L67.2,28.2L69.6,28.6L72,29.3L74.5,30.2L76.9,31.4L79.3,32.7L81.8,34.3L84.2,36.1L86.6,38.1L89,40.2L91.5,42.6L93.9,45L96.3,47.7L98.8,50.4L101.2,53.3L103.6,56.3L106.1,59.3L108.5,62.5L110.9,65.6L113.3,68.8L115.8,72L118.2,75.2L120.6,78.3L123.1,81.4L125.5,84.4L127.9,87.4L130.4,90.2L132.8,93L135.2,95.6L137.6,98L140.1,100.3L142.5,102.4L144.9,104.4L147.4,106.1L149.8,107.6L152.2,108.9L154.6,110L157.1,110.9L159.5,111.5L161.9,111.9L164.4,112L166.8,111.9L169.2,111.5L171.7,111L174.1,110.1L176.5,109.1L178.9,107.8L181.4,106.3L183.8,104.6L186.2,102.7L188.7,100.6L191.1,98.3L193.5,95.9L195.9,93.3L198.4,90.6L200.8,87.8L203.2,84.8L205.7,81.8L208.1,78.7L210.5,75.6L213,72.4L215.4,69.2L217.8,66L220.2,62.9L222.7,59.8L225.1,56.7L227.5,53.7L230,50.8L232.4,48.1L234.8,45.4L237.2,42.9L239.7,40.5L242.1,38.4L244.5,36.3L247,34.5L249.4,32.9L251.8,31.5L254.3,30.4L256.7,29.4L259.1,28.7L261.5,28.3L264,28L266.4,28L268.8,28.3L271.3,28.8L273.7,29.5L276.1,30.5L278.5,31.7L281,33.1L283.4,34.7L285.8,36.5L288.3,38.6L290.7,40.8L293.1,43.1L295.6,45.7L298,48.3L300.4,51.1L302.8,54L305.3,57" class="u" stroke-width="3"/><path d="M13.7,112L16.2,111.9L18.6,111.5L21,110.9L23.5,110.1L25.9,109L28.3,107.7L30.7,106.2L33.2,104.5L35.6,102.6L38,100.5L40.5,98.2L42.9,95.7L45.3,93.2L47.7,90.4L50.2,87.6L52.6,84.6L55,81.6L57.5,78.5L59.9,75.4L62.3,72.2L64.8,69L67.2,65.8L69.6,62.7L72,59.6L74.5,56.5L76.9,53.5L79.3,50.6L81.8,47.9L84.2,45.2L86.6,42.7L89,40.4L91.5,38.2L93.9,36.2L96.3,34.4L98.8,32.8L101.2,31.5L103.6,30.3L106.1,29.4L108.5,28.7L110.9,28.2L113.3,28L115.8,28L118.2,28.3L120.6,28.8L123.1,29.6L125.5,30.6L127.9,31.8L130.4,33.2L132.8,34.8L135.2,36.7L137.6,38.7L140.1,40.9L142.5,43.3L144.9,45.8L147.4,48.5L149.8,51.3L152.2,54.2L154.6,57.2L157.1,60.3L159.5,63.4L161.9,66.6L164.4,69.8L166.8,73L169.2,76.1L171.7,79.3L174.1,82.3L176.5,85.4L178.9,88.3L181.4,91.1L183.8,93.8L186.2,96.3L188.7,98.8L191.1,101L193.5,103.1L195.9,104.9L198.4,106.6L200.8,108L203.2,109.3L205.7,110.3L208.1,111.1L210.5,111.6L213,111.9L215.4,112L217.8,111.8L220.2,111.4L222.7,110.7L225.1,109.8L227.5,108.7L230,107.4L232.4,105.8L234.8,104L237.2,102.1L239.7,99.9L242.1,97.6L244.5,95.1L247,92.5L249.4,89.8L251.8,86.9L254.3,83.9L256.7,80.9L259.1,77.8L261.5,74.6L264,71.4L266.4,68.2L268.8,65.1L271.3,61.9L273.7,58.8L276.1,55.8L278.5,52.8L281,50L283.4,47.2L285.8,44.6L288.3,42.1L290.7,39.8L293.1,37.7L295.6,35.8L298,34L300.4,32.5L302.8,31.2L305.3,30.1" stroke="#E0B400" stroke-width="2.4" stroke-dasharray="5 4"/><path d="M114.3,22L68,22"/><path d="M73.4,24.5L68,22L73.4,19.5"/><text x="89.1" y="15" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π/2</text><text x="267.1" y="20" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">cos x</text><text x="136" y="27" font-size="12" text-anchor="start" fill="currentColor" stroke="none">sin x</text></svg>
<figcaption>The cosine is a quarter turn ahead: cos x = sin (x + π/2).</figcaption>
</figure>

Same shape, same period. It starts at the top because at $x=0$ you are fully across.

```ng-fill
id: rise-fill
title: Rising or falling?
cols: Quadrant | sin x | cos x
row: I | [[0 up to 1]] | [[1 down to 0]]
row: II | [[1 down to 0]] | [[0 down to −1]]
row: III | [[0 down to −1]] | [[−1 up to 0]]
row: IV | [[−1 up to 0]] | [[0 up to 1]]
```

**In one breath:** cos x = sin (x + π/2): the same wave, started earlier.

## The tangent curve

*NCERT 3.3.2 with its remark, Fig 3.10*

```ng-figure
id: tangraph
title: Branch after branch
svg:
<svg viewBox="0 0 340 186" role="img" aria-label="Tangent curve: branches between dashed lines at odd multiples of pi over 2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5.1,88L318.9,88" stroke-opacity="0.35"/><path d="M313.4,85.5L318.9,88L313.4,90.5"/><path d="M150,166L150,8" stroke-opacity="0.35"/><path d="M147.5,13.4L150,8L152.5,13.4"/><path d="M43.2,85L43.2,91"/><text x="57.2" y="112" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−π</text><path d="M256.8,85L256.8,91"/><text x="270.8" y="112" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π</text><path d="M96.6,12L96.6,164" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="96.6" y="180" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−π/2</text><path d="M203.4,12L203.4,164" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="203.4" y="180" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π/2</text><path d="M310.2,12L310.2,164" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="310.2" y="180" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3π/2</text><path d="M11.1,121L11.8,119.8L12.4,118.6L13,117.5L13.6,116.4L14.3,115.4L14.9,114.4L15.5,113.4L16.1,112.5L16.8,111.6L17.4,110.8L18,109.9L18.6,109.1L19.3,108.4L19.9,107.6L20.5,106.9L21.1,106.2L21.8,105.5L22.4,104.8L23,104.2L23.6,103.6L24.2,102.9L24.9,102.3L25.5,101.8L26.1,101.2L26.7,100.6L27.4,100L28,99.5L28.6,99L29.2,98.4L29.9,97.9L30.5,97.4L31.1,96.9L31.7,96.4L32.4,95.9L33,95.4L33.6,94.9L34.2,94.5L34.9,94L35.5,93.5L36.1,93.1L36.7,92.6L37.4,92.2L38,91.7L38.6,91.3L39.2,90.8L39.8,90.4L40.5,89.9L41.1,89.5L41.7,89L42.3,88.6L43,88.2L43.6,87.7L44.2,87.3L44.8,86.8L45.5,86.4L46.1,85.9L46.7,85.5L47.3,85.1L48,84.6L48.6,84.2L49.2,83.7L49.8,83.2L50.5,82.8L51.1,82.3L51.7,81.9L52.3,81.4L53,80.9L53.6,80.4L54.2,79.9L54.8,79.4L55.4,78.9L56.1,78.4L56.7,77.9L57.3,77.4L57.9,76.9L58.6,76.3L59.2,75.8L59.8,75.2L60.4,74.7L61.1,74.1L61.7,73.5L62.3,72.9L62.9,72.2L63.6,71.6L64.2,71L64.8,70.3L65.4,69.6L66.1,68.9L66.7,68.2L67.3,67.4L67.9,66.6L68.6,65.8L69.2,65L69.8,64.1L70.4,63.2L71,62.3L71.7,61.3L72.3,60.3L72.9,59.3L73.5,58.2L74.2,57L74.8,55.8L75.4,54.6L76,53.3L76.7,51.9L77.3,50.4L77.9,48.8L78.5,47.1L79.2,45.4L79.8,43.5L80.4,41.4L81,39.3L81.7,36.9L82.3,34.4L82.9,31.6L83.5,28.6L84.2,25.4L84.8,21.7L85.4,17.7L86,13.3" class="u" stroke-width="3"/><path d="M107.2,162.7L107.9,157.7L108.6,153.2L109.3,149.2L110,145.6L110.7,142.4L111.4,139.4L112.2,136.7L112.9,134.2L113.6,132L114.3,129.8L115,127.9L115.7,126L116.4,124.3L117.2,122.7L117.9,121.2L118.6,119.8L119.3,118.4L120,117.2L120.7,115.9L121.4,114.8L122.2,113.7L122.9,112.6L123.6,111.6L124.3,110.6L125,109.7L125.7,108.8L126.4,107.9L127.2,107.1L127.9,106.3L128.6,105.5L129.3,104.7L130,104L130.7,103.3L131.4,102.6L132.2,101.9L132.9,101.2L133.6,100.6L134.3,100L135,99.3L135.7,98.7L136.4,98.1L137.1,97.5L137.9,97L138.6,96.4L139.3,95.8L140,95.3L140.7,94.7L141.4,94.2L142.1,93.6L142.9,93.1L143.6,92.6L144.3,92.1L145,91.6L145.7,91L146.4,90.5L147.1,90L147.9,89.5L148.6,89L149.3,88.5L150,88L150.7,87.5L151.4,87L152.1,86.5L152.9,86L153.6,85.5L154.3,85L155,84.4L155.7,83.9L156.4,83.4L157.1,82.9L157.9,82.4L158.6,81.8L159.3,81.3L160,80.7L160.7,80.2L161.4,79.6L162.1,79L162.9,78.5L163.6,77.9L164.3,77.3L165,76.7L165.7,76L166.4,75.4L167.1,74.8L167.8,74.1L168.6,73.4L169.3,72.7L170,72L170.7,71.3L171.4,70.5L172.1,69.7L172.8,68.9L173.6,68.1L174.3,67.2L175,66.3L175.7,65.4L176.4,64.4L177.1,63.4L177.8,62.3L178.6,61.2L179.3,60.1L180,58.8L180.7,57.6L181.4,56.2L182.1,54.8L182.8,53.3L183.6,51.7L184.3,50L185,48.1L185.7,46.2L186.4,44L187.1,41.8L187.8,39.3L188.6,36.6L189.3,33.6L190,30.4L190.7,26.8L191.4,22.8L192.1,18.3L192.8,13.3" class="u" stroke-width="3"/><path d="M214,162.7L214.7,157.7L215.4,153.2L216.1,149.2L216.8,145.6L217.5,142.4L218.3,139.4L219,136.7L219.7,134.2L220.4,132L221.1,129.8L221.8,127.9L222.5,126L223.3,124.3L224,122.7L224.7,121.2L225.4,119.8L226.1,118.4L226.8,117.2L227.5,115.9L228.3,114.8L229,113.7L229.7,112.6L230.4,111.6L231.1,110.6L231.8,109.7L232.5,108.8L233.3,107.9L234,107.1L234.7,106.3L235.4,105.5L236.1,104.7L236.8,104L237.5,103.3L238.3,102.6L239,101.9L239.7,101.2L240.4,100.6L241.1,100L241.8,99.3L242.5,98.7L243.2,98.1L244,97.5L244.7,97L245.4,96.4L246.1,95.8L246.8,95.3L247.5,94.7L248.2,94.2L249,93.6L249.7,93.1L250.4,92.6L251.1,92.1L251.8,91.6L252.5,91L253.2,90.5L254,90L254.7,89.5L255.4,89L256.1,88.5L256.8,88L257.5,87.5L258.2,87L259,86.5L259.7,86L260.4,85.5L261.1,85L261.8,84.4L262.5,83.9L263.2,83.4L264,82.9L264.7,82.4L265.4,81.8L266.1,81.3L266.8,80.7L267.5,80.2L268.2,79.6L269,79L269.7,78.5L270.4,77.9L271.1,77.3L271.8,76.7L272.5,76L273.2,75.4L274,74.8L274.7,74.1L275.4,73.4L276.1,72.7L276.8,72L277.5,71.3L278.2,70.5L278.9,69.7L279.7,68.9L280.4,68.1L281.1,67.2L281.8,66.3L282.5,65.4L283.2,64.4L283.9,63.4L284.7,62.3L285.4,61.2L286.1,60.1L286.8,58.8L287.5,57.6L288.2,56.2L288.9,54.8L289.7,53.3L290.4,51.7L291.1,50L291.8,48.1L292.5,46.2L293.2,44L293.9,41.8L294.7,39.3L295.4,36.6L296.1,33.6L296.8,30.4L297.5,26.8L298.2,22.8L298.9,18.3L299.7,13.3" class="u" stroke-width="3"/><path d="M176.7,88L176.7,64" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M150,64L176.7,64" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="144" y="68" font-size="11" text-anchor="end" fill="currentColor" stroke="none">1</text></svg>
caption: Each branch climbs from −∞ to ∞. The dashed lines are never touched.
part: 203, 34 | No value | At π/2 the cosine is 0, so tan x does not exist.
part: 257, 88 | Zero | tan x is 0 where sin x is 0: at every multiple of π.
part: 160, 132 | Below | Just after −π/2 tan x is hugely negative.
```

tan x repeats already after $\pi$: at the opposite point both coordinates change sign, and the quotient does not.

"tan x goes to ∞" is short for: it grows beyond every number when $x$ comes close to $\dfrac\pi2$ from the left. $\tan89^\circ$ is about 57, $\tan89.9^\circ$ about 573. ∞ itself is not a number and never a value. The dashed line is an [[asymptote]].

```ng-explain
id: tan-check
prompt: Between which two dashed lines does x = 2 lie? Is tan 2 positive or negative?
lines: 2
answer: Between π/2 ≈ 1.57 and 3π/2 ≈ 4.71, left of the zero at π. So tan 2 is negative (about −2.19).
```

**In one breath:** Period π, all real values, no value at odd multiples of π/2.

## sec, cosec and cot

*NCERT 3.3.2, Fig 3.11 to 3.13*

<figure class="fig" id="cosecgraph">
<svg viewBox="0 0 330 190" role="img" aria-label="The cosecant curve sits on top of the sine curve and never enters the strip between minus 1 and 1" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M32,92L292.8,92" stroke-opacity="0.35"/><path d="M287.3,89.5L292.8,92L287.3,94.5"/><path d="M40,170L40,8" stroke-opacity="0.35"/><path d="M37.5,13.4L40,8L42.5,13.4"/><path d="M40,14L40,166" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="40" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M159.4,14L159.4,166" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="159.4" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π</text><path d="M278.8,14L278.8,166" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="278.8" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2π</text><path d="M40,92L42,90.7L44,89.4L46,88.1L48,86.8L49.9,85.5L51.9,84.3L53.9,83L55.9,81.8L57.9,80.7L59.9,79.5L61.9,78.4L63.9,77.3L65.9,76.3L67.9,75.3L69.8,74.3L71.8,73.4L73.8,72.6L75.8,71.8L77.8,71L79.8,70.3L81.8,69.7L83.8,69.2L85.8,68.7L87.8,68.2L89.7,67.9L91.7,67.5L93.7,67.3L95.7,67.1L97.7,67L99.7,67L101.7,67L103.7,67.1L105.7,67.3L107.6,67.5L109.6,67.9L111.6,68.2L113.6,68.7L115.6,69.2L117.6,69.7L119.6,70.3L121.6,71L123.6,71.8L125.6,72.6L127.5,73.4L129.5,74.3L131.5,75.3L133.5,76.3L135.5,77.3L137.5,78.4L139.5,79.5L141.5,80.7L143.5,81.8L145.5,83L147.4,84.3L149.4,85.5L151.4,86.8L153.4,88.1L155.4,89.4L157.4,90.7L159.4,92L161.4,93.3L163.4,94.6L165.3,95.9L167.3,97.2L169.3,98.5L171.3,99.7L173.3,101L175.3,102.2L177.3,103.3L179.3,104.5L181.3,105.6L183.3,106.7L185.2,107.7L187.2,108.7L189.2,109.7L191.2,110.6L193.2,111.4L195.2,112.2L197.2,113L199.2,113.7L201.2,114.3L203.2,114.8L205.1,115.3L207.1,115.8L209.1,116.1L211.1,116.5L213.1,116.7L215.1,116.9L217.1,117L219.1,117L221.1,117L223.1,116.9L225,116.7L227,116.5L229,116.1L231,115.8L233,115.3L235,114.8L237,114.3L239,113.7L241,113L242.9,112.2L244.9,111.4L246.9,110.6L248.9,109.7L250.9,108.7L252.9,107.7L254.9,106.7L256.9,105.6L258.9,104.5L260.9,103.3L262.8,102.2L264.8,101L266.8,99.7L268.8,98.5L270.8,97.2L272.8,95.9L274.8,94.6L276.8,93.3L278.8,92" stroke-width="1.6" stroke-dasharray="5 4" stroke="#E0B400"/><path d="M53.5,20.3L54.3,24.1L55.1,27.5L55.9,30.5L56.7,33.3L57.5,35.8L58.3,38L59.1,40.1L59.9,42L60.7,43.7L61.5,45.3L62.3,46.8L63.1,48.2L63.9,49.5L64.7,50.7L65.5,51.8L66.3,52.8L67.1,53.7L67.9,54.6L68.7,55.5L69.4,56.3L70.2,57L71,57.7L71.8,58.4L72.6,59L73.4,59.6L74.2,60.1L75,60.6L75.8,61.1L76.6,61.6L77.4,62L78.2,62.4L79,62.8L79.8,63.1L80.6,63.5L81.4,63.8L82.2,64.1L83,64.4L83.8,64.6L84.6,64.9L85.4,65.1L86.2,65.3L87,65.5L87.8,65.7L88.5,65.9L89.3,66L90.1,66.2L90.9,66.3L91.7,66.4L92.5,66.5L93.3,66.6L94.1,66.7L94.9,66.8L95.7,66.9L96.5,66.9L97.3,67L98.1,67L98.9,67L99.7,67L100.5,67L101.3,67L102.1,67L102.9,66.9L103.7,66.9L104.5,66.8L105.3,66.7L106.1,66.6L106.9,66.5L107.6,66.4L108.4,66.3L109.2,66.2L110,66L110.8,65.9L111.6,65.7L112.4,65.5L113.2,65.3L114,65.1L114.8,64.9L115.6,64.6L116.4,64.4L117.2,64.1L118,63.8L118.8,63.5L119.6,63.1L120.4,62.8L121.2,62.4L122,62L122.8,61.6L123.6,61.1L124.4,60.6L125.2,60.1L126,59.6L126.7,59L127.5,58.4L128.3,57.7L129.1,57L129.9,56.3L130.7,55.5L131.5,54.6L132.3,53.7L133.1,52.8L133.9,51.8L134.7,50.7L135.5,49.5L136.3,48.2L137.1,46.8L137.9,45.3L138.7,43.7L139.5,42L140.3,40.1L141.1,38L141.9,35.8L142.7,33.3L143.5,30.5L144.3,27.5L145.1,24.1L145.9,20.3" stroke="#E0B400" stroke-width="3"/><path d="M172.9,163.7L173.7,159.9L174.5,156.5L175.3,153.5L176.1,150.7L176.9,148.2L177.7,146L178.5,143.9L179.3,142L180.1,140.3L180.9,138.7L181.7,137.2L182.5,135.8L183.3,134.5L184.1,133.3L184.8,132.2L185.6,131.2L186.4,130.3L187.2,129.4L188,128.5L188.8,127.7L189.6,127L190.4,126.3L191.2,125.6L192,125L192.8,124.4L193.6,123.9L194.4,123.4L195.2,122.9L196,122.4L196.8,122L197.6,121.6L198.4,121.2L199.2,120.9L200,120.5L200.8,120.2L201.6,119.9L202.4,119.6L203.2,119.4L203.9,119.1L204.7,118.9L205.5,118.7L206.3,118.5L207.1,118.3L207.9,118.1L208.7,118L209.5,117.8L210.3,117.7L211.1,117.6L211.9,117.5L212.7,117.4L213.5,117.3L214.3,117.2L215.1,117.1L215.9,117.1L216.7,117L217.5,117L218.3,117L219.1,117L219.9,117L220.7,117L221.5,117L222.3,117.1L223.1,117.1L223.8,117.2L224.6,117.3L225.4,117.4L226.2,117.5L227,117.6L227.8,117.7L228.6,117.8L229.4,118L230.2,118.1L231,118.3L231.8,118.5L232.6,118.7L233.4,118.9L234.2,119.1L235,119.4L235.8,119.6L236.6,119.9L237.4,120.2L238.2,120.5L239,120.9L239.8,121.2L240.6,121.6L241.4,122L242.2,122.4L242.9,122.9L243.7,123.4L244.5,123.9L245.3,124.4L246.1,125L246.9,125.6L247.7,126.3L248.5,127L249.3,127.7L250.1,128.5L250.9,129.4L251.7,130.3L252.5,131.2L253.3,132.2L254.1,133.3L254.9,134.5L255.7,135.8L256.5,137.2L257.3,138.7L258.1,140.3L258.9,142L259.7,143.9L260.5,146L261.3,148.2L262,150.7L262.8,153.5L263.6,156.5L264.4,159.9L265.2,163.7" stroke="#E0B400" stroke-width="3"/><text x="294.8" y="71" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="296.8" y="121" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−1</text><path d="M40,67L286.8,67" stroke-width="0.8" stroke-opacity="0.5"/><path d="M40,117L286.8,117" stroke-width="0.8" stroke-opacity="0.5"/><text x="99.7" y="34" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">cosec x</text><text x="99.7" y="86" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">sin x</text></svg>
<figcaption>1 ÷ (a number up to 1) is at least 1. Where sin x = 0, cosec x has no value.</figcaption>
</figure>

<figure class="fig" id="secgraph">
<svg viewBox="0 0 330 190" role="img" aria-label="The secant curve touches the cosine curve at its tops and bottoms" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M32,92L292.8,92" stroke-opacity="0.35"/><path d="M287.3,89.5L292.8,92L287.3,94.5"/><path d="M99.7,170L99.7,8" stroke-opacity="0.35"/><path d="M97.2,13.4L99.7,8L102.2,13.4"/><path d="M40,14L40,166" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="40" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−π/2</text><path d="M159.4,14L159.4,166" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="159.4" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π/2</text><path d="M278.8,14L278.8,166" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="278.8" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3π/2</text><path d="M40,92L42,90.7L44,89.4L46,88.1L48,86.8L49.9,85.5L51.9,84.3L53.9,83L55.9,81.8L57.9,80.7L59.9,79.5L61.9,78.4L63.9,77.3L65.9,76.3L67.9,75.3L69.8,74.3L71.8,73.4L73.8,72.6L75.8,71.8L77.8,71L79.8,70.3L81.8,69.7L83.8,69.2L85.8,68.7L87.8,68.2L89.7,67.9L91.7,67.5L93.7,67.3L95.7,67.1L97.7,67L99.7,67L101.7,67L103.7,67.1L105.7,67.3L107.6,67.5L109.6,67.9L111.6,68.2L113.6,68.7L115.6,69.2L117.6,69.7L119.6,70.3L121.6,71L123.6,71.8L125.6,72.6L127.5,73.4L129.5,74.3L131.5,75.3L133.5,76.3L135.5,77.3L137.5,78.4L139.5,79.5L141.5,80.7L143.5,81.8L145.5,83L147.4,84.3L149.4,85.5L151.4,86.8L153.4,88.1L155.4,89.4L157.4,90.7L159.4,92L161.4,93.3L163.4,94.6L165.3,95.9L167.3,97.2L169.3,98.5L171.3,99.7L173.3,101L175.3,102.2L177.3,103.3L179.3,104.5L181.3,105.6L183.3,106.7L185.2,107.7L187.2,108.7L189.2,109.7L191.2,110.6L193.2,111.4L195.2,112.2L197.2,113L199.2,113.7L201.2,114.3L203.2,114.8L205.1,115.3L207.1,115.8L209.1,116.1L211.1,116.5L213.1,116.7L215.1,116.9L217.1,117L219.1,117L221.1,117L223.1,116.9L225,116.7L227,116.5L229,116.1L231,115.8L233,115.3L235,114.8L237,114.3L239,113.7L241,113L242.9,112.2L244.9,111.4L246.9,110.6L248.9,109.7L250.9,108.7L252.9,107.7L254.9,106.7L256.9,105.6L258.9,104.5L260.9,103.3L262.8,102.2L264.8,101L266.8,99.7L268.8,98.5L270.8,97.2L272.8,95.9L274.8,94.6L276.8,93.3L278.8,92" stroke-width="1.6" stroke-dasharray="5 4" class="u"/><path d="M53.5,20.3L54.3,24.1L55.1,27.5L55.9,30.5L56.7,33.3L57.5,35.8L58.3,38L59.1,40.1L59.9,42L60.7,43.7L61.5,45.3L62.3,46.8L63.1,48.2L63.9,49.5L64.7,50.7L65.5,51.8L66.3,52.8L67.1,53.7L67.9,54.6L68.7,55.5L69.4,56.3L70.2,57L71,57.7L71.8,58.4L72.6,59L73.4,59.6L74.2,60.1L75,60.6L75.8,61.1L76.6,61.6L77.4,62L78.2,62.4L79,62.8L79.8,63.1L80.6,63.5L81.4,63.8L82.2,64.1L83,64.4L83.8,64.6L84.6,64.9L85.4,65.1L86.2,65.3L87,65.5L87.8,65.7L88.5,65.9L89.3,66L90.1,66.2L90.9,66.3L91.7,66.4L92.5,66.5L93.3,66.6L94.1,66.7L94.9,66.8L95.7,66.9L96.5,66.9L97.3,67L98.1,67L98.9,67L99.7,67L100.5,67L101.3,67L102.1,67L102.9,66.9L103.7,66.9L104.5,66.8L105.3,66.7L106.1,66.6L106.9,66.5L107.6,66.4L108.4,66.3L109.2,66.2L110,66L110.8,65.9L111.6,65.7L112.4,65.5L113.2,65.3L114,65.1L114.8,64.9L115.6,64.6L116.4,64.4L117.2,64.1L118,63.8L118.8,63.5L119.6,63.1L120.4,62.8L121.2,62.4L122,62L122.8,61.6L123.6,61.1L124.4,60.6L125.2,60.1L126,59.6L126.7,59L127.5,58.4L128.3,57.7L129.1,57L129.9,56.3L130.7,55.5L131.5,54.6L132.3,53.7L133.1,52.8L133.9,51.8L134.7,50.7L135.5,49.5L136.3,48.2L137.1,46.8L137.9,45.3L138.7,43.7L139.5,42L140.3,40.1L141.1,38L141.9,35.8L142.7,33.3L143.5,30.5L144.3,27.5L145.1,24.1L145.9,20.3" class="u" stroke-width="3"/><path d="M172.9,163.7L173.7,159.9L174.5,156.5L175.3,153.5L176.1,150.7L176.9,148.2L177.7,146L178.5,143.9L179.3,142L180.1,140.3L180.9,138.7L181.7,137.2L182.5,135.8L183.3,134.5L184.1,133.3L184.8,132.2L185.6,131.2L186.4,130.3L187.2,129.4L188,128.5L188.8,127.7L189.6,127L190.4,126.3L191.2,125.6L192,125L192.8,124.4L193.6,123.9L194.4,123.4L195.2,122.9L196,122.4L196.8,122L197.6,121.6L198.4,121.2L199.2,120.9L200,120.5L200.8,120.2L201.6,119.9L202.4,119.6L203.2,119.4L203.9,119.1L204.7,118.9L205.5,118.7L206.3,118.5L207.1,118.3L207.9,118.1L208.7,118L209.5,117.8L210.3,117.7L211.1,117.6L211.9,117.5L212.7,117.4L213.5,117.3L214.3,117.2L215.1,117.1L215.9,117.1L216.7,117L217.5,117L218.3,117L219.1,117L219.9,117L220.7,117L221.5,117L222.3,117.1L223.1,117.1L223.8,117.2L224.6,117.3L225.4,117.4L226.2,117.5L227,117.6L227.8,117.7L228.6,117.8L229.4,118L230.2,118.1L231,118.3L231.8,118.5L232.6,118.7L233.4,118.9L234.2,119.1L235,119.4L235.8,119.6L236.6,119.9L237.4,120.2L238.2,120.5L239,120.9L239.8,121.2L240.6,121.6L241.4,122L242.2,122.4L242.9,122.9L243.7,123.4L244.5,123.9L245.3,124.4L246.1,125L246.9,125.6L247.7,126.3L248.5,127L249.3,127.7L250.1,128.5L250.9,129.4L251.7,130.3L252.5,131.2L253.3,132.2L254.1,133.3L254.9,134.5L255.7,135.8L256.5,137.2L257.3,138.7L258.1,140.3L258.9,142L259.7,143.9L260.5,146L261.3,148.2L262,150.7L262.8,153.5L263.6,156.5L264.4,159.9L265.2,163.7" class="u" stroke-width="3"/><text x="294.8" y="71" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="296.8" y="121" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−1</text><path d="M40,67L286.8,67" stroke-width="0.8" stroke-opacity="0.5"/><path d="M40,117L286.8,117" stroke-width="0.8" stroke-opacity="0.5"/><text x="99.7" y="34" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">sec x</text><text x="99.7" y="86" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">cos x</text></svg>
<figcaption>The same picture for cos x and sec x.</figcaption>
</figure>

A number between 0 and 1 has a [[reciprocal]] above 1. So sec x and cosec x never enter the strip between −1 and 1. Puzzle 4: $\sec x=1.2$ is fine, for then $\cos x=\frac56$.

<figure class="fig" id="cotgraph">
<svg viewBox="0 0 330 186" role="img" aria-label="Cotangent curve: branches that fall between dashed lines at multiples of pi" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24,88L312,88" stroke-opacity="0.35"/><path d="M306.6,85.5L312,88L306.6,90.5"/><path d="M30,12L30,164" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="30" y="180" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M161.9,12L161.9,164" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="161.9" y="180" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π</text><path d="M293.9,12L293.9,164" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="293.9" y="180" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2π</text><path d="M43.2,14.3L44.1,19.3L45,23.6L45.9,27.5L46.7,31L47.6,34.2L48.5,37.1L49.4,39.7L50.3,42.2L51.1,44.4L52,46.5L52.9,48.4L53.8,50.2L54.7,51.9L55.5,53.5L56.4,55L57.3,56.4L58.2,57.8L59.1,59L59.9,60.2L60.8,61.4L61.7,62.5L62.6,63.5L63.4,64.5L64.3,65.5L65.2,66.4L66.1,67.3L67,68.2L67.8,69L68.7,69.8L69.6,70.6L70.5,71.3L71.4,72.1L72.2,72.8L73.1,73.5L74,74.2L74.9,74.8L75.8,75.5L76.6,76.1L77.5,76.7L78.4,77.3L79.3,77.9L80.2,78.5L81,79.1L81.9,79.6L82.8,80.2L83.7,80.8L84.5,81.3L85.4,81.8L86.3,82.4L87.2,82.9L88.1,83.4L88.9,83.9L89.8,84.5L90.7,85L91.6,85.5L92.5,86L93.3,86.5L94.2,87L95.1,87.5L96,88L96.9,88.5L97.7,89L98.6,89.5L99.5,90L100.4,90.5L101.2,91L102.1,91.5L103,92.1L103.9,92.6L104.8,93.1L105.6,93.6L106.5,94.2L107.4,94.7L108.3,95.2L109.2,95.8L110,96.4L110.9,96.9L111.8,97.5L112.7,98.1L113.6,98.7L114.4,99.3L115.3,99.9L116.2,100.5L117.1,101.2L117.9,101.8L118.8,102.5L119.7,103.2L120.6,103.9L121.5,104.7L122.3,105.4L123.2,106.2L124.1,107L125,107.8L125.9,108.7L126.7,109.6L127.6,110.5L128.5,111.5L129.4,112.5L130.3,113.5L131.1,114.6L132,115.8L132.9,117L133.8,118.2L134.7,119.6L135.5,121L136.4,122.5L137.3,124.1L138.2,125.8L139,127.6L139.9,129.5L140.8,131.6L141.7,133.8L142.6,136.3L143.4,138.9L144.3,141.8L145.2,145L146.1,148.5L147,152.4L147.8,156.7L148.7,161.7" class="u" stroke-width="3"/><path d="M175.2,14.3L176.1,19.3L176.9,23.6L177.8,27.5L178.7,31L179.6,34.2L180.5,37.1L181.3,39.7L182.2,42.2L183.1,44.4L184,46.5L184.8,48.4L185.7,50.2L186.6,51.9L187.5,53.5L188.4,55L189.2,56.4L190.1,57.8L191,59L191.9,60.2L192.8,61.4L193.6,62.5L194.5,63.5L195.4,64.5L196.3,65.5L197.2,66.4L198,67.3L198.9,68.2L199.8,69L200.7,69.8L201.5,70.6L202.4,71.3L203.3,72.1L204.2,72.8L205.1,73.5L205.9,74.2L206.8,74.8L207.7,75.5L208.6,76.1L209.5,76.7L210.3,77.3L211.2,77.9L212.1,78.5L213,79.1L213.9,79.6L214.7,80.2L215.6,80.8L216.5,81.3L217.4,81.8L218.3,82.4L219.1,82.9L220,83.4L220.9,83.9L221.8,84.5L222.6,85L223.5,85.5L224.4,86L225.3,86.5L226.2,87L227,87.5L227.9,88L228.8,88.5L229.7,89L230.6,89.5L231.4,90L232.3,90.5L233.2,91L234.1,91.5L235,92.1L235.8,92.6L236.7,93.1L237.6,93.6L238.5,94.2L239.3,94.7L240.2,95.2L241.1,95.8L242,96.4L242.9,96.9L243.7,97.5L244.6,98.1L245.5,98.7L246.4,99.3L247.3,99.9L248.1,100.5L249,101.2L249.9,101.8L250.8,102.5L251.7,103.2L252.5,103.9L253.4,104.7L254.3,105.4L255.2,106.2L256.1,107L256.9,107.8L257.8,108.7L258.7,109.6L259.6,110.5L260.4,111.5L261.3,112.5L262.2,113.5L263.1,114.6L264,115.8L264.8,117L265.7,118.2L266.6,119.6L267.5,121L268.4,122.5L269.2,124.1L270.1,125.8L271,127.6L271.9,129.5L272.8,131.6L273.6,133.8L274.5,136.3L275.4,138.9L276.3,141.8L277.1,145L278,148.5L278.9,152.4L279.8,156.7L280.7,161.7" class="u" stroke-width="3"/><text x="100" y="82" font-size="11" text-anchor="start" fill="currentColor" stroke="none">π/2</text><text x="231.9" y="82" font-size="11" text-anchor="start" fill="currentColor" stroke="none">3π/2</text><text x="92" y="40" font-size="12" text-anchor="start" fill="currentColor" stroke="none">cot x</text></svg>
<figcaption>cot x falls where tan x climbs.</figcaption>
</figure>

```ng-explain
id: recip-check
prompt: Can cosec x be 0? Can it be −1? Can cot x be 100?
lines: 2
answer: 0: no, 1 divided by a number is never 0. −1: yes, at x = 3π/2. cot x = 100: yes, for a very small positive x.
```

**In one breath:** sec and cosec are never between −1 and 1; cot takes every value.

## Domain and range of all six

*NCERT 3.3.2*

<figure class="fig" id="gallery">
<svg viewBox="0 0 340 194" role="img" aria-label="Six unnamed graphs over one full turn" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="106" height="88" rx="8" stroke-opacity="0.35"/><text x="103" y="21" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><path d="M14,53L104.5,53" stroke-opacity="0.35"/><path d="M14,16L14,88" stroke-opacity="0.35"/><path d="M14,53L14.4,52.3L14.8,51.6L15.1,51L15.5,50.3L15.9,49.6L16.3,48.9L16.6,48.3L17,47.6L17.4,46.9L17.8,46.3L18.1,45.6L18.5,45L18.9,44.3L19.3,43.7L19.7,43.1L20,42.4L20.4,41.8L20.8,41.2L21.2,40.6L21.5,40L21.9,39.4L22.3,38.8L22.7,38.3L23,37.7L23.4,37.2L23.8,36.6L24.2,36.1L24.6,35.6L24.9,35.1L25.3,34.6L25.7,34.1L26.1,33.7L26.4,33.2L26.8,32.8L27.2,32.4L27.6,32L27.9,31.6L28.3,31.2L28.7,30.8L29.1,30.5L29.5,30.2L29.8,29.8L30.2,29.5L30.6,29.2L31,29L31.3,28.7L31.7,28.5L32.1,28.3L32.5,28.1L32.8,27.9L33.2,27.7L33.6,27.6L34,27.4L34.4,27.3L34.7,27.2L35.1,27.1L35.5,27.1L35.9,27L36.2,27L36.6,27L37,27L37.4,27L37.8,27.1L38.1,27.1L38.5,27.2L38.9,27.3L39.3,27.4L39.6,27.6L40,27.7L40.4,27.9L40.8,28.1L41.1,28.3L41.5,28.5L41.9,28.7L42.3,29L42.7,29.2L43,29.5L43.4,29.8L43.8,30.2L44.2,30.5L44.5,30.8L44.9,31.2L45.3,31.6L45.7,32L46,32.4L46.4,32.8L46.8,33.2L47.2,33.7L47.6,34.1L47.9,34.6L48.3,35.1L48.7,35.6L49.1,36.1L49.4,36.6L49.8,37.2L50.2,37.7L50.6,38.3L50.9,38.8L51.3,39.4L51.7,40L52.1,40.6L52.5,41.2L52.8,41.8L53.2,42.4L53.6,43.1L54,43.7L54.3,44.3L54.7,45L55.1,45.6L55.5,46.3L55.8,46.9L56.2,47.6L56.6,48.3L57,48.9L57.4,49.6L57.7,50.3L58.1,51L58.5,51.6L58.9,52.3L59.2,53L59.6,53.7L60,54.4L60.4,55L60.7,55.7L61.1,56.4L61.5,57.1L61.9,57.7L62.3,58.4L62.6,59.1L63,59.7L63.4,60.4L63.8,61L64.1,61.7L64.5,62.3L64.9,62.9L65.3,63.6L65.6,64.2L66,64.8L66.4,65.4L66.8,66L67.2,66.6L67.5,67.2L67.9,67.7L68.3,68.3L68.7,68.8L69,69.4L69.4,69.9L69.8,70.4L70.2,70.9L70.5,71.4L70.9,71.9L71.3,72.3L71.7,72.8L72.1,73.2L72.4,73.6L72.8,74L73.2,74.4L73.6,74.8L73.9,75.2L74.3,75.5L74.7,75.8L75.1,76.2L75.4,76.5L75.8,76.8L76.2,77L76.6,77.3L77,77.5L77.3,77.7L77.7,77.9L78.1,78.1L78.5,78.3L78.8,78.4L79.2,78.6L79.6,78.7L80,78.8L80.4,78.9L80.7,78.9L81.1,79L81.5,79L81.9,79L82.2,79L82.6,79L83,78.9L83.4,78.9L83.7,78.8L84.1,78.7L84.5,78.6L84.9,78.4L85.3,78.3L85.6,78.1L86,77.9L86.4,77.7L86.8,77.5L87.1,77.3L87.5,77L87.9,76.8L88.3,76.5L88.6,76.2L89,75.8L89.4,75.5L89.8,75.2L90.2,74.8L90.5,74.4L90.9,74L91.3,73.6L91.7,73.2L92,72.8L92.4,72.3L92.8,71.9L93.2,71.4L93.5,70.9L93.9,70.4L94.3,69.9L94.7,69.4L95.1,68.8L95.4,68.3L95.8,67.7L96.2,67.2L96.6,66.6L96.9,66L97.3,65.4L97.7,64.8L98.1,64.2L98.4,63.6L98.8,62.9L99.2,62.3L99.6,61.7L100,61L100.3,60.4L100.7,59.7L101.1,59.1L101.5,58.4L101.8,57.7L102.2,57.1L102.6,56.4L103,55.7L103.3,55L103.7,54.4L104.1,53.7L104.5,53" stroke-width="2.4" class="u"/><rect x="118" y="6" width="106" height="88" rx="8" stroke-opacity="0.35"/><text x="215" y="21" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><path d="M126,53L216.5,53" stroke-opacity="0.35"/><path d="M126,16L126,88" stroke-opacity="0.35"/><path d="M126,27L126.4,27L126.8,27L127.1,27.1L127.5,27.1L127.9,27.2L128.3,27.3L128.6,27.4L129,27.6L129.4,27.7L129.8,27.9L130.1,28.1L130.5,28.3L130.9,28.5L131.3,28.7L131.7,29L132,29.2L132.4,29.5L132.8,29.8L133.2,30.2L133.5,30.5L133.9,30.8L134.3,31.2L134.7,31.6L135,32L135.4,32.4L135.8,32.8L136.2,33.2L136.6,33.7L136.9,34.1L137.3,34.6L137.7,35.1L138.1,35.6L138.4,36.1L138.8,36.6L139.2,37.2L139.6,37.7L139.9,38.3L140.3,38.8L140.7,39.4L141.1,40L141.5,40.6L141.8,41.2L142.2,41.8L142.6,42.4L143,43.1L143.3,43.7L143.7,44.3L144.1,45L144.5,45.6L144.8,46.3L145.2,46.9L145.6,47.6L146,48.3L146.4,48.9L146.7,49.6L147.1,50.3L147.5,51L147.9,51.6L148.2,52.3L148.6,53L149,53.7L149.4,54.4L149.8,55L150.1,55.7L150.5,56.4L150.9,57.1L151.3,57.7L151.6,58.4L152,59.1L152.4,59.7L152.8,60.4L153.1,61L153.5,61.7L153.9,62.3L154.3,62.9L154.7,63.6L155,64.2L155.4,64.8L155.8,65.4L156.2,66L156.5,66.6L156.9,67.2L157.3,67.7L157.7,68.3L158,68.8L158.4,69.4L158.8,69.9L159.2,70.4L159.6,70.9L159.9,71.4L160.3,71.9L160.7,72.3L161.1,72.8L161.4,73.2L161.8,73.6L162.2,74L162.6,74.4L162.9,74.8L163.3,75.2L163.7,75.5L164.1,75.8L164.5,76.2L164.8,76.5L165.2,76.8L165.6,77L166,77.3L166.3,77.5L166.7,77.7L167.1,77.9L167.5,78.1L167.8,78.3L168.2,78.4L168.6,78.6L169,78.7L169.4,78.8L169.7,78.9L170.1,78.9L170.5,79L170.9,79L171.2,79L171.6,79L172,79L172.4,78.9L172.7,78.9L173.1,78.8L173.5,78.7L173.9,78.6L174.3,78.4L174.6,78.3L175,78.1L175.4,77.9L175.8,77.7L176.1,77.5L176.5,77.3L176.9,77L177.3,76.8L177.6,76.5L178,76.2L178.4,75.8L178.8,75.5L179.2,75.2L179.5,74.8L179.9,74.4L180.3,74L180.7,73.6L181,73.2L181.4,72.8L181.8,72.3L182.2,71.9L182.5,71.4L182.9,70.9L183.3,70.4L183.7,69.9L184.1,69.4L184.4,68.8L184.8,68.3L185.2,67.7L185.6,67.2L185.9,66.6L186.3,66L186.7,65.4L187.1,64.8L187.4,64.2L187.8,63.6L188.2,62.9L188.6,62.3L189,61.7L189.3,61L189.7,60.4L190.1,59.7L190.5,59.1L190.8,58.4L191.2,57.7L191.6,57.1L192,56.4L192.4,55.7L192.7,55L193.1,54.4L193.5,53.7L193.9,53L194.2,52.3L194.6,51.6L195,51L195.4,50.3L195.7,49.6L196.1,48.9L196.5,48.3L196.9,47.6L197.3,46.9L197.6,46.3L198,45.6L198.4,45L198.8,44.3L199.1,43.7L199.5,43.1L199.9,42.4L200.3,41.8L200.6,41.2L201,40.6L201.4,40L201.8,39.4L202.2,38.8L202.5,38.3L202.9,37.7L203.3,37.2L203.7,36.6L204,36.1L204.4,35.6L204.8,35.1L205.2,34.6L205.5,34.1L205.9,33.7L206.3,33.2L206.7,32.8L207.1,32.4L207.4,32L207.8,31.6L208.2,31.2L208.6,30.8L208.9,30.5L209.3,30.2L209.7,29.8L210.1,29.5L210.4,29.2L210.8,29L211.2,28.7L211.6,28.5L212,28.3L212.3,28.1L212.7,27.9L213.1,27.7L213.5,27.6L213.8,27.4L214.2,27.3L214.6,27.2L215,27.1L215.3,27.1L215.7,27L216.1,27L216.5,27" stroke-width="2.4" class="u"/><rect x="230" y="6" width="106" height="88" rx="8" stroke-opacity="0.35"/><text x="327" y="21" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><path d="M238,53L328.5,53" stroke-opacity="0.35"/><path d="M238,16L238,88" stroke-opacity="0.35"/><path d="M238,53L238.4,52.7L238.8,52.4L239.1,52.1L239.5,51.8L239.9,51.5L240.3,51.2L240.6,50.9L241,50.6L241.4,50.2L241.8,49.9L242.1,49.6L242.5,49.3L242.9,48.9L243.3,48.6L243.7,48.2L244,47.9L244.4,47.5L244.8,47.1L245.2,46.8L245.5,46.4L245.9,46L246.3,45.5L246.7,45.1L247,44.6L247.4,44.2L247.8,43.7L248.2,43.2L248.6,42.6L248.9,42.1L249.3,41.5L249.7,40.9L250.1,40.2L250.4,39.5L250.8,38.8L251.2,38L251.6,37.2L251.9,36.3L252.3,35.3L252.7,34.2L253.1,33.1L253.5,31.8L253.8,30.4L254.2,28.9L254.6,27.2L255,25.2L255.3,23L255.7,20.5" stroke-width="2.4" class="u"/><path d="M265.5,85.5L265.9,83L266.3,80.8L266.7,78.8L267,77.1L267.4,75.6L267.8,74.2L268.2,72.9L268.5,71.8L268.9,70.7L269.3,69.7L269.7,68.8L270,68L270.4,67.2L270.8,66.5L271.2,65.8L271.6,65.1L271.9,64.5L272.3,63.9L272.7,63.4L273.1,62.8L273.4,62.3L273.8,61.8L274.2,61.4L274.6,60.9L274.9,60.5L275.3,60L275.7,59.6L276.1,59.2L276.5,58.9L276.8,58.5L277.2,58.1L277.6,57.8L278,57.4L278.3,57.1L278.7,56.7L279.1,56.4L279.5,56.1L279.8,55.8L280.2,55.4L280.6,55.1L281,54.8L281.4,54.5L281.7,54.2L282.1,53.9L282.5,53.6L282.9,53.3L283.2,53L283.6,52.7L284,52.4L284.4,52.1L284.7,51.8L285.1,51.5L285.5,51.2L285.9,50.9L286.3,50.6L286.6,50.2L287,49.9L287.4,49.6L287.8,49.3L288.1,48.9L288.5,48.6L288.9,48.2L289.3,47.9L289.6,47.5L290,47.1L290.4,46.8L290.8,46.4L291.2,46L291.5,45.5L291.9,45.1L292.3,44.6L292.7,44.2L293,43.7L293.4,43.2L293.8,42.6L294.2,42.1L294.5,41.5L294.9,40.9L295.3,40.2L295.7,39.5L296.1,38.8L296.4,38L296.8,37.2L297.2,36.3L297.6,35.3L297.9,34.2L298.3,33.1L298.7,31.8L299.1,30.4L299.4,28.9L299.8,27.2L300.2,25.2L300.6,23L301,20.5" stroke-width="2.4" class="u"/><path d="M310.8,85.5L311.1,83L311.5,80.8L311.9,78.8L312.3,77.1L312.6,75.6L313,74.2L313.4,72.9L313.8,71.8L314.2,70.7L314.5,69.7L314.9,68.8L315.3,68L315.7,67.2L316,66.5L316.4,65.8L316.8,65.1L317.2,64.5L317.5,63.9L317.9,63.4L318.3,62.8L318.7,62.3L319.1,61.8L319.4,61.4L319.8,60.9L320.2,60.5L320.6,60L320.9,59.6L321.3,59.2L321.7,58.9L322.1,58.5L322.4,58.1L322.8,57.8L323.2,57.4L323.6,57.1L324,56.7L324.3,56.4L324.7,56.1L325.1,55.8L325.5,55.4L325.8,55.1L326.2,54.8L326.6,54.5L327,54.2L327.3,53.9L327.7,53.6L328.1,53.3L328.5,53" stroke-width="2.4" class="u"/><rect x="6" y="100" width="106" height="88" rx="8" stroke-opacity="0.35"/><text x="103" y="115" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">D</text><path d="M14,147L104.5,147" stroke-opacity="0.35"/><path d="M14,110L14,182" stroke-opacity="0.35"/><path d="M18.9,112.5L19.3,114.9L19.7,116.9L20,118.7L20.4,120.3L20.8,121.7L21.2,122.9L21.5,124L21.9,125L22.3,125.9L22.7,126.7L23,127.4L23.4,128.1L23.8,128.7L24.2,129.3L24.6,129.8L24.9,130.3L25.3,130.7L25.7,131.1L26.1,131.5L26.4,131.9L26.8,132.2L27.2,132.5L27.6,132.8L27.9,133L28.3,133.3L28.7,133.5L29.1,133.7L29.5,133.9L29.8,134.1L30.2,134.3L30.6,134.4L31,134.6L31.3,134.7L31.7,134.8L32.1,134.9L32.5,135L32.8,135.1L33.2,135.2L33.6,135.2L34,135.3L34.4,135.4L34.7,135.4L35.1,135.4L35.5,135.5L35.9,135.5L36.2,135.5L36.6,135.5L37,135.5L37.4,135.5L37.8,135.5L38.1,135.4L38.5,135.4L38.9,135.4L39.3,135.3L39.6,135.2L40,135.2L40.4,135.1L40.8,135L41.1,134.9L41.5,134.8L41.9,134.7L42.3,134.6L42.7,134.4L43,134.3L43.4,134.1L43.8,133.9L44.2,133.7L44.5,133.5L44.9,133.3L45.3,133L45.7,132.8L46,132.5L46.4,132.2L46.8,131.9L47.2,131.5L47.6,131.1L47.9,130.7L48.3,130.3L48.7,129.8L49.1,129.3L49.4,128.7L49.8,128.1L50.2,127.4L50.6,126.7L50.9,125.9L51.3,125L51.7,124L52.1,122.9L52.5,121.7L52.8,120.3L53.2,118.7L53.6,116.9L54,114.9L54.3,112.5" stroke-width="2.4" class="u"/><path d="M64.1,181.5L64.5,179.1L64.9,177.1L65.3,175.3L65.6,173.7L66,172.3L66.4,171.1L66.8,170L67.2,169L67.5,168.1L67.9,167.3L68.3,166.6L68.7,165.9L69,165.3L69.4,164.7L69.8,164.2L70.2,163.7L70.5,163.3L70.9,162.9L71.3,162.5L71.7,162.1L72.1,161.8L72.4,161.5L72.8,161.2L73.2,161L73.6,160.7L73.9,160.5L74.3,160.3L74.7,160.1L75.1,159.9L75.4,159.7L75.8,159.6L76.2,159.4L76.6,159.3L77,159.2L77.3,159.1L77.7,159L78.1,158.9L78.5,158.8L78.8,158.8L79.2,158.7L79.6,158.6L80,158.6L80.4,158.6L80.7,158.5L81.1,158.5L81.5,158.5L81.9,158.5L82.2,158.5L82.6,158.5L83,158.5L83.4,158.6L83.7,158.6L84.1,158.6L84.5,158.7L84.9,158.8L85.3,158.8L85.6,158.9L86,159L86.4,159.1L86.8,159.2L87.1,159.3L87.5,159.4L87.9,159.6L88.3,159.7L88.6,159.9L89,160.1L89.4,160.3L89.8,160.5L90.2,160.7L90.5,161L90.9,161.2L91.3,161.5L91.7,161.8L92,162.1L92.4,162.5L92.8,162.9L93.2,163.3L93.5,163.7L93.9,164.2L94.3,164.7L94.7,165.3L95.1,165.9L95.4,166.6L95.8,167.3L96.2,168.1L96.6,169L96.9,170L97.3,171.1L97.7,172.3L98.1,173.7L98.4,175.3L98.8,177.1L99.2,179.1L99.6,181.5" stroke-width="2.4" class="u"/><rect x="118" y="100" width="106" height="88" rx="8" stroke-opacity="0.35"/><text x="215" y="115" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">E</text><path d="M126,147L216.5,147" stroke-opacity="0.35"/><path d="M126,110L126,182" stroke-opacity="0.35"/><path d="M126,135.5L126.4,135.5L126.8,135.5L127.1,135.5L127.5,135.4L127.9,135.4L128.3,135.4L128.6,135.3L129,135.2L129.4,135.2L129.8,135.1L130.1,135L130.5,134.9L130.9,134.8L131.3,134.7L131.7,134.6L132,134.4L132.4,134.3L132.8,134.1L133.2,133.9L133.5,133.7L133.9,133.5L134.3,133.3L134.7,133L135,132.8L135.4,132.5L135.8,132.2L136.2,131.9L136.6,131.5L136.9,131.1L137.3,130.7L137.7,130.3L138.1,129.8L138.4,129.3L138.8,128.7L139.2,128.1L139.6,127.4L139.9,126.7L140.3,125.9L140.7,125L141.1,124L141.5,122.9L141.8,121.7L142.2,120.3L142.6,118.7L143,116.9L143.3,114.9L143.7,112.5" stroke-width="2.4" class="u"/><path d="M153.5,181.5L153.9,179.1L154.3,177.1L154.7,175.3L155,173.7L155.4,172.3L155.8,171.1L156.2,170L156.5,169L156.9,168.1L157.3,167.3L157.7,166.6L158,165.9L158.4,165.3L158.8,164.7L159.2,164.2L159.6,163.7L159.9,163.3L160.3,162.9L160.7,162.5L161.1,162.1L161.4,161.8L161.8,161.5L162.2,161.2L162.6,161L162.9,160.7L163.3,160.5L163.7,160.3L164.1,160.1L164.5,159.9L164.8,159.7L165.2,159.6L165.6,159.4L166,159.3L166.3,159.2L166.7,159.1L167.1,159L167.5,158.9L167.8,158.8L168.2,158.8L168.6,158.7L169,158.6L169.4,158.6L169.7,158.6L170.1,158.5L170.5,158.5L170.9,158.5L171.2,158.5L171.6,158.5L172,158.5L172.4,158.5L172.7,158.6L173.1,158.6L173.5,158.6L173.9,158.7L174.3,158.8L174.6,158.8L175,158.9L175.4,159L175.8,159.1L176.1,159.2L176.5,159.3L176.9,159.4L177.3,159.6L177.6,159.7L178,159.9L178.4,160.1L178.8,160.3L179.2,160.5L179.5,160.7L179.9,161L180.3,161.2L180.7,161.5L181,161.8L181.4,162.1L181.8,162.5L182.2,162.9L182.5,163.3L182.9,163.7L183.3,164.2L183.7,164.7L184.1,165.3L184.4,165.9L184.8,166.6L185.2,167.3L185.6,168.1L185.9,169L186.3,170L186.7,171.1L187.1,172.3L187.4,173.7L187.8,175.3L188.2,177.1L188.6,179.1L189,181.5" stroke-width="2.4" class="u"/><path d="M198.8,112.5L199.1,114.9L199.5,116.9L199.9,118.7L200.3,120.3L200.6,121.7L201,122.9L201.4,124L201.8,125L202.2,125.9L202.5,126.7L202.9,127.4L203.3,128.1L203.7,128.7L204,129.3L204.4,129.8L204.8,130.3L205.2,130.7L205.5,131.1L205.9,131.5L206.3,131.9L206.7,132.2L207.1,132.5L207.4,132.8L207.8,133L208.2,133.3L208.6,133.5L208.9,133.7L209.3,133.9L209.7,134.1L210.1,134.3L210.4,134.4L210.8,134.6L211.2,134.7L211.6,134.8L212,134.9L212.3,135L212.7,135.1L213.1,135.2L213.5,135.2L213.8,135.3L214.2,135.4L214.6,135.4L215,135.4L215.3,135.5L215.7,135.5L216.1,135.5L216.5,135.5" stroke-width="2.4" class="u"/><rect x="230" y="100" width="106" height="88" rx="8" stroke-opacity="0.35"/><text x="327" y="115" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">F</text><path d="M238,147L328.5,147" stroke-opacity="0.35"/><path d="M238,110L238,182" stroke-opacity="0.35"/><path d="M242.9,114.5L243.3,117L243.7,119.2L244,121.2L244.4,122.9L244.8,124.4L245.2,125.8L245.5,127.1L245.9,128.2L246.3,129.3L246.7,130.3L247,131.2L247.4,132L247.8,132.8L248.2,133.5L248.6,134.2L248.9,134.9L249.3,135.5L249.7,136.1L250.1,136.6L250.4,137.2L250.8,137.7L251.2,138.2L251.6,138.6L251.9,139.1L252.3,139.5L252.7,140L253.1,140.4L253.5,140.8L253.8,141.1L254.2,141.5L254.6,141.9L255,142.2L255.3,142.6L255.7,142.9L256.1,143.3L256.5,143.6L256.8,143.9L257.2,144.2L257.6,144.6L258,144.9L258.4,145.2L258.7,145.5L259.1,145.8L259.5,146.1L259.9,146.4L260.2,146.7L260.6,147L261,147.3L261.4,147.6L261.8,147.9L262.1,148.2L262.5,148.5L262.9,148.8L263.3,149.1L263.6,149.4L264,149.8L264.4,150.1L264.8,150.4L265.1,150.7L265.5,151.1L265.9,151.4L266.3,151.8L266.7,152.1L267,152.5L267.4,152.9L267.8,153.2L268.2,153.6L268.5,154L268.9,154.5L269.3,154.9L269.7,155.4L270,155.8L270.4,156.3L270.8,156.8L271.2,157.4L271.6,157.9L271.9,158.5L272.3,159.1L272.7,159.8L273.1,160.5L273.4,161.2L273.8,162L274.2,162.8L274.6,163.7L274.9,164.7L275.3,165.8L275.7,166.9L276.1,168.2L276.5,169.6L276.8,171.1L277.2,172.8L277.6,174.8L278,177L278.3,179.5" stroke-width="2.4" class="u"/><path d="M288.1,114.5L288.5,117L288.9,119.2L289.3,121.2L289.6,122.9L290,124.4L290.4,125.8L290.8,127.1L291.2,128.2L291.5,129.3L291.9,130.3L292.3,131.2L292.7,132L293,132.8L293.4,133.5L293.8,134.2L294.2,134.9L294.5,135.5L294.9,136.1L295.3,136.6L295.7,137.2L296.1,137.7L296.4,138.2L296.8,138.6L297.2,139.1L297.6,139.5L297.9,140L298.3,140.4L298.7,140.8L299.1,141.1L299.4,141.5L299.8,141.9L300.2,142.2L300.6,142.6L301,142.9L301.3,143.3L301.7,143.6L302.1,143.9L302.5,144.2L302.8,144.6L303.2,144.9L303.6,145.2L304,145.5L304.4,145.8L304.7,146.1L305.1,146.4L305.5,146.7L305.9,147L306.2,147.3L306.6,147.6L307,147.9L307.4,148.2L307.7,148.5L308.1,148.8L308.5,149.1L308.9,149.4L309.3,149.8L309.6,150.1L310,150.4L310.4,150.7L310.8,151.1L311.1,151.4L311.5,151.8L311.9,152.1L312.3,152.5L312.6,152.9L313,153.2L313.4,153.6L313.8,154L314.2,154.5L314.5,154.9L314.9,155.4L315.3,155.8L315.7,156.3L316,156.8L316.4,157.4L316.8,157.9L317.2,158.5L317.5,159.1L317.9,159.8L318.3,160.5L318.7,161.2L319.1,162L319.4,162.8L319.8,163.7L320.2,164.7L320.6,165.8L320.9,166.9L321.3,168.2L321.7,169.6L322.1,171.1L322.4,172.8L322.8,174.8L323.2,177L323.6,179.5" stroke-width="2.4" class="u"/></svg>
<figcaption>One full turn, 0 to 2π. Cover the table and name all six.</figcaption>
</figure>

```ng-fill
id: gallery-fill
title: Name, domain, range
cols: Graph | x not allowed | Range
row: A: sin | [[none]] | [[$[-1,1]$]]
row: B: cos | [[none]] | [[$[-1,1]$]]
row: C: tan | [[$(2n+1)\frac\pi2$]] | [[$\mathbf R$]]
row: D: cosec | [[$n\pi$]] | [[$y\le-1$ or $y\ge1$]]
row: E: sec | [[$(2n+1)\frac\pi2$]] | [[$y\le-1$ or $y\ge1$]]
row: F: cot | [[$n\pi$]] | [[$\mathbf R$]]
```

[[Domain|domain]]: all real numbers except those in the middle column.

```ng-draw
id: draw-gallery
title: Draw all six from memory
svg: ref: notes#gallery
time: 8
```

**In one breath:** Two waves in [−1, 1], two that avoid (−1, 1), two that take all values.

## All the walks with the same height

*Class work only in the CBSE syllabus*

<figure class="fig" id="level">
<svg viewBox="0 0 346 112" role="img" aria-label="The line at height one half meets the sine curve at pi over 6, 5 pi over 6, 13 pi over 6 and so on" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18,62L339.6,62" stroke-opacity="0.35"/><path d="M334.2,59.5L339.6,62L334.2,64.5"/><path d="M24,108L24,14" stroke-opacity="0.35"/><path d="M21.5,19.4L24,14L26.5,19.4"/><path d="M174.8,59L174.8,65"/><text x="164.8" y="56" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2π</text><path d="M325.6,59L325.6,65"/><text x="315.6" y="56" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4π</text><path d="M24,62L26.5,57.8L29,53.7L31.5,49.6L34.1,45.7L36.6,42L39.1,38.5L41.6,35.2L44.1,32.3L46.6,29.6L49.1,27.4L51.6,25.5L54.2,24L56.7,22.9L59.2,22.2L61.7,22L64.2,22.2L66.7,22.9L69.2,24L71.8,25.5L74.3,27.4L76.8,29.6L79.3,32.3L81.8,35.2L84.3,38.5L86.8,42L89.3,45.7L91.9,49.6L94.4,53.7L96.9,57.8L99.4,62L101.9,66.2L104.4,70.3L106.9,74.4L109.5,78.3L112,82L114.5,85.5L117,88.8L119.5,91.7L122,94.4L124.5,96.6L127,98.5L129.6,100L132.1,101.1L134.6,101.8L137.1,102L139.6,101.8L142.1,101.1L144.6,100L147.2,98.5L149.7,96.6L152.2,94.4L154.7,91.7L157.2,88.8L159.7,85.5L162.2,82L164.7,78.3L167.3,74.4L169.8,70.3L172.3,66.2L174.8,62L177.3,57.8L179.8,53.7L182.3,49.6L184.8,45.7L187.4,42L189.9,38.5L192.4,35.2L194.9,32.3L197.4,29.6L199.9,27.4L202.4,25.5L205,24L207.5,22.9L210,22.2L212.5,22L215,22.2L217.5,22.9L220,24L222.5,25.5L225.1,27.4L227.6,29.6L230.1,32.3L232.6,35.2L235.1,38.5L237.6,42L240.1,45.7L242.7,49.6L245.2,53.7L247.7,57.8L250.2,62L252.7,66.2L255.2,70.3L257.7,74.4L260.2,78.3L262.8,82L265.3,85.5L267.8,88.8L270.3,91.7L272.8,94.4L275.3,96.6L277.8,98.5L280.4,100L282.9,101.1L285.4,101.8L287.9,102L290.4,101.8L292.9,101.1L295.4,100L297.9,98.5L300.5,96.6L303,94.4L305.5,91.7L308,88.8L310.5,85.5L313,82L315.5,78.3L318.1,74.4L320.6,70.3L323.1,66.2L325.6,62" stroke="#E0B400" stroke-width="3"/><path d="M24,42L334,42" stroke-dasharray="4 4" stroke-opacity="0.6"/><circle cx="36.6" cy="42" r="4" fill="currentColor" stroke="none"/><path d="M36.6,42L36.6,62" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="40.6" y="77" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">π/6</text><circle cx="86.8" cy="42" r="4" fill="currentColor" stroke="none"/><path d="M86.8,42L86.8,62" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="86.8" y="77" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">5π/6</text><circle cx="187.4" cy="42" r="4" fill="currentColor" stroke="none"/><path d="M187.4,42L187.4,62" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="187.4" y="77" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">13π/6</text><circle cx="237.6" cy="42" r="4" fill="currentColor" stroke="none"/><path d="M237.6,42L237.6,62" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="237.6" y="77" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">17π/6</text><text x="18" y="46" font-size="11" text-anchor="end" fill="currentColor" stroke="none">½</text></svg>
<figcaption>Height ½ comes twice in every turn.</figcaption>
</figure>

$\sin x=\dfrac12$ has not one solution but endlessly many. In one turn there are two, mirror images left and right: $\frac\pi6$ and $\frac{5\pi}6$. Then add full turns:

$$x=2n\pi+\frac\pi6\quad\text{or}\quad x=2n\pi+\frac{5\pi}6$$

For $\cos x=\dfrac12$ the two are mirror images above and below: $\pm\dfrac\pi3$.

```ng-explain
id: level-check
prompt: Find all x from 0 to 2π with sin x = −1/2, and with tan x = 1.
lines: 2
answer: sin x = −1/2: 7π/6 and 11π/6. tan x = 1: π/4 and 5π/4.
```

**In one breath:** One height, two points in each turn, then add 2nπ.

## cos (x + y): two equal chords

*NCERT 3.4, identity 3, Fig 3.14*

$\cos(x+y)$ is **not** $\cos x+\cos y$. Try 60° and 60°: $\cos120^\circ=-\frac12$, but the sum is 1. What is it, then?

```ng-figure
id: addproof
title: Four points on the unit circle
svg:
<svg viewBox="0 0 310 218" role="img" aria-label="Unit circle with four points. The chords P1P3 and P2P4 both span the angle x plus y" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20,112L226,112" stroke-opacity="0.35"/><path d="M220.6,109.5L226,112L220.6,114.5"/><path d="M120,210L120,12" stroke-opacity="0.35"/><path d="M117.5,17.4L120,12L122.5,17.4"/><circle cx="120" cy="112" r="84" stroke-opacity="0.35"/><path d="M120,112L112.7,28.3L204,112Z" fill="#E0B400" fill-opacity="0.25" stroke="none"/><path d="M120,112L184.3,58L168.2,180.8Z" class="uf" fill-opacity="0.15" stroke="none"/><path d="M120,112L184.3,58"/><circle cx="184.3" cy="58" r="4" fill="currentColor" stroke="none"/><path d="M120,112L112.7,28.3"/><circle cx="112.7" cy="28.3" r="4" fill="currentColor" stroke="none"/><path d="M120,112L168.2,180.8"/><circle cx="168.2" cy="180.8" r="4" fill="currentColor" stroke="none"/><path d="M120,112L204,112"/><circle cx="204" cy="112" r="4" fill="currentColor" stroke="none"/><path d="M112.7,28.3L204,112" stroke="#E0B400" stroke-width="3"/><path d="M184.3,58L168.2,180.8" class="u" stroke-width="3"/><path d="M144,112L144,110.7L143.9,109.4L143.7,108.2L143.4,106.9L143.1,105.6L142.8,104.4L142.3,103.2L141.8,102L141.3,100.8L140.6,99.7L139.9,98.6L139.2,97.6L138.4,96.6"/><path d="M143,92.7L141.9,91.5L140.8,90.4L139.6,89.3L138.4,88.3L137.1,87.3L135.7,86.5L134.4,85.7L132.9,84.9L131.5,84.3L130,83.7L128.5,83.2L126.9,82.8L125.4,82.5L123.8,82.2L122.2,82.1L120.6,82L119,82L117.4,82.1"/><path d="M144,112L144,113.3L143.9,114.6L143.7,115.8L143.5,117.1L143.2,118.3L142.8,119.5L142.3,120.8L141.8,121.9L141.3,123.1L140.7,124.2L140,125.3L139.3,126.3L138.5,127.3L137.6,128.3L136.7,129.2L135.8,130.1L134.8,130.9L133.8,131.7"/><text x="153.8" y="103.7" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="135.7" y="78.1" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><text x="152.4" y="135.9" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">−y</text><text x="192.3" y="56" font-size="12" text-anchor="start" fill="currentColor" stroke="none">P₁ (cos x, sin x)</text><text x="103.7" y="26.3" font-size="12" text-anchor="end" fill="currentColor" stroke="none">P₂ at x + y</text><text x="176.2" y="190.8" font-size="12" text-anchor="start" fill="currentColor" stroke="none">P₃ (cos y, −sin y)</text><text x="211" y="105" font-size="12" text-anchor="start" fill="currentColor" stroke="none">P₄ (1, 0)</text></svg>
caption: Both triangles have the angle x + y between two radii, so the chords are equal.
part: 134, 48 | Chord P₂P₄ | It spans the angle from 0 to x + y.
part: 173, 146 | Chord P₁P₃ | It spans the angle from −y to x: again x + y.
```

:::formula Cosine of a sum
$$\begin{aligned}\cos(x+y)=\ &\cos x\cos y\\&-\sin x\sin y\end{aligned}$$
:::

Try it out first, with 60° twice:

$$\frac14-\frac34=-\frac12$$

**Proof.** The [[distance formula|distance-formula]] and $\sin^2+\cos^2=1$ give

$$\begin{aligned}P_1P_3^2&=(\cos x-\cos y)^2+(\sin x+\sin y)^2\\&=2-2(\cos x\cos y-\sin x\sin y)\\[4pt]P_2P_4^2&=(\cos(x+y)-1)^2+\sin^2(x+y)\\&=2-2\cos(x+y)\end{aligned}$$

The chords are equal, so the brackets are equal.

```ng-video
id: video-cos-sum
title: Proof of angle addition formula for cosine | Trigonometry | Khan Academy
youtube: https://www.youtube.com/watch?v=0VBQnR2h8XM
channel: Khan Academy
note: A second proof, with triangles. Which of the two would you rather write in an exam?
```

```ng-derive
id: derive-cos-sum
title: Prove the formula for cos (x + y)
prompt: Using four points on the unit circle and the distance formula, prove that cos (x + y) = cos x cos y − sin x sin y.
time: 8
check: Unit circle with $P_1$ at $x$, $P_2$ at $x+y$, $P_3$ at $-y$, $P_4(1,0)$ and their coordinates | 1.5
check: $P_1P_3=P_2P_4$, because both chords span the angle $x+y$ (congruent triangles) | 1
check: $P_1P_3^2=2-2(\cos x\cos y-\sin x\sin y)$ | 1
check: $P_2P_4^2=2-2\cos(x+y)$ | 1
check: Equate and write the result | 0.5
```

**In one breath:** Equal angles, equal chords, and the distance formula does the rest.

## One formula makes four

*NCERT 3.4, identities 4 to 8*

**Put −y for y.** cos swallows the minus, sin passes it on:

$$\begin{aligned}\cos(x-y)=\ &\cos x\cos y\\&+\sin x\sin y\end{aligned}$$

**Put $x=\frac\pi2$ in it:** $\cos\left(\frac\pi2-y\right)=\sin y$. So cosine and sine change places when you take the angle from $\frac\pi2$.

**Use this to change cos into sin:**

$$\sin(x+y)=\cos\left(\left(\tfrac\pi2-x\right)-y\right)$$

Open the right side:

:::formula Sine of a sum and a difference
$$\begin{aligned}\sin(x+y)=\ &\sin x\cos y\\&+\cos x\sin y\\[4pt]\sin(x-y)=\ &\sin x\cos y\\&-\cos x\sin y\end{aligned}$$
:::

```ng-mnemonic
id: mn-sum
title: Which formula mixes, which changes the sign?
trick: **S**ine is **s**ociable and keeps its **s**ign. **C**osine keeps to its **c**lan and **c**hanges it.
meaning: Sine mixes: sin cos + cos sin, with the sign you started with.
meaning: Cosine: cos cos, sin sin, with the opposite sign.
prompt: In the formulas for sin (x + y) and cos (x + y): who mixes, who flips the sign?
```

```ng-explain
id: sum-check
prompt: Write as one value: sin 50° cos 20° − cos 50° sin 20°, and cos 40° cos 20° − sin 40° sin 20°.
lines: 2
answer: sin(50° − 20°) = sin 30° = 1/2. cos(40° + 20°) = cos 60° = 1/2.
```

**In one breath:** Swap y for −y, or x for π/2 − x, and one proof gives all four.

## Quarter turns and half turns

*NCERT 3.4, identities 5, 6, 9 · Exercise 3.3, Q 8, 9*

<figure class="fig" id="four">
<svg viewBox="0 0 310 204" role="img" aria-label="The points for x, pi minus x, pi plus x and two pi minus x form a rectangle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M63,102L259,102" stroke-opacity="0.35"/><path d="M253.6,99.5L259,102L253.6,104.5"/><path d="M155,192L155,10" stroke-opacity="0.35"/><path d="M152.5,15.4L155,10L157.5,15.4"/><circle cx="155" cy="102" r="74"/><path d="M155,102L217.8,62.8"/><path d="M217.8,102L217.8,62.8" stroke="#E0B400" stroke-width="3"/><circle cx="217.8" cy="62.8" r="4" fill="currentColor" stroke="none"/><text x="225.8" y="58.8" font-size="13" text-anchor="start" fill="currentColor" stroke="none">x</text><path d="M155,102L92.2,62.8"/><path d="M92.2,102L92.2,62.8" stroke="#E0B400" stroke-width="3"/><circle cx="92.2" cy="62.8" r="4" fill="currentColor" stroke="none"/><text x="84.2" y="58.8" font-size="13" text-anchor="end" fill="currentColor" stroke="none">π − x</text><path d="M155,102L92.2,141.2"/><path d="M92.2,102L92.2,141.2" stroke="#E0B400" stroke-width="3"/><circle cx="92.2" cy="141.2" r="4" fill="currentColor" stroke="none"/><text x="84.2" y="155.2" font-size="13" text-anchor="end" fill="currentColor" stroke="none">π + x</text><path d="M155,102L217.8,141.2"/><path d="M217.8,102L217.8,141.2" stroke="#E0B400" stroke-width="3"/><circle cx="217.8" cy="141.2" r="4" fill="currentColor" stroke="none"/><text x="225.8" y="155.2" font-size="13" text-anchor="start" fill="currentColor" stroke="none">2π − x</text><path d="M92.2,102L217.8,102" class="u" stroke-width="3"/></svg>
<figcaption>Four points, one rectangle: the same sizes, only the signs differ.</figcaption>
</figure>

$\pi-x$, $\pi+x$ and $2\pi-x$ give the **same function of $x$**, only the sign can change.

<figure class="fig" id="qturn">
<svg viewBox="0 0 270 200" role="img" aria-label="Turning the point (a, b) through a quarter turn gives (minus b, a)" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24,100L228,100" stroke-opacity="0.35"/><path d="M222.6,97.5L228,100L222.6,102.5"/><path d="M120,194L120,4" stroke-opacity="0.35"/><path d="M117.5,9.4L120,4L122.5,9.4"/><circle cx="120" cy="100" r="78"/><path d="M120,100L187.5,61"/><path d="M120,100L81,32.5"/><path d="M187.5,100L187.5,61" stroke="#E0B400" stroke-width="3"/><path d="M120,100L187.5,100" class="u" stroke-width="3"/><path d="M81,100L81,32.5" class="u" stroke-width="3"/><path d="M120,100L81,100" stroke="#E0B400" stroke-width="3"/><path d="M140.8,88L140.1,86.9L139.4,85.9L138.7,84.9L137.8,83.9L137,83L136.1,82.2L135.1,81.3L134.1,80.6L133.1,79.9L132,79.2L130.9,78.6L129.8,78.1L128.6,77.6L127.4,77.2L126.2,76.8L125,76.5L123.8,76.3L122.5,76.1L121.3,76L120,76L118.7,76L117.5,76.1L116.2,76.3L115,76.5L113.8,76.8L112.6,77.2L111.4,77.6L110.2,78.1L109.1,78.6L108,79.2"/><path d="M114,79.5L108,79.2L112.1,74.8"/><circle cx="187.5" cy="61" r="4" fill="currentColor" stroke="none"/><circle cx="81" cy="32.5" r="4" fill="currentColor" stroke="none"/><text x="195.5" y="59" font-size="13" text-anchor="start" fill="currentColor" stroke="none">(a, b)</text><text x="75" y="26.5" font-size="13" text-anchor="end" fill="currentColor" stroke="none">(−b, a)</text><text x="136" y="70" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">90°</text></svg>
<figcaption>A quarter turn swaps across and height: (a, b) becomes (−b, a).</figcaption>
</figure>

After a **quarter** turn across and height change places: $\sin\left(\frac\pi2+x\right)=\cos x$ and $\cos\left(\frac\pi2+x\right)=-\sin x$.

:::formula Two steps for allied angles
**Name:** with $\pi$ or $2\pi$ it stays; with $\frac\pi2$ or $\frac{3\pi}2$ sin and cos swap (also tan and cot, sec and cosec)

**Sign:** take $x$ small, find the quadrant, read the sign of the **old** function there
:::

These are the **[[allied angles|allied-angles]]**. $\sin\left(\frac{3\pi}2+x\right)$: the name changes to cos; quadrant IV, where sine is negative: $-\cos x$.

```ng-fill
id: allied-fill
title: Name first, then sign
cols: Given | Becomes
row: $\cos(\pi-x)$ | [[$-\cos x$]]
row: $\sin(\pi+x)$ | [[$-\sin x$]]
row: $\tan(\pi+x)$ | [[$\tan x$]]
row: $\cos(\frac{3\pi}2+x)$ | [[$\sin x$]]
row: $\cot(\frac{3\pi}2-x)$ | [[$\tan x$]]
row: $\sin(2\pi-x)$ | [[$-\sin x$]]
```

**In one breath:** Half turns keep the name, quarter turns swap it; the quadrant gives the sign.

## New exact values: 15° and 75°

*NCERT Examples 11, 12 · Exercise 3.3, Q 5*

:::skeleton Worked example: cos 105° (3 marks)
$\cos105^\circ=\cos(60^\circ+45^\circ)$ [½]

$=\cos60^\circ\cos45^\circ-\sin60^\circ\sin45^\circ$ [1]

$=\dfrac12\cdot\dfrac1{\sqrt2}-\dfrac{\sqrt3}2\cdot\dfrac1{\sqrt2}$ [½]

$$=\boxed{\frac{1-\sqrt3}{2\sqrt2}}$$ [1]
:::

Negative, as it must be in quadrant II.

```ng-explain
id: exact-check
prompt: Find sin 75° as an exact value. Which cosine is equal to it?
lines: 3
answer: sin(45° + 30°) = (1/√2)(√3/2) + (1/√2)(1/2) = (√3 + 1)/(2√2) ≈ 0.966. It equals cos 15°.
```

**In one breath:** Split the angle into 30, 45, 60 and use the sum formula.

## tan and cot of a sum

*NCERT 3.4, identities 10 to 13 · Examples 12 to 14 · Exercise 3.3, Q 7*

Divide $\sin(x+y)$ by $\cos(x+y)$, then divide above and below by $\cos x\cos y$:

:::formula Tangent of a sum and a difference
$$\tan(x+y)=\frac{\tan x+\tan y}{1-\tan x\tan y}$$

$$\tan(x-y)=\frac{\tan x-\tan y}{1+\tan x\tan y}$$
:::

Dividing by $\sin x\sin y$ gives the [[cotangent]]:

$$\cot(x\pm y)=\frac{\cot x\cot y\mp1}{\cot y\pm\cot x}$$

All tangents and cotangents in the line must exist.

A useful case is $y=\dfrac\pi4$, because $\tan\dfrac\pi4=1$:

$$\tan\left(\frac\pi4+x\right)=\frac{1+\tan x}{1-\tan x}$$

```ng-numerical
id: num-tan-sum
title: Tangent of a sum
question: $\tan x=\dfrac1{ {{a}} }$ and $\tan y=\dfrac1{ {{b}} }$. Find $\tan(x+y)$ as a decimal.
var: a | 2 | 6 | 1
var: b | 3 | 9 | 1
let: S = a+b
let: D = a*b-1
answer: (a+b)/(a*b-1)
dp: 3
tol: 1
step: Multiply above and below by ${{a}}\times{{b}}$:
step: $\tan(x+y)=\dfrac{ {{a}}+{{b}} }{ {{a}}\times{{b}}-1}=\dfrac{ {{S}} }{ {{D}} }=$ **{{(a+b)/(a*b-1):3}}**
```

**In one breath:** Sum over one minus product; for the difference both signs turn.

## Double the angle

*NCERT 3.4, identities 14 to 16 · Exercise 3.3, Q 23, 24*

<figure class="fig" id="double">
<svg viewBox="0 0 324 164" role="img" aria-label="An isosceles triangle with sides 1 and top angle 2x, cut into two right triangles" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20,90L134.8,29L134.8,151Z"/><path d="M20,90L134.8,90" class="u" stroke-width="3"/><path d="M134.8,90L134.8,29" stroke="#E0B400" stroke-width="3"/><path d="M134.8,90L134.8,151" stroke="#E0B400" stroke-width="3"/><path d="M48,90L48,88.5L47.8,87L47.6,85.5L47.3,84L47,82.5L46.5,81L46,79.6L45.4,78.2L44.7,76.9"/><path d="M44.7,103.1L45.4,101.8L46,100.4L46.5,99L47,97.5L47.3,96L47.6,94.5L47.8,93L48,91.5L48,90"/><text x="58" y="84" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="58" y="103" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="70" y="54" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="70" y="134" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="141.8" y="64" font-size="12" text-anchor="start" fill="currentColor" stroke="none">sin x</text><text x="141.8" y="124" font-size="12" text-anchor="start" fill="currentColor" stroke="none">sin x</text><text x="98" y="85" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">cos x</text><text x="192" y="84" font-size="12" text-anchor="start" fill="currentColor" stroke="none">area = sin x cos x</text><text x="192" y="106" font-size="12" text-anchor="start" fill="currentColor" stroke="none">area = ½ sin 2x</text></svg>
<figcaption>One triangle, its area found in two ways.</figcaption>
</figure>

The sum formula with $y=x$ gives the same, and more:

:::formula Double angle
$$\sin2x=2\sin x\cos x$$

$$\begin{aligned}\cos2x&=\cos^2x-\sin^2x\\&=2\cos^2x-1\\&=1-2\sin^2x\end{aligned}$$

$$\tan2x=\frac{2\tan x}{1-\tan^2x}$$
:::

With $t=\tan x$: $\ \sin2x=\dfrac{2t}{1+t^2}$ and $\cos2x=\dfrac{1-t^2}{1+t^2}$.

:::tip 2x may stand for any angle
$\sin6x=2\sin3x\cos3x$

$\cos x=1-2\sin^2\frac x2$
:::

```ng-explain
id: double-check
prompt: sin x = 3/5 with x in quadrant II. Find sin 2x and cos 2x. In which quadrant is 2x?
lines: 3
answer: cos x = −4/5. sin 2x = −24/25, cos 2x = 1 − 18/25 = 7/25. Sine negative, cosine positive: quadrant IV.
```

**In one breath:** sin 2x = 2 sin x cos x; cos 2x has three faces, choose the one that helps.

## Squares are waves, too

*NCERT Example 22*

Read two faces of $\cos2x$ backwards:

:::formula Squares without squares
$$\sin^2x=\frac{1-\cos2x}2$$

$$\cos^2x=\frac{1+\cos2x}2$$
:::

<figure class="fig" id="sq">
<svg viewBox="0 0 330 128" role="img" aria-label="The curve of sine squared swings between 0 and 1 about one half, twice as fast as the sine" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18,104L322,104" stroke-opacity="0.35"/><path d="M316.6,101.5L322,104L316.6,106.5"/><path d="M24,112L24,14" stroke-opacity="0.35"/><path d="M21.5,19.4L24,14L26.5,19.4"/><path d="M24,104L26.4,103.8L28.8,103.2L31.2,102.1L33.6,100.7L36,98.9L38.5,96.7L40.9,94.2L43.3,91.4L45.7,88.3L48.1,85L50.5,81.5L52.9,77.7L55.3,73.9L57.7,70L60.1,66L62.5,62L64.9,58.1L67.4,54.3L69.8,50.5L72.2,47L74.6,43.7L77,40.6L79.4,37.8L81.8,35.3L84.2,33.1L86.6,31.3L89,29.9L91.4,28.8L93.8,28.2L96.3,28L98.7,28.2L101.1,28.8L103.5,29.9L105.9,31.3L108.3,33.1L110.7,35.3L113.1,37.8L115.5,40.6L117.9,43.7L120.3,47L122.8,50.5L125.2,54.3L127.6,58.1L130,62L132.4,66L134.8,70L137.2,73.9L139.6,77.7L142,81.5L144.4,85L146.8,88.3L149.2,91.4L151.7,94.2L154.1,96.7L156.5,98.9L158.9,100.7L161.3,102.1L163.7,103.2L166.1,103.8L168.5,104L170.9,103.8L173.3,103.2L175.7,102.1L178.1,100.7L180.6,98.9L183,96.7L185.4,94.2L187.8,91.4L190.2,88.3L192.6,85L195,81.5L197.4,77.7L199.8,73.9L202.2,70L204.6,66L207.1,62L209.5,58.1L211.9,54.3L214.3,50.5L216.7,47L219.1,43.7L221.5,40.6L223.9,37.8L226.3,35.3L228.7,33.1L231.1,31.3L233.5,29.9L236,28.8L238.4,28.2L240.8,28L243.2,28.2L245.6,28.8L248,29.9L250.4,31.3L252.8,33.1L255.2,35.3L257.6,37.8L260,40.6L262.4,43.7L264.9,47L267.3,50.5L269.7,54.3L272.1,58.1L274.5,62L276.9,66L279.3,70L281.7,73.9L284.1,77.7L286.5,81.5L288.9,85L291.3,88.3L293.8,91.4L296.2,94.2L298.6,96.7L301,98.9L303.4,100.7L305.8,102.1L308.2,103.2L310.6,103.8L313,104" stroke="#E0B400" stroke-width="3"/><path d="M24,66L314,66" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="18" y="32" font-size="11" text-anchor="end" fill="currentColor" stroke="none">1</text><text x="20" y="70" font-size="11" text-anchor="end" fill="currentColor" stroke="none">½</text><path d="M96.3,101L96.3,107"/><text x="96.3" y="121" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π/2</text><path d="M168.5,101L168.5,107"/><text x="168.5" y="121" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π</text><path d="M240.8,101L240.8,107"/><text x="240.8" y="121" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3π/2</text><path d="M313,101L313,107"/><text x="313" y="121" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2π</text><text x="168.5" y="40" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">sin² x</text></svg>
<figcaption>sin² x is itself a wave: around ½, with period π.</figcaption>
</figure>

Class 12 needs both lines.

```ng-explain
id: squares-check
prompt: Without a table: sin² 15° = ? Then name the greatest and least value of 3 sin²x + 1.
lines: 2
answer: (1 − cos 30°)/2 = (2 − √3)/4 ≈ 0.067. Greatest 4, least 1.
```

**In one breath:** A square of sin or cos is a wave of the double angle.

## Halve the angle

*NCERT Examples 20, 21 · Miscellaneous Exercise, Q 8 to 10*

Put $\dfrac x2$ for $x$ in the last two formulas:

$$\sin^2\frac x2=\frac{1-\cos x}2,\quad\cos^2\frac x2=\frac{1+\cos x}2$$

:::skeleton Worked example: half angles (5 marks)
*$\tan x=\dfrac{24}7$ with $\pi<x<\dfrac{3\pi}2$. Find $\sin\dfrac x2$, $\cos\dfrac x2$, $\tan\dfrac x2$.*

**Where is x/2?** $\dfrac\pi2<\dfrac x2<\dfrac{3\pi}4$: quadrant II [1]

$\sec^2x=1+\dfrac{576}{49}=\dfrac{625}{49}$, and in III $\cos x=-\dfrac7{25}$ [1]

$\sin^2\dfrac x2=\dfrac12\left(1+\dfrac7{25}\right)=\dfrac{16}{25}$, so $\sin\dfrac x2=\dfrac45$ [1]

$\cos^2\dfrac x2=\dfrac12\left(1-\dfrac7{25}\right)=\dfrac9{25}$, so $\cos\dfrac x2=-\dfrac35$ [1]

$\tan\dfrac x2=-\dfrac43$ [1]
:::

:::tip Halve the quadrant line first
x in quadrant III does **not** put x/2 in III. Halve the inequality, then take the signs.
:::

```ng-video
id: video-half
title: Strategy for finding half angle ratios | Trigonometric functions | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=cEqgFt3LnWY
channel: Khan Academy India - English
note: Write the interval for x/2 before he does.
```

```ng-explain
id: half-check
prompt: Find tan 22.5° from tan 45° = 1. (Let t = tan 22.5° and use the formula for tan 2x.)
lines: 3
answer: 2t = 1 − t², so t² + 2t − 1 = 0 and t = −1 ± √2. It is positive: √2 − 1 ≈ 0.414.
```

**In one breath:** Halve the interval, use cos x, then take the right sign.

## Three times the angle

*NCERT 3.4, identities 17 to 19 · Exercise 3.3, Q 25*

Write $3x=2x+x$ and replace $\cos^2x$ by $1-\sin^2x$:

:::formula Triple angle
$\sin3x=3\sin x-4\sin^3x$

$\cos3x=4\cos^3x-3\cos x$

$$\tan3x=\frac{3\tan x-\tan^3x}{1-3\tan^2x}$$
:::

```ng-mnemonic
id: mn-triple
title: 3 and 4 in the triple angle
trick: **S**ine **s**tarts **s**mall: 3, then 4. **C**osine **c**ounts down: 4, then 3.
meaning: sin 3x = 3 sin x − 4 sin³ x.
meaning: cos 3x = 4 cos³ x − 3 cos x. In both the cube carries the 4.
prompt: Which numbers stand in sin 3x and in cos 3x, and in which order?
```

Check with 30°: $3\cdot\frac12-4\cdot\frac18=1=\sin90^\circ$.

```ng-derive
id: derive-sin3x
title: Prove the formula for sin 3x
prompt: Prove that $\sin3x=3\sin x-4\sin^3x$.
time: 5
check: $\sin3x=\sin(2x+x)=\sin2x\cos x+\cos2x\sin x$ | 1
check: $=2\sin x\cos^2x+(1-2\sin^2x)\sin x$ | 1
check: $\cos^2x=1-\sin^2x$ and collect: $3\sin x-4\sin^3x$ | 1
```

**In one breath:** 3x = 2x + x, and everything back to one function.

## Sums into products

*NCERT 3.4, identity 20 · Examples 15 to 17 · Exercise 3.3, Q 11 to 21*

:::formula Sum to product
$\text{Half sum }S=\dfrac{x+y}2$

$\text{Half difference }D=\dfrac{x-y}2$

$$\begin{aligned}\sin x+\sin y&=2\sin S\cos D\\\sin x-\sin y&=2\cos S\sin D\\\cos x+\cos y&=2\cos S\cos D\\\cos x-\cos y&=-2\sin S\sin D\end{aligned}$$
:::

Why? $x=S+D$ and $y=S-D$. Write both sum formulas and add: half of the terms cancel.

In a product, factors **cancel**.

:::skeleton Worked example: cancel the common factor (3 marks)
*Prove $\dfrac{\sin7x+\sin3x}{\cos7x+\cos3x}=\tan5x$.*

Numerator: $2\sin5x\cos2x$ [1]

Denominator: $2\cos5x\cos2x$ [1]

$2\cos2x$ cancels: $\dfrac{\sin5x}{\cos5x}=\tan5x$ [1]
:::

:::tip The odd one out
Only cos x − cos y carries a **minus**. For $0<y<x<\pi$ the left side is negative, so the right side must be, too.
:::

```ng-video
id: video-sum-product
title: Eq. sums and prod. by angle add. prop. | Trigonometric functions | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=7E1abZqWHgs
channel: Khan Academy India - English
note: Stop at the question, name S and D, and finish the line yourself.
```

```ng-explain
id: sumprod-check
prompt: Write sin 5x + sin x and cos 5x − cos x as products. Then find cos 75° + cos 15°.
lines: 3
answer: 2 sin 3x cos 2x; −2 sin 3x sin 2x. 2 cos 45° cos 30° = √6/2 ≈ 1.22.
```

**In one breath:** Half sum, half difference, and a minus only for cos − cos.

## Products into sums

*NCERT 3.4, identity 21 · Example 19 · Miscellaneous Exercise, Q 1*

The same lines, read from right to left:

:::formula Product to sum
$2\sin x\cos y=\sin(x+y)+\sin(x-y)$

$2\cos x\cos y=\cos(x+y)+\cos(x-y)$

$2\sin x\sin y=\cos(x-y)-\cos(x+y)$
:::

$2\cos5x\cos x=\cos6x+\cos4x$: a sum again, ready to be added up or integrated.

```ng-explain
id: prodsum-check
prompt: Find 2 sin 75° sin 15° and 2 sin 45° cos 15° without a table for 15° or 75°.
lines: 2
answer: cos 60° − cos 90° = 1/2. sin 60° + sin 30° = (√3 + 1)/2.
```

**In one breath:** Two times a product is a sum of two waves.

## How to prove an identity

*NCERT Exercise 3.3 · Miscellaneous Exercise, Q 2 to 7*

1. **Start from the longer side** and end at the other.
2. **Look at the angles.** 7x and 5x with a plus or minus: sum to product. 2x and x: double angle.
3. **Pair cleverly:** first with last, so that the half sums agree.
4. Stuck? Write everything in **sin and cos**.

:::skeleton Worked example: pair first with last (3 marks)
*Prove that*

$$\frac{\cos5x+\cos3x+\cos x}{\sin5x+\sin3x+\sin x}=\cot3x$$

Pair $5x$ with $x$: numerator $2\cos3x\cos2x+\cos3x$ [1]

Denominator: $2\sin3x\cos2x+\sin3x$ [1]

$\dfrac{\cos3x\,(2\cos2x+1)}{\sin3x\,(2\cos2x+1)}=\cot3x$ [1]
:::

:::tip Test before you prove
Put one easy value into both sides, say 30°. If they differ, you copied the question wrongly.
:::

```ng-explain
id: prove-check
prompt: Prove (1 − cos 2x) / sin 2x = tan x.
lines: 3
answer: Numerator 2 sin²x, denominator 2 sin x cos x. The factor 2 sin x cancels, and sin x / cos x = tan x.
```

**In one breath:** Longer side, look at the angles, pair, factorise, cancel.

## Two waves make one

*NCERT Example 15, the same idea*

<figure class="fig" id="sum">
<svg viewBox="0 0 330 150" role="img" aria-label="Sine and cosine dashed, their sum solid: again a wave, with height root 2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18,78L327,78" stroke-opacity="0.35"/><path d="M321.6,75.5L327,78L321.6,80.5"/><path d="M24,137.2L24,16.8" stroke-opacity="0.35"/><path d="M21.5,22.2L24,16.8L26.5,22.2"/><path d="M96.3,75L96.3,81"/><text x="82.3" y="94" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π/2</text><path d="M168.5,75L168.5,81"/><text x="179.5" y="72" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">π</text><path d="M240.8,75L240.8,81"/><text x="225.8" y="72" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3π/2</text><path d="M313,75L313,81"/><text x="303" y="72" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2π</text><path d="M24,78L26.4,76L28.8,74L31.2,72.1L33.6,70.1L36,68.2L38.5,66.3L40.9,64.4L43.3,62.5L45.7,60.7L48.1,59L50.5,57.3L52.9,55.7L55.3,54.1L57.7,52.6L60.1,51.1L62.5,49.8L64.9,48.5L67.4,47.3L69.8,46.1L72.2,45.1L74.6,44.1L77,43.3L79.4,42.5L81.8,41.9L84.2,41.3L86.6,40.8L89,40.5L91.4,40.2L93.8,40.1L96.3,40L98.7,40.1L101.1,40.2L103.5,40.5L105.9,40.8L108.3,41.3L110.7,41.9L113.1,42.5L115.5,43.3L117.9,44.1L120.3,45.1L122.8,46.1L125.2,47.3L127.6,48.5L130,49.8L132.4,51.1L134.8,52.6L137.2,54.1L139.6,55.7L142,57.3L144.4,59L146.8,60.7L149.2,62.5L151.7,64.4L154.1,66.3L156.5,68.2L158.9,70.1L161.3,72.1L163.7,74L166.1,76L168.5,78L170.9,80L173.3,82L175.7,83.9L178.1,85.9L180.6,87.8L183,89.7L185.4,91.6L187.8,93.5L190.2,95.3L192.6,97L195,98.7L197.4,100.3L199.8,101.9L202.2,103.4L204.6,104.9L207.1,106.2L209.5,107.5L211.9,108.7L214.3,109.9L216.7,110.9L219.1,111.9L221.5,112.7L223.9,113.5L226.3,114.1L228.7,114.7L231.1,115.2L233.5,115.5L236,115.8L238.4,115.9L240.8,116L243.2,115.9L245.6,115.8L248,115.5L250.4,115.2L252.8,114.7L255.2,114.1L257.6,113.5L260,112.7L262.4,111.9L264.9,110.9L267.3,109.9L269.7,108.7L272.1,107.5L274.5,106.2L276.9,104.9L279.3,103.4L281.7,101.9L284.1,100.3L286.5,98.7L288.9,97L291.3,95.3L293.8,93.5L296.2,91.6L298.6,89.7L301,87.8L303.4,85.9L305.8,83.9L308.2,82L310.6,80L313,78" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 4"/><path d="M24,40L26.4,40.1L28.8,40.2L31.2,40.5L33.6,40.8L36,41.3L38.5,41.9L40.9,42.5L43.3,43.3L45.7,44.1L48.1,45.1L50.5,46.1L52.9,47.3L55.3,48.5L57.7,49.8L60.1,51.1L62.5,52.6L64.9,54.1L67.4,55.7L69.8,57.3L72.2,59L74.6,60.7L77,62.5L79.4,64.4L81.8,66.3L84.2,68.2L86.6,70.1L89,72.1L91.4,74L93.8,76L96.3,78L98.7,80L101.1,82L103.5,83.9L105.9,85.9L108.3,87.8L110.7,89.7L113.1,91.6L115.5,93.5L117.9,95.3L120.3,97L122.8,98.7L125.2,100.3L127.6,101.9L130,103.4L132.4,104.9L134.8,106.2L137.2,107.5L139.6,108.7L142,109.9L144.4,110.9L146.8,111.9L149.2,112.7L151.7,113.5L154.1,114.1L156.5,114.7L158.9,115.2L161.3,115.5L163.7,115.8L166.1,115.9L168.5,116L170.9,115.9L173.3,115.8L175.7,115.5L178.1,115.2L180.6,114.7L183,114.1L185.4,113.5L187.8,112.7L190.2,111.9L192.6,110.9L195,109.9L197.4,108.7L199.8,107.5L202.2,106.2L204.6,104.9L207.1,103.4L209.5,101.9L211.9,100.3L214.3,98.7L216.7,97L219.1,95.3L221.5,93.5L223.9,91.6L226.3,89.7L228.7,87.8L231.1,85.9L233.5,83.9L236,82L238.4,80L240.8,78L243.2,76L245.6,74L248,72.1L250.4,70.1L252.8,68.2L255.2,66.3L257.6,64.4L260,62.5L262.4,60.7L264.9,59L267.3,57.3L269.7,55.7L272.1,54.1L274.5,52.6L276.9,51.1L279.3,49.8L281.7,48.5L284.1,47.3L286.5,46.1L288.9,45.1L291.3,44.1L293.8,43.3L296.2,42.5L298.6,41.9L301,41.3L303.4,40.8L305.8,40.5L308.2,40.2L310.6,40.1L313,40" class="u" stroke-width="2" stroke-dasharray="5 4"/><path d="M24,40L26.4,38.1L28.8,36.2L31.2,34.5L33.6,32.9L36,31.5L38.5,30.1L40.9,28.9L43.3,27.8L45.7,26.9L48.1,26.1L50.5,25.4L52.9,24.9L55.3,24.6L57.7,24.3L60.1,24.3L62.5,24.3L64.9,24.6L67.4,24.9L69.8,25.4L72.2,26.1L74.6,26.9L77,27.8L79.4,28.9L81.8,30.1L84.2,31.5L86.6,32.9L89,34.5L91.4,36.2L93.8,38.1L96.3,40L98.7,42L101.1,44.2L103.5,46.4L105.9,48.7L108.3,51.1L110.7,53.6L113.1,56.1L115.5,58.7L117.9,61.4L120.3,64.1L122.8,66.8L125.2,69.6L127.6,72.4L130,75.2L132.4,78L134.8,80.8L137.2,83.6L139.6,86.4L142,89.2L144.4,91.9L146.8,94.6L149.2,97.3L151.7,99.9L154.1,102.4L156.5,104.9L158.9,107.3L161.3,109.6L163.7,111.8L166.1,114L168.5,116L170.9,117.9L173.3,119.8L175.7,121.5L178.1,123.1L180.6,124.5L183,125.9L185.4,127.1L187.8,128.2L190.2,129.1L192.6,129.9L195,130.6L197.4,131.1L199.8,131.4L202.2,131.7L204.6,131.7L207.1,131.7L209.5,131.4L211.9,131.1L214.3,130.6L216.7,129.9L219.1,129.1L221.5,128.2L223.9,127.1L226.3,125.9L228.7,124.5L231.1,123.1L233.5,121.5L236,119.8L238.4,117.9L240.8,116L243.2,114L245.6,111.8L248,109.6L250.4,107.3L252.8,104.9L255.2,102.4L257.6,99.9L260,97.3L262.4,94.6L264.9,91.9L267.3,89.2L269.7,86.4L272.1,83.6L274.5,80.8L276.9,78L279.3,75.2L281.7,72.4L284.1,69.6L286.5,66.8L288.9,64.1L291.3,61.4L293.8,58.7L296.2,56.1L298.6,53.6L301,51.1L303.4,48.7L305.8,46.4L308.2,44.2L310.6,42L313,40" stroke-width="3"/><path d="M60.1,78L60.1,24.3" stroke-dasharray="4 4" stroke-opacity="0.6"/><circle cx="60.1" cy="24.3" r="4" fill="currentColor" stroke="none"/><text x="70.1" y="22.3" font-size="12" text-anchor="start" fill="currentColor" stroke="none">√2, at π/4</text></svg>
<figcaption>Two waves of height 1 add to a wave of height √2, not 2.</figcaption>
</figure>

$$\begin{aligned}\sin x+\cos x&=\sqrt2\left(\tfrac1{\sqrt2}\sin x+\tfrac1{\sqrt2}\cos x\right)\\&=\sqrt2\,\sin\left(x+\tfrac\pi4\right)\end{aligned}$$

They never reach 1 together: the greatest sum is $\sqrt2$, not 2. In general a sin x + b cos x has the height $\sqrt{a^2+b^2}$, like the diagonal of a rectangle.

```ng-graph
id: graph-sum
title: Add two waves
x: x (radians) | 0 | 6.28
y: height | -6 | 6
curve: the sum | a*sin(x)+b*cos(x)
curve: greatest height | sqrt(a^2+b^2)
slider: a | $a$ | 0 | 4 | 1 | 1
slider: b | $b$ | 0 | 4 | 1 | 1
preset: 1 and 1 | a=1, b=1
preset: 3 and 4 | a=3, b=4
note: With 3 and 4 the height is 5.
```

```ng-explain
id: twowaves-check
prompt: Find the greatest and the least value of 5 sin x + 12 cos x. Can it be 14?
lines: 2
answer: √(25 + 144) = 13, so between −13 and 13. 14 is impossible.
```

**In one breath:** Waves of the same period add to one wave; the heights add like the sides of a right triangle.

## The big wheel

*NCERT 3.1: why these functions are everywhere*

<figure class="fig" id="wheel">
<svg viewBox="0 0 240 204" role="img" aria-label="A big wheel: after a sixth of a turn from the bottom the cabin has risen only a quarter of the way" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="105" cy="100" r="80"/><path d="M105,100L105,186" stroke-opacity="0.35"/><circle cx="185" cy="100" r="2.5" fill="currentColor" stroke="none"/><circle cx="174.3" cy="60" r="2.5" fill="currentColor" stroke="none"/><circle cx="145" cy="30.7" r="2.5" fill="currentColor" stroke="none"/><circle cx="105" cy="20" r="2.5" fill="currentColor" stroke="none"/><circle cx="65" cy="30.7" r="2.5" fill="currentColor" stroke="none"/><circle cx="35.7" cy="60" r="2.5" fill="currentColor" stroke="none"/><circle cx="25" cy="100" r="2.5" fill="currentColor" stroke="none"/><circle cx="35.7" cy="140" r="2.5" fill="currentColor" stroke="none"/><circle cx="65" cy="169.3" r="2.5" fill="currentColor" stroke="none"/><circle cx="105" cy="180" r="2.5" fill="currentColor" stroke="none"/><circle cx="145" cy="169.3" r="2.5" fill="currentColor" stroke="none"/><circle cx="174.3" cy="140" r="2.5" fill="currentColor" stroke="none"/><path d="M105,100L174.3,140"/><circle cx="105" cy="180" r="5" fill="currentColor" stroke="none"/><circle cx="174.3" cy="140" r="5" fill="#E0B400" stroke="none"/><path d="M105,124L106.3,124L107.5,123.9L108.8,123.7L110,123.5L111.2,123.2L112.4,122.8L113.6,122.4L114.8,121.9L115.9,121.4L117,120.8L118.1,120.1L119.1,119.4L120.1,118.7L121.1,117.8L122,117L122.8,116.1L123.7,115.1L124.4,114.1L125.1,113.1L125.8,112"/><text x="121" y="134" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">60°</text><path d="M105,140L174.3,140" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M205,180L205,140" stroke="#E0B400" stroke-width="3"/><path d="M178,140L210,140" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M105,180L210,180" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="212" y="164" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-style="italic">h</text><text x="60" y="196" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">start</text><text x="94" y="122" font-size="11" text-anchor="end" fill="currentColor" stroke="none">cos 60°</text></svg>
<figcaption>A third of the time to the top, but only a quarter of the height.</figcaption>
</figure>

The wheel has radius $R$. After an angle $x$ from the bottom, the centre is $R\cos x$ above the cabin:

$$h=R-R\cos x$$

After 2 of 6 minutes $x=60^\circ$ and $h=\frac R2$. The top is at $2R$, so you are only a **quarter** of the way up.

```ng-numerical
id: num-wheel
title: How high is the cabin?
question: A wheel of radius {{R}} m turns once in 12 minutes. How high above its lowest point is a cabin {{t}} minutes after the bottom?
var: R | 20 | 60 | 10
var: t | 1 | 5 | 1
let: d = 30*t
answer: R*(1-cos(pi*t/6))
unit: m
dp: 1
tol: 2
step: One minute is $30^\circ$, so $x={{d}}^\circ$.
step: $h=R(1-\cos x)={{R}}\,(1-\cos{{d}}^\circ)=$ **{{R*(1-cos(pi*t/6)):1}} m**
```

**In one breath:** Even turning gives uneven climbing: that is the cosine.

## The six questions, settled

1. **Arc = radius.** No: 1 radian, about 57.3°.
2. **sin 30 = −0.988.** Not broken: it took 30 radians. $30=8\pi+4.87$, a point in quadrant IV.
3. **sin 60° against sin 30°.** 0.87 is not twice 0.5. $\sin2x=2\sin x\cos x$: the factor $\cos30^\circ$ is missing.
4. **1.2.** sin x never, sec x yes.
5. **The wheel.** A quarter of the full height.
6. **The two waves.** $\sqrt2$, at $x=\frac\pi4$.

```ng-fill
id: say-fill
title: The question says … you write …
cols: The question says | You do
row: “arc”, “radius”, “angle” | [[$l=r\theta$ in radians]]
row: “lies in quadrant …” | [[identity, then the sign]]
row: a large angle | [[take away full turns]]
row: “without tables”, 15°, 75° | [[sum formula]]
row: “find sin x/2” | [[halve the interval first]]
row: sin 5x + sin 3x | [[sum to product]]
row: “prove that” | [[longer side to shorter side]]
```

**In one breath:** Walk x along the unit circle: across is cos x, up is sin x, and every formula follows from that point.
