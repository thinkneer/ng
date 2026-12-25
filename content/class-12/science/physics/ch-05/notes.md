# Ch 5 · Magnetism and Matter

Chapter 4 showed that currents make magnetic fields. This chapter turns to magnets themselves and to materials. Three questions run through it. Why does a bar magnet behave exactly like a coil of wire? What does a field do to a magnet? And why is one material pushed out of a field, another pulled in a little, and iron grabbed hard? For the board, most of this is **qualitative**: know the ideas, the comparisons and the examples.

*Read beside the book:* [NCERT Physics Part I, Chapter 5](https://ncert.nic.in/textbook.php?leph1=5-8). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Magnetic field of a loop and a solenoid** (Ch 4).
- **Magnetic moment and torque on a loop** (Ch 4): $m=NIA$, $\tau=mB\sin\theta$.
- **Electric dipole** (Ch 1): its field lines, torque and energy. The bar magnet copies them.
- **Gauss's law** (Ch 1): flux through a closed surface.
:::

## The bar magnet and its field lines

*NCERT 5.1, 5.2, 5.2.1 · Figures 5.1, 5.2 · Example 5.4(a)*

Hang a magnet freely and one end turns to the geographic north: that end is its **north pole**. Like poles repel, unlike poles attract. Magnets can also be made: iron and its [[alloys|alloy]] take up magnetism easily.

Sprinkle iron filings around a bar magnet and they trace out its field lines. Or place a small compass at one point after another and join the directions of its needle.

- Field lines are **closed loops**: north to south outside the magnet, south to north inside it.
- The **tangent** at a point gives the direction of $\vec B$ there.
- **Crowded lines** mean a strong field, as near the poles.
- Lines **never cross**: the field cannot have two directions at one point.

```ng-figure
id: ch05-bar
title: Field lines of a bar magnet
svg:
<svg viewBox="0 0 380 195" role="img" aria-label="Field lines of a bar magnet forming closed loops" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M130,80L250,80L250,110L130,110Z" stroke-width="2"/><path d="M190,80L190,110"/><path class="u" d="M250,88 Q190,40 130,88"/><path class="uf" d="M187,64L191.6,62L191.6,66Z" stroke="none"/><path class="u" d="M250,102 Q190,150 130,102"/><path class="uf" d="M187,126L191.6,124L191.6,128Z" stroke="none"/><path class="u" d="M250,88 Q190,0 130,88"/><path class="uf" d="M187,44L191.6,42L191.6,46Z" stroke="none"/><path class="u" d="M250,102 Q190,190 130,102"/><path class="uf" d="M187,146L191.6,144L191.6,148Z" stroke="none"/><path class="u" d="M250,88 Q190,-40 130,88"/><path class="uf" d="M187,24L191.6,22L191.6,26Z" stroke="none"/><path class="u" d="M250,102 Q190,230 130,102"/><path class="uf" d="M187,166L191.6,164L191.6,168Z" stroke="none"/><path class="u" d="M138,95L242,95" stroke-width="1" stroke-dasharray="4 3"/><path class="uf" d="M242,95L237.4,97L237.4,93Z" stroke="none"/><path class="u" d="M250,95L330,95"/><path class="uf" d="M293,95L288.4,97L288.4,93Z" stroke="none"/><path class="u" d="M50,95L130,95"/><path class="uf" d="M93,95L88.4,97L88.4,93Z" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="160" y="100" font-weight="bold">S</text><text x="220" y="100" font-weight="bold">N</text><text x="190" y="186" font-size="12.5">outside N → S, inside S → N: closed loops</text></g></svg>
caption: Magnetic field lines are closed loops: outside the magnet they run from N to S, inside from S to N. A current-carrying solenoid has the same pattern.
part: 250, 110 | North pole | Outside the magnet, field lines leave from here.
part: 130, 110 | South pole | Outside lines enter here.
part: 190, 64 | Closed field line | Continues inside from S to N: no monopoles.
```

```ng-draw
id: draw-bar-lines
title: Draw the field lines of a bar magnet
svg: ref: notes#ch05-bar
time: 3
```

:::tip Not "lines of force"
A magnetic field line shows how a compass needle points. It does **not** show the force on a moving charge: that force, $q\vec v\times\vec B$, is always at right angles to the line.
:::

```ng-explain
id: explain-compass
prompt: You carry a small compass along the axis of a bar magnet, out from the N pole, round the side, and back to the S pole. In three lines, say how its needle turns and why.
lines: 3
answer: Just outside the N pole the needle points away from the magnet. Beside the middle it points backwards, from the N end towards the S end. At the S pole it points into the magnet. It always lies along the tangent to the field line, and the line runs from N to S outside.
```

**In one breath:** A bar magnet's field lines are closed loops, N to S outside and S to N inside; the tangent gives the direction of $\vec B$, crowding gives its strength, and lines never cross.

## A bar magnet is an equivalent solenoid

*NCERT 5.2.2 · Figures 5.2, 5.3(a) · Example 5.1(a) · Exercise Q5.3*

Put a current-carrying [[solenoid]] beside a bar magnet of the same size and plot both fields. Outside, they are the same.

```ng-figure
id: ch05-solenoid
title: Same field, two sources
svg:
<svg viewBox="0 0 364 196" role="img" aria-label="Computed field lines of a bar magnet and of a solenoid of the same size" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M92,88L98,88L104,88L110,88L116,88L122,88L128,88L134,88L140,88L146,88L152,88L158,88L164,88L170,88L176,88L178.4,88" stroke-width="1.1"/><path d="M92,88L86,88L80,88L74,88L68,88L62,88L56,88L50,88L44,88L38,88L32,88L26,88L20,88L14,88L8,88L5.6,88" stroke-width="1.1"/><path d="M148.4,88L142.4,90.5L142.4,85.5Z" fill="currentColor" stroke="none"/><path d="M35.6,88L29.6,90.5L29.6,85.5Z" fill="currentColor" stroke="none"/><path d="M92,84.6L98,84.6L104,84.6L110,84.5L116,84.5L122,84.4L128,84.1L133.9,83.4L139.8,82L145.4,80L150.9,77.6L156.3,74.9L161.6,72.1L166.9,69.2L172,66.2L177.2,63L178.2,62.4" stroke-width="1.1"/><path d="M92,84.6L86,84.6L80,84.6L74,84.5L68,84.5L62,84.4L56,84.1L50.1,83.4L44.2,82L38.6,80L33.1,77.6L27.7,74.9L22.4,72.1L17.1,69.2L12,66.2L6.8,63L5.8,62.4" stroke-width="1.1"/><path d="M92,91.4L98,91.4L104,91.4L110,91.5L116,91.5L122,91.6L128,91.9L133.9,92.6L139.8,94L145.4,96L150.9,98.4L156.3,101.1L161.6,103.9L166.9,106.8L172,109.8L177.2,113L178.2,113.6" stroke-width="1.1"/><path d="M92,91.4L86,91.4L80,91.4L74,91.5L68,91.5L62,91.6L56,91.9L50.1,92.6L44.2,94L38.6,96L33.1,98.4L27.7,101.1L22.4,103.9L17.1,106.8L12,109.8L6.8,113L5.8,113.6" stroke-width="1.1"/><path d="M92,81L98,81L104,81L110,80.9L116,80.8L122,80.5L128,80L133.8,78.6L138.7,75.3L142.6,70.6L145.8,65.6L148.8,60.4L151.4,55L153.8,49.5L156,43.9L157.9,38.2L159.6,32.5L161,26.7L162.2,20.8L163,14.8L163.6,8.9L163.7,7.7" stroke-width="1.1"/><path d="M92,81L86,81L80,81L74,80.9L68,80.8L62,80.5L56,80L50.2,78.6L45.3,75.3L41.4,70.6L38.2,65.6L35.2,60.4L32.6,55L30.2,49.5L28,43.9L26.1,38.2L24.4,32.5L23,26.7L21.8,20.8L21,14.8L20.4,8.9L20.3,7.7" stroke-width="1.1"/><path d="M148.2,61.4L147.5,67.9L143.1,65.5Z" fill="currentColor" stroke="none"/><path d="M35.8,61.4L30.8,57.3L35.2,55Z" fill="currentColor" stroke="none"/><path d="M92,95L98,95L104,95L110,95.1L116,95.2L122,95.5L128,96L133.8,97.4L138.7,100.7L142.6,105.4L145.8,110.4L148.8,115.6L151.4,121L153.8,126.5L156,132.1L157.9,137.8L159.6,143.5L161,149.3L162.2,155.2L163,161.2L163.6,167.1L163.7,168.3" stroke-width="1.1"/><path d="M92,95L86,95L80,95L74,95.1L68,95.2L62,95.5L56,96L50.2,97.4L45.3,100.7L41.4,105.4L38.2,110.4L35.2,115.6L32.6,121L30.2,126.5L28,132.1L26.1,137.8L24.4,143.5L23,149.3L21.8,155.2L21,161.2L20.4,167.1L20.3,168.3" stroke-width="1.1"/><path d="M148.2,114.6L143.1,110.5L147.5,108.1Z" fill="currentColor" stroke="none"/><path d="M35.8,114.6L35.2,121L30.8,118.7Z" fill="currentColor" stroke="none"/><path d="M92,77.8L98,77.8L104,77.7L110,77.6L116,77.5L122,77.2L127.9,76.5L133.5,74.7L134.1,68.8L133.6,62.8L132.7,56.9L131.4,51L129.7,45.3L127.5,39.7L124.7,34.4L121.3,29.4L117.4,24.9L112.9,20.9L107.8,17.7L102.3,15.4L96.5,14L91.7,13.7" stroke-width="1.1"/><path d="M92,77.8L86,77.8L80,77.7L74,77.6L68,77.5L62,77.2L56.1,76.5L50.5,74.7L49.9,68.8L50.4,62.8L51.3,56.9L52.6,51L54.3,45.3L56.5,39.7L59.3,34.4L62.7,29.4L66.6,24.9L71.1,20.9L76.2,17.7L81.7,15.4L87.5,14L92.3,13.7" stroke-width="1.1"/><path d="M92,98.2L98,98.2L104,98.3L110,98.4L116,98.5L122,98.8L127.9,99.5L133.5,101.3L134.1,107.2L133.6,113.2L132.7,119.1L131.4,125L129.7,130.7L127.5,136.3L124.7,141.6L121.3,146.6L117.4,151.1L112.9,155.1L107.8,158.3L102.3,160.6L96.5,162L91.7,162.3" stroke-width="1.1"/><path d="M92,98.2L86,98.2L80,98.3L74,98.4L68,98.5L62,98.8L56.1,99.5L50.5,101.3L49.9,107.2L50.4,113.2L51.3,119.1L52.6,125L54.3,130.7L56.5,136.3L59.3,141.6L62.7,146.6L66.6,151.1L71.1,155.1L76.2,158.3L81.7,160.6L87.5,162L92.3,162.3" stroke-width="1.1"/><path d="M92,75.4L97.9,75.3L103.8,75.1L109.7,74.9L115.6,75L121.4,75L126.8,74.8L127,70.2L123.3,65.5L119.5,60.9L115.3,56.6L110.6,52.9L105.4,49.9L99.8,47.8L93.9,46.8L91.5,46.7" stroke-width="1.1"/><path d="M92,75.4L86.1,75.3L80.2,75.1L74.3,74.9L68.4,75L62.6,75L57.2,74.8L57,70.2L60.7,65.5L64.5,60.9L68.7,56.6L73.4,52.9L78.6,49.9L84.2,47.8L90.1,46.8L92.5,46.7" stroke-width="1.1"/><path d="M92,100.6L97.9,100.7L103.8,100.9L109.7,101.1L115.6,101L121.4,101L126.8,101.2L127,105.8L123.3,110.5L119.5,115.1L115.3,119.4L110.6,123.1L105.4,126.1L99.8,128.2L93.9,129.2L91.5,129.3" stroke-width="1.1"/><path d="M92,100.6L86.1,100.7L80.2,100.9L74.3,101.1L68.4,101L62.6,101L57.2,101.2L57,105.8L60.7,110.5L64.5,115.1L68.7,119.4L73.4,123.1L78.6,126.1L84.2,128.2L90.1,129.2L92.5,129.3" stroke-width="1.1"/><path class="u" d="M52,74H132V102H52Z" stroke-width="2.4"/><path d="M272,88L278,88L284,88L290,88L296,88L302,88L308,88L314,88L320,88L326,88L332,88L338,88L344,88L350,88L356,88L358.4,88" stroke-width="1.1"/><path d="M272,88L266,88L260,88L254,88L248,88L242,88L236,88L230,88L224,88L218,88L212,88L206,88L200,88L194,88L188,88L185.6,88" stroke-width="1.1"/><path d="M328.4,88L322.4,90.5L322.4,85.5Z" fill="currentColor" stroke="none"/><path d="M215.6,88L209.6,90.5L209.6,85.5Z" fill="currentColor" stroke="none"/><path d="M272,84.6L278,84.6L284,84.6L290,84.5L296,84.5L302,84.4L308,84.1L313.9,83.4L319.8,82L325.4,80L330.9,77.6L336.3,74.9L341.6,72.1L346.9,69.2L352,66.2L357.2,63L358.2,62.4" stroke-width="1.1"/><path d="M272,84.6L266,84.6L260,84.6L254,84.5L248,84.5L242,84.4L236,84.1L230.1,83.4L224.2,82L218.6,80L213.1,77.6L207.7,74.9L202.4,72.1L197.1,69.2L192,66.2L186.8,63L185.8,62.4" stroke-width="1.1"/><path d="M272,91.4L278,91.4L284,91.4L290,91.5L296,91.5L302,91.6L308,91.9L313.9,92.6L319.8,94L325.4,96L330.9,98.4L336.3,101.1L341.6,103.9L346.9,106.8L352,109.8L357.2,113L358.2,113.6" stroke-width="1.1"/><path d="M272,91.4L266,91.4L260,91.4L254,91.5L248,91.5L242,91.6L236,91.9L230.1,92.6L224.2,94L218.6,96L213.1,98.4L207.7,101.1L202.4,103.9L197.1,106.8L192,109.8L186.8,113L185.8,113.6" stroke-width="1.1"/><path d="M272,81L278,81L284,81L290,80.9L296,80.8L302,80.5L308,80L313.8,78.6L318.7,75.3L322.6,70.6L325.8,65.6L328.8,60.4L331.4,55L333.8,49.5L336,43.9L337.9,38.2L339.6,32.5L341,26.7L342.2,20.8L343,14.8L343.6,8.9L343.7,7.7" stroke-width="1.1"/><path d="M272,81L266,81L260,81L254,80.9L248,80.8L242,80.5L236,80L230.2,78.6L225.3,75.3L221.4,70.6L218.2,65.6L215.2,60.4L212.6,55L210.2,49.5L208,43.9L206.1,38.2L204.4,32.5L203,26.7L201.8,20.8L201,14.8L200.4,8.9L200.3,7.7" stroke-width="1.1"/><path d="M328.2,61.4L327.5,67.9L323.1,65.5Z" fill="currentColor" stroke="none"/><path d="M215.8,61.4L210.8,57.3L215.2,55Z" fill="currentColor" stroke="none"/><path d="M272,95L278,95L284,95L290,95.1L296,95.2L302,95.5L308,96L313.8,97.4L318.7,100.7L322.6,105.4L325.8,110.4L328.8,115.6L331.4,121L333.8,126.5L336,132.1L337.9,137.8L339.6,143.5L341,149.3L342.2,155.2L343,161.2L343.6,167.1L343.7,168.3" stroke-width="1.1"/><path d="M272,95L266,95L260,95L254,95.1L248,95.2L242,95.5L236,96L230.2,97.4L225.3,100.7L221.4,105.4L218.2,110.4L215.2,115.6L212.6,121L210.2,126.5L208,132.1L206.1,137.8L204.4,143.5L203,149.3L201.8,155.2L201,161.2L200.4,167.1L200.3,168.3" stroke-width="1.1"/><path d="M328.2,114.6L323.1,110.5L327.5,108.1Z" fill="currentColor" stroke="none"/><path d="M215.8,114.6L215.2,121L210.8,118.7Z" fill="currentColor" stroke="none"/><path d="M272,77.8L278,77.8L284,77.7L290,77.6L296,77.5L302,77.2L307.9,76.5L313.5,74.7L314.1,68.8L313.6,62.8L312.7,56.9L311.4,51L309.7,45.3L307.5,39.7L304.7,34.4L301.3,29.4L297.4,24.9L292.9,20.9L287.8,17.7L282.3,15.4L276.5,14L271.7,13.7" stroke-width="1.1"/><path d="M272,77.8L266,77.8L260,77.7L254,77.6L248,77.5L242,77.2L236.1,76.5L230.5,74.7L229.9,68.8L230.4,62.8L231.3,56.9L232.6,51L234.3,45.3L236.5,39.7L239.3,34.4L242.7,29.4L246.6,24.9L251.1,20.9L256.2,17.7L261.7,15.4L267.5,14L272.3,13.7" stroke-width="1.1"/><path d="M272,98.2L278,98.2L284,98.3L290,98.4L296,98.5L302,98.8L307.9,99.5L313.5,101.3L314.1,107.2L313.6,113.2L312.7,119.1L311.4,125L309.7,130.7L307.5,136.3L304.7,141.6L301.3,146.6L297.4,151.1L292.9,155.1L287.8,158.3L282.3,160.6L276.5,162L271.7,162.3" stroke-width="1.1"/><path d="M272,98.2L266,98.2L260,98.3L254,98.4L248,98.5L242,98.8L236.1,99.5L230.5,101.3L229.9,107.2L230.4,113.2L231.3,119.1L232.6,125L234.3,130.7L236.5,136.3L239.3,141.6L242.7,146.6L246.6,151.1L251.1,155.1L256.2,158.3L261.7,160.6L267.5,162L272.3,162.3" stroke-width="1.1"/><path d="M272,75.4L277.9,75.3L283.8,75.1L289.7,74.9L295.6,75L301.4,75L306.8,74.8L307,70.2L303.3,65.5L299.5,60.9L295.3,56.6L290.6,52.9L285.4,49.9L279.8,47.8L273.9,46.8L271.5,46.7" stroke-width="1.1"/><path d="M272,75.4L266.1,75.3L260.2,75.1L254.3,74.9L248.4,75L242.6,75L237.2,74.8L237,70.2L240.7,65.5L244.5,60.9L248.7,56.6L253.4,52.9L258.6,49.9L264.2,47.8L270.1,46.8L272.5,46.7" stroke-width="1.1"/><path d="M272,100.6L277.9,100.7L283.8,100.9L289.7,101.1L295.6,101L301.4,101L306.8,101.2L307,105.8L303.3,110.5L299.5,115.1L295.3,119.4L290.6,123.1L285.4,126.1L279.8,128.2L273.9,129.2L271.5,129.3" stroke-width="1.1"/><path d="M272,100.6L266.1,100.7L260.2,100.9L254.3,101.1L248.4,101L242.6,101L237.2,101.2L237,105.8L240.7,110.5L244.5,115.1L248.7,119.4L253.4,123.1L258.6,126.1L264.2,128.2L270.1,129.2L272.5,129.3" stroke-width="1.1"/><circle class="u" cx="232" cy="74" r="3.6" stroke-width="1.5"/><circle class="uf" fill="currentColor" cx="232" cy="74" r="1.2" stroke="none"/><circle class="u" cx="232" cy="102" r="3.6" stroke-width="1.5"/><path class="u" d="M230,100l4,4m0,-4l-4,4" stroke-width="1.1"/><circle class="u" cx="242" cy="74" r="3.6" stroke-width="1.5"/><circle class="uf" fill="currentColor" cx="242" cy="74" r="1.2" stroke="none"/><circle class="u" cx="242" cy="102" r="3.6" stroke-width="1.5"/><path class="u" d="M240,100l4,4m0,-4l-4,4" stroke-width="1.1"/><circle class="u" cx="252" cy="74" r="3.6" stroke-width="1.5"/><circle class="uf" fill="currentColor" cx="252" cy="74" r="1.2" stroke="none"/><circle class="u" cx="252" cy="102" r="3.6" stroke-width="1.5"/><path class="u" d="M250,100l4,4m0,-4l-4,4" stroke-width="1.1"/><circle class="u" cx="262" cy="74" r="3.6" stroke-width="1.5"/><circle class="uf" fill="currentColor" cx="262" cy="74" r="1.2" stroke="none"/><circle class="u" cx="262" cy="102" r="3.6" stroke-width="1.5"/><path class="u" d="M260,100l4,4m0,-4l-4,4" stroke-width="1.1"/><circle class="u" cx="272" cy="74" r="3.6" stroke-width="1.5"/><circle class="uf" fill="currentColor" cx="272" cy="74" r="1.2" stroke="none"/><circle class="u" cx="272" cy="102" r="3.6" stroke-width="1.5"/><path class="u" d="M270,100l4,4m0,-4l-4,4" stroke-width="1.1"/><circle class="u" cx="282" cy="74" r="3.6" stroke-width="1.5"/><circle class="uf" fill="currentColor" cx="282" cy="74" r="1.2" stroke="none"/><circle class="u" cx="282" cy="102" r="3.6" stroke-width="1.5"/><path class="u" d="M280,100l4,4m0,-4l-4,4" stroke-width="1.1"/><circle class="u" cx="292" cy="74" r="3.6" stroke-width="1.5"/><circle class="uf" fill="currentColor" cx="292" cy="74" r="1.2" stroke="none"/><circle class="u" cx="292" cy="102" r="3.6" stroke-width="1.5"/><path class="u" d="M290,100l4,4m0,-4l-4,4" stroke-width="1.1"/><circle class="u" cx="302" cy="74" r="3.6" stroke-width="1.5"/><circle class="uf" fill="currentColor" cx="302" cy="74" r="1.2" stroke="none"/><circle class="u" cx="302" cy="102" r="3.6" stroke-width="1.5"/><path class="u" d="M300,100l4,4m0,-4l-4,4" stroke-width="1.1"/><circle class="u" cx="312" cy="74" r="3.6" stroke-width="1.5"/><circle class="uf" fill="currentColor" cx="312" cy="74" r="1.2" stroke="none"/><circle class="u" cx="312" cy="102" r="3.6" stroke-width="1.5"/><path class="u" d="M310,100l4,4m0,-4l-4,4" stroke-width="1.1"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="30" y="188" font-weight="bold">S</text><text x="154" y="188" font-weight="bold">N</text><text x="210" y="188" font-weight="bold">S</text><text x="334" y="188" font-weight="bold">N</text><text x="92" y="188">bar magnet</text><text x="272" y="188">solenoid</text></g></svg>
caption: Computed lines. Outside, the two pictures are the same; inside, both fields run from S to N.
part: 92, 88 | Inside the magnet | The field runs from S to N.
part: 92, 23 | Outside the magnet | The field runs from N back to S.
part: 272, 74 | Turns of the solenoid | Each turn is a small magnet; the turns add up.
part: 272, 23 | Outside the solenoid | The same lines as for the magnet.
```

The reason lies in the atoms. A solenoid is a stack of current loops, each a small magnet. A bar magnet is built of countless atomic current loops, lined up the same way (Ampère's idea). So a bar magnet has a [[magnetic dipole moment|magnetic-dipole-moment]] $\vec m$, pointing from S to N, equal to that of the solenoid that would make the same field: $m=NIA$.

**Cut a magnet and you cut a solenoid.** Each piece is still a stack of loops, so each piece has its own N and S. Only the moment is shared out.

```ng-fill
id: cut-magnet
title: Cutting a magnet of moment m into two equal parts
cols: Cut | Moment of each part | Poles
row: Across the length | [[m/2: half as many loops]] | [[each part has N and S]]
row: Along the length | [[m/2: loops of half the area]] | [[each part has N and S]]
```

**In one breath:** A bar magnet and a solenoid give the same field because both are lined-up current loops; $m=NIA$ points S to N, and cutting a magnet gives smaller complete magnets.

## A magnet in a uniform field

*NCERT 5.2.3 · Figure 5.3(b) · Exercise Q5.1, Q5.2, Q5.4–Q5.6*

Place a magnet in a uniform field. The forces on its two ends are equal and opposite, so there is **no net force**. But they form a [[couple]], and this [[torque]] turns $\vec m$ towards $\vec B$, as a compass needle swings into line.

:::formula Torque and energy of a magnetic dipole
$\vec\tau=\vec m\times\vec B$, $\tau=mB\sin\theta$;   $U=-\vec m\cdot\vec B=-mB\cos\theta$

[[Stable equilibrium|stable-equilibrium]] at $\theta=0^\circ$ ($U=-mB$); unstable at $\theta=180^\circ$ ($U=+mB$)
:::

Unit of magnetic moment: A m², the same as J T⁻¹.

```ng-figure
id: ch05-energy
title: Energy of a magnet as it turns
svg:
<svg viewBox="0 0 348 240" role="img" aria-label="Potential energy of a magnet against its angle with the field" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M50,170L50,21" stroke-width="1.2"/><path d="M50,16L52.5,22L47.5,22Z" fill="currentColor" stroke="none"/><path d="M50,92L325,92" stroke-width="1.2"/><path d="M330,92L324,94.5L324,89.5Z" fill="currentColor" stroke="none"/><path class="u" d="M50,150L57.2,149.8L64.5,149.1L71.8,148L79,146.5L86.2,144.6L93.5,142.2L100.8,139.5L108,136.4L115.2,133L122.5,129.3L129.8,125.3L137,121L144.2,116.5L151.5,111.8L158.8,107L166,102.1L173.2,97.1L180.5,92L187.8,86.9L195,81.9L202.2,77L209.5,72.2L216.8,67.5L224,63L231.2,58.7L238.5,54.7L245.8,51L253,47.6L260.2,44.5L267.5,41.8L274.8,39.4L282,37.5L289.2,36L296.5,34.9L303.8,34.2L311,34" stroke-width="2.4"/><path d="M180.5,92V97M311,92V97M311,34V92" stroke-width="1" stroke-dasharray="3 3"/><path class="u" d="M39,196L67,196" stroke-width="2.4"/><path d="M73,196L66,199L66,193Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M180.5,213L180.5,185" stroke-width="2.4"/><path d="M180.5,179L183.5,186L177.5,186Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M328,196L300,196" stroke-width="2.4"/><path d="M294,196L301,193L301,199Z" class="uf" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M100,196L134,196" stroke-width="2"/><path d="M140,196L133,199L133,193Z" fill="#E0B400" stroke="none"/><circle cx="50" cy="150" r="3.6" fill="#E0B400" stroke="none"/><circle cx="311" cy="34" r="3.6" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="42" y="24" text-anchor="end" font-style="italic">U</text><text x="42" y="154" text-anchor="end" font-size="12">−mB</text><text x="42" y="38" text-anchor="end" font-size="12">+mB</text><text x="42" y="96" text-anchor="end" font-size="12">0</text><text x="336" y="108" font-style="italic">θ</text><text x="180.5" y="110" font-size="12">90°</text><text x="311" y="110" font-size="12">180°</text><text x="120" y="188" font-weight="bold">B</text><text x="56" y="232" font-size="12">stable</text><text x="180" y="232" font-size="12">U = 0</text><text x="306" y="232" font-size="12">unstable</text></g></svg>
caption: Below the curve: the magnet at each angle, with the field in gold. Lowest energy: along the field.
part: 92, 141 | Lowest energy, −mB | Along the field: stable. The torque is zero.
part: 203, 79 | Zero of energy | Chosen at 90°. The torque is greatest here, mB.
part: 288, 37 | Highest energy, +mB | Against the field: unstable. The torque is zero again.
```

The torque is zero at both ends of this curve. What differs is the next small push: at 0° the magnet swings back, at 180° it turns right over. The zero of energy is *chosen* at 90°; only differences in $U$ matter.

:::skeleton Turning a magnet: work and torque
**Given:** $m=0.80$ A m², $B=0.15$ T, magnet along the field<br>**To find:** work to turn it to 90° and to 180°, and the torque there

$$W=mB(\cos\theta_1-\cos\theta_2)$$

To 90°: $W=0.80\times0.15\times(1-0)=$ **0.12 J**

To 180°: $W=0.12\times(1+1)=$ **0.24 J**

Torque at 90°: $mB=$ **0.12 N m**. At 180°: **zero**, though the energy is greatest there.
:::

```ng-numerical
id: magnet-torque
title: Torque on a bar magnet
question: A bar magnet of moment {{m}} A m² lies at {{th}}° to a uniform field of {{B}} T. Find the torque on it.
var: m | 1 | 10 | 1
var: th | 30 | 90 | 30
var: B | 0.1 | 0.5 | 0.1
answer: m*B*sin(th*pi/180)
unit: N m
step: $\tau=mB\sin\theta={{m}}\times{{B}}\times\sin{{th}}^\circ$
step: $\tau=$ **{{m*B*sin(th*pi/180)}} N m**
```

**In one breath:** A uniform field gives a magnet a torque $\vec m\times\vec B$ but no net force; its energy $-mB\cos\theta$ is lowest along the field, so that is where it rests.

## When the field is not uniform

*NCERT 5.2.3 · Example 5.1(b), (d)*

A compass needle in the Earth's field only turns. An iron nail near a magnet jumps. What is different? The nail sits in a field that is **stronger at one end than at the other**.

```ng-figure
id: ch05-nail
title: Why a nail is attracted
svg:
<svg viewBox="0 0 320 150" role="img" aria-label="An iron nail near the north pole of a magnet: the near end is pulled harder than the far end is pushed" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M14,58H104V92H14Z" stroke-width="2.4"/><path class="u" d="M59,58V92" stroke-width="1.2"/><path opacity="0.55" d="M104,61.2L112,57.9L120,54.1L128,49.9L136,45.3L144,40.3L152,34.9L160,29L168,22.7L176,16L184,8.9" stroke-width="1"/><path opacity="0.55" d="M104,65.8L112,63.6L120,61.1L128,58.3L136,55.2L144,51.9L152,48.3L160,44.3L168,40.1L176,35.7L184,30.9L192,25.9L200,20.6L208,15L216,9.1" stroke-width="1"/><path opacity="0.55" d="M104,75L112,75L120,75L128,75L136,75L144,75L152,75L160,75L168,75L176,75L184,75L192,75L200,75L208,75L216,75L224,75L232,75L240,75L248,75L256,75L264,75L272,75L280,75L288,75L296,75L304,75L312,75" stroke-width="1"/><path opacity="0.55" d="M104,84.2L112,86.4L120,88.9L128,91.7L136,94.8L144,98.1L152,101.7L160,105.7L168,109.9L176,114.3L184,119.1L192,124.1L200,129.4L208,135L216,140.9" stroke-width="1"/><path opacity="0.55" d="M104,88.8L112,92.1L120,95.9L128,100.1L136,104.7L144,109.7L152,115.1L160,121L168,127.3L176,134L184,141.1" stroke-width="1"/><path d="M168,70H262V80H168Z" stroke-width="2"/><path d="M262,64V86" stroke-width="3"/><path stroke="#E0B400" d="M166,75L132,75" stroke-width="3"/><path d="M124,75L133,71L133,79Z" fill="#E0B400" stroke="none"/><path stroke="#E0B400" d="M265,75L278,75" stroke-width="2.2"/><path d="M284,75L277,78L277,72Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="36" y="80" font-weight="bold">S</text><text x="82" y="80" font-weight="bold">N</text><text x="180" y="64" font-weight="bold">S</text><text x="248" y="64" font-weight="bold">N</text></g></svg>
caption: The nail becomes a magnet with its S end nearer. That end is in the stronger field, so the pull (long arrow) beats the push (short arrow).
part: 140, 75 | Strong pull | The near end is in the stronger field.
part: 276, 75 | Weak push | The far end is in the weaker field.
part: 214, 75 | Iron nail | Magnetised by the magnet; its near end is a south pole.
```

First the magnet turns the nail itself into a magnet: the end near the N pole becomes a south pole. That end is pulled in; the far end is pushed away. The near end is in the stronger field, so the pull wins. The nail feels a torque *and* a net force. This **induced** magnetism always has unlike poles facing, so unmagnetised iron is always attracted.

**Which bar is the magnet?** Two bars look alike, and you may use nothing else.

- If any two ends **repel**, both are magnets. Attraction proves nothing, because plain iron is attracted too.
- If they only ever attract, touch the end of bar A to the **middle** of bar B. A magnet is weakest at its middle. No pull there means B is the magnet; a full pull means A is.

```ng-explain
id: explain-repel
prompt: One end of an iron bar is attracted by the N pole of a magnet. A student says: "So that end is a south pole." In two or three lines, say why this does not follow, and what test would prove that the bar is a magnet.
lines: 3
answer: The bar may be plain iron: the magnet induces a south pole in the near end, so it is attracted in any case. Only repulsion proves it. If one end of the bar is repelled by a pole of the magnet, the bar is a magnet itself.
```

**In one breath:** A non-uniform field also pulls: the nail becomes a magnet with the unlike pole nearer, so attraction wins. Only repulsion proves that both bars are magnets.

## The field of a short magnet

*NCERT 5.2.4 · Table 5.1 · Exercise Q5.7*

Far from a short magnet, its field has the form of an [[electric dipole|electric-dipole]]'s. Replace $p$ by $m$ and $\frac{1}{4\pi\varepsilon_0}$ by $\frac{\mu_0}{4\pi}$, and every result of Ch 1 is ready to use.

:::formula Field of a short bar magnet (for comparison)
Axial point: $B=\dfrac{\mu_0}{4\pi}\dfrac{2m}{r^3}$ (along $\vec m$)

Equatorial point: $B=\dfrac{\mu_0}{4\pi}\dfrac{m}{r^3}$ (opposite to $\vec m$)
:::

```ng-figure
id: ch05-axis-equator
title: Axis and equator of a short magnet
svg:
<svg viewBox="14 8 330 196" role="img" aria-label="Field of a short magnet at equal distances on its axis and on its equator" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,150H119M181,150H330M150,20V140" stroke-width="1" stroke-dasharray="4 4"/><path class="u" d="M120,141H180V159H120Z" stroke-width="2.2"/><path class="u" d="M134,174L162,174" stroke-width="2.4"/><path d="M168,174L161,177L161,171Z" class="uf" fill="currentColor" stroke="none"/><circle cx="250" cy="150" r="3.4" fill="currentColor" stroke="none"/><circle cx="150" cy="50" r="3.4" fill="currentColor" stroke="none"/><circle cx="50" cy="150" r="3.4" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M250,150L306,150" stroke-width="3"/><path d="M314,150L305,154L305,146Z" fill="#E0B400" stroke="none"/><path stroke="#E0B400" d="M150,50L126,50" stroke-width="3"/><path d="M118,50L127,46L127,54Z" fill="#E0B400" stroke="none"/><path stroke="#E0B400" d="M50,150L106,150" stroke-width="3"/><path d="M114,150L105,154L105,146Z" fill="#E0B400" stroke="none"/><path d="M160,56L246,140" stroke-width="0"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="130" y="154.5" font-weight="bold">S</text><text x="170" y="154.5" font-weight="bold">N</text><text x="176" y="179" text-anchor="start" font-weight="bold">m</text><text x="250" y="138">A</text><text x="163" y="43">E</text><text x="290" y="128">2B</text><text x="132" y="30">B</text><text x="161" y="104" text-anchor="start" font-style="italic">r</text><text x="208" y="143" font-style="italic">r</text><text x="38" y="140" font-size="12">axis</text><text x="180" y="54" text-anchor="start" font-size="12">equator</text></g></svg>
caption: Same distance r, different field: 2B along m on the axis, B opposite to m on the equator.
part: 282, 150 | Field on the axis | Along m, twice as large.
part: 132, 50 | Field on the equator | Opposite to m, half as large.
part: 82, 150 | The other side of the axis | Still along m.
```

:::skeleton Field on the axis and on the equator
**Given:** $m=0.50$ A m², $r=20$ cm $=0.20$ m<br>**To find:** $B$ at both points

$$B_\text{axis}=\frac{10^{-7}\times2\times0.50}{(0.20)^3}$$

$B_\text{axis}=$ **1.25 × 10⁻⁵ T**, along $\vec m$

$B_\text{equator}$ is half of this: **6.25 × 10⁻⁶ T**, opposite to $\vec m$
:::

```ng-fill
id: electric-vs-magnetic-dipole
title: Electric dipole vs magnetic dipole
cols: Feature | Electric dipole | Magnetic dipole (bar magnet)
row: Moment | $\vec p$, from $-q$ to $+q$ | [[$\vec m$, from S to N]]
row: Constant | $\frac{1}{4\pi\varepsilon_0}$ | [[$\frac{\mu_0}{4\pi}$]]
row: Torque in a uniform field | $\vec p\times\vec E$ | [[$\vec m\times\vec B$]]
row: Potential energy | [[$-\vec p\cdot\vec E$]] | $-\vec m\cdot\vec B$
row: Field lines | start and end on charges | [[closed loops]]
```

**In one breath:** A short magnet's field falls as $1/r^3$; on the axis it is along $\vec m$ and twice as large as at the same distance on the equator, where it is opposite to $\vec m$.

## Two needles side by side

*NCERT 5.2.4 · Example 5.2 · Figure 5.4*

Now join the last two sections. Needle P is fixed. A second needle Q is placed at the same distance on its axis or its equator. P makes the field $\vec B_P$; Q has energy $-\vec m_Q\cdot\vec B_P$ in it.

```ng-figure
id: ch05-two-needles
title: Four places for a second needle
svg:
<svg viewBox="0 0 340 232" role="img" aria-label="A fixed needle P and four places for a second needle, with the energy of each" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="170" cy="120" r="92" stroke-width="1" stroke-dasharray="3 4"/><path d="M146,120L186,120" stroke-width="3"/><path d="M194,120L185,124L185,116Z" fill="currentColor" stroke="none"/><path class="u" d="M242,120L274,120" stroke-width="3"/><path d="M282,120L273,124L273,116Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M98,120L66,120" stroke-width="3"/><path d="M58,120L67,116L67,124Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M190,28L158,28" stroke-width="3"/><path d="M150,28L159,24L159,32Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M150,212L182,212" stroke-width="3"/><path d="M190,212L181,216L181,208Z" class="uf" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="170" y="142">P</text><text x="244" y="106">1</text><text x="296" y="152">−2 units</text><text x="96" y="106">2</text><text x="44" y="152">+2 units</text><text x="170" y="50">3</text><text x="234" y="30" text-anchor="start">−1 unit</text><text x="170" y="198">4</text><text x="234" y="220" text-anchor="start">+1 unit</text></g></svg>
caption: P is fixed. The energy of the second needle is in units of μ₀m²/4πr³.
part: 306, 120 | Place 1 | On the axis, along the field of P: stable, lowest energy.
part: 36, 120 | Place 2 | On the axis, against the field of P: unstable, highest energy.
part: 204, 28 | Place 3 | On the equator the field of P points left, so this needle is along it: stable.
part: 136, 212 | Place 4 | On the equator, against the field of P: unstable.
```

The method has two steps. **First** find the direction of $\vec B_P$ at Q: along $\vec m_P$ on the axis, opposite on the equator. **Then** compare Q with that field: along it is stable, against it is unstable, across it is not in equilibrium at all.

```ng-fill
id: needle-places
title: Say it before you tap
cols: Needle Q | Field of P there | So Q is
row: On the axis, along P | along P | [[stable, lowest energy]]
row: On the axis, opposite to P | along P | [[unstable]]
row: On the equator, along P | [[opposite to P]] | [[unstable]]
row: On the equator, opposite to P | [[opposite to P]] | [[stable]]
row: On the axis, at right angles to P | along P | [[not in equilibrium]]
```

So needles like to lie **head to tail in a line**, which has the lowest energy of all. That is how the atoms of a chain of magnets, or a row of toy magnets, hold together.

**In one breath:** Find the field of the first needle, then see how the second lies in it: along is stable, against is unstable, across is no equilibrium; head to tail has the lowest energy.

## Gauss's law for magnetism

*NCERT 5.3 · Figures 5.2, 5.5 · Example 5.4(b) · Points to Ponder 2, 3*

[[Electric field|electric-field]] lines start on positive charges and end on negative ones. Magnetic field lines never start or end. So as many lines come into *any* closed surface as go out, and the net [[magnetic flux|magnetic-flux]] is zero.

:::formula Gauss's law for magnetism
$\displaystyle\oint\vec B\cdot d\vec S=0$ (as many field lines leave a closed surface as enter it)
:::

```ng-figure
id: ch05-flux
title: A surface round a charge and round a magnet
svg:
<svg viewBox="0 0 350 206" role="img" aria-label="Closed surface round a positive charge, and closed surface round a bar magnet" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="84" cy="92" rx="46" ry="46" class="u" stroke-dasharray="5 4" stroke-width="1.6"/><circle cx="84" cy="92" r="5" fill="currentColor" stroke="none"/><path d="M107.1,101.6L148.7,118.8" stroke="#E0B400" stroke-width="1.6"/><path d="M148.7,118.8L139.9,119.1L142.7,112.4Z" stroke="none" fill="#E0B400"/><path d="M93.6,115.1L110.8,156.7" stroke="#E0B400" stroke-width="1.6"/><path d="M110.8,156.7L104.4,150.7L111.1,147.9Z" stroke="none" fill="#E0B400"/><path d="M74.4,115.1L57.2,156.7" stroke="#E0B400" stroke-width="1.6"/><path d="M57.2,156.7L56.9,147.9L63.6,150.7Z" stroke="none" fill="#E0B400"/><path d="M60.9,101.6L19.3,118.8" stroke="#E0B400" stroke-width="1.6"/><path d="M19.3,118.8L25.3,112.4L28.1,119.1Z" stroke="none" fill="#E0B400"/><path d="M60.9,82.4L19.3,65.2" stroke="#E0B400" stroke-width="1.6"/><path d="M19.3,65.2L28.1,64.9L25.3,71.6Z" stroke="none" fill="#E0B400"/><path d="M74.4,68.9L57.2,27.3" stroke="#E0B400" stroke-width="1.6"/><path d="M57.2,27.3L63.6,33.3L56.9,36.1Z" stroke="none" fill="#E0B400"/><path d="M93.6,68.9L110.8,27.3" stroke="#E0B400" stroke-width="1.6"/><path d="M110.8,27.3L111.1,36.1L104.4,33.3Z" stroke="none" fill="#E0B400"/><path d="M107.1,82.4L148.7,65.2" stroke="#E0B400" stroke-width="1.6"/><path d="M148.7,65.2L142.7,71.6L139.9,64.9Z" stroke="none" fill="#E0B400"/><path d="M236,82H288V102H236Z" stroke-width="1.8"/><path d="M262,82L262,102"/><ellipse cx="262" cy="92" rx="46" ry="33" class="u" stroke-dasharray="5 4" stroke-width="1.6"/><path d="M288,96C332,102 314,140 262,140C210,140 192,102 236,96" stroke="#E0B400" stroke-width="1.5"/><path d="M257,140L266,135.9L266,144.1Z" stroke="none" fill="#E0B400"/><path d="M288,96C354,102 336,168 262,168C188,168 170,102 236,96" stroke="#E0B400" stroke-width="1.5"/><path d="M257,168L266,163.9L266,172.1Z" stroke="none" fill="#E0B400"/><path d="M288,88C332,82 314,44 262,44C210,44 192,82 236,88" stroke="#E0B400" stroke-width="1.5"/><path d="M257,44L266,40L266,48Z" stroke="none" fill="#E0B400"/><path d="M288,88C354,82 336,16 262,16C188,16 170,82 236,88" stroke="#E0B400" stroke-width="1.5"/><path d="M257,16L266,11.9L266,20Z" stroke="none" fill="#E0B400"/><g fill="currentColor" stroke="none"><text x="84" y="82" text-anchor="middle">+q</text><text x="248" y="97" text-anchor="middle" font-weight="bold">S</text><text x="276" y="97" text-anchor="middle" font-weight="bold">N</text><text x="84" y="190" text-anchor="middle">net flux = q/ε₀</text><text x="262" y="190" text-anchor="middle">net flux = 0</text></g></svg>
caption: Every line that leaves the surface round the magnet comes back in through it. The lines from a charge do not come back.
part: 48, 123 | Surface round a charge | Lines only go out: the flux is q/ε₀.
part: 262, 124 | Surface round a magnet | Each line that goes out comes in again: net flux zero.
```

In electrostatics the same sum is $q/\varepsilon_0$, because a surface can enclose a single charge. The zero here says there is nothing similar to enclose: a single pole, a **[[magnetic monopole|magnetic-monopole]]**, has never been found. The simplest magnet is a dipole, or a current loop. If monopoles existed, the right side would become $\mu_0q_m$, with $q_m$ the "magnetic charge" inside.

:::tip Zero flux is not zero field
The *net flux* through the surface is zero. The field $\vec B$ on the surface is not.
:::

```ng-video
id: watch-gauss-magnetism
title: Gauss's law for Magnetism | EMI | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=h7P9DZ4UE_c
channel: Khan Academy India - English
note: Then draw a bar magnet, put a closed dotted surface round its N pole and count the lines going out and coming in: write why the net flux is zero.
```

```ng-explain
id: explain-broken-magnet
prompt: A bar magnet is cut into three pieces. In three lines, say how many poles you get and why no piece can be a single north pole.
lines: 3
answer: Six poles: each piece is a complete magnet with its own N and S. Magnetism comes from aligned atomic current loops, and every loop has both faces, so field lines stay closed and no isolated pole (monopole) appears; the flux through any closed surface stays zero.
```

**In one breath:** The net magnetic flux through any closed surface is zero, because field lines close on themselves and single poles do not exist.

## Right or wrong field lines

*NCERT 5.3 · Figure 5.6 · Examples 5.1(c), 5.3*

A favourite question shows a drawing and asks whether it can be a magnetic field. Three tests settle nearly every one.

1. Do lines start or end anywhere? Then it is **not** magnetic.
2. Do two lines cross? Then it is **no** field at all.
3. Do straight lines stop suddenly at an edge? Real lines **bulge out** there (the [[fringing field|fringing-field]]).

```ng-figure
id: ch05-pictures
title: Which of these can be magnetic?
svg:
<svg viewBox="0 0 350 274" role="img" aria-label="Four pictures of field lines: radial from a wire, circles round a wire, two crossing lines, straight lines between two poles" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M175,8V268M6,138H344" stroke-width="0.8" stroke-dasharray="2 4"/><circle class="u uf" fill="currentColor" cx="88" cy="66" r="4"/><path d="M97.2,69.8L122.2,80.2" stroke-width="1.4"/><path d="M126.8,82.1L120.3,82.2L122.3,77.4Z" fill="currentColor" stroke="none"/><path d="M91.8,75.2L102.2,100.2" stroke-width="1.4"/><path d="M104.1,104.8L99.4,100.3L104.2,98.3Z" fill="currentColor" stroke="none"/><path d="M84.2,75.2L73.8,100.2" stroke-width="1.4"/><path d="M71.9,104.8L71.8,98.3L76.6,100.3Z" fill="currentColor" stroke="none"/><path d="M78.8,69.8L53.8,80.2" stroke-width="1.4"/><path d="M49.2,82.1L53.7,77.4L55.7,82.2Z" fill="currentColor" stroke="none"/><path d="M78.8,62.2L53.8,51.8" stroke-width="1.4"/><path d="M49.2,49.9L55.7,49.8L53.7,54.6Z" fill="currentColor" stroke="none"/><path d="M84.2,56.8L73.8,31.8" stroke-width="1.4"/><path d="M71.9,27.2L76.6,31.7L71.8,33.7Z" fill="currentColor" stroke="none"/><path d="M91.8,56.8L102.2,31.8" stroke-width="1.4"/><path d="M104.1,27.2L104.2,33.7L99.4,31.7Z" fill="currentColor" stroke="none"/><path d="M97.2,62.2L122.2,51.8" stroke-width="1.4"/><path d="M126.8,49.9L122.3,54.6L120.3,49.8Z" fill="currentColor" stroke="none"/><circle class="u" cx="262" cy="66" r="6" stroke-width="1.8"/><circle class="uf" fill="currentColor" cx="262" cy="66" r="1.8" stroke="none"/><circle cx="262" cy="66" r="18"/><path d="M280,63L282.6,69L277.4,69Z" fill="currentColor" stroke="none"/><circle cx="262" cy="66" r="31"/><path d="M293,63L295.6,69L290.4,69Z" fill="currentColor" stroke="none"/><circle cx="262" cy="66" r="46"/><path d="M308,63L310.6,69L305.4,69Z" fill="currentColor" stroke="none"/><path d="M24,238L32,237.5L40,236.3L48,234.5L56,232L64,228.9L72,225.1L80,220.6L88,215.4L96,209.6L104,203.1L112,196L120,188.2L128,179.7L136,170.5L144,160.7L152,150.2" stroke-width="1.5"/><path d="M152,150.2L150.1,157.6L145.4,154Z" fill="currentColor" stroke="none"/><path d="M24,172L32,172.7L40,173.8L48,175.5L56,177.7L64,180.4L72,183.6L80,187.3L88,191.6L96,196.3L104,201.6L112,207.4L120,213.7L128,220.5L136,227.8L144,235.6L152,243.9" stroke-width="1.5"/><path d="M152,243.9L145,241L149.3,236.8Z" fill="currentColor" stroke="none"/><path class="u" d="M190,170H226V236H190ZM298,170H334V236H298Z" stroke-width="2.2"/><path d="M228,176L291,176" stroke-width="1.4"/><path d="M296,176L290,178.6L290,173.4Z" fill="currentColor" stroke="none"/><path d="M228,189.5L291,189.5" stroke-width="1.4"/><path d="M296,189.5L290,192.1L290,186.9Z" fill="currentColor" stroke="none"/><path d="M228,203L291,203" stroke-width="1.4"/><path d="M296,203L290,205.6L290,200.4Z" fill="currentColor" stroke="none"/><path d="M228,216.5L291,216.5" stroke-width="1.4"/><path d="M296,216.5L290,219.1L290,213.9Z" fill="currentColor" stroke="none"/><path d="M228,230L291,230" stroke-width="1.4"/><path d="M296,230L290,232.6L290,227.4Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="16" y="22" text-anchor="start" font-weight="bold">(a)</text><text x="188" y="22" text-anchor="start" font-weight="bold">(b)</text><text x="16" y="158" text-anchor="start" font-weight="bold">(c)</text><text x="188" y="158" text-anchor="start" font-weight="bold">(d)</text><text x="208" y="208" font-weight="bold">N</text><text x="316" y="208" font-weight="bold">S</text><text x="88" y="128" font-size="12">wire, end on</text><text x="262" y="128" font-size="12">wire, end on</text></g></svg>
caption: Decide on paper first, then tap the points.
part: 118, 53 | Picture (a): wrong | Lines start at the wire. This is the electric field of a charged wire.
part: 293, 66 | Picture (b): right | Closed circles round a current.
part: 103, 206 | Picture (c): wrong | Lines cross: two directions at one point.
part: 262, 176 | Picture (d): wrong | The lines at the edge should bulge outwards.
```

One more rule for closed loops: a magnetic loop must go **round a current**. An electrostatic line can never close on itself.

Must every field have a north and a south pole? No. A long straight wire, or a ring-shaped coil (toroid), has circular lines with no poles at all. Only a source with a net magnetic moment has poles.

```ng-fill
id: judge-pictures
title: Can it be a magnetic field?
cols: Drawing | Verdict and reason
row: Lines spread from a point | [[No: lines cannot start anywhere]]
row: Circles inside a toroid | [[Yes: each loop goes round a current]]
row: Loop with no current inside | [[No: a loop must go round a current]]
row: Solenoid lines that never spread | [[No: they must curve round and close]]
```

**In one breath:** Magnetic lines never start, end or cross, they bulge at edges, and every closed loop goes round a current.

## Magnetisation, H and susceptibility

*NCERT 5.4 · Eqs 5.7–5.15*

Put a material in a field and its atomic moments respond. Now the material adds a field of its own. We need names for the two shares.

- **[[Magnetisation|magnetisation]]** $\vec M$: the net magnetic moment **per unit volume**, $M=m_\text{net}/V$ (unit A m⁻¹). This is the material's share.
- **[[Magnetic intensity|magnetic-intensity]]** $\vec H$: the share of the outside currents, $H=B_0/\mu_0$ (unit A m⁻¹). Inside a long solenoid, $H=nI$, whatever the core.
- Together: $\vec B=\mu_0(\vec H+\vec M)$.

For most materials $\vec M$ is proportional to $\vec H$. The constant is the **[[magnetic susceptibility|magnetic-susceptibility]]** $\chi$, a pure number: how readily does this material become magnetised?

:::formula Magnetic susceptibility and permeability
$\vec M=\chi\vec H$;   $\vec B=\mu_0(1+\chi)\vec H=\mu\vec H$

[[Relative permeability|relative-permeability]] $\mu_r=\dfrac{\mu}{\mu_0}=1+\chi$; $\mu$ is the [[permeability]] of the material
:::

$\mu_r$ does for magnetism what the dielectric constant $K$ does for electricity. Of $\chi$, $\mu_r$ and $\mu$, only one is independent.

```ng-derive
id: derive-mur
title: Show that the relative permeability is 1 + χ
prompt: Define magnetisation, magnetic intensity and susceptibility. Starting from B = μ₀(H + M), show that $\mu_r=1+\chi$.
time: 4
check: $M$ = net magnetic moment per unit volume; $H=B_0/\mu_0$, the part due to the outside current | 1
check: $M=\chi H$, so $B=\mu_0(H+\chi H)=\mu_0(1+\chi)H$ | 1
check: Compare with $B=\mu H=\mu_0\mu_rH$: $\mu_r=1+\chi$ | 1
```

```ng-video
id: watch-susceptibility
title: Magnetic susceptibility & permeability | Magnetism & matter | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=_9RcHLSmmjo
channel: Khan Academy India - English
note: Then write $M=\chi H$ and $\mu_r=1+\chi$ and state the sign of $\chi$ for each of the three kinds of material.
```

```ng-numerical
id: permeability-from-chi
title: Relative permeability from susceptibility
question: A material has susceptibility $\chi={{chi}}$. Find its relative permeability and the field inside it when $H={{H}}$ A/m. ($\mu_0=4\pi\times10^{-7}$ T m/A)
var: chi | 100 | 1000 | 100
var: H | 100 | 1000 | 100
let: mur = 1 + chi
answer: mur*4*pi*1e-7*H
unit: T
step: $\mu_r=1+\chi=1+{{chi}}={{mur}}$
step: $B=\mu_0\mu_rH=4\pi\times10^{-7}\times{{mur}}\times{{H}}=$ **{{mur*4*pi*1e-7*H}} T**
```

**In one breath:** $H$ is the current's share, $M$ (moment per volume) is the material's; $B=\mu_0(H+M)$, $M=\chi H$ and so $\mu_r=1+\chi$.

## A core inside a solenoid

*NCERT 5.4 · Example 5.5*

Slide an iron rod into a solenoid. The current has not changed, so $H=nI$ has not changed. But $B$ can grow a thousand times.

```ng-figure
id: ch05-core
title: H from the current, M from the iron
svg:
<svg viewBox="5 14 330 156" role="img" aria-label="A solenoid with an iron core: a small H from the current and a large M from the core" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="uf" fill="currentColor" d="M40,62H300V108H40Z" opacity="0.16" stroke="none"/><path class="u" d="M40,62H300V108H40Z" stroke-width="1.8"/><circle cx="50" cy="50" r="6"/><circle cx="50" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="50" cy="120" r="6"/><path d="M46.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="68.5" cy="50" r="6"/><circle cx="68.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="68.5" cy="120" r="6"/><path d="M65,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="87" cy="50" r="6"/><circle cx="87" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="87" cy="120" r="6"/><path d="M83.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="105.5" cy="50" r="6"/><circle cx="105.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="105.5" cy="120" r="6"/><path d="M102,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="124" cy="50" r="6"/><circle cx="124" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="124" cy="120" r="6"/><path d="M120.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="142.5" cy="50" r="6"/><circle cx="142.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="142.5" cy="120" r="6"/><path d="M139,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="161" cy="50" r="6"/><circle cx="161" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="161" cy="120" r="6"/><path d="M157.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="179.5" cy="50" r="6"/><circle cx="179.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="179.5" cy="120" r="6"/><path d="M176,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="198" cy="50" r="6"/><circle cx="198" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="198" cy="120" r="6"/><path d="M194.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="216.5" cy="50" r="6"/><circle cx="216.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="216.5" cy="120" r="6"/><path d="M213,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="235" cy="50" r="6"/><circle cx="235" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="235" cy="120" r="6"/><path d="M231.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="253.5" cy="50" r="6"/><circle cx="253.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="253.5" cy="120" r="6"/><path d="M250,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="272" cy="50" r="6"/><circle cx="272" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="272" cy="120" r="6"/><path d="M268.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="290.5" cy="50" r="6"/><circle cx="290.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="290.5" cy="120" r="6"/><path d="M287,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><path d="M56,74L78,74" stroke-width="2.2"/><path d="M84,74L77,77L77,71Z" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M56,96L274,96" stroke-width="3"/><path d="M282,96L273,100L273,92Z" fill="#E0B400" stroke="none"/><path d="M170,34V60" stroke-width="0.9" stroke-dasharray="2 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="92" y="79" text-anchor="start" font-size="12">H: from the current</text><text x="170" y="148" font-size="12">n turns per metre, current I</text><text x="170" y="30" font-size="12">iron core</text><text x="290" y="86" text-anchor="end" font-weight="bold">M</text></g></svg>
caption: The arrows are not to scale: in iron, M is hundreds or thousands of times H.
part: 48, 74 | Magnetic intensity H | nI, set by the winding and the current only.
part: 230, 96 | Magnetisation M | χH, the share of the iron.
part: 142, 50 | Winding | Current out of the page above, into the page below.
```

:::skeleton Solenoid with an iron core
**Given:** $n=500$ m⁻¹, $I=2.0$ A, $\mu_r=1000$<br>**To find:** $H$, $B$, $M$ and the magnetising current $I_M$

$H=nI=500\times2.0=$ **1000 A m⁻¹**

$B=\mu_r\mu_0H=1000\times4\pi\times10^{-7}\times1000=$ **1.26 T**

$M=(\mu_r-1)H=999\times1000=$ **1.0 × 10⁶ A m⁻¹**

$I_M=\dfrac Mn=\dfrac{999\times1000}{500}=$ **2.0 × 10³ A**
:::

The **magnetising current** $I_M$ is the *extra* current that an empty solenoid would need to reach the same $B$. Two thousand amperes would melt the wire; the iron supplies the field instead. That is why every [[electromagnet]], motor and transformer has an iron core.

<aside class="side-note"><b>Side note:</b> In part (d) of the book's Example 5.5 the printed formula has μ<sub>r</sub> where μ<sub>0</sub> belongs. Use B = μ<sub>0</sub>n(I + I<sub>M</sub>), and the book's answer comes out. In Exercise 5.4, "Exercise 5.5" should read 5.3.</aside>

```ng-fill
id: core-share
title: The core goes in, the current stays the same
cols: Quantity | What happens to it
row: $H$ | [[no change: it is $nI$]]
row: $B$ | [[becomes $\mu_r$ times larger]]
row: $M$ | [[from zero to $\chi H$]]
row: A copper core instead | [[$B$ falls by a tiny amount: $\chi$ is negative]]
```

**In one breath:** A core leaves $H=nI$ alone and multiplies $B$ by $\mu_r$; the magnetising current $I_M=M/n=\chi I$ is what an empty coil would need on top.

## Diamagnetism, paramagnetism and ferromagnetism

*NCERT 5.5 · Table 5.2 · Figure 5.7 · Points to Ponder 4, 6, 7*

Materials are sorted by the sign and size of $\chi$.

```ng-figure
id: ch05-materials
title: Dia, para and ferro samples in a field
svg:
<svg viewBox="0 0 400 168" role="img" aria-label="Field lines through diamagnetic, paramagnetic and ferromagnetic samples" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle class="u" cx="75" cy="80" r="26" stroke-width="1.6"/><path d="M20,40 Q75,22 130,40"/><path d="M130,40L126.3,41.6L126.3,38.4Z" fill="currentColor" stroke="none"/><path d="M20,60 Q75,42 130,60"/><path d="M130,60L126.3,61.6L126.3,58.4Z" fill="currentColor" stroke="none"/><path d="M20,80 Q75,80 130,80"/><path d="M20,100 Q75,118 130,100"/><path d="M130,100L126.3,101.6L126.3,98.4Z" fill="currentColor" stroke="none"/><path d="M20,120 Q75,138 130,120"/><path d="M130,120L126.3,121.6L126.3,118.4Z" fill="currentColor" stroke="none"/><circle class="u" cx="205" cy="80" r="26" stroke-width="1.6"/><path d="M150,40 Q205,54.0 260,40"/><path d="M260,40L256.3,41.6L256.3,38.4Z" fill="currentColor" stroke="none"/><path d="M150,60 Q205,67.0 260,60"/><path d="M260,60L256.3,61.6L256.3,58.4Z" fill="currentColor" stroke="none"/><path d="M150,80 Q205,80.0 260,80"/><path d="M260,80L256.3,81.6L256.3,78.4Z" fill="currentColor" stroke="none"/><path d="M150,100 Q205,93.0 260,100"/><path d="M260,100L256.3,101.6L256.3,98.4Z" fill="currentColor" stroke="none"/><path d="M150,120 Q205,106.0 260,120"/><path d="M260,120L256.3,121.6L256.3,118.4Z" fill="currentColor" stroke="none"/><circle class="u" cx="335" cy="80" r="26" stroke-width="1.6"/><path d="M280,40 Q335,70.0 390,40"/><path d="M390,40L386.3,41.6L386.3,38.4Z" fill="currentColor" stroke="none"/><path d="M280,60 Q335,75.0 390,60"/><path d="M390,60L386.3,61.6L386.3,58.4Z" fill="currentColor" stroke="none"/><path d="M280,80 Q335,80.0 390,80"/><path d="M390,80L386.3,81.6L386.3,78.4Z" fill="currentColor" stroke="none"/><path d="M280,100 Q335,85.0 390,100"/><path d="M390,100L386.3,101.6L386.3,98.4Z" fill="currentColor" stroke="none"/><path d="M280,120 Q335,90.0 390,120"/><path d="M390,120L386.3,121.6L386.3,118.4Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="75" y="160" font-size="12.5">diamagnetic</text><text x="205" y="160" font-size="12.5">paramagnetic</text><text x="335" y="160" font-size="12.5">ferromagnetic</text></g></svg>
caption: A diamagnetic sample pushes field lines out; a paramagnetic sample draws them in slightly; a ferromagnetic sample concentrates them strongly.
part: 75, 80 | Diamagnetic sample | Pushes field lines out; χ small and negative.
part: 205, 80 | Paramagnetic sample | Draws lines in slightly; χ small and positive.
part: 335, 80 | Ferromagnetic sample | Concentrates lines strongly; χ very large.
```

```ng-draw
id: draw-dia-para
title: Draw field lines through dia- and paramagnetic samples
svg: ref: notes#ch05-materials
time: 3
```

```ng-fill
id: dia-para-ferro
title: Dia, para and ferromagnetic materials
cols: Material | $\chi$ and $\mu_r$ | In a field
row: Dia | [[small −; $\mu_r$ just < 1]] | [[to weaker field; lines pushed out; heat: no effect]]
row: Para | small +; $\mu_r$ just > 1 | [[weakly pulled in; lines drawn in a little; $\chi\propto1/T$]]
row: Ferro | [[huge +; $\mu_r\gg1$]] | strongly pulled in; lines crowd in; para above $T_c$
```

A tiny difference in $\chi$ gives opposite behaviour: about $-10^{-5}$ for a typical diamagnet, $+10^{-5}$ for a typical paramagnet. In numbers: diamagnetic $-1\le\chi<0$ and $0\le\mu_r<1$; paramagnetic $\chi$ just above 0 and $\mu_r$ just above 1; ferromagnetic $\chi\gg1$ and $\mu_r\gg1$.

```ng-figure
id: ch05-rods
title: How a rod settles between two poles
svg:
<svg viewBox="0 0 352 140" role="img" aria-label="A diamagnetic rod settles across the field between two poles, a paramagnetic rod along it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M8,40H38V104H8ZM132,40H162V104H132Z" stroke-width="2.2"/><path opacity="0.5" d="M40,48L130,48" stroke-width="1"/><path opacity="0.5" d="M40,60L130,60" stroke-width="1"/><path opacity="0.5" d="M40,84L130,84" stroke-width="1"/><path opacity="0.5" d="M40,96L130,96" stroke-width="1"/><path d="M79,38H91V106H79Z" fill="#E0B400" fill-opacity="0.45" stroke-width="1.8"/><path d="M85,8V38" stroke-width="0.9"/><path class="u" d="M188,40H218V104H188ZM312,40H342V104H312Z" stroke-width="2.2"/><path opacity="0.5" d="M220,48L310,48" stroke-width="1"/><path opacity="0.5" d="M220,60L310,60" stroke-width="1"/><path opacity="0.5" d="M220,84L310,84" stroke-width="1"/><path opacity="0.5" d="M220,96L310,96" stroke-width="1"/><path d="M233,66H297V78H233Z" fill="#E0B400" fill-opacity="0.45" stroke-width="1.8"/><path d="M265,8V66" stroke-width="0.9"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="23" y="77" font-weight="bold">N</text><text x="147" y="77" font-weight="bold">S</text><text x="203" y="77" font-weight="bold">N</text><text x="327" y="77" font-weight="bold">S</text><text x="85" y="130">diamagnetic</text><text x="265" y="130">paramagnetic</text></g></svg>
caption: Each rod hangs by a thread between the poles.
part: 85, 90 | Diamagnetic rod | Its ends move out of the strong field: it lies across.
part: 236, 72 | Paramagnetic rod | It lines up along the field.
```

:::tip Which way does it move?
Dia: from strong field to weak. Para and ferro: from weak to strong. A diamagnetic liquid in one arm of a U-tube is pushed **down** between the poles; a paramagnetic one rises.
:::

```ng-mnemonic
id: dur-paas-fida
title: How dia, para and ferro behave in a field
trick: **"Dia dur bhaage, Para paas aaye, Ferro fida ho jaaye"**
meaning: **Dia**: runs away (repelled, $\chi<0$).
meaning: **Para**: comes a little closer (weakly attracted, small $\chi>0$).
meaning: **Ferro**: falls for it completely (strongly attracted, $\chi\gg1$).
prompt: How do dia-, para- and ferromagnetic materials behave in a non-uniform magnetic field?
```

An MRI scanner makes the difference vivid. Nothing of steel may enter the room, because a ferromagnetic object flies towards the strong field. A titanium bone plate is only weakly paramagnetic and hardly feels it.

```ng-video
id: watch-para-dia
title: Paramagnetism & Diamagnetism | Magnetism & matter | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=wK7Jr1g4_ws
channel: Khan Academy India - English
note: Then draw field lines through a diamagnetic and a paramagnetic rod placed in a uniform field.
```

**In one breath:** Dia: $\chi$ small and negative, lines pushed out, moves to the weaker field. Para: $\chi$ small and positive, lines drawn in a little. Ferro: $\chi$ huge, lines crowd in.

## Diamagnets: pushed out of the field

*NCERT 5.5.1 · Figure 5.7(a) · Points to Ponder 5, 6*

In a diamagnetic atom the moments of the electrons cancel: the atom has **no net moment**. Switch on a field. Electrons whose orbital moment is along the field slow down, and those with the opposite moment speed up. (This is an induced effect, [[Lenz's law|lenzs-law]] of Ch 6 at work.) They no longer cancel, and a small moment is left **opposite** to the field.

```ng-figure
id: ch05-atoms
title: What the atoms do
svg:
<svg viewBox="0 0 346 242" role="img" aria-label="Atoms of a diamagnet and of a paramagnet without and with a field" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12,30H162V104H12ZM184,30H334V104H184ZM12,140H162V214H12ZM184,140H334V214H184Z" stroke-width="1.2"/><circle cx="29" cy="44" r="9.5" stroke-width="1"/><circle cx="29" cy="67" r="9.5" stroke-width="1"/><circle cx="29" cy="90" r="9.5" stroke-width="1"/><circle cx="58" cy="44" r="9.5" stroke-width="1"/><circle cx="58" cy="67" r="9.5" stroke-width="1"/><circle cx="58" cy="90" r="9.5" stroke-width="1"/><circle cx="87" cy="44" r="9.5" stroke-width="1"/><circle cx="87" cy="67" r="9.5" stroke-width="1"/><circle cx="87" cy="90" r="9.5" stroke-width="1"/><circle cx="116" cy="44" r="9.5" stroke-width="1"/><circle cx="116" cy="67" r="9.5" stroke-width="1"/><circle cx="116" cy="90" r="9.5" stroke-width="1"/><circle cx="145" cy="44" r="9.5" stroke-width="1"/><circle cx="145" cy="67" r="9.5" stroke-width="1"/><circle cx="145" cy="90" r="9.5" stroke-width="1"/><circle cx="201" cy="44" r="9.5" stroke-width="1"/><path class="u" d="M206,44L198.5,44" stroke-width="1.6"/><path d="M195,44L199.5,41.8L199.5,46.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="201" cy="67" r="9.5" stroke-width="1"/><path class="u" d="M206,67L198.5,67" stroke-width="1.6"/><path d="M195,67L199.5,64.8L199.5,69.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="201" cy="90" r="9.5" stroke-width="1"/><path class="u" d="M206,90L198.5,90" stroke-width="1.6"/><path d="M195,90L199.5,87.8L199.5,92.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="230" cy="44" r="9.5" stroke-width="1"/><path class="u" d="M235,44L227.5,44" stroke-width="1.6"/><path d="M224,44L228.5,41.8L228.5,46.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="230" cy="67" r="9.5" stroke-width="1"/><path class="u" d="M235,67L227.5,67" stroke-width="1.6"/><path d="M224,67L228.5,64.8L228.5,69.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="230" cy="90" r="9.5" stroke-width="1"/><path class="u" d="M235,90L227.5,90" stroke-width="1.6"/><path d="M224,90L228.5,87.8L228.5,92.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="259" cy="44" r="9.5" stroke-width="1"/><path class="u" d="M264,44L256.5,44" stroke-width="1.6"/><path d="M253,44L257.5,41.8L257.5,46.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="259" cy="67" r="9.5" stroke-width="1"/><path class="u" d="M264,67L256.5,67" stroke-width="1.6"/><path d="M253,67L257.5,64.8L257.5,69.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="259" cy="90" r="9.5" stroke-width="1"/><path class="u" d="M264,90L256.5,90" stroke-width="1.6"/><path d="M253,90L257.5,87.8L257.5,92.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="288" cy="44" r="9.5" stroke-width="1"/><path class="u" d="M293,44L285.5,44" stroke-width="1.6"/><path d="M282,44L286.5,41.8L286.5,46.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="288" cy="67" r="9.5" stroke-width="1"/><path class="u" d="M293,67L285.5,67" stroke-width="1.6"/><path d="M282,67L286.5,64.8L286.5,69.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="288" cy="90" r="9.5" stroke-width="1"/><path class="u" d="M293,90L285.5,90" stroke-width="1.6"/><path d="M282,90L286.5,87.8L286.5,92.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="317" cy="44" r="9.5" stroke-width="1"/><path class="u" d="M322,44L314.5,44" stroke-width="1.6"/><path d="M311,44L315.5,41.8L315.5,46.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="317" cy="67" r="9.5" stroke-width="1"/><path class="u" d="M322,67L314.5,67" stroke-width="1.6"/><path d="M311,67L315.5,64.8L315.5,69.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="317" cy="90" r="9.5" stroke-width="1"/><path class="u" d="M322,90L314.5,90" stroke-width="1.6"/><path d="M311,90L315.5,87.8L315.5,92.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="29" cy="154" r="9.5" stroke-width="1"/><path class="u" d="M24.9,147.1L31,157.4" stroke-width="1.9"/><path d="M33.6,161.8L28.1,158L32.9,155.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="29" cy="177" r="9.5" stroke-width="1"/><path class="u" d="M28.1,169.1L29.5,181" stroke-width="1.9"/><path d="M30,185.9L26.6,180.3L32.1,179.7Z" class="uf" fill="currentColor" stroke="none"/><circle cx="29" cy="200" r="9.5" stroke-width="1"/><path class="u" d="M22.6,204.8L32.2,197.6" stroke-width="1.9"/><path d="M36.2,194.6L33.1,200.5L29.7,196Z" class="uf" fill="currentColor" stroke="none"/><circle cx="58" cy="154" r="9.5" stroke-width="1"/><path class="u" d="M54.1,161L60,150.5" stroke-width="1.9"/><path d="M62.4,146.2L61.9,152.8L57,150Z" class="uf" fill="currentColor" stroke="none"/><circle cx="58" cy="177" r="9.5" stroke-width="1"/><path class="u" d="M50.2,178.7L61.9,176.1" stroke-width="1.9"/><path d="M66.8,175L61.5,179.1L60.3,173.6Z" class="uf" fill="currentColor" stroke="none"/><circle cx="58" cy="200" r="9.5" stroke-width="1"/><path class="u" d="M51.5,195.4L61.3,202.3" stroke-width="1.9"/><path d="M65.3,205.2L58.8,204L62.1,199.5Z" class="uf" fill="currentColor" stroke="none"/><circle cx="87" cy="154" r="9.5" stroke-width="1"/><path class="u" d="M94.3,150.7L83.4,155.7" stroke-width="1.9"/><path d="M78.8,157.7L83.1,152.7L85.4,157.8Z" class="uf" fill="currentColor" stroke="none"/><circle cx="87" cy="177" r="9.5" stroke-width="1"/><path class="u" d="M95,176.9L83,177" stroke-width="1.9"/><path d="M78,177.1L84,174.2L84,179.8Z" class="uf" fill="currentColor" stroke="none"/><circle cx="87" cy="200" r="9.5" stroke-width="1"/><path class="u" d="M79.2,198.4L90.9,200.8" stroke-width="1.9"/><path d="M95.8,201.8L89.4,203.3L90.5,197.9Z" class="uf" fill="currentColor" stroke="none"/><circle cx="116" cy="154" r="9.5" stroke-width="1"/><path class="u" d="M123.3,157.2L112.3,152.4" stroke-width="1.9"/><path d="M107.7,150.4L114.4,150.2L112.1,155.4Z" class="uf" fill="currentColor" stroke="none"/><circle cx="116" cy="177" r="9.5" stroke-width="1"/><path class="u" d="M118.5,184.6L114.7,173.2" stroke-width="1.9"/><path d="M113.1,168.5L117.7,173.3L112.4,175Z" class="uf" fill="currentColor" stroke="none"/><circle cx="116" cy="200" r="9.5" stroke-width="1"/><path class="u" d="M121.3,194L113.4,203" stroke-width="1.9"/><path d="M110,206.7L111.9,200.4L116.1,204.1Z" class="uf" fill="currentColor" stroke="none"/><circle cx="145" cy="154" r="9.5" stroke-width="1"/><path class="u" d="M144.2,162L145.4,150" stroke-width="1.9"/><path d="M145.9,145L148.1,151.3L142.5,150.7Z" class="uf" fill="currentColor" stroke="none"/><circle cx="145" cy="177" r="9.5" stroke-width="1"/><path class="u" d="M147.4,169.4L143.8,180.8" stroke-width="1.9"/><path d="M142.3,185.6L141.4,179L146.8,180.7Z" class="uf" fill="currentColor" stroke="none"/><circle cx="145" cy="200" r="9.5" stroke-width="1"/><path class="u" d="M150.4,205.9L142.3,197.1" stroke-width="1.9"/><path d="M138.9,193.4L145,195.9L140.9,199.7Z" class="uf" fill="currentColor" stroke="none"/><circle cx="201" cy="154" r="9.5" stroke-width="1"/><path class="u" d="M193,154.4L205,153.8" stroke-width="1.9"/><path d="M210,153.6L204.1,156.7L203.9,151.1Z" class="uf" fill="currentColor" stroke="none"/><circle cx="201" cy="177" r="9.5" stroke-width="1"/><path class="u" d="M193.6,180L204.7,175.5" stroke-width="1.9"/><path d="M209.4,173.7L204.8,178.5L202.7,173.3Z" class="uf" fill="currentColor" stroke="none"/><circle cx="201" cy="200" r="9.5" stroke-width="1"/><path class="u" d="M193,199.5L205,200.3" stroke-width="1.9"/><path d="M210,200.6L203.8,203L204.2,197.4Z" class="uf" fill="currentColor" stroke="none"/><circle cx="230" cy="154" r="9.5" stroke-width="1"/><path class="u" d="M222,153.1L234,154.4" stroke-width="1.9"/><path d="M238.9,155L232.7,157.1L233.3,151.5Z" class="uf" fill="currentColor" stroke="none"/><circle cx="230" cy="177" r="9.5" stroke-width="1"/><path class="u" d="M224,182.3L233,174.3" stroke-width="1.9"/><path d="M236.7,171L234.1,177.1L230.4,172.9Z" class="uf" fill="currentColor" stroke="none"/><circle cx="230" cy="200" r="9.5" stroke-width="1"/><path class="u" d="M222.7,203.3L233.6,198.4" stroke-width="1.9"/><path d="M238.2,196.3L233.9,201.3L231.6,196.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="259" cy="154" r="9.5" stroke-width="1"/><path class="u" d="M251.4,156.6L262.8,152.7" stroke-width="1.9"/><path d="M267.5,151.1L262.7,155.7L260.9,150.4Z" class="uf" fill="currentColor" stroke="none"/><circle cx="259" cy="177" r="9.5" stroke-width="1"/><path class="u" d="M252.5,172.3L262.2,179.3" stroke-width="1.9"/><path d="M266.3,182.3L259.8,181L263.1,176.5Z" class="uf" fill="currentColor" stroke="none"/><circle cx="259" cy="200" r="9.5" stroke-width="1"/><path class="u" d="M251.6,196.9L262.7,201.6" stroke-width="1.9"/><path d="M267.3,203.5L260.7,203.7L262.9,198.6Z" class="uf" fill="currentColor" stroke="none"/><circle cx="288" cy="154" r="9.5" stroke-width="1"/><path class="u" d="M281,157.9L291.5,152" stroke-width="1.9"/><path d="M295.9,149.6L292,155L289.2,150.1Z" class="uf" fill="currentColor" stroke="none"/><circle cx="288" cy="177" r="9.5" stroke-width="1"/><path class="u" d="M280.8,173.6L291.6,178.7" stroke-width="1.9"/><path d="M296.1,180.9L289.5,180.8L291.9,175.8Z" class="uf" fill="currentColor" stroke="none"/><circle cx="288" cy="200" r="9.5" stroke-width="1"/><path class="u" d="M281.1,204.1L291.4,197.9" stroke-width="1.9"/><path d="M295.7,195.4L292,200.9L289.1,196.1Z" class="uf" fill="currentColor" stroke="none"/><circle cx="317" cy="154" r="9.5" stroke-width="1"/><path class="u" d="M309.1,152.6L320.9,154.7" stroke-width="1.9"/><path d="M325.9,155.6L319.5,157.3L320.4,151.8Z" class="uf" fill="currentColor" stroke="none"/><circle cx="317" cy="177" r="9.5" stroke-width="1"/><path class="u" d="M310.2,181.2L320.4,174.9" stroke-width="1.9"/><path d="M324.6,172.2L321,177.8L318.1,173Z" class="uf" fill="currentColor" stroke="none"/><circle cx="317" cy="200" r="9.5" stroke-width="1"/><path class="u" d="M311.1,205.4L319.9,197.3" stroke-width="1.9"/><path d="M323.6,193.9L321.1,200L317.3,195.9Z" class="uf" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M262,16L306,16" stroke-width="2.4"/><path d="M312,16L305,19L305,13Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="87" y="20">no field</text><text x="228" y="20">field</text><text x="250" y="20" font-weight="bold">B</text><text x="173" y="124" font-size="12.5">diamagnetic</text><text x="173" y="234" font-size="12.5">paramagnetic</text></g></svg>
caption: Circles are atoms, arrows their moments. The lining-up is drawn far stronger than it really is.
part: 87, 67 | Diamagnet, no field | Each atom has no net moment.
part: 259, 67 | Diamagnet in a field | A small moment is induced, against B.
part: 87, 177 | Paramagnet, no field | Permanent moments, pointing every way.
part: 259, 177 | Paramagnet in a field | The moments turn partly along B.
```

Heat does not matter here, because there are no ready-made moments to disturb. Examples: bismuth, copper, lead, silicon, water, nitrogen, sodium chloride.

:::tip Diamagnetism is universal
Every material has this response. In para- and ferromagnets the permanent moments simply swamp it.
:::

A **[[superconductor]]** is the extreme case. Cooled enough, it expels the field completely: $\chi=-1$, $\mu_r=0$. This is the **[[Meissner effect|meissner-effect]]**. The superconductor and a magnet repel each other strongly enough to float one above the other, an idea behind some [[magnetically levitated|magnetic-levitation]] trains.

<aside class="side-note"><b>Side note:</b> The body is mostly water, so it is diamagnetic too. In 1997 a team at Nijmegen floated a live frog inside a 16 T magnet. <i>Sheets</i> works out how strong the field must be.</aside>

```ng-explain
id: explain-diamagnetism
prompt: In two or three lines, explain why a superconductor is called a perfect diamagnet.
lines: 3
answer: Below its critical temperature a superconductor expels the magnetic field completely (Meissner effect). So $B=0$ inside, $M=-H$ and $\chi=-1$, the most negative value possible.
```

**In one breath:** Diamagnetic atoms have no moment of their own; the field induces a small one against itself, at any temperature. A superconductor is the perfect case, $\chi=-1$, $\mu_r=0$.

## Paramagnets: order against heat

*NCERT 5.5.2 · Figure 5.7(b) · Example 5.4(d)*

Here each atom, ion or molecule **has a permanent moment**. With no field, random thermal motion points them every way and the sum is zero. A field turns them partly into line. A sample can have a moment though its total charge is zero: what counts is current loops, not net charge.

It is a contest: **the field lines the moments up, heat mixes them again.** So $M$ grows when the field rises or the temperature falls. When every moment is in line, $M$ can grow no more: this is **[[saturation|magnetic-saturation]]**.

```ng-graph
id: saturation-graph
title: Field against heat, up to saturation
x: B (tesla) | 0 | 10
y: fraction in line | 0 | 1.1
curve: M / maximum M | (exp(1.343*x/T)-1)/(exp(1.343*x/T)+1)
slider: T | temperature (K) | 1 | 300 | 1 | 4
preset: Liquid helium, 4 K | T=4
preset: Liquid nitrogen, 77 K | T=77
preset: Warm room, 300 K | T=300
note: Drawn for atoms with one unpaired electron each. At 4 K a field of 10 T lines up nearly all of them; at 300 K only about 2%.
```

For ordinary fields and temperatures the result is **[[Curie's law|curies-law]]**:

:::formula Curie's law
$\chi=C\dfrac{\mu_0}{T}$, so $\chi\propto\dfrac1T$ ($T$ in kelvin; $C$ is the Curie constant)
:::

The present NCERT gives this only in words; older papers use the formula. Examples: aluminium, sodium, calcium, oxygen, copper chloride.

```ng-graph
id: curie-law
title: Curie's law: paramagnets weaken when heated
x: T (K) | 50 | 600
y: χ (×10⁻⁵) | 0 | 10
curve: χ = C/T | C/x
slider: C | constant (×10⁻⁵ K) | 100 | 1000 | 50 | 360
note: Halve the absolute temperature and the susceptibility doubles. At 300 K with this constant, $\chi=1.2\times10^{-5}$.
```

```ng-video
id: watch-oxygen
title: Paramagnetism of Oxygen
youtube: https://www.youtube.com/watch?v=Lt4P6ctf06Q
channel: Harvard Natural Sciences Lecture Demonstrations
note: Then write two lines: why does oxygen stay between the poles while nitrogen does not?
```

The blood changes sides as it works. [[Haemoglobin|haemoglobin]] with oxygen bound is diamagnetic; without oxygen it is paramagnetic. Functional MRI uses this difference to show which parts of the brain are busy.

<aside class="side-note"><b>Side note:</b> Some MRI scans use a contrast agent built round the gadolinium ion. It has seven unpaired electrons, and so a large permanent moment.</aside>

```ng-numerical
id: curie-cooling
title: Cooling a paramagnet
question: A paramagnetic salt has susceptibility {{c}} × 10⁻⁴ at 300 K. What is its susceptibility at {{T}} K? (Answer in units of 10⁻⁴.)
var: c | 1 | 6 | 1
var: T | 100 | 250 | 50
answer: c*300/T
unit: × 10⁻⁴
step: Curie's law: $\chi T$ stays the same, so $\chi_2=\chi_1\dfrac{T_1}{T_2}$
step: $\chi_2={{c}}\times\dfrac{300}{ {{T}} }=$ **{{c*300/T}} × 10⁻⁴** (colder, so larger)
```

**In one breath:** Paramagnetic atoms have permanent moments; the field lines them up, heat mixes them, so $\chi\propto1/T$, up to saturation when all are in line.

## Ferromagnets: domains

*NCERT 5.5.3 · Figure 5.8*

In iron the atoms also have permanent moments, but neighbours **lock each other into line** without any field. Whole regions, called **[[domains|magnetic-domain]]**, point one way. (Why they lock needs quantum mechanics.) An ordinary piece of iron is not a magnet only because its domains point in all directions.

```ng-steps
id: ferro-domains
title: How a ferromagnet gets magnetised
svg:
<svg viewBox="0 0 340 234" role="img" aria-label="Domains in iron: no field, weak field, strong field, and above the Curie temperature" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><path d="M12,26H152V104H12Z" stroke-width="1.8"/><path d="M84,26L76,104M12,66L152,63" class="u"/><path class="u" d="M32,46L52,46" stroke-width="3"/><path d="M60,46L51,50L51,42Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M118,33L118,49" stroke-width="3"/><path d="M118,57L114,48L122,48Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M46,98L46,82" stroke-width="3"/><path d="M46,74L50,83L42,83Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M130,84L110,84" stroke-width="3"/><path d="M102,84L111,80L111,88Z" class="uf" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none"><text x="12" y="20" text-anchor="start" font-size="12">1 no field</text></g></g><g data-step="2"><path d="M188,26H328V104H188Z" stroke-width="1.8"/><path d="M288,26L280,104M188,82L328,79" class="u"/><path class="u" d="M208,54L256,54" stroke-width="3"/><path d="M264,54L255,58L255,50Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M308,41L308,57" stroke-width="3"/><path d="M308,65L304,56L312,56Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M234,101L234,93" stroke-width="3"/><path d="M234,85L238,94L230,94Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M319,92L301,92" stroke-width="3"/><path d="M293,92L302,88L302,96Z" class="uf" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M282,17L308,17" stroke-width="2.2"/><path d="M314,17L307,20L307,14Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none"><text x="188" y="20" text-anchor="start" font-size="12">2 weak field</text></g></g><g data-step="3"><path d="M12,148H152V226H12Z" stroke-width="1.8"/><path class="u" d="M32,187L124,187" stroke-width="4"/><path d="M132,187L123,191L123,183Z" class="uf" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M102,139L144,139" stroke-width="2.6"/><path d="M150,139L143,142L143,136Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none"><text x="12" y="142" text-anchor="start" font-size="12">3 strong field</text></g></g><g data-step="4"><path d="M188,148H328V226H188Z" stroke-width="1.8"/><path d="M201,155.1L201.9,161" stroke-width="1.6"/><path d="M203,168.9L197.8,160.6L205.7,159.4Z" fill="currentColor" stroke="none"/><path d="M195.2,188.6L201,187.2" stroke-width="1.6"/><path d="M208.8,185.4L201,191.4L199.1,183.6Z" fill="currentColor" stroke="none"/><path d="M197.1,207L201.3,211.3" stroke-width="1.6"/><path d="M206.9,217L197.7,213.4L203.4,207.8Z" fill="currentColor" stroke="none"/><path d="M226.5,168.7L224.8,163" stroke-width="1.6"/><path d="M222.5,155.3L228.9,162.8L221.2,165Z" fill="currentColor" stroke="none"/><path d="M218.5,183.4L223.6,186.5" stroke-width="1.6"/><path d="M230.5,190.6L220.7,189.4L224.8,182.5Z" fill="currentColor" stroke="none"/><path d="M224.4,205L224.5,211" stroke-width="1.6"/><path d="M224.6,219L220.5,210.1L228.5,209.9Z" fill="currentColor" stroke="none"/><path d="M240,162L246,162" stroke-width="1.6"/><path d="M254,162L245,166L245,158Z" fill="currentColor" stroke="none"/><path d="M245.2,180.2L246.7,186" stroke-width="1.6"/><path d="M248.8,193.8L242.6,186.1L250.4,184.1Z" fill="currentColor" stroke="none"/><path d="M251.4,217.4L247.6,212.8" stroke-width="1.6"/><path d="M242.6,206.6L251.4,211L245.1,216.1Z" fill="currentColor" stroke="none"/><path d="M276.3,160.2L270.5,161.7" stroke-width="1.6"/><path d="M262.7,163.8L270.4,157.6L272.5,165.4Z" fill="currentColor" stroke="none"/><path d="M276.2,185L270.5,186.7" stroke-width="1.6"/><path d="M262.8,189L270.3,182.6L272.6,190.2Z" fill="currentColor" stroke="none"/><path d="M276.5,211.8L270.5,212" stroke-width="1.6"/><path d="M262.5,212.2L271.4,207.9L271.6,215.9Z" fill="currentColor" stroke="none"/><path d="M289.5,155.5L291.6,161.1" stroke-width="1.6"/><path d="M294.5,168.5L287.6,161.6L295,158.7Z" fill="currentColor" stroke="none"/><path d="M288.6,193.1L291.5,187.9" stroke-width="1.6"/><path d="M295.4,180.9L294.5,190.7L287.5,186.8Z" fill="currentColor" stroke="none"/><path d="M286.1,208.3L291.2,211.5" stroke-width="1.6"/><path d="M297.9,215.7L288.2,214.3L292.4,207.5Z" fill="currentColor" stroke="none"/><path d="M313.8,155L314.4,161" stroke-width="1.6"/><path d="M315.2,169L310.3,160.4L318.3,159.6Z" fill="currentColor" stroke="none"/><path d="M307.6,186.1L313.5,186.9" stroke-width="1.6"/><path d="M321.4,187.9L312,190.7L313,182.8Z" fill="currentColor" stroke="none"/><path d="M315.2,205L314.6,211" stroke-width="1.6"/><path d="M313.8,219L310.7,209.6L318.7,210.4Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none"><text x="188" y="142" text-anchor="start" font-size="12">4 above the Curie point</text></g></g><g fill="currentColor" stroke="none" text-anchor="middle"></g></svg>
step: **No field**: each domain is fully magnetised, but they point in different directions, so the total is about zero.
step: **Weak field** (gold): domains already along the field grow at the cost of the others.
step: **Strong field**: the other domains turn into line, until there is one giant domain. The magnetisation is very large.
step: **Above the Curie temperature**: the domains break up. Each atom points its own way, as in a paramagnet.
```

So the field has little to do: it need not turn atoms one by one, it only shifts domains that are ready. That is why $\mu_r$ passes 1000.

Heat fights the locking too. The magnetisation falls gradually, and above the **[[Curie temperature|curie-temperature]]** $T_c$ (about 770 °C for iron) the domains are gone: iron becomes a paramagnet.

```ng-mnemonic
id: ferro-examples
title: The four ferromagnets
trick: **"Fe-Co-Ni ki Gaadi"** → Fe, Co, Ni, Gd
meaning: Iron, cobalt, nickel and gadolinium are ferromagnetic.
prompt: Name four ferromagnetic elements.
```

<aside class="side-note"><b>Side note:</b> The book gives a typical domain as 1 mm across, with about 10¹¹ atoms. The two do not fit: a cube of iron 1 mm wide holds nearly 10²⁰ atoms, and 10¹¹ atoms fill a cube only 0.001 mm wide. Real domains come in many sizes. Quote the book's figures if a question asks for them.</aside>

```ng-explain
id: explain-iron-not-magnet
prompt: Every domain in an iron nail is fully magnetised, yet the nail does not attract another nail. In three lines, explain why, and say what stroking it with a magnet does.
lines: 3
answer: The domains point in different directions, so their moments cancel and the nail has no net moment. The field of the stroking magnet makes the domains along it grow and turns the others into line. The moments then add up and the nail becomes a magnet.
```

**In one breath:** In a ferromagnet neighbouring moments lock into domains; a field grows and turns the domains, giving a huge $\chi$, and above the Curie temperature the domains break up.

## Hard and soft magnets

*NCERT 5.5.3 · Summary 8*

Take the field away. Does the magnetism stay?

- **Hard** ferromagnets keep it. [[Alnico]] (iron, aluminium, nickel, cobalt, copper) and the natural [[lodestone]] are hard. They make **[[permanent magnets|permanent-magnet]]**: compass needles, loudspeakers.
- **Soft** ferromagnets lose it at once. [[Soft iron|soft-iron]] is the example. It suits an electromagnet, which must let go when the current stops.

```ng-fill
id: hard-soft
title: Hard or soft?
cols: Use | Choose, and why
row: Compass needle | [[hard: it must keep its magnetism]]
row: Crane that lifts scrap iron | [[soft: it must drop the load when the current stops]]
row: Loudspeaker magnet | [[hard: no current is needed to keep it]]
row: Transformer core | [[soft: it is magnetised to and fro 100 times a second]]
```

"Hard" and "soft" here have nothing to do with scratching or bending.

**In one breath:** Hard ferromagnets (alnico, lodestone) keep their magnetism and make permanent magnets; soft iron loses it with the field and makes electromagnets.
