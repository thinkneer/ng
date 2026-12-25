# Ch 7 · Alternating Current

The current in your home changes direction a hundred times a second. It still boils water, but it also does things steady current never does: it flows "through" a capacitor, it is held back by a coil that wastes no heat, and it picks one radio station out of hundreds. One question runs through the chapter: *are the voltage and the current in step?*

*Read beside the book:* [NCERT Physics Part I, Chapter 7](https://ncert.nic.in/textbook.php?leph1=7-8). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Faraday's law and self-inductance** (Ch 6): $\varepsilon=-L\,dI/dt$.
- **Capacitance** (Ch 2): $Q=CV$.
- **Simple harmonic functions** (Class 11, Oscillations): $\sin\omega t$, phase, $\omega=2\pi\nu$.
- **Power** (Class 10, Electricity): $P=VI=I^2R$.
:::

## A voltage that swings

*NCERT 7.1, 7.2 · Figures 7.1, 7.2*

An AC source gives a voltage that follows a sine wave of [[angular frequency|angular-frequency]] $\omega$. Its largest value $v_m$ is the peak, or [[amplitude]]. Connect a resistor $R$. Ohm's law holds at every instant, so $i=v/R$.

:::formula Alternating voltage and current
$v=v_m\sin\omega t$;   $i=i_m\sin\omega t$ (in a resistor), $i_m=\dfrac{v_m}{R}$

$\omega=2\pi\nu$; Indian mains: $\nu=50$ [[Hz|hertz]], one cycle in 20 ms
:::

```ng-figure
id: ch07-swing
title: Mains voltage across a resistor
svg:
<svg viewBox="0 0 344 186" role="img" aria-label="Voltage and current through a resistor over one and a half cycles; both peak and cross zero together" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M44,92L328,92" stroke-width="1.6"/><path d="M336,92L328,95.4L328,88.6Z" fill="currentColor" stroke="none"/><path d="M44,166L44,20" stroke-width="1.6"/><path d="M44,12L47.4,20L40.6,20Z" fill="currentColor" stroke="none"/><path d="M44,92L47,85.5L50,79.1L53,72.8L56,66.8L59,61L62,55.6L65,50.5L68,45.9L71,41.8L74,38.3L77,35.4L80,33L83,31.4L86,30.3L89,30L92,30.3L95,31.4L98,33L101,35.4L104,38.3L107,41.8L110,45.9L113,50.5L116,55.6L119,61L122,66.8L125,72.8L128,79.1L131,85.5L134,92L137,98.5L140,104.9L143,111.2L146,117.2L149,123L152,128.4L155,133.5L158,138.1L161,142.2L164,145.7L167,148.6L170,151L173,152.6L176,153.7L179,154L182,153.7L185,152.6L188,151L191,148.6L194,145.7L197,142.2L200,138.1L203,133.5L206,128.4L209,123L212,117.2L215,111.2L218,104.9L221,98.5L224,92L227,85.5L230,79.1L233,72.8L236,66.8L239,61L242,55.6L245,50.5L248,45.9L251,41.8L254,38.3L257,35.4L260,33L263,31.4L266,30.3L269,30L272,30.3L275,31.4L278,33L281,35.4L284,38.3L287,41.8L290,45.9L293,50.5L296,55.6L299,61L302,66.8L305,72.8L308,79.1L311,85.5L314,92" class="u" stroke-width="2.4"/><path d="M44,92L47,88.4L50,84.9L53,81.5L56,78.2L59,75L62,72L65,69.2L68,66.7L71,64.5L74,62.6L77,60.9L80,59.7L83,58.7L86,58.2L89,58L92,58.2L95,58.7L98,59.7L101,60.9L104,62.6L107,64.5L110,66.7L113,69.2L116,72L119,75L122,78.2L125,81.5L128,84.9L131,88.4L134,92L137,95.6L140,99.1L143,102.5L146,105.8L149,109L152,112L155,114.8L158,117.3L161,119.5L164,121.4L167,123.1L170,124.3L173,125.3L176,125.8L179,126L182,125.8L185,125.3L188,124.3L191,123.1L194,121.4L197,119.5L200,117.3L203,114.8L206,112L209,109L212,105.8L215,102.5L218,99.1L221,95.6L224,92L227,88.4L230,84.9L233,81.5L236,78.2L239,75L242,72L245,69.2L248,66.7L251,64.5L254,62.6L257,60.9L260,59.7L263,58.7L266,58.2L269,58L272,58.2L275,58.7L278,59.7L281,60.9L284,62.6L287,64.5L290,66.7L293,69.2L296,72L299,75L302,78.2L305,81.5L308,84.9L311,88.4L314,92" stroke="#E0B400" stroke-width="2.4"/><path d="M44,30L89,30" stroke-width="1" stroke-dasharray="3 4"/><path d="M134,89L134,95"/><path d="M224,89L224,95"/><path d="M314,89L314,95"/><g fill="currentColor" stroke="none"><text x="38" y="34" text-anchor="end">311</text><text x="38" y="96" text-anchor="end">0</text><text x="38" y="158" text-anchor="end">−311</text><text x="50" y="16" text-anchor="start">volts</text><text x="139" y="84" text-anchor="start">10</text><text x="219" y="84" text-anchor="end">20</text><text x="314" y="110" text-anchor="start">30</text><text x="338" y="84" text-anchor="end">ms</text><text x="108" y="34" text-anchor="start" font-style="italic" font-weight="bold">v</text><text x="89" y="78" text-anchor="middle" font-style="italic" font-weight="bold">i</text></g></svg>
caption: A resistor on 220 V mains. Orange: voltage. Gold: current, on its own scale. They keep step.
part: 89, 30 | Peak voltage | 311 V, reached 100 times a second counting both directions.
part: 179, 126 | Negative peak of the current | The same size, the other way round the circuit.
part: 269, 58 | Next peak of the current | 20 ms after the first, at the same moment as the voltage peak.
```

The two curves rise, peak and vanish together. We say they are **in phase**. This is true of a resistor only; the next pages are about what goes wrong with coils and capacitors.

```ng-fill
id: read-the-mains
title: Read the mains
cols: Question | Answer
row: Time for one full cycle | [[1/50 s = 20 ms]]
row: Times the current is zero in one second | [[100]]
row: ω of the mains | [[2π × 50 = 314 rad/s]]
row: Voltage 5 ms after zero | [[311 V, the peak]]
```

**In one breath:** An alternating voltage is $v_m\sin\omega t$; in a resistor the current is $i_m\sin\omega t$, exactly in phase with it, 50 cycles a second on the mains.

## rms: the steady current that heats as much

*NCERT 7.2 · Figure 7.3 · Example 7.1 · Exercises Q7.1, Q7.2 · Points to Ponder 1, 4*

Over a full cycle the current is positive as long as it is negative, so its average is **zero**. A heater on AC still gets hot, because heat depends on $i^2R$, and a square is never negative.

```ng-figure
id: ch07-heating
title: Heating power over one cycle
svg:
<svg viewBox="0 0 344 206" role="img" aria-label="Heating power in a resistor over one cycle: it swings between zero and its peak, and the humps above the half-way line fill the dips below it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M75,115L77.3,109.3L79.7,103.6L82,98L84.3,92.6L86.7,87.5L89,82.7L91.3,78.2L93.7,74.1L96,70.5L98.3,67.4L100.7,64.8L103,62.7L105.3,61.2L107.7,60.3L110,60L112.3,60.3L114.7,61.2L117,62.7L119.3,64.8L121.7,67.4L124,70.5L126.3,74.1L128.7,78.2L131,82.7L133.3,87.5L135.7,92.6L138,98L140.3,103.6L142.7,109.3L145,115Z" stroke="none" fill="#E0B400" fill-opacity=".45"/><path d="M215,115L217.3,109.3L219.7,103.6L222,98L224.3,92.6L226.7,87.5L229,82.7L231.3,78.2L233.7,74.1L236,70.5L238.3,67.4L240.7,64.8L243,62.7L245.3,61.2L247.7,60.3L250,60L252.3,60.3L254.7,61.2L257,62.7L259.3,64.8L261.7,67.4L264,70.5L266.3,74.1L268.7,78.2L271,82.7L273.3,87.5L275.7,92.6L278,98L280.3,103.6L282.7,109.3L285,115Z" stroke="none" fill="#E0B400" fill-opacity=".45"/><path d="M40,115L40,170L41.2,169.9L42.3,169.7L43.5,169.3L44.7,168.8L45.8,168.1L47,167.3L48.2,166.3L49.3,165.2L50.5,164L51.7,162.6L52.8,161.1L54,159.5L55.2,157.7L56.3,155.9L57.5,153.9L58.7,151.8L59.8,149.6L61,147.3L62.2,145L63.3,142.5L64.5,140L65.7,137.4L66.8,134.7L68,132L69.2,129.2L70.3,126.4L71.5,123.6L72.7,120.7L73.8,117.9L75,115L75,115Z" class="uf" fill-opacity=".25" stroke="none"/><path d="M145,115L145,115L147.3,120.7L149.7,126.4L152,132L154.3,137.4L156.7,142.5L159,147.3L161.3,151.8L163.7,155.9L166,159.5L168.3,162.6L170.7,165.2L173,167.3L175.3,168.8L177.7,169.7L180,170L182.3,169.7L184.7,168.8L187,167.3L189.3,165.2L191.7,162.6L194,159.5L196.3,155.9L198.7,151.8L201,147.3L203.3,142.5L205.7,137.4L208,132L210.3,126.4L212.7,120.7L215,115L215,115Z" class="uf" fill-opacity=".25" stroke="none"/><path d="M285,115L285,115L286.2,117.9L287.3,120.7L288.5,123.6L289.7,126.4L290.8,129.2L292,132L293.2,134.7L294.3,137.4L295.5,140L296.7,142.5L297.8,145L299,147.3L300.2,149.6L301.3,151.8L302.5,153.9L303.7,155.9L304.8,157.7L306,159.5L307.2,161.1L308.3,162.6L309.5,164L310.7,165.2L311.8,166.3L313,167.3L314.2,168.1L315.3,168.8L316.5,169.3L317.7,169.7L318.8,169.9L320,170L320,115Z" class="uf" fill-opacity=".25" stroke="none"/><path d="M40,170L328,170" stroke-width="1.6"/><path d="M336,170L328,173.4L328,166.6Z" fill="currentColor" stroke="none"/><path d="M40,170L40,38" stroke-width="1.6"/><path d="M40,30L43.4,38L36.6,38Z" fill="currentColor" stroke="none"/><path d="M40,170L42.3,169.7L44.7,168.8L47,167.3L49.3,165.2L51.7,162.6L54,159.5L56.3,155.9L58.7,151.8L61,147.3L63.3,142.5L65.7,137.4L68,132L70.3,126.4L72.7,120.7L75,115L77.3,109.3L79.7,103.6L82,98L84.3,92.6L86.7,87.5L89,82.7L91.3,78.2L93.7,74.1L96,70.5L98.3,67.4L100.7,64.8L103,62.7L105.3,61.2L107.7,60.3L110,60L112.3,60.3L114.7,61.2L117,62.7L119.3,64.8L121.7,67.4L124,70.5L126.3,74.1L128.7,78.2L131,82.7L133.3,87.5L135.7,92.6L138,98L140.3,103.6L142.7,109.3L145,115L147.3,120.7L149.7,126.4L152,132L154.3,137.4L156.7,142.5L159,147.3L161.3,151.8L163.7,155.9L166,159.5L168.3,162.6L170.7,165.2L173,167.3L175.3,168.8L177.7,169.7L180,170L182.3,169.7L184.7,168.8L187,167.3L189.3,165.2L191.7,162.6L194,159.5L196.3,155.9L198.7,151.8L201,147.3L203.3,142.5L205.7,137.4L208,132L210.3,126.4L212.7,120.7L215,115L217.3,109.3L219.7,103.6L222,98L224.3,92.6L226.7,87.5L229,82.7L231.3,78.2L233.7,74.1L236,70.5L238.3,67.4L240.7,64.8L243,62.7L245.3,61.2L247.7,60.3L250,60L252.3,60.3L254.7,61.2L257,62.7L259.3,64.8L261.7,67.4L264,70.5L266.3,74.1L268.7,78.2L271,82.7L273.3,87.5L275.7,92.6L278,98L280.3,103.6L282.7,109.3L285,115L287.3,120.7L289.7,126.4L292,132L294.3,137.4L296.7,142.5L299,147.3L301.3,151.8L303.7,155.9L306,159.5L308.3,162.6L310.7,165.2L313,167.3L315.3,168.8L317.7,169.7L320,170" stroke="currentColor" stroke-width="2.4"/><path d="M40,115L320,115" stroke-width="2.4" stroke-dasharray="7 4"/><path d="M40,60L110,60" stroke-width="1" stroke-dasharray="3 4"/><g fill="currentColor" stroke="none"><text x="34" y="64" text-anchor="end">1</text><text x="34" y="120" text-anchor="end">½</text><text x="34" y="174" text-anchor="end">0</text><text x="46" y="24" text-anchor="start">power ÷ peak power</text><text x="180" y="190" text-anchor="middle">half cycle</text><text x="320" y="190" text-anchor="end">one cycle</text><text x="180" y="80" text-anchor="middle">average ½</text></g></svg>
caption: i²R as a fraction of its peak. The gold humps fit the orange dips, so the average is one half.
part: 110, 72 | Hump above the line | Current near its peak: more than average heating.
part: 180, 134 | Dip below the line | Current near zero: hardly any heating.
part: 250, 115 | Average line | Half the peak power, so I² = ½ i_m².
```

The humps above the half-way line exactly fill the dips below it. So the average of $\sin^2\omega t$ is $\tfrac12$ and the average power is $\tfrac12i_m^2R$. Now ask: which *steady* current $I$ would give the same heat? $I^2R=\tfrac12i_m^2R$. That is the **[[root mean square|rms-value]]** (rms) current.

:::formula rms values
$I=I_\text{rms}=\dfrac{i_m}{\sqrt2}=0.707\,i_m$;   $V=V_\text{rms}=\dfrac{v_m}{\sqrt2}$

Average power in a resistor: $P=I^2R=VI$
:::

AC meters and labels give rms values. "220 V" is rms; the peak is $220\sqrt2\approx311$ V. The ampere of AC is itself defined by heating, because the force between two wires would average out as the currents reverse.

:::skeleton Worked example: a heater on the mains
*A heater is marked 220 V, 1100 W. Find its resistance, the rms current and the peak current.*

$R=\dfrac{V^2}{P}=\dfrac{220^2}{1100}=$ **44 Ω** [1]

$I=\dfrac PV=\dfrac{1100}{220}=$ **5 A** [½]

$i_m=\sqrt2\,I=$ **7.07 A** [½]
:::

<aside class="side-note"><b>Side note:</b> Mains AC is dangerous partly because of its frequency: a current of a few tens of milliamperes at 50 Hz across the chest can throw the heart into fibrillation, a useless quiver. At hundreds of kilohertz, currents no longer trigger nerves and muscles, which is why electrosurgery units use high-frequency AC to cut and seal tissue without making the patient's muscles jump.</aside>

```ng-video
id: watch-rms
title: What is RMS value? (& why should we care?) | Alternating currents | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=VB1ZYtzqPQo
channel: Khan Academy India - English
note: Then write in one line why a 220 V mains supply peaks at about 311 V, with the working.
```

```ng-numerical
id: rms-peak
title: rms and peak values
question: An AC supply has an rms voltage of {{V}} V and drives an rms current of {{I}} A through a resistor. Find the peak voltage, the peak current and the average power.
var: V | 100 | 240 | 20
var: I | 1 | 10 | 1
answer: V*I
unit: W
step: $v_m=\sqrt2\,V_\text{rms}=\sqrt2\times{{V}}={{sqrt(2)*V}}$ V; $i_m=\sqrt2\times{{I}}={{sqrt(2)*I}}$ A
step: $P=V_\text{rms}I_\text{rms}={{V}}\times{{I}}=$ **{{V*I}} W** (resistor: in phase)
```

**In one breath:** AC averages to zero but its heating does not; the rms value $i_m/\sqrt2$ is the steady current that heats equally, and meters read it.

## Phasors: arrows that turn

*NCERT 7.3 · Figure 7.4 · Points to Ponder 6*

Curves are slow to draw. A **[[phasor]]** is quicker: an arrow as long as the peak value, turning anticlockwise at $\omega$. Its **height** at any moment is the value at that moment.

```ng-figure
id: ch07-turning
title: Phasors and the curves they draw
svg:
<svg viewBox="0 0 344 190" role="img" aria-label="Two arrows turning about a point; their heights trace the voltage and current curves on the right" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="82" cy="100" r="64" stroke-dasharray="2 5" stroke-width="1"/><path d="M12,100L152,100" stroke-width="1"/><path d="M82,28L82,172" stroke-width="1"/><path d="M82,100L118,57.1" class="u" stroke-width="3"/><path d="M123.1,51L120.6,59.3L115.4,54.9Z" class="uf" stroke="none"/><path d="M82,100L101.3,77" stroke="#E0B400" stroke-width="3"/><path d="M106.4,70.9L103.9,79.2L98.7,74.9Z" fill="#E0B400" stroke="none"/><path d="M123.1,51L196.8,51" stroke-width="1" stroke-dasharray="3 4"/><path d="M176,100L330,100" stroke-width="1.6"/><path d="M338,100L330,103.4L330,96.6Z" fill="currentColor" stroke="none"/><path d="M176,30L176,170" stroke-width="1"/><path d="M176,100L177.7,95.5L179.3,91.1L181,86.7L182.7,82.4L184.3,78.1L186,74L187.7,70L189.3,66.1L191,62.4L192.7,58.9L194.3,55.5L196,52.4L197.7,49.6L199.3,46.9L201,44.6L202.7,42.5L204.3,40.7L206,39.1L207.7,37.9L209.3,37L211,36.4L212.7,36L214.3,36L216,36.4L217.7,37L219.3,37.9L221,39.1L222.7,40.7L224.3,42.5L226,44.6L227.7,46.9L229.3,49.6L231,52.4L232.7,55.5L234.3,58.9L236,62.4L237.7,66.1L239.3,70L241,74L242.7,78.1L244.3,82.4L246,86.7L247.7,91.1L249.3,95.5L251,100L252.7,104.5L254.3,108.9L256,113.3L257.7,117.6L259.3,121.9L261,126L262.7,130L264.3,133.9L266,137.6L267.7,141.1L269.3,144.5L271,147.6L272.7,150.4L274.3,153.1L276,155.4L277.7,157.5L279.3,159.3L281,160.9L282.7,162.1L284.3,163L286,163.6L287.7,164L289.3,164L291,163.6L292.7,163L294.3,162.1L296,160.9L297.7,159.3L299.3,157.5L301,155.4L302.7,153.1L304.3,150.4L306,147.6L307.7,144.5L309.3,141.1L311,137.6L312.7,133.9L314.3,130L316,126L317.7,121.9L319.3,117.6L321,113.3L322.7,108.9L324.3,104.5L326,100" class="u" stroke-width="2.4"/><path d="M176,100L177.7,97.3L179.3,94.7L181,92.1L182.7,89.5L184.3,87L186,84.5L187.7,82.2L189.3,79.9L191,77.7L192.7,75.6L194.3,73.6L196,71.8L197.7,70.1L199.3,68.5L201,67.1L202.7,65.8L204.3,64.8L206,63.9L207.7,63.1L209.3,62.6L211,62.2L212.7,62L214.3,62L216,62.2L217.7,62.6L219.3,63.1L221,63.9L222.7,64.8L224.3,65.8L226,67.1L227.7,68.5L229.3,70.1L231,71.8L232.7,73.6L234.3,75.6L236,77.7L237.7,79.9L239.3,82.2L241,84.5L242.7,87L244.3,89.5L246,92.1L247.7,94.7L249.3,97.3L251,100L252.7,102.7L254.3,105.3L256,107.9L257.7,110.5L259.3,113L261,115.5L262.7,117.8L264.3,120.1L266,122.3L267.7,124.4L269.3,126.4L271,128.2L272.7,129.9L274.3,131.5L276,132.9L277.7,134.2L279.3,135.2L281,136.1L282.7,136.9L284.3,137.4L286,137.8L287.7,138L289.3,138L291,137.8L292.7,137.4L294.3,136.9L296,136.1L297.7,135.2L299.3,134.2L301,132.9L302.7,131.5L304.3,129.9L306,128.2L307.7,126.4L309.3,124.4L311,122.3L312.7,120.1L314.3,117.8L316,115.5L317.7,113L319.3,110.5L321,107.9L322.7,105.3L324.3,102.7L326,100" stroke="#E0B400" stroke-width="2.4"/><circle cx="196.8" cy="51" r="3.5" fill="currentColor" stroke="none"/><path d="M106,100A24,24 0 0 0 97.4,81.6"/><path d="M32,45A74,74 0 0 0 12,75" stroke-width="1.4"/><path d="M10,82l-2,-9l8,2Z" stroke="none" fill="currentColor"/><g fill="currentColor" stroke="none"><text x="131.1" y="45" text-anchor="start" font-weight="bold">V</text><text x="112" y="92" text-anchor="start">ωt</text><text x="94" y="68" text-anchor="middle" font-weight="bold">I</text><text x="20" y="48" text-anchor="end">ω</text><text x="338" y="92" text-anchor="end">ωt</text><text x="250" y="40" text-anchor="start" font-style="italic">v</text><text x="226" y="84" text-anchor="end" font-style="italic">i</text></g></svg>
caption: The heights of the turning arrows trace the two curves. Drawn for a resistor.
part: 123, 51 | Tip of V | Its height is the voltage at this instant.
part: 197, 51 | The same height on the graph | v = $v_{m}$ sin ωt.
part: 82, 100 | Pivot | Both arrows turn together at ω.
```

The angle between two phasors is the [[phase difference|phase-difference]] of the two quantities. For a resistor it is zero: both arrows lie on one line and turn together.

Voltage and current are not vectors; they have no direction in space. Phasors are only a trick for adding sine waves that are out of step, because their heights add in the same way as the arrows do.

```ng-explain
id: what-a-phasor-shows
prompt: In two lines, say what the length, the height and the angle of a voltage phasor tell you.
lines: 2
answer: The length is the peak voltage. The height is the voltage at that instant. The angle from the axis is ωt, the phase.
```

**In one breath:** A phasor is an arrow of peak length turning at $\omega$; its height is the instantaneous value, and the angle between two phasors is their phase difference.

## A coil on AC: the current is late

*NCERT 7.4 · Figures 7.5, 7.6 · Example 7.2 · Exercise Q7.3*

Take a pure [[inductor]], with no resistance. The source voltage must balance the coil's [[back emf|back-emf]] at every instant: $v=L\dfrac{di}{dt}$. So the voltage does not set the current; it sets **how fast the current changes**.

While the voltage is positive the current goes on rising. It can only stop rising when the voltage has fallen to zero, a quarter cycle after the voltage peak. By calculus,

$$i=\frac{v_m}{L}\int\sin\omega t\,dt=-\frac{v_m}{\omega L}\cos\omega t$$

$$i=i_m\sin\left(\omega t-\frac\pi2\right)$$

```ng-figure
id: ch07-lag
title: Current lags voltage in an inductor
svg:
<svg viewBox="0 0 400 158" role="img" aria-label="Voltage and current in a pure inductor: current lags by a quarter cycle" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,80L390,80"/><path d="M390,80L385.4,82L385.4,78Z" fill="currentColor" stroke="none"/><path class="u" d="M30,80L35.7,72.2L41.3,64.5L47,57.3L52.7,50.6L58.3,44.6L64,39.5L69.7,35.4L75.3,32.4L81,30.6L86.7,30L92.3,30.6L98,32.4L103.7,35.4L109.3,39.5L115,44.6L120.7,50.6L126.3,57.3L132,64.5L137.7,72.2L143.3,80L149,87.8L154.7,95.5L160.3,102.7L166,109.4L171.7,115.4L177.3,120.5L183,124.6L188.7,127.6L194.3,129.4L200,130L205.7,129.4L211.3,127.6L217,124.6L222.7,120.5L228.3,115.4L234,109.4L239.7,102.7L245.3,95.5L251,87.8L256.7,80L262.3,72.2L268,64.5L273.7,57.3L279.3,50.6L285,44.6L290.7,39.5L296.3,35.4L302,32.4L307.7,30.6L313.3,30L319,30.6L324.7,32.4L330.3,35.4L336,39.5L341.7,44.6L347.3,50.6L353,57.3L358.7,64.5L364.3,72.2L370,80" stroke-width="2"/><path d="M30,110L35.7,109.6L41.3,108.5L47,106.7L52.7,104.3L58.3,101.2L64,97.6L69.7,93.6L75.3,89.3L81,84.7L86.7,80L92.3,75.3L98,70.7L103.7,66.4L109.3,62.4L115,58.8L120.7,55.7L126.3,53.3L132,51.5L137.7,50.4L143.3,50L149,50.4L154.7,51.5L160.3,53.3L166,55.7L171.7,58.8L177.3,62.4L183,66.4L188.7,70.7L194.3,75.3L200,80L205.7,84.7L211.3,89.3L217,93.6L222.7,97.6L228.3,101.2L234,104.3L239.7,106.7L245.3,108.5L251,109.6L256.7,110L262.3,109.6L268,108.5L273.7,106.7L279.3,104.3L285,101.2L290.7,97.6L296.3,93.6L302,89.3L307.7,84.7L313.3,80L319,75.3L324.7,70.7L330.3,66.4L336,62.4L341.7,58.8L347.3,55.7L353,53.3L358.7,51.5L364.3,50.4L370,50" stroke="#E0B400" stroke-width="2"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="390" y="94" text-anchor="end" font-style="italic">ωt</text><text class="uf" x="76" y="22" font-style="italic">v</text><text x="126" y="42" fill="#E0B400" font-style="italic">i</text><text x="200" y="152" font-size="13">i lags v by π/2</text></g></svg>
caption: In a pure inductor the current reaches its peak a quarter cycle after the voltage. In a pure capacitor it is the other way round: current leads by π/2.
part: 86.7, 30 | Voltage peak | v = $v_{m}$ sin ωt.
part: 143.3, 50 | Current peak | Comes a quarter cycle later: lags by π/2.
```

:::formula Inductive reactance
$i_m=\dfrac{v_m}{\omega L}$;   $X_L=\omega L=2\pi\nu L$, in ohms

Current **lags** the voltage by $\pi/2$
:::

$X_L$ is the **[[reactance]]** of the coil. It plays the part of a resistance in finding the size of the current, though it makes no heat.

:::skeleton Worked example: a coil on the mains
*A pure 35 mH inductor is connected to 220 V, 50 Hz. Find the reactance and the rms current.*

$X_L=2\pi\nu L=2\pi\times50\times0.035=$ **11 Ω** [1]

$I=\dfrac{V}{X_L}=\dfrac{220}{11}=$ **20 A**, lagging by $\pi/2$ [1]
:::

```ng-fill
id: coil-instants
title: A pure inductor, instant by instant
cols: Voltage is | Current is
row: at its peak | [[zero, but rising fastest]]
row: falling through zero | [[at its peak]]
row: at its negative peak | [[zero, but falling fastest]]
```

**In one breath:** In a pure inductor the voltage fixes the rate of change of current, so the current lags by $\pi/2$ and its size is $V/\omega L$.

## A capacitor on AC: the current is early

*NCERT 7.5 · Figures 7.7, 7.8 · Example 7.4 · Exercise Q7.4*

On DC a [[capacitor]] fills up and the current stops. On AC it is charged, emptied and charged the other way, over and over. No charge crosses the gap, but charge keeps moving in the wires, and that is a current.

Here $q=Cv$, so $i=\dfrac{dq}{dt}=C\dfrac{dv}{dt}$. The current is greatest when the voltage changes fastest, which is when it passes zero.

$$i=\omega Cv_m\cos\omega t$$

$$i=i_m\sin\left(\omega t+\frac\pi2\right)$$

```ng-figure
id: ch07-lead
title: Current leads voltage in a capacitor
svg:
<svg viewBox="0 0 344 180" role="img" aria-label="A capacitor on AC: phasor I stands a quarter turn ahead of V, and the current curve peaks before the voltage curve" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24,120L84,120" class="u" stroke-width="3"/><path d="M92,120L84,123.4L84,116.6Z" class="uf" stroke="none"/><path d="M24,120L24,72" stroke="#E0B400" stroke-width="3"/><path d="M24,64L27.4,72L20.6,72Z" fill="#E0B400" stroke="none"/><path d="M24,110L34,110L34,120" stroke-width="1"/><path d="M120,92L330,92" stroke-width="1.6"/><path d="M338,92L330,95.4L330,88.6Z" fill="currentColor" stroke="none"/><path d="M120,20L120,164"/><path d="M120,92L122.3,86.9L124.6,81.9L126.8,77L129.1,72.2L131.4,67.5L133.7,63L135.9,58.7L138.2,54.7L140.5,51L142.8,47.6L145.1,44.5L147.3,41.8L149.6,39.4L151.9,37.5L154.2,36L156.4,34.9L158.7,34.2L161,34L163.3,34.2L165.6,34.9L167.8,36L170.1,37.5L172.4,39.4L174.7,41.8L176.9,44.5L179.2,47.6L181.5,51L183.8,54.7L186.1,58.7L188.3,63L190.6,67.5L192.9,72.2L195.2,77L197.4,81.9L199.7,86.9L202,92L204.3,97.1L206.6,102.1L208.8,107L211.1,111.8L213.4,116.5L215.7,121L217.9,125.3L220.2,129.3L222.5,133L224.8,136.4L227.1,139.5L229.3,142.2L231.6,144.6L233.9,146.5L236.2,148L238.4,149.1L240.7,149.8L243,150L245.3,149.8L247.6,149.1L249.8,148L252.1,146.5L254.4,144.6L256.7,142.2L258.9,139.5L261.2,136.4L263.5,133L265.8,129.3L268.1,125.3L270.3,121L272.6,116.5L274.9,111.8L277.2,107L279.4,102.1L281.7,97.1L284,92L286.3,86.9L288.6,81.9L290.8,77L293.1,72.2L295.4,67.5L297.7,63L299.9,58.7L302.2,54.7L304.5,51L306.8,47.6L309.1,44.5L311.3,41.8L313.6,39.4L315.9,37.5L318.2,36L320.4,34.9L322.7,34.2L325,34" class="u" stroke-width="2.4"/><path d="M120,56L122.3,56.1L124.6,56.5L126.8,57.2L129.1,58.2L131.4,59.4L133.7,60.8L135.9,62.5L138.2,64.4L140.5,66.5L142.8,68.9L145.1,71.4L147.3,74L149.6,76.8L151.9,79.7L154.2,82.7L156.4,85.7L158.7,88.9L161,92L163.3,95.1L165.6,98.3L167.8,101.3L170.1,104.3L172.4,107.2L174.7,110L176.9,112.6L179.2,115.1L181.5,117.5L183.8,119.6L186.1,121.5L188.3,123.2L190.6,124.6L192.9,125.8L195.2,126.8L197.4,127.5L199.7,127.9L202,128L204.3,127.9L206.6,127.5L208.8,126.8L211.1,125.8L213.4,124.6L215.7,123.2L217.9,121.5L220.2,119.6L222.5,117.5L224.8,115.1L227.1,112.6L229.3,110L231.6,107.2L233.9,104.3L236.2,101.3L238.4,98.3L240.7,95.1L243,92L245.3,88.9L247.6,85.7L249.8,82.7L252.1,79.7L254.4,76.8L256.7,74L258.9,71.4L261.2,68.9L263.5,66.5L265.8,64.4L268.1,62.5L270.3,60.8L272.6,59.4L274.9,58.2L277.2,57.2L279.4,56.5L281.7,56.1L284,56L286.3,56.1L288.6,56.5L290.8,57.2L293.1,58.2L295.4,59.4L297.7,60.8L299.9,62.5L302.2,64.4L304.5,66.5L306.8,68.9L309.1,71.4L311.3,74L313.6,76.8L315.9,79.7L318.2,82.7L320.4,85.7L322.7,88.9L325,92" stroke="#E0B400" stroke-width="2.4"/><path d="M284,56L284,92" stroke-width="1" stroke-dasharray="3 4"/><path d="M325,34L325,92" stroke-width="1" stroke-dasharray="3 4"/><g fill="currentColor" stroke="none"><text x="96" y="136" text-anchor="end" font-weight="bold">V</text><text x="32" y="66" text-anchor="start" font-weight="bold">I</text><text x="24" y="160" text-anchor="start">at t = 0</text><text x="173.8" y="40" text-anchor="start" font-style="italic">v</text><text x="128" y="48" text-anchor="start" font-style="italic">i</text><text x="288" y="48" text-anchor="end">i peaks</text><text x="338" y="26" text-anchor="end">v peaks</text></g></svg>
caption: Left: I stands a quarter turn ahead of V. Right: the current (gold) peaks a quarter cycle before the voltage (orange).
part: 24, 82 | Phasor I | 90° ahead of V, turning anticlockwise.
part: 284, 74 | Current at its peak | Here v = 0 and is changing fastest.
part: 325, 72 | Voltage at its peak | The capacitor is full, so the current is zero.
```

:::formula Capacitive reactance
$i_m=\dfrac{v_m}{1/\omega C}$;   $X_C=\dfrac{1}{\omega C}=\dfrac{1}{2\pi\nu C}$, in ohms

Current **leads** the voltage by $\pi/2$
:::

:::skeleton Worked example: a capacitor on the mains
*A 10 µF capacitor is connected to 220 V, 50 Hz. Find the reactance, the rms and the peak current.*

$X_C=\dfrac{1}{2\pi\times50\times10^{-5}}=$ **318 Ω** [1]

$I=\dfrac{220}{318}=$ **0.69 A**; $i_m=\sqrt2\,I=$ **0.98 A** [1]
:::

```ng-video
id: watch-capacitor-lead
title: Why current leads voltage in a capacitor (logic) | Alternating currents | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=8nEOzmME67s
channel: Khan Academy India - English
note: Then sketch one cycle of $v$ for a capacitor and add $i$ below it, using only "steep voltage, large current".
```

```ng-mnemonic
id: eli-the-ice-man
title: Who leads in L and in C?
trick: **"ELI the ICE man"**
meaning: In an inductor (**L**), voltage **E** comes before current **I**: current lags by $\pi/2$.
meaning: In a capacitor (**C**), current **I** comes before voltage **E**: current leads by $\pi/2$.
prompt: In a pure inductor, does the current lead or lag the voltage, and by how much?
```

```ng-explain
id: why-capacitor-passes-ac
prompt: In two or three lines, explain how a current can flow in a circuit with a gap in it.
lines: 3
answer: The plates are charged one way, then emptied and charged the other way. No charge crosses the gap, but charge flows back and forth in the wires all the time.
```

**In one breath:** In a capacitor $i=C\,dv/dt$, so the current leads by $\pi/2$ and its size is $V\omega C$; the reactance is $X_C=1/\omega C$.

## Who blocks what: reactance and frequency

*NCERT 7.4, 7.5 · Figure 7.9 · Examples 7.3, 7.4, 7.5*

:::formula Reactance
$X_L=2\pi\nu L$: grows with frequency; zero for DC

$X_C=\dfrac{1}{2\pi\nu C}$: falls with frequency; infinite for DC
:::

So a coil passes DC and holds back fast changes. A capacitor does the opposite. Two lamps show it.

```ng-figure
id: ch07-lamps
title: A lamp with a capacitor, a lamp with a coil
svg:
<svg viewBox="0 0 344 166" role="img" aria-label="Two circuits: a lamp in series with a capacitor, and a lamp in series with a coil that has an iron rod part way in" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M16,40L40,40"/><path d="M64,40L86,40"/><path d="M86,40L108,40"/><path d="M108,27L108,53" class="u" stroke-width="2.4"/><path d="M116,27L116,53" class="u" stroke-width="2.4"/><path d="M116,40L150,40"/><path d="M150,40L150,120L97,120"/><path d="M69,120L16,120L16,40"/><circle cx="52" cy="40" r="12" fill="#E0B400" fill-opacity="1"/><path d="M43.6,31.6L60.4,48.4"/><path d="M43.6,48.4L60.4,31.6"/><circle cx="83" cy="120" r="14"/><path d="M75,120Q79,111 83,120T91,120"/><path d="M192,40L216,40"/><path d="M240,40L262,40"/><rect x="286" y="31" width="52" height="7" fill="#E0B400" stroke="currentColor" stroke-width="1"/><path d="M262,40L268,40"/><path d="M268,40a7,7 0 0 1 14,0a7,7 0 0 1 14,0a7,7 0 0 1 14,0a7,7 0 0 1 14,0" class="u" stroke-width="2"/><path d="M324,40L326,40"/><path d="M326,40L326,120L273,120"/><path d="M245,120L192,120L192,40"/><circle cx="228" cy="40" r="12" fill="#E0B400" fill-opacity="1"/><path d="M219.6,31.6L236.4,48.4"/><path d="M219.6,48.4L236.4,31.6"/><circle cx="259" cy="120" r="14"/><path d="M251,120Q255,111 259,120T267,120"/><path d="M336,18L314,18" stroke-width="1.4"/><path d="M306,18L314,14.6L314,21.4Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none"><text x="112" y="72" text-anchor="middle">C</text><text x="296" y="60" text-anchor="middle">L</text><text x="270" y="20" text-anchor="middle">iron rod</text><text x="83" y="156" text-anchor="middle">dim, but lit</text><text x="259" y="156" text-anchor="middle">dims as the rod goes in</text></g></svg>
caption: Both on AC. A smaller C or a larger L dims the lamp.
part: 150, 80 | Lamp in series with C | Lit on AC, dark on steady DC.
part: 326, 90 | Lamp in series with L | Same current everywhere in the loop.
part: 332, 34 | Iron rod | Raises L, so $X_{L}$ rises and the lamp dims.
```

- **Lamp and capacitor.** On DC the lamp stays dark. On AC it lights. Make $C$ smaller: $X_C$ grows and the lamp dims.
- **Lamp and coil.** Push in an iron rod: the field in the coil grows, so $L$ and $X_L$ grow. The coil takes a larger share of the voltage and the lamp dims. On DC the rod would change nothing once the current is steady.

```ng-graph
id: reactance-frequency
title: Reactance against frequency
x: f (Hz) | 10 | 500
y: reactance (Ω) | 0 | 300
curve: inductive, 2πfL | 2*pi*x*L
curve: capacitive, 1/(2πfC) | 1/(2*pi*x*C*1e-6)
slider: L | $L$ (H) | 0.05 | 1 | 0.05 | 0.3
slider: C | $C$ (µF) | 5 | 100 | 5 | 30
note: $X_L$ rises in a straight line, $X_C$ falls as a hyperbola. They cross at the resonant frequency $1/2\pi\sqrt{LC}$.
```

```ng-fill
id: rlc-in-ac
title: R, L and C on an AC supply
cols: Element | Opposes by | Current; power
row: R | $R$ | [[in phase; power $VI$]]
row: L | [[$\omega L$]] | [[lags $\pi/2$; no power]]
row: C | $1/\omega C$ | [[leads $\pi/2$; no power]]
```

**In one breath:** $X_L$ rises and $X_C$ falls with frequency, so coils block fast changes, capacitors block DC, and either one can dim a lamp on AC.

## Borrowed energy: why L and C use no power

*NCERT 7.4, 7.5 · Exercise Q7.5 · Points to Ponder 3, 7*

A 20 A current flows through that 35 mH coil, yet an ideal coil never warms up. Multiply $v$ and $i$ at each instant:

$$p=vi=-\frac{v_mi_m}{2}\sin2\omega t$$

```ng-figure
id: ch07-borrowed
title: Power in a pure inductor
svg:
<svg viewBox="0 0 344 190" role="img" aria-label="Power drawn by a pure inductor over one cycle: two lobes below the axis and two equal lobes above it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,92L33,98.8L36,105.5L39.1,111.9L42.1,118L45.1,123.7L48.1,128.8L51.1,133.3L54.2,137L57.2,140L60.2,142.2L63.2,143.6L66.2,144L69.3,143.6L72.3,142.2L75.3,140L78.3,137L81.4,133.3L84.4,128.8L87.4,123.7L90.4,118L93.4,111.9L96.5,105.5L99.5,98.8L102.5,92Z" class="uf" fill-opacity=".3" stroke="none"/><path d="M102.5,92L105.5,85.2L108.5,78.5L111.6,72.1L114.6,66L117.6,60.3L120.6,55.2L123.6,50.7L126.7,47L129.7,44L132.7,41.8L135.7,40.4L138.8,40L141.8,40.4L144.8,41.8L147.8,44L150.8,47L153.9,50.7L156.9,55.2L159.9,60.3L162.9,66L165.9,72.1L169,78.5L172,85.2L175,92Z" fill="#E0B400" fill-opacity=".5" stroke="none"/><path d="M175,92L178,98.8L181,105.5L184.1,111.9L187.1,118L190.1,123.7L193.1,128.8L196.1,133.3L199.2,137L202.2,140L205.2,142.2L208.2,143.6L211.2,144L214.3,143.6L217.3,142.2L220.3,140L223.3,137L226.4,133.3L229.4,128.8L232.4,123.7L235.4,118L238.4,111.9L241.5,105.5L244.5,98.8L247.5,92Z" class="uf" fill-opacity=".3" stroke="none"/><path d="M247.5,92L250.5,85.2L253.5,78.5L256.6,72.1L259.6,66L262.6,60.3L265.6,55.2L268.6,50.7L271.7,47L274.7,44L277.7,41.8L280.7,40.4L283.8,40L286.8,40.4L289.8,41.8L292.8,44L295.8,47L298.9,50.7L301.9,55.2L304.9,60.3L307.9,66L310.9,72.1L314,78.5L317,85.2L320,92Z" fill="#E0B400" fill-opacity=".5" stroke="none"/><path d="M30,92L328,92" stroke-width="1.6"/><path d="M336,92L328,95.4L328,88.6Z" fill="currentColor" stroke="none"/><path d="M30,24L30,160"/><path d="M30,92L32.4,97.4L34.8,102.8L37.2,108.1L39.7,113.2L42.1,118L44.5,122.6L46.9,126.8L49.3,130.6L51.8,134.1L54.2,137L56.6,139.5L59,141.5L61.4,142.9L63.8,143.7L66.2,144L68.7,143.7L71.1,142.9L73.5,141.5L75.9,139.5L78.3,137L80.8,134.1L83.2,130.6L85.6,126.8L88,122.6L90.4,118L92.8,113.2L95.2,108.1L97.7,102.8L100.1,97.4L102.5,92L104.9,86.6L107.3,81.2L109.8,75.9L112.2,70.8L114.6,66L117,61.4L119.4,57.2L121.8,53.4L124.2,49.9L126.7,47L129.1,44.5L131.5,42.5L133.9,41.1L136.3,40.3L138.8,40L141.2,40.3L143.6,41.1L146,42.5L148.4,44.5L150.8,47L153.2,49.9L155.7,53.4L158.1,57.2L160.5,61.4L162.9,66L165.3,70.8L167.8,75.9L170.2,81.2L172.6,86.6L175,92L177.4,97.4L179.8,102.8L182.2,108.1L184.7,113.2L187.1,118L189.5,122.6L191.9,126.8L194.3,130.6L196.8,134.1L199.2,137L201.6,139.5L204,141.5L206.4,142.9L208.8,143.7L211.2,144L213.7,143.7L216.1,142.9L218.5,141.5L220.9,139.5L223.3,137L225.8,134.1L228.2,130.6L230.6,126.8L233,122.6L235.4,118L237.8,113.2L240.2,108.1L242.7,102.8L245.1,97.4L247.5,92L249.9,86.6L252.3,81.2L254.8,75.9L257.2,70.8L259.6,66L262,61.4L264.4,57.2L266.8,53.4L269.2,49.9L271.7,47L274.1,44.5L276.5,42.5L278.9,41.1L281.3,40.3L283.8,40L286.2,40.3L288.6,41.1L291,42.5L293.4,44.5L295.8,47L298.2,49.9L300.7,53.4L303.1,57.2L305.5,61.4L307.9,66L310.3,70.8L312.8,75.9L315.2,81.2L317.6,86.6L320,92" stroke-width="2.4"/><path d="M30,92L33.2,89.6L36.4,87.3L39.7,84.9L42.9,82.6L46.1,80.4L49.3,78.2L52.6,76L55.8,74L59,72L62.2,70.1L65.4,68.4L68.7,66.7L71.9,65.2L75.1,63.8L78.3,62.6L81.6,61.4L84.8,60.5L88,59.7L91.2,59L94.4,58.5L97.7,58.2L100.9,58L104.1,58L107.3,58.2L110.6,58.5L113.8,59L117,59.7L120.2,60.5L123.4,61.4L126.7,62.6L129.9,63.8L133.1,65.2L136.3,66.7L139.6,68.4L142.8,70.1L146,72L149.2,74L152.4,76L155.7,78.2L158.9,80.4L162.1,82.6L165.3,84.9L168.6,87.3L171.8,89.6L175,92L178.2,94.4L181.4,96.7L184.7,99.1L187.9,101.4L191.1,103.6L194.3,105.8L197.6,108L200.8,110L204,112L207.2,113.9L210.4,115.6L213.7,117.3L216.9,118.8L220.1,120.2L223.3,121.4L226.6,122.6L229.8,123.5L233,124.3L236.2,125L239.4,125.5L242.7,125.8L245.9,126L249.1,126L252.3,125.8L255.6,125.5L258.8,125L262,124.3L265.2,123.5L268.4,122.6L271.7,121.4L274.9,120.2L278.1,118.8L281.3,117.3L284.6,115.6L287.8,113.9L291,112L294.2,110L297.4,108L300.7,105.8L303.9,103.6L307.1,101.4L310.3,99.1L313.6,96.7L316.8,94.4L320,92" class="u" stroke-width="1.5" stroke-dasharray="5 4"/><path d="M30,112L33.2,112L36.4,111.8L39.7,111.6L42.9,111.2L46.1,110.8L49.3,110.3L52.6,109.7L55.8,109L59,108.2L62.2,107.3L65.4,106.4L68.7,105.4L71.9,104.3L75.1,103.2L78.3,102L81.6,100.8L84.8,99.5L88,98.2L91.2,96.8L94.4,95.5L97.7,94.1L100.9,92.7L104.1,91.3L107.3,89.9L110.6,88.5L113.8,87.2L117,85.8L120.2,84.5L123.4,83.2L126.7,82L129.9,80.8L133.1,79.7L136.3,78.6L139.6,77.6L142.8,76.7L146,75.8L149.2,75L152.4,74.3L155.7,73.7L158.9,73.2L162.1,72.8L165.3,72.4L168.6,72.2L171.8,72L175,72L178.2,72L181.4,72.2L184.7,72.4L187.9,72.8L191.1,73.2L194.3,73.7L197.6,74.3L200.8,75L204,75.8L207.2,76.7L210.4,77.6L213.7,78.6L216.9,79.7L220.1,80.8L223.3,82L226.6,83.2L229.8,84.5L233,85.8L236.2,87.2L239.4,88.5L242.7,89.9L245.9,91.3L249.1,92.7L252.3,94.1L255.6,95.5L258.8,96.8L262,98.2L265.2,99.5L268.4,100.8L271.7,102L274.9,103.2L278.1,104.3L281.3,105.4L284.6,106.4L287.8,107.3L291,108.2L294.2,109L297.4,109.7L300.7,110.3L303.9,110.8L307.1,111.2L310.3,111.6L313.6,111.8L316.8,112L320,112" stroke="#E0B400" stroke-width="1.5" stroke-dasharray="5 4"/><g fill="currentColor" stroke="none"><text x="66.2" y="174" text-anchor="middle">gives back</text><text x="138.8" y="24" text-anchor="middle">takes</text><text x="211.2" y="174" text-anchor="middle">gives back</text><text x="283.8" y="24" text-anchor="middle">takes</text><text x="36" y="16" text-anchor="start">power</text><text x="338" y="108" text-anchor="end">t</text></g></svg>
caption: Dashed orange: v. Dashed gold: i. Solid: the power vi. Gold and orange areas are equal.
part: 66, 120 | Energy returned | v and i have opposite signs.
part: 139, 64 | Energy taken | v and i have the same sign.
part: 175, 92 | Zero power | Here v = 0.
```

For a quarter cycle the coil takes energy and stores it in its [[magnetic field|magnetic-field]]. In the next quarter it gives all of it back. A capacitor does the same with its electric field. The average over a cycle is **zero**.

:::tip Zero on average, not zero always
At most instants power does flow, one way or the other. Only the average over a full cycle is zero.
:::

```ng-fill
id: borrowed-energy
title: Follow the energy in a coil
cols: What the current is doing | Energy
row: Growing | [[taken from the source, stored in the field]]
row: Dying away | [[returned to the source]]
row: Average over a cycle | [[zero]]
```

**In one breath:** A pure inductor or capacitor takes energy for a quarter cycle and hands it back in the next, so its average power is zero.

## Series LCR circuit and phasors

*NCERT 7.6, 7.6.1 · Figures 7.10–7.13*

Join all three in series. One current flows through all of them, but the three voltages are out of step.

```ng-figure
id: ch07-circuit
title: Series LCR circuit
svg:
<svg viewBox="0 0 344 176" role="img" aria-label="A resistor, an inductor and a capacitor in series with an AC source" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,56L54,56"/><path d="M54,56L58.2,49L66.5,63L74.8,49L83.2,63L91.5,49L99.8,63L104,56" class="u" stroke-width="2"/><path d="M104,56L140,56"/><path d="M140,56a7,7 0 0 1 14,0a7,7 0 0 1 14,0a7,7 0 0 1 14,0a7,7 0 0 1 14,0" class="u" stroke-width="2"/><path d="M196,56L246,56"/><path d="M246,43L246,69" class="u" stroke-width="2.4"/><path d="M254,43L254,69" class="u" stroke-width="2.4"/><path d="M254,56L314,56L314,140L186,140"/><path d="M158,140L30,140L30,56"/><circle cx="172" cy="140" r="14"/><path d="M164,140Q168,131 172,140T180,140"/><path d="M60,140L88,140" stroke="#E0B400" stroke-width="2.2"/><path d="M96,140L88,143.4L88,136.6Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none"><text x="79" y="40" text-anchor="middle">R</text><text x="168" y="40" text-anchor="middle">L</text><text x="250" y="36" text-anchor="middle">C</text><text x="79" y="84" text-anchor="middle">V<tspan font-size="10" dy="3">R</tspan><tspan dy="-3">&#8203;</tspan></text><text x="168" y="84" text-anchor="middle">V<tspan font-size="10" dy="3">L</tspan><tspan dy="-3">&#8203;</tspan></text><text x="250" y="88" text-anchor="middle">V<tspan font-size="10" dy="3">C</tspan><tspan dy="-3">&#8203;</tspan></text><text x="78" y="130" text-anchor="middle" font-style="italic">i</text><text x="172" y="120" text-anchor="middle">V</text></g></svg>
caption: One current; three voltages that peak at different times.
part: 104, 56 | Resistor side | $V_{R}$ is in phase with i.
part: 204, 56 | Inductor side | $V_{L}$ is a quarter cycle ahead of i.
part: 276, 56 | Capacitor side | $V_{C}$ is a quarter cycle behind i.
part: 30, 98 | The one current | The same at every point of a series circuit.
```

Since the current is shared, draw it first, along the x-axis. Then $V_R=IR$ lies along it, $V_L=IX_L$ points 90° ahead (up), and $V_C=IX_C$ points 90° behind (down).

```ng-figure
id: ch07-phasor
title: Phasor diagram of series LCR
svg:
<svg viewBox="0 0 320 210" role="img" aria-label="Phasor diagram of a series LCR circuit" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M60,150L290,150"/><path d="M290,150L285.4,152L285.4,148Z" fill="currentColor" stroke="none"/><path class="u" d="M60,150L210,150" stroke-width="2.4"/><path class="uf" d="M210,150L204.5,152.4L204.5,147.6Z" stroke="none"/><path class="u" d="M60,150L60,20" stroke-width="2"/><path class="uf" d="M60,20L62.4,25.5L57.6,25.5Z" stroke="none"/><path class="u" d="M66,150L66,200" stroke-width="2"/><path class="uf" d="M66,200L63.6,194.5L68.4,194.5Z" stroke="none"/><path d="M60,150L60,70" stroke="#E0B400" stroke-width="3"/><path d="M60,70L62.4,75.5L57.6,75.5Z" fill="#E0B400" stroke="none"/><path d="M60,150L210,70" stroke="#E0B400" stroke-width="2.4"/><path d="M210,70L206.3,74.7L204,70.4Z" fill="#E0B400" stroke="none"/><path d="M210,150L210,70" stroke-dasharray="4 3"/><path d="M60,70L210,70" stroke-dasharray="4 3"/><path d="M100,150 A40,40 0 0 0 95.3,131.2"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="295" y="154" text-anchor="start" font-style="italic">I</text><text x="210" y="166">V<tspan font-size="9" dy="3">R</tspan><tspan dy="-3">&#8203;</tspan> = IR</text><text x="54" y="30" text-anchor="end">V<tspan font-size="9" dy="3">L</tspan><tspan dy="-3">&#8203;</tspan></text><text x="72" y="196" text-anchor="start">V<tspan font-size="9" dy="3">C</tspan><tspan dy="-3">&#8203;</tspan></text><text x="54" y="74" text-anchor="end" font-size="11">V<tspan font-size="9" dy="3">L</tspan><tspan dy="-3">&#8203;</tspan> − V<tspan font-size="9" dy="3">C</tspan><tspan dy="-3">&#8203;</tspan></text><text x="216" y="66" text-anchor="start" font-style="italic" font-weight="bold">V</text><text x="108" y="142" text-anchor="start" font-style="italic">φ</text></g></svg>
caption: Series LCR (here $V_{L}$ > $V_{C}$): the same I flows through all three. $V_{R}$ is in phase with I, $V_{L}$ leads by 90°, $V_{C}$ lags by 90°. The resultant V leads I by φ.
part: 160, 150 | $V_{R}$ | In phase with the current.
part: 60, 50 | $V_{L}$ | Leads the current by 90°.
part: 66, 174 | $V_{C}$ | Lags the current by 90°.
part: 146, 104 | Resultant V | V = √($V_{R}$² + ($V_{L}$ − $V_{C}$)²).
```

$V_L$ and $V_C$ are opposite, so they partly cancel, leaving $V_L-V_C$. By Pythagoras

$$V^2=V_R^2+(V_L-V_C)^2$$

$$V^2=I^2\left[R^2+(X_L-X_C)^2\right]$$

:::formula Impedance of a series LCR circuit
$Z=\sqrt{R^2+(X_L-X_C)^2}$;   $I=\dfrac{V}{Z}$

Phase angle: $\tan\phi=\dfrac{X_L-X_C}{R}$ ($V$ leads $I$ if $X_L>X_C$, lags if $X_C>X_L$)
:::

$Z$ is the **[[impedance]]**: the total opposition to AC, in ohms.

:::tip Two ways to write φ
NCERT writes $i=i_m\sin(\omega t+\phi)$ and $\tan\phi=(X_C-X_L)/R$, so there $\phi$ is how far the *current* leads. Here $\phi$ is how far the *voltage* leads. Both score; say in words which quantity leads.
:::

:::skeleton Answer skeleton: impedance by phasors (3 marks)
Phasor diagram: $I$ reference, $V_R$ along $I$, $V_L$ ahead by 90°, $V_C$ behind by 90° [1]

$V=\sqrt{V_R^2+(V_L-V_C)^2}=I\sqrt{R^2+(X_L-X_C)^2}$ [1]

**$Z=\sqrt{R^2+(X_L-X_C)^2}$, $\tan\phi=\dfrac{X_L-X_C}{R}$** [1]
:::

```ng-video
id: watch-lcr-impedance
title: Worked example: Impedance in series LCR circuit | AC | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=ofnIIb6Y2IA
channel: Khan Academy India - English
note: Pause before the answer, draw the phasors for the numbers given and find $Z$ yourself.
```

```ng-derive
id: derive-lcr-impedance
title: Impedance of a series LCR circuit
prompt: Using a phasor diagram, obtain the impedance and the phase angle of a series LCR circuit.
time: 5
check: Phasor diagram: I as reference, $V_R$ along I, $V_L$ 90° ahead, $V_C$ 90° behind | 1
check: $V^2=V_R^2+(V_L-V_C)^2=I^2[R^2+(X_L-X_C)^2]$ | 1
check: $Z=\sqrt{R^2+(X_L-X_C)^2}$ and $\tan\phi=\dfrac{X_L-X_C}{R}$ | 1
```

```ng-draw
id: draw-lcr-phasor
title: Draw the phasor diagram of a series LCR circuit
svg: ref: notes#ch07-phasor
time: 3
```

```ng-numerical
id: lcr-impedance
title: Series LCR with fresh numbers
question: A series circuit has $R={{R}}\ \Omega$, $X_L={{XL}}\ \Omega$ and $X_C={{XC}}\ \Omega$ on a {{V}} V rms supply. Find the current and the average power.
var: R | 10 | 60 | 10
var: XL | 20 | 100 | 10
var: XC | 10 | 80 | 10
var: V | 100 | 240 | 20
let: Z = sqrt(R^2 + (XL - XC)^2)
let: I = V/Z
answer: I^2*R
unit: W
step: $Z=\sqrt{R^2+(X_L-X_C)^2}=\sqrt{ {{R}}^2+({{XL}}-{{XC}})^2 }={{Z}}\ \Omega$
step: $I=\dfrac VZ={{I}}$ A; $\cos\phi=\dfrac RZ={{R/Z}}$
step: $P=I^2R=$ **{{I^2*R}} W**
```

**In one breath:** In series LCR the same current flows; $V_L$ and $V_C$ point opposite ways on the phasor diagram, so $Z=\sqrt{R^2+(X_L-X_C)^2}$ and $\tan\phi=(X_L-X_C)/R$.

## The voltages that add up to too much

*NCERT Example 7.6 · Points to Ponder 5*

A resistor of 80 Ω and a capacitor of reactance 60 Ω are in series on 200 V. A student measures 160 V across the resistor and 120 V across the capacitor, 280 V in all. Is a meter broken?

No. The two voltages peak a quarter cycle apart, so their rms values add like the sides of a right triangle.

```ng-figure
id: ch07-triangle
title: 160 and 120 make 200
svg:
<svg viewBox="0 0 344 190" role="img" aria-label="Left: 160 volts and 120 volts laid end to end make 280. Right: drawn at right angles they make a hypotenuse of 200 volts" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="20" y="20" width="26" height="80" class="u"/><rect x="20" y="100" width="26" height="60" stroke="#E0B400" stroke-width="2.4"/><rect x="82" y="60" width="26" height="100" stroke-width="2.4"/><path d="M12,160L120,160"/><path d="M196,34L300,34" class="u" stroke-width="3"/><path d="M308,34L300,37.4L300,30.6Z" class="uf" stroke="none"/><path d="M308,34L308,110" stroke="#E0B400" stroke-width="3"/><path d="M308,118L304.6,110L311.4,110Z" fill="#E0B400" stroke="none"/><path d="M196,34L301.6,113.2" stroke-width="3"/><path d="M308,118L299.6,115.9L303.6,110.5Z" fill="currentColor" stroke="none"/><path d="M298,34L298,44L308,44" stroke-width="1"/><g fill="currentColor" stroke="none"><text x="33" y="66" text-anchor="middle">160</text><text x="33" y="134" text-anchor="middle">120</text><text x="95" y="114" text-anchor="middle">200</text><text x="33" y="178" text-anchor="middle">280?</text><text x="95" y="178" text-anchor="middle">source</text><text x="320" y="24" text-anchor="end">V<tspan font-size="10" dy="3">R</tspan><tspan dy="-3">&#8203;</tspan> = 160 V</text><text x="220" y="98" text-anchor="middle">V = 200 V</text><text x="308" y="138" text-anchor="end">V<tspan font-size="10" dy="3">C</tspan><tspan dy="-3">&#8203;</tspan> = 120 V</text></g></svg>
caption: Left: laid end to end the readings are too tall. Right: as phasors they close on the source voltage.
part: 203, 34 | Voltage across R | Along the current.
part: 308, 62 | Voltage across C | 90° behind the current.
part: 270, 90 | Source voltage | The hypotenuse, 200 V.
```

$$Z=\sqrt{80^2+60^2}=100\ \Omega$$

$$I=\frac{200}{100}=2\ \text{A}$$

$$\sqrt{160^2+120^2}=200\ \text{V}$$

Kirchhoff's rule still holds at every **instant**: $v=v_R+v_C$. It is the rms readings that do not simply add. With both $L$ and $C$ present, one element can even read *more* than the source.

```ng-numerical
id: two-voltmeters
title: Two voltmeters, one source
question: In a series RC circuit on AC, the voltmeter across R reads {{a}} V and the one across C reads {{b}} V. What is the source voltage?
var: a | 40 | 200 | 10
var: b | 30 | 200 | 10
answer: sqrt(a^2+b^2)
unit: V
step: The two are 90° apart, so $V=\sqrt{V_R^2+V_C^2}$
step: $V=\sqrt{ {{a}}^2+{{b}}^2 }=$ **{{sqrt(a^2+b^2):1}} V**, not {{a+b}} V
```

**In one breath:** rms voltages in series add as phasors, not as numbers: $V=\sqrt{V_R^2+(V_L-V_C)^2}$, so the readings may total more than the source.

## Resonance

*NCERT 7.6.2 · Figure 7.14 · Example 7.9 · Exercises Q7.6–Q7.8 · Points to Ponder 8*

A swing pushed at its own natural [[frequency]] goes high with small pushes. An LCR circuit has such a frequency too. $X_L$ rises with frequency and $X_C$ falls, so at one frequency they are equal and cancel. The impedance is then just $R$, its smallest value, and the current is largest. This is **[[resonance]]**.

:::formula Resonance in series LCR
$X_L=X_C\Rightarrow\omega_0=\dfrac{1}{\sqrt{LC}}$, $\nu_0=\dfrac{1}{2\pi\sqrt{LC}}$

At resonance $Z=R$, $I_\text{max}=V/R$, $\phi=0$ (current in phase with voltage)
:::

```ng-figure
id: ch07-resonance
title: Resonance curve
svg:
<svg viewBox="0 0 390 150" role="img" aria-label="Current against angular frequency in a series LCR circuit for two resistances" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,135L360,135"/><path d="M360,135L355.4,137L355.4,133Z" fill="currentColor" stroke="none"/><path d="M30,135L30,15"/><path d="M30,15L32,19.6L28,19.6Z" fill="currentColor" stroke="none"/><path class="u" d="M46.5,133.2L51.5,132.6L56.4,132L61.4,131.5L66.3,130.8L71.2,130.2L76.2,129.5L81.1,128.8L86.1,128.1L91,127.3L96,126.5L100.9,125.5L105.9,124.5L110.8,123.5L115.8,122.3L120.7,120.9L125.7,119.4L130.6,117.7L135.6,115.8L140.5,113.6L145.5,110.9L150.4,107.8L155.4,104L160.3,99.3L165.3,93.4L170.2,85.9L175.2,76.1L180.1,63.5L185.1,48.3L190,33.6L195,27L200,33.2L204.9,46.5L209.8,60L214.8,71.1L219.7,79.8L224.7,86.6L229.7,92L234.6,96.2L239.5,99.7L244.5,102.6L249.5,105.1L254.4,107.2L259.4,108.9L264.3,110.5L269.2,111.9L274.2,113.1L279.1,114.2L284.1,115.1L289,116L294,116.8L299,117.5L303.9,118.2L308.8,118.8L313.8,119.4L318.7,119.9L323.7,120.4L328.7,120.8L333.6,121.2L338.5,121.6L343.5,122" stroke-width="2"/><path d="M46.5,132L51.5,131L56.4,130.1L61.4,129.1L66.3,128.1L71.2,127.1L76.2,126L81.1,124.9L86.1,123.7L91,122.4L96,121.1L100.9,119.7L105.9,118.2L110.8,116.6L115.8,114.9L120.7,113L125.7,111L130.6,108.8L135.6,106.4L140.5,103.8L145.5,101L150.4,98.1L155.4,94.9L160.3,91.5L165.3,88.1L170.2,84.8L175.2,81.6L180.1,78.9L185.1,76.8L190,75.4L195,75L200,75.4L204.9,76.6L209.8,78.3L214.8,80.4L219.7,82.7L224.7,85L229.7,87.4L234.6,89.7L239.5,91.8L244.5,93.9L249.5,95.8L254.4,97.5L259.4,99.1L264.3,100.6L269.2,102L274.2,103.3L279.1,104.5L284.1,105.6L289,106.7L294,107.6L299,108.5L303.9,109.4L308.8,110.1L313.8,110.9L318.7,111.6L323.7,112.2L328.7,112.8L333.6,113.4L338.5,114L343.5,114.5" stroke="#E0B400" stroke-width="2"/><path d="M195,135L195,27" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="360" y="148" text-anchor="end" font-style="italic">ω</text><text x="26" y="19" text-anchor="end" font-style="italic">I</text><text x="195" y="148" font-style="italic">ω₀</text><text class="uf" x="223" y="35" text-anchor="start" font-size="11">small R (sharp)</text><text x="265" y="90" text-anchor="start" font-size="11">large R</text></g></svg>
caption: Current peaks at ω₀ = 1/√(LC). A smaller resistance gives a taller, sharper peak.
part: 195, 27 | Sharp peak | Small R: tall, narrow resonance.
part: 195, 135 | ω₀ | Resonant frequency 1/√(LC).
part: 290, 110 | Broad peak | Large R: lower, wider curve.
```

The resistance does not change *where* the peak is, only how tall and sharp it is.

:::skeleton Worked example: resonant frequency
*Find the resonant frequency of a series circuit with $L=0.5$ H and $C=20$ µF.*

$\nu_0=\dfrac{1}{2\pi\sqrt{LC}}$ [½]

$=\dfrac{1}{2\pi\sqrt{0.5\times20\times10^{-6}}}=\dfrac{1}{2\pi\times3.16\times10^{-3}}\approx$ **50 Hz** [½]
:::

```ng-graph
id: resonance-curve
title: Current against frequency in series LCR
x: f (Hz) | 10 | 200
y: I (A) | 0 | 12
curve: I = V/Z | 220/sqrt(R^2 + (2*pi*x*L - 1/(2*pi*x*C*1e-6))^2)
slider: R | $R$ (Ω) | 20 | 200 | 10 | 40
slider: L | $L$ (H) | 0.1 | 1 | 0.05 | 0.5
slider: C | $C$ (µF) | 5 | 50 | 1 | 20
preset: Sharp | R=20, L=0.5, C=20
preset: Broad | R=150, L=0.5, C=20
note: 220 V supply. The peak sits at $f_0=1/2\pi\sqrt{LC}$ (about 50 Hz for 0.5 H and 20 µF) and its height is $V/R$.
```

```ng-video
id: watch-lcr-resonance
title: LCR resonance & resonant frequency | A.C. | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=t7dmb3RmKfg
channel: Khan Academy India - English
note: Then sketch current against frequency for two values of $R$ and mark $\omega_0=1/\sqrt{LC}$.
```

```ng-mnemonic
id: resonance-barabar
title: Condition for resonance
trick: **"Jab $X_L$ aur $X_C$ barabar, tab current zabardast"**
meaning: Resonance: $X_L=X_C$, so $Z=R$ (minimum) and $I=V/R$ (maximum), $\cos\phi=1$.
meaning: $\omega_0=1/\sqrt{LC}$; needs both L and C.
prompt: What is the condition for resonance in a series LCR circuit, and what happens to the current?
```

```ng-numerical
id: resonant-frequency
title: Resonant frequency
question: A series circuit has $L={{L}}$ mH and $C={{C}}$ µF. Find its resonant frequency.
var: L | 10 | 100 | 10
var: C | 1 | 20 | 1
answer: 1/(2*pi*sqrt(L*1e-3*C*1e-6))
unit: Hz
step: $\nu_0=\dfrac{1}{2\pi\sqrt{LC}}=\dfrac{1}{2\pi\sqrt{ {{L}}\times10^{-3}\times{{C}}\times10^{-6} }}$
step: $\nu_0=$ **{{1/(2*pi*sqrt(L*1e-3*C*1e-6))}} Hz**
```

**In one breath:** At $\omega_0=1/\sqrt{LC}$ the reactances cancel, $Z=R$ and the current peaks; a small $R$ gives a sharp peak, but does not move it.

## Either side of resonance, and what it is used for

*NCERT 7.6.2 · Example 7.10*

Below $\nu_0$ the capacitor's reactance is the larger, so the circuit behaves like a capacitor and the current leads. Above $\nu_0$ the coil wins and the current lags.

```ng-figure
id: ch07-sides
title: Below, at and above resonance
svg:
<svg viewBox="0 0 344 182" role="img" aria-label="Phasor diagrams below, at and above the resonant frequency" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M16,72L74,72" class="u" stroke-width="2.6"/><path d="M82,72L74,75.4L74,68.6Z" class="uf" stroke="none"/><path d="M16,72L16,62" stroke-width="1.6"/><path d="M16,54L19.4,62L12.6,62Z" fill="currentColor" stroke="none"/><path d="M16,72L16,114" stroke-width="1.6"/><path d="M16,122L12.6,114L19.4,114Z" fill="currentColor" stroke="none"/><path d="M16,72L74.8,100.5" stroke="#E0B400" stroke-width="3"/><path d="M82,104L73.3,103.5L76.3,97.5Z" fill="#E0B400" stroke="none"/><path d="M132,72L132,42" stroke-width="1.6"/><path d="M132,34L135.4,42L128.6,42Z" fill="currentColor" stroke="none"/><path d="M132,72L132,102" stroke-width="1.6"/><path d="M132,110L128.6,102L135.4,102Z" fill="currentColor" stroke="none"/><path d="M132,72L190,72" stroke="#E0B400" stroke-width="3"/><path d="M198,72L190,75.4L190,68.6Z" fill="#E0B400" stroke="none"/><path d="M248,72L306,72" class="u" stroke-width="2.6"/><path d="M314,72L306,75.4L306,68.6Z" class="uf" stroke="none"/><path d="M248,72L248,30" stroke-width="1.6"/><path d="M248,22L251.4,30L244.6,30Z" fill="currentColor" stroke="none"/><path d="M248,72L248,82" stroke-width="1.6"/><path d="M248,90L244.6,82L251.4,82Z" fill="currentColor" stroke="none"/><path d="M248,72L306.8,43.5" stroke="#E0B400" stroke-width="3"/><path d="M314,40L308.3,46.5L305.3,40.5Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none"><text x="46" y="154" text-anchor="middle" font-weight="bold">below ν₀</text><text x="46" y="172" text-anchor="middle">I leads</text><text x="162" y="154" text-anchor="middle" font-weight="bold">at ν₀</text><text x="162" y="172" text-anchor="middle">in step</text><text x="278" y="154" text-anchor="middle" font-weight="bold">above ν₀</text><text x="278" y="172" text-anchor="middle">I lags</text><text x="20" y="48" text-anchor="start">V<tspan font-size="10" dy="3">L</tspan><tspan dy="-3">&#8203;</tspan></text><text x="22" y="128" text-anchor="start">V<tspan font-size="10" dy="3">C</tspan><tspan dy="-3">&#8203;</tspan></text><text x="82" y="64" text-anchor="start">I</text><text x="88" y="110" text-anchor="start" font-weight="bold">V</text><text x="204" y="64" text-anchor="start">V, I</text><text x="318" y="86" text-anchor="start">I</text><text x="318" y="42" text-anchor="start" font-weight="bold">V</text></g></svg>
caption: The same circuit at three frequencies. Gold: source voltage. Orange: current.
part: 16, 92 | $X_{C}$ is larger | V falls below I: the current leads.
part: 165, 72 | $X_{L}$ = $X_{C}$ | They cancel: V and I lie together.
part: 248, 52 | $X_{L}$ is larger | V rises above I: the current lags.
```

**Tuning.** Every station's signal reaches a radio's aerial at once. Changing $C$ moves $\nu_0$ until it matches one station; only that one drives a large current.

**Metal detectors.** The doorway at an airport is a large coil in a circuit tuned to resonance. Metal in a pocket changes the coil's inductance, the circuit slips off its peak, and the change of current sounds the alarm.

<aside class="side-note"><b>Side note:</b> An MRI scanner listens in the same way. The body's hydrogen nuclei answer with a faint radio signal of one known frequency, and the receiving coil placed over the knee or the head is joined to capacitors so that it resonates at exactly that frequency.</aside>

Resonance needs **both** $L$ and $C$, because only opposite voltages can cancel. There is none in an RL or an RC circuit.

:::tip Large voltages from a small source
At resonance $V_L=V_C=IX_L$, which can be many times the source voltage. With $R=10$ Ω and $X_L=X_C=100$ Ω on 20 V, the current is 2 A and each reads 200 V.
:::

```ng-fill
id: which-side
title: Which side of the peak?
cols: What you see | The source is
row: Current leads the voltage | [[below ν₀]]
row: Current is in phase | [[at ν₀]]
row: $X_L=50$ Ω, $X_C=20$ Ω | [[above ν₀]]
row: Raising ν raises the current | [[below ν₀]]
```

**In one breath:** Below resonance a series LCR circuit is capacitive, above it inductive; tuners and metal detectors work by moving onto or off the peak.

## Power in AC circuits and power factor

*NCERT 7.7 · Example 7.8 · Points to Ponder 2, 9*

With $v=v_m\sin\omega t$ and $i=i_m\sin(\omega t-\phi)$, the product of two sines splits into two parts:

$$p=\frac{v_mi_m}{2}\left[\cos\phi-\cos(2\omega t-\phi)\right]$$

The second part swings evenly about zero and averages out. The first part stays.

:::formula Average power and power factor
$P=V_\text{rms}I_\text{rms}\cos\phi=I^2Z\cos\phi$

[[Power factor|power-factor]] $\cos\phi=\dfrac{R}{Z}$
:::

Slide $\phi$ and watch the power curve sink:

```ng-graph
id: power-and-phase
title: Power when v and i drift apart
x: ωt (radians) | 0 | 12.6
y: v, i and p | -1.2 | 1.2
curve: v | sin(x)
curve: i | sin(x - f*pi/180)
curve: p = vi | sin(x)*sin(x - f*pi/180)
slider: f | $\phi$ (degrees) | 0 | 90 | 5 | 0
preset: Resistor | f=0
preset: Coil with resistance | f=45
preset: Pure inductor | f=90
note: The average of $p$ is $\tfrac12\cos\phi$ on this scale. At $\phi=0$ the power never goes below zero. At 90° it is below zero as much as above, so the average is nothing.
```

- **Pure resistor, or LCR at resonance:** $\cos\phi=1$, the greatest power.
- **Pure $L$ or $C$:** $\cos\phi=0$, no average power though a current flows. Such a current is called **[[wattless|wattless-current]]**.
- **Any other circuit:** only the resistance uses power, so $VI\cos\phi$ always equals $I^2R$.

:::skeleton Worked example: power factor
*A series circuit has $R=30$ Ω, $X_L=80$ Ω and $X_C=40$ Ω on a 200 V rms supply. Find the current, the power factor and the average power.*

$Z=\sqrt{30^2+(80-40)^2}=50$ Ω, so $I=\dfrac{200}{50}=$ **4 A** [1]

$\cos\phi=\dfrac{R}{Z}=\dfrac{30}{50}=$ **0.6** [½]

$P=VI\cos\phi=200\times4\times0.6=$ **480 W** (check: $I^2R=16\times30=480$ W) [½]
:::

```ng-video
id: watch-power-factor
title: What is power factor? (Power in AC circuits) | Alternating current | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=OF4eBIdlmyc
channel: Khan Academy India - English
note: Then draw the phasor of a current lagging the voltage by $\phi$ and split it into $I\cos\phi$ (power) and $I\sin\phi$ (wattless).
```

```ng-numerical
id: coil-power-factor
title: Power drawn by a coil on the mains
question: A coil of resistance {{R}} Ω and inductance {{L}} H is connected to a 220 V, 50 Hz supply. Find its power factor and the average power it draws.
var: R | 10 | 50 | 10
var: L | 0.05 | 0.3 | 0.05
let: XL = 2*pi*50*L
let: Z = sqrt(R^2+XL^2)
let: I = 220/Z
answer: I^2*R
unit: W
step: $X_L=2\pi\nu L=2\pi\times50\times{{L}}={{XL:1}}$ Ω; $Z=\sqrt{R^2+X_L^2}={{Z:1}}$ Ω
step: $I=\dfrac{V}{Z}={{I:2}}$ A; $\cos\phi=\dfrac{R}{Z}={{R/Z:2}}$
step: $P=I^2R=$ **{{I^2*R:0}} W** (not $VI$, which ignores $\cos\phi$)
```

**In one breath:** Average power is $VI\cos\phi$ with $\cos\phi=R/Z$: all of $VI$ in a resistor or at resonance, none in a pure $L$ or $C$.

## Mending a poor power factor

*NCERT Example 7.7 · Figure 7.15*

A motor is mostly coils, so its current lags. Suppose it draws 10 A at 220 V with $\cos\phi=0.6$. Split the current into two parts: $I_p=I\cos\phi$ along the voltage, which does the work, and $I_q=I\sin\phi$ at right angles, which does none.

```ng-figure
id: ch07-correct
title: A capacitor cancels the wattless current
svg:
<svg viewBox="0 0 344 200" role="img" aria-label="Current I lagging the voltage, split into a part along V and a part at right angles; a capacitor current of equal size points the other way" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,60L302,60" stroke-width="1.6"/><path d="M310,60L302,63.4L302,56.6Z" fill="currentColor" stroke="none"/><path d="M40,60L122,60" class="u" stroke-width="4"/><path d="M130,60L122,63.4L122,56.6Z" class="uf" stroke="none"/><path d="M40,60L125.2,173.6" stroke-width="2.6"/><path d="M130,180L122.5,175.6L127.9,171.6Z" fill="currentColor" stroke="none"/><path d="M130,60L130,172" stroke="#E0B400" stroke-width="3"/><path d="M130,180L126.6,172L133.4,172Z" fill="#E0B400" stroke="none"/><path d="M230,180L230,68" stroke="#E0B400" stroke-width="3" stroke-dasharray="6 4"/><path d="M230,60L233.4,68L226.6,68Z" fill="#E0B400" stroke="none"/><path d="M130,180L230,180" stroke-width="1" stroke-dasharray="3 4"/><g fill="currentColor" stroke="none"><text x="314" y="65" text-anchor="start" font-weight="bold">V</text><text x="90" y="36" text-anchor="middle">I<tspan font-size="10" dy="3">p</tspan><tspan dy="-3">&#8203;</tspan> = 6 A</text><text x="48" y="136" text-anchor="middle">I = 10 A</text><text x="138" y="136" text-anchor="start">I<tspan font-size="10" dy="3">q</tspan><tspan dy="-3">&#8203;</tspan> = 8 A</text><text x="238" y="126" text-anchor="start">capacitor</text><text x="238" y="142" text-anchor="start">current, 8 A</text><text x="76" y="78" text-anchor="middle">φ</text></g></svg>
caption: The current of a motor, and the current of a capacitor joined in parallel with it.
part: 112, 60 | Working part $I_{p}$ | In phase with V: it carries all the power.
part: 130, 160 | Wattless part $I_{q}$ | 90° behind V: it carries none.
part: 230, 90 | Capacitor current | 90° ahead of V, so it cancels $I_{q}$ in the supply line.
```

The useful power, $220\times6=1320$ W, needs only 6 A. The other 8 A runs to and fro between motor and power station and heats the cables on the way. The loss is $I^2r$, so 10 A wastes $(10/6)^2\approx2.8$ times as much as 6 A would.

The cure is a capacitor **in parallel** with the motor. Its current leads by 90°, opposite to $I_q$. Choose it to draw 8 A and the two cancel in the supply lines. The motor still gets its 10 A; the cable carries 6 A.

:::skeleton Worked example: the capacitor for this motor
$X_C=\dfrac{V}{I_q}=\dfrac{220}{8}=27.5$ Ω [½]

$C=\dfrac{1}{2\pi\nu X_C}=\dfrac{1}{314\times27.5}\approx$ **116 µF** [½]
:::

```ng-numerical
id: split-the-current
title: The part that works and the part that does not
question: A machine draws {{I}} A at 220 V with power factor 0.8. Find the wattless current.
var: I | 5 | 50 | 5
let: Ip = 0.8*I
answer: 0.6*I
unit: A
step: $I_p=I\cos\phi={{I}}\times0.8={{Ip}}$ A
step: $\sin\phi=\sqrt{1-0.8^2}=0.6$, so $I_q={{I}}\times0.6=$ **{{0.6*I}} A**
```

**In one breath:** A low power factor means extra current and extra line loss for the same work; a parallel capacitor supplies an equal, opposite wattless current.

## The transformer

*NCERT 7.8 · Figure 7.16 · Points to Ponder 11*

A [[transformer]] changes an AC voltage up or down by [[mutual induction|mutual-inductance]]. Two insulated coils, the primary ($N_p$ turns) and the secondary ($N_s$ turns), are wound on one [[laminated|lamination]] [[soft-iron]] core, side by side or one over the other.

<aside class="discovery discovery--story" id="story-tesla"><span class="discovery__kicker">True story · Budapest 1882 to Niagara 1896</span><b class="discovery__title">Tesla, Edison and the war of the currents</b>
<svg class="story__strip" viewBox="0 0 360 144" role="img" aria-label="Three panels: Tesla beside a circle of turning arrows; a transformer with two coils; a waterfall sending power along a line to a city" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(4,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><circle cx="26" cy="43" r="8"/><path d="M26,51 V74 M26,74 L19,96 M26,74 L33,96"/><path d="M16,47 L26,57 L36,47"/><circle cx="76" cy="50" r="24" class="u"/><path d="M76,26 l8,-4 M76,26 l7,5 M52,50 l-4,8 M52,50 l5,7 M100,50 l4,-8 M100,50 l-5,-7" class="u"/><circle cx="76" cy="50" r="5" fill="#E0B400" stroke="currentColor"/></g><text x="60.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1882: a field</text><text x="60.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">that turns</text><g transform="translate(123,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><rect x="34" y="26" width="46" height="56" rx="3" stroke-width="5"/><path d="M14,40 h20 M14,70 h20 M80,36 h20 M80,74 h20"/><path d="M30,38 q8,4 0,8 q8,4 0,8 q8,4 0,8 q8,4 0,8 M84,32 q-8,3 0,6 q-8,3 0,6 q-8,3 0,6 q-8,3 0,6 q-8,3 0,6 q-8,3 0,6 q-8,3 0,6" class="u"/></g><text x="179.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">AC can be</text><text x="179.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">stepped up</text><g transform="translate(242,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><path d="M10,20 Q22,22 22,40 V92 M18,40 v50 M26,30 v60" class="u" stroke-width="1.5"/><path d="M30,90 h20 M40,90 V30 M32,36 h16" /><path d="M48,32 Q66,40 84,34" stroke-width="1.5"/><path d="M76,90 V58 h10 V90 M86,90 V46 h12 V90 M70,90 H104"/><path d="M90,52 h4 M90,62 h4 M78,66 h4" stroke="#E0B400" stroke-width="3"/></g><text x="298.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1896: Niagara</text><text x="298.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">lights Buffalo</text></svg>
<p>As Nikola Tesla told it years later, the idea came to him in 1882 while walking in a park in Budapest: two alternating currents, out of step with each other, can make a magnetic field that turns round and drags a motor with it, with no sparking brushes. In 1884 he reached New York and worked for a few months for Thomas Edison, whose power stations sent out direct current.</p>
<p>Direct current could not be stepped up in voltage, so it wasted power in the wires and each station could only serve a small area around it. Alternating current could: a transformer raises the voltage for the long lines and lowers it again near the homes. George Westinghouse bought Tesla's AC patents in 1888. AC lit the Chicago World's Fair in 1893, and in 1896 power from Niagara Falls reached Buffalo, about 40 km away.</p>
<p class="story__myth"><b>Myth check:</b> "Edison was wrong and DC is dead." Not so: Edison was one of the great inventors, and today very long lines, such as India's ±800 kV links, carry DC using modern electronics. Your phone runs on DC too.</p>
<p class="discovery__why"><b>Why it matters here:</b> A transformer works only when the current keeps changing. That is why the grid runs on AC: $V_s/V_p=N_s/N_p$ lets us send power at high voltage and low current, losing far less as heat.</p></aside>

```ng-figure
id: ch07-transformer
title: Step-up transformer
svg:
<svg viewBox="0 0 380 200" role="img" aria-label="Step-up transformer: primary and secondary coils on a laminated core" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M80,30L300,30L300,170L80,170Z" stroke-width="3"/><path d="M120,65L260,65L260,135L120,135Z" stroke-width="2"/><ellipse class="u" cx="100" cy="50" rx="22" ry="6" fill="none"/><ellipse class="u" cx="100" cy="72" rx="22" ry="6" fill="none"/><ellipse class="u" cx="100" cy="94" rx="22" ry="6" fill="none"/><ellipse class="u" cx="100" cy="116" rx="22" ry="6" fill="none"/><ellipse class="u" cx="100" cy="138" rx="22" ry="6" fill="none"/><ellipse class="u" cx="280" cy="42" rx="22" ry="5" fill="none"/><ellipse class="u" cx="280" cy="57" rx="22" ry="5" fill="none"/><ellipse class="u" cx="280" cy="72" rx="22" ry="5" fill="none"/><ellipse class="u" cx="280" cy="87" rx="22" ry="5" fill="none"/><ellipse class="u" cx="280" cy="102" rx="22" ry="5" fill="none"/><ellipse class="u" cx="280" cy="117" rx="22" ry="5" fill="none"/><ellipse class="u" cx="280" cy="132" rx="22" ry="5" fill="none"/><ellipse class="u" cx="280" cy="147" rx="22" ry="5" fill="none"/><path d="M78,50L40,50"/><path d="M78,138L40,138"/><path d="M302,42L340,42"/><path d="M302,147L340,147"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="100" y="192" font-size="11">primary, N<tspan font-size="9" dy="3">p</tspan><tspan dy="-3">&#8203;</tspan></text><text x="280" y="192" font-size="11">secondary, N<tspan font-size="9" dy="3">s</tspan><tspan dy="-3">&#8203;</tspan></text><text x="190" y="104" font-size="11">laminated soft-iron core</text></g></svg>
caption: Step-up transformer ($N_{s}$ > $N_{p}$). The changing flux of the primary threads the secondary through the soft-iron core; the secondary emf is $N_{s}$/$N_{p}$ times the primary voltage.
part: 100, 95 | Primary coil | $N_{p}$ turns, connected to the AC input.
part: 280, 95 | Secondary coil | $N_{s}$ turns; $V_{s}$/$V_{p}$ = $N_{s}$/$N_{p}$.
part: 190, 30 | Laminated soft-iron core | Links the flux; laminations cut eddy-current loss.
```

An alternating current in the primary makes an alternating flux $\Phi$ in the core. The same flux passes through every turn of both coils, so every turn gets the same emf:

$$\varepsilon_p=-N_p\frac{d\Phi}{dt},\quad\varepsilon_s=-N_s\frac{d\Phi}{dt}$$

The primary has almost no resistance, so its back emf must equal the applied voltage; otherwise the current would be enormous. With a small secondary current, $v_s=\varepsilon_s$ too. Dividing gives the ratio of the turns. If no power is lost, $V_pI_p=V_sI_s$.

:::formula Ideal transformer
$\dfrac{V_s}{V_p}=\dfrac{N_s}{N_p}=\dfrac{I_p}{I_s}$

[[Step-up|step-up-transformer]]: $N_s>N_p$ (voltage up, current down). [[Step-down|step-down-transformer]]: $N_s<N_p$.
:::

Voltage up means current down, so energy is conserved. A steady current gives a steady flux and no emf: a transformer does not work on DC.

:::skeleton Worked example: step-down transformer
*A transformer steps 2200 V down to 220 V and delivers 4.4 kW. Find the turns ratio and the currents (assume it is ideal).*

$\dfrac{N_s}{N_p}=\dfrac{V_s}{V_p}=\dfrac{220}{2200}=$ **1 : 10** [½]

$I_s=\dfrac{P}{V_s}=\dfrac{4400}{220}=$ **20 A**;   $I_p=\dfrac{4400}{2200}=$ **2 A** [½]
:::

```ng-video
id: watch-transformer
title: Transformers -  working & applications (step up and step down) | A.C. | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=zf8vnCcETqM
channel: Khan Academy India - English
note: Then draw a step-up transformer with both coils on one core and write $V_s/V_p=N_s/N_p$.
```

```ng-draw
id: draw-transformer
title: Draw a step-up transformer
svg: ref: notes#ch07-transformer
time: 3
```

```ng-derive
id: derive-transformer
title: Transformer: principle and turns ratio
prompt: Explain the principle and working of a transformer. For an ideal transformer show that $\dfrac{V_s}{V_p}=\dfrac{N_s}{N_p}=\dfrac{I_p}{I_s}$, and give two energy losses with remedies.
time: 8
check: Labelled diagram: laminated core, primary, secondary; principle: mutual induction | 1
check: Same flux through every turn: $\varepsilon_p=-N_p\dfrac{d\Phi}{dt}$, $\varepsilon_s=-N_s\dfrac{d\Phi}{dt}$, so $V_s/V_p=N_s/N_p$ | 1
check: No loss: $V_pI_p=V_sI_s$, so $I_p/I_s=N_s/N_p$ | 1
check: Two losses with remedies (e.g. eddy currents → laminated core; copper loss → thick wire) | 2
```

```ng-numerical
id: transformer-ratio
title: An ideal transformer
question: A transformer has {{Np}} turns in the primary and {{Ns}} turns in the secondary. The primary is on {{Vp}} V and the secondary delivers {{Is}} A. Find the secondary voltage and the primary current.
var: Np | 100 | 1000 | 100
var: Ns | 50 | 500 | 50
var: Vp | 110 | 440 | 110
var: Is | 1 | 10 | 1
let: Vs = Vp*Ns/Np
answer: Vs*Is/Vp
unit: A
step: $V_s=V_p\dfrac{N_s}{N_p}={{Vp}}\times\dfrac{ {{Ns}} }{ {{Np}} }={{Vs}}$ V
step: Ideal: $V_pI_p=V_sI_s$, so $I_p=\dfrac{ {{Vs}}\times{{Is}} }{ {{Vp}} }=$ **{{Vs*Is/Vp}} A**
```

**In one breath:** A transformer links two coils by one changing flux: $V_s/V_p=N_s/N_p=I_p/I_s$, on AC only.

## Where a real transformer loses energy

*NCERT 7.8 (energy losses)*

Good transformers pass on more than 95 % of the energy. The rest becomes heat in four ways, two in the core, one in the wire and one in the gap between coils.

- **Flux leakage:** not all the primary flux reaches the secondary. Wind one coil over the other.
- **Resistance of the windings (copper loss):** $I^2R$ heating. Use thick wire, above all in the low-voltage winding, which carries the larger current.
- **Eddy currents:** the changing flux drives currents round inside the iron. Build the core of thin insulated sheets.
- **Hysteresis:** the core is magnetised and reversed 50 times a second. Use soft iron, which has a narrow loop.

:::formula Efficiency of a transformer
$\eta=\dfrac{\text{output power}}{\text{input power}}=\dfrac{V_sI_s}{V_pI_p}$
:::

With losses $V_pI_p$ is larger than $V_sI_s$, so the simple current ratio no longer holds. Go through the power instead.

```ng-fill
id: transformer-losses
title: Energy losses in a transformer
cols: Loss | Cause | Remedy
row: Flux leakage | not all the primary flux links the secondary | [[wind the coils one over the other]]
row: Copper loss | [[$I^2R$ heating in the windings]] | thick copper wire
row: Eddy currents | currents induced in the core | [[laminated core]]
row: Hysteresis | core magnetised back and forth | [[soft-iron core]]
```

```ng-numerical
id: transformer-efficiency
title: A transformer that is not ideal
question: A transformer on 2200 V delivers {{P}} kW with an efficiency of {{e}} %. Find the primary current.
var: P | 2 | 20 | 2
var: e | 80 | 95 | 5
let: Pin = P*1000*100/e
answer: Pin/2200
unit: A
step: Input power $=\dfrac{ {{P*1000}} }{ {{e/100}} }={{Pin:0}}$ W
step: $I_p=\dfrac{ {{Pin:0}} }{2200}=$ **{{Pin/2200:2}} A**
```

**In one breath:** Leakage, winding resistance, eddy currents and hysteresis waste a little energy; cure them by winding, thick wire, laminations and soft iron.

## From the power station to your plug

*NCERT 7.8 (long-distance transmission)*

```ng-figure
id: ch07-line
title: Up for the journey, down for the home
svg:
<svg viewBox="0 0 344 160" role="img" aria-label="Power station, step-up transformer, high-voltage line on pylons, step-down transformer, house" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="26" cy="86" r="16"/><path d="M18,86Q22,77 26,86T34,86"/><path d="M42,80L66,80"/><rect x="72" y="64" width="34" height="44" stroke-width="2.4"/><ellipse cx="72" cy="72" rx="6" ry="3" class="u"/><ellipse cx="72" cy="86" rx="6" ry="3" class="u"/><ellipse cx="72" cy="100" rx="6" ry="3" class="u"/><ellipse cx="106" cy="72" rx="6" ry="3" stroke="#E0B400" stroke-width="2"/><ellipse cx="106" cy="77.6" rx="6" ry="3" stroke="#E0B400" stroke-width="2"/><ellipse cx="106" cy="83.2" rx="6" ry="3" stroke="#E0B400" stroke-width="2"/><ellipse cx="106" cy="88.8" rx="6" ry="3" stroke="#E0B400" stroke-width="2"/><ellipse cx="106" cy="94.4" rx="6" ry="3" stroke="#E0B400" stroke-width="2"/><ellipse cx="106" cy="100" rx="6" ry="3" stroke="#E0B400" stroke-width="2"/><path d="M112,72L127,56"/><path d="M127,56Q148,66 169,56Q190,66 211,56"/><path d="M211,56L226,72"/><path d="M131,112L140,44L149,112"/><path d="M127,56L153,56"/><path d="M134,90L146,90"/><path d="M189,112L198,44L207,112"/><path d="M185,56L211,56"/><path d="M192,90L204,90"/><rect x="232" y="64" width="34" height="44" stroke-width="2.4"/><ellipse cx="232" cy="72" rx="6" ry="3" class="u"/><ellipse cx="232" cy="77.6" rx="6" ry="3" class="u"/><ellipse cx="232" cy="83.2" rx="6" ry="3" class="u"/><ellipse cx="232" cy="88.8" rx="6" ry="3" class="u"/><ellipse cx="232" cy="94.4" rx="6" ry="3" class="u"/><ellipse cx="232" cy="100" rx="6" ry="3" class="u"/><ellipse cx="266" cy="72" rx="6" ry="3" stroke="#E0B400" stroke-width="2"/><ellipse cx="266" cy="86" rx="6" ry="3" stroke="#E0B400" stroke-width="2"/><ellipse cx="266" cy="100" rx="6" ry="3" stroke="#E0B400" stroke-width="2"/><path d="M272,80L290,80"/><path d="M290,72L309,54L328,72"/><path d="M294,70L294,108L324,108L324,70"/><rect x="304" y="88" width="10" height="20"/><g fill="currentColor" stroke="none"><text x="26" y="126" text-anchor="middle">11 kV</text><text x="169" y="34" text-anchor="middle">400 kV</text><text x="309" y="126" text-anchor="middle">220 V</text><text x="89" y="126" text-anchor="middle">up</text><text x="249" y="126" text-anchor="middle">down</text><text x="169" y="134" text-anchor="middle">low current</text><text x="169" y="150" text-anchor="middle">little heat</text></g></svg>
caption: The voltages are typical ones; the step down is done in several stages.
part: 26, 70 | Generator | Makes the AC.
part: 89, 64 | Step-up transformer | More turns on the line side.
part: 169, 64 | Transmission line | Small current, so little I²r heat.
part: 249, 64 | Step-down transformers | At substations and on street poles.
```

Why climb to 400 kV only to come down again? The wires have some resistance $r$, and the heat lost in them is $I^2r$. For a power $P$ sent at voltage $V$ the current is $P/V$, so

$$\text{loss}=\left(\frac PV\right)^2r$$

Send 100 kW through wires of 2 Ω. At 1 kV the current is 100 A and 20 kW is lost, a fifth of everything. At 10 kV the current is 10 A and only 200 W is lost. **Ten times the voltage, a hundredth of the loss.**

```ng-graph
id: line-loss
title: Percentage lost in the line
x: line voltage (kV) | 1 | 12
y: power lost (%) | 0 | 40
curve: loss | min(100*P*r/(1000*x^2), 60)
slider: P | power sent (kW) | 50 | 200 | 10 | 100
slider: r | $r$ (Ω) | 1 | 4 | 0.5 | 2
note: Double the voltage and the loss falls to a quarter. Twice the copper in the wire only halves it.
```

```ng-explain
id: why-high-voltage
prompt: In three lines, explain why power is transmitted over long distances at very high voltage.
lines: 3
answer: For the same power $P=VI$, a higher voltage means a smaller current. The heat lost in the lines is $I^2R$, so a smaller current wastes far less energy. Transformers then step the voltage down near homes.
```

**In one breath:** Power goes long distances at high voltage because the current is then small and the line loss $(P/V)^2r$ falls as the square of the voltage.

## Where the sine wave comes from: the AC generator

*NCERT 6.8 (Chapter 6 of the new book) · Points to Ponder 10*

An [[AC generator|ac-generator]] turns mechanical energy into electrical energy by turning a coil (the [[armature]]) in a [[magnetic field|magnetic-field]]. [Chapter 6](#/12/science/physics/ch-06/read) follows the flux as it turns; here is the machine.

```ng-figure
id: ch07-generator
title: AC generator
svg:
<svg viewBox="0 0 344 250" role="img" aria-label="AC generator: a coil between the poles N and S, joined to two slip rings on the axle, with brushes leading to a load" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M256,148L202,154" stroke-width="0.9"/><path d="M284,158L202,182" stroke-width="0.9"/><rect x="12" y="34" width="64" height="84" class="u" stroke-width="2"/><rect x="268" y="34" width="64" height="84" class="u" stroke-width="2"/><path d="M80,50L256,50" stroke-width="0.9" stroke-dasharray="4 4"/><path d="M262,50L256,52.5L256,47.5Z" fill="currentColor" stroke="none"/><path d="M80,100L256,100" stroke-width="0.9" stroke-dasharray="4 4"/><path d="M262,100L256,102.5L256,97.5Z" fill="currentColor" stroke="none"/><path d="M172,14L172,206" stroke-width="1" stroke-dasharray="6 4"/><path d="M160,118L112,118L132,40L212,40L232,118L184,118" stroke-width="2.6"/><path d="M160,118L160,151" stroke-width="2"/><path d="M184,118L184,146" stroke-width="2"/><path d="M184,163L184,184" stroke-width="2"/><ellipse cx="172" cy="156" rx="26" ry="8" stroke="#E0B400" stroke-width="3"/><ellipse cx="172" cy="192" rx="26" ry="8" stroke="#E0B400" stroke-width="3"/><rect x="132" y="150" width="13" height="12" fill="currentColor"/><rect x="199" y="186" width="13" height="12" fill="currentColor"/><path d="M132,156L92,156L92,234L146,234"/><path d="M212,192L252,192L252,234L198,234"/><path d="M146,234L150.3,227L159,241L167.7,227L176.3,241L185,227L193.7,241L198,234" class="u" stroke-width="2"/><path d="M190,18A18,7 0 1 1 156,16" stroke-width="1.8"/><path d="M190,18l2,-9l-9,4Z" stroke="none" fill="currentColor"/><g fill="currentColor" stroke="none"><text x="44" y="82" text-anchor="middle" font-size="18" font-weight="bold">N</text><text x="300" y="82" text-anchor="middle" font-size="18" font-weight="bold">S</text><text x="200" y="18" text-anchor="start">ω</text><text x="86" y="146" text-anchor="end">brush</text><text x="260" y="186" text-anchor="start">brush</text><text x="260" y="152" text-anchor="start">slip rings</text><text x="172" y="222" text-anchor="middle">load</text><text x="248" y="46" text-anchor="middle" font-style="italic">B</text></g></svg>
caption: The coil is drawn lying along the field: flux zero, emf greatest. Each end of the coil keeps its own slip ring.
part: 44, 104 | Field magnet, N pole | The field runs from N to S across the coil.
part: 222, 80 | Armature coil | N turns, area A, turned from outside.
part: 172, 148 | Slip ring | Turns with the coil; one ring for each end.
part: 206, 192 | Brush | Fixed carbon block that rubs on the ring.
part: 172, 244 | Load | Receives current that reverses every half turn.
```

If the normal to the coil makes angle $\theta=\omega t$ with the field, the flux linkage is $NBA\cos\omega t$. Faraday's law gives

$$\varepsilon=-\frac{d}{dt}(NBA\cos\omega t)$$

:::formula AC generator
$\varepsilon=NBA\omega\sin\omega t=\varepsilon_0\sin\omega t$, peak $\varepsilon_0=NBA\omega$
:::

The emf is greatest when the plane of the coil lies along the field (flux zero but changing fastest) and zero when the plane is perpendicular to it. Each end of the coil keeps its own [[slip ring|slip-ring]], so the current that comes out reverses every half turn.

:::skeleton Worked example: peak emf
*A coil of 100 turns and area 0.1 m² rotates at 50 revolutions per second in a field of 0.01 T. Find the peak emf.*

$\varepsilon_0=NBA\omega$, $\omega=2\pi\times50=314$ rad s⁻¹ [½]

$\varepsilon_0=100\times0.01\times0.1\times314=$ **31.4 V** [½]
:::

```ng-steps
id: generator-working
title: How an AC generator makes alternating emf
step: A coil of $N$ turns and area $A$ is turned at angular speed $\omega$ between the poles of a magnet.
step: The flux through it changes as $\Phi=NBA\cos\omega t$.
step: Faraday: $\varepsilon=-\dfrac{d\Phi}{dt}=NBA\omega\sin\omega t$, largest when the coil's plane is along B.
step: Every half turn the emf reverses; slip rings and brushes pass this alternating emf to the load.
```

```ng-draw
id: draw-generator
title: Draw the AC generator
svg: ref: notes#ch07-generator
time: 3
```

```ng-video
id: watch-generator-emf
title: EMF & flux equation (& graph) of AC generator | Electromagnetic induction | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=Sp1m6GYo5iw
channel: Khan Academy India - English
note: Then sketch flux and emf against $\omega t$ on one pair of axes and mark where the emf peaks.
```

```ng-numerical
id: generator-peak-emf
title: Peak emf of a generator
question: A coil of {{N}} turns and area {{A}} cm² turns at {{f}} revolutions per second in a field of {{B}} T. Find the peak emf.
var: N | 50 | 500 | 50
var: A | 100 | 1000 | 100
var: B | 0.01 | 0.1 | 0.01
var: f | 10 | 50 | 10
let: w = 2*pi*f
answer: N*B*A*1e-4*w
unit: V
step: $\omega=2\pi\nu=2\pi\times{{f}}={{w:1}}$ rad s⁻¹
step: $\varepsilon_0=NBA\omega={{N}}\times{{B}}\times{{A}}\times10^{-4}\times{{w:1}}=$ **{{N*B*A*1e-4*w}} V** (rms value $\varepsilon_0/\sqrt2$)
```

**In one breath:** A coil turning at $\omega$ in field $B$ has flux $NBA\cos\omega t$, so emf $NBA\omega\sin\omega t$: peak when the coil's plane lies along the field.
