# Ch 13 · Oscillations

A swing, a guitar string, an atom in a crystal: each has a place where it would rest, leaves it, and comes back again and again. Two questions explain them all: **how far from home, and how hard is it pulled back?**

:::tip You need from earlier
- **Hooke’s law F = −kx, spring energy ½kx²** (Chapter 5).
- **ω = 2π/T, speed ωr, acceleration ω²r towards the centre** (Chapter 3).
- **Torque τ = Iα, and I = mL² for a bob** (Chapter 6).
- **Radians: π rad = 180°** (Chapter 1).
:::

*Read alongside [NCERT Physics Part II, Chapter 13](https://ncert.nic.in/textbook/pdf/keph206.pdf). Gold is always the distance from home.*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 232" role="img" aria-label="Six puzzles: a small and a large swing of one spring, a pendulum at its turning point, half the way out, a whole and a half spring, a watch and a pendulum clock, a bouncing ball" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g transform="translate(6,6)"><rect x="0" y="0" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">which is quicker?</text><path d="M12,30L12,52" stroke-width="2"/><path d="M12,32L6,38" stroke-width="0.9"/><path d="M12,40L6,46" stroke-width="0.9"/><path d="M12,48L6,54" stroke-width="0.9"/><path d="M12,42L18,42L19,38L21,46L23,38L25,46L27,38L29,46L31,38L33,46L35,38L37,46L38,42L44,42" stroke-width="1.1"/><rect x="44" y="34" width="14" height="16" rx="0" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><rect x="44" y="34" width="14" height="16" rx="0" stroke-width="1.4"/><path d="M52,28L67,28" stroke-width="1.4" stroke="#E0B400"/><path d="M72,28L67,30.5L67,25.5Z" fill="#E0B400" stroke="none"/><path d="M12,58L12,82" stroke-width="2"/><path d="M12,60L6,66" stroke-width="0.9"/><path d="M12,68L6,74" stroke-width="0.9"/><path d="M12,76L6,82" stroke-width="0.9"/><path d="M12,71L18,71L20,67L24,75L28,67L32,75L36,67L40,75L44,67L48,75L52,67L56,75L58,71L64,71" stroke-width="1.1"/><rect x="64" y="63" width="14" height="16" rx="0" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><rect x="64" y="63" width="14" height="16" rx="0" stroke-width="1.4"/><path d="M52,58L87,58" stroke-width="1.4" stroke="#E0B400"/><path d="M92,58L87,60.5L87,55.5Z" fill="#E0B400" stroke="none"/></g><g transform="translate(118,6)"><rect x="0" y="0" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">pulled, or not?</text><path d="M34,20L70,20" stroke-width="2"/><path d="M37,20L42,14" stroke-width="0.9"/><path d="M45,20L50,14" stroke-width="0.9"/><path d="M53,20L58,14" stroke-width="0.9"/><path d="M61,20L66,14" stroke-width="0.9"/><path d="M52,20L24,70" stroke-width="1.4"/><circle cx="24" cy="70" r="6" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="24" cy="70" r="6" stroke-width="1.4"/><path d="M52,20L52,78" stroke-width="0.9" stroke-dasharray="3 3"/><text x="58" y="68" font-size="11" text-anchor="start" fill="currentColor" stroke="none">v = 0</text><text x="58" y="82" font-size="11" text-anchor="start" fill="currentColor" stroke="none">a = ?</text></g><g transform="translate(230,6)"><rect x="0" y="0" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">half the way?</text><path d="M14,54L92,54" stroke-width="1.4"/><path d="M14,48L14,60" stroke-width="1.4"/><path d="M92,48L92,60" stroke-width="1.4"/><path d="M53,48L53,60" stroke-width="1.4"/><path d="M14,42L87,42" stroke-width="1.4" stroke="#E0B400"/><path d="M92,42L87,44.5L87,39.5Z" fill="#E0B400" stroke="none"/><text x="53" y="36" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0.3 s</text><path d="M14,68L48,68" stroke-width="1.4"/><path d="M53,68L48,70.5L48,65.5Z" fill="currentColor" stroke="none"/><text x="58" y="73" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">? s</text></g><g transform="translate(6,120)"><rect x="0" y="0" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">half a spring?</text><path d="M18,18L44,18" stroke-width="2"/><path d="M21,18L26,12" stroke-width="0.9"/><path d="M29,18L34,12" stroke-width="0.9"/><path d="M37,18L42,12" stroke-width="0.9"/><path d="M31,18L31,24L36,25.1L26,27.2L36,29.3L26,31.4L36,33.6L26,35.7L36,37.8L26,39.9L36,42.1L26,44.2L36,46.3L26,48.4L36,50.6L26,52.7L36,54.8L26,56.9L31,58L31,64" stroke-width="1.1"/><rect x="24" y="64" width="14" height="12" rx="0" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><rect x="24" y="64" width="14" height="12" rx="0" stroke-width="1.4"/><path d="M62,18L88,18" stroke-width="2"/><path d="M65,18L70,12" stroke-width="0.9"/><path d="M73,18L78,12" stroke-width="0.9"/><path d="M81,18L86,12" stroke-width="0.9"/><path d="M75,18L75,24L80,24.8L70,26.2L80,27.8L70,29.2L80,30.8L70,32.2L80,33.8L70,35.2L75,36L75,42" stroke-width="1.1"/><rect x="68" y="42" width="14" height="12" rx="0" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><rect x="68" y="42" width="14" height="12" rx="0" stroke-width="1.4"/></g><g transform="translate(118,120)"><rect x="0" y="0" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">on the Moon?</text><circle cx="30" cy="52" r="17" stroke-width="1.4"/><circle cx="30" cy="52" r="14.5" stroke-width="0.7"/><path d="M30,52L30,42" stroke-width="1.6"/><path d="M30,52L37,56" stroke-width="1.6"/><rect x="60" y="28" width="30" height="54" rx="3" stroke-width="1.4"/><circle cx="75" cy="42" r="9" stroke-width="1.4"/><path d="M75,42L75,36" stroke-width="1.4"/><path d="M75,42L79,44" stroke-width="1.4"/><path d="M75,54L69,74" stroke-width="1.4"/><circle cx="69" cy="75" r="4" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><circle cx="69" cy="75" r="4" stroke-width="1.4"/></g><g transform="translate(230,120)"><rect x="0" y="0" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">simple harmonic?</text><path d="M12,82L94,82" stroke-width="1.8"/><path d="M17,82L12,87" stroke-width="0.8"/><path d="M26,82L21,87" stroke-width="0.8"/><path d="M35,82L30,87" stroke-width="0.8"/><path d="M44,82L39,87" stroke-width="0.8"/><path d="M53,82L48,87" stroke-width="0.8"/><path d="M62,82L57,87" stroke-width="0.8"/><path d="M71,82L66,87" stroke-width="0.8"/><path d="M80,82L75,87" stroke-width="0.8"/><path d="M89,82L84,87" stroke-width="0.8"/><path d="M12,82L14.2,67.9L16.3,56.4L18.5,47.5L20.7,41.1L22.8,37.3L25,36L27.2,37.3L29.3,41.1L31.5,47.5L33.7,56.4L35.8,67.9L38,82" stroke-width="1.5"/><path d="M38,82L40.2,67.9L42.3,56.4L44.5,47.5L46.7,41.1L48.8,37.3L51,36L53.2,37.3L55.3,41.1L57.5,47.5L59.7,56.4L61.8,67.9L64,82" stroke-width="1.5"/><path d="M64,82L66.2,67.9L68.3,56.4L70.5,47.5L72.7,41.1L74.8,37.3L77,36L79.2,37.3L81.3,41.1L83.5,47.5L85.7,56.4L87.8,67.9L90,82" stroke-width="1.5"/><circle cx="51" cy="32" r="5" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><circle cx="51" cy="32" r="5" stroke-width="1.4"/></g>
</svg>
<figcaption>Six puzzles. Guess first.</figcaption>
</figure>

1. Pull a spring out 2 cm, or 10 cm, and let go. Which swing takes longer?
2. At its turning point a pendulum stands still. Is its acceleration zero too?
3. A swing needs 0.3 s from the middle to its end. How long for the first half of that way?
4. Cut a spring in two and hang the same block on one half. Faster or slower?
5. A pendulum clock and a wristwatch with a spring go to the Moon. Which one still shows the right time?
6. A ball bounces for ever, always equally high. Is that simple harmonic?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The section “The six puzzles, answered” returns to all of them.
```

**In one breath:** How far from home, and how hard pulled back?

## Motion that repeats

<figure class="fig" id="repeat">
<svg viewBox="0 0 340 176" role="img" aria-label="Three graphs against time that repeat: a swing, a bouncing ball, the electrical trace of a heart; the period T is marked on each" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M12,48L300,48" stroke-width="1"/><path d="M12,32L12.6,31.2L13.2,30.3L13.8,29.5L14.3,28.7L14.9,27.9L15.5,27.1L16.1,26.3L16.7,25.5L17.2,24.7L17.8,24L18.4,23.3L19,22.6L19.6,21.9L20.2,21.3L20.8,20.7L21.3,20.1L21.9,19.6L22.5,19.1L23.1,18.6L23.7,18.1L24.2,17.7L24.8,17.4L25.4,17.1L26,16.8L26.6,16.5L27.2,16.3L27.8,16.2L28.3,16.1L28.9,16L29.5,16L30.1,16L30.7,16.1L31.2,16.2L31.8,16.3L32.4,16.5L33,16.8L33.6,17.1L34.2,17.4L34.8,17.7L35.3,18.1L35.9,18.6L36.5,19.1L37.1,19.6L37.7,20.1L38.2,20.7L38.8,21.3L39.4,21.9L40,22.6L40.6,23.3L41.2,24L41.8,24.7L42.3,25.5L42.9,26.3L43.5,27.1L44.1,27.9L44.7,28.7L45.2,29.5L45.8,30.3L46.4,31.2L47,32L47.6,32.8L48.2,33.7L48.8,34.5L49.3,35.3L49.9,36.1L50.5,36.9L51.1,37.7L51.7,38.5L52.2,39.3L52.8,40L53.4,40.7L54,41.4L54.6,42.1L55.2,42.7L55.8,43.3L56.3,43.9L56.9,44.4L57.5,44.9L58.1,45.4L58.7,45.9L59.2,46.3L59.8,46.6L60.4,46.9L61,47.2L61.6,47.5L62.2,47.7L62.8,47.8L63.3,47.9L63.9,48L64.5,48L65.1,48L65.7,47.9L66.2,47.8L66.8,47.7L67.4,47.5L68,47.2L68.6,46.9L69.2,46.6L69.8,46.3L70.3,45.9L70.9,45.4L71.5,44.9L72.1,44.4L72.7,43.9L73.2,43.3L73.8,42.7L74.4,42.1L75,41.4L75.6,40.7L76.2,40L76.8,39.3L77.3,38.5L77.9,37.7L78.5,36.9L79.1,36.1L79.7,35.3L80.2,34.5L80.8,33.7L81.4,32.8L82,32L82.6,31.2L83.2,30.3L83.8,29.5L84.3,28.7L84.9,27.9L85.5,27.1L86.1,26.3L86.7,25.5L87.2,24.7L87.8,24L88.4,23.3L89,22.6L89.6,21.9L90.2,21.3L90.8,20.7L91.3,20.1L91.9,19.6L92.5,19.1L93.1,18.6L93.7,18.1L94.2,17.7L94.8,17.4L95.4,17.1L96,16.8L96.6,16.5L97.2,16.3L97.8,16.2L98.3,16.1L98.9,16L99.5,16L100.1,16L100.7,16.1L101.2,16.2L101.8,16.3L102.4,16.5L103,16.8L103.6,17.1L104.2,17.4L104.8,17.7L105.3,18.1L105.9,18.6L106.5,19.1L107.1,19.6L107.7,20.1L108.2,20.7L108.8,21.3L109.4,21.9L110,22.6L110.6,23.3L111.2,24L111.8,24.7L112.3,25.5L112.9,26.3L113.5,27.1L114.1,27.9L114.7,28.7L115.2,29.5L115.8,30.3L116.4,31.2L117,32L117.6,32.8L118.2,33.7L118.8,34.5L119.3,35.3L119.9,36.1L120.5,36.9L121.1,37.7L121.7,38.5L122.2,39.3L122.8,40L123.4,40.7L124,41.4L124.6,42.1L125.2,42.7L125.8,43.3L126.3,43.9L126.9,44.4L127.5,44.9L128.1,45.4L128.7,45.9L129.2,46.3L129.8,46.6L130.4,46.9L131,47.2L131.6,47.5L132.2,47.7L132.8,47.8L133.3,47.9L133.9,48L134.5,48L135.1,48L135.7,47.9L136.2,47.8L136.8,47.7L137.4,47.5L138,47.2L138.6,46.9L139.2,46.6L139.8,46.3L140.3,45.9L140.9,45.4L141.5,44.9L142.1,44.4L142.7,43.9L143.2,43.3L143.8,42.7L144.4,42.1L145,41.4L145.6,40.7L146.2,40L146.8,39.3L147.3,38.5L147.9,37.7L148.5,36.9L149.1,36.1L149.7,35.3L150.2,34.5L150.8,33.7L151.4,32.8L152,32L152.6,31.2L153.2,30.3L153.8,29.5L154.3,28.7L154.9,27.9L155.5,27.1L156.1,26.3L156.7,25.5L157.2,24.7L157.8,24L158.4,23.3L159,22.6L159.6,21.9L160.2,21.3L160.8,20.7L161.3,20.1L161.9,19.6L162.5,19.1L163.1,18.6L163.7,18.1L164.2,17.7L164.8,17.4L165.4,17.1L166,16.8L166.6,16.5L167.2,16.3L167.8,16.2L168.3,16.1L168.9,16L169.5,16L170.1,16L170.7,16.1L171.2,16.2L171.8,16.3L172.4,16.5L173,16.8L173.6,17.1L174.2,17.4L174.8,17.7L175.3,18.1L175.9,18.6L176.5,19.1L177.1,19.6L177.7,20.1L178.2,20.7L178.8,21.3L179.4,21.9L180,22.6L180.6,23.3L181.2,24L181.8,24.7L182.3,25.5L182.9,26.3L183.5,27.1L184.1,27.9L184.7,28.7L185.2,29.5L185.8,30.3L186.4,31.2L187,32L187.6,32.8L188.2,33.7L188.8,34.5L189.3,35.3L189.9,36.1L190.5,36.9L191.1,37.7L191.7,38.5L192.2,39.3L192.8,40L193.4,40.7L194,41.4L194.6,42.1L195.2,42.7L195.8,43.3L196.3,43.9L196.9,44.4L197.5,44.9L198.1,45.4L198.7,45.9L199.2,46.3L199.8,46.6L200.4,46.9L201,47.2L201.6,47.5L202.2,47.7L202.8,47.8L203.3,47.9L203.9,48L204.5,48L205.1,48L205.7,47.9L206.2,47.8L206.8,47.7L207.4,47.5L208,47.2L208.6,46.9L209.2,46.6L209.8,46.3L210.3,45.9L210.9,45.4L211.5,44.9L212.1,44.4L212.7,43.9L213.2,43.3L213.8,42.7L214.4,42.1L215,41.4L215.6,40.7L216.2,40L216.8,39.3L217.3,38.5L217.9,37.7L218.5,36.9L219.1,36.1L219.7,35.3L220.2,34.5L220.8,33.7L221.4,32.8L222,32L222.6,31.2L223.2,30.3L223.8,29.5L224.3,28.7L224.9,27.9L225.5,27.1L226.1,26.3L226.7,25.5L227.2,24.7L227.8,24L228.4,23.3L229,22.6L229.6,21.9L230.2,21.3L230.8,20.7L231.3,20.1L231.9,19.6L232.5,19.1L233.1,18.6L233.7,18.1L234.2,17.7L234.8,17.4L235.4,17.1L236,16.8L236.6,16.5L237.2,16.3L237.8,16.2L238.3,16.1L238.9,16L239.5,16L240.1,16L240.7,16.1L241.2,16.2L241.8,16.3L242.4,16.5L243,16.8L243.6,17.1L244.2,17.4L244.8,17.7L245.3,18.1L245.9,18.6L246.5,19.1L247.1,19.6L247.7,20.1L248.2,20.7L248.8,21.3L249.4,21.9L250,22.6L250.6,23.3L251.2,24L251.8,24.7L252.3,25.5L252.9,26.3L253.5,27.1L254.1,27.9L254.7,28.7L255.2,29.5L255.8,30.3L256.4,31.2L257,32L257.6,32.8L258.2,33.7L258.8,34.5L259.3,35.3L259.9,36.1L260.5,36.9L261.1,37.7L261.7,38.5L262.2,39.3L262.8,40L263.4,40.7L264,41.4L264.6,42.1L265.2,42.7L265.8,43.3L266.3,43.9L266.9,44.4L267.5,44.9L268.1,45.4L268.7,45.9L269.2,46.3L269.8,46.6L270.4,46.9L271,47.2L271.6,47.5L272.2,47.7L272.8,47.8L273.3,47.9L273.9,48L274.5,48L275.1,48L275.7,47.9L276.2,47.8L276.8,47.7L277.4,47.5L278,47.2L278.6,46.9L279.2,46.6L279.8,46.3L280.3,45.9L280.9,45.4L281.5,44.9L282.1,44.4L282.7,43.9L283.2,43.3L283.8,42.7L284.4,42.1L285,41.4L285.6,40.7L286.2,40L286.8,39.3L287.3,38.5L287.9,37.7L288.5,36.9L289.1,36.1L289.7,35.3L290.2,34.5L290.8,33.7L291.4,32.8L292,32" stroke-width="1.9"/><text x="332" y="14" font-size="11" text-anchor="start" fill="currentColor" stroke="none"></text><path d="M99.5,14L99.5,55" stroke-width="0.9" stroke-dasharray="3 2"/><path d="M169.5,14L169.5,55" stroke-width="0.9" stroke-dasharray="3 2"/><path d="M127.5,54L104.5,54" stroke-width="1.2"/><path d="M99.5,54L104.5,51.5L104.5,56.5Z" fill="currentColor" stroke="none"/><path d="M141.5,54L164.5,54" stroke-width="1.2"/><path d="M169.5,54L164.5,56.5L164.5,51.5Z" fill="currentColor" stroke="none"/><text x="134.5" y="58" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><path d="M12,104L300,104" stroke-width="1"/><path d="M12,104L12.6,102.9L13.2,101.9L13.8,100.9L14.3,99.9L14.9,98.9L15.5,97.9L16.1,97L16.7,96L17.2,95.1L17.8,94.2L18.4,93.3L19,92.5L19.6,91.6L20.2,90.8L20.8,90L21.3,89.2L21.9,88.4L22.5,87.7L23.1,86.9L23.7,86.2L24.2,85.5L24.8,84.8L25.4,84.2L26,83.5L26.6,82.9L27.2,82.3L27.8,81.7L28.3,81.1L28.9,80.5L29.5,80L30.1,79.5L30.7,79L31.2,78.5L31.8,78L32.4,77.6L33,77.1L33.6,76.7L34.2,76.3L34.8,75.9L35.3,75.6L35.9,75.2L36.5,74.9L37.1,74.6L37.7,74.3L38.2,74L38.8,73.7L39.4,73.5L40,73.3L40.6,73.1L41.2,72.9L41.8,72.7L42.3,72.6L42.9,72.4L43.5,72.3L44.1,72.2L44.7,72.1L45.2,72.1L45.8,72L46.4,72L47,72L47.6,72L48.2,72L48.8,72.1L49.3,72.1L49.9,72.2L50.5,72.3L51.1,72.4L51.7,72.6L52.2,72.7L52.8,72.9L53.4,73.1L54,73.3L54.6,73.5L55.2,73.7L55.8,74L56.3,74.3L56.9,74.6L57.5,74.9L58.1,75.2L58.7,75.6L59.2,75.9L59.8,76.3L60.4,76.7L61,77.1L61.6,77.6L62.2,78L62.8,78.5L63.3,79L63.9,79.5L64.5,80L65.1,80.5L65.7,81.1L66.2,81.7L66.8,82.3L67.4,82.9L68,83.5L68.6,84.2L69.2,84.8L69.8,85.5L70.3,86.2L70.9,86.9L71.5,87.7L72.1,88.4L72.7,89.2L73.2,90L73.8,90.8L74.4,91.6L75,92.5L75.6,93.3L76.2,94.2L76.8,95.1L77.3,96L77.9,97L78.5,97.9L79.1,98.9L79.7,99.9L80.2,100.9L80.8,101.9L81.4,102.9L82,104L82.6,102.9L83.2,101.9L83.8,100.9L84.3,99.9L84.9,98.9L85.5,97.9L86.1,97L86.7,96L87.2,95.1L87.8,94.2L88.4,93.3L89,92.5L89.6,91.6L90.2,90.8L90.8,90L91.3,89.2L91.9,88.4L92.5,87.7L93.1,86.9L93.7,86.2L94.2,85.5L94.8,84.8L95.4,84.2L96,83.5L96.6,82.9L97.2,82.3L97.8,81.7L98.3,81.1L98.9,80.5L99.5,80L100.1,79.5L100.7,79L101.2,78.5L101.8,78L102.4,77.6L103,77.1L103.6,76.7L104.2,76.3L104.8,75.9L105.3,75.6L105.9,75.2L106.5,74.9L107.1,74.6L107.7,74.3L108.2,74L108.8,73.7L109.4,73.5L110,73.3L110.6,73.1L111.2,72.9L111.8,72.7L112.3,72.6L112.9,72.4L113.5,72.3L114.1,72.2L114.7,72.1L115.2,72.1L115.8,72L116.4,72L117,72L117.6,72L118.2,72L118.8,72.1L119.3,72.1L119.9,72.2L120.5,72.3L121.1,72.4L121.7,72.6L122.2,72.7L122.8,72.9L123.4,73.1L124,73.3L124.6,73.5L125.2,73.7L125.8,74L126.3,74.3L126.9,74.6L127.5,74.9L128.1,75.2L128.7,75.6L129.2,75.9L129.8,76.3L130.4,76.7L131,77.1L131.6,77.6L132.2,78L132.8,78.5L133.3,79L133.9,79.5L134.5,80L135.1,80.5L135.7,81.1L136.2,81.7L136.8,82.3L137.4,82.9L138,83.5L138.6,84.2L139.2,84.8L139.8,85.5L140.3,86.2L140.9,86.9L141.5,87.7L142.1,88.4L142.7,89.2L143.2,90L143.8,90.8L144.4,91.6L145,92.5L145.6,93.3L146.2,94.2L146.8,95.1L147.3,96L147.9,97L148.5,97.9L149.1,98.9L149.7,99.9L150.2,100.9L150.8,101.9L151.4,102.9L152,104L152.6,102.9L153.2,101.9L153.8,100.9L154.3,99.9L154.9,98.9L155.5,97.9L156.1,97L156.7,96L157.2,95.1L157.8,94.2L158.4,93.3L159,92.5L159.6,91.6L160.2,90.8L160.8,90L161.3,89.2L161.9,88.4L162.5,87.7L163.1,86.9L163.7,86.2L164.2,85.5L164.8,84.8L165.4,84.2L166,83.5L166.6,82.9L167.2,82.3L167.8,81.7L168.3,81.1L168.9,80.5L169.5,80L170.1,79.5L170.7,79L171.2,78.5L171.8,78L172.4,77.6L173,77.1L173.6,76.7L174.2,76.3L174.8,75.9L175.3,75.6L175.9,75.2L176.5,74.9L177.1,74.6L177.7,74.3L178.2,74L178.8,73.7L179.4,73.5L180,73.3L180.6,73.1L181.2,72.9L181.8,72.7L182.3,72.6L182.9,72.4L183.5,72.3L184.1,72.2L184.7,72.1L185.2,72.1L185.8,72L186.4,72L187,72L187.6,72L188.2,72L188.8,72.1L189.3,72.1L189.9,72.2L190.5,72.3L191.1,72.4L191.7,72.6L192.2,72.7L192.8,72.9L193.4,73.1L194,73.3L194.6,73.5L195.2,73.7L195.8,74L196.3,74.3L196.9,74.6L197.5,74.9L198.1,75.2L198.7,75.6L199.2,75.9L199.8,76.3L200.4,76.7L201,77.1L201.6,77.6L202.2,78L202.8,78.5L203.3,79L203.9,79.5L204.5,80L205.1,80.5L205.7,81.1L206.2,81.7L206.8,82.3L207.4,82.9L208,83.5L208.6,84.2L209.2,84.8L209.8,85.5L210.3,86.2L210.9,86.9L211.5,87.7L212.1,88.4L212.7,89.2L213.2,90L213.8,90.8L214.4,91.6L215,92.5L215.6,93.3L216.2,94.2L216.8,95.1L217.3,96L217.9,97L218.5,97.9L219.1,98.9L219.7,99.9L220.2,100.9L220.8,101.9L221.4,102.9L222,104L222.6,102.9L223.2,101.9L223.8,100.9L224.3,99.9L224.9,98.9L225.5,97.9L226.1,97L226.7,96L227.2,95.1L227.8,94.2L228.4,93.3L229,92.5L229.6,91.6L230.2,90.8L230.8,90L231.3,89.2L231.9,88.4L232.5,87.7L233.1,86.9L233.7,86.2L234.2,85.5L234.8,84.8L235.4,84.2L236,83.5L236.6,82.9L237.2,82.3L237.8,81.7L238.3,81.1L238.9,80.5L239.5,80L240.1,79.5L240.7,79L241.2,78.5L241.8,78L242.4,77.6L243,77.1L243.6,76.7L244.2,76.3L244.8,75.9L245.3,75.6L245.9,75.2L246.5,74.9L247.1,74.6L247.7,74.3L248.2,74L248.8,73.7L249.4,73.5L250,73.3L250.6,73.1L251.2,72.9L251.8,72.7L252.3,72.6L252.9,72.4L253.5,72.3L254.1,72.2L254.7,72.1L255.2,72.1L255.8,72L256.4,72L257,72L257.6,72L258.2,72L258.8,72.1L259.3,72.1L259.9,72.2L260.5,72.3L261.1,72.4L261.7,72.6L262.2,72.7L262.8,72.9L263.4,73.1L264,73.3L264.6,73.5L265.2,73.7L265.8,74L266.3,74.3L266.9,74.6L267.5,74.9L268.1,75.2L268.7,75.6L269.2,75.9L269.8,76.3L270.4,76.7L271,77.1L271.6,77.6L272.2,78L272.8,78.5L273.3,79L273.9,79.5L274.5,80L275.1,80.5L275.7,81.1L276.2,81.7L276.8,82.3L277.4,82.9L278,83.5L278.6,84.2L279.2,84.8L279.8,85.5L280.3,86.2L280.9,86.9L281.5,87.7L282.1,88.4L282.7,89.2L283.2,90L283.8,90.8L284.4,91.6L285,92.5L285.6,93.3L286.2,94.2L286.8,95.1L287.3,96L287.9,97L288.5,97.9L289.1,98.9L289.7,99.9L290.2,100.9L290.8,101.9L291.4,102.9L292,104" stroke-width="1.9"/><text x="332" y="70" font-size="11" text-anchor="start" fill="currentColor" stroke="none"></text><path d="M82,70L82,111" stroke-width="0.9" stroke-dasharray="3 2"/><path d="M152,70L152,111" stroke-width="0.9" stroke-dasharray="3 2"/><path d="M110,110L87,110" stroke-width="1.2"/><path d="M82,110L87,107.5L87,112.5Z" fill="currentColor" stroke="none"/><path d="M124,110L147,110" stroke-width="1.2"/><path d="M152,110L147,112.5L147,107.5Z" fill="currentColor" stroke="none"/><text x="117" y="114" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><path d="M12,160L300,160" stroke-width="1"/><path d="M12,160L12.6,160L13.2,160L13.8,160L14.3,160L14.9,160L15.5,160L16.1,160L16.7,160L17.2,160L17.8,160L18.4,160L19,160L19.6,159.9L20.2,159.9L20.8,159.7L21.3,159.4L21.9,158.8L22.5,158.2L23.1,157.4L23.7,156.7L24.2,156.2L24.8,156.2L25.4,156.6L26,157.2L26.6,158L27.2,158.7L27.8,159.3L28.3,159.6L28.9,159.8L29.5,160.2L30.1,161.5L30.7,163.5L31.2,163L31.8,159.1L32.4,151.5L33,138.4L33.6,128.3L34.2,133.2L34.8,147.2L35.3,158.2L35.9,164.5L36.5,167L37.1,165.2L37.7,162L38.2,160.4L38.8,160.1L39.4,160L40,160L40.6,160L41.2,160L41.8,160L42.3,160L42.9,160L43.5,160L44.1,160L44.7,160L45.2,160L45.8,160L46.4,159.9L47,159.9L47.6,159.7L48.2,159.5L48.8,159.2L49.3,158.6L49.9,157.9L50.5,157.1L51.1,156L51.7,154.9L52.2,153.8L52.8,152.8L53.4,152.2L54,152L54.6,152.2L55.2,152.8L55.8,153.8L56.3,154.9L56.9,156L57.5,157.1L58.1,157.9L58.7,158.6L59.2,159.2L59.8,159.5L60.4,159.7L61,159.9L61.6,159.9L62.2,160L62.8,160L63.3,160L63.9,160L64.5,160L65.1,160L65.7,160L66.2,160L66.8,160L67.4,160L68,160L68.6,160L69.2,160L69.8,160L70.3,160L70.9,160L71.5,160L72.1,160L72.7,160L73.2,160L73.8,160L74.4,160L75,160L75.6,160L76.2,160L76.8,160L77.3,160L77.9,160L78.5,160L79.1,160L79.7,160L80.2,160L80.8,160L81.4,160L82,160L82.6,160L83.2,160L83.8,160L84.3,160L84.9,160L85.5,160L86.1,160L86.7,160L87.2,160L87.8,160L88.4,160L89,160L89.6,159.9L90.2,159.9L90.8,159.7L91.3,159.4L91.9,158.8L92.5,158.2L93.1,157.4L93.7,156.7L94.2,156.2L94.8,156.2L95.4,156.6L96,157.2L96.6,158L97.2,158.7L97.8,159.3L98.3,159.6L98.9,159.8L99.5,160.2L100.1,161.5L100.7,163.5L101.2,163L101.8,159.1L102.4,151.5L103,138.4L103.6,128.3L104.2,133.2L104.8,147.2L105.3,158.2L105.9,164.5L106.5,167L107.1,165.2L107.7,162L108.2,160.4L108.8,160.1L109.4,160L110,160L110.6,160L111.2,160L111.8,160L112.3,160L112.9,160L113.5,160L114.1,160L114.7,160L115.2,160L115.8,160L116.4,159.9L117,159.9L117.6,159.7L118.2,159.5L118.8,159.2L119.3,158.6L119.9,157.9L120.5,157.1L121.1,156L121.7,154.9L122.2,153.8L122.8,152.8L123.4,152.2L124,152L124.6,152.2L125.2,152.8L125.8,153.8L126.3,154.9L126.9,156L127.5,157.1L128.1,157.9L128.7,158.6L129.2,159.2L129.8,159.5L130.4,159.7L131,159.9L131.6,159.9L132.2,160L132.8,160L133.3,160L133.9,160L134.5,160L135.1,160L135.7,160L136.2,160L136.8,160L137.4,160L138,160L138.6,160L139.2,160L139.8,160L140.3,160L140.9,160L141.5,160L142.1,160L142.7,160L143.2,160L143.8,160L144.4,160L145,160L145.6,160L146.2,160L146.8,160L147.3,160L147.9,160L148.5,160L149.1,160L149.7,160L150.2,160L150.8,160L151.4,160L152,160L152.6,160L153.2,160L153.8,160L154.3,160L154.9,160L155.5,160L156.1,160L156.7,160L157.2,160L157.8,160L158.4,160L159,160L159.6,159.9L160.2,159.9L160.8,159.7L161.3,159.4L161.9,158.8L162.5,158.2L163.1,157.4L163.7,156.7L164.2,156.2L164.8,156.2L165.4,156.6L166,157.2L166.6,158L167.2,158.7L167.8,159.3L168.3,159.6L168.9,159.8L169.5,160.2L170.1,161.5L170.7,163.5L171.2,163L171.8,159.1L172.4,151.5L173,138.4L173.6,128.3L174.2,133.2L174.8,147.2L175.3,158.2L175.9,164.5L176.5,167L177.1,165.2L177.7,162L178.2,160.4L178.8,160.1L179.4,160L180,160L180.6,160L181.2,160L181.8,160L182.3,160L182.9,160L183.5,160L184.1,160L184.7,160L185.2,160L185.8,160L186.4,159.9L187,159.9L187.6,159.7L188.2,159.5L188.8,159.2L189.3,158.6L189.9,157.9L190.5,157.1L191.1,156L191.7,154.9L192.2,153.8L192.8,152.8L193.4,152.2L194,152L194.6,152.2L195.2,152.8L195.8,153.8L196.3,154.9L196.9,156L197.5,157.1L198.1,157.9L198.7,158.6L199.2,159.2L199.8,159.5L200.4,159.7L201,159.9L201.6,159.9L202.2,160L202.8,160L203.3,160L203.9,160L204.5,160L205.1,160L205.7,160L206.2,160L206.8,160L207.4,160L208,160L208.6,160L209.2,160L209.8,160L210.3,160L210.9,160L211.5,160L212.1,160L212.7,160L213.2,160L213.8,160L214.4,160L215,160L215.6,160L216.2,160L216.8,160L217.3,160L217.9,160L218.5,160L219.1,160L219.7,160L220.2,160L220.8,160L221.4,160L222,160L222.6,160L223.2,160L223.8,160L224.3,160L224.9,160L225.5,160L226.1,160L226.7,160L227.2,160L227.8,160L228.4,160L229,160L229.6,159.9L230.2,159.9L230.8,159.7L231.3,159.4L231.9,158.8L232.5,158.2L233.1,157.4L233.7,156.7L234.2,156.2L234.8,156.2L235.4,156.6L236,157.2L236.6,158L237.2,158.7L237.8,159.3L238.3,159.6L238.9,159.8L239.5,160.2L240.1,161.5L240.7,163.5L241.2,163L241.8,159.1L242.4,151.5L243,138.4L243.6,128.3L244.2,133.2L244.8,147.2L245.3,158.2L245.9,164.5L246.5,167L247.1,165.2L247.7,162L248.2,160.4L248.8,160.1L249.4,160L250,160L250.6,160L251.2,160L251.8,160L252.3,160L252.9,160L253.5,160L254.1,160L254.7,160L255.2,160L255.8,160L256.4,159.9L257,159.9L257.6,159.7L258.2,159.5L258.8,159.2L259.3,158.6L259.9,157.9L260.5,157.1L261.1,156L261.7,154.9L262.2,153.8L262.8,152.8L263.4,152.2L264,152L264.6,152.2L265.2,152.8L265.8,153.8L266.3,154.9L266.9,156L267.5,157.1L268.1,157.9L268.7,158.6L269.2,159.2L269.8,159.5L270.4,159.7L271,159.9L271.6,159.9L272.2,160L272.8,160L273.3,160L273.9,160L274.5,160L275.1,160L275.7,160L276.2,160L276.8,160L277.4,160L278,160L278.6,160L279.2,160L279.8,160L280.3,160L280.9,160L281.5,160L282.1,160L282.7,160L283.2,160L283.8,160L284.4,160L285,160L285.6,160L286.2,160L286.8,160L287.3,160L287.9,160L288.5,160L289.1,160L289.7,160L290.2,160L290.8,160L291.4,160L292,160" stroke-width="1.9"/><text x="332" y="126" font-size="11" text-anchor="start" fill="currentColor" stroke="none"></text><path d="M103.7,126L103.7,167" stroke-width="0.9" stroke-dasharray="3 2"/><path d="M173.7,126L173.7,167" stroke-width="0.9" stroke-dasharray="3 2"/><path d="M131.7,166L108.7,166" stroke-width="1.2"/><path d="M103.7,166L108.7,163.5L108.7,168.5Z" fill="currentColor" stroke="none"/><path d="M145.7,166L168.7,166" stroke-width="1.2"/><path d="M173.7,166L168.7,168.5L168.7,163.5Z" fill="currentColor" stroke="none"/><text x="138.7" y="170" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="338" y="40" font-size="11" text-anchor="end" fill="currentColor" stroke="none">swing</text><text x="338" y="98" font-size="11" text-anchor="end" fill="currentColor" stroke="none">ball</text><text x="338" y="152" font-size="11" text-anchor="end" fill="currentColor" stroke="none">heart</text>
</svg>
<figcaption>Three very different motions with one thing in common: after the time T all starts again.</figcaption>
</figure>

A motion that repeats itself after equal times is a **[[periodic motion|periodic-motion]]**. The shape of the graph does not matter: a smooth swing, a bouncing ball, the electric trace of a heart.

The **smallest** time after which it repeats is the **[[period]]** T.

```ng-fill
id: repeat-fill
title: Periodic or not?
cols: Motion | Periodic?
row: the Earth round its axis | [[yes]]
row: an arrow leaving the bow | [[no]]
row: a compass needle, nudged | [[yes]]
row: a swimmer going over a river and back, once | [[no: once is not a repeat]]
```

**In one breath:** Same again after every T: periodic.

## To and fro about a home

<figure class="fig" id="bowl">
<svg viewBox="0 0 340 124" role="img" aria-label="A ball in a bowl is driven back to the bottom; a ball on a hill runs away; a ball on a circle repeats but does not go to and fro" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,60L18.7,63.9L21.3,67.5L24,70.8L26.7,73.9L29.3,76.7L32,79.2L34.7,81.5L37.3,83.5L40,85.2L42.7,86.7L45.3,87.9L48,88.8L50.7,89.5L53.3,89.9L56,90L58.7,89.9L61.3,89.5L64,88.8L66.7,87.9L69.3,86.7L72,85.2L74.7,83.5L77.3,81.5L80,79.2L82.7,76.7L85.3,73.9L88,70.8L90.7,67.5L93.3,63.9L96,60" stroke-width="2"/><circle cx="32" cy="66" r="6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><circle cx="32" cy="66" r="6" stroke-width="1.4"/><path d="M40,72L47.4,78.2" stroke-width="2"/><path d="M52,82L45.5,80.5L49.3,75.9Z" fill="currentColor" stroke="none"/><circle cx="56" cy="90" r="2.5" fill="#E0B400" stroke="none"/><text x="56" y="116" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">back home</text><path d="M132,90L134.7,86.1L137.3,82.5L140,79.2L142.7,76.1L145.3,73.3L148,70.8L150.7,68.5L153.3,66.5L156,64.8L158.7,63.3L161.3,62.1L164,61.2L166.7,60.5L169.3,60.1L172,60L174.7,60.1L177.3,60.5L180,61.2L182.7,62.1L185.3,63.3L188,64.8L190.7,66.5L193.3,68.5L196,70.8L198.7,73.3L201.3,76.1L204,79.2L206.7,82.5L209.3,86.1L212,90" stroke-width="2"/><circle cx="190" cy="58" r="6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><circle cx="190" cy="58" r="6" stroke-width="1.4"/><path d="M198,62L207.4,70.1" stroke-width="2"/><path d="M212,74L205.5,72.4L209.4,67.8Z" fill="currentColor" stroke="none"/><text x="172" y="116" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">never back</text><circle cx="288" cy="66" r="28" stroke-width="1.6"/><circle cx="288" cy="38" r="6" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><circle cx="288" cy="38" r="6" stroke-width="1.4"/><path d="M296,38L312.2,42.4" stroke-width="2"/><path d="M318,44L311.4,45.3L313,39.5Z" fill="currentColor" stroke="none"/><text x="288" y="116" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">round, not to and fro</text>
</svg>
<figcaption>Only the first ball oscillates. It has a home and is driven back to it.</figcaption>
</figure>

An **[[oscillation]]** is a motion to and fro about a **[[mean position|mean-position]]**. There the forces balance; we call it **home**. Leave home a little, and something must drive you back.

- Ball in a bowl: driven back. It oscillates.
- Ball on a hill: driven **away**. No oscillation.
- Ball on a circle: periodic, but it never turns round.

So every oscillation is periodic, but **not every periodic motion is an oscillation**.

<aside class="side-note"><b>Side note:</b> Slow ones we call oscillations (a branch in the wind), fast ones vibrations (a string). The physics is the same.</aside>

```ng-explain
id: bowl-check
prompt: Name the home of a child on a swing, of a guitar string and of a boat rocking on waves.
lines: 2
answer: The lowest point, hanging straight down; the straight string; the upright boat. In each place the forces (or torques) balance.
```

**In one breath:** An oscillation has a home and a way back.

## How often?

The number of repeats in a second is the **[[frequency]]** ν, in **[[hertz]]** (Hz):

:::formula Period and frequency
$$\nu=\frac1T$$

1 Hz = 1 s⁻¹
:::

```ng-fill
id: freq-fill
title: Turn it over
cols: What swings | T | Frequency
row: quiet breathing | 4 s | [[0.25 Hz]]
row: a heart, 60 beats a minute | 1 s | [[1 Hz]]
row: wings of a hummingbird | [[0.02 s]] | 50 Hz
row: a tuning fork | [[0.0023 s]] | 440 Hz
```

Frequency need not be a whole number.

**In one breath:** ν = 1/T: many a second means short periods.

## Displacement: how far from home?

<figure class="fig" id="disp">
<svg viewBox="0 0 340 132" role="img" aria-label="Displacement from home: x for a block on a spring, the angle theta for a pendulum" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,30L14,66" stroke-width="2"/><path d="M14,32L8,38" stroke-width="0.9"/><path d="M14,40L8,46" stroke-width="0.9"/><path d="M14,48L8,54" stroke-width="0.9"/><path d="M14,56L8,62" stroke-width="0.9"/><path d="M14,66L170,66" stroke-width="1.8"/><path d="M19,66L14,71" stroke-width="0.8"/><path d="M28,66L23,71" stroke-width="0.8"/><path d="M37,66L32,71" stroke-width="0.8"/><path d="M46,66L41,71" stroke-width="0.8"/><path d="M55,66L50,71" stroke-width="0.8"/><path d="M64,66L59,71" stroke-width="0.8"/><path d="M73,66L68,71" stroke-width="0.8"/><path d="M82,66L77,71" stroke-width="0.8"/><path d="M91,66L86,71" stroke-width="0.8"/><path d="M100,66L95,71" stroke-width="0.8"/><path d="M109,66L104,71" stroke-width="0.8"/><path d="M118,66L113,71" stroke-width="0.8"/><path d="M127,66L122,71" stroke-width="0.8"/><path d="M136,66L131,71" stroke-width="0.8"/><path d="M145,66L140,71" stroke-width="0.8"/><path d="M154,66L149,71" stroke-width="0.8"/><path d="M163,66L158,71" stroke-width="0.8"/><path d="M14,52L20,52L22.7,46L28.1,58L33.4,46L38.8,58L44.2,46L49.6,58L54.9,46L60.3,58L65.7,46L71.1,58L76.4,46L81.8,58L87.2,46L92.6,58L97.9,46L103.3,58L106,52L112,52" stroke-width="1.4"/><rect x="112" y="40" width="26" height="26" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="112" y="40" width="26" height="26" rx="0" stroke-width="1.4"/><path d="M88,22L88,76" stroke-width="1" stroke-dasharray="3 3"/><path d="M88,30L118,30" stroke-width="2.4" stroke="#E0B400"/><path d="M125,30L118,33.5L118,26.5Z" fill="#E0B400" stroke="none"/><text x="106" y="22" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="88" y="90" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">home</text><path d="M222,16L278,16" stroke-width="2"/><path d="M225,16L230,10" stroke-width="0.9"/><path d="M233,16L238,10" stroke-width="0.9"/><path d="M241,16L246,10" stroke-width="0.9"/><path d="M249,16L254,10" stroke-width="0.9"/><path d="M257,16L262,10" stroke-width="0.9"/><path d="M265,16L270,10" stroke-width="0.9"/><path d="M273,16L278,10" stroke-width="0.9"/><path d="M250,16L250,112" stroke-width="1" stroke-dasharray="3 3"/><path d="M250,16L292,100" stroke-width="1.4"/><circle cx="292" cy="100" r="8" class="uf" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="292" cy="100" r="8" stroke-width="1.4"/><path d="M250,62L250.7,62L251.4,62L252.1,62L252.8,61.9L253.5,61.9L254.2,61.8L255,61.7L255.7,61.7L256.4,61.6L257.1,61.5L257.8,61.3L258.5,61.2L259.2,61.1L259.9,60.9L260.5,60.8L261.2,60.6L261.9,60.4L262.6,60.2L263.3,60L264,59.8L264.6,59.6L265.3,59.4L266,59.1L266.6,58.9L267.3,58.6L267.9,58.4L268.6,58.1L269.2,57.8L269.9,57.5L270.5,57.2" stroke-width="2.6" stroke="#E0B400"/><text x="262" y="78" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="250" y="126" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">home</text>
</svg>
<figcaption>Measure from home. For the pendulum an angle does the job.</figcaption>
</figure>

In this chapter **[[displacement]]** x is always counted **from home**, plus on one side, minus on the other.

It need not be a length. For a pendulum we take the angle θ. In a sound wave the pressure swings about its mean value, in the mains the voltage swings about zero. The same mathematics serves them all.

```ng-explain
id: disp-check
prompt: Blood pressure in an artery goes up and down between 120 and 80 (mm of mercury). What would you take as home, and how large is the greatest displacement?
lines: 2
answer: The middle value, 100. The pressure goes 20 above it and 20 below it. (A real pressure curve is not symmetric, so its true mean lies a little lower.)
```

**In one breath:** x is counted from home, with a sign.

## The pull home

<figure class="fig" id="force">
<svg viewBox="0 0 340 182" role="img" aria-label="A block on a spring right of home, at home and left of home: the force always points home" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M180,14L180,176" stroke-width="1" stroke-dasharray="4 3"/><text x="180" y="11" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">home</text><path d="M16,28L16,58" stroke-width="2"/><path d="M16,30L10,36" stroke-width="0.9"/><path d="M16,38L10,44" stroke-width="0.9"/><path d="M16,46L10,52" stroke-width="0.9"/><path d="M16,54L10,60" stroke-width="0.9"/><path d="M16,58L320,58" stroke-width="1.8"/><path d="M21,58L16,63" stroke-width="0.8"/><path d="M30,58L25,63" stroke-width="0.8"/><path d="M39,58L34,63" stroke-width="0.8"/><path d="M48,58L43,63" stroke-width="0.8"/><path d="M57,58L52,63" stroke-width="0.8"/><path d="M66,58L61,63" stroke-width="0.8"/><path d="M75,58L70,63" stroke-width="0.8"/><path d="M84,58L79,63" stroke-width="0.8"/><path d="M93,58L88,63" stroke-width="0.8"/><path d="M102,58L97,63" stroke-width="0.8"/><path d="M111,58L106,63" stroke-width="0.8"/><path d="M120,58L115,63" stroke-width="0.8"/><path d="M129,58L124,63" stroke-width="0.8"/><path d="M138,58L133,63" stroke-width="0.8"/><path d="M147,58L142,63" stroke-width="0.8"/><path d="M156,58L151,63" stroke-width="0.8"/><path d="M165,58L160,63" stroke-width="0.8"/><path d="M174,58L169,63" stroke-width="0.8"/><path d="M183,58L178,63" stroke-width="0.8"/><path d="M192,58L187,63" stroke-width="0.8"/><path d="M201,58L196,63" stroke-width="0.8"/><path d="M210,58L205,63" stroke-width="0.8"/><path d="M219,58L214,63" stroke-width="0.8"/><path d="M228,58L223,63" stroke-width="0.8"/><path d="M237,58L232,63" stroke-width="0.8"/><path d="M246,58L241,63" stroke-width="0.8"/><path d="M255,58L250,63" stroke-width="0.8"/><path d="M264,58L259,63" stroke-width="0.8"/><path d="M273,58L268,63" stroke-width="0.8"/><path d="M282,58L277,63" stroke-width="0.8"/><path d="M291,58L286,63" stroke-width="0.8"/><path d="M300,58L295,63" stroke-width="0.8"/><path d="M309,58L304,63" stroke-width="0.8"/><path d="M318,58L313,63" stroke-width="0.8"/><path d="M16,44L22,44L28.3,38L41,50L53.7,38L66.4,50L79.1,38L91.8,50L104.5,38L117.2,50L129.8,38L142.5,50L155.2,38L167.9,50L180.6,38L193.3,50L206,38L218.7,50L225,44L231,44" stroke-width="1.4"/><rect x="231" y="32" width="26" height="26" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="231" y="32" width="26" height="26" rx="0" stroke-width="1.4"/><circle cx="244" cy="44" r="2.5" fill="currentColor" stroke="none"/><path d="M180,24L237,24" stroke-width="2.4" stroke="#E0B400"/><path d="M244,24L237,27.5L237,20.5Z" fill="#E0B400" stroke="none"/><text x="212" y="20" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M244,44L206.2,44" stroke-width="2.6"/><path d="M199.2,44L206.2,40.5L206.2,47.5Z" fill="currentColor" stroke="none"/><text x="193.2" y="40" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">F</text><path d="M16,84L16,114" stroke-width="2"/><path d="M16,86L10,92" stroke-width="0.9"/><path d="M16,94L10,100" stroke-width="0.9"/><path d="M16,102L10,108" stroke-width="0.9"/><path d="M16,110L10,116" stroke-width="0.9"/><path d="M16,114L320,114" stroke-width="1.8"/><path d="M21,114L16,119" stroke-width="0.8"/><path d="M30,114L25,119" stroke-width="0.8"/><path d="M39,114L34,119" stroke-width="0.8"/><path d="M48,114L43,119" stroke-width="0.8"/><path d="M57,114L52,119" stroke-width="0.8"/><path d="M66,114L61,119" stroke-width="0.8"/><path d="M75,114L70,119" stroke-width="0.8"/><path d="M84,114L79,119" stroke-width="0.8"/><path d="M93,114L88,119" stroke-width="0.8"/><path d="M102,114L97,119" stroke-width="0.8"/><path d="M111,114L106,119" stroke-width="0.8"/><path d="M120,114L115,119" stroke-width="0.8"/><path d="M129,114L124,119" stroke-width="0.8"/><path d="M138,114L133,119" stroke-width="0.8"/><path d="M147,114L142,119" stroke-width="0.8"/><path d="M156,114L151,119" stroke-width="0.8"/><path d="M165,114L160,119" stroke-width="0.8"/><path d="M174,114L169,119" stroke-width="0.8"/><path d="M183,114L178,119" stroke-width="0.8"/><path d="M192,114L187,119" stroke-width="0.8"/><path d="M201,114L196,119" stroke-width="0.8"/><path d="M210,114L205,119" stroke-width="0.8"/><path d="M219,114L214,119" stroke-width="0.8"/><path d="M228,114L223,119" stroke-width="0.8"/><path d="M237,114L232,119" stroke-width="0.8"/><path d="M246,114L241,119" stroke-width="0.8"/><path d="M255,114L250,119" stroke-width="0.8"/><path d="M264,114L259,119" stroke-width="0.8"/><path d="M273,114L268,119" stroke-width="0.8"/><path d="M282,114L277,119" stroke-width="0.8"/><path d="M291,114L286,119" stroke-width="0.8"/><path d="M300,114L295,119" stroke-width="0.8"/><path d="M309,114L304,119" stroke-width="0.8"/><path d="M318,114L313,119" stroke-width="0.8"/><path d="M16,100L22,100L26.3,94L35,106L43.7,94L52.4,106L61.1,94L69.8,106L78.5,94L87.2,106L95.8,94L104.5,106L113.2,94L121.9,106L130.6,94L139.3,106L148,94L156.7,106L161,100L167,100" stroke-width="1.4"/><rect x="167" y="88" width="26" height="26" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="167" y="88" width="26" height="26" rx="0" stroke-width="1.4"/><circle cx="180" cy="100" r="2.5" fill="currentColor" stroke="none"/><path d="M16,140L16,170" stroke-width="2"/><path d="M16,142L10,148" stroke-width="0.9"/><path d="M16,150L10,156" stroke-width="0.9"/><path d="M16,158L10,164" stroke-width="0.9"/><path d="M16,166L10,172" stroke-width="0.9"/><path d="M16,170L320,170" stroke-width="1.8"/><path d="M21,170L16,175" stroke-width="0.8"/><path d="M30,170L25,175" stroke-width="0.8"/><path d="M39,170L34,175" stroke-width="0.8"/><path d="M48,170L43,175" stroke-width="0.8"/><path d="M57,170L52,175" stroke-width="0.8"/><path d="M66,170L61,175" stroke-width="0.8"/><path d="M75,170L70,175" stroke-width="0.8"/><path d="M84,170L79,175" stroke-width="0.8"/><path d="M93,170L88,175" stroke-width="0.8"/><path d="M102,170L97,175" stroke-width="0.8"/><path d="M111,170L106,175" stroke-width="0.8"/><path d="M120,170L115,175" stroke-width="0.8"/><path d="M129,170L124,175" stroke-width="0.8"/><path d="M138,170L133,175" stroke-width="0.8"/><path d="M147,170L142,175" stroke-width="0.8"/><path d="M156,170L151,175" stroke-width="0.8"/><path d="M165,170L160,175" stroke-width="0.8"/><path d="M174,170L169,175" stroke-width="0.8"/><path d="M183,170L178,175" stroke-width="0.8"/><path d="M192,170L187,175" stroke-width="0.8"/><path d="M201,170L196,175" stroke-width="0.8"/><path d="M210,170L205,175" stroke-width="0.8"/><path d="M219,170L214,175" stroke-width="0.8"/><path d="M228,170L223,175" stroke-width="0.8"/><path d="M237,170L232,175" stroke-width="0.8"/><path d="M246,170L241,175" stroke-width="0.8"/><path d="M255,170L250,175" stroke-width="0.8"/><path d="M264,170L259,175" stroke-width="0.8"/><path d="M273,170L268,175" stroke-width="0.8"/><path d="M282,170L277,175" stroke-width="0.8"/><path d="M291,170L286,175" stroke-width="0.8"/><path d="M300,170L295,175" stroke-width="0.8"/><path d="M309,170L304,175" stroke-width="0.8"/><path d="M318,170L313,175" stroke-width="0.8"/><path d="M16,156L22,156L24.3,150L29,162L33.7,150L38.4,162L43.1,150L47.8,162L52.5,150L57.2,162L61.8,150L66.5,162L71.2,150L75.9,162L80.6,150L85.3,162L90,150L94.7,162L97,156L103,156" stroke-width="1.4"/><rect x="103" y="144" width="26" height="26" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="103" y="144" width="26" height="26" rx="0" stroke-width="1.4"/><circle cx="116" cy="156" r="2.5" fill="currentColor" stroke="none"/><path d="M180,136L123,136" stroke-width="2.4" stroke="#E0B400"/><path d="M116,136L123,132.5L123,139.5Z" fill="#E0B400" stroke="none"/><text x="148" y="132" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M116,156L153.8,156" stroke-width="2.6"/><path d="M160.8,156L153.8,159.5L153.8,152.5Z" fill="currentColor" stroke="none"/><text x="166.8" y="152" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="200" y="104" font-size="12" text-anchor="start" fill="currentColor" stroke="none">F = 0</text>
</svg>
<figcaption>Right of home the force points left, left of home it points right. Twice as far, twice the pull.</figcaption>
</figure>

A spring pulls or pushes the block towards home, and **the farther, the harder**:

:::formula Force law of simple harmonic motion
$$F=-kx$$

minus: always against the displacement
:::

A force that drives a body home is a **[[restoring force|restoring-force]]**. If it grows **in step with x**, the motion is a **[[simple harmonic motion|simple-harmonic-motion]]**, SHM for short.

Our **test swing** for the chapter: a block of **2 kg** on a spring of **200 N/m**, pulled out **10 cm**. The first pull home is 200 × 0.10 = **20 N**.

```ng-explain
id: force-check
prompt: Give force and acceleration of the test block at x = +10 cm, at +5 cm, at home and at −5 cm.
lines: 3
answer: Forces −20 N, −10 N, 0 and +10 N. Divided by 2 kg: −10, −5, 0 and +5 m s⁻².
```

**In one breath:** F = −kx: towards home, in step with x.

## Why it does not stop at home

```ng-steps
id: trip-steps
title: One round trip in four quarters
svg:
<svg viewBox="0 0 340 298" role="img" aria-label="One round trip in four quarters: force largest at the ends, speed largest at home" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><path d="M16,40L16,86" stroke-width="2"/><path d="M16,42L10,48" stroke-width="0.9"/><path d="M16,50L10,56" stroke-width="0.9"/><path d="M16,58L10,64" stroke-width="0.9"/><path d="M16,66L10,72" stroke-width="0.9"/><path d="M16,74L10,80" stroke-width="0.9"/><path d="M16,82L10,88" stroke-width="0.9"/><path d="M16,86L320,86" stroke-width="1.8"/><path d="M21,86L16,91" stroke-width="0.8"/><path d="M30,86L25,91" stroke-width="0.8"/><path d="M39,86L34,91" stroke-width="0.8"/><path d="M48,86L43,91" stroke-width="0.8"/><path d="M57,86L52,91" stroke-width="0.8"/><path d="M66,86L61,91" stroke-width="0.8"/><path d="M75,86L70,91" stroke-width="0.8"/><path d="M84,86L79,91" stroke-width="0.8"/><path d="M93,86L88,91" stroke-width="0.8"/><path d="M102,86L97,91" stroke-width="0.8"/><path d="M111,86L106,91" stroke-width="0.8"/><path d="M120,86L115,91" stroke-width="0.8"/><path d="M129,86L124,91" stroke-width="0.8"/><path d="M138,86L133,91" stroke-width="0.8"/><path d="M147,86L142,91" stroke-width="0.8"/><path d="M156,86L151,91" stroke-width="0.8"/><path d="M165,86L160,91" stroke-width="0.8"/><path d="M174,86L169,91" stroke-width="0.8"/><path d="M183,86L178,91" stroke-width="0.8"/><path d="M192,86L187,91" stroke-width="0.8"/><path d="M201,86L196,91" stroke-width="0.8"/><path d="M210,86L205,91" stroke-width="0.8"/><path d="M219,86L214,91" stroke-width="0.8"/><path d="M228,86L223,91" stroke-width="0.8"/><path d="M237,86L232,91" stroke-width="0.8"/><path d="M246,86L241,91" stroke-width="0.8"/><path d="M255,86L250,91" stroke-width="0.8"/><path d="M264,86L259,91" stroke-width="0.8"/><path d="M273,86L268,91" stroke-width="0.8"/><path d="M282,86L277,91" stroke-width="0.8"/><path d="M291,86L286,91" stroke-width="0.8"/><path d="M300,86L295,91" stroke-width="0.8"/><path d="M309,86L304,91" stroke-width="0.8"/><path d="M318,86L313,91" stroke-width="0.8"/><path d="M180,24L180,100" stroke-width="1" stroke-dasharray="4 3"/><text x="180" y="19" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">home</text><path d="M270,92L270,100" stroke-width="1.4"/><path d="M90,92L90,100" stroke-width="1.4"/><text x="270" y="113" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">+A</text><text x="90" y="113" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">−A</text></g><g data-step="1"><text x="12" y="150" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">t = 0</text><path d="M60,158L320,158" stroke-width="1"/><rect x="259" y="135" width="22" height="22" rx="0" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="259" y="135" width="22" height="22" rx="0" stroke-width="1.4"/><path d="M180,132L180,160" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M257,146L229,146" stroke-width="2.6"/><path d="M222,146L229,142.5L229,149.5Z" fill="currentColor" stroke="none"/><text x="214" y="150" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text></g><g data-step="2"><text x="12" y="194" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">T/4</text><path d="M60,202L320,202" stroke-width="1"/><rect x="169" y="179" width="22" height="22" rx="0" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="169" y="179" width="22" height="22" rx="0" stroke-width="1.4"/><path d="M180,176L180,204" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M167,190L131,190" stroke-width="2.2" stroke-dasharray="5 3"/><path d="M124,190L131,186.5L131,193.5Z" fill="currentColor" stroke="none"/><text x="116" y="194" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text></g><g data-step="3"><text x="12" y="238" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">T/2</text><path d="M60,246L320,246" stroke-width="1"/><rect x="79" y="223" width="22" height="22" rx="0" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="79" y="223" width="22" height="22" rx="0" stroke-width="1.4"/><path d="M180,220L180,248" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M103,234L131,234" stroke-width="2.6"/><path d="M138,234L131,237.5L131,230.5Z" fill="currentColor" stroke="none"/><text x="146" y="238" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text></g><g data-step="4"><text x="12" y="282" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">3T/4</text><path d="M60,290L320,290" stroke-width="1"/><rect x="169" y="267" width="22" height="22" rx="0" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="169" y="267" width="22" height="22" rx="0" stroke-width="1.4"/><path d="M180,264L180,292" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M193,278L229,278" stroke-width="2.2" stroke-dasharray="5 3"/><path d="M236,278L229,281.5L229,274.5Z" fill="currentColor" stroke="none"/><text x="244" y="282" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text></g><g data-step="1"><path d="M16,68L22,68L27.7,62L39.2,74L50.6,62L62.1,74L73.5,62L85,74L96.4,62L107.9,74L119.3,62L130.8,74L142.2,62L153.7,74L165.1,62L176.6,74L188,62L199.5,74L210.9,62L222.4,74L233.8,62L245.3,74L251,68L257,68" stroke-width="1.4"/><rect x="257" y="55" width="26" height="31" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="257" y="55" width="26" height="31" rx="0" stroke-width="1.4"/></g>
</svg>
step: **Far out, at rest.** The pull is largest. It starts to speed up towards home.
step: **At home, at top speed.** No force here, but it has momentum: it shoots through.
step: **Far out on the other side.** The pull has used up all its speed. It turns.
step: **Home again, the other way.** One more quarter, and it stands where it began.
```

Force makes it move; **[[inertia]]** carries it past home. An oscillator needs both: a pull home and a mass that does not stop at once.

```ng-mnemonic
id: mn-ends
title: Where is what largest?
trick: **Speed lives at home, force lives at the ends.**
meaning: At home x = 0, so F and a are zero and v is largest. At the ends v is zero, and F and a are largest.
prompt: Where in an SHM is the speed largest, and where the acceleration?
```

```ng-video
id: video-intuition
title: Intuition about simple harmonic oscillators | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=X7peRrcf0uk
channel: Khan Academy India - English
note: Then draw the block at its two ends and at home, each time with the arrows for F and v.
```

```ng-explain
id: trip-check
prompt: Puzzle 2. The bob stands still at its turning point. What would happen if its acceleration were zero there?
lines: 2
answer: It would stay there for ever. It comes back only because the pull home is largest exactly where it stands still.
```

**In one breath:** Pulled home, carried past it, pulled home again.

## The shape of the swing

<figure class="fig" id="curve">
<svg viewBox="0 0 340 156" role="img" aria-label="x against t is a cosine curve between A and minus A that repeats after T" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,150L44,20" stroke-width="1.3"/><path d="M44,14L47,20L41,20Z" fill="currentColor" stroke="none"/><path d="M44,84L326,84" stroke-width="1.3"/><path d="M332,84L326,87L326,81Z" fill="currentColor" stroke="none"/><text x="332" y="98" font-size="11" text-anchor="end" fill="currentColor" stroke="none">t</text><text x="51" y="21" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M44,32L46.2,32.3L48.5,33.3L50.7,34.8L53,36.9L55.2,39.7L57.4,42.9L59.7,46.7L61.9,50.9L64.2,55.5L66.4,60.4L68.6,65.6L70.9,71.1L73.1,76.7L75.4,82.4L77.6,88.1L79.8,93.7L82.1,99.3L84.3,104.7L86.6,109.8L88.8,114.6L91,119L93.3,123L95.5,126.5L97.8,129.6L100,132L102.2,133.9L104.5,135.2L106.7,135.9L109,135.9L111.2,135.4L113.4,134.2L115.7,132.3L117.9,130L120.2,127L122.4,123.5L124.6,119.6L126.9,115.2L129.1,110.5L131.4,105.4L133.6,100.1L135.8,94.5L138.1,88.9L140.3,83.2L142.6,77.5L144.8,71.9L147,66.4L149.3,61.1L151.5,56.1L153.8,51.5L156,47.2L158.2,43.4L160.5,40.1L162.7,37.3L165,35.1L167.2,33.4L169.4,32.4L171.7,32L173.9,32.2L176.2,33.1L178.4,34.5L180.6,36.6L182.9,39.2L185.1,42.4L187.4,46.1L189.6,50.2L191.8,54.8L194.1,59.7L196.3,64.9L198.6,70.3L200.8,75.9L203,81.6L205.3,87.3L207.5,92.9L209.8,98.5L212,103.9L214.2,109.1L216.5,113.9L218.7,118.4L221,122.5L223.2,126.1L225.4,129.2L227.7,131.7L229.9,133.7L232.2,135.1L234.4,135.8L236.6,136L238.9,135.5L241.1,134.4L243.4,132.6L245.6,130.3L247.8,127.5L250.1,124.1L252.3,120.2L254.6,115.9L256.8,111.2L259,106.1L261.3,100.8L263.5,95.3L265.8,89.7L268,84L270.2,78.3L272.5,72.7L274.7,67.2L277,61.9L279.2,56.8L281.4,52.1L283.7,47.8L285.9,43.9L288.2,40.5L290.4,37.7L292.6,35.4L294.9,33.6L297.1,32.5L299.4,32L301.6,32.2L303.8,32.9L306.1,34.3L308.3,36.3L310.6,38.8L312.8,41.9" stroke-width="2.6"/><path d="M40,32L48,32" stroke-width="1.4"/><text x="36" y="36" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">A</text><path d="M40,136L48,136" stroke-width="1.4"/><text x="36" y="140" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">−A</text><path d="M172,24L172,84" stroke-width="1" stroke-dasharray="3 3"/><path d="M300,24L300,84" stroke-width="1" stroke-dasharray="3 3"/><path d="M236,22L294,22" stroke-width="1.4"/><path d="M300,22L294,25L294,19Z" fill="currentColor" stroke="none"/><path d="M236,22L178,22" stroke-width="1.4"/><path d="M172,22L178,19L178,25Z" fill="currentColor" stroke="none"/><text x="236" y="17" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><path d="M76,81L76,87" stroke-width="1.4"/><path d="M108,81L108,87" stroke-width="1.4"/><path d="M140,81L140,87" stroke-width="1.4"/><path d="M187.4,84L187.4,54.1" stroke-width="2.4" stroke="#E0B400"/><path d="M187.4,47.1L190.9,54.1L183.9,54.1Z" fill="#E0B400" stroke="none"/><text x="182.4" y="72" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="72" y="99" font-size="10.5" text-anchor="end" fill="currentColor" stroke="none">T/4</text><text x="108" y="76" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">T/2</text><text x="144" y="99" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">3T/4</text>
</svg>
<figcaption>Release at A at the time zero, and x follows a cosine.</figcaption>
</figure>

Let go at x = A when t = 0. The graph of an SHM is a **cosine curve**:

:::formula Displacement in SHM
$$x=A\cos\omega t$$

$$\omega=\frac{2\pi}{T}=2\pi\nu$$
:::

**A**, the largest distance from home, is the **[[amplitude]]**. **ω** is the **[[angular frequency|angular-frequency]]** in rad/s: the cosine starts again when ωt has grown by 2π.

:::tip Amplitude is half the width
From one end to the other is **2A**. In one period the body covers **4A**.
:::

```ng-video
id: video-equation
title: Equation for simple harmonic oscillators | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=uGRRet2fxf0
channel: Khan Academy India - English
note: Then write down x(t) for a swing of 5 cm that repeats every 2 s, released at the end.
```

```ng-fill
id: curve-fill
title: Read x = 0.10 cos (10 t), in SI units
cols: Quantity | Value
row: amplitude | [[0.10 m]]
row: angular frequency | [[10 rad/s]]
row: period, 2π/10 | [[0.63 s]]
row: frequency | [[1.6 Hz]]
row: x at t = T/2 | [[−0.10 m]]
```

**In one breath:** x = A cos ωt with ω = 2π/T.

## Not everyone starts at the end

<figure class="fig" id="phase">
<svg viewBox="0 0 340 148" role="img" aria-label="Two swings of the same size and period; the dashed one is a quarter period late" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,128L30,20" stroke-width="1.3"/><path d="M30,14L33,20L27,20Z" fill="currentColor" stroke="none"/><path d="M30,74L328,74" stroke-width="1.3"/><path d="M334,74L328,77L328,71Z" fill="currentColor" stroke="none"/><text x="334" y="88" font-size="11" text-anchor="end" fill="currentColor" stroke="none">t</text><text x="37" y="21" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M30,30L32.4,30.3L34.8,31L37.2,32.3L39.6,34L42,36.2L44.4,38.8L46.7,41.8L49.1,45.2L51.5,49L53.9,53L56.3,57.3L58.7,61.7L61.1,66.3L63.5,71L65.9,75.7L68.3,80.4L70.7,85.1L73,89.6L75.4,93.9L77.8,98L80.2,101.8L82.6,105.3L85,108.4L87.4,111.2L89.8,113.5L92.2,115.3L94.6,116.7L97,117.6L99.4,118L101.8,117.9L104.1,117.2L106.5,116.1L108.9,114.5L111.3,112.4L113.7,109.9L116.1,107L118.5,103.7L120.9,100L123.3,96.1L125.7,91.9L128.1,87.5L130.4,82.9L132.8,78.3L135.2,73.5L137.6,68.8L140,64.2L142.4,59.6L144.8,55.3L147.2,51.1L149.6,47.2L152,43.6L154.4,40.4L156.8,37.5L159.1,35.1L161.5,33.1L163.9,31.6L166.3,30.6L168.7,30.1L171.1,30.1L173.5,30.5L175.9,31.5L178.3,33L180.7,35L183.1,37.4L185.5,40.2L187.8,43.4L190.2,46.9L192.6,50.8L195,55L197.4,59.3L199.8,63.8L202.2,68.5L204.6,73.2L207,77.9L209.4,82.6L211.8,87.2L214.2,91.6L216.5,95.8L218.9,99.8L221.3,103.4L223.7,106.8L226.1,109.7L228.5,112.3L230.9,114.4L233.3,116L235.7,117.2L238.1,117.8L240.5,118L242.9,117.6L245.2,116.8L247.6,115.4L250,113.6L252.4,111.3L254.8,108.6L257.2,105.5L259.6,102L262,98.3L264.4,94.2L266.8,89.9L269.2,85.4L271.6,80.8L273.9,76.1L276.3,71.4L278.7,66.7L281.1,62.1L283.5,57.6L285.9,53.3L288.3,49.3L290.7,45.5L293.1,42.1L295.5,39L297.9,36.4L300.3,34.1L302.6,32.4L305,31.1L307.4,30.3L309.8,30L312.2,30.2L314.6,30.9L317,32.2" stroke-width="2.4"/><path d="M30,74L32.4,69.3L34.8,64.6L37.2,60.1L39.6,55.7L42,51.5L44.4,47.6L46.7,44L49.1,40.7L51.5,37.8L53.9,35.3L56.3,33.3L58.7,31.7L61.1,30.7L63.5,30.1L65.9,30L68.3,30.5L70.7,31.4L73,32.8L75.4,34.7L77.8,37.1L80.2,39.9L82.6,43.1L85,46.6L87.4,50.4L89.8,54.5L92.2,58.9L94.6,63.4L97,68L99.4,72.7L101.8,77.5L104.1,82.1L106.5,86.7L108.9,91.2L111.3,95.4L113.7,99.4L116.1,103.1L118.5,106.5L120.9,109.5L123.3,112L125.7,114.2L128.1,115.9L130.4,117.1L132.8,117.8L135.2,118L137.6,117.7L140,116.9L142.4,115.6L144.8,113.8L147.2,111.6L149.6,108.9L152,105.8L154.4,102.4L156.8,98.6L159.1,94.6L161.5,90.3L163.9,85.8L166.3,81.2L168.7,76.5L171.1,71.8L173.5,67.1L175.9,62.5L178.3,58L180.7,53.7L183.1,49.7L185.5,45.9L187.8,42.4L190.2,39.3L192.6,36.6L195,34.3L197.4,32.5L199.8,31.2L202.2,30.3L204.6,30L207,30.2L209.4,30.8L211.8,32L214.2,33.7L216.5,35.8L218.9,38.3L221.3,41.3L223.7,44.6L226.1,48.3L228.5,52.3L230.9,56.5L233.3,61L235.7,65.5L238.1,70.2L240.5,74.9L242.9,79.6L245.2,84.3L247.6,88.8L250,93.2L252.4,97.3L254.8,101.1L257.2,104.7L259.6,107.9L262,110.7L264.4,113.1L266.8,115L269.2,116.5L271.6,117.5L273.9,118L276.3,117.9L278.7,117.4L281.1,116.3L283.5,114.8L285.9,112.8L288.3,110.4L290.7,107.5L293.1,104.3L295.5,100.7L297.9,96.8L300.3,92.6L302.6,88.3L305,83.7L307.4,79.1L309.8,74.3L312.2,69.6L314.6,65L317,60.4" stroke-width="2.4" stroke-dasharray="6 4"/><path d="M170,30L170,18" stroke-width="0.9"/><path d="M205,30L205,18" stroke-width="0.9"/><path d="M170,20L200,20" stroke-width="1.4"/><path d="M205,20L200,22.5L200,17.5Z" fill="currentColor" stroke="none"/><text x="187.5" y="14" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">late by T/4</text><circle cx="170" cy="30" r="3" fill="currentColor" stroke="none"/><circle cx="205" cy="30" r="3" fill="currentColor" stroke="none"/><text x="36" y="142" font-size="11" text-anchor="start" fill="currentColor" stroke="none">full: φ = 0</text><text x="330" y="142" font-size="11" text-anchor="end" fill="currentColor" stroke="none">dashed: φ = −π/2</text>
</svg>
<figcaption>Same size, same period. The dashed swing is a quarter period late.</figcaption>
</figure>

Start the clock at another moment and the same swing needs one more number:

:::formula General form of SHM
$$x=A\cos(\omega t+\phi)$$
:::

The whole bracket ωt + φ is the **[[phase]]**: it says which part of the swing we are in. Its value at t = 0, φ, is the **[[phase constant|phase-constant]]**.

```ng-graph
id: shm-graph
title: Three numbers make a swing
x: time (s) | 0 | 4
y: x (cm) | -10 | 10
curve: your swing | A*cos(2*pi*x/T+f*pi)
curve: A = 5, T = 2, no shift | 5*cos(2*pi*x/2)
slider: A | amplitude (cm) | 1 | 10 | 1 | 5
slider: T | period (s) | 1 | 4 | 0.5 | 2
slider: f | shift (in π) | -1 | 1 | 0.25 | -0.5
note: Change one slider at a time. A stretches the curve upwards, T sideways, the phase constant only pushes it to and fro along the time axis.
```

```ng-explain
id: phase-check
prompt: Two children on equal swings are always at opposite ends. What is the phase difference? What is it if they swing together?
lines: 2
answer: π (half a round) when they are always opposite, 0 when they swing together.
```

**In one breath:** A: how wide. ω: how quick. φ: where it starts.

## The start fixes A and φ

<figure class="fig" id="start">
<svg viewBox="0 0 340 184" role="img" aria-label="Four ways to start and their phase constants, as points on a circle" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="92" cy="92" r="58" stroke-width="1.6"/><path d="M16,92L170,92" stroke-width="1"/><path d="M92,20L92,164" stroke-width="1"/><circle cx="150" cy="92" r="5" fill="#E0B400" stroke="none"/><circle cx="92" cy="34" r="5" fill="currentColor" stroke="none"/><circle cx="34" cy="92" r="5" fill="#E0B400" stroke="none"/><circle cx="92" cy="150" r="5" fill="currentColor" stroke="none"/><text x="158" y="86" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">1</text><text x="100" y="28" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">2</text><text x="20" y="86" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">3</text><text x="100" y="164" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">4</text><path d="M115.6,87.8L115.5,87.1L115.4,86.5L115.2,85.8L115,85.1L114.8,84.5L114.6,83.8L114.3,83.1L114,82.5L113.8,81.9L113.4,81.2L113.1,80.6L112.8,80L112.4,79.4L112.1,78.8L111.7,78.2L111.3,77.7L110.8,77.1L110.4,76.6L109.9,76L109.5,75.5L109,75L108.5,74.5L108,74.1L107.4,73.6L106.9,73.2L106.3,72.7L105.8,72.3L105.2,71.9L104.6,71.6L104,71.2" stroke-width="1.4"/><path d="M105,71.8L105,71.8" stroke-width="1.4"/><path d="M99.6,69.2L106.3,69.1L103.7,74.5Z" fill="currentColor" stroke="none"/><text x="186" y="38" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">1  at +A, at rest</text><text x="200" y="53" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">φ = 0</text><text x="186" y="74" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">2  at home, going left</text><text x="200" y="89" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">φ = π/2</text><text x="186" y="110" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">3  at −A, at rest</text><text x="200" y="125" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">φ = π</text><text x="186" y="146" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">4  at home, going right</text><text x="200" y="161" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">φ = −π/2</text>
</svg>
<figcaption>Think of the phase as an angle on a circle: four starts, four values.</figcaption>
</figure>

ω belongs to the spring and the block. **A and φ belong to you**: they follow from where and how fast you let go. Take x₀ and v₀ at t = 0 (the formula for v has its own section below):

$$x_0=A\cos\phi$$

$$v_0=-\omega A\sin\phi$$

Square and add, and the angle drops out:

:::formula Amplitude from the start
$$A=\sqrt{x_0^2+\left(\frac{v_0}{\omega}\right)^2}$$

$$\tan\phi=-\frac{v_0}{\omega x_0}$$
:::

```ng-explain
id: start-check
prompt: A block starts at x₀ = 3 cm with v₀ = −40 cm/s, and ω = 10 rad/s. Find A. In which quarter of the circle does φ lie?
lines: 3
answer: v₀/ω = −4 cm, so A = √(9 + 16) = 5 cm. cos φ = 0.6 and sin φ = +0.8: first quarter, φ = 53°. It is right of home and moving left.
```

:::tip Two angles have the same tangent
Always check the **signs** of x₀ and v₀ before you write down φ.
:::

**In one breath:** Start here, this fast: that fixes A and φ.

## Sine or cosine?

Both are right. A sine is a cosine that is a quarter period late:

$$\sin\omega t=\cos\left(\omega t-\tfrac\pi2\right)$$

- Starts at the **end**, at rest: write **cos**.
- Starts at **home**, moving to plus: write **sin**.

A **mixture** of the two, with the same ω, is again one single SHM:

<figure class="fig" id="combine">
<svg viewBox="0 0 340 144" role="img" aria-label="Two swings with amplitudes 4 and 3, a quarter apart, add like the sides of a right triangle to 5" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,120L160,120L160,30" stroke-width="1.2"/><path d="M40,120L153,120" stroke-width="2.4"/><path d="M160,120L153,123.5L153,116.5Z" fill="currentColor" stroke="none"/><path d="M160,120L160,37" stroke-width="2.4"/><path d="M160,30L163.5,37L156.5,37Z" fill="currentColor" stroke="none"/><path d="M40,120L154.4,34.2" stroke-width="2.8" stroke="#E0B400"/><path d="M160,30L156.5,37L152.3,31.4Z" fill="#E0B400" stroke="none"/><path d="M74,120L74,119.3L74,118.5L73.9,117.8L73.9,117.1L73.8,116.4L73.7,115.6L73.6,114.9L73.5,114.2L73.4,113.5L73.2,112.8L73.1,112L72.9,111.3L72.7,110.6L72.5,109.9L72.3,109.2L72,108.5L71.8,107.9L71.5,107.2L71.2,106.5L70.9,105.8L70.6,105.2L70.3,104.5L69.9,103.9L69.6,103.2L69.2,102.6L68.8,102L68.4,101.4L68,100.8L67.6,100.2L67.2,99.6" stroke-width="1.4"/><text x="80" y="112" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">φ</text><text x="100" y="136" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a = 4</text><text x="168" y="80" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">b = 3</text><text x="88" y="66" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">D = 5</text><text x="214" y="50" font-size="11" text-anchor="start" fill="currentColor" stroke="none">4 sin ωt + 3 cos ωt</text><text x="214" y="76" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">= 5 sin (ωt + φ)</text><text x="214" y="102" font-size="11" text-anchor="start" fill="currentColor" stroke="none">tan φ = 3/4</text>
</svg>
<figcaption>The two amplitudes add like the sides of a right triangle.</figcaption>
</figure>

:::formula Sine and cosine together
$$a\sin\omega t+b\cos\omega t=D\sin(\omega t+\phi)$$

$$D=\sqrt{a^2+b^2},\quad\tan\phi=\frac ba$$
:::

```ng-fill
id: mix-fill
title: One swing instead of two
cols: Mixture | Amplitude
row: 3 sin ωt + 4 cos ωt | [[5]]
row: 5 sin ωt + 12 cos ωt | [[13]]
row: sin ωt − cos ωt | [[√2]]
row: 8 sin ωt + 6 cos ωt | [[10]]
```

**In one breath:** End: cos. Home: sin. Mixture: still one SHM.

## Does this function repeat?

sin ωt and cos ωt have the period 2π/ω. A larger number in front of t means a shorter period: sin 3ωt repeats after 2π/(3ω).

A **sum** repeats when all its parts are back together. In sin ωt + cos 2ωt the first part needs 2π/ω; by then the second has done exactly two rounds. So T = 2π/ω.

:::tip A square halves the period
sin² ωt = ½ − ½ cos 2ωt. It swings about **½**, with the period **π/ω**.
:::

```ng-fill
id: func-fill
title: SHM, only periodic, or neither?
cols: Function | Kind | Period
row: 3 cos (2ωt − π/4) | [[SHM]] | [[π/ω]]
row: sin ωt + sin 2ωt | [[periodic]] | [[2π/ω]]
row: cos² ωt | [[SHM about ½]] | [[π/ω]]
row: e<sup>−ωt</sup> | [[neither]] | [[none]]
row: 1 + ωt | [[neither]] | [[none]]
```

<aside class="side-note"><b>Side note:</b> Joseph Fourier showed that every periodic motion, even the jagged trace of a heart, is a sum of sines and cosines. That is why this one simple motion is worth a whole chapter.</aside>

**In one breath:** The sum repeats when its slowest part does and the others fit in.

## The shadow of a wheel

<figure class="fig" id="wheel">
<svg viewBox="0 0 340 202" role="img" aria-label="A peg P on a turning wheel and its shadow P dash on a line below: x is A cos omega t" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="92" cy="82" r="56" stroke-width="1.6"/><path d="M18,82L170,82" stroke-width="1"/><path d="M92,82L128,39.1" stroke-width="1.6"/><circle cx="128" cy="39.1" r="6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="none"/><circle cx="128" cy="39.1" r="6" stroke-width="1.4"/><text x="137" y="35.1" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P</text><path d="M110,82L110,81.5L110,81L109.9,80.4L109.9,79.9L109.8,79.4L109.7,78.9L109.6,78.4L109.5,77.8L109.4,77.3L109.2,76.8L109.1,76.3L108.9,75.8L108.7,75.4L108.5,74.9L108.3,74.4L108.1,73.9L107.8,73.5L107.6,73L107.3,72.6L107,72.1L106.7,71.7L106.4,71.3L106.1,70.8L105.8,70.4L105.4,70L105.1,69.6L104.7,69.3L104.4,68.9L104,68.6L103.6,68.2" stroke-width="1.4"/><text x="114" y="75" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">ωt</text><path d="M128,46.1L128,170" stroke-width="1" stroke-dasharray="3 3"/><path d="M26,176L160,176" stroke-width="2"/><path d="M92,170L92,182" stroke-width="1.4"/><path d="M92,166L121,166" stroke-width="2.4" stroke="#E0B400"/><path d="M128,166L121,169.5L121,162.5Z" fill="#E0B400" stroke="none"/><circle cx="128" cy="176" r="4.5" fill="currentColor" stroke="none"/><text x="110" y="161" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="136" y="190" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P′</text><text x="92" y="196" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">home</text><path d="M80.5,17L79,17.3L77.5,17.6L76,18L74.5,18.3L73.1,18.8L71.6,19.2L70.1,19.7L68.7,20.2L67.3,20.8L65.9,21.4L64.5,22L63.1,22.7L61.7,23.4L60.3,24.1L59,24.8L57.7,25.6L56.4,26.4L55.1,27.3L53.8,28.2L52.6,29.1L51.4,30L50.2,31L49,31.9L47.8,33L46.7,34L45.6,35.1L44.5,36.2L43.5,37.3L42.4,38.4L41.4,39.6" stroke-width="1.4"/><path d="M43,37.8L41,40.4" stroke-width="1.4"/><path d="M37.3,45.1L38.6,38.5L43.3,42.2Z" fill="currentColor" stroke="none"/><text x="196" y="44" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P goes round</text><text x="196" y="60" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">at a steady ω.</text><text x="196" y="92" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Its shadow P′</text><text x="196" y="108" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">goes to and fro:</text><text x="196" y="132" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">x = A cos ωt</text>
</svg>
<figcaption>A peg goes round. Light from above: its shadow makes an SHM.</figcaption>
</figure>

Fix a peg to a turning wheel and look at its **shadow**. The peg goes round steadily; the shadow is quick in the middle, slow at the ends, and turns.

Radius A, angle ωt: the shadow stands at A cos ωt. That **is** an SHM. The circle is called the **[[reference circle|reference-circle]]**, and the phase ωt + φ is simply the **angle** of the peg.

:::formula Circle and swing
SHM is the [[projection]] of uniform circular motion on a diameter

radius = amplitude, angle = phase
:::

```ng-video
id: video-wheel
title: 1D10.50 Simple Harmonic Motion and Uniform Circular Motion
youtube: https://www.youtube.com/watch?v=J2gpEgjy1qg
channel: Brown Physics Demos
note: Then draw the wheel with the peg at 0°, 45°, 90°, 135° and 180°, and its shadow below each time.
```

```ng-explain
id: wheel-check
prompt: The peg moves at a constant speed. Why does the shadow stand still for a moment at each end?
lines: 2
answer: There the peg moves straight along the line of sight (towards the light or away from it). Nothing of its velocity lies along the diameter.
```

**In one breath:** Look at a steady circle from the side: SHM.

## From the circle to the equation

<figure class="fig" id="circles">
<svg viewBox="0 0 340 162" role="img" aria-label="Two reference circles: one starts at 60 degrees and turns anticlockwise, one starts at the top and turns clockwise" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="84" cy="64" r="46" stroke-width="1.6"/><path d="M26,64L142,64" stroke-width="1"/><path d="M84,8L84,120" stroke-width="1"/><path d="M84,64L107,24.2" stroke-width="2"/><circle cx="107" cy="24.2" r="5" class="uf" fill="currentColor" fill-opacity="0.7" stroke="none"/><circle cx="107" cy="24.2" r="5" stroke-width="1.4"/><path d="M100.7,12.6L99.9,12.4L99.1,12.2L98.3,11.9L97.6,11.7L96.8,11.5L96,11.3L95.2,11.2L94.4,11L93.6,10.9L92.8,10.7L92,10.6L91.1,10.5L90.3,10.4L89.5,10.3L88.7,10.2L87.9,10.1L87.1,10.1L86.3,10L85.4,10L84.6,10L83.8,10L83,10L82.2,10L81.4,10.1L80.5,10.1L79.7,10.2L78.9,10.2L78.1,10.3L77.3,10.4L76.5,10.5" stroke-width="1.4"/><path d="M77.4,10.4L75,10.9" stroke-width="1.4"/><path d="M69.1,12.1L74.4,8L75.6,13.8Z" fill="currentColor" stroke="none"/><circle cx="252" cy="64" r="46" stroke-width="1.6"/><path d="M194,64L310,64" stroke-width="1"/><path d="M252,8L252,120" stroke-width="1"/><path d="M252,64L252,18" stroke-width="2"/><circle cx="252" cy="18" r="5" class="uf" fill="currentColor" fill-opacity="0.7" stroke="none"/><circle cx="252" cy="18" r="5" stroke-width="1.4"/><path d="M263.2,11.2L264,11.4L264.8,11.5L265.6,11.7L266.4,12L267.2,12.2L268,12.4L268.7,12.7L269.5,12.9L270.3,13.2L271.1,13.5L271.8,13.8L272.6,14.1L273.3,14.4L274.1,14.7L274.8,15.1L275.6,15.4L276.3,15.8L277,16.1L277.7,16.5L278.5,16.9L279.2,17.3L279.9,17.7L280.6,18.2L281.3,18.6L281.9,19.1L282.6,19.5L283.3,20L283.9,20.5L284.6,20.9L285.2,21.4" stroke-width="1.4"/><path d="M284.5,20.9L286.4,22.5" stroke-width="1.4"/><path d="M290.8,26.5L284.4,24.8L288.3,20.3Z" fill="currentColor" stroke="none"/><path d="M100,64L100,63.4L100,62.9L99.9,62.3L99.8,61.8L99.8,61.2L99.7,60.7L99.5,60.1L99.4,59.6L99.2,59.1L99,58.5L98.8,58L98.6,57.5L98.4,57L98.1,56.5L97.9,56L97.6,55.5L97.3,55.1L96.9,54.6L96.6,54.1L96.3,53.7L95.9,53.3L95.5,52.9L95.1,52.5L94.7,52.1L94.3,51.7L93.9,51.4L93.4,51.1L92.9,50.7L92.5,50.4L92,50.1" stroke-width="1.4"/><text x="103" y="58" font-size="11" text-anchor="start" fill="currentColor" stroke="none">π/3</text><text x="84" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">A = 3 cm, T = 2 s</text><text x="252" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">A = 2 cm, T = 8 s</text><text x="84" y="154" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x = 3 cos (πt + π/3)</text><text x="252" y="154" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x = 2 cos (π/2 − πt/4)</text>
</svg>
<figcaption>Read four things: radius, period, starting angle, sense of turning.</figcaption>
</figure>

1. Radius → A.
2. Period → ω = 2π/T.
3. Angle with +x at t = 0 → φ.
4. Anticlockwise: plus ωt. Clockwise: minus ωt.

The clockwise circle on the right starts at the top: x = 2 cos (π/2 − πt/4) = 2 sin (πt/4).

```ng-numerical
id: circ-num
title: Where is the shadow?
question: A peg on a circle of radius {{A}} cm goes round anticlockwise once in {{T}} s. At t = 0 it is on the positive x-axis. Where is its shadow on the x-axis after {{t}} s?
var: A | 4 | 12 | 1
var: T | 6 | 12 | 2
var: t | 0.5 | 2.5 | 0.5
answer: A*cos(2*pi*t/T)
unit: cm
dp: 2
tol: 3
step: Angle: $\omega t=\dfrac{2\pi}{ {{T}} }\times{{t}}={{2*pi*t/T:3}}$ rad $={{360*t/T:0}}°$
step: $x={{A}}\cos({{360*t/T:0}}°)=$ **{{A*cos(2*pi*t/T):2}} cm**
```

:::tip Calculator in radian mode
ωt comes out in **radians**. In degree mode every x is wrong.
:::

**In one breath:** Radius, period, start, sense: the equation is written.

## Half the way is not half the time

<figure class="fig" id="half">
<svg viewBox="0 0 340 168" role="img" aria-label="On the circle half the way out is only 30 degrees, the second half is 60 degrees" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="96" cy="86" r="66" stroke-width="1.6"/><path d="M18,86L178,86" stroke-width="1"/><path d="M96,12L96,160" stroke-width="1"/><path d="M96,86L129,28.8L126,27.2L122.8,25.7L119.7,24.4L116.4,23.2L113.1,22.2L109.7,21.4L106.3,20.8L102.9,20.4L99.5,20.1L96,20Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M96,86L129,28.8" stroke-width="1.6"/><path d="M129,28.8L129,86" stroke-width="1" stroke-dasharray="3 3"/><circle cx="96" cy="20" r="4.5" fill="currentColor" stroke="none"/><circle cx="129" cy="28.8" r="4.5" fill="currentColor" stroke="none"/><circle cx="162" cy="86" r="4.5" fill="currentColor" stroke="none"/><path d="M96,98L122,98" stroke-width="2.4" stroke="#E0B400"/><path d="M129,98L122,101.5L122,94.5Z" fill="#E0B400" stroke="none"/><text x="113" y="114" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A/2</text><text x="109" y="40" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">30°</text><text x="122" y="72" font-size="11" text-anchor="start" fill="currentColor" stroke="none">60°</text><text x="196" y="48" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">first half of the way:</text><text x="196" y="64" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">30° = T/12</text><text x="196" y="96" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">second half:</text><text x="196" y="112" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">60° = T/6</text>
</svg>
<figcaption>Half the way out is only 30° of the circle.</figcaption>
</figure>

From home to A takes T/4, a turn of 90°. But the point **A/2** is reached after only **30°**, because sin 30° = ½.

So the first half of the way takes **T/12**, the second half T/6, twice as long. Near home the body is fast, near the end slow. Puzzle 3: 0.3 s in all, but **0.1 s** for the first half.

```ng-explain
id: half-check
prompt: A swing has T = 2.4 s. How long does it take from −A/2 to +A/2? And from A/2 out to A and back to A/2?
lines: 2
answer: 60° of the circle, 2.4/6 = 0.4 s. The second trip is 120°, 0.8 s. It is as wide, but takes twice as long.
```

**In one breath:** Equal angles, not equal ways, take equal times.

## How fast is it?

<figure class="fig" id="vproj">
<svg viewBox="0 0 340 180" role="img" aria-label="The velocity of P along the tangent and its projection on the diameter" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="104" cy="108" r="62" stroke-width="1.6"/><path d="M22,108L190,108" stroke-width="1"/><path d="M104,108L143.9,60.5" stroke-width="1.4"/><circle cx="143.9" cy="60.5" r="4.5" fill="currentColor" stroke="none"/><path d="M143.9,60.5L101.7,25.2" stroke-width="2.4"/><path d="M96.4,20.7L104,22.5L99.5,27.8Z" fill="currentColor" stroke="none"/><text x="102.4" y="14.7" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">ωA</text><path d="M143.9,60.5L103.4,60.5" stroke-width="2.4" stroke-dasharray="5 3"/><path d="M96.4,60.5L103.4,57L103.4,64Z" fill="currentColor" stroke="none"/><text x="92.4" y="73.5" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><path d="M96.4,20.7L96.4,60.5" stroke-width="0.9" stroke-dasharray="2 3"/><path d="M122,108L122,107.5L122,107L121.9,106.4L121.9,105.9L121.8,105.4L121.7,104.9L121.6,104.4L121.5,103.8L121.4,103.3L121.2,102.8L121.1,102.3L120.9,101.8L120.7,101.4L120.5,100.9L120.3,100.4L120.1,99.9L119.8,99.5L119.6,99L119.3,98.6L119,98.1L118.7,97.7L118.4,97.3L118.1,96.8L117.8,96.4L117.4,96L117.1,95.6L116.7,95.3L116.4,94.9L116,94.6L115.6,94.2" stroke-width="1.4"/><text x="126" y="101" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">ωt</text><path d="M143.9,60.5L143.9,108" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M104,118L136.9,118" stroke-width="2.4" stroke="#E0B400"/><path d="M143.9,118L136.9,121.5L136.9,114.5Z" fill="#E0B400" stroke="none"/><text x="124" y="133" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="214" y="78" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">P moves along the</text><text x="214" y="93" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">tangent with ωA.</text><text x="214" y="118" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">Its part along x:</text><text x="214" y="140" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">v = −ωA sin ωt</text>
</svg>
<figcaption>The peg runs along the tangent with speed ωA. The shadow has only the part along x.</figcaption>
</figure>

The peg has the speed ωA. Its part along the diameter is the velocity of the shadow:

:::formula Velocity in SHM
$$v=-\omega A\sin(\omega t+\phi)$$

$$v_\text{max}=\omega A\ \text{ at home}$$
:::

Calculus gives the same at once: v = dx/dt.

Test swing: ω = 10 rad/s, A = 0.10 m, so v<sub>max</sub> = **1 m/s**.

```ng-numerical
id: vmax-num
title: The piston of an engine
question: A piston moves {{s}} cm from its top to its lowest point and makes {{N}} full strokes a minute. Take it as SHM. What is its highest speed?
var: s | 8 | 20 | 2
var: N | 1200 | 3000 | 300
answer: 2*pi*N/60*s/200
unit: m/s
dp: 1
tol: 2
step: Amplitude is **half** the way: $A={{s/2}}$ cm $={{s/200}}$ m
step: $\omega=\dfrac{2\pi\times{{N}} }{60}={{2*pi*N/60:0}}$ rad/s
step: $v_\text{max}=\omega A=$ **{{2*pi*N/60*s/200:1}} m/s**
```

**In one breath:** v is the peg’s speed ωA, seen from the side.

## Speed at a place

<figure class="fig" id="speed">
<svg viewBox="0 0 340 154" role="img" aria-label="Speed against place: half an ellipse, largest at home, zero at the ends; at 0.6 A it is still 80 per cent" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M170,120L170,20" stroke-width="1.3"/><path d="M170,14L173,20L167,20Z" fill="currentColor" stroke="none"/><path d="M170,120L328,120" stroke-width="1.3"/><path d="M334,120L328,123L328,117Z" fill="currentColor" stroke="none"/><text x="334" y="134" font-size="11" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="177" y="21" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">speed</text><path d="M20,120L170,120" stroke-width="1.3"/><path d="M40,120L42.2,104L44.3,97.5L46.5,92.5L48.7,88.4L50.8,84.8L53,81.6L55.2,78.8L57.3,76.1L59.5,73.6L61.7,71.4L63.8,69.2L66,67.2L68.2,65.3L70.3,63.5L72.5,61.8L74.7,60.2L76.8,58.6L79,57.2L81.2,55.8L83.3,54.4L85.5,53.1L87.7,51.9L89.8,50.7L92,49.6L94.2,48.5L96.3,47.5L98.5,46.5L100.7,45.6L102.8,44.7L105,43.8L107.2,43L109.3,42.2L111.5,41.4L113.7,40.7L115.8,40L118,39.3L120.2,38.7L122.3,38.1L124.5,37.6L126.7,37L128.8,36.5L131,36.1L133.2,35.6L135.3,35.2L137.5,34.8L139.7,34.4L141.8,34.1L144,33.8L146.2,33.5L148.3,33.2L150.5,33L152.7,32.8L154.8,32.6L157,32.4L159.2,32.3L161.3,32.2L163.5,32.1L165.7,32L167.8,32L170,32L172.2,32L174.3,32L176.5,32.1L178.7,32.2L180.8,32.3L183,32.4L185.2,32.6L187.3,32.8L189.5,33L191.7,33.2L193.8,33.5L196,33.8L198.2,34.1L200.3,34.4L202.5,34.8L204.7,35.2L206.8,35.6L209,36.1L211.2,36.5L213.3,37L215.5,37.6L217.7,38.1L219.8,38.7L222,39.3L224.2,40L226.3,40.7L228.5,41.4L230.7,42.2L232.8,43L235,43.8L237.2,44.7L239.3,45.6L241.5,46.5L243.7,47.5L245.8,48.5L248,49.6L250.2,50.7L252.3,51.9L254.5,53.1L256.7,54.4L258.8,55.8L261,57.2L263.2,58.6L265.3,60.2L267.5,61.8L269.7,63.5L271.8,65.3L274,67.2L276.2,69.2L278.3,71.4L280.5,73.6L282.7,76.1L284.8,78.8L287,81.6L289.2,84.8L291.3,88.4L293.5,92.5L295.7,97.5L297.8,104L300,120" stroke-width="2.6"/><path d="M248,120L248,49.6" stroke-width="1" stroke-dasharray="3 3"/><path d="M170,49.6L248,49.6" stroke-width="1" stroke-dasharray="3 3"/><path d="M170,132L241,132" stroke-width="2.4" stroke="#E0B400"/><path d="M248,132L241,135.5L241,128.5Z" fill="#E0B400" stroke="none"/><circle cx="248" cy="49.6" r="4" fill="currentColor" stroke="none"/><text x="254" y="43.6" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">80 %</text><text x="248" y="148" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">0.6 A</text><text x="300" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="40" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−A</text><text x="164" y="28" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">ωA</text>
</svg>
<figcaption>At 0.6 A it still has 80 % of its top speed. It loses the rest close to the end.</figcaption>
</figure>

Often you know the **place**, not the time. Since cos² + sin² = 1:

:::formula Speed at the displacement x
$$v=\pm\omega\sqrt{A^2-x^2}$$
:::

Two signs: it passes every place twice, once going out and once coming back.

```ng-numerical
id: vx-num
title: Passing a mark
question: A block swings with A = {{A}} cm and T = {{T}} s. How fast does it pass the point {{x}} cm from home?
var: A | 10 | 20 | 2
var: T | 0.5 | 2 | 0.5
var: x | 2 | 8 | 2
answer: 2*pi/T*sqrt(A^2-x^2)
unit: cm/s
dp: 1
tol: 2
step: $\omega=\dfrac{2\pi}{ {{T}} }={{2*pi/T:2}}$ rad/s
step: $\sqrt{A^2-x^2}=\sqrt{ {{A^2}}-{{x^2}} }={{sqrt(A^2-x^2):2}}$ cm
step: $v=$ **{{2*pi/T*sqrt(A^2-x^2):1}} cm/s**
```

**In one breath:** v = ω√(A² − x²): place in, speed out.

## The signature: a = −ω²x

<figure class="fig" id="acc">
<svg viewBox="0 0 340 158" role="img" aria-label="Acceleration against displacement: a straight line through home that falls to the right, slope minus omega squared" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,82L316,82" stroke-width="1.3"/><path d="M322,82L316,85L316,79Z" fill="currentColor" stroke="none"/><path d="M170,152L170,20" stroke-width="1.3"/><path d="M170,14L173,20L167,20Z" fill="currentColor" stroke="none"/><text x="322" y="98" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="178" y="22" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">a</text><path d="M60,26L280,138" stroke-width="2.8"/><circle cx="280" cy="138" r="4" fill="currentColor" stroke="none"/><circle cx="60" cy="26" r="4" fill="currentColor" stroke="none"/><path d="M280,82L280,138" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M60,82L60,26" stroke-width="0.9" stroke-dasharray="3 3"/><text x="280" y="76" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="60" y="98" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−A</text><path d="M170,82L229,82" stroke-width="2.4" stroke="#E0B400"/><path d="M236,82L229,85.5L229,78.5Z" fill="#E0B400" stroke="none"/><path d="M236,82L236,108.6" stroke-width="2"/><path d="M236,115.6L232.5,108.6L239.5,108.6Z" fill="currentColor" stroke="none"/><text x="244" y="104" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">−ω²x</text><text x="64" y="140" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">slope −ω²</text>
</svg>
<figcaption>A straight line through home, falling to the right. Only SHM has it.</figcaption>
</figure>

The peg’s acceleration ω²A points to the centre. Its part along the diameter:

:::formula Acceleration in SHM
$$a=-\omega^2A\cos(\omega t+\phi)$$

$$a=-\omega^2x$$

$$a_\text{max}=\omega^2A\ \text{ at the ends}$$
:::

Always **towards home**, always **in step with x**. This one line is the signature of SHM.

Test swing: a<sub>max</sub> = 10² × 0.10 = **10 m/s²**, just as 20 N on 2 kg demand.

```ng-derive
id: derive-va
title: From the circle to x, v and a
prompt: Show that the projection of uniform circular motion on a diameter is an SHM. Find its velocity and acceleration, and show that a = −ω²x. Draw the circle first.
time: 9
check: Circle of radius A, angle $\omega t+\phi$, foot of the perpendicular on the diameter | 1
check: $x=A\cos(\omega t+\phi)$, so it is an SHM | 1
check: Part of the tangential speed $\omega A$: $v=-\omega A\sin(\omega t+\phi)$ | 1
check: Part of the central acceleration $\omega^2A$: $a=-\omega^2A\cos(\omega t+\phi)$ | 1
check: So $a=-\omega^2x$: towards the centre and in step with x | 1
```

```ng-numerical
id: amax-num
title: A loudspeaker
question: The cone of a loudspeaker swings with an amplitude of {{A}} mm at {{f}} Hz. What is its largest acceleration, in multiples of g = 9.8 m s⁻²?
var: A | 0.5 | 2 | 0.5
var: f | 50 | 200 | 25
answer: (2*pi*f)^2*A/1000/9.8
unit: g
dp: 0
tol: 3
step: $\omega=2\pi\times{{f}}={{2*pi*f:0}}$ rad/s
step: $\omega^2A={{(2*pi*f)^2*A/1000:0}}$ m s⁻²
step: Divide by 9.8: **{{(2*pi*f)^2*A/1000/9.8:0}} g**
```

**In one breath:** a = −ω²x: home, and in step with x.

## Three curves, one swing

<figure class="fig" id="three">
<svg viewBox="0 0 340 222" role="img" aria-label="x, v and a against time one below the other: v is a quarter ahead of x, a is upside down to x" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,68L40,13" stroke-width="1.2"/><path d="M40,8L42.5,13L37.5,13Z" fill="currentColor" stroke="none"/><path d="M40,40L329,40" stroke-width="1.2"/><path d="M334,40L329,42.5L329,37.5Z" fill="currentColor" stroke="none"/><path d="M40,16L42.4,16.1L44.7,16.6L47.1,17.2L49.4,18.2L51.8,19.4L54.1,20.8L56.5,22.5L58.9,24.3L61.2,26.4L63.6,28.5L65.9,30.9L68.3,33.3L70.6,35.8L73,38.4L75.4,40.9L77.7,43.5L80.1,46L82.4,48.5L84.8,50.8L87.2,53.1L89.5,55.2L91.9,57.1L94.2,58.8L96.6,60.3L98.9,61.5L101.3,62.5L103.7,63.3L106,63.8L108.4,64L110.7,63.9L113.1,63.6L115.4,63L117.8,62.1L120.2,61L122.5,59.6L124.9,58L127.2,56.2L129.6,54.2L131.9,52.1L134.3,49.8L136.7,47.4L139,44.9L141.4,42.3L143.7,39.7L146.1,37.2L148.4,34.6L150.8,32.2L153.2,29.8L155.5,27.5L157.9,25.4L160.2,23.4L162.6,21.7L164.9,20.1L167.3,18.8L169.7,17.7L172,16.9L174.4,16.3L176.7,16L179.1,16L181.4,16.3L183.8,16.8L186.2,17.6L188.5,18.7L190.9,20L193.2,21.5L195.6,23.3L198,25.2L200.3,27.4L202.7,29.6L205,32L207.4,34.5L209.7,37L212.1,39.6L214.5,42.1L216.8,44.7L219.2,47.2L221.5,49.6L223.9,51.9L226.2,54.1L228.6,56.1L231,57.9L233.3,59.5L235.7,60.9L238,62L240.4,62.9L242.7,63.6L245.1,63.9L247.5,64L249.8,63.8L252.2,63.3L254.5,62.6L256.9,61.6L259.2,60.4L261.6,58.9L264,57.2L266.3,55.3L268.7,53.2L271,51L273.4,48.7L275.8,46.2L278.1,43.7L280.5,41.1L282.8,38.6L285.2,36L287.5,33.5L289.9,31L292.3,28.7L294.6,26.5L297,24.5L299.3,22.6L301.7,20.9L304,19.5L306.4,18.3L308.8,17.3L311.1,16.6L313.5,16.2L315.8,16L318.2,16.1L320.5,16.5L322.9,17.2" stroke-width="2.5" stroke="#E0B400"/><text x="48" y="16" font-size="11" text-anchor="start" fill="currentColor" stroke="none"></text><text x="16" y="44" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M37,16L43,16" stroke-width="1.4"/><text x="35" y="19" font-size="10" text-anchor="end" fill="currentColor" stroke="none">A</text><path d="M40,136L40,81" stroke-width="1.2"/><path d="M40,76L42.5,81L37.5,81Z" fill="currentColor" stroke="none"/><path d="M40,108L329,108" stroke-width="1.2"/><path d="M334,108L329,110.5L329,105.5Z" fill="currentColor" stroke="none"/><path d="M40,108L42.4,110.6L44.7,113.1L47.1,115.6L49.4,118L51.8,120.3L54.1,122.4L56.5,124.4L58.9,126.2L61.2,127.7L63.6,129.1L65.9,130.2L68.3,131L70.6,131.6L73,131.9L75.4,132L77.7,131.7L80.1,131.2L82.4,130.5L84.8,129.4L87.2,128.1L89.5,126.6L91.9,124.9L94.2,123L96.6,120.9L98.9,118.6L101.3,116.2L103.7,113.8L106,111.3L108.4,108.7L110.7,106.1L113.1,103.6L115.4,101.1L117.8,98.6L120.2,96.3L122.5,94.1L124.9,92.1L127.2,90.3L129.6,88.7L131.9,87.2L134.3,86.1L136.7,85.2L139,84.5L141.4,84.1L143.7,84L146.1,84.2L148.4,84.6L150.8,85.3L153.2,86.3L155.5,87.5L157.9,89L160.2,90.6L162.6,92.5L164.9,94.6L167.3,96.8L169.7,99.1L172,101.5L174.4,104.1L176.7,106.6L179.1,109.2L181.4,111.8L183.8,114.3L186.2,116.7L188.5,119.1L190.9,121.3L193.2,123.3L195.6,125.2L198,126.9L200.3,128.4L202.7,129.6L205,130.6L207.4,131.4L209.7,131.8L212.1,132L214.5,131.9L216.8,131.5L219.2,130.9L221.5,130L223.9,128.8L226.2,127.5L228.6,125.8L231,124L233.3,122L235.7,119.8L238,117.5L240.4,115.1L242.7,112.6L245.1,110.1L247.5,107.5L249.8,104.9L252.2,102.4L254.5,99.9L256.9,97.6L259.2,95.3L261.6,93.2L264,91.3L266.3,89.5L268.7,88L271,86.7L273.4,85.6L275.8,84.8L278.1,84.3L280.5,84L282.8,84L285.2,84.3L287.5,84.9L289.9,85.7L292.3,86.8L294.6,88.2L297,89.7L299.3,91.5L301.7,93.4L304,95.6L306.4,97.8L308.8,100.2L311.1,102.7L313.5,105.2L315.8,107.8L318.2,110.4L320.5,112.9L322.9,115.4" stroke-width="2.5"/><text x="48" y="84" font-size="11" text-anchor="start" fill="currentColor" stroke="none"></text><text x="16" y="112" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><path d="M37,84L43,84" stroke-width="1.4"/><text x="35" y="87" font-size="10" text-anchor="end" fill="currentColor" stroke="none">ωA</text><path d="M40,204L40,149" stroke-width="1.2"/><path d="M40,144L42.5,149L37.5,149Z" fill="currentColor" stroke="none"/><path d="M40,176L329,176" stroke-width="1.2"/><path d="M334,176L329,178.5L329,173.5Z" fill="currentColor" stroke="none"/><path d="M40,200L42.4,199.9L44.7,199.4L47.1,198.8L49.4,197.8L51.8,196.6L54.1,195.2L56.5,193.5L58.9,191.7L61.2,189.6L63.6,187.5L65.9,185.1L68.3,182.7L70.6,180.2L73,177.6L75.4,175.1L77.7,172.5L80.1,170L82.4,167.5L84.8,165.2L87.2,162.9L89.5,160.8L91.9,158.9L94.2,157.2L96.6,155.7L98.9,154.5L101.3,153.5L103.7,152.7L106,152.2L108.4,152L110.7,152.1L113.1,152.4L115.4,153L117.8,153.9L120.2,155L122.5,156.4L124.9,158L127.2,159.8L129.6,161.8L131.9,163.9L134.3,166.2L136.7,168.6L139,171.1L141.4,173.7L143.7,176.3L146.1,178.8L148.4,181.4L150.8,183.8L153.2,186.2L155.5,188.5L157.9,190.6L160.2,192.6L162.6,194.3L164.9,195.9L167.3,197.2L169.7,198.3L172,199.1L174.4,199.7L176.7,200L179.1,200L181.4,199.7L183.8,199.2L186.2,198.4L188.5,197.3L190.9,196L193.2,194.5L195.6,192.7L198,190.8L200.3,188.6L202.7,186.4L205,184L207.4,181.5L209.7,179L212.1,176.4L214.5,173.9L216.8,171.3L219.2,168.8L221.5,166.4L223.9,164.1L226.2,161.9L228.6,159.9L231,158.1L233.3,156.5L235.7,155.1L238,154L240.4,153.1L242.7,152.4L245.1,152.1L247.5,152L249.8,152.2L252.2,152.7L254.5,153.4L256.9,154.4L259.2,155.6L261.6,157.1L264,158.8L266.3,160.7L268.7,162.8L271,165L273.4,167.3L275.8,169.8L278.1,172.3L280.5,174.9L282.8,177.4L285.2,180L287.5,182.5L289.9,185L292.3,187.3L294.6,189.5L297,191.5L299.3,193.4L301.7,195.1L304,196.5L306.4,197.7L308.8,198.7L311.1,199.4L313.5,199.8L315.8,200L318.2,199.9L320.5,199.5L322.9,198.8" stroke-width="2.5"/><text x="48" y="152" font-size="11" text-anchor="start" fill="currentColor" stroke="none"></text><text x="16" y="180" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a</text><path d="M37,152L43,152" stroke-width="1.4"/><text x="35" y="155" font-size="10" text-anchor="end" fill="currentColor" stroke="none">ω²A</text><path d="M74.5,14L74.5,206" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M109,14L109,206" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M143.5,14L143.5,206" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M178,14L178,206" stroke-width="0.8" stroke-dasharray="2 4"/><text x="74.5" y="218" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">T/4</text><text x="109" y="218" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">T/2</text><text x="143.5" y="218" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">3T/4</text><text x="178" y="218" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">T</text>
</svg>
<figcaption>Gold: x. Below it v and a at the same moments.</figcaption>
</figure>

- **v is a quarter ahead of x** (phase π/2): v is at its top a quarter period before x is.
- **a is upside down to x** (phase π).
- All three have the same period.

```ng-draw
id: draw-three
title: Draw x, v and a below each other
svg: ref: notes#three
time: 6
```

```ng-video
id: video-graphs
title: Example: Analysing graphs of spring-mass system | Oscillations | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=L4Yzk1Nbqcc
channel: Khan Academy India - English
note: Pause before each answer and decide from the graph alone.
```

```ng-fill
id: signs-fill
title: A swing between P (left) and Q (right). Right is plus.
cols: Where and how | v | a and F
row: at P | [[0]] | [[plus]]
row: at Q | [[0]] | [[minus]]
row: at home, going to P | [[minus]] | [[0]]
row: near Q, going home | [[minus]] | [[minus]]
row: near P, going home | [[plus]] | [[plus]]
row: near P, going to P | [[minus]] | [[plus]]
```

**In one breath:** v leads by a quarter, a is the mirror image.

## Is it simple harmonic? The test

<figure class="fig" id="test">
<svg viewBox="0 0 340 120" role="img" aria-label="Four force graphs: a line falling through home, a line rising, a cubic curve, a peak" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M8,52L80,52" stroke-width="1"/><path d="M44,16L44,88" stroke-width="1"/><path d="M14,22L15.5,23.5L17,25L18.5,26.5L20,28L21.5,29.5L23,31L24.5,32.5L26,34L27.5,35.5L29,37L30.5,38.5L32,40L33.5,41.5L35,43L36.5,44.5L38,46L39.5,47.5L41,49L42.5,50.5L44,52L45.5,53.5L47,55L48.5,56.5L50,58L51.5,59.5L53,61L54.5,62.5L56,64L57.5,65.5L59,67L60.5,68.5L62,70L63.5,71.5L65,73L66.5,74.5L68,76L69.5,77.5L71,79L72.5,80.5L74,82" stroke-width="2.6"/><text x="48" y="24" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">F</text><text x="80" y="48" font-size="10.5" text-anchor="end" fill="currentColor" stroke="none">x</text><circle cx="10" cy="104" r="8" fill="currentColor" stroke="none"/><text x="10" y="108" font-size="10.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">A</text><path d="M92,52L164,52" stroke-width="1"/><path d="M128,16L128,88" stroke-width="1"/><path d="M98,82L99.5,80.5L101,79L102.5,77.5L104,76L105.5,74.5L107,73L108.5,71.5L110,70L111.5,68.5L113,67L114.5,65.5L116,64L117.5,62.5L119,61L120.5,59.5L122,58L123.5,56.5L125,55L126.5,53.5L128,52L129.5,50.5L131,49L132.5,47.5L134,46L135.5,44.5L137,43L138.5,41.5L140,40L141.5,38.5L143,37L144.5,35.5L146,34L147.5,32.5L149,31L150.5,29.5L152,28L153.5,26.5L155,25L156.5,23.5L158,22" stroke-width="2.6"/><text x="132" y="24" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">F</text><text x="164" y="48" font-size="10.5" text-anchor="end" fill="currentColor" stroke="none">x</text><circle cx="94" cy="104" r="8" fill="currentColor" stroke="none"/><text x="94" y="108" font-size="10.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">B</text><path d="M176,52L248,52" stroke-width="1"/><path d="M212,16L212,88" stroke-width="1"/><path d="M182,22L183.5,26.3L185,30.1L186.5,33.6L188,36.6L189.5,39.3L191,41.7L192.5,43.8L194,45.5L195.5,47L197,48.2L198.5,49.3L200,50.1L201.5,50.7L203,51.2L204.5,51.5L206,51.8L207.5,51.9L209,52L210.5,52L212,52L213.5,52L215,52L216.5,52.1L218,52.2L219.5,52.5L221,52.8L222.5,53.3L224,53.9L225.5,54.7L227,55.8L228.5,57L230,58.5L231.5,60.2L233,62.3L234.5,64.7L236,67.4L237.5,70.4L239,73.9L240.5,77.7L242,82" stroke-width="2.6"/><text x="216" y="24" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">F</text><text x="248" y="48" font-size="10.5" text-anchor="end" fill="currentColor" stroke="none">x</text><circle cx="178" cy="104" r="8" fill="currentColor" stroke="none"/><text x="178" y="108" font-size="10.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">C</text><path d="M260,52L332,52" stroke-width="1"/><path d="M296,16L296,88" stroke-width="1"/><path d="M266,82L267.5,80.5L269,79L270.5,77.5L272,76L273.5,74.5L275,73L276.5,71.5L278,70L279.5,68.5L281,67L282.5,65.5L284,64L285.5,62.5L287,61L288.5,59.5L290,58L291.5,56.5L293,55L294.5,53.5L296,52L297.5,53.5L299,55L300.5,56.5L302,58L303.5,59.5L305,61L306.5,62.5L308,64L309.5,65.5L311,67L312.5,68.5L314,70L315.5,71.5L317,73L318.5,74.5L320,76L321.5,77.5L323,79L324.5,80.5L326,82" stroke-width="2.6"/><text x="300" y="24" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">F</text><text x="332" y="48" font-size="10.5" text-anchor="end" fill="currentColor" stroke="none">x</text><circle cx="262" cy="104" r="8" fill="currentColor" stroke="none"/><text x="262" y="108" font-size="10.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">D</text><text x="24" y="108" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">F = −kx</text><text x="108" y="108" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">F = +kx</text><text x="192" y="108" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">−x³</text><text x="276" y="108" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">−|x|</text>
</svg>
<figcaption>Only A passes. In B the body runs away, in C the pull is not in step, D pulls to one side only.</figcaption>
</figure>

Look at the force (or acceleration) as a function of x. SHM needs **both**:

1. a **minus** sign: towards home, on both sides;
2. x to the **first power**: twice as far, twice the pull.

```ng-fill
id: test-fill
title: Which of these is SHM?
cols: Acceleration | SHM?
row: a = −25x | [[yes, ω = 5 rad/s]]
row: a = +4x | [[no: away from home]]
row: a = −9x² | [[no: a square has no sign]]
row: a = −16x³ | [[no: periodic, not SHM]]
```

The bouncing ball fails at once: in the air its acceleration is **g, always the same**. Puzzle 6: periodic, but not simple harmonic.

**In one breath:** Minus sign and first power: both, or it is not SHM.

## Stiffness against mass: the period

Compare Newton’s F = ma = −mω²x with the spring’s F = −kx. So **k = mω²**:

:::formula Period of a mass on a spring
$$\omega=\sqrt{\frac km}$$

$$T=2\pi\sqrt{\frac mk}$$
:::

Stiff means quick. Heavy means slow. Test swing: ω = √(200/2) = 10 rad/s, T = 0.63 s.

```ng-numerical
id: tk-num
title: A car on its springs
question: A small car of {{m}} kg rests on four equal springs of {{k}} kN/m each. How long does one bounce take?
var: m | 800 | 1200 | 100
var: k | 15 | 30 | 5
answer: 2*pi*sqrt(m/(4000*k))
unit: s
dp: 2
tol: 3
step: Four springs side by side: $4\times{{k}}={{4*k}}$ kN/m
step: $T=2\pi\sqrt{\dfrac{ {{m}} }{ {{4*k}}\times10^3}}$
step: **{{2*pi*sqrt(m/(4000*k)):2}} s**
```

```ng-video
id: video-space
title: How do you weigh things in space?
youtube: https://www.youtube.com/watch?v=7uaSOg4686g
channel: NASA's Kennedy Space Center
note: A scale shows nothing in orbit, but a spring still swings. Then turn the formula for T round to give m.
```

:::tip Square both sides first
To double T you need **four** times the mass, or a quarter of k.
:::

**In one breath:** T = 2π√(m/k): heavy slows, stiff quickens.

## Large or small, the same time

<figure class="fig" id="same">
<svg viewBox="0 0 340 156" role="img" aria-label="A large and a small swing of one spring cross home at the same moments" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,150L30,18" stroke-width="1.3"/><path d="M30,12L33,18L27,18Z" fill="currentColor" stroke="none"/><path d="M30,82L328,82" stroke-width="1.3"/><path d="M334,82L328,85L328,79Z" fill="currentColor" stroke="none"/><text x="334" y="96" font-size="11" text-anchor="end" fill="currentColor" stroke="none">t</text><text x="37" y="19" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M30,22L32.4,22.4L34.8,23.4L37.1,25.2L39.5,27.7L41.9,30.8L44.3,34.6L46.7,38.9L49,43.8L51.4,49.1L53.8,54.8L56.2,60.8L58.6,67.1L60.9,73.5L63.3,80.1L65.7,86.7L68.1,93.2L70.5,99.6L72.8,105.8L75.2,111.7L77.6,117.3L80,122.4L82.4,127L84.7,131.1L87.1,134.6L89.5,137.4L91.9,139.6L94.3,141.1L96.6,141.9L99,141.9L101.4,141.3L103.8,139.9L106.2,137.8L108.5,135L110.9,131.6L113.3,127.6L115.7,123.1L118.1,118L120.4,112.5L122.8,106.7L125.2,100.5L127.6,94.2L130,87.6L132.3,81.1L134.7,74.5L137.1,68L139.5,61.7L141.9,55.6L144.2,49.9L146.6,44.5L149,39.6L151.4,35.2L153.8,31.3L156.1,28.1L158.5,25.5L160.9,23.7L163.3,22.5L165.7,22L168,22.3L170.4,23.2L172.8,24.9L175.2,27.3L177.6,30.4L179.9,34L182.3,38.3L184.7,43L187.1,48.3L189.5,53.9L191.8,59.9L194.2,66.2L196.6,72.6L199,79.2L201.4,85.8L203.7,92.3L206.1,98.7L208.5,105L210.9,110.9L213.3,116.5L215.6,121.7L218,126.4L220.4,130.5L222.8,134.1L225.2,137.1L227.5,139.3L229.9,140.9L232.3,141.8L234.7,142L237.1,141.4L239.4,140.1L241.8,138.1L244.2,135.5L246.6,132.1L249,128.2L251.3,123.8L253.7,118.8L256.1,113.3L258.5,107.5L260.9,101.4L263.2,95.1L265.6,88.6L268,82L270.4,75.4L272.8,68.9L275.1,62.6L277.5,56.5L279.9,50.7L282.3,45.2L284.7,40.2L287,35.8L289.4,31.9L291.8,28.5L294.2,25.9L296.6,23.9L298.9,22.6L301.3,22L303.7,22.2L306.1,23.1L308.5,24.7L310.8,26.9L313.2,29.9L315.6,33.5" stroke-width="2.6"/><path d="M30,58L32.4,58.1L34.8,58.6L37.1,59.3L39.5,60.3L41.9,61.5L44.3,63L46.7,64.8L49,66.7L51.4,68.8L53.8,71.1L56.2,73.5L58.6,76L60.9,78.6L63.3,81.2L65.7,83.9L68.1,86.5L70.5,89.1L72.8,91.5L75.2,93.9L77.6,96.1L80,98.2L82.4,100L84.7,101.6L87.1,103L89.5,104.2L91.9,105L94.3,105.6L96.6,106L99,106L101.4,105.7L103.8,105.1L106.2,104.3L108.5,103.2L110.9,101.8L113.3,100.2L115.7,98.4L118.1,96.4L120.4,94.2L122.8,91.9L125.2,89.4L127.6,86.9L130,84.3L132.3,81.6L134.7,79L137.1,76.4L139.5,73.9L141.9,71.4L144.2,69.1L146.6,67L149,65L151.4,63.3L153.8,61.7L156.1,60.4L158.5,59.4L160.9,58.7L163.3,58.2L165.7,58L168,58.1L170.4,58.5L172.8,59.2L175.2,60.1L177.6,61.3L179.9,62.8L182.3,64.5L184.7,66.4L187.1,68.5L189.5,70.8L191.8,73.2L194.2,75.7L196.6,78.2L199,80.9L201.4,83.5L203.7,86.1L206.1,88.7L208.5,91.2L210.9,93.6L213.3,95.8L215.6,97.9L218,99.8L220.4,101.4L222.8,102.8L225.2,104L227.5,104.9L229.9,105.6L232.3,105.9L234.7,106L237.1,105.8L239.4,105.2L241.8,104.5L244.2,103.4L246.6,102.1L249,100.5L251.3,98.7L253.7,96.7L256.1,94.5L258.5,92.2L260.9,89.8L263.2,87.2L265.6,84.6L268,82L270.4,79.4L272.8,76.8L275.1,74.2L277.5,71.8L279.9,69.5L282.3,67.3L284.7,65.3L287,63.5L289.4,61.9L291.8,60.6L294.2,59.5L296.6,58.8L298.9,58.2L301.3,58L303.7,58.1L306.1,58.4L308.5,59.1L310.8,60L313.2,61.2L315.6,62.6" stroke-width="2.2" class="u"/><circle cx="64" cy="82" r="3.6" fill="#E0B400" stroke="none"/><circle cx="132" cy="82" r="3.6" fill="#E0B400" stroke="none"/><circle cx="200" cy="82" r="3.6" fill="#E0B400" stroke="none"/><circle cx="268" cy="82" r="3.6" fill="#E0B400" stroke="none"/><path d="M166,14L166,82" stroke-width="0.9" stroke-dasharray="3 3"/><text x="172" y="20" font-size="11" text-anchor="start" fill="currentColor" stroke="none">both back after T</text>
</svg>
<figcaption>Twice the way, twice the speed. Both cross home at the same moments.</figcaption>
</figure>

There is no A in T = 2π√(m/k). Pull farther, and the way is longer, but the pull and the speed grow just as much. This is puzzle 1. Such a swing is **[[isochronous]]**: every one takes equally long.

It is what makes clocks possible: the ticking does not change while the swing gets tired.

```ng-explain
id: same-check
prompt: You pull the test block out 20 cm instead of 10 cm. What happens to T, to the top speed, to the largest acceleration?
lines: 2
answer: T stays 0.63 s. Top speed ωA and largest acceleration ω²A both double: 2 m/s and 20 m/s².
```

**In one breath:** T does not ask how far you pulled.

## The spring that hangs

```ng-figure
id: hang
title: Gravity moves home, nothing else
svg:
<svg viewBox="0 0 340 196" role="img" aria-label="A spring without load, with a block at rest (stretched by d) and with the block swinging by x around the new home" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,16L300,16" stroke-width="2"/><path d="M23,16L28,10" stroke-width="0.9"/><path d="M31,16L36,10" stroke-width="0.9"/><path d="M39,16L44,10" stroke-width="0.9"/><path d="M47,16L52,10" stroke-width="0.9"/><path d="M55,16L60,10" stroke-width="0.9"/><path d="M63,16L68,10" stroke-width="0.9"/><path d="M71,16L76,10" stroke-width="0.9"/><path d="M79,16L84,10" stroke-width="0.9"/><path d="M87,16L92,10" stroke-width="0.9"/><path d="M95,16L100,10" stroke-width="0.9"/><path d="M103,16L108,10" stroke-width="0.9"/><path d="M111,16L116,10" stroke-width="0.9"/><path d="M119,16L124,10" stroke-width="0.9"/><path d="M127,16L132,10" stroke-width="0.9"/><path d="M135,16L140,10" stroke-width="0.9"/><path d="M143,16L148,10" stroke-width="0.9"/><path d="M151,16L156,10" stroke-width="0.9"/><path d="M159,16L164,10" stroke-width="0.9"/><path d="M167,16L172,10" stroke-width="0.9"/><path d="M175,16L180,10" stroke-width="0.9"/><path d="M183,16L188,10" stroke-width="0.9"/><path d="M191,16L196,10" stroke-width="0.9"/><path d="M199,16L204,10" stroke-width="0.9"/><path d="M207,16L212,10" stroke-width="0.9"/><path d="M215,16L220,10" stroke-width="0.9"/><path d="M223,16L228,10" stroke-width="0.9"/><path d="M231,16L236,10" stroke-width="0.9"/><path d="M239,16L244,10" stroke-width="0.9"/><path d="M247,16L252,10" stroke-width="0.9"/><path d="M255,16L260,10" stroke-width="0.9"/><path d="M263,16L268,10" stroke-width="0.9"/><path d="M271,16L276,10" stroke-width="0.9"/><path d="M279,16L284,10" stroke-width="0.9"/><path d="M287,16L292,10" stroke-width="0.9"/><path d="M295,16L300,10" stroke-width="0.9"/><path d="M50,16L50,22L56,23.6L44,26.8L56,30.1L44,33.3L56,36.5L44,39.7L56,42.9L44,46.2L56,49.4L44,52.6L56,55.8L44,59.1L56,62.3L44,65.5L56,68.7L44,71.9L56,75.2L44,78.4L50,80L50,86" stroke-width="1.4"/><path d="M36,86L64,86" stroke-width="1.4"/><text x="50" y="190" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">no load</text><path d="M150,16L150,22L156,24.4L144,29.3L156,34.2L144,39.1L156,44L144,48.9L156,53.8L144,58.7L156,63.6L144,68.4L156,73.3L144,78.2L156,83.1L144,88L156,92.9L144,97.8L156,102.7L144,107.6L150,110L150,116" stroke-width="1.4"/><rect x="136" y="116" width="28" height="22" rx="0" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="136" y="116" width="28" height="22" rx="0" stroke-width="1.4"/><text x="150" y="190" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">at rest</text><path d="M250,16L250,22L256,25.2L244,31.5L256,37.8L244,44.2L256,50.5L244,56.8L256,63.2L244,69.5L256,75.8L244,82.2L256,88.5L244,94.8L256,101.2L244,107.5L256,113.8L244,120.2L256,126.5L244,132.8L250,136L250,142" stroke-width="1.4"/><rect x="236" y="142" width="28" height="22" rx="0" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="236" y="142" width="28" height="22" rx="0" stroke-width="1.4"/><text x="250" y="190" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">swinging</text><path d="M64,86L112,86" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M104,86L104,110" stroke-width="1.6"/><path d="M104,116L101,110L107,110Z" fill="currentColor" stroke="none"/><path d="M104,116L104,92" stroke-width="1.6"/><path d="M104,86L107,92L101,92Z" fill="currentColor" stroke="none"/><text x="98" y="105" font-size="12.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">d</text><path d="M104,116L322,116" stroke-width="1" stroke-dasharray="4 3"/><text x="324" y="112" font-size="11" text-anchor="end" fill="currentColor" stroke="none">home</text><path d="M216,116L216,135" stroke-width="2.6" stroke="#E0B400"/><path d="M216,142L212.5,135L219.5,135Z" fill="#E0B400" stroke="none"/><text x="208" y="134" font-size="12.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">x</text>
</svg>
caption: d is the stretch at rest, x is counted from the new home.
part: 24, 62 | No load | The end of the free spring.
part: 178, 62 | At rest | The stretch d is just enough: kd = mg.
part: 288, 62 | Swinging | Extra pull home: k(d + x) − mg = kx.
```

At rest the spring is already stretched by d, with **kd = mg**. Pull down by x more: the spring pulls with k(d + x), the weight takes away mg = kd, and **kx** is left. The same law, so **the same T**.

Since m/k = d/g, you can find T with a ruler alone:

:::formula Period from the stretch
$$T=2\pi\sqrt{\frac dg}$$

d = stretch at rest
:::

```ng-numerical
id: hang-num
title: A ruler is enough
question: A block hung on a spring stretches it by {{d}} cm. How long will one swing up and down take? (g = 9.8 m s⁻²)
var: d | 4 | 25 | 3
answer: 2*pi*sqrt(d/980)
unit: s
dp: 2
tol: 3
step: $T=2\pi\sqrt{\dfrac{ {{d/100}} }{9.8}}$
step: **{{2*pi*sqrt(d/980):2}} s**. Neither m nor k was needed.
```

**In one breath:** Gravity shifts home; T stays 2π√(m/k).

## Two springs, or half a spring

<figure class="fig" id="combo">
<svg viewBox="0 0 340 122" role="img" aria-label="Springs side by side, end to end, and one on each side of the block, with the joint spring constant" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M12,20L12,76" stroke-width="2"/><path d="M12,22L6,28" stroke-width="0.9"/><path d="M12,30L6,36" stroke-width="0.9"/><path d="M12,38L6,44" stroke-width="0.9"/><path d="M12,46L6,52" stroke-width="0.9"/><path d="M12,54L6,60" stroke-width="0.9"/><path d="M12,62L6,68" stroke-width="0.9"/><path d="M12,70L6,76" stroke-width="0.9"/><path d="M12,34L18,34L20,29L24,39L28,29L32,39L36,29L40,39L44,29L48,39L52,29L56,39L60,29L64,39L68,29L72,39L74,34L80,34" stroke-width="1.4"/><path d="M12,62L18,62L20,57L24,67L28,57L32,67L36,57L40,67L44,57L48,67L52,57L56,67L60,57L64,67L68,57L72,67L74,62L80,62" stroke-width="1.4"/><rect x="80" y="24" width="24" height="48" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="80" y="24" width="24" height="48" rx="0" stroke-width="1.4"/><text x="58" y="98" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">side by side</text><text x="58" y="113" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">k₁ + k₂</text><path d="M122,30L122,66" stroke-width="2"/><path d="M122,32L116,38" stroke-width="0.9"/><path d="M122,40L116,46" stroke-width="0.9"/><path d="M122,48L116,54" stroke-width="0.9"/><path d="M122,56L116,62" stroke-width="0.9"/><path d="M122,48L128,48L129.5,43L132.5,53L135.5,43L138.5,53L141.5,43L144.5,53L147.5,43L150.5,53L153.5,43L156.5,53L158,48L164,48" stroke-width="1.4"/><circle cx="164" cy="48" r="3" fill="currentColor" stroke="none"/><path d="M164,48L170,48L171.5,43L174.5,53L177.5,43L180.5,53L183.5,43L186.5,53L189.5,43L192.5,53L195.5,43L198.5,53L200,48L206,48" stroke-width="1.4"/><rect x="206" y="36" width="22" height="24" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="206" y="36" width="22" height="24" rx="0" stroke-width="1.4"/><text x="172" y="98" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">end to end</text><text x="172" y="113" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">k₁k₂/(k₁ + k₂)</text><path d="M246,30L246,66" stroke-width="2"/><path d="M246,32L240,38" stroke-width="0.9"/><path d="M246,40L240,46" stroke-width="0.9"/><path d="M246,48L240,54" stroke-width="0.9"/><path d="M246,56L240,62" stroke-width="0.9"/><path d="M246,48L252,48L253.1,43L255.4,53L257.6,43L259.9,53L262.1,43L264.4,53L266.6,43L268.9,53L270,48L276,48" stroke-width="1.4"/><rect x="276" y="36" width="22" height="24" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="276" y="36" width="22" height="24" rx="0" stroke-width="1.4"/><path d="M298,48L304,48L305.1,43L307.4,53L309.6,43L311.9,53L314.1,43L316.4,53L318.6,43L320.9,53L322,48L328,48" stroke-width="1.4"/><path d="M328,30L328,66" stroke-width="2"/><path d="M328,32L334,38" stroke-width="0.9"/><path d="M328,40L334,46" stroke-width="0.9"/><path d="M328,48L334,54" stroke-width="0.9"/><path d="M328,56L334,62" stroke-width="0.9"/><text x="287" y="98" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">one each side</text><text x="287" y="113" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">k₁ + k₂</text>
</svg>
<figcaption>Ask how the pull and the stretch are shared.</figcaption>
</figure>

**Side by side** both pull: the forces add, so k = k₁ + k₂. A block **between** two springs feels one pull and one push the same way: also k₁ + k₂.

**End to end** the same force runs through both and the **stretches** add: softer than either.

:::formula Springs together
$$k=k_1+k_2\ \text{ (side by side)}$$

$$\frac1k=\frac1{k_1}+\frac1{k_2}\ \text{ (end to end)}$$
:::

Now puzzle 4. A whole spring is two halves end to end. So each half is **twice as stiff**, and T falls to 1/√2 = **71 %**.

```ng-numerical
id: combo-num
title: Between two springs
question: A block of {{m}} kg sits between two springs of {{a}} N/m and {{b}} N/m, one on each side. What is its period?
var: m | 1 | 4 | 0.5
var: a | 50 | 200 | 25
var: b | 50 | 200 | 25
answer: 2*pi*sqrt(m/(a+b))
unit: s
dp: 2
tol: 3
step: Moved by x, both drive it home: $F=-({{a}}+{{b}})x$
step: $T=2\pi\sqrt{\dfrac{ {{m}} }{ {{a+b}} }}=$ **{{2*pi*sqrt(m/(a+b)):2}} s**
```

**In one breath:** Pulls add: stiffer. Stretches add: softer.

## Two bodies on one spring

<figure class="fig" id="two">
<svg viewBox="0 0 340 106" role="img" aria-label="Two equal blocks on one spring: the middle stays at rest, each block has half a spring" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,70L326,70" stroke-width="1.8"/><path d="M19,70L14,75" stroke-width="0.8"/><path d="M28,70L23,75" stroke-width="0.8"/><path d="M37,70L32,75" stroke-width="0.8"/><path d="M46,70L41,75" stroke-width="0.8"/><path d="M55,70L50,75" stroke-width="0.8"/><path d="M64,70L59,75" stroke-width="0.8"/><path d="M73,70L68,75" stroke-width="0.8"/><path d="M82,70L77,75" stroke-width="0.8"/><path d="M91,70L86,75" stroke-width="0.8"/><path d="M100,70L95,75" stroke-width="0.8"/><path d="M109,70L104,75" stroke-width="0.8"/><path d="M118,70L113,75" stroke-width="0.8"/><path d="M127,70L122,75" stroke-width="0.8"/><path d="M136,70L131,75" stroke-width="0.8"/><path d="M145,70L140,75" stroke-width="0.8"/><path d="M154,70L149,75" stroke-width="0.8"/><path d="M163,70L158,75" stroke-width="0.8"/><path d="M172,70L167,75" stroke-width="0.8"/><path d="M181,70L176,75" stroke-width="0.8"/><path d="M190,70L185,75" stroke-width="0.8"/><path d="M199,70L194,75" stroke-width="0.8"/><path d="M208,70L203,75" stroke-width="0.8"/><path d="M217,70L212,75" stroke-width="0.8"/><path d="M226,70L221,75" stroke-width="0.8"/><path d="M235,70L230,75" stroke-width="0.8"/><path d="M244,70L239,75" stroke-width="0.8"/><path d="M253,70L248,75" stroke-width="0.8"/><path d="M262,70L257,75" stroke-width="0.8"/><path d="M271,70L266,75" stroke-width="0.8"/><path d="M280,70L275,75" stroke-width="0.8"/><path d="M289,70L284,75" stroke-width="0.8"/><path d="M298,70L293,75" stroke-width="0.8"/><path d="M307,70L302,75" stroke-width="0.8"/><path d="M316,70L311,75" stroke-width="0.8"/><path d="M325,70L320,75" stroke-width="0.8"/><rect x="60" y="42" width="28" height="28" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="60" y="42" width="28" height="28" rx="0" stroke-width="1.4"/><rect x="252" y="42" width="28" height="28" rx="0" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="252" y="42" width="28" height="28" rx="0" stroke-width="1.4"/><path d="M88,56L94,56L96.7,49L102.1,63L107.6,49L113,63L118.4,49L123.9,63L129.3,49L134.7,63L140.1,49L145.6,63L151,49L156.4,63L161.9,49L167.3,63L172.7,49L178.1,63L183.6,49L189,63L194.4,49L199.9,63L205.3,49L210.7,63L216.1,49L221.6,63L227,49L232.4,63L237.9,49L243.3,63L246,56L252,56" stroke-width="1.4"/><path d="M170,24L170,84" stroke-width="1.2" stroke-dasharray="4 3"/><text x="170" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">centre: stays at rest</text><text x="74" y="60" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">m</text><text x="266" y="60" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">m</text><path d="M56,30L43,30" stroke-width="2.4" stroke="#E0B400"/><path d="M36,30L43,26.5L43,33.5Z" fill="#E0B400" stroke="none"/><path d="M284,30L297,30" stroke-width="2.4" stroke="#E0B400"/><path d="M304,30L297,33.5L297,26.5Z" fill="#E0B400" stroke="none"/><text x="118" y="98" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">half spring: 2k</text><text x="222" y="98" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">half spring: 2k</text>
</svg>
<figcaption>Nothing pushes from outside, so the centre stays where it is.</figcaption>
</figure>

Two equal blocks on a free spring move out and in together. The **centre of mass** rests (Chapter 6), so each block swings on **half a spring**, stiffness 2k:

$$T=2\pi\sqrt{\frac m{2k}}$$

A nitrogen molecule does just this, 7 × 10¹³ times a second. The Sheets page weighs its bond.

```ng-explain
id: two-check
prompt: You pull one end of a spring with 10 N while the other end is fixed to a wall. Then two people pull both ends with 10 N each. In which case is the spring stretched more?
lines: 2
answer: Equally. The wall pulls back with 10 N too, so the spring feels the same in both cases: F/k. Only the periods after letting go differ.
```

**In one breath:** The middle rests; each block has half a spring.

## Energy at every place

```ng-figure
id: energy
title: Two parabolas and a level line
svg:
<svg viewBox="0 0 340 154" role="img" aria-label="Potential energy as a parabola, kinetic energy as the parabola upside down; their sum is a level line" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,132L328,132" stroke-width="1.3"/><path d="M334,132L328,135L328,129Z" fill="currentColor" stroke="none"/><path d="M170,132L170,16" stroke-width="1.3"/><path d="M170,10L173,16L167,16Z" fill="currentColor" stroke="none"/><text x="334" y="147" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M40,32L300,32" stroke-width="2"/><path d="M40,32L44.3,38.6L48.7,44.9L53,51L57.3,56.9L61.7,62.6L66,68L70.3,73.2L74.7,78.2L79,83L83.3,87.6L87.7,91.9L92,96L96.3,99.9L100.7,103.6L105,107L109.3,110.2L113.7,113.2L118,116L122.3,118.6L126.7,120.9L131,123L135.3,124.9L139.7,126.6L144,128L148.3,129.2L152.7,130.2L157,131L161.3,131.6L165.7,131.9L170,132L174.3,131.9L178.7,131.6L183,131L187.3,130.2L191.7,129.2L196,128L200.3,126.6L204.7,124.9L209,123L213.3,120.9L217.7,118.6L222,116L226.3,113.2L230.7,110.2L235,107L239.3,103.6L243.7,99.9L248,96L252.3,91.9L256.7,87.6L261,83L265.3,78.2L269.7,73.2L274,68L278.3,62.6L282.7,56.9L287,51L291.3,44.9L295.7,38.6L300,32L300,132L40,132Z" class="uf" fill="currentColor" fill-opacity="0.28" stroke="none"/><path d="M40,32L43.2,36.9L46.5,41.8L49.8,46.4L53,51L56.2,55.4L59.5,59.8L62.8,63.9L66,68L69.2,71.9L72.5,75.8L75.8,79.4L79,83L82.2,86.4L85.5,89.8L88.8,92.9L92,96L95.2,98.9L98.5,101.8L101.8,104.4L105,107L108.2,109.4L111.5,111.8L114.8,113.9L118,116L121.2,117.9L124.5,119.8L127.8,121.4L131,123L134.2,124.4L137.5,125.8L140.8,126.9L144,128L147.2,128.9L150.5,129.8L153.8,130.4L157,131L160.2,131.4L163.5,131.8L166.8,131.9L170,132L173.2,131.9L176.5,131.8L179.8,131.4L183,131L186.2,130.4L189.5,129.8L192.8,128.9L196,128L199.2,126.9L202.5,125.8L205.8,124.4L209,123L212.2,121.4L215.5,119.8L218.8,117.9L222,116L225.2,113.9L228.5,111.8L231.8,109.4L235,107L238.2,104.4L241.5,101.8L244.8,98.9L248,96L251.2,92.9L254.5,89.8L257.8,86.4L261,83L264.2,79.4L267.5,75.8L270.8,71.9L274,68L277.2,63.9L280.5,59.7L283.8,55.4L287,51L290.2,46.4L293.5,41.8L296.8,36.9L300,32" stroke-width="2.6"/><path d="M40,132L43.2,127.1L46.5,122.2L49.8,117.6L53,113L56.2,108.6L59.5,104.2L62.8,100.1L66,96L69.2,92.1L72.5,88.2L75.8,84.6L79,81L82.2,77.6L85.5,74.2L88.8,71.1L92,68L95.2,65.1L98.5,62.2L101.8,59.6L105,57L108.2,54.6L111.5,52.2L114.8,50.1L118,48L121.2,46.1L124.5,44.2L127.8,42.6L131,41L134.2,39.6L137.5,38.2L140.8,37.1L144,36L147.2,35.1L150.5,34.2L153.8,33.6L157,33L160.2,32.6L163.5,32.2L166.8,32.1L170,32L173.2,32.1L176.5,32.2L179.8,32.6L183,33L186.2,33.6L189.5,34.2L192.8,35.1L196,36L199.2,37.1L202.5,38.2L205.8,39.6L209,41L212.2,42.6L215.5,44.2L218.8,46.1L222,48L225.2,50.1L228.5,52.2L231.8,54.6L235,57L238.2,59.6L241.5,62.2L244.8,65.1L248,68L251.2,71.1L254.5,74.2L257.8,77.6L261,81L264.2,84.6L267.5,88.2L270.8,92.1L274,96L277.2,100.1L280.5,104.3L283.8,108.6L287,113L290.2,117.6L293.5,122.2L296.8,127.1L300,132" stroke-width="2.2" stroke-dasharray="6 4"/><path d="M300,132L300,32" stroke-width="1"/><path d="M40,132L40,32" stroke-width="1"/><text x="300" y="147" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="40" y="147" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−A</text><text x="178" y="26" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">E = ½kA²</text><text x="138.8" y="66" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">K</text><text x="242.8" y="124" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">U</text><circle cx="261.9" cy="82" r="4" fill="#E0B400" stroke="none"/><circle cx="78.1" cy="82" r="4" fill="#E0B400" stroke="none"/>
</svg>
caption: Full: energy stored in the spring. Dashed: energy of motion. Gold: the place where both are equal.
part: 148, 116 | Home | x = 0: all the energy is kinetic, the speed is largest.
part: 322, 58 | The end | x = A: all the energy is potential, the block stands still.
part: 232, 80 | Equal shares | At x = A/√2 = 0.71 A half is K and half is U.
```

The spring stores U = ½kx². What is left is motion. The sum never changes (no friction):

:::formula Energy in SHM
$$U=\tfrac12kx^2$$

$$K=\tfrac12k\,(A^2-x^2)$$

$$E=\tfrac12kA^2=\tfrac12m\omega^2A^2$$
:::

Test swing: E = ½ × 200 × 0.10² = **1 J**. At 6 cm: U = 0.36 J, K = 0.64 J.

```ng-draw
id: draw-energy
title: Draw U, K and E against x
svg: ref: notes#energy
time: 4
```

```ng-numerical
id: ex-num
title: How is the energy shared?
question: A spring of {{k}} N/m swings a block with A = {{A}} cm. How much kinetic energy does it have {{x}} cm from home?
var: k | 100 | 400 | 50
var: A | 10 | 20 | 2
var: x | 2 | 8 | 2
answer: k*(A^2-x^2)/20000
unit: J
dp: 3
tol: 2
step: $E=\tfrac12kA^2={{k*A^2/20000:3}}$ J
step: $U=\tfrac12kx^2={{k*x^2/20000:3}}$ J
step: $K=E-U=$ **{{k*(A^2-x^2)/20000:3}} J**
```

:::tip Half way is not half the energy
At x = A/2 only a **quarter** is stored: U ∝ x². Then K = ¾E.
:::

**In one breath:** U + K = ½kA², at every place.

## Energy as time goes by

<figure class="fig" id="etime">
<svg viewBox="0 0 340 146" role="img" aria-label="U and K against time: each is full twice in one period, the sum stays level" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M34,104L34,18" stroke-width="1.3"/><path d="M34,12L37,18L31,18Z" fill="currentColor" stroke="none"/><path d="M34,104L328,104" stroke-width="1.3"/><path d="M334,104L328,107L328,101Z" fill="currentColor" stroke="none"/><text x="334" y="118" font-size="11" text-anchor="end" fill="currentColor" stroke="none">t</text><path d="M34,30L36.4,30.8L38.8,33.2L41.2,37.1L43.6,42.2L46,48.5L48.4,55.6L50.8,63.1L53.2,70.9L55.6,78.4L58,85.5L60.4,91.8L62.8,96.9L65.2,100.8L67.6,103.2L70,104L72.4,103.2L74.8,100.8L77.2,96.9L79.6,91.8L82,85.5L84.4,78.4L86.8,70.9L89.2,63.1L91.6,55.6L94,48.5L96.4,42.2L98.8,37.1L101.2,33.2L103.6,30.8L106,30L108.4,30.8L110.8,33.2L113.2,37.1L115.6,42.2L118,48.5L120.4,55.6L122.8,63.1L125.2,70.9L127.6,78.4L130,85.5L132.4,91.8L134.8,96.9L137.2,100.8L139.6,103.2L142,104L144.4,103.2L146.8,100.8L149.2,96.9L151.6,91.8L154,85.5L156.4,78.4L158.8,70.9L161.2,63.1L163.6,55.6L166,48.5L168.4,42.2L170.8,37.1L173.2,33.2L175.6,30.8L178,30L180.4,30.8L182.8,33.2L185.2,37.1L187.6,42.2L190,48.5L192.4,55.6L194.8,63.1L197.2,70.9L199.6,78.4L202,85.5L204.4,91.8L206.8,96.9L209.2,100.8L211.6,103.2L214,104L216.4,103.2L218.8,100.8L221.2,96.9L223.6,91.8L226,85.5L228.4,78.4L230.8,70.9L233.2,63.1L235.6,55.6L238,48.5L240.4,42.2L242.8,37.1L245.2,33.2L247.6,30.8L250,30L252.4,30.8L254.8,33.2L257.2,37.1L259.6,42.2L262,48.5L264.4,55.6L266.8,63.1L269.2,70.9L271.6,78.4L274,85.5L276.4,91.8L278.8,96.9L281.2,100.8L283.6,103.2L286,104L288.4,103.2L290.8,100.8L293.2,96.9L295.6,91.8L298,85.5L300.4,78.4L302.8,70.9L305.2,63.1L307.6,55.6L310,48.5L312.4,42.2L314.8,37.1L317.2,33.2L319.6,30.8L322,30" stroke-width="2.6"/><path d="M34,104L36.4,103.2L38.8,100.8L41.2,96.9L43.6,91.8L46,85.5L48.4,78.4L50.8,70.9L53.2,63.1L55.6,55.6L58,48.5L60.4,42.2L62.8,37.1L65.2,33.2L67.6,30.8L70,30L72.4,30.8L74.8,33.2L77.2,37.1L79.6,42.2L82,48.5L84.4,55.6L86.8,63.1L89.2,70.9L91.6,78.4L94,85.5L96.4,91.8L98.8,96.9L101.2,100.8L103.6,103.2L106,104L108.4,103.2L110.8,100.8L113.2,96.9L115.6,91.8L118,85.5L120.4,78.4L122.8,70.9L125.2,63.1L127.6,55.6L130,48.5L132.4,42.2L134.8,37.1L137.2,33.2L139.6,30.8L142,30L144.4,30.8L146.8,33.2L149.2,37.1L151.6,42.2L154,48.5L156.4,55.6L158.8,63.1L161.2,70.9L163.6,78.4L166,85.5L168.4,91.8L170.8,96.9L173.2,100.8L175.6,103.2L178,104L180.4,103.2L182.8,100.8L185.2,96.9L187.6,91.8L190,85.5L192.4,78.4L194.8,70.9L197.2,63.1L199.6,55.6L202,48.5L204.4,42.2L206.8,37.1L209.2,33.2L211.6,30.8L214,30L216.4,30.8L218.8,33.2L221.2,37.1L223.6,42.2L226,48.5L228.4,55.6L230.8,63.1L233.2,70.9L235.6,78.4L238,85.5L240.4,91.8L242.8,96.9L245.2,100.8L247.6,103.2L250,104L252.4,103.2L254.8,100.8L257.2,96.9L259.6,91.8L262,85.5L264.4,78.4L266.8,70.9L269.2,63.1L271.6,55.6L274,48.5L276.4,42.2L278.8,37.1L281.2,33.2L283.6,30.8L286,30L288.4,30.8L290.8,33.2L293.2,37.1L295.6,42.2L298,48.5L300.4,55.6L302.8,63.1L305.2,70.9L307.6,78.4L310,85.5L312.4,91.8L314.8,96.9L317.2,100.8L319.6,103.2L322,104" stroke-width="2.2" stroke-dasharray="6 4"/><path d="M34,30L322,30" stroke-width="2"/><path d="M106,26L106,110" stroke-width="0.9" stroke-dasharray="2 3"/><path d="M178,26L178,110" stroke-width="0.9" stroke-dasharray="2 3"/><text x="106" y="119" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">T/2</text><text x="178" y="119" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">T</text><text x="28" y="34" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">E</text><text x="34" y="140" font-size="11" text-anchor="start" fill="currentColor" stroke="none">full: U = ½kx²</text><text x="330" y="140" font-size="11" text-anchor="end" fill="currentColor" stroke="none">dashed: K = ½mv²</text>
</svg>
<figcaption>Each is full twice in one round trip.</figcaption>
</figure>

Put x and v of the swing into U and K:

$$U=\tfrac12kA^2\cos^2(\omega t+\phi)$$

$$K=\tfrac12kA^2\sin^2(\omega t+\phi)$$

A square does not see the sign of x or v. So U and K fill and empty **twice** in each period: they repeat after **T/2**, with the frequency 2ν. Averaged over time, each has **half** of E.

```ng-derive
id: derive-energy
title: The energy of an SHM is constant
prompt: Derive the kinetic, potential and total energy of a particle in SHM and show that the total does not depend on time. Sketch U, K and E against x.
time: 7
check: $U=\tfrac12kx^2=\tfrac12kA^2\cos^2(\omega t+\phi)$ | 1
check: $K=\tfrac12mv^2=\tfrac12m\omega^2A^2\sin^2(\omega t+\phi)$ | 1
check: With $m\omega^2=k$ the sum is $\tfrac12kA^2$: constant | 1
check: Sketch: two parabolas, one level line | 2
```

```ng-explain
id: etime-check
prompt: A block swings with 3 Hz. How often in a second is the spring completely relaxed? How often is it full of energy?
lines: 2
answer: Six times each. In every period the block passes home twice and reaches an end twice.
```

**In one breath:** x once, energy twice in every period.

## The pendulum: what pulls it home?

<figure class="fig" id="pend">
<svg viewBox="0 0 340 220" role="img" aria-label="Forces on a pendulum bob: tension along the string, weight split into mg cos theta along the string and mg sin theta towards home" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M90,18L150,18" stroke-width="2"/><path d="M93,18L98,12" stroke-width="0.9"/><path d="M101,18L106,12" stroke-width="0.9"/><path d="M109,18L114,12" stroke-width="0.9"/><path d="M117,18L122,12" stroke-width="0.9"/><path d="M125,18L130,12" stroke-width="0.9"/><path d="M133,18L138,12" stroke-width="0.9"/><path d="M141,18L146,12" stroke-width="0.9"/><path d="M120,18L120,162" stroke-width="1" stroke-dasharray="4 3"/><path d="M120,18L181,132.8" stroke-width="1.6"/><path d="M47.3,125.8L51.6,128.6L56.1,131.2L60.6,133.6L65.2,135.9L69.9,138L74.7,139.8L79.5,141.5L84.5,143L89.4,144.4L94.5,145.5L99.5,146.4L104.6,147.1L109.7,147.6L114.9,147.9L120,148L125.1,147.9L130.3,147.6L135.4,147.1L140.5,146.4L145.5,145.5L150.6,144.4L155.5,143L160.5,141.5L165.3,139.8L170.1,138L174.8,135.9L179.4,133.6L183.9,131.2L188.4,128.6L192.7,125.8" stroke-width="0.9" stroke-dasharray="2 4"/><circle cx="181" cy="132.8" r="9" class="uf" fill="currentColor" fill-opacity="0.45" stroke="none"/><circle cx="181" cy="132.8" r="9" stroke-width="1.4"/><path d="M120,52L120.6,52L121.1,52L121.7,52L122.2,51.9L122.8,51.9L123.3,51.8L123.9,51.8L124.4,51.7L125,51.6L125.5,51.5L126.1,51.5L126.6,51.4L127.1,51.2L127.7,51.1L128.2,51L128.8,50.9L129.3,50.7L129.8,50.5L130.4,50.4L130.9,50.2L131.4,50L131.9,49.8L132.4,49.6L133,49.4L133.5,49.2L134,49L134.5,48.8L135,48.5L135.5,48.3L136,48" stroke-width="1.4"/><text x="129" y="68" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">θ</text><path d="M181,132.8L181,183.8" stroke-width="2.4"/><path d="M181,190.8L177.5,183.8L184.5,183.8Z" fill="currentColor" stroke="none"/><text x="185" y="200.8" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg</text><path d="M181,132.8L160.8,94.8" stroke-width="2.2"/><path d="M157.6,88.6L163.9,93.2L157.8,96.5Z" fill="currentColor" stroke="none"/><text x="167.6" y="92.6" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">T</text><path d="M181,132.8L163.2,142.3" stroke-width="2.6"/><path d="M157,145.6L161.5,139.2L164.8,145.4Z" fill="currentColor" stroke="none"/><path d="M181,132.8L201.8,171.8" stroke-width="1.8" stroke-dasharray="4 3"/><path d="M205.1,178L198.7,173.5L204.9,170.2Z" fill="currentColor" stroke="none"/><text x="151" y="171.6" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">mg sin θ</text><text x="211.1" y="181" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg cos θ</text><text x="148" y="48" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">L</text>
</svg>
<figcaption>The string takes care of mg cos θ. Only mg sin θ drives the bob home.</figcaption>
</figure>

A small heavy bob on a light string is a **simple [[pendulum]]**. Two forces act, tension and weight. Split the weight:

- **mg cos θ** along the string: together with the tension it only bends the path;
- **mg sin θ** across the string: this is the restoring force.

As a torque about the point of support:

$$\tau=-mgL\sin\theta=I\alpha$$

With I = mL² the mass drops out:

$$\alpha=-\frac gL\sin\theta$$

```ng-explain
id: pend-check
prompt: A bob twice as heavy is pulled home twice as hard. Why does it not swing faster?
lines: 2
answer: It is also twice as hard to accelerate. Pull and inertia both grow with m, so m cancels, just as in free fall.
```

**In one breath:** mg sin θ pulls home; the mass cancels.

## Small angles only

<figure class="fig" id="sine">
<svg viewBox="0 0 340 158" role="img" aria-label="sin theta and theta in radians against the angle: the two run together up to about 20 degrees" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,138L44,18" stroke-width="1.3"/><path d="M44,12L47,18L41,18Z" fill="currentColor" stroke="none"/><path d="M44,138L328,138" stroke-width="1.3"/><path d="M334,138L328,141L328,135Z" fill="currentColor" stroke="none"/><text x="164" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">θ (degrees)</text><path d="M44,138L56.9,131.7L69.8,125.4L82.7,119.1L95.6,112.8L108.5,106.5L121.4,100.2L134.3,93.9L147.2,87.6L160.1,81.3L173,75L185.9,68.7L198.8,62.4L211.7,56L224.6,49.7L237.5,43.4L250.4,37.1L263.3,30.8L276.2,24.5L289.1,18.2L302,11.9" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M44,138L48.5,135.8L53,133.6L57.5,131.4L62,129.2L66.5,127L71,124.9L75.5,122.7L80,120.5L84.5,118.4L89,116.3L93.5,114.1L98,112L102.5,110L107,107.9L111.5,105.9L116,103.8L120.5,101.8L125,99.9L129.5,97.9L134,96L138.5,94.1L143,92.3L147.5,90.4L152,88.6L156.5,86.9L161,85.1L165.5,83.4L170,81.8L174.5,80.2L179,78.6L183.5,77.1L188,75.6L192.5,74.1L197,72.7L201.5,71.4L206,70L210.5,68.8L215,67.6L219.5,66.4L224,65.3L228.5,64.2L233,63.2L237.5,62.2L242,61.3L246.5,60.4L251,59.6L255.5,58.8L260,58.1L264.5,57.5L269,56.9L273.5,56.3L278,55.8L282.5,55.4L287,55L291.5,54.7L296,54.5L300.5,54.3L305,54.1L309.5,54L314,54" stroke-width="2.6"/><path d="M44,138L104,138L104,14L44,14Z" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><path d="M104,135L104,141" stroke-width="1.4"/><text x="104" y="152" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">20</text><path d="M224,135L224,141" stroke-width="1.4"/><text x="224" y="152" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">60</text><path d="M314,135L314,141" stroke-width="1.4"/><text x="314" y="152" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">90</text><text x="74" y="30" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">small</text><text x="218" y="40" font-size="11" text-anchor="end" fill="currentColor" stroke="none">θ in radians</text><text x="254" y="76" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">sin θ</text>
</svg>
<figcaption>Up to 20° the two lines can hardly be told apart.</figcaption>
</figure>

α = −(g/L) sin θ is **not** yet SHM: sin θ is not in step with θ. But for small angles in **radians**, sin θ ≈ θ. This is the **[[small angle approximation|small-angle-approximation]]**.

```ng-fill
id: sine-fill
title: How good is it?
cols: Angle | In radians | Sine
row: 5° | 0.0873 | [[0.0872]]
row: 10° | 0.1745 | [[0.1736]]
row: 20° | 0.349 | [[0.342]]
row: 60° | 1.047 | [[0.866]]
```

Now α = −(g/L)θ. That is a = −ω²x with an angle in the place of x: SHM with **ω² = g/L**.

Large swings take a little longer: 0.2 % more at 10°, 0.8 % at 20°, 7 % at 60°.

**In one breath:** Small θ: sin θ ≈ θ, and the pendulum is an SHM.

## The length sets the time

<figure class="fig" id="lengths">
<svg viewBox="0 0 340 194" role="img" aria-label="Three pendulums: 25 cm has a period of 1 s, 56 cm 1.5 s, 1 m 2 s" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,16L320,16" stroke-width="2"/><path d="M23,16L28,10" stroke-width="0.9"/><path d="M31,16L36,10" stroke-width="0.9"/><path d="M39,16L44,10" stroke-width="0.9"/><path d="M47,16L52,10" stroke-width="0.9"/><path d="M55,16L60,10" stroke-width="0.9"/><path d="M63,16L68,10" stroke-width="0.9"/><path d="M71,16L76,10" stroke-width="0.9"/><path d="M79,16L84,10" stroke-width="0.9"/><path d="M87,16L92,10" stroke-width="0.9"/><path d="M95,16L100,10" stroke-width="0.9"/><path d="M103,16L108,10" stroke-width="0.9"/><path d="M111,16L116,10" stroke-width="0.9"/><path d="M119,16L124,10" stroke-width="0.9"/><path d="M127,16L132,10" stroke-width="0.9"/><path d="M135,16L140,10" stroke-width="0.9"/><path d="M143,16L148,10" stroke-width="0.9"/><path d="M151,16L156,10" stroke-width="0.9"/><path d="M159,16L164,10" stroke-width="0.9"/><path d="M167,16L172,10" stroke-width="0.9"/><path d="M175,16L180,10" stroke-width="0.9"/><path d="M183,16L188,10" stroke-width="0.9"/><path d="M191,16L196,10" stroke-width="0.9"/><path d="M199,16L204,10" stroke-width="0.9"/><path d="M207,16L212,10" stroke-width="0.9"/><path d="M215,16L220,10" stroke-width="0.9"/><path d="M223,16L228,10" stroke-width="0.9"/><path d="M231,16L236,10" stroke-width="0.9"/><path d="M239,16L244,10" stroke-width="0.9"/><path d="M247,16L252,10" stroke-width="0.9"/><path d="M255,16L260,10" stroke-width="0.9"/><path d="M263,16L268,10" stroke-width="0.9"/><path d="M271,16L276,10" stroke-width="0.9"/><path d="M279,16L284,10" stroke-width="0.9"/><path d="M287,16L292,10" stroke-width="0.9"/><path d="M295,16L300,10" stroke-width="0.9"/><path d="M303,16L308,10" stroke-width="0.9"/><path d="M311,16L316,10" stroke-width="0.9"/><path d="M60,16L66.8,46.3" stroke-width="1.5"/><circle cx="66.8" cy="46.3" r="7" class="uf" fill="currentColor" fill-opacity="0.45" stroke="none"/><circle cx="66.8" cy="46.3" r="7" stroke-width="1.4"/><path d="M60,16L60,53" stroke-width="0.8" stroke-dasharray="2 3"/><text x="60" y="172" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">25 cm</text><text x="60" y="188" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 s</text><path d="M150,16L176.8,136" stroke-width="1.5"/><circle cx="176.8" cy="136" r="7" class="uf" fill="currentColor" fill-opacity="0.45" stroke="none"/><circle cx="176.8" cy="136" r="7" stroke-width="1.4"/><path d="M150,16L150,145" stroke-width="0.8" stroke-dasharray="2 3"/><text x="150" y="172" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">1 m</text><text x="150" y="188" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2 s</text><path d="M262,16L277.2,83.8" stroke-width="1.5"/><circle cx="277.2" cy="83.8" r="7" class="uf" fill="currentColor" fill-opacity="0.45" stroke="none"/><circle cx="277.2" cy="83.8" r="7" stroke-width="1.4"/><path d="M262,16L262,91.5" stroke-width="0.8" stroke-dasharray="2 3"/><text x="262" y="172" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">56 cm</text><text x="262" y="188" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1.5 s</text>
</svg>
<figcaption>To double the period, take four times the length.</figcaption>
</figure>

:::formula Period of a simple pendulum
$$T=2\pi\sqrt{\frac Lg}$$

small swings; L from the support to the centre of the bob
:::

A pendulum that takes 1 s for each way, T = 2 s, is a **[[seconds pendulum|seconds-pendulum]]**:

$$L=\frac{gT^2}{4\pi^2}=\frac{9.8\times4}{39.5}$$

$$=0.99\ \text{m}$$

```ng-derive
id: derive-pendulum-shm
title: Derive the period of a simple pendulum
prompt: Show that a simple pendulum makes SHM for small angles and derive its period. Draw the bob with its forces.
time: 8
check: Sketch with tension, mg and its two parts | 1
check: Restoring torque $\tau=-mgL\sin\theta$ | 1
check: $\tau=I\alpha$ with $I=mL^2$: $\alpha=-\frac gL\sin\theta$ | 1
check: Small angle: $\sin\theta\approx\theta$, so $\alpha=-\frac gL\theta$, an SHM | 1
check: $\omega=\sqrt{g/L}$, $T=2\pi\sqrt{L/g}$ | 1
```

```ng-mnemonic
id: mn-spring-swing
title: Does the mass matter?
trick: **Spring: weigh it. Swing: measure it.**
meaning: T of a spring needs the mass, not g. T of a pendulum needs the length and g, not the mass.
prompt: Which period depends on the mass, that of a spring or that of a pendulum?
```

```ng-video
id: video-pendulum
title: Pendulums | Oscillations and mechanical waves | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=WPa5IgLgDyQ
channel: Khan Academy Physics
note: Tie a key to a thread of 25 cm and time ten swings. Do you get 10 s?
```

```ng-graph
id: pend-graph
title: Period against length
x: length (m) | 0 | 2
y: period (s) | 0 | 6
curve: this place | 2*pi*sqrt(x/g)
curve: Earth | 2*pi*sqrt(x/9.8)
slider: g | g (m/s²) | 1.6 | 25 | 0.2 | 9.8
preset: Moon | g=1.6
preset: Mars | g=3.8
preset: Jupiter | g=25
note: Read T at 0.5 m and at 2 m. Four times the length, twice the time, on every world.
```

```ng-numerical
id: length-num
title: Make a clock
question: How long must a pendulum be to have a period of {{T}} s? (g = 9.8 m s⁻²)
var: T | 0.8 | 3 | 0.2
answer: 9.8*T^2/(4*pi^2)*100
unit: cm
dp: 0
tol: 3
step: $L=\dfrac{gT^2}{4\pi^2}=\dfrac{9.8\times{{T}}^2}{39.5}$
step: $={{9.8*T^2/(4*pi^2):3}}$ m, about **{{9.8*T^2/(4*pi^2)*100:0}} cm**
```

**In one breath:** T = 2π√(L/g): length and g, nothing else.

## The pendulum travels

<figure class="fig" id="car">
<svg viewBox="0 0 340 134" role="img" aria-label="A pendulum in a car that speeds up hangs back; the felt pull is the diagonal of g and a" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,126L150,126" stroke-width="1.8"/><path d="M19,126L14,131" stroke-width="0.8"/><path d="M28,126L23,131" stroke-width="0.8"/><path d="M37,126L32,131" stroke-width="0.8"/><path d="M46,126L41,131" stroke-width="0.8"/><path d="M55,126L50,131" stroke-width="0.8"/><path d="M64,126L59,131" stroke-width="0.8"/><path d="M73,126L68,131" stroke-width="0.8"/><path d="M82,126L77,131" stroke-width="0.8"/><path d="M91,126L86,131" stroke-width="0.8"/><path d="M100,126L95,131" stroke-width="0.8"/><path d="M109,126L104,131" stroke-width="0.8"/><path d="M118,126L113,131" stroke-width="0.8"/><path d="M127,126L122,131" stroke-width="0.8"/><path d="M136,126L131,131" stroke-width="0.8"/><path d="M145,126L140,131" stroke-width="0.8"/><rect x="28" y="46" width="108" height="66" rx="8" class="uf" fill="currentColor" fill-opacity="0.08" stroke="none"/><rect x="28" y="46" width="108" height="66" rx="8" stroke-width="1.6"/><circle cx="50" cy="118" r="8" stroke-width="1.6"/><circle cx="114" cy="118" r="8" stroke-width="1.6"/><path d="M82,46L82,104" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M82,46L60,92" stroke-width="1.6"/><circle cx="60" cy="92" r="7" class="uf" fill="currentColor" fill-opacity="0.5" stroke="none"/><circle cx="60" cy="92" r="7" stroke-width="1.4"/><path d="M64,32L97,32" stroke-width="2"/><path d="M104,32L97,35.5L97,28.5Z" fill="currentColor" stroke="none"/><text x="108" y="36" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">a</text><path d="M230,30L230,103" stroke-width="2.2"/><path d="M230,110L226.5,103L233.5,103Z" fill="currentColor" stroke="none"/><text x="238" y="74" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">g</text><path d="M230,30L193,30" stroke-width="2.2"/><path d="M186,30L193,26.5L193,33.5Z" fill="currentColor" stroke="none"/><text x="204" y="24" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a</text><path d="M230,30L189.4,103.9" stroke-width="2.8" stroke="#E0B400"/><path d="M186,110L186.3,102.2L192.4,105.6Z" fill="#E0B400" stroke="none"/><path d="M186,30L186,110" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M230,110L186,110" stroke-width="0.8" stroke-dasharray="3 3"/><text x="200" y="82" font-size="12" text-anchor="start" fill="currentColor" stroke="none"></text><text x="250" y="110" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">√(g² + a²)</text><text x="250" y="94" font-size="11" text-anchor="start" fill="currentColor" stroke="none">felt pull</text>
</svg>
<figcaption>In a car that speeds up, a new home, and a stronger pull.</figcaption>
</figure>

Where g is smaller, a pendulum is slower. On the Moon (1.7 m/s²) every swing takes √(9.8/1.7) = **2.4 times** as long. A spring knows nothing of g, and a wristwatch with it: puzzle 5.

In a vehicle with an acceleration a, use the pull that is **felt** there:

- Lift speeding **up**: g + a, quicker. Speeding down: g − a, slower.
- Lift in free fall: nothing is felt. It does not swing at all.
- Car speeding up, or a bend with a = v²/r: √(g² + a²), quicker, about a slanting home.

```ng-numerical
id: lift-num
title: A pendulum in a lift
question: A pendulum has T = 2.00 s at rest. What is its period in a lift that speeds up with {{a}} m s⁻² upwards? (g = 9.8 m s⁻²)
var: a | 1 | 4 | 0.5
answer: 2*sqrt(9.8/(9.8+a))
unit: s
dp: 2
tol: 1.5
step: Felt pull: $9.8+{{a}}={{9.8+a:1}}$ m s⁻²
step: $T=2.00\times\sqrt{\dfrac{9.8}{ {{9.8+a:1}} }}=$ **{{2*sqrt(9.8/(9.8+a)):2}} s**
```

**In one breath:** Put the felt pull in the place of g.

## Things that float

<figure class="fig" id="cork">
<svg viewBox="0 0 340 172" role="img" aria-label="A floating block at rest and pressed down by x: the extra upthrust drives it back" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M26,60L146,60L146,148L26,148Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M26,60L146,60" stroke-width="1.4"/><path d="M26,40L26,148L146,148L146,40" stroke-width="1.8"/><rect x="68" y="24" width="36" height="72" rx="0" class="uf" fill="currentColor" fill-opacity="0.45" stroke="none"/><rect x="68" y="24" width="36" height="72" rx="0" stroke-width="1.8"/><path d="M176,60L296,60L296,148L176,148Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M176,60L296,60" stroke-width="1.4"/><path d="M176,40L176,148L296,148L296,40" stroke-width="1.8"/><rect x="218" y="44" width="36" height="72" rx="0" class="uf" fill="currentColor" fill-opacity="0.45" stroke="none"/><rect x="218" y="44" width="36" height="72" rx="0" stroke-width="1.8"/><path d="M62,60L62,91" stroke-width="1.4"/><path d="M62,96L59.5,91L64.5,91Z" fill="currentColor" stroke="none"/><path d="M62,96L62,65" stroke-width="1.4"/><path d="M62,60L64.5,65L59.5,65Z" fill="currentColor" stroke="none"/><text x="56" y="82" font-size="12.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">d</text><path d="M200,96L218,96" stroke-width="1" stroke-dasharray="3 3"/><path d="M208,96L208,109" stroke-width="2.4" stroke="#E0B400"/><path d="M208,116L204.5,109L211.5,109Z" fill="#E0B400" stroke="none"/><text x="200" y="111" font-size="12.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M236,142L236,126" stroke-width="2.6"/><path d="M236,119L239.5,126L232.5,126Z" fill="currentColor" stroke="none"/><text x="244" y="140" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">upthrust</text><text x="86" y="166" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">at rest</text><text x="236" y="166" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">pressed down by x</text>
</svg>
<figcaption>Pressed down by x, it pushes more liquid away: that is the extra upthrust.</figcaption>
</figure>

A floating block of base area S dips in by d: the liquid pushed away weighs as much as the block, ρ<sub>l</sub>Sdg = mg. Press it down by x more, and the extra upthrust is

$$F=-\rho_l\,S\,g\,x$$

In step with x, towards home: SHM with k = ρ<sub>l</sub>Sg. With m = ρ<sub>l</sub>Sd:

:::formula Bobbing of a floating block
$$T=2\pi\sqrt{\frac dg}$$

d = depth under the surface at rest
:::

For a cork of height h and density ρ, d = hρ/ρ<sub>l</sub>.

```ng-numerical
id: cork-num
title: A bobbing log
question: A wooden block {{h}} cm high, density {{r}} g cm⁻³, floats upright in water. How long does it take to bob once? (g = 9.8 m s⁻²)
var: h | 10 | 50 | 5
var: r | 0.5 | 0.9 | 0.1
answer: 2*pi*sqrt(h*r/980)
unit: s
dp: 2
tol: 3
step: Depth under water: $d={{h}}\times{{r}}={{h*r:1}}$ cm
step: $T=2\pi\sqrt{\dfrac{ {{h*r/100:3}} }{9.8}}=$ **{{2*pi*sqrt(h*r/980):2}} s**
```

**In one breath:** Press by x, and x more liquid pushes back.

## Liquid in a U-tube

<figure class="fig" id="utube">
<svg viewBox="0 0 340 178" role="img" aria-label="Liquid in a U-tube, level and displaced: one side is 2x higher than the other" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,20L24,110L24,110L25,117.3L27.8,124.4L32.4,131L38.7,137L46.5,142.2L55.5,146.4L65.5,149.5L76.1,151.4L87,152L97.9,151.4L108.5,149.5L118.5,146.4L127.5,142.2L135.3,137L141.6,131L146.2,124.4L149,117.3L150,110L150,20" stroke-width="2"/><path d="M54,20L54,110L54,110L54.7,113.3L56.9,116.5L60.3,119.4L64.9,121.9L70.5,123.9L76.8,125.2L83.6,125.9L90.4,125.9L97.2,125.2L103.5,123.9L109.1,121.9L113.7,119.4L117.1,116.5L119.3,113.3L120,110L120,20" stroke-width="2"/><path d="M24,72L24,110L24,110L25,117.3L27.8,124.4L32.4,131L38.7,137L46.5,142.2L55.5,146.4L65.5,149.5L76.1,151.4L87,152L97.9,151.4L108.5,149.5L118.5,146.4L127.5,142.2L135.3,137L141.6,131L146.2,124.4L149,117.3L150,110L150,72L120,72L120,110L119.3,113.3L117.1,116.5L113.7,119.4L109.1,121.9L103.5,123.9L97.2,125.2L90.4,125.9L83.6,125.9L76.8,125.2L70.5,123.9L64.9,121.9L60.3,119.4L56.9,116.5L54.7,113.3L54,110L54,72Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M24,72L54,72" stroke-width="1.6"/><path d="M120,72L150,72" stroke-width="1.6"/><path d="M192,20L192,110L192,110L193,117.3L195.8,124.4L200.4,131L206.7,137L214.5,142.2L223.5,146.4L233.5,149.5L244.1,151.4L255,152L265.9,151.4L276.5,149.5L286.5,146.4L295.5,142.2L303.3,137L309.6,131L314.2,124.4L317,117.3L318,110L318,20" stroke-width="2"/><path d="M222,20L222,110L222,110L222.7,113.3L224.9,116.5L228.3,119.4L232.9,121.9L238.5,123.9L244.8,125.2L251.6,125.9L258.4,125.9L265.2,125.2L271.5,123.9L277.1,121.9L281.7,119.4L285.1,116.5L287.3,113.3L288,110L288,20" stroke-width="2"/><path d="M192,96L192,110L192,110L193,117.3L195.8,124.4L200.4,131L206.7,137L214.5,142.2L223.5,146.4L233.5,149.5L244.1,151.4L255,152L265.9,151.4L276.5,149.5L286.5,146.4L295.5,142.2L303.3,137L309.6,131L314.2,124.4L317,117.3L318,110L318,48L288,48L288,110L287.3,113.3L285.1,116.5L281.7,119.4L277.1,121.9L271.5,123.9L265.2,125.2L258.4,125.9L251.6,125.9L244.8,125.2L238.5,123.9L232.9,121.9L228.3,119.4L224.9,116.5L222.7,113.3L222,110L222,96Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M192,96L222,96" stroke-width="1.6"/><path d="M288,48L318,48" stroke-width="1.6"/><path d="M186,72L326,72" stroke-width="1" stroke-dasharray="4 3"/><path d="M304,72L304,55" stroke-width="2.4" stroke="#E0B400"/><path d="M304,48L307.5,55L300.5,55Z" fill="#E0B400" stroke="none"/><path d="M207,72L207,89" stroke-width="2.4" stroke="#E0B400"/><path d="M207,96L203.5,89L210.5,89Z" fill="#E0B400" stroke="none"/><text x="282" y="64" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="236" y="88" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="87" y="172" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">level: home</text><text x="255" y="172" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2x too high on one side</text>
</svg>
<figcaption>One side falls by x, the other rises by x: the pull comes from a column 2x high.</figcaption>
</figure>

Suck at one end and let go. One side stands **2x** higher than the other, and the weight of that extra column drives the **whole** liquid, length l, back:

$$F=-2\rho Sg\,x,\qquad m=\rho Sl$$

:::formula Liquid in a U-tube
$$T=2\pi\sqrt{\frac{l}{2g}}$$

l = whole length of the liquid; its density cancels
:::

```ng-explain
id: utube-check
prompt: Which swings faster in the same tube, 40 cm of mercury or 40 cm of water? Forget friction.
lines: 2
answer: Equally fast. Mercury is pulled 13.6 times as hard and is 13.6 times as heavy. T = 2π√(0.20/9.8) = 0.90 s for both.
```

**In one breath:** Pull from 2x, mass from all of l.

## One formula, five clocks

<figure class="fig" id="dish">
<svg viewBox="0 0 340 146" role="img" aria-label="A small ball sliding in a round bowl of radius R moves like a pendulum of length R" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M31,108.3L35,111.2L39.1,114L43.3,116.6L47.6,119L52.1,121.2L56.6,123.2L61.2,125.1L65.9,126.7L70.6,128.1L75.4,129.3L80.3,130.3L85.2,131L90.1,131.6L95,131.9L100,132L105,131.9L109.9,131.6L114.8,131L119.7,130.3L124.6,129.3L129.4,128.1L134.1,126.7L138.8,125.1L143.4,123.2L147.9,121.2L152.4,119L156.7,116.6L160.9,114L165,111.2L169,108.3" stroke-width="2.4"/><path d="M100,20L100,132" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M100,20L143.1,116.8" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="143.1" cy="116.8" r="6" class="uf" fill="currentColor" fill-opacity="0.6" stroke="none"/><circle cx="143.1" cy="116.8" r="6" stroke-width="1.4"/><circle cx="100" cy="20" r="3" fill="currentColor" stroke="none"/><text x="130" y="70" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">R</text><path d="M100,50L100.4,50L100.8,50L101.3,50L101.7,50L102.1,49.9L102.5,49.9L102.9,49.9L103.3,49.8L103.8,49.8L104.2,49.7L104.6,49.6L105,49.6L105.4,49.5L105.8,49.4L106.2,49.3L106.6,49.3L107.1,49.2L107.5,49.1L107.9,49L108.3,48.8L108.7,48.7L109.1,48.6L109.5,48.5L109.9,48.3L110.3,48.2L110.7,48L111,47.9L111.4,47.7L111.8,47.6L112.2,47.4" stroke-width="1.4"/><text x="105" y="64" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="200" y="46" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">a slide in a bowl</text><text x="200" y="62" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">of radius R is a</text><text x="200" y="78" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">pendulum without</text><text x="200" y="94" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">a string: L = R</text>
</svg>
<figcaption>A ball sliding in a smooth bowl: the bowl does the work of the string.</figcaption>
</figure>

Whenever **gravity** drives the body home, the mass cancels, and what is left is a length:

$$T=2\pi\sqrt{\frac{\ell}{g}}$$

```ng-fill
id: five-fill
title: Which length goes in?
cols: What swings | The length
row: simple pendulum | [[length L to the centre of the bob]]
row: block hanging on a spring | [[stretch d at rest]]
row: floating block | [[depth d under the surface]]
row: liquid in a U-tube | [[half the liquid, l/2]]
row: small ball sliding in a bowl | [[radius R of the bowl]]
```

For anything new, go four steps: **1** find home · **2** move it by x · **3** write the force that is left · **4** compare it with −kx and read off ω² = k/m.

```ng-mnemonic
id: mn-four
title: Four steps to every SHM proof
trick: **Home, Push, Pull, Match**
meaning: **Home:** where do the forces balance? **Push:** move it by x. **Pull:** which force is left over? **Match:** compare with −kx, then ω² = k/m.
prompt: What are the four steps to show that a motion is simple harmonic?
```

**In one breath:** Home, push, pull, match: then ω² = k/m.

## Swings that die away

<figure class="fig" id="damp">
<svg viewBox="0 0 340 140" role="img" aria-label="A swing that dies away: each peak is lower than the last, the period stays" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,134L24,18" stroke-width="1.3"/><path d="M24,12L27,18L21,18Z" fill="currentColor" stroke="none"/><path d="M24,74L328,74" stroke-width="1.3"/><path d="M334,74L328,77L328,71Z" fill="currentColor" stroke="none"/><text x="334" y="88" font-size="11" text-anchor="end" fill="currentColor" stroke="none">t</text><text x="31" y="19" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M24,20L25.3,21L26.7,23.1L28,26.3L29.4,30.3L30.7,35.3L32.1,41L33.4,47.3L34.8,54L36.1,61.1L37.4,68.3L38.8,75.6L40.1,82.6L41.5,89.4L42.8,95.8L44.2,101.5L45.5,106.7L46.9,111L48.2,114.5L49.5,117.1L50.9,118.7L52.2,119.4L53.6,119.1L54.9,117.8L56.3,115.7L57.6,112.7L59,108.9L60.3,104.5L61.6,99.5L63,94L64.3,88.2L65.7,82.2L67,76.1L68.4,70.1L69.7,64.3L71.1,58.7L72.4,53.6L73.7,48.9L75.1,44.9L76.4,41.6L77.8,39L79.1,37.1L80.5,36.1L81.8,35.9L83.2,36.5L84.5,37.9L85.8,40L87.2,42.8L88.5,46.2L89.9,50.2L91.2,54.5L92.6,59.3L93.9,64.2L95.3,69.3L96.6,74.4L97.9,79.4L99.3,84.2L100.6,88.7L102,92.9L103.3,96.6L104.7,99.7L106,102.2L107.4,104.1L108.7,105.4L110.1,106L111.4,105.8L112.7,105.1L114.1,103.6L115.4,101.6L116.8,99L118.1,95.9L119.5,92.5L120.8,88.7L122.2,84.6L123.5,80.4L124.8,76.1L126.2,71.8L127.5,67.7L128.9,63.7L130.2,60.1L131.6,56.8L132.9,53.9L134.3,51.4L135.6,49.5L136.9,48.2L138.3,47.4L139.6,47.1L141,47.5L142.3,48.4L143.7,49.8L145,51.7L146.4,54.1L147.7,56.8L149,59.8L150.4,63.1L151.7,66.6L153.1,70.2L154.4,73.8L155.8,77.3L157.1,80.7L158.5,84L159.8,86.9L161.1,89.6L162.5,91.8L163.8,93.7L165.2,95.1L166.5,96L167.9,96.5L169.2,96.5L170.6,96L171.9,95L173.2,93.7L174.6,91.9L175.9,89.8L177.3,87.4L178.6,84.7L180,81.9L181.3,78.9L182.7,75.9L184,72.9L185.3,69.9L186.7,67.1L188,64.5L189.4,62.2L190.7,60.1L192.1,58.3L193.4,56.9L194.8,55.9L196.1,55.3L197.4,55.1L198.8,55.3L200.1,55.8L201.5,56.8L202.8,58.1L204.2,59.7L205.5,61.6L206.9,63.7L208.2,66L209.5,68.5L210.9,71L212.2,73.5L213.6,76L214.9,78.4L216.3,80.7L217.6,82.8L219,84.7L220.3,86.4L221.6,87.7L223,88.7L224.3,89.5L225.7,89.8L227,89.9L228.4,89.6L229.7,88.9L231.1,88L232.4,86.8L233.7,85.3L235.1,83.7L236.4,81.8L237.8,79.8L239.1,77.7L240.5,75.6L241.8,73.5L243.2,71.4L244.5,69.4L245.8,67.6L247.2,65.9L248.5,64.4L249.9,63.1L251.2,62.1L252.6,61.3L253.9,60.9L255.3,60.7L256.6,60.8L258,61.1L259.3,61.8L260.6,62.7L262,63.8L263.3,65.1L264.7,66.5L266,68.2L267.4,69.9L268.7,71.6L270.1,73.4L271.4,75.2L272.7,76.9L274.1,78.5L275.4,80L276.8,81.4L278.1,82.6L279.5,83.5L280.8,84.3L282.2,84.8L283.5,85.1L284.8,85.2L286.2,85L287.5,84.6L288.9,84L290.2,83.1L291.6,82.1L292.9,81L294.3,79.7L295.6,78.3L296.9,76.8L298.3,75.4L299.6,73.9L301,72.4L302.3,71L303.7,69.6L305,68.4L306.4,67.4L307.7,66.4L309,65.7L310.4,65.1L311.7,64.8L313.1,64.6L314.4,64.6L315.8,64.9L317.1,65.3L318.5,65.9L319.8,66.7" stroke-width="2.3"/><path d="M24,20L28.9,21.6L33.9,23.1L38.8,24.6L43.7,26.1L48.6,27.5L53.6,28.8L58.5,30.2L63.4,31.4L68.4,32.7L73.3,33.9L78.2,35.1L83.2,36.2L88.1,37.3L93,38.4L97.9,39.4L102.9,40.5L107.8,41.4L112.7,42.4L117.7,43.3L122.6,44.2L127.5,45.1L132.5,45.9L137.4,46.8L142.3,47.6L147.2,48.3L152.2,49.1L157.1,49.8L162,50.5L167,51.2L171.9,51.9L176.8,52.5L181.8,53.2L186.7,53.8L191.6,54.4L196.6,54.9L201.5,55.5L206.4,56L211.3,56.6L216.3,57.1L221.2,57.6L226.1,58.1L231.1,58.5L236,59L240.9,59.4L245.8,59.8L250.8,60.3L255.7,60.7L260.6,61.1L265.6,61.4L270.5,61.8L275.4,62.2L280.4,62.5L285.3,62.8L290.2,63.2L295.1,63.5L300.1,63.8L305,64.1L309.9,64.4L314.9,64.7L319.8,64.9" stroke-width="1.1" stroke-dasharray="4 3"/><path d="M24,128L28.9,126.4L33.9,124.9L38.8,123.4L43.7,121.9L48.6,120.5L53.6,119.2L58.5,117.8L63.4,116.6L68.4,115.3L73.3,114.1L78.2,112.9L83.2,111.8L88.1,110.7L93,109.6L97.9,108.6L102.9,107.5L107.8,106.6L112.7,105.6L117.7,104.7L122.6,103.8L127.5,102.9L132.5,102.1L137.4,101.2L142.3,100.4L147.2,99.7L152.2,98.9L157.1,98.2L162,97.5L167,96.8L171.9,96.1L176.8,95.5L181.8,94.8L186.7,94.2L191.6,93.6L196.6,93.1L201.5,92.5L206.4,92L211.3,91.4L216.3,90.9L221.2,90.4L226.1,89.9L231.1,89.5L236,89L240.9,88.6L245.8,88.2L250.8,87.7L255.7,87.3L260.6,86.9L265.6,86.6L270.5,86.2L275.4,85.8L280.4,85.5L285.3,85.2L290.2,84.8L295.1,84.5L300.1,84.2L305,83.9L309.9,83.6L314.9,83.3L319.8,83.1" stroke-width="1.1" stroke-dasharray="4 3"/>
</svg>
<figcaption>Friction takes a little energy in every round. The size falls, the period hardly changes.</figcaption>
</figure>

A real swing gets smaller: friction and air take energy. That is **[[damping]]**. To keep it going, something must give energy at the right moment: the hand that pushes a child, the weight in an old clock.

<aside class="side-note"><b>Side note:</b> The book only names damped and forced oscillations; their formulas are not in the syllabus. You will meet resonance again in Class 12 (alternating current).</aside>

```ng-explain
id: damp-check
prompt: A swing has lost half of its amplitude. How much of its energy is left?
lines: 2
answer: A quarter. E = ½kA² goes with the square of A.
```

**In one breath:** Friction eats the size, not the period.

## The six puzzles, answered

1. **The two pulls.** Equally long: T has no A in it.
2. **The turning point.** v = 0, but a = −ω²x is **largest** there.
3. **Half the way.** 30° of 90°: **0.1 s**, not 0.15 s.
4. **Half a spring.** Twice as stiff: **faster**, T falls to 71 %.
5. **The Moon.** The **wristwatch**. The pendulum clock is 2.4 times too slow.
6. **The ball.** Not SHM: its acceleration is always g, never in step with a distance.

```ng-fill
id: say-fill
title: The question says … you write …
cols: The question says | You write
row: “released from rest at x = A” | [[x = A cos ωt]]
row: “starts at home, moving to plus” | [[x = A sin ωt]]
row: “moves between two points 10 cm apart” | [[A = 5 cm]]
row: “speed at a distance x” | [[v = ω√(A² − x²)]]
row: “largest acceleration” | [[ω²A, at the ends]]
row: “show that it is SHM” | [[F = −(constant) · x, then ω² = k/m]]
```

```ng-draw
id: draw-pend
title: Have it ready: the pendulum with its forces
svg: ref: notes#pend
time: 3
```

**In one breath:** Home, how far, how hard: then every swing is one formula.
