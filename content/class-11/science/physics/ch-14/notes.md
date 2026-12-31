# Ch 14 · Waves

Drop a stone in a pond and rings run to the bank. A leaf on the water only bobs. A word crosses a room, but no air crosses with it. One question sorts out the whole chapter: **what moves on, and what only swings?**

:::tip You need from earlier
- **Swing: x = A cos ωt, ω = 2π/T, phase** (Chapter 13).
- **Bulk modulus B, Young’s modulus Y, shear** (Chapter 8).
- **No heat flows: PV<sup>γ</sup> = constant** (Chapter 11).
- **Finding a formula from dimensions** (Chapter 1).
:::

*Read alongside [NCERT Physics Part II, Chapter 14](https://ncert.nic.in/textbook/pdf/keph207.pdf). Gold is always the crest: the place of the largest swing.*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 232" role="img" aria-label="Six puzzles: a cork on waves, a rope shaken slowly and fast, two opposite pulses that meet, air under pressure p and 2p, a pipe open at both ends and one closed at one end, two tuning forks of 440 and 442 hertz" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g transform="translate(6,6)"><rect class="uf" x="0" y="0" width="104" height="106" rx="8" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">where to?</text><path class="u" d="M8,62C9.2,59.6 10.4,57.3 11.7,55.6C12.9,54 14.1,53 15.3,53C16.6,53 17.8,54 19,55.7C20.2,57.3 21.4,59.7 22.7,62C23.9,64.4 25.1,66.7 26.3,68.4C27.6,70.1 28.8,71 30,71C31.2,71 32.4,70 33.7,68.3C34.9,66.6 36.1,64.3 37.3,61.9C38.6,59.6 39.8,57.2 41,55.6C42.2,53.9 43.4,53 44.7,53C45.9,53 47.1,54 48.3,55.7C49.6,57.4 50.8,59.7 52,62.1C53.2,64.5 54.4,66.8 55.7,68.4C56.9,70.1 58.1,71 59.3,71C60.6,71 61.8,70 63,68.3C64.2,66.6 65.4,64.2 66.7,61.9C67.9,59.5 69.1,57.2 70.3,55.5C71.6,53.9 72.8,53 74,53C75.2,53 76.4,54 77.7,55.7C78.9,57.4 80.1,59.8 81.3,62.2C82.6,64.5 83.8,66.8 85,68.5C86.2,70.1 87.4,71 88.7,71C89.9,71 91.1,69.9 92.3,68.2C93.6,66.5 94.8,64.2 96,61.8" stroke-width="1.9"/><rect class="uf" x="47" y="41" width="10" height="13" rx="2" fill-opacity="0.35" stroke="none"/><rect x="47" y="41" width="10" height="13" rx="2" stroke-width="1.3"/><path d="M66,34L87.2,34" stroke-width="1.4" stroke="#E0B400"/><path d="M92,34L86,36.7L86,31.3Z" fill="#E0B400" stroke="none"/></g><g transform="translate(118,6)"><rect class="uf" x="0" y="0" width="104" height="106" rx="8" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">shake faster?</text><path d="M8,36L14,52" stroke-width="1.6"/><path class="u" d="M14,42C15.7,39.9 17.4,37.8 19.1,36.3C20.8,34.9 22.5,34 24.2,34C26,34 27.7,34.9 29.4,36.3C31.1,37.8 32.8,39.9 34.5,42C36.2,44.1 37.9,46.2 39.6,47.7C41.3,49.1 43,50 44.8,50C46.5,50 48.2,49.1 49.9,47.7C51.6,46.2 53.3,44.1 55,42C56.7,39.9 58.4,37.8 60.1,36.3C61.8,34.9 63.5,34 65.2,34C67,34 68.7,34.9 70.4,36.3C72.1,37.8 73.8,39.9 75.5,42C77.2,44.1 78.9,46.2 80.6,47.7C82.3,49.1 84,50 85.8,50C87.5,50 89.2,49.1 90.9,47.7C92.6,46.2 94.3,44.1 96,42" stroke-width="1.9"/><path class="u" d="M14,70C14.7,67.9 15.4,65.8 16.1,64.3C16.7,62.9 17.4,62 18.1,62C18.8,62 19.5,62.9 20.2,64.3C20.8,65.8 21.5,67.9 22.2,70C22.9,72.1 23.6,74.2 24.2,75.7C24.9,77.1 25.6,78 26.3,78C27,78 27.7,77.1 28.3,75.7C29,74.2 29.7,72.1 30.4,70C31.1,67.9 31.8,65.8 32.4,64.3C33.1,62.9 33.8,62 34.5,62C35.2,62 35.9,62.9 36.5,64.3C37.2,65.8 37.9,67.9 38.6,70C39.3,72.1 40,74.2 40.6,75.7C41.3,77.1 42,78 42.7,78C43.4,78 44.1,77.1 44.7,75.7C45.4,74.2 46.1,72.1 46.8,70C47.5,67.9 48.2,65.8 48.8,64.3C49.5,62.9 50.2,62 50.9,62C51.6,62 52.3,62.9 52.9,64.3C53.6,65.8 54.3,67.9 55,70C55.7,72.1 56.4,74.2 57,75.7C57.7,77.1 58.4,78 59.1,78C59.8,78 60.5,77.1 61.1,75.7C61.8,74.2 62.5,72.1 63.2,70C63.9,67.9 64.6,65.8 65.2,64.3C65.9,62.9 66.6,62 67.3,62C68,62 68.7,62.9 69.3,64.3C70,65.8 70.7,67.9 71.4,70C72.1,72.1 72.8,74.2 73.4,75.7C74.1,77.1 74.8,78 75.5,78C76.2,78 76.9,77.1 77.5,75.7C78.2,74.2 78.9,72.1 79.6,70C80.3,67.9 81,65.8 81.6,64.3C82.3,62.9 83,62 83.7,62C84.4,62 85.1,62.9 85.7,64.3C86.4,65.8 87.1,67.9 87.8,70C88.5,72.1 89.2,74.2 89.8,75.7C90.5,77.1 91.2,78 91.9,78C92.6,78 93.3,77.1 93.9,75.7C94.6,74.2 95.3,72.1 96,70" stroke-width="1.9"/></g><g transform="translate(230,6)"><rect class="uf" x="0" y="0" width="104" height="106" rx="8" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">all gone?</text><path class="u" d="M8,40C10,40 11.9,40 13.9,39.8C15.8,39.6 17.8,39 19.7,37C21.7,35.1 23.6,31.4 25.6,29.3C27.6,27.3 29.5,28 31.5,30.6C33.4,33.2 35.4,36.5 37.3,38C39.3,39.5 41.2,39.8 43.2,39.9C45.2,40 47.1,40 49.1,40C51,40 53,40 54.9,40C56.9,40 58.8,40 60.8,40.1C62.8,40.2 64.7,40.5 66.7,42C68.6,43.5 70.6,46.8 72.5,49.4C74.5,52 76.4,52.7 78.4,50.7C80.4,48.6 82.3,44.9 84.3,43C86.2,41 88.2,40.4 90.1,40.2C92.1,40 94,40 96,40" stroke-width="1.9"/><path d="M34,22L44,22" stroke-width="1.3" stroke="#E0B400"/><path d="M48,22L43,24.2L43,19.8Z" fill="#E0B400" stroke="none"/><path d="M70,58L60,58" stroke-width="1.3" stroke="#E0B400"/><path d="M56,58L61,55.8L61,60.2Z" fill="#E0B400" stroke="none"/><path class="u" d="M8,76L96,76" stroke-width="1.9"/></g><g transform="translate(6,120)"><rect class="uf" x="0" y="0" width="104" height="106" rx="8" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">twice the pressure?</text><rect x="10" y="34" width="38" height="42" rx="4" stroke-width="1.3"/><rect x="56" y="34" width="38" height="42" rx="4" stroke-width="1.3"/><circle class="uf" cx="17" cy="42" r="1.6" stroke="none"/><circle class="uf" cx="25" cy="42" r="1.6" stroke="none"/><circle class="uf" cx="33" cy="42" r="1.6" stroke="none"/><circle class="uf" cx="41" cy="42" r="1.6" stroke="none"/><circle class="uf" cx="20" cy="51" r="1.6" stroke="none"/><circle class="uf" cx="28" cy="51" r="1.6" stroke="none"/><circle class="uf" cx="36" cy="51" r="1.6" stroke="none"/><circle class="uf" cx="44" cy="51" r="1.6" stroke="none"/><circle class="uf" cx="17" cy="60" r="1.6" stroke="none"/><circle class="uf" cx="25" cy="60" r="1.6" stroke="none"/><circle class="uf" cx="33" cy="60" r="1.6" stroke="none"/><circle class="uf" cx="41" cy="60" r="1.6" stroke="none"/><circle class="uf" cx="20" cy="69" r="1.6" stroke="none"/><circle class="uf" cx="28" cy="69" r="1.6" stroke="none"/><circle class="uf" cx="61" cy="39" r="1.6" stroke="none"/><circle class="uf" cx="66.6" cy="39" r="1.6" stroke="none"/><circle class="uf" cx="72.2" cy="39" r="1.6" stroke="none"/><circle class="uf" cx="77.8" cy="39" r="1.6" stroke="none"/><circle class="uf" cx="83.4" cy="39" r="1.6" stroke="none"/><circle class="uf" cx="89" cy="39" r="1.6" stroke="none"/><circle class="uf" cx="63.5" cy="45" r="1.6" stroke="none"/><circle class="uf" cx="69.1" cy="45" r="1.6" stroke="none"/><circle class="uf" cx="74.7" cy="45" r="1.6" stroke="none"/><circle class="uf" cx="80.3" cy="45" r="1.6" stroke="none"/><circle class="uf" cx="85.9" cy="45" r="1.6" stroke="none"/><circle class="uf" cx="91.5" cy="45" r="1.6" stroke="none"/><circle class="uf" cx="61" cy="51" r="1.6" stroke="none"/><circle class="uf" cx="66.6" cy="51" r="1.6" stroke="none"/><circle class="uf" cx="72.2" cy="51" r="1.6" stroke="none"/><circle class="uf" cx="77.8" cy="51" r="1.6" stroke="none"/><circle class="uf" cx="83.4" cy="51" r="1.6" stroke="none"/><circle class="uf" cx="89" cy="51" r="1.6" stroke="none"/><circle class="uf" cx="63.5" cy="57" r="1.6" stroke="none"/><circle class="uf" cx="69.1" cy="57" r="1.6" stroke="none"/><circle class="uf" cx="74.7" cy="57" r="1.6" stroke="none"/><circle class="uf" cx="80.3" cy="57" r="1.6" stroke="none"/><circle class="uf" cx="85.9" cy="57" r="1.6" stroke="none"/><circle class="uf" cx="91.5" cy="57" r="1.6" stroke="none"/><circle class="uf" cx="61" cy="63" r="1.6" stroke="none"/><circle class="uf" cx="66.6" cy="63" r="1.6" stroke="none"/><circle class="uf" cx="72.2" cy="63" r="1.6" stroke="none"/><circle class="uf" cx="77.8" cy="63" r="1.6" stroke="none"/><circle class="uf" cx="83.4" cy="63" r="1.6" stroke="none"/><circle class="uf" cx="89" cy="63" r="1.6" stroke="none"/><circle class="uf" cx="63.5" cy="69" r="1.6" stroke="none"/><circle class="uf" cx="69.1" cy="69" r="1.6" stroke="none"/><circle class="uf" cx="74.7" cy="69" r="1.6" stroke="none"/><circle class="uf" cx="80.3" cy="69" r="1.6" stroke="none"/><circle class="uf" cx="85.9" cy="69" r="1.6" stroke="none"/><circle class="uf" cx="91.5" cy="69" r="1.6" stroke="none"/><text x="29" y="29" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">p</text><text x="75" y="29" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2p</text></g><g transform="translate(118,120)"><rect class="uf" x="0" y="0" width="104" height="106" rx="8" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">one end shut</text><path d="M12,36L92,36" stroke-width="1.7"/><path d="M12,48L92,48" stroke-width="1.7"/><path d="M12,64L92,64" stroke-width="1.7"/><path d="M12,76L92,76" stroke-width="1.7"/><path d="M92,64L92,76" stroke-width="3"/><text x="52" y="29" font-size="10" text-anchor="middle" fill="currentColor" stroke="none">open · open</text><text x="52" y="60" font-size="10" text-anchor="middle" fill="currentColor" stroke="none">open · shut</text></g><g transform="translate(230,120)"><rect class="uf" x="0" y="0" width="104" height="106" rx="8" fill-opacity="0.05" stroke="none"/><rect x="0" y="0" width="104" height="106" rx="8" stroke-width="1.2"/><circle cx="13" cy="13" r="9" fill="currentColor" stroke="none"/><text x="13" y="17" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><text x="52" y="99" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">440 with 442</text><path d="M27,36L27,54" stroke-width="1.8"/><path d="M37,36L37,54" stroke-width="1.8"/><path d="M27,54Q27,61 32,61Q37,61 37,54" stroke-width="1.8"/><path d="M32,61L32,76" stroke-width="1.8"/><path d="M67,36L67,54" stroke-width="1.8"/><path d="M77,36L77,54" stroke-width="1.8"/><path d="M67,54Q67,61 72,61Q77,61 77,54" stroke-width="1.8"/><path d="M72,61L72,76" stroke-width="1.8"/><text x="32" y="30" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">440</text><text x="72" y="30" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">442</text></g>
</svg>
<figcaption>Six puzzles. Guess first.</figcaption>
</figure>

1. Ten waves pass under a cork. Where is the cork now?
2. You shake a rope twice as fast. Does the wave run twice as fast?
3. A hill and an equal valley meet on a rope. For a moment the rope is flat. How can both come out again?
4. The air pressure doubles, the temperature stays. How much faster is sound?
5. You shut one end of an open pipe. Does it sound higher or lower?
6. Tuning forks of 440 Hz and 442 Hz sound together. What do you hear?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The section “The six puzzles, answered” returns to all of them.
```

**In one breath:** What moves on, and what only swings?

## A push is handed on

<figure class="fig" id="chain">
<svg viewBox="0 0 340 158" role="img" aria-label="Seven balls joined by springs: a push on the first ball is handed on from ball to ball while each ball stays near its own place" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M37,28L38.5,24L41.5,32L44.5,24L47.5,32L50.5,24L53.5,32L56.5,24L59.5,32L61,28" stroke-width="1.1"/><path d="M75,28L76.5,24L79.5,32L82.5,24L85.5,32L88.5,24L91.5,32L94.5,24L97.5,32L99,28" stroke-width="1.1"/><path d="M113,28L114.5,24L117.5,32L120.5,24L123.5,32L126.5,24L129.5,32L132.5,24L135.5,32L137,28" stroke-width="1.1"/><path d="M151,28L152.5,24L155.5,32L158.5,24L161.5,32L164.5,24L167.5,32L170.5,24L173.5,32L175,28" stroke-width="1.1"/><path d="M189,28L190.5,24L193.5,32L196.5,24L199.5,32L202.5,24L205.5,32L208.5,24L211.5,32L213,28" stroke-width="1.1"/><path d="M227,28L228.5,24L231.5,32L234.5,24L237.5,32L240.5,24L243.5,32L246.5,24L249.5,32L251,28" stroke-width="1.1"/><circle class="uf" cx="30" cy="28" r="6.5" stroke="none"/><circle class="uf" cx="68" cy="28" r="6.5" stroke="none"/><circle class="uf" cx="106" cy="28" r="6.5" stroke="none"/><circle class="uf" cx="144" cy="28" r="6.5" stroke="none"/><circle class="uf" cx="182" cy="28" r="6.5" stroke="none"/><circle class="uf" cx="220" cy="28" r="6.5" stroke="none"/><circle class="uf" cx="258" cy="28" r="6.5" stroke="none"/><text x="338" y="32" font-size="11" text-anchor="end" fill="currentColor" stroke="none">at rest</text><path d="M51,66L51.8,62L53.2,70L54.8,62L56.2,70L57.8,62L59.2,70L60.8,62L62.2,70L63,66" stroke-width="1.1"/><path d="M77,66L78.4,62L81.1,70L83.9,62L86.6,70L89.4,62L92.1,70L94.9,62L97.6,70L99,66" stroke-width="1.1"/><path d="M113,66L114.5,62L117.5,70L120.5,62L123.5,70L126.5,62L129.5,70L132.5,62L135.5,70L137,66" stroke-width="1.1"/><path d="M151,66L152.5,62L155.5,70L158.5,62L161.5,70L164.5,62L167.5,70L170.5,62L173.5,70L175,66" stroke-width="1.1"/><path d="M189,66L190.5,62L193.5,70L196.5,62L199.5,70L202.5,62L205.5,70L208.5,62L211.5,70L213,66" stroke-width="1.1"/><path d="M227,66L228.5,62L231.5,70L234.5,62L237.5,70L240.5,62L243.5,70L246.5,62L249.5,70L251,66" stroke-width="1.1"/><circle cx="44" cy="66" r="6.5" fill="#E0B400" stroke="none"/><circle class="uf" cx="70" cy="66" r="6.5" stroke="none"/><circle class="uf" cx="106" cy="66" r="6.5" stroke="none"/><circle class="uf" cx="144" cy="66" r="6.5" stroke="none"/><circle class="uf" cx="182" cy="66" r="6.5" stroke="none"/><circle class="uf" cx="220" cy="66" r="6.5" stroke="none"/><circle class="uf" cx="258" cy="66" r="6.5" stroke="none"/><text x="338" y="70" font-size="11" text-anchor="end" fill="currentColor" stroke="none">a push</text><path d="M41,104L43,100L47,108L51,100L55,108L59,100L63,108L67,100L71,108L73,104" stroke-width="1.1"/><path d="M87,104L87.9,100L89.8,108L91.7,100L93.6,108L95.4,100L97.3,108L99.2,100L101.1,108L102,104" stroke-width="1.1"/><path d="M116,104L117.3,100L119.9,108L122.6,100L125.2,108L127.8,100L130.4,108L133.1,100L135.7,108L137,104" stroke-width="1.1"/><path d="M151,104L152.5,100L155.5,108L158.5,100L161.5,108L164.5,100L167.5,108L170.5,100L173.5,108L175,104" stroke-width="1.1"/><path d="M189,104L190.5,100L193.5,108L196.5,100L199.5,108L202.5,100L205.5,108L208.5,100L211.5,108L213,104" stroke-width="1.1"/><path d="M227,104L228.5,100L231.5,108L234.5,100L237.5,108L240.5,100L243.5,108L246.5,100L249.5,108L251,104" stroke-width="1.1"/><circle class="uf" cx="34" cy="104" r="6.5" stroke="none"/><circle cx="80" cy="104" r="6.5" fill="#E0B400" stroke="none"/><circle class="uf" cx="109" cy="104" r="6.5" stroke="none"/><circle class="uf" cx="144" cy="104" r="6.5" stroke="none"/><circle class="uf" cx="182" cy="104" r="6.5" stroke="none"/><circle class="uf" cx="220" cy="104" r="6.5" stroke="none"/><circle class="uf" cx="258" cy="104" r="6.5" stroke="none"/><text x="338" y="108" font-size="11" text-anchor="end" fill="currentColor" stroke="none">handed on</text><path d="M37,142L38.5,138L41.5,146L44.5,138L47.5,146L50.5,138L53.5,146L56.5,138L59.5,146L61,142" stroke-width="1.1"/><path d="M75,142L76.7,138L80.1,146L83.4,138L86.8,146L90.2,138L93.6,146L96.9,138L100.3,146L102,142" stroke-width="1.1"/><path d="M116,142L118.1,138L122.2,146L126.3,138L130.4,146L134.6,138L138.7,146L142.8,138L146.9,146L149,142" stroke-width="1.1"/><path d="M163,142L163.9,138L165.8,146L167.7,138L169.6,146L171.4,138L173.3,146L175.2,138L177.1,146L178,142" stroke-width="1.1"/><path d="M192,142L193.3,138L195.9,146L198.6,138L201.2,146L203.8,138L206.4,146L209.1,138L211.7,146L213,142" stroke-width="1.1"/><path d="M227,142L228.5,138L231.5,146L234.5,138L237.5,146L240.5,138L243.5,146L246.5,138L249.5,146L251,142" stroke-width="1.1"/><circle class="uf" cx="30" cy="142" r="6.5" stroke="none"/><circle class="uf" cx="68" cy="142" r="6.5" stroke="none"/><circle class="uf" cx="109" cy="142" r="6.5" stroke="none"/><circle cx="156" cy="142" r="6.5" fill="#E0B400" stroke="none"/><circle class="uf" cx="185" cy="142" r="6.5" stroke="none"/><circle class="uf" cx="220" cy="142" r="6.5" stroke="none"/><circle class="uf" cx="258" cy="142" r="6.5" stroke="none"/><text x="338" y="146" font-size="11" text-anchor="end" fill="currentColor" stroke="none">and on</text><path d="M30,38L30,152" stroke-width="0.6" stroke-dasharray="2 4"/><path d="M68,38L68,152" stroke-width="0.6" stroke-dasharray="2 4"/><path d="M106,38L106,152" stroke-width="0.6" stroke-dasharray="2 4"/><path d="M144,38L144,152" stroke-width="0.6" stroke-dasharray="2 4"/><path d="M182,38L182,152" stroke-width="0.6" stroke-dasharray="2 4"/><path d="M220,38L220,152" stroke-width="0.6" stroke-dasharray="2 4"/><path d="M258,38L258,152" stroke-width="0.6" stroke-dasharray="2 4"/><path d="M4,66L15.2,66" stroke-width="1.8"/><path d="M20,66L14,68.7L14,63.3Z" fill="currentColor" stroke="none"/>
</svg>
<figcaption>Dotted lines: the home of each ball. Gold: where the push has arrived.</figcaption>
</figure>

Push the first ball. It squeezes the spring, the spring pushes the next ball, and so on. **The push runs to the far end; every ball stays near its home.** That is a **[[wave]]**: a disturbance that travels, carrying **energy** but no matter.

Two things are needed: something that pulls back (elastic) and something that has mass (inertia). They are the same two that made a body swing.

:::tip Wind is not sound
In a wind the air itself moves on. In sound only the squeeze moves on.
:::

```ng-explain
id: chain-check
prompt: An engine bumps into a standing train, and the bump runs through all the coaches. What has moved from the first coach to the last? What has not?
lines: 2
answer: The push and its energy have moved. The coaches have not: each one only jerked a little and stayed where it was.
```

**In one breath:** Energy goes, matter stays.

## Three families

A **[[mechanical wave|mechanical-wave]]** needs a material, the **[[medium]]**: ropes, water, sound, earthquakes. The other two families do not.

```ng-fill
id: family-fill
title: Which family?
cols: Wave | Family | Medium needed?
row: sound | [[mechanical]] | [[yes]]
row: light, radio, X-rays | [[electromagnetic]] | [[no]]
row: electrons in a microscope | [[matter waves]] | [[no]]
row: shaking of an earthquake | [[mechanical]] | [[yes]]
```

Light crosses empty space at 3 × 10⁸ m/s; sound cannot cross it at all. This chapter is about mechanical waves. Class 12 brings the others.

**In one breath:** Sound needs a medium, light does not.

## Across or along

<figure class="fig" id="kinds">
<svg viewBox="0 0 340 196" role="img" aria-label="Above: points of a rope swing up and down while the wave runs right. Below: layers of air swing to and fro along the line of the wave, crowded at two places" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="8" y="16" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Transverse</text><circle class="uf" cx="14" cy="60" r="2.6" stroke="none"/><circle class="uf" cx="26" cy="47.1" r="2.6" stroke="none"/><circle class="uf" cx="38" cy="39.1" r="2.6" stroke="none"/><circle class="uf" cx="50" cy="39.1" r="2.6" stroke="none"/><circle class="uf" cx="62" cy="47.1" r="2.6" stroke="none"/><circle class="uf" cx="74" cy="60" r="2.6" stroke="none"/><circle class="uf" cx="86" cy="72.9" r="2.6" stroke="none"/><circle class="uf" cx="98" cy="80.9" r="2.6" stroke="none"/><circle class="uf" cx="110" cy="80.9" r="2.6" stroke="none"/><circle class="uf" cx="122" cy="72.9" r="2.6" stroke="none"/><circle class="uf" cx="134" cy="60" r="2.6" stroke="none"/><circle class="uf" cx="146" cy="47.1" r="2.6" stroke="none"/><circle class="uf" cx="158" cy="39.1" r="2.6" stroke="none"/><circle class="uf" cx="170" cy="39.1" r="2.6" stroke="none"/><circle class="uf" cx="182" cy="47.1" r="2.6" stroke="none"/><circle class="uf" cx="194" cy="60" r="2.6" stroke="none"/><circle class="uf" cx="206" cy="72.9" r="2.6" stroke="none"/><circle class="uf" cx="218" cy="80.9" r="2.6" stroke="none"/><circle class="uf" cx="230" cy="80.9" r="2.6" stroke="none"/><circle class="uf" cx="242" cy="72.9" r="2.6" stroke="none"/><circle class="uf" cx="254" cy="60" r="2.6" stroke="none"/><circle class="uf" cx="266" cy="47.1" r="2.6" stroke="none"/><circle class="uf" cx="278" cy="39.1" r="2.6" stroke="none"/><circle class="uf" cx="290" cy="39.1" r="2.6" stroke="none"/><circle class="uf" cx="302" cy="47.1" r="2.6" stroke="none"/><circle class="uf" cx="314" cy="60" r="2.6" stroke="none"/><circle cx="44" cy="38" r="4" fill="#E0B400" stroke="none"/><circle cx="164" cy="38" r="4" fill="#E0B400" stroke="none"/><circle cx="284" cy="38" r="4" fill="#E0B400" stroke="none"/><path d="M104,46.8L104,73.2" stroke-width="1.5"/><path d="M104,78L101.3,72L106.7,72Z" fill="currentColor" stroke="none"/><path d="M104,42L106.7,48L101.3,48Z" fill="currentColor" stroke="none"/><path d="M196,20L251.2,20" stroke-width="1.6"/><path d="M256,20L250,22.7L250,17.3Z" fill="currentColor" stroke="none"/><text x="262" y="24" font-size="11" text-anchor="start" fill="currentColor" stroke="none">wave</text><text x="104" y="95" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">swing</text><text x="8" y="112" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Longitudinal</text><path class="u" d="M14,128L14,166" stroke-width="1.1"/><path class="u" d="M16.6,128L16.6,166" stroke-width="1.1"/><path class="u" d="M19.5,128L19.5,166" stroke-width="1.1"/><path class="u" d="M23.1,128L23.1,166" stroke-width="1.1"/><path class="u" d="M27.5,128L27.5,166" stroke-width="1.1"/><path class="u" d="M33,128L33,166" stroke-width="1.1"/><path class="u" d="M39.5,128L39.5,166" stroke-width="1.1"/><path class="u" d="M47.1,128L47.1,166" stroke-width="1.1"/><path class="u" d="M55.5,128L55.5,166" stroke-width="1.1"/><path class="u" d="M64.6,128L64.6,166" stroke-width="1.1"/><path class="u" d="M74,128L74,166" stroke-width="1.1"/><path class="u" d="M83.4,128L83.4,166" stroke-width="1.1"/><path class="u" d="M92.5,128L92.5,166" stroke-width="1.1"/><path class="u" d="M100.9,128L100.9,166" stroke-width="1.1"/><path class="u" d="M108.5,128L108.5,166" stroke-width="1.1"/><path class="u" d="M115,128L115,166" stroke-width="1.1"/><path class="u" d="M120.5,128L120.5,166" stroke-width="1.1"/><path class="u" d="M124.9,128L124.9,166" stroke-width="1.1"/><path class="u" d="M128.5,128L128.5,166" stroke-width="1.1"/><path class="u" d="M131.4,128L131.4,166" stroke-width="1.1"/><path class="u" d="M134,128L134,166" stroke-width="1.1"/><path class="u" d="M136.6,128L136.6,166" stroke-width="1.1"/><path class="u" d="M139.5,128L139.5,166" stroke-width="1.1"/><path class="u" d="M143.1,128L143.1,166" stroke-width="1.1"/><path class="u" d="M147.5,128L147.5,166" stroke-width="1.1"/><path class="u" d="M153,128L153,166" stroke-width="1.1"/><path class="u" d="M159.5,128L159.5,166" stroke-width="1.1"/><path class="u" d="M167.1,128L167.1,166" stroke-width="1.1"/><path class="u" d="M175.5,128L175.5,166" stroke-width="1.1"/><path class="u" d="M184.6,128L184.6,166" stroke-width="1.1"/><path class="u" d="M194,128L194,166" stroke-width="1.1"/><path class="u" d="M203.4,128L203.4,166" stroke-width="1.1"/><path class="u" d="M212.5,128L212.5,166" stroke-width="1.1"/><path class="u" d="M220.9,128L220.9,166" stroke-width="1.1"/><path class="u" d="M228.5,128L228.5,166" stroke-width="1.1"/><path class="u" d="M235,128L235,166" stroke-width="1.1"/><path class="u" d="M240.5,128L240.5,166" stroke-width="1.1"/><path class="u" d="M244.9,128L244.9,166" stroke-width="1.1"/><path class="u" d="M248.5,128L248.5,166" stroke-width="1.1"/><path class="u" d="M251.4,128L251.4,166" stroke-width="1.1"/><path class="u" d="M254,128L254,166" stroke-width="1.1"/><path class="u" d="M256.6,128L256.6,166" stroke-width="1.1"/><path class="u" d="M259.5,128L259.5,166" stroke-width="1.1"/><path class="u" d="M263.1,128L263.1,166" stroke-width="1.1"/><path class="u" d="M267.5,128L267.5,166" stroke-width="1.1"/><path class="u" d="M273,128L273,166" stroke-width="1.1"/><path class="u" d="M279.5,128L279.5,166" stroke-width="1.1"/><path class="u" d="M287.1,128L287.1,166" stroke-width="1.1"/><path class="u" d="M295.5,128L295.5,166" stroke-width="1.1"/><path class="u" d="M304.6,128L304.6,166" stroke-width="1.1"/><path class="u" d="M314,128L314,166" stroke-width="1.1"/><path class="u" d="M323.4,128L323.4,166" stroke-width="1.1"/><path d="M134,120L134,125" stroke-width="3" stroke="#E0B400"/><path d="M254,120L254,125" stroke-width="3" stroke="#E0B400"/><path d="M180.8,184L211.2,184" stroke-width="1.5"/><path d="M216,184L210,186.7L210,181.3Z" fill="currentColor" stroke="none"/><path d="M176,184L182,181.3L182,186.7Z" fill="currentColor" stroke="none"/><text x="222" y="188" font-size="11" text-anchor="start" fill="currentColor" stroke="none">swing</text><path d="M196,108L251.2,108" stroke-width="1.6"/><path d="M256,108L250,110.7L250,105.3Z" fill="currentColor" stroke="none"/><text x="262" y="112" font-size="11" text-anchor="start" fill="currentColor" stroke="none">wave</text>
</svg>
<figcaption>Gold: crests above, the crowded places below. Both run to the right.</figcaption>
</figure>

Compare two directions: the way the wave runs and the way the particles swing.

- **[[Transverse|transverse-wave]]:** the particles swing **across**. Highest place: **[[crest]]**; lowest: **[[trough]]**.
- **[[Longitudinal|longitudinal-wave]]:** the particles swing **along**. Crowded place: **[[compression]]**; thin place: **[[rarefaction]]**.

```ng-mnemonic
id: mn-kinds
title: Which one is which?
trick: **T** goes across like the bar of the **T**. **L** goes along like a **L**ine.
meaning: **T**ransverse: swing across the wave. **L**ongitudinal: swing along the **l**ine of the wave.
prompt: In which kind of wave do the particles swing along the direction of the wave?
```

```ng-video
id: video-slinky
title: Transverse and Longitudinal Waves with a Slinky Spring
youtube: https://www.youtube.com/watch?v=E8KUQCu7UYE
channel: Animated Science
note: Then draw both waves and mark on each the way the wave runs and the way one ring swings.
```

```ng-fill
id: kinds-fill
title: Across or along?
cols: Wave | Kind
row: a rope shaken up and down | [[transverse]]
row: a piston moved to and fro in a tube of liquid | [[longitudinal]]
row: ultrasound in air | [[longitudinal]]
row: a string of a sitar, plucked | [[transverse]]
```

**In one breath:** Across: transverse. Along: longitudinal.

## Which material carries which?

<figure class="fig" id="shear">
<svg viewBox="0 0 340 142" role="img" aria-label="A solid block pushed sideways at the top springs back; layers of a fluid slide over each other and stay there" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="20" y="60" width="90" height="56" rx="0" stroke-width="1.2"/><path class="u" d="M20,116L42,60L132,60L110,116Z" stroke-width="1.8"/><path d="M100,46L131.2,46" stroke-width="1.8"/><path d="M136,46L130,48.7L130,43.3Z" fill="currentColor" stroke="none"/><path d="M60,88L38.8,88" stroke-width="1.6" stroke="#E0B400"/><path d="M34,88L40,85.3L40,90.7Z" fill="#E0B400" stroke="none"/><text x="75" y="134" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">solid: springs back</text><rect x="200" y="60" width="90" height="56" rx="0" stroke-width="1.2"/><path class="u" d="M200,116L290,116" stroke-width="1.8"/><path class="u" d="M207,97.4L297,97.4" stroke-width="1.8"/><path class="u" d="M214,78.8L304,78.8" stroke-width="1.8"/><path class="u" d="M221,60.2L311,60.2" stroke-width="1.8"/><path d="M270,46L301.2,46" stroke-width="1.8"/><path d="M306,46L300,48.7L300,43.3Z" fill="currentColor" stroke="none"/><text x="250" y="134" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">fluid: just slides</text>
</svg>
<figcaption>Push the top sideways. Only the solid pulls itself back (gold).</figcaption>
</figure>

A transverse wave pushes layers **sideways**. It needs a material that springs back from this: a **solid**. A fluid does not. But everything springs back when it is **squeezed**.

- Solids carry both kinds, at different speeds.
- Gases, and the inside of liquids, carry only longitudinal waves.

On the **surface** of water something else pulls back: gravity for long waves, surface tension for tiny ripples. There the water goes round in small loops, across **and** along.

```ng-explain
id: carry-check
prompt: An earthquake sends out both kinds of wave. Only the longitudinal ones pass through the outer core of the Earth. What does this say about the outer core?
lines: 2
answer: It is liquid: it does not spring back when it is sheared, so transverse waves cannot run in it. This is how the liquid core was found.
```

**In one breath:** Shear needs a solid; squeezing works in everything.

## Sound: a squeeze that travels

```ng-figure
id: sound
title: Inside a sound wave
svg:
<svg viewBox="0 0 340 192" role="img" aria-label="A piston sends squeezes along a tube of air; below, the pressure is highest in the squeezes while the displacement of the air is zero there" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M28,20L320,20" stroke-width="1.6"/><path d="M28,64L320,64" stroke-width="1.6"/><rect class="uf" x="18" y="21" width="12" height="42" rx="1" fill-opacity="0.3" stroke="none"/><rect x="18" y="21" width="12" height="42" rx="1" stroke-width="1.4"/><path d="M4,42L18,42" stroke-width="3"/><circle class="uf" cx="46.3" cy="24" r="1.5" stroke="none"/><circle class="uf" cx="46.6" cy="34.8" r="1.5" stroke="none"/><circle class="uf" cx="46" cy="46.5" r="1.5" stroke="none"/><circle class="uf" cx="47.7" cy="59" r="1.5" stroke="none"/><circle class="uf" cx="52.1" cy="24.6" r="1.5" stroke="none"/><circle class="uf" cx="51.7" cy="35.4" r="1.5" stroke="none"/><circle class="uf" cx="50.9" cy="45" r="1.5" stroke="none"/><circle class="uf" cx="51" cy="59.6" r="1.5" stroke="none"/><circle class="uf" cx="55.9" cy="27.5" r="1.5" stroke="none"/><circle class="uf" cx="55.9" cy="35" r="1.5" stroke="none"/><circle class="uf" cx="54.9" cy="47.6" r="1.5" stroke="none"/><circle class="uf" cx="55.8" cy="59.3" r="1.5" stroke="none"/><circle class="uf" cx="59" cy="23.9" r="1.5" stroke="none"/><circle class="uf" cx="58.4" cy="37.4" r="1.5" stroke="none"/><circle class="uf" cx="58.3" cy="45.4" r="1.5" stroke="none"/><circle class="uf" cx="58.2" cy="55.4" r="1.5" stroke="none"/><circle class="uf" cx="61.7" cy="27.8" r="1.5" stroke="none"/><circle class="uf" cx="61" cy="35.5" r="1.5" stroke="none"/><circle class="uf" cx="61.7" cy="47.4" r="1.5" stroke="none"/><circle class="uf" cx="61.6" cy="59.2" r="1.5" stroke="none"/><circle class="uf" cx="63.7" cy="25.6" r="1.5" stroke="none"/><circle class="uf" cx="63.9" cy="36.2" r="1.5" stroke="none"/><circle class="uf" cx="63" cy="46" r="1.5" stroke="none"/><circle class="uf" cx="64.3" cy="55.2" r="1.5" stroke="none"/><circle class="uf" cx="66.2" cy="26.6" r="1.5" stroke="none"/><circle class="uf" cx="66.6" cy="36.7" r="1.5" stroke="none"/><circle class="uf" cx="67" cy="46.2" r="1.5" stroke="none"/><circle class="uf" cx="68.1" cy="56" r="1.5" stroke="none"/><circle class="uf" cx="71.3" cy="24.5" r="1.5" stroke="none"/><circle class="uf" cx="71.7" cy="35.4" r="1.5" stroke="none"/><circle class="uf" cx="71.2" cy="48.2" r="1.5" stroke="none"/><circle class="uf" cx="71.1" cy="57.8" r="1.5" stroke="none"/><circle class="uf" cx="77.8" cy="24" r="1.5" stroke="none"/><circle class="uf" cx="76.1" cy="35.1" r="1.5" stroke="none"/><circle class="uf" cx="77.5" cy="47.6" r="1.5" stroke="none"/><circle class="uf" cx="76.5" cy="56.7" r="1.5" stroke="none"/><circle class="uf" cx="83.2" cy="25.8" r="1.5" stroke="none"/><circle class="uf" cx="82.9" cy="37.5" r="1.5" stroke="none"/><circle class="uf" cx="84.6" cy="49.3" r="1.5" stroke="none"/><circle class="uf" cx="84.3" cy="59.8" r="1.5" stroke="none"/><circle class="uf" cx="90.9" cy="24.9" r="1.5" stroke="none"/><circle class="uf" cx="92.8" cy="37.9" r="1.5" stroke="none"/><circle class="uf" cx="91.7" cy="49.2" r="1.5" stroke="none"/><circle class="uf" cx="92.1" cy="59.1" r="1.5" stroke="none"/><circle class="uf" cx="100.3" cy="24.5" r="1.5" stroke="none"/><circle class="uf" cx="100.6" cy="34.7" r="1.5" stroke="none"/><circle class="uf" cx="100.5" cy="49.3" r="1.5" stroke="none"/><circle class="uf" cx="100.3" cy="55" r="1.5" stroke="none"/><circle class="uf" cx="109.1" cy="24.3" r="1.5" stroke="none"/><circle class="uf" cx="110.6" cy="35.8" r="1.5" stroke="none"/><circle class="uf" cx="109.6" cy="45" r="1.5" stroke="none"/><circle class="uf" cx="111" cy="57.1" r="1.5" stroke="none"/><circle class="uf" cx="118.7" cy="23.8" r="1.5" stroke="none"/><circle class="uf" cx="118.4" cy="34.8" r="1.5" stroke="none"/><circle class="uf" cx="119.7" cy="45.2" r="1.5" stroke="none"/><circle class="uf" cx="118.4" cy="57.5" r="1.5" stroke="none"/><circle class="uf" cx="127.7" cy="28.5" r="1.5" stroke="none"/><circle class="uf" cx="127.4" cy="36.6" r="1.5" stroke="none"/><circle class="uf" cx="128.7" cy="46.5" r="1.5" stroke="none"/><circle class="uf" cx="129.1" cy="57.4" r="1.5" stroke="none"/><circle class="uf" cx="135.6" cy="25.6" r="1.5" stroke="none"/><circle class="uf" cx="135.2" cy="36.1" r="1.5" stroke="none"/><circle class="uf" cx="135.6" cy="48.9" r="1.5" stroke="none"/><circle class="uf" cx="136.8" cy="57.5" r="1.5" stroke="none"/><circle class="uf" cx="142" cy="24.8" r="1.5" stroke="none"/><circle class="uf" cx="142.5" cy="35" r="1.5" stroke="none"/><circle class="uf" cx="142.4" cy="48.8" r="1.5" stroke="none"/><circle class="uf" cx="142.3" cy="55.3" r="1.5" stroke="none"/><circle class="uf" cx="149.4" cy="26.3" r="1.5" stroke="none"/><circle class="uf" cx="149.5" cy="36" r="1.5" stroke="none"/><circle class="uf" cx="149.4" cy="47.8" r="1.5" stroke="none"/><circle class="uf" cx="149.1" cy="58.7" r="1.5" stroke="none"/><circle class="uf" cx="152.9" cy="24" r="1.5" stroke="none"/><circle class="uf" cx="152.4" cy="38.4" r="1.5" stroke="none"/><circle class="uf" cx="153.7" cy="49.1" r="1.5" stroke="none"/><circle class="uf" cx="152.6" cy="58.3" r="1.5" stroke="none"/><circle class="uf" cx="156.9" cy="26.7" r="1.5" stroke="none"/><circle class="uf" cx="157" cy="36.6" r="1.5" stroke="none"/><circle class="uf" cx="156.6" cy="47.9" r="1.5" stroke="none"/><circle class="uf" cx="155.9" cy="59.6" r="1.5" stroke="none"/><circle class="uf" cx="160" cy="23.9" r="1.5" stroke="none"/><circle class="uf" cx="160.1" cy="38.8" r="1.5" stroke="none"/><circle class="uf" cx="159.5" cy="44.7" r="1.5" stroke="none"/><circle class="uf" cx="159.9" cy="55.6" r="1.5" stroke="none"/><circle class="uf" cx="162.7" cy="26.8" r="1.5" stroke="none"/><circle class="uf" cx="160.9" cy="34.8" r="1.5" stroke="none"/><circle class="uf" cx="162" cy="47.3" r="1.5" stroke="none"/><circle class="uf" cx="162.3" cy="59.6" r="1.5" stroke="none"/><circle class="uf" cx="164.1" cy="23.5" r="1.5" stroke="none"/><circle class="uf" cx="165.6" cy="34.1" r="1.5" stroke="none"/><circle class="uf" cx="165.5" cy="45.1" r="1.5" stroke="none"/><circle class="uf" cx="165.3" cy="58.9" r="1.5" stroke="none"/><circle class="uf" cx="169.2" cy="26.3" r="1.5" stroke="none"/><circle class="uf" cx="169.2" cy="35" r="1.5" stroke="none"/><circle class="uf" cx="168.7" cy="46.2" r="1.5" stroke="none"/><circle class="uf" cx="169.2" cy="58.9" r="1.5" stroke="none"/><circle class="uf" cx="173.1" cy="26.1" r="1.5" stroke="none"/><circle class="uf" cx="172.2" cy="34.2" r="1.5" stroke="none"/><circle class="uf" cx="173.3" cy="46.9" r="1.5" stroke="none"/><circle class="uf" cx="173.9" cy="58" r="1.5" stroke="none"/><circle class="uf" cx="178.4" cy="25.3" r="1.5" stroke="none"/><circle class="uf" cx="179.7" cy="36.6" r="1.5" stroke="none"/><circle class="uf" cx="178.2" cy="48.7" r="1.5" stroke="none"/><circle class="uf" cx="179.8" cy="55.4" r="1.5" stroke="none"/><circle class="uf" cx="186.5" cy="25.4" r="1.5" stroke="none"/><circle class="uf" cx="187" cy="35.6" r="1.5" stroke="none"/><circle class="uf" cx="185.9" cy="46.9" r="1.5" stroke="none"/><circle class="uf" cx="187.3" cy="55.5" r="1.5" stroke="none"/><circle class="uf" cx="193.9" cy="26.6" r="1.5" stroke="none"/><circle class="uf" cx="195.5" cy="36.6" r="1.5" stroke="none"/><circle class="uf" cx="194.6" cy="48.8" r="1.5" stroke="none"/><circle class="uf" cx="195.3" cy="55.3" r="1.5" stroke="none"/><circle class="uf" cx="204.5" cy="24.5" r="1.5" stroke="none"/><circle class="uf" cx="203.4" cy="38.2" r="1.5" stroke="none"/><circle class="uf" cx="203.6" cy="48.5" r="1.5" stroke="none"/><circle class="uf" cx="203.1" cy="59.4" r="1.5" stroke="none"/><circle class="uf" cx="212.5" cy="24.2" r="1.5" stroke="none"/><circle class="uf" cx="213.1" cy="35.7" r="1.5" stroke="none"/><circle class="uf" cx="213.2" cy="49" r="1.5" stroke="none"/><circle class="uf" cx="213.5" cy="55" r="1.5" stroke="none"/><circle class="uf" cx="222" cy="26.2" r="1.5" stroke="none"/><circle class="uf" cx="222.3" cy="37.6" r="1.5" stroke="none"/><circle class="uf" cx="222.3" cy="44.9" r="1.5" stroke="none"/><circle class="uf" cx="221.8" cy="59.2" r="1.5" stroke="none"/><circle class="uf" cx="230.6" cy="27.3" r="1.5" stroke="none"/><circle class="uf" cx="231.9" cy="37.1" r="1.5" stroke="none"/><circle class="uf" cx="231.3" cy="47.5" r="1.5" stroke="none"/><circle class="uf" cx="230.6" cy="59.6" r="1.5" stroke="none"/><circle class="uf" cx="238.5" cy="28.1" r="1.5" stroke="none"/><circle class="uf" cx="238.2" cy="38.3" r="1.5" stroke="none"/><circle class="uf" cx="239.1" cy="47.6" r="1.5" stroke="none"/><circle class="uf" cx="238.4" cy="55.7" r="1.5" stroke="none"/><circle class="uf" cx="245.5" cy="25.3" r="1.5" stroke="none"/><circle class="uf" cx="245.3" cy="34.7" r="1.5" stroke="none"/><circle class="uf" cx="244.1" cy="45.2" r="1.5" stroke="none"/><circle class="uf" cx="245.6" cy="55.9" r="1.5" stroke="none"/><circle class="uf" cx="250.9" cy="25.4" r="1.5" stroke="none"/><circle class="uf" cx="250.3" cy="35.8" r="1.5" stroke="none"/><circle class="uf" cx="250.4" cy="45" r="1.5" stroke="none"/><circle class="uf" cx="249.9" cy="59.7" r="1.5" stroke="none"/><circle class="uf" cx="253.5" cy="26.8" r="1.5" stroke="none"/><circle class="uf" cx="253.8" cy="35.5" r="1.5" stroke="none"/><circle class="uf" cx="253.2" cy="44.6" r="1.5" stroke="none"/><circle class="uf" cx="255.1" cy="59.1" r="1.5" stroke="none"/><circle class="uf" cx="257.9" cy="27.5" r="1.5" stroke="none"/><circle class="uf" cx="258.2" cy="34.8" r="1.5" stroke="none"/><circle class="uf" cx="257.5" cy="47" r="1.5" stroke="none"/><circle class="uf" cx="257.5" cy="59.7" r="1.5" stroke="none"/><circle class="uf" cx="260.5" cy="28.3" r="1.5" stroke="none"/><circle class="uf" cx="259.2" cy="37.3" r="1.5" stroke="none"/><circle class="uf" cx="260.4" cy="48.2" r="1.5" stroke="none"/><circle class="uf" cx="260.2" cy="59.2" r="1.5" stroke="none"/><circle class="uf" cx="262.3" cy="28.1" r="1.5" stroke="none"/><circle class="uf" cx="262.5" cy="37" r="1.5" stroke="none"/><circle class="uf" cx="263.5" cy="48" r="1.5" stroke="none"/><circle class="uf" cx="262.3" cy="56.2" r="1.5" stroke="none"/><circle class="uf" cx="265.5" cy="26.6" r="1.5" stroke="none"/><circle class="uf" cx="266.8" cy="38.5" r="1.5" stroke="none"/><circle class="uf" cx="265.6" cy="46.5" r="1.5" stroke="none"/><circle class="uf" cx="266.5" cy="56.4" r="1.5" stroke="none"/><circle class="uf" cx="269.7" cy="23.6" r="1.5" stroke="none"/><circle class="uf" cx="269.2" cy="36.7" r="1.5" stroke="none"/><circle class="uf" cx="270.2" cy="47.6" r="1.5" stroke="none"/><circle class="uf" cx="269.6" cy="59.8" r="1.5" stroke="none"/><circle class="uf" cx="275.3" cy="24.3" r="1.5" stroke="none"/><circle class="uf" cx="274.2" cy="38.9" r="1.5" stroke="none"/><circle class="uf" cx="276" cy="49.1" r="1.5" stroke="none"/><circle class="uf" cx="275.2" cy="56.6" r="1.5" stroke="none"/><circle class="uf" cx="280.6" cy="24.8" r="1.5" stroke="none"/><circle class="uf" cx="280.9" cy="38.6" r="1.5" stroke="none"/><circle class="uf" cx="282.2" cy="48.4" r="1.5" stroke="none"/><circle class="uf" cx="280.7" cy="56.2" r="1.5" stroke="none"/><circle class="uf" cx="288.7" cy="28.2" r="1.5" stroke="none"/><circle class="uf" cx="288.4" cy="38" r="1.5" stroke="none"/><circle class="uf" cx="289.4" cy="47.2" r="1.5" stroke="none"/><circle class="uf" cx="290" cy="56.3" r="1.5" stroke="none"/><circle class="uf" cx="297.7" cy="24.3" r="1.5" stroke="none"/><circle class="uf" cx="296.9" cy="34.2" r="1.5" stroke="none"/><circle class="uf" cx="297.3" cy="45.1" r="1.5" stroke="none"/><circle class="uf" cx="296.8" cy="60" r="1.5" stroke="none"/><circle class="uf" cx="306.5" cy="28" r="1.5" stroke="none"/><circle class="uf" cx="307.3" cy="37.7" r="1.5" stroke="none"/><circle class="uf" cx="307.2" cy="49.3" r="1.5" stroke="none"/><circle class="uf" cx="307.6" cy="58.6" r="1.5" stroke="none"/><circle class="uf" cx="316.4" cy="27" r="1.5" stroke="none"/><circle class="uf" cx="316.7" cy="36.8" r="1.5" stroke="none"/><circle class="uf" cx="316.2" cy="45.3" r="1.5" stroke="none"/><circle class="uf" cx="316.9" cy="57.4" r="1.5" stroke="none"/><circle cx="60" cy="76" r="3.5" fill="#E0B400" stroke="none"/><circle cx="160" cy="76" r="3.5" fill="#E0B400" stroke="none"/><circle cx="260" cy="76" r="3.5" fill="#E0B400" stroke="none"/><path d="M34,112L322,112" stroke-width="0.9"/><path class="u" d="M34,113.3C38,108.3 41.9,103.2 45.9,99.3C49.9,95.5 53.9,92.9 57.8,92.2C61.8,91.5 65.8,92.8 69.8,95.6C73.7,98.5 77.7,103 81.7,107.8C85.6,112.7 89.6,118 93.6,122.3C97.6,126.6 101.5,129.8 105.5,131.2C109.5,132.6 113.4,132.1 117.4,129.9C121.4,127.6 125.4,123.7 129.3,119C133.3,114.3 137.3,109 141.2,104.3C145.2,99.7 149.2,95.9 153.2,93.8C157.1,91.7 161.1,91.4 165.1,93C169.1,94.6 173,98 177,102.4C181,106.7 184.9,112 188.9,116.9C192.9,121.7 196.9,126.1 200.8,128.8C204.8,131.5 208.8,132.6 212.7,131.7C216.7,130.8 220.7,128.1 224.7,124.1C228.6,120.1 232.6,115 236.6,110C240.6,105 244.5,100.3 248.5,97C252.5,93.7 256.4,91.9 260.4,92C264.4,92.1 268.4,94.2 272.3,97.7C276.3,101.2 280.3,106.1 284.2,111.1C288.2,116 292.2,121.1 296.2,124.9C300.1,128.7 304.1,131.3 308.1,131.9C312.1,132.5 316,131.1 320,128.2" stroke-width="1.9"/><text x="6" y="98" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">p</text><circle cx="60" cy="92" r="3.5" fill="#E0B400" stroke="none"/><circle cx="160" cy="92" r="3.5" fill="#E0B400" stroke="none"/><circle cx="260" cy="92" r="3.5" fill="#E0B400" stroke="none"/><path d="M34,164L322,164" stroke-width="0.9"/><path class="u" d="M34,144C38,143.7 41.9,145.4 45.9,148.5C49.9,151.7 53.9,156.3 57.8,161.3C61.8,166.2 65.8,171.4 69.8,175.5C73.7,179.6 77.7,182.5 81.7,183.6C85.6,184.6 89.6,183.7 93.6,181.2C97.6,178.6 101.5,174.4 105.5,169.6C109.5,164.8 113.4,159.5 117.4,155C121.4,150.6 125.4,147 129.3,145.3C133.3,143.5 137.3,143.6 141.2,145.5C145.2,147.4 149.2,151.1 153.2,155.7C157.1,160.2 161.1,165.5 165.1,170.3C169.1,175 173,179.1 177,181.5C181,183.9 184.9,184.6 188.9,183.4C192.9,182.2 196.9,179.1 200.8,174.9C204.8,170.7 208.8,165.5 212.7,160.6C216.7,155.6 220.7,151.1 224.7,148.1C228.6,145.1 232.6,143.6 236.6,144.1C240.6,144.6 244.5,147 248.5,150.8C252.5,154.5 256.4,159.5 260.4,164.5C264.4,169.5 268.4,174.4 272.3,178C276.3,181.6 280.3,183.7 284.2,184C288.2,184.2 292.2,182.5 296.2,179.3C300.1,176.1 304.1,171.4 308.1,166.4C312.1,161.4 316,156.3 320,152.2" stroke-width="1.9"/><text x="6" y="150" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">s</text><path d="M60,80L60,184" stroke-width="0.7" stroke-dasharray="2 4"/><path d="M160,80L160,184" stroke-width="0.7" stroke-dasharray="2 4"/><path d="M260,80L260,184" stroke-width="0.7" stroke-dasharray="2 4"/>
</svg>
caption: Gold: the squeezed places. There the pressure p is highest, but the displacement s is zero.
part: 210, 45 | Rarefaction | The air is thin here, the pressure lowest.
part: 135, 145 | Largest displacement | Here the air is moved farthest. Its pressure is just normal.
part: 11, 42 | The piston | It pushes to and fro and sets the frequency.
```

The piston squeezes the air next to it; this air squeezes the next. Behind each squeeze comes a thin place.

:::tip Pressure and displacement are not in step
In the middle of a compression the air is crowded from both sides: **p is largest, s is zero**. You will need this for pipes.
:::

The changes are tiny. In loud talk the pressure changes by about 0.1 Pa, one millionth of the air pressure. The ear notices far less.

```ng-explain
id: sound-check
prompt: Why can two people on the Moon not hear each other shout, even if one stands beside the other?
lines: 2
answer: There is no air to squeeze, so nothing hands the push on. If their helmets touch, the solid helmets carry the sound.
```

**In one breath:** Sound is a squeeze that is handed on.

## A photograph and a film

<figure class="fig" id="two">
<svg viewBox="0 0 340 142" role="img" aria-label="Left: displacement against position at one moment, wavelength between two crests. Right: displacement against time at one place, period between two crests" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="80" y="14" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">photograph</text><path d="M14,74L156,74" stroke-width="1.1"/><path d="M160,74L155,76.2L155,71.8Z" fill="currentColor" stroke="none"/><path d="M14,118L14,30" stroke-width="1.1"/><path d="M14,26L16.2,31L11.8,31Z" fill="currentColor" stroke="none"/><text x="160" y="88" font-size="11" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="19" y="33" font-size="11" text-anchor="start" fill="currentColor" stroke="none">y</text><path class="u" d="M14,74C17.1,66.5 20.1,59.1 23.2,53.9C26.3,48.7 29.3,45.8 32.4,46C35.5,46.3 38.5,49.7 41.6,55.3C44.7,60.8 47.7,68.5 50.8,76C53.9,83.4 56.9,90.6 60,95.4C63.1,100.3 66.1,102.6 69.2,101.8C72.3,101.1 75.3,97.1 78.4,91.2C81.5,85.3 84.5,77.5 87.6,70.1C90.7,62.7 93.7,55.8 96.8,51.3C99.9,46.9 102.9,45.1 106,46.4C109.1,47.7 112.1,52.1 115.2,58.3C118.3,64.6 121.3,72.5 124.4,79.8C127.5,87.2 130.5,93.8 133.6,97.7C136.7,101.7 139.7,103 142.8,101.2C145.9,99.4 148.9,94.5 152,88" stroke-width="1.9"/><circle cx="32" cy="46" r="3.6" fill="#E0B400" stroke="none"/><circle cx="104" cy="46" r="3.6" fill="#E0B400" stroke="none"/><path d="M36.8,36L99.2,36" stroke-width="1.4"/><path d="M104,36L98,38.7L98,33.3Z" fill="currentColor" stroke="none"/><path d="M32,36L38,33.3L38,38.7Z" fill="currentColor" stroke="none"/><text x="68" y="31" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">λ</text><text x="256" y="14" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">film of one point</text><path d="M190,74L332,74" stroke-width="1.1"/><path d="M336,74L331,76.2L331,71.8Z" fill="currentColor" stroke="none"/><path d="M190,118L190,30" stroke-width="1.1"/><path d="M190,26L192.2,31L187.8,31Z" fill="currentColor" stroke="none"/><text x="336" y="88" font-size="11" text-anchor="end" fill="currentColor" stroke="none">t</text><text x="195" y="33" font-size="11" text-anchor="start" fill="currentColor" stroke="none">y</text><path class="u" d="M190,74C192.6,66.5 195.1,59.1 197.7,53.9C200.2,48.7 202.8,45.8 205.3,46C207.9,46.3 210.4,49.7 213,55.3C215.6,60.8 218.1,68.5 220.7,76C223.2,83.4 225.8,90.6 228.3,95.4C230.9,100.3 233.4,102.6 236,101.8C238.6,101.1 241.1,97.1 243.7,91.2C246.2,85.3 248.8,77.5 251.3,70.1C253.9,62.7 256.4,55.8 259,51.3C261.6,46.9 264.1,45.1 266.7,46.4C269.2,47.7 271.8,52.1 274.3,58.3C276.9,64.6 279.4,72.5 282,79.8C284.6,87.2 287.1,93.8 289.7,97.7C292.2,101.7 294.8,103 297.3,101.2C299.9,99.4 302.4,94.5 305,88C307.6,81.5 310.1,73.5 312.7,66.3C315.2,59.1 317.8,52.8 320.3,49.3C322.9,45.8 325.4,45.1 328,47.4" stroke-width="1.9"/><circle cx="205" cy="46" r="3.6" fill="#E0B400" stroke="none"/><circle cx="265" cy="46" r="3.6" fill="#E0B400" stroke="none"/><path d="M209.8,36L260.2,36" stroke-width="1.4"/><path d="M265,36L259,38.7L259,33.3Z" fill="currentColor" stroke="none"/><path d="M205,36L211,33.3L211,38.7Z" fill="currentColor" stroke="none"/><text x="235" y="31" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="80" y="134" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">one moment, all places</text><text x="256" y="134" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">one place, all moments</text>
</svg>
<figcaption>The curves look alike. Read the axis before you read the graph.</figcaption>
</figure>

A wave depends on **where** and **when**. So there are two graphs.

- **Photograph:** all places at one moment. From crest to crest is the **[[wavelength]] λ**.
- **Film of one point:** one place at all moments. From crest to crest is the **[[period]] T**.

λ is the smallest distance between two points that swing **in step**. The **[[amplitude]] a** is the largest displacement, from the middle to a crest.

```ng-draw
id: draw-two
title: Draw the two graphs of one wave
svg: ref: notes#two
time: 3
```

```ng-explain
id: two-check
prompt: Two graphs look the same. One has “x in metres” below, the other “t in seconds”. On each, two crests are 0.4 apart. What do you know about each wave?
lines: 2
answer: The first has the wavelength 0.4 m. The second has the period 0.4 s, so the frequency 2.5 Hz.
```

**In one breath:** Along x read λ, along t read T.

## One period, one wavelength

<figure class="fig" id="march">
<svg viewBox="0 0 340 244" role="img" aria-label="Five pictures of a wave, a quarter period apart: the gold crest moves one wavelength to the right while the marked point makes one swing and is back" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,28L290,28" stroke-width="0.7"/><path class="u" d="M30,33C35.4,29.5 40.8,25.6 46.2,22.3C51.7,18.9 57.1,16.2 62.5,14.9C67.9,13.6 73.3,13.7 78.8,15.2C84.2,16.7 89.6,19.6 95,23C100.4,26.5 105.8,30.4 111.2,33.7C116.7,37.1 122.1,39.8 127.5,41.1C132.9,42.4 138.3,42.3 143.8,40.8C149.2,39.3 154.6,36.4 160,33C165.4,29.5 170.8,25.6 176.2,22.3C181.7,18.9 187.1,16.2 192.5,14.9C197.9,13.6 203.3,13.7 208.8,15.2C214.2,16.7 219.6,19.6 225,23C230.4,26.5 235.8,30.4 241.2,33.7C246.7,37.1 252.1,39.8 257.5,41.1C262.9,42.4 268.3,42.3 273.8,40.8C279.2,39.3 284.6,36.4 290,33" stroke-width="1.9"/><circle cx="70" cy="14" r="4" fill="#E0B400" stroke="none"/><rect class="uf" x="66" y="10" width="8" height="8" rx="1" fill-opacity="0.9" stroke="none"/><rect x="66" y="10" width="8" height="8" rx="1" stroke-width="1.2"/><text x="334" y="32" font-size="11" text-anchor="end" fill="currentColor" stroke="none">t = 0</text><path d="M30,72L290,72" stroke-width="0.7"/><path class="u" d="M30,85.1C35.4,86.4 40.8,86.3 46.2,84.8C51.7,83.3 57.1,80.4 62.5,77C67.9,73.5 73.3,69.6 78.8,66.3C84.2,62.9 89.6,60.2 95,58.9C100.4,57.6 105.8,57.7 111.2,59.2C116.7,60.7 122.1,63.6 127.5,67C132.9,70.5 138.3,74.4 143.8,77.7C149.2,81.1 154.6,83.8 160,85.1C165.4,86.4 170.8,86.3 176.2,84.8C181.7,83.3 187.1,80.4 192.5,77C197.9,73.5 203.3,69.6 208.8,66.3C214.2,62.9 219.6,60.2 225,58.9C230.4,57.6 235.8,57.7 241.2,59.2C246.7,60.7 252.1,63.6 257.5,67C262.9,70.5 268.3,74.4 273.8,77.7C279.2,81.1 284.6,83.8 290,85.1" stroke-width="1.9"/><circle cx="102.5" cy="58" r="4" fill="#E0B400" stroke="none"/><rect class="uf" x="66" y="68" width="8" height="8" rx="1" fill-opacity="0.9" stroke="none"/><rect x="66" y="68" width="8" height="8" rx="1" stroke-width="1.2"/><text x="334" y="76" font-size="11" text-anchor="end" fill="currentColor" stroke="none">T/4</text><path d="M30,116L290,116" stroke-width="0.7"/><path class="u" d="M30,111C35.4,114.5 40.8,118.4 46.2,121.7C51.7,125.1 57.1,127.8 62.5,129.1C67.9,130.4 73.3,130.3 78.8,128.8C84.2,127.3 89.6,124.4 95,121C100.4,117.5 105.8,113.6 111.2,110.3C116.7,106.9 122.1,104.2 127.5,102.9C132.9,101.6 138.3,101.7 143.8,103.2C149.2,104.7 154.6,107.6 160,111C165.4,114.5 170.8,118.4 176.2,121.7C181.7,125.1 187.1,127.8 192.5,129.1C197.9,130.4 203.3,130.3 208.8,128.8C214.2,127.3 219.6,124.4 225,121C230.4,117.5 235.8,113.6 241.2,110.3C246.7,106.9 252.1,104.2 257.5,102.9C262.9,101.6 268.3,101.7 273.8,103.2C279.2,104.7 284.6,107.6 290,111" stroke-width="1.9"/><circle cx="135" cy="102" r="4" fill="#E0B400" stroke="none"/><rect class="uf" x="66" y="126" width="8" height="8" rx="1" fill-opacity="0.9" stroke="none"/><rect x="66" y="126" width="8" height="8" rx="1" stroke-width="1.2"/><text x="334" y="120" font-size="11" text-anchor="end" fill="currentColor" stroke="none">T/2</text><path d="M30,160L290,160" stroke-width="0.7"/><path class="u" d="M30,146.9C35.4,145.6 40.8,145.7 46.2,147.2C51.7,148.7 57.1,151.6 62.5,155C67.9,158.5 73.3,162.4 78.8,165.7C84.2,169.1 89.6,171.8 95,173.1C100.4,174.4 105.8,174.3 111.2,172.8C116.7,171.3 122.1,168.4 127.5,165C132.9,161.5 138.3,157.6 143.8,154.3C149.2,150.9 154.6,148.2 160,146.9C165.4,145.6 170.8,145.7 176.2,147.2C181.7,148.7 187.1,151.6 192.5,155C197.9,158.5 203.3,162.4 208.8,165.7C214.2,169.1 219.6,171.8 225,173.1C230.4,174.4 235.8,174.3 241.2,172.8C246.7,171.3 252.1,168.4 257.5,165C262.9,161.5 268.3,157.6 273.8,154.3C279.2,150.9 284.6,148.2 290,146.9" stroke-width="1.9"/><circle cx="167.5" cy="146" r="4" fill="#E0B400" stroke="none"/><rect class="uf" x="66" y="156" width="8" height="8" rx="1" fill-opacity="0.9" stroke="none"/><rect x="66" y="156" width="8" height="8" rx="1" stroke-width="1.2"/><text x="334" y="164" font-size="11" text-anchor="end" fill="currentColor" stroke="none">3T/4</text><path d="M30,204L290,204" stroke-width="0.7"/><path class="u" d="M30,209C35.4,205.5 40.8,201.6 46.2,198.3C51.7,194.9 57.1,192.2 62.5,190.9C67.9,189.6 73.3,189.7 78.8,191.2C84.2,192.7 89.6,195.6 95,199C100.4,202.5 105.8,206.4 111.2,209.7C116.7,213.1 122.1,215.8 127.5,217.1C132.9,218.4 138.3,218.3 143.8,216.8C149.2,215.3 154.6,212.4 160,209C165.4,205.5 170.8,201.6 176.2,198.3C181.7,194.9 187.1,192.2 192.5,190.9C197.9,189.6 203.3,189.7 208.8,191.2C214.2,192.7 219.6,195.6 225,199C230.4,202.5 235.8,206.4 241.2,209.7C246.7,213.1 252.1,215.8 257.5,217.1C262.9,218.4 268.3,218.3 273.8,216.8C279.2,215.3 284.6,212.4 290,209" stroke-width="1.9"/><circle cx="200" cy="190" r="4" fill="#E0B400" stroke="none"/><rect class="uf" x="66" y="186" width="8" height="8" rx="1" fill-opacity="0.9" stroke="none"/><rect x="66" y="186" width="8" height="8" rx="1" stroke-width="1.2"/><text x="334" y="208" font-size="11" text-anchor="end" fill="currentColor" stroke="none">T</text><path d="M70,12L200,190" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M74.8,224L195.2,224" stroke-width="1.4"/><path d="M200,224L194,226.7L194,221.3Z" fill="currentColor" stroke="none"/><path d="M70,224L76,221.3L76,226.7Z" fill="currentColor" stroke="none"/><text x="135" y="238" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">λ</text><path d="M70,214L70,228" stroke-width="0.7"/><path d="M200,192L200,228" stroke-width="0.7"/>
</svg>
<figcaption>In one period the crest goes on by λ. The marked point is only back where it was.</figcaption>
</figure>

While a point of the rope makes **one swing**, the crest moves on by **one wavelength**. So the speed is λ/T:

:::formula Speed of a wave
$$v=\frac\lambda T=\nu\lambda$$
:::

Our **test rope** for the chapter is shaken 5 times a second, and its crests are 2 m apart: v = 5 × 2 = **10 m/s**.

```ng-numerical
id: vnl-num
title: Seeing with sound
question: A scanner sends ultrasound of {{f}} MHz into soft tissue, where sound runs at 1540 m/s. What is the wavelength?
var: f | 2 | 10 | 0.5
answer: 1.54/f
unit: mm
dp: 2
tol: 3
step: $\lambda=\dfrac v\nu=\dfrac{1540}{ {{f}}\times10^6}$ m
step: **{{1.54/f:2}} mm**
```

[[Ultrasound]] shows details about as large as its wavelength. That is why the frequency is so high.

**In one breath:** One T, one λ: v = νλ.

## The equation of a wave

<figure class="fig" id="shift">
<svg viewBox="0 0 340 132" role="img" aria-label="The shape of a wave at time zero and the same shape a distance v t farther to the right at time t" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,92L326,92" stroke-width="1.1"/><path d="M330,92L325,94.2L325,89.8Z" fill="currentColor" stroke="none"/><path d="M20,128L20,22" stroke-width="1.1"/><path d="M20,18L22.2,23L17.8,23Z" fill="currentColor" stroke="none"/><text x="330" y="106" font-size="11" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="25" y="25" font-size="11" text-anchor="start" fill="currentColor" stroke="none">y</text><path d="M20,92C22.5,92 25,92 27.5,92C30,91.9 32.5,91.9 35,91.7C37.5,91.5 40,91.3 42.5,90.6C45,90 47.5,89 50,87.2C52.5,85.3 55,82.7 57.5,79C60,75.4 62.5,70.7 65,65.8C67.5,60.9 70,55.8 72.5,52C75,48.3 77.5,46 80,46C82.5,46 85,48.2 87.5,51.7C90,55.2 92.5,59.8 95,63.4C97.5,67 100,69.3 102.5,69.9C105,70.4 107.5,69.3 110,69C112.5,68.6 115,69.5 117.5,72C120,74.6 122.5,78.6 125,81.9C127.5,85.3 130,87.8 132.5,89.3C135,90.8 137.5,91.3 140,91.6C142.5,91.9 145,91.9 147.5,92C150,92 152.5,92 155,92C157.5,92 160,92 162.5,92C165,92 167.5,92 170,92C172.5,92 175,92 177.5,92C180,92 182.5,92 185,92C187.5,92 190,92 192.5,92C195,92 197.5,92 200,92C202.5,92 205,92 207.5,92C210,92 212.5,92 215,92C217.5,92 220,92 222.5,92C225,92 227.5,92 230,92C232.5,92 235,92 237.5,92C240,92 242.5,92 245,92C247.5,92 250,92 252.5,92C255,92 257.5,92 260,92C262.5,92 265,92 267.5,92C270,92 272.5,92 275,92C277.5,92 280,92 282.5,92C285,92 287.5,92 290,92C292.5,92 295,92 297.5,92C300,92 302.5,92 305,92C307.5,92 310,92 312.5,92C315,92 317.5,92 320,92" stroke-width="1.5" stroke-dasharray="4 3"/><path class="u" d="M20,92C22.5,92 25,92 27.5,92C30,92 32.5,92 35,92C37.5,92 40,92 42.5,92C45,92 47.5,92 50,92C52.5,92 55,92 57.5,92C60,92 62.5,92 65,92C67.5,92 70,92 72.5,92C75,92 77.5,92 80,92C82.5,92 85,92 87.5,92C90,92 92.5,92 95,92C97.5,92 100,92 102.5,92C105,92 107.5,92 110,92C112.5,92 115,92 117.5,92C120,92 122.5,92 125,92C127.5,92 130,92 132.5,92C135,92 137.5,92 140,92C142.5,92 145,92 147.5,92C150,91.9 152.5,91.9 155,91.7C157.5,91.5 160,91.3 162.5,90.6C165,90 167.5,89 170,87.2C172.5,85.3 175,82.7 177.5,79C180,75.4 182.5,70.7 185,65.8C187.5,60.9 190,55.8 192.5,52C195,48.3 197.5,46 200,46C202.5,46 205,48.2 207.5,51.7C210,55.2 212.5,59.8 215,63.4C217.5,67 220,69.3 222.5,69.9C225,70.4 227.5,69.3 230,69C232.5,68.6 235,69.5 237.5,72C240,74.6 242.5,78.6 245,81.9C247.5,85.3 250,87.8 252.5,89.3C255,90.8 257.5,91.3 260,91.6C262.5,91.9 265,91.9 267.5,92C270,92 272.5,92 275,92C277.5,92 280,92 282.5,92C285,92 287.5,92 290,92C292.5,92 295,92 297.5,92C300,92 302.5,92 305,92C307.5,92 310,92 312.5,92C315,92 317.5,92 320,92" stroke-width="2"/><circle cx="80" cy="46" r="3.6" fill="#E0B400" stroke="none"/><circle cx="200" cy="46" r="3.6" fill="#E0B400" stroke="none"/><path d="M84,34L191.2,34" stroke-width="1.6"/><path d="M196,34L190,36.7L190,31.3Z" fill="currentColor" stroke="none"/><text x="140" y="28" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">vt</text><text x="52" y="60" font-size="11" text-anchor="end" fill="currentColor" stroke="none">t = 0</text><text x="238" y="60" font-size="12" text-anchor="start" fill="currentColor" stroke="none">t</text><path d="M200,92L200,98" stroke-width="1.2"/><text x="200" y="110" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M80,92L80,98" stroke-width="1.2"/><text x="80" y="110" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x − vt</text>
</svg>
<figcaption>What is at x now was at x − vt when the clock started.</figcaption>
</figure>

At the start the rope has a shape f(x). A moment t later the **whole shape** stands a distance vt farther on. What is now at x was then at x − vt:

$$y(x,t)=f(x-vt)$$

Take a sine with the wavelength λ for the shape:

$$y=a\sin\frac{2\pi}\lambda(x-vt)$$

Write **k = 2π/λ**. Then kv = 2πν = ω, and

:::formula Equation of a progressive wave
$$y=a\sin(kx-\omega t+\phi)$$

$$k=\frac{2\pi}\lambda,\qquad\omega=\frac{2\pi}T$$

$$v=\frac\omega k$$
:::

k is the **[[angular wave number|angular-wave-number]]** in rad/m: it does for the place what ω does for the time. The bracket is the **[[phase]]**; φ is its value at x = 0, t = 0. A wave that runs on like this is a **[[progressive wave|progressive-wave]]**.

```ng-derive
id: derive-wave
title: Derive the equation of a progressive wave
prompt: Show that a sine wave running along +x is described by y = a sin(kx − ωt). Draw the shape at t = 0 and at t, and find v in terms of ω and k.
time: 8
check: Two shapes, the second shifted by $vt$ | 1
check: What is at $x$ now was at $x-vt$: $y=f(x-vt)$ | 1
check: Sine shape: $y=a\sin\frac{2\pi}\lambda(x-vt)$ | 1
check: $k=\frac{2\pi}\lambda$, $\omega=kv=2\pi\nu$, so $y=a\sin(kx-\omega t)$ | 1
check: $v=\frac\omega k=\nu\lambda$ | 1
```

```ng-graph
id: wave-graph
title: Let the wave run
x: position (m) | 0 | 6
y: y (cm) | -10 | 10
curve: now | a*sin(2*pi*x/L-2*pi*t)
curve: at the start | a*sin(2*pi*x/L)
slider: t | time (in T) | 0 | 1 | 0.05 | 0
slider: L | wavelength (m) | 1 | 4 | 0.5 | 2
slider: a | amplitude (cm) | 1 | 9 | 1 | 5
note: Push the time from 0 to 1. The crest goes on by exactly one wavelength, then all looks as before.
```

**In one breath:** Same shape, moved by vt: y = a sin (kx − ωt).

## Read it off

Compare with y = a sin (kx − ωt + φ). **The number in front of x is k, the number in front of t is ω.** λ and T come from them by 2π.

```ng-fill
id: read-fill
title: The test rope: y = 0.05 sin (3.14 x − 31.4 t), SI units
cols: Quantity | Value
row: amplitude | [[0.05 m]]
row: wavelength, 2π/3.14 | [[2.0 m]]
row: frequency, 31.4/2π | [[5.0 Hz]]
row: speed, 31.4/3.14 | [[10 m/s]]
```

```ng-numerical
id: read-num
title: From the equation to the wave
question: A wave on a string is y = {{a}} sin ({{k}} x − {{w}} t), with y in mm, x in m and t in s. How fast does it run?
var: a | 2 | 8 | 1
var: k | 5 | 40 | 5
var: w | 100 | 600 | 50
answer: w/k
unit: m/s
dp: 1
tol: 2
step: $k={{k}}$ rad/m, so $\lambda=\dfrac{2\pi}k={{2*pi/k:2}}$ m
step: $\omega={{w}}$ rad/s, so $\nu=\dfrac\omega{2\pi}={{w/(2*pi):1}}$ Hz
step: $v=\dfrac\omega k=$ **{{w/k:1}} m/s**
```

:::tip Look for a 2π in front
In y = a sin 2π(10t − 0.5x) the 2π belongs to both numbers: ω = 20π, k = π.
:::

**In one breath:** Before x stands k, before t stands ω.

## Minus runs right, plus runs left

Follow a crest: its phase stays the same. In **kx − ωt**, when t grows, x must **grow** too: the wave runs towards +x. In **kx + ωt**, x must get **smaller**: it runs towards −x.

Only the **signs between x and t** count. ωt − kx also runs right.

```ng-fill
id: dir-fill
title: Which way?
cols: Wave | Runs to
row: y = a sin (3x − 8t) | [[+x]]
row: y = a cos (8t − 3x) | [[+x]]
row: y = a sin (8t + 3x + 1) | [[−x]]
row: y = a sin (−3x − 8t) | [[−x]]
```

**In one breath:** Opposite signs: right. Equal signs: left.

## In step, out of step

<figure class="fig" id="steps">
<svg viewBox="0 0 340 174" role="img" aria-label="Four points on a wave: B is a quarter wavelength from A, C half a wavelength, D a whole wavelength; the phase differences are pi over 2, pi and 2 pi" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,70L330,70" stroke-width="0.8"/><path class="u" d="M16,70C21,62.1 26,54.3 31,48.8C36,43.2 41,40 46,40C51,40 56,43.2 61,48.8C66,54.3 71,62.1 76,70C81,77.9 86,85.7 91,91.2C96,96.8 101,100 106,100C111,100 116,96.8 121,91.2C126,85.7 131,77.9 136,70C141,62.1 146,54.3 151,48.8C156,43.2 161,40 166,40C171,40 176,43.2 181,48.8C186,54.3 191,62.1 196,70C201,77.9 206,85.7 211,91.2C216,96.8 221,100 226,100C231,100 236,96.8 241,91.2C246,85.7 251,77.9 256,70C261,62.1 266,54.3 271,48.8C276,43.2 281,40 286,40C291,40 296,43.2 301,48.8C306,54.3 311,62.1 316,70" stroke-width="1.9"/><circle cx="46" cy="40" r="4" fill="#E0B400" stroke="none"/><text x="54" y="34" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">A</text><circle cx="76" cy="70" r="4" fill="currentColor" stroke="none"/><text x="84" y="64" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">B</text><circle cx="106" cy="100" r="4" fill="currentColor" stroke="none"/><text x="106" y="117" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><circle cx="166" cy="40" r="4" fill="#E0B400" stroke="none"/><text x="174" y="34" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">D</text><path d="M50,128L72,128" stroke-width="1.4"/><path d="M76,128L71,130.2L71,125.8Z" fill="currentColor" stroke="none"/><path d="M46,128L51,125.8L51,130.2Z" fill="currentColor" stroke="none"/><text x="178" y="132" font-size="11" text-anchor="start" fill="currentColor" stroke="none">A to B,  λ/4: π/2</text><path d="M50,146L102,146" stroke-width="1.4"/><path d="M106,146L101,148.2L101,143.8Z" fill="currentColor" stroke="none"/><path d="M46,146L51,143.8L51,148.2Z" fill="currentColor" stroke="none"/><text x="178" y="150" font-size="11" text-anchor="start" fill="currentColor" stroke="none">A to C,  λ/2: π</text><path d="M50,164L162,164" stroke-width="1.4"/><path d="M166,164L161,166.2L161,161.8Z" fill="currentColor" stroke="none"/><path d="M46,164L51,161.8L51,166.2Z" fill="currentColor" stroke="none"/><text x="178" y="168" font-size="11" text-anchor="start" fill="currentColor" stroke="none">A to D,  λ: 2π</text><path d="M46,40L46,168" stroke-width="0.7" stroke-dasharray="2 4"/>
</svg>
<figcaption>A and D swing together. A and C are always opposite.</figcaption>
</figure>

One wavelength is one full round of phase, 2π. A part of it is the same part of 2π:

:::formula Phase difference
$$\Delta\phi=\frac{2\pi}\lambda\,\Delta x=k\,\Delta x$$

$$\Delta\phi=\frac{2\pi}T\,\Delta t$$

first line: two places; second line: two moments
:::

This **[[phase difference|phase-difference]]** decides everything when waves meet. Every point of a progressive wave has the **same amplitude** but its own phase.

```ng-numerical
id: phase-num
title: Two boats
question: Water waves are {{L}} m long. Two boats lie {{d}} m apart along the way of the waves. What is the phase difference of their bobbing?
var: L | 10 | 40 | 5
var: d | 2 | 8 | 1
answer: 360*d/L
unit: °
dp: 0
tol: 2
step: Part of a wavelength: $\dfrac{ {{d}} }{ {{L}} }={{d/L:3}}$
step: One wavelength is 360°: **{{360*d/L:0}}°**
```

**In one breath:** Δφ : 2π = Δx : λ.

## The rope’s speed is not the wave’s speed

<figure class="fig" id="arrows">
<svg viewBox="0 0 340 130" role="img" aria-label="A wave running to the right with an arrow on each point: points ahead of a crest go up, points behind it go down" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,64L300,64" stroke-width="0.8"/><path class="u" d="M16,64C22,56.1 28,48.3 34,42.8C40,37.2 46,34 52,34C58,34 64,37.2 70,42.8C76,48.3 82,56.1 88,64C94,71.9 100,79.7 106,85.2C112,90.8 118,94 124,94C130,94 136,90.8 142,85.2C148,79.7 154,71.9 160,64C166,56.1 172,48.3 178,42.8C184,37.2 190,34 196,34C202,34 208,37.2 214,42.8C220,48.3 226,56.1 232,64C238,71.9 244,79.7 250,85.2C256,90.8 262,94 268,94C274,94 280,90.8 286,85.2C292,79.7 298,71.9 304,64" stroke-width="1.9"/><circle cx="16" cy="64" r="2.4" fill="currentColor" stroke="none"/><path d="M16,64L16,84" stroke-width="1.3"/><path d="M16,88L13.8,83L18.2,83Z" fill="currentColor" stroke="none"/><circle cx="34" cy="42.8" r="2.4" fill="currentColor" stroke="none"/><path d="M34,42.8L34,55.8" stroke-width="1.3"/><path d="M34,59.8L31.8,54.8L36.2,54.8Z" fill="currentColor" stroke="none"/><circle cx="52" cy="34" r="2.4" fill="currentColor" stroke="none"/><circle cx="70" cy="42.8" r="2.4" fill="currentColor" stroke="none"/><path d="M70,42.8L70,29.8" stroke-width="1.3"/><path d="M70,25.8L72.2,30.8L67.8,30.8Z" fill="currentColor" stroke="none"/><circle cx="88" cy="64" r="2.4" fill="currentColor" stroke="none"/><path d="M88,64L88,44" stroke-width="1.3"/><path d="M88,40L90.2,45L85.8,45Z" fill="currentColor" stroke="none"/><circle cx="106" cy="85.2" r="2.4" fill="currentColor" stroke="none"/><path d="M106,85.2L106,72.2" stroke-width="1.3"/><path d="M106,68.2L108.2,73.2L103.8,73.2Z" fill="currentColor" stroke="none"/><circle cx="124" cy="94" r="2.4" fill="currentColor" stroke="none"/><circle cx="142" cy="85.2" r="2.4" fill="currentColor" stroke="none"/><path d="M142,85.2L142,98.2" stroke-width="1.3"/><path d="M142,102.2L139.8,97.2L144.2,97.2Z" fill="currentColor" stroke="none"/><circle cx="160" cy="64" r="2.4" fill="currentColor" stroke="none"/><path d="M160,64L160,84" stroke-width="1.3"/><path d="M160,88L157.8,83L162.2,83Z" fill="currentColor" stroke="none"/><circle cx="178" cy="42.8" r="2.4" fill="currentColor" stroke="none"/><path d="M178,42.8L178,55.8" stroke-width="1.3"/><path d="M178,59.8L175.8,54.8L180.2,54.8Z" fill="currentColor" stroke="none"/><circle cx="196" cy="34" r="2.4" fill="currentColor" stroke="none"/><circle cx="214" cy="42.8" r="2.4" fill="currentColor" stroke="none"/><path d="M214,42.8L214,29.8" stroke-width="1.3"/><path d="M214,25.8L216.2,30.8L211.8,30.8Z" fill="currentColor" stroke="none"/><circle cx="232" cy="64" r="2.4" fill="currentColor" stroke="none"/><path d="M232,64L232,44" stroke-width="1.3"/><path d="M232,40L234.2,45L229.8,45Z" fill="currentColor" stroke="none"/><circle cx="250" cy="85.2" r="2.4" fill="currentColor" stroke="none"/><path d="M250,85.2L250,72.2" stroke-width="1.3"/><path d="M250,68.2L252.2,73.2L247.8,73.2Z" fill="currentColor" stroke="none"/><circle cx="268" cy="94" r="2.4" fill="currentColor" stroke="none"/><circle cx="286" cy="85.2" r="2.4" fill="currentColor" stroke="none"/><path d="M286,85.2L286,98.2" stroke-width="1.3"/><path d="M286,102.2L283.8,97.2L288.2,97.2Z" fill="currentColor" stroke="none"/><circle cx="304" cy="64" r="2.4" fill="currentColor" stroke="none"/><path d="M304,64L304,84" stroke-width="1.3"/><path d="M304,88L301.8,83L306.2,83Z" fill="currentColor" stroke="none"/><circle cx="52" cy="34" r="4" fill="#E0B400" stroke="none"/><circle cx="196" cy="34" r="4" fill="#E0B400" stroke="none"/><path d="M238,16L295.2,16" stroke-width="1.8" stroke="#E0B400"/><path d="M300,16L294,18.7L294,13.3Z" fill="#E0B400" stroke="none"/><text x="306" y="20" font-size="11" text-anchor="start" fill="currentColor" stroke="none">wave</text><text x="158" y="122" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">Arrows: where each point goes next</text>
</svg>
<figcaption>The wave runs right. Ahead of a crest the rope goes up, behind it down, at the crest it rests.</figcaption>
</figure>

Two speeds live in every wave:

- the **wave** runs on with v = ω/k, always the same;
- a **point of the rope** swings across, fastest at the middle line with **aω**, at rest at the crest.

In the test rope the wave runs at 10 m/s, a point of rope at most at 0.05 × 31.4 = **1.6 m/s**.

```ng-explain
id: arrow-check
prompt: Look at the picture. If the wave ran to the left, what would change in the arrows?
lines: 2
answer: All of them turn round. A point always goes next where its neighbour on the side the wave comes from is now.
```

**In one breath:** Wave: ω/k. Point of the rope: at most aω.

## Does this function travel?

A shape runs on unchanged only if x and t come **together, as x − vt or x + vt**. But that is not enough: a real rope cannot be infinitely high, so y must stay **finite** everywhere and always.

```ng-fill
id: travel-fill
title: Could it be a travelling wave?
cols: Function | Verdict
row: 4 sin (5x − 2t) + 3 cos (5x − 2t) | [[yes, amplitude 5]]
row: (x − vt)² | [[no: grows without end]]
row: 1/(x + vt) | [[no: infinite where x = −vt]]
row: sin 3x · cos 10t | [[no: it stands, see below]]
row: 1/(1 + (x − vt)²) | [[yes: one pulse]]
```

**In one breath:** x ± vt together, and finite everywhere.

## Who decides what?

<figure class="fig" id="decide">
<svg viewBox="0 0 340 134" role="img" aria-label="The same rope shaken at the frequency nu and at twice this frequency: the second wave has half the wavelength" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,22.8L16,45.2" stroke-width="1.5"/><path d="M16,50L13.3,44L18.7,44Z" fill="currentColor" stroke="none"/><path d="M16,18L18.7,24L13.3,24Z" fill="currentColor" stroke="none"/><path class="u" d="M28,34C33,30.1 38,26.2 43,23.4C48,20.6 53,19 58,19C63,19 68,20.6 73,23.4C78,26.2 83,30.1 88,34C93,37.9 98,41.8 103,44.6C108,47.4 113,49 118,49C123,49 128,47.4 133,44.6C138,41.8 143,37.9 148,34C153,30.1 158,26.2 163,23.4C168,20.6 173,19 178,19C183,19 188,20.6 193,23.4C198,26.2 203,30.1 208,34C213,37.9 218,41.8 223,44.6C228,47.4 233,49 238,49C243,49 248,47.4 253,44.6C258,41.8 263,37.9 268,34" stroke-width="1.9"/><circle cx="58" cy="19" r="3.6" fill="#E0B400" stroke="none"/><circle cx="178" cy="19" r="3.6" fill="#E0B400" stroke="none"/><path d="M62,58L174,58" stroke-width="1.2"/><path d="M178,58L173,60.2L173,55.8Z" fill="currentColor" stroke="none"/><path d="M58,58L63,55.8L63,60.2Z" fill="currentColor" stroke="none"/><text x="118" y="71" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">λ</text><text x="280" y="38" font-size="11" text-anchor="start" fill="currentColor" stroke="none">ν, same v</text><path d="M16,80.8L16,103.2" stroke-width="1.5"/><path d="M16,108L13.3,102L18.7,102Z" fill="currentColor" stroke="none"/><path d="M16,76L18.7,82L13.3,82Z" fill="currentColor" stroke="none"/><path class="u" d="M28,92C30.5,88.1 33,84.2 35.5,81.4C38,78.6 40.5,77 43,77C45.5,77 48,78.6 50.5,81.4C53,84.2 55.5,88.1 58,92C60.5,95.9 63,99.8 65.5,102.6C68,105.4 70.5,107 73,107C75.5,107 78,105.4 80.5,102.6C83,99.8 85.5,95.9 88,92C90.5,88.1 93,84.2 95.5,81.4C98,78.6 100.5,77 103,77C105.5,77 108,78.6 110.5,81.4C113,84.2 115.5,88.1 118,92C120.5,95.9 123,99.8 125.5,102.6C128,105.4 130.5,107 133,107C135.5,107 138,105.4 140.5,102.6C143,99.8 145.5,95.9 148,92C150.5,88.1 153,84.2 155.5,81.4C158,78.6 160.5,77 163,77C165.5,77 168,78.6 170.5,81.4C173,84.2 175.5,88.1 178,92C180.5,95.9 183,99.8 185.5,102.6C188,105.4 190.5,107 193,107C195.5,107 198,105.4 200.5,102.6C203,99.8 205.5,95.9 208,92C210.5,88.1 213,84.2 215.5,81.4C218,78.6 220.5,77 223,77C225.5,77 228,78.6 230.5,81.4C233,84.2 235.5,88.1 238,92C240.5,95.9 243,99.8 245.5,102.6C248,105.4 250.5,107 253,107C255.5,107 258,105.4 260.5,102.6C263,99.8 265.5,95.9 268,92" stroke-width="1.9"/><circle cx="43" cy="77" r="3.6" fill="#E0B400" stroke="none"/><circle cx="103" cy="77" r="3.6" fill="#E0B400" stroke="none"/><path d="M47,116L99,116" stroke-width="1.2"/><path d="M103,116L98,118.2L98,113.8Z" fill="currentColor" stroke="none"/><path d="M43,116L48,113.8L48,118.2Z" fill="currentColor" stroke="none"/><text x="73" y="129" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">λ/2</text><text x="280" y="96" font-size="11" text-anchor="start" fill="currentColor" stroke="none">2ν, same v</text>
</svg>
<figcaption>One rope, one speed. Shake twice as often and the waves are half as long.</figcaption>
</figure>

- The **source** decides the **frequency**.
- The **medium** decides the **speed**.
- The **wavelength** is what is left: λ = v/ν.

Puzzle 2: shake twice as fast and the wave runs **no faster**. Its waves are half as long.

When a wave goes into another medium, ν stays (every push that arrives is handed on), v changes, and λ changes with it.

```ng-fill
id: bat-fill
title: A bat calls at 50 kHz over a lake
cols: Where | Frequency | Wavelength
row: air, 340 m/s | 50 kHz | [[6.8 mm]]
row: water, 1480 m/s | [[50 kHz]] | [[30 mm]]
```

**In one breath:** Source: ν. Medium: v. The rest: λ.

## Speed on a string

<figure class="fig" id="string">
<svg viewBox="0 0 340 122" role="img" aria-label="A string fixed to a wall runs over a pulley to a hanging load; a pulse runs along it" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M18,24L18,64" stroke-width="2"/><path d="M18,26L12,32" stroke-width="0.9"/><path d="M18,34L12,40" stroke-width="0.9"/><path d="M18,42L12,48" stroke-width="0.9"/><path d="M18,50L12,56" stroke-width="0.9"/><path d="M18,58L12,64" stroke-width="0.9"/><path class="u" d="M18,44L60,44" stroke-width="2.2"/><path class="u" d="M150,44L268,44" stroke-width="2.2"/><circle cx="268" cy="54" r="10" stroke-width="1.2"/><circle cx="268" cy="54" r="2" fill="currentColor" stroke="none"/><path d="M278,54L278,92" stroke-width="1.8"/><rect class="uf" x="264" y="92" width="28" height="24" rx="2" fill-opacity="0.25" stroke="none"/><rect x="264" y="92" width="28" height="24" rx="2" stroke-width="1.4"/><text x="298" y="108" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">T = Mg</text><path class="u" d="M60,44C61.7,44 63.3,44 65,44C66.7,44 68.3,44 70,44C71.7,43.9 73.3,43.9 75,43.8C76.7,43.7 78.3,43.5 80,43.2C81.7,42.8 83.3,42.3 85,41.4C86.7,40.5 88.3,39.3 90,37.7C91.7,36 93.3,34 95,32C96.7,30 98.3,27.9 100,26.4C101.7,24.9 103.3,24 105,24C106.7,24 108.3,24.9 110,26.4C111.7,27.9 113.3,30 115,32C116.7,34 118.3,36 120,37.7C121.7,39.3 123.3,40.5 125,41.4C126.7,42.3 128.3,42.8 130,43.2C131.7,43.5 133.3,43.7 135,43.8C136.7,43.9 138.3,43.9 140,44C141.7,44 143.3,44 145,44C146.7,44 148.3,44 150,44" stroke-width="2.2"/><circle cx="105" cy="24" r="3.8" fill="#E0B400" stroke="none"/><path d="M116,16L155.2,16" stroke-width="1.6" stroke="#E0B400"/><path d="M160,16L154,18.7L154,13.3Z" fill="#E0B400" stroke="none"/><text x="166" y="20" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">v</text><path d="M170,60L134.8,60" stroke-width="1.5"/><path d="M130,60L136,57.3L136,62.7Z" fill="currentColor" stroke="none"/><path d="M170,60L205.2,60" stroke-width="1.5"/><path d="M210,60L204,62.7L204,57.3Z" fill="currentColor" stroke="none"/><text x="170" y="78" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">T pulls it straight</text><text x="105" y="100" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">μ: kilograms per metre</text>
</svg>
<figcaption>The load sets the tension T. T hurries the wave, the mass per metre holds it back.</figcaption>
</figure>

What can the speed depend on? On the pull that straightens the string, the tension T, and on the mass that has to be moved, taken per metre: the **[[linear mass density|linear-mass-density]] μ = m/L**. Dimensions leave only one choice:

$$\left[\frac T\mu\right]=\frac{\text{MLT}^{-2}}{\text{ML}^{-1}}=\text{L}^2\text{T}^{-2}$$

That is a speed squared. The number in front, found with Newton’s laws, is 1:

:::formula Wave speed on a string
$$v=\sqrt{\frac T\mu}$$
:::

Test rope: T = 10 N, μ = 0.10 kg/m, so v = √100 = **10 m/s**. Neither the frequency nor the amplitude comes in.

```ng-numerical
id: string-num
title: How long does the jerk take?
question: A rope of {{L}} m has a mass of {{m}} kg and is pulled with {{F}} N. You jerk one end. After what time does the other end feel it?
var: L | 10 | 30 | 5
var: m | 1 | 4 | 0.5
var: F | 100 | 400 | 50
answer: L/sqrt(F*L/m)
unit: s
dp: 2
tol: 4
step: $\mu=\dfrac{ {{m}} }{ {{L}} }={{m/L:3}}$ kg/m
step: $v=\sqrt{\dfrac{ {{F}} }{ {{m/L:3}} }}={{sqrt(F*L/m):1}}$ m/s
step: $t=\dfrac Lv=$ **{{L/sqrt(F*L/m):2}} s**
```

**In one breath:** v = √(T/μ): pull hurries, mass delays.

## Speed of sound

<figure class="fig" id="speeds">
<svg viewBox="0 0 340 156" role="img" aria-label="Bars for the speed of sound: air 343, helium 1000, water 1480, soft tissue 1540, steel 5900 metres per second" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="82" y="20" font-size="11" text-anchor="end" fill="currentColor" stroke="none">air, 20 °C</text><rect class="uf" x="88" y="8" width="11.6" height="16" rx="1" fill-opacity="0.3" stroke="none"/><rect x="88" y="8" width="11.6" height="16" rx="1" stroke-width="1.2"/><text x="105.6" y="20" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">343</text><text x="82" y="46" font-size="11" text-anchor="end" fill="currentColor" stroke="none">helium</text><rect class="uf" x="88" y="34" width="33.9" height="16" rx="1" fill-opacity="0.3" stroke="none"/><rect x="88" y="34" width="33.9" height="16" rx="1" stroke-width="1.2"/><text x="127.9" y="46" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">1000</text><text x="82" y="72" font-size="11" text-anchor="end" fill="currentColor" stroke="none">water</text><rect class="uf" x="88" y="60" width="50.2" height="16" rx="1" fill-opacity="0.3" stroke="none"/><rect x="88" y="60" width="50.2" height="16" rx="1" stroke-width="1.2"/><text x="144.2" y="72" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">1480</text><text x="82" y="98" font-size="11" text-anchor="end" fill="currentColor" stroke="none">soft tissue</text><rect class="uf" x="88" y="86" width="52.2" height="16" rx="1" fill-opacity="0.3" stroke="none"/><rect x="88" y="86" width="52.2" height="16" rx="1" stroke-width="1.2"/><text x="146.2" y="98" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">1540</text><text x="82" y="124" font-size="11" text-anchor="end" fill="currentColor" stroke="none">steel</text><rect class="uf" x="88" y="112" width="200" height="16" rx="1" fill-opacity="0.3" stroke="none"/><rect x="88" y="112" width="200" height="16" rx="1" stroke-width="1.2"/><text x="294" y="124" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">5900</text><text x="188" y="150" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">speed of sound in m/s</text>
</svg>
<figcaption>About 340 in air, over four times as much in water, about 17 times in steel.</figcaption>
</figure>

The same idea for a squeeze. What pulls back is the stiffness against squeezing, the [[bulk modulus|bulk-modulus]] B; what delays is the density ρ:

:::formula Speed of longitudinal waves
$$v=\sqrt{\frac B\rho}\quad\text{(fluids)}$$

$$v=\sqrt{\frac Y\rho}\quad\text{(thin rod)}$$
:::

:::tip Dense does not mean fast
Steel is 6000 times as dense as air, which alone would make sound slower. It is faster because steel is more than a million times as stiff.
:::

```ng-numerical
id: rod-num
title: Along a rail
question: A metal has Y = {{Y}} × 10¹⁰ Pa and the density {{r}} kg/m³. How fast does sound run along a thin rod of it?
var: Y | 7 | 21 | 1
var: r | 2700 | 8700 | 1000
answer: sqrt(Y*10^10/r)
unit: m/s
dp: 0
tol: 2
step: $v=\sqrt{\dfrac{ {{Y}}\times10^{10}}{ {{r}} }}$
step: **{{sqrt(Y*10^10/r):0}} m/s**
```

**In one breath:** Stiffness over density, then the root.

## Newton’s guess and Laplace’s cure

<figure class="fig" id="guess">
<svg viewBox="0 0 340 110" role="img" aria-label="Three bars: Newton 280, Laplace 331, measured 331 metres per second at 0 degrees Celsius" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="66" y="23" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">Newton</text><rect class="uf" x="72" y="8" width="160.7" height="20" rx="1" fill-opacity="0.15" stroke="none"/><rect x="72" y="8" width="160.7" height="20" rx="1" stroke-width="1.3"/><text x="80" y="22" font-size="11" text-anchor="start" fill="currentColor" stroke="none">T constant</text><text x="268" y="23" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">280 m/s</text><text x="66" y="57" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">Laplace</text><rect class="uf" x="72" y="42" width="190" height="20" rx="1" fill-opacity="0.15" stroke="none"/><rect x="72" y="42" width="190" height="20" rx="1" stroke-width="1.3"/><text x="80" y="56" font-size="11" text-anchor="start" fill="currentColor" stroke="none">no heat flows</text><text x="268" y="57" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">331 m/s</text><text x="66" y="91" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">measured</text><rect class="uf" x="72" y="76" width="190" height="20" rx="1" fill-opacity="0.35" stroke="none"/><rect x="72" y="76" width="190" height="20" rx="1" stroke-width="1.3"/><text x="80" y="90" font-size="11" text-anchor="start" fill="currentColor" stroke="none">at 0 °C</text><text x="268" y="91" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">331 m/s</text><path d="M262,4L262,104" stroke-width="1.6" stroke="#E0B400" stroke-dasharray="4 3"/>
</svg>
<figcaption>Speed of sound in air at 0 °C. Newton is 15 % short.</figcaption>
</figure>

Newton took it that the squeezed air keeps its **temperature**. Then PV is constant, and the bulk modulus is simply **B = P**. At 0 °C:

$$v=\sqrt{\frac P\rho}=\sqrt{\frac{1.013\times10^5}{1.29}}$$

$$=280\ \text{m/s}$$

Measured: 331 m/s. Laplace saw why. In sound, squeezing and thinning follow each other so **quickly** that heat has no time to flow. The change is **[[adiabatic]]**: PV<sup>γ</sup> is constant, and **B = γP**. The squeezed air gets warmer and pushes back harder.

:::formula Speed of sound in a gas
$$v=\sqrt{\frac{\gamma P}\rho}$$

air: γ = 1.4, so v = 331 m/s at 0 °C
:::

```ng-derive
id: derive-laplace
title: Newton’s formula and Laplace’s correction
prompt: Find the bulk modulus of a gas for an isothermal and for an adiabatic change. From them get Newton’s and Laplace’s formulas for the speed of sound, and say why Laplace was right.
time: 8
check: $v=\sqrt{B/\rho}$ with $B=-\frac{\Delta P}{\Delta V/V}$ | 1
check: Isothermal: $P\Delta V+V\Delta P=0$, so $B=P$ | 1
check: Newton: $v=\sqrt{P/\rho}=280$ m/s, too small by 15 % | 1
check: Adiabatic: $\gamma P\Delta V+V\Delta P=0$, so $B=\gamma P$ | 1
check: Laplace: $v=\sqrt{\gamma P/\rho}=331$ m/s; quick changes, no time for heat to flow | 1
```

**In one breath:** Too quick for heat: B = γP, not P.

## Pressure, heat and moist air

Does sound run faster when P grows? Look at the formula with the gas law, ρ = PM/RT:

:::formula What the speed of sound depends on
$$v=\sqrt{\frac{\gamma RT}M}$$

T in kelvin, M = molar mass
:::

- **Pressure:** P has gone. Twice the pressure means twice the density. Puzzle 4: **not faster at all**.
- **Temperature:** v grows with √T, about 0.6 m/s for each degree.
- **Moist air:** a water molecule (18) is lighter than the average air molecule (29), so moist air is lighter: sound runs a little **faster**.

```ng-numerical
id: temp-num
title: A hot day
question: Sound runs at 331 m/s in air at 0 °C. How fast is it at {{t}} °C?
var: t | 10 | 50 | 5
answer: 331*sqrt((273+t)/273)
unit: m/s
dp: 0
tol: 0.6
step: $v=331\sqrt{\dfrac{273+{{t}} }{273}}$
step: **{{331*sqrt((273+t)/273):0}} m/s**
```

**In one breath:** Warmer and lighter: faster. Pressure: no change.

## There and back

<figure class="fig" id="scan">
<svg viewBox="0 0 340 128" role="img" aria-label="A probe sends a short sound into tissue; a round boundary sends it back; the depth is half the way the sound has run" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect class="uf" x="10" y="24" width="24" height="56" rx="4" fill-opacity="0.25" stroke="none"/><rect x="10" y="24" width="24" height="56" rx="4" stroke-width="1.4"/><text x="10" y="10" font-size="11" text-anchor="start" fill="currentColor" stroke="none">probe</text><rect class="uf" x="34" y="14" width="240" height="76" rx="0" fill-opacity="0.06" stroke="none"/><rect x="34" y="14" width="240" height="76" rx="0" stroke-width="1.2"/><circle class="uf" cx="204" cy="52" r="20" fill-opacity="0.3" stroke="none"/><circle cx="204" cy="52" r="20" stroke-width="1.4"/><path d="M38,42L178.2,42" stroke-width="1.7" stroke="#E0B400"/><path d="M183,42L177,44.7L177,39.3Z" fill="#E0B400" stroke="none"/><path d="M184,62L42.8,62" stroke-width="1.4"/><path d="M38,62L44,59.3L44,64.7Z" fill="currentColor" stroke="none"/><text x="108" y="35" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">out</text><text x="108" y="76" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">back</text><path d="M38.8,106L179.2,106" stroke-width="1.3"/><path d="M184,106L178,108.7L178,103.3Z" fill="currentColor" stroke="none"/><path d="M34,106L40,103.3L40,108.7Z" fill="currentColor" stroke="none"/><text x="109" y="121" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">d = vt/2</text><path d="M184,60L184,110" stroke-width="0.7" stroke-dasharray="2 3"/><path d="M34,90L34,110" stroke-width="0.7" stroke-dasharray="2 3"/>
</svg>
<figcaption>The sound runs the way twice. So halve it.</figcaption>
</figure>

An **[[echo]]** is a wave sent back from a boundary. It has run the way **twice**: d = vt/2. Bats, ships and ultrasound scanners all measure distances like this.

```ng-numerical
id: echo-num
title: How deep?
question: Ultrasound comes back from a boundary in soft tissue after {{t}} microseconds. How deep does the boundary lie? (v = 1540 m/s)
var: t | 20 | 200 | 10
answer: 1540*t*10^-4/2
unit: cm
dp: 2
tol: 2
step: Way there and back: $1540\times{{t}}\times10^{-6}={{1540*t*10^-6:3}}$ m
step: Half of it: **{{1540*t*10^-4/2:2}} cm**
```

**In one breath:** The echo runs twice, so halve the way.

## Two waves in one place

<figure class="fig" id="cross">
<svg viewBox="0 0 340 200" role="img" aria-label="Two pulses run towards each other, overlap and run on. On the same side they add to double height, on opposite sides they cancel for a moment" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="84" y="13" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">same side</text><path d="M8,52L160,52" stroke-width="0.5"/><path class="u" d="M8,52C9.3,52 10.7,52 12,51.9C13.3,51.9 14.7,51.8 16,51.6C17.3,51.5 18.7,51.2 20,50.8C21.3,50.3 22.7,49.6 24,48.6C25.3,47.6 26.7,46.3 28,44.6C29.3,43 30.7,41.1 32,39.2C33.3,37.3 34.7,35.4 36,34.1C37.3,32.8 38.7,32 40,32C41.3,32 42.7,32.8 44,34.1C45.3,35.4 46.7,37.3 48,39.2C49.3,41.1 50.7,43 52,44.6C53.3,46.3 54.7,47.6 56,48.6C57.3,49.6 58.7,50.3 60,50.8C61.3,51.2 62.7,51.5 64,51.6C65.3,51.8 66.7,51.9 68,51.9C69.3,52 70.7,52 72,52C73.3,52 74.7,52 76,52C77.3,52 78.7,52 80,52C81.3,52 82.7,52 84,52C85.3,52 86.7,52 88,52C89.3,52 90.7,52 92,52C93.3,52 94.7,52 96,52C97.3,52 98.7,52 100,51.9C101.3,51.9 102.7,51.8 104,51.6C105.3,51.5 106.7,51.2 108,50.8C109.3,50.3 110.7,49.6 112,48.6C113.3,47.6 114.7,46.3 116,44.6C117.3,43 118.7,41.1 120,39.2C121.3,37.3 122.7,35.4 124,34.1C125.3,32.8 126.7,32 128,32C129.3,32 130.7,32.8 132,34.1C133.3,35.4 134.7,37.3 136,39.2C137.3,41.1 138.7,43 140,44.6C141.3,46.3 142.7,47.6 144,48.6C145.3,49.6 146.7,50.3 148,50.8C149.3,51.2 150.7,51.5 152,51.6C153.3,51.8 154.7,51.9 156,51.9C157.3,52 158.7,52 160,52" stroke-width="2"/><path d="M31,22L45,22" stroke-width="1.4" stroke="#E0B400"/><path d="M49,22L44,24.2L44,19.8Z" fill="#E0B400" stroke="none"/><path d="M137,22L123,22" stroke-width="1.4" stroke="#E0B400"/><path d="M119,22L124,19.8L124,24.2Z" fill="#E0B400" stroke="none"/><path d="M8,110L160,110" stroke-width="0.5"/><path class="u" d="M8,110C9.3,110 10.7,110 12,110C13.3,110 14.7,110 16,110C17.3,110 18.7,110 20,110C21.3,110 22.7,110 24,110C25.3,110 26.7,110 28,110C29.3,110 30.7,110 32,110C33.3,110 34.7,110 36,110C37.3,110 38.7,110 40,110C41.3,110 42.7,110 44,110C45.3,110 46.7,110 48,110C49.3,110 50.7,110 52,110C53.3,109.9 54.7,109.9 56,109.8C57.3,109.7 58.7,109.6 60,109.3C61.3,108.9 62.7,108.4 64,107.5C65.3,106.6 66.7,105.2 68,103.2C69.3,101.2 70.7,98.6 72,95.3C73.3,92 74.7,88.2 76,84.4C77.3,80.6 78.7,76.9 80,74.2C81.3,71.6 82.7,70 84,70C85.3,70 86.7,71.6 88,74.2C89.3,76.9 90.7,80.6 92,84.4C93.3,88.2 94.7,92 96,95.3C97.3,98.6 98.7,101.2 100,103.2C101.3,105.2 102.7,106.6 104,107.5C105.3,108.4 106.7,108.9 108,109.3C109.3,109.6 110.7,109.7 112,109.8C113.3,109.9 114.7,109.9 116,110C117.3,110 118.7,110 120,110C121.3,110 122.7,110 124,110C125.3,110 126.7,110 128,110C129.3,110 130.7,110 132,110C133.3,110 134.7,110 136,110C137.3,110 138.7,110 140,110C141.3,110 142.7,110 144,110C145.3,110 146.7,110 148,110C149.3,110 150.7,110 152,110C153.3,110 154.7,110 156,110C157.3,110 158.7,110 160,110" stroke-width="2"/><path d="M8,168L160,168" stroke-width="0.5"/><path class="u" d="M8,168C9.3,168 10.7,168 12,167.9C13.3,167.9 14.7,167.8 16,167.6C17.3,167.5 18.7,167.2 20,166.8C21.3,166.3 22.7,165.6 24,164.6C25.3,163.6 26.7,162.3 28,160.6C29.3,159 30.7,157.1 32,155.2C33.3,153.3 34.7,151.4 36,150.1C37.3,148.8 38.7,148 40,148C41.3,148 42.7,148.8 44,150.1C45.3,151.4 46.7,153.3 48,155.2C49.3,157.1 50.7,159 52,160.6C53.3,162.3 54.7,163.6 56,164.6C57.3,165.6 58.7,166.3 60,166.8C61.3,167.2 62.7,167.5 64,167.6C65.3,167.8 66.7,167.9 68,167.9C69.3,168 70.7,168 72,168C73.3,168 74.7,168 76,168C77.3,168 78.7,168 80,168C81.3,168 82.7,168 84,168C85.3,168 86.7,168 88,168C89.3,168 90.7,168 92,168C93.3,168 94.7,168 96,168C97.3,168 98.7,168 100,167.9C101.3,167.9 102.7,167.8 104,167.6C105.3,167.5 106.7,167.2 108,166.8C109.3,166.3 110.7,165.6 112,164.6C113.3,163.6 114.7,162.3 116,160.6C117.3,159 118.7,157.1 120,155.2C121.3,153.3 122.7,151.4 124,150.1C125.3,148.8 126.7,148 128,148C129.3,148 130.7,148.8 132,150.1C133.3,151.4 134.7,153.3 136,155.2C137.3,157.1 138.7,159 140,160.6C141.3,162.3 142.7,163.6 144,164.6C145.3,165.6 146.7,166.3 148,166.8C149.3,167.2 150.7,167.5 152,167.6C153.3,167.8 154.7,167.9 156,167.9C157.3,168 158.7,168 160,168" stroke-width="2"/><path d="M119,138L133,138" stroke-width="1.4" stroke="#E0B400"/><path d="M137,138L132,140.2L132,135.8Z" fill="#E0B400" stroke="none"/><path d="M49,138L35,138" stroke-width="1.4" stroke="#E0B400"/><path d="M31,138L36,135.8L36,140.2Z" fill="#E0B400" stroke="none"/><text x="256" y="13" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">opposite sides</text><path d="M180,52L332,52" stroke-width="0.5"/><path class="u" d="M180,52C181.3,52 182.7,52 184,51.9C185.3,51.9 186.7,51.8 188,51.6C189.3,51.5 190.7,51.2 192,50.8C193.3,50.3 194.7,49.6 196,48.6C197.3,47.6 198.7,46.3 200,44.6C201.3,43 202.7,41.1 204,39.2C205.3,37.3 206.7,35.4 208,34.1C209.3,32.8 210.7,32 212,32C213.3,32 214.7,32.8 216,34.1C217.3,35.4 218.7,37.3 220,39.2C221.3,41.1 222.7,43 224,44.6C225.3,46.3 226.7,47.6 228,48.6C229.3,49.6 230.7,50.3 232,50.8C233.3,51.2 234.7,51.5 236,51.6C237.3,51.8 238.7,51.9 240,51.9C241.3,52 242.7,52 244,52C245.3,52 246.7,52 248,52C249.3,52 250.7,52 252,52C253.3,52 254.7,52 256,52C257.3,52 258.7,52 260,52C261.3,52 262.7,52 264,52C265.3,52 266.7,52 268,52C269.3,52 270.7,52 272,52.1C273.3,52.1 274.7,52.2 276,52.4C277.3,52.5 278.7,52.8 280,53.2C281.3,53.7 282.7,54.4 284,55.4C285.3,56.4 286.7,57.7 288,59.4C289.3,61 290.7,62.9 292,64.8C293.3,66.7 294.7,68.6 296,69.9C297.3,71.2 298.7,72 300,72C301.3,72 302.7,71.2 304,69.9C305.3,68.6 306.7,66.7 308,64.8C309.3,62.9 310.7,61 312,59.4C313.3,57.7 314.7,56.4 316,55.4C317.3,54.4 318.7,53.7 320,53.2C321.3,52.8 322.7,52.5 324,52.4C325.3,52.2 326.7,52.1 328,52.1C329.3,52 330.7,52 332,52" stroke-width="2"/><path d="M203,22L217,22" stroke-width="1.4" stroke="#E0B400"/><path d="M221,22L216,24.2L216,19.8Z" fill="#E0B400" stroke="none"/><path d="M309,78L295,78" stroke-width="1.4" stroke="#E0B400"/><path d="M291,78L296,75.8L296,80.2Z" fill="#E0B400" stroke="none"/><path d="M180,110L332,110" stroke-width="0.5"/><path class="u" d="M180,110C181.3,110 182.7,110 184,110C185.3,110 186.7,110 188,110C189.3,110 190.7,110 192,110C193.3,110 194.7,110 196,110C197.3,110 198.7,110 200,110C201.3,110 202.7,110 204,110C205.3,110 206.7,110 208,110C209.3,110 210.7,110 212,110C213.3,110 214.7,110 216,110C217.3,110 218.7,110 220,110C221.3,110 222.7,110 224,110C225.3,110 226.7,110 228,110C229.3,110 230.7,110 232,110C233.3,110 234.7,110 236,110C237.3,110 238.7,110 240,110C241.3,110 242.7,110 244,110C245.3,110 246.7,110 248,110C249.3,110 250.7,110 252,110C253.3,110 254.7,110 256,110C257.3,110 258.7,110 260,110C261.3,110 262.7,110 264,110C265.3,110 266.7,110 268,110C269.3,110 270.7,110 272,110C273.3,110 274.7,110 276,110C277.3,110 278.7,110 280,110C281.3,110 282.7,110 284,110C285.3,110 286.7,110 288,110C289.3,110 290.7,110 292,110C293.3,110 294.7,110 296,110C297.3,110 298.7,110 300,110C301.3,110 302.7,110 304,110C305.3,110 306.7,110 308,110C309.3,110 310.7,110 312,110C313.3,110 314.7,110 316,110C317.3,110 318.7,110 320,110C321.3,110 322.7,110 324,110C325.3,110 326.7,110 328,110C329.3,110 330.7,110 332,110" stroke-width="2"/><path d="M180,168L332,168" stroke-width="0.5"/><path class="u" d="M180,168C181.3,168 182.7,168 184,168.1C185.3,168.1 186.7,168.2 188,168.4C189.3,168.5 190.7,168.8 192,169.2C193.3,169.7 194.7,170.4 196,171.4C197.3,172.4 198.7,173.7 200,175.4C201.3,177 202.7,178.9 204,180.8C205.3,182.7 206.7,184.6 208,185.9C209.3,187.2 210.7,188 212,188C213.3,188 214.7,187.2 216,185.9C217.3,184.6 218.7,182.7 220,180.8C221.3,178.9 222.7,177 224,175.4C225.3,173.7 226.7,172.4 228,171.4C229.3,170.4 230.7,169.7 232,169.2C233.3,168.8 234.7,168.5 236,168.4C237.3,168.2 238.7,168.1 240,168.1C241.3,168 242.7,168 244,168C245.3,168 246.7,168 248,168C249.3,168 250.7,168 252,168C253.3,168 254.7,168 256,168C257.3,168 258.7,168 260,168C261.3,168 262.7,168 264,168C265.3,168 266.7,168 268,168C269.3,168 270.7,168 272,167.9C273.3,167.9 274.7,167.8 276,167.6C277.3,167.5 278.7,167.2 280,166.8C281.3,166.3 282.7,165.6 284,164.6C285.3,163.6 286.7,162.3 288,160.6C289.3,159 290.7,157.1 292,155.2C293.3,153.3 294.7,151.4 296,150.1C297.3,148.8 298.7,148 300,148C301.3,148 302.7,148.8 304,150.1C305.3,151.4 306.7,153.3 308,155.2C309.3,157.1 310.7,159 312,160.6C313.3,162.3 314.7,163.6 316,164.6C317.3,165.6 318.7,166.3 320,166.8C321.3,167.2 322.7,167.5 324,167.6C325.3,167.8 326.7,167.9 328,167.9C329.3,168 330.7,168 332,168" stroke-width="2"/><path d="M291,138L305,138" stroke-width="1.4" stroke="#E0B400"/><path d="M309,138L304,140.2L304,135.8Z" fill="#E0B400" stroke="none"/><path d="M221,194L207,194" stroke-width="1.4" stroke="#E0B400"/><path d="M203,194L208,191.8L208,196.2Z" fill="#E0B400" stroke="none"/><path d="M170,20L170,196" stroke-width="0.6" stroke-dasharray="2 4"/>
</svg>
<figcaption>Top to bottom: before, at the meeting, after. Each runs on as if it were alone.</figcaption>
</figure>

Two balls that meet knock each other away. Two waves go **through** each other. While they overlap, the displacements **add, with their signs**; after that each runs on as if nothing had happened.

:::formula Principle of superposition
$$y=y_1+y_2$$
:::

Puzzle 3: in the flat moment the rope is flat, but **not at rest**. Its points are moving fast through the middle line. All the energy is energy of motion, and it builds both pulses again.

```ng-explain
id: cross-check
prompt: Two pulses, 3 cm up and 2 cm down, run towards each other. How high is the rope when their middles meet? And a second later?
lines: 2
answer: 3 − 2 = 1 cm up. Later both are back as before: 3 cm up and 2 cm down, each running on its own way.
```

**In one breath:** Meet, add with signs, run on.

## Two equal waves, one behind the other

<figure class="fig" id="inter">
<svg viewBox="0 0 340 176" role="img" aria-label="Two equal waves in step add to a wave of double height; two waves half a period apart cancel completely" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="85" y="14" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">in step: φ = 0</text><path class="u" d="M12,44C15,40.9 18.1,37.7 21.1,35.5C24.2,33.3 27.2,32 30.2,32C33.3,32 36.3,33.3 39.4,35.5C42.4,37.7 45.5,40.9 48.5,44C51.5,47.1 54.6,50.3 57.6,52.5C60.7,54.7 63.7,56 66.8,56C69.8,56 72.8,54.7 75.9,52.5C78.9,50.3 82,47.1 85,44C88,40.9 91.1,37.7 94.1,35.5C97.2,33.3 100.2,32 103.2,32C106.3,32 109.3,33.3 112.4,35.5C115.4,37.7 118.5,40.9 121.5,44C124.5,47.1 127.6,50.3 130.6,52.5C133.7,54.7 136.7,56 139.8,56C142.8,56 145.8,54.7 148.9,52.5C151.9,50.3 155,47.1 158,44" stroke-width="1.7"/><path d="M12,84C15,80.9 18.1,77.7 21.1,75.5C24.2,73.3 27.2,72 30.2,72C33.3,72 36.3,73.3 39.4,75.5C42.4,77.7 45.5,80.9 48.5,84C51.5,87.1 54.6,90.3 57.6,92.5C60.7,94.7 63.7,96 66.8,96C69.8,96 72.8,94.7 75.9,92.5C78.9,90.3 82,87.1 85,84C88,80.9 91.1,77.7 94.1,75.5C97.2,73.3 100.2,72 103.2,72C106.3,72 109.3,73.3 112.4,75.5C115.4,77.7 118.5,80.9 121.5,84C124.5,87.1 127.6,90.3 130.6,92.5C133.7,94.7 136.7,96 139.8,96C142.8,96 145.8,94.7 148.9,92.5C151.9,90.3 155,87.1 158,84" stroke-width="1.7" stroke-dasharray="5 3"/><text x="85" y="112" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">=</text><path class="u" d="M12,146C15,139.7 18.1,133.5 21.1,129C24.2,124.6 27.2,122 30.2,122C33.3,122 36.3,124.6 39.4,129C42.4,133.5 45.5,139.7 48.5,146C51.5,152.3 54.6,158.5 57.6,163C60.7,167.4 63.7,170 66.8,170C69.8,170 72.8,167.4 75.9,163C78.9,158.5 82,152.3 85,146C88,139.7 91.1,133.5 94.1,129C97.2,124.6 100.2,122 103.2,122C106.3,122 109.3,124.6 112.4,129C115.4,133.5 118.5,139.7 121.5,146C124.5,152.3 127.6,158.5 130.6,163C133.7,167.4 136.7,170 139.8,170C142.8,170 145.8,167.4 148.9,163C151.9,158.5 155,152.3 158,146" stroke-width="2.2"/><circle cx="30.2" cy="122" r="3.6" fill="#E0B400" stroke="none"/><circle cx="103.2" cy="122" r="3.6" fill="#E0B400" stroke="none"/><text x="255" y="14" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">opposite: φ = π</text><path class="u" d="M182,44C185,40.9 188.1,37.7 191.1,35.5C194.2,33.3 197.2,32 200.2,32C203.3,32 206.3,33.3 209.4,35.5C212.4,37.7 215.5,40.9 218.5,44C221.5,47.1 224.6,50.3 227.6,52.5C230.7,54.7 233.7,56 236.8,56C239.8,56 242.8,54.7 245.9,52.5C248.9,50.3 252,47.1 255,44C258,40.9 261.1,37.7 264.1,35.5C267.2,33.3 270.2,32 273.2,32C276.3,32 279.3,33.3 282.4,35.5C285.4,37.7 288.5,40.9 291.5,44C294.5,47.1 297.6,50.3 300.6,52.5C303.7,54.7 306.7,56 309.8,56C312.8,56 315.8,54.7 318.9,52.5C321.9,50.3 325,47.1 328,44" stroke-width="1.7"/><path d="M182,84C185,87.1 188.1,90.3 191.1,92.5C194.2,94.7 197.2,96 200.2,96C203.3,96 206.3,94.7 209.4,92.5C212.4,90.3 215.5,87.1 218.5,84C221.5,80.9 224.6,77.7 227.6,75.5C230.7,73.3 233.7,72 236.8,72C239.8,72 242.8,73.3 245.9,75.5C248.9,77.7 252,80.9 255,84C258,87.1 261.1,90.3 264.1,92.5C267.2,94.7 270.2,96 273.2,96C276.3,96 279.3,94.7 282.4,92.5C285.4,90.3 288.5,87.1 291.5,84C294.5,80.9 297.6,77.7 300.6,75.5C303.7,73.3 306.7,72 309.8,72C312.8,72 315.8,73.3 318.9,75.5C321.9,77.7 325,80.9 328,84" stroke-width="1.7" stroke-dasharray="5 3"/><text x="255" y="112" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">=</text><path class="u" d="M182,146L328,146" stroke-width="2.2"/><text x="85" y="68" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text><text x="255" y="68" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+</text>
</svg>
<figcaption>In step: twice as high. Opposite: nothing left.</figcaption>
</figure>

Two waves with the same a, k and ω run the same way; the second is ahead in phase by φ. Add them with sin A + sin B = 2 sin ½(A + B) cos ½(A − B):

:::formula Interference of two equal waves
$$y=2a\cos\frac\phi2\ \sin\left(kx-\omega t+\frac\phi2\right)$$

new amplitude: $2a\cos\dfrac\phi2$
:::

Still the same kind of wave; only its amplitude has changed. This is **[[interference]]**.

- **φ = 0, 2π, …:** in step, amplitude **2a**: [[constructive|constructive-interference]].
- **φ = π, 3π, …:** opposite, amplitude **0**: [[destructive|destructive-interference]].

```ng-graph
id: inter-graph
title: Push one wave against the other
x: position (m) | 0 | 4
y: y (cm) | -10 | 10
curve: sum | 5*sin(pi*x)+5*sin(pi*x+f*pi)
curve: first | 5*sin(pi*x)
curve: second | 5*sin(pi*x+f*pi)
slider: f | phase difference (in π) | 0 | 2 | 0.1 | 0.5
note: Find the two places of the slider where the sum is largest and the one where nothing is left. Headphones that cancel noise work at the second one.
```

```ng-fill
id: inter-fill
title: Two waves of amplitude 5 cm
cols: Phase difference | Amplitude of the sum
row: 0 | [[10 cm]]
row: 90° | [[7.1 cm]]
row: 120° | [[5 cm]]
row: 180° | [[0]]
```

**In one breath:** In step 2a, opposite 0, in between 2a cos ½φ.

## At the end of the rope

<figure class="fig" id="ends">
<svg viewBox="0 0 340 164" role="img" aria-label="A pulse on a string comes back upside down from a fixed end and upright from a free ring" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="82" y="14" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">fixed end</text><path class="u" d="M8,58C9.9,58 11.8,58 13.8,58C15.7,58 17.6,58 19.5,58C21.4,58 23.3,58 25.2,58C27.2,58 29.1,58 31,58C32.9,58 34.8,58 36.8,58C38.7,58 40.6,58 42.5,58C44.4,58 46.3,58 48.2,58C50.2,58 52.1,57.9 54,57.8C55.9,57.7 57.8,57.4 59.8,56.8C61.7,56.2 63.6,55.3 65.5,53.6C67.4,52 69.3,49.6 71.2,46.9C73.2,44.2 75.1,41.2 77,39C78.9,36.9 80.8,35.7 82.8,36.1C84.7,36.4 86.6,38.3 88.5,40.9C90.4,43.4 92.3,46.4 94.2,48.9C96.2,51.5 98.1,53.4 100,54.8C101.9,56.1 103.8,56.8 105.8,57.2C107.7,57.6 109.6,57.8 111.5,57.9C113.4,58 115.3,58 117.2,58C119.2,58 121.1,58 123,58C124.9,58 126.8,58 128.8,58C130.7,58 132.6,58 134.5,58C136.4,58 138.3,58 140.2,58C142.2,58 144.1,58 146,58" stroke-width="2"/><path d="M146,36L146,80" stroke-width="2"/><path d="M146,38L152,44" stroke-width="0.9"/><path d="M146,46L152,52" stroke-width="0.9"/><path d="M146,54L152,60" stroke-width="0.9"/><path d="M146,62L152,68" stroke-width="0.9"/><path d="M146,70L152,76" stroke-width="0.9"/><path d="M146,78L152,84" stroke-width="0.9"/><path d="M92,27L112,27" stroke-width="1.5" stroke="#E0B400"/><path d="M116,27L111,29.2L111,24.8Z" fill="#E0B400" stroke="none"/><path class="u" d="M8,124C9.9,124 11.8,124 13.8,124C15.7,124 17.6,124 19.5,124C21.4,124 23.3,124 25.2,124C27.2,124 29.1,124 31,124C32.9,124 34.8,124 36.8,124C38.7,124 40.6,124 42.5,124C44.4,124 46.3,124 48.2,124C50.2,124 52.1,124.1 54,124.2C55.9,124.3 57.8,124.6 59.8,125.2C61.7,125.8 63.6,126.7 65.5,128.4C67.4,130 69.3,132.4 71.2,135.1C73.2,137.8 75.1,140.8 77,143C78.9,145.1 80.8,146.3 82.8,145.9C84.7,145.6 86.6,143.7 88.5,141.1C90.4,138.6 92.3,135.6 94.2,133.1C96.2,130.5 98.1,128.6 100,127.2C101.9,125.9 103.8,125.2 105.8,124.8C107.7,124.4 109.6,124.2 111.5,124.1C113.4,124 115.3,124 117.2,124C119.2,124 121.1,124 123,124C124.9,124 126.8,124 128.8,124C130.7,124 132.6,124 134.5,124C136.4,124 138.3,124 140.2,124C142.2,124 144.1,124 146,124" stroke-width="2"/><path d="M146,102L146,146" stroke-width="2"/><path d="M146,104L152,110" stroke-width="0.9"/><path d="M146,112L152,118" stroke-width="0.9"/><path d="M146,120L152,126" stroke-width="0.9"/><path d="M146,128L152,134" stroke-width="0.9"/><path d="M146,136L152,142" stroke-width="0.9"/><path d="M146,144L152,150" stroke-width="0.9"/><path d="M72,155L52,155" stroke-width="1.5" stroke="#E0B400"/><path d="M48,155L53,152.8L53,157.2Z" fill="#E0B400" stroke="none"/><text x="258" y="14" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">free end</text><path class="u" d="M184,58C185.9,58 187.8,58 189.8,58C191.7,58 193.6,58 195.5,58C197.4,58 199.3,58 201.2,58C203.2,58 205.1,58 207,58C208.9,58 210.8,58 212.8,58C214.7,58 216.6,58 218.5,58C220.4,58 222.3,58 224.2,58C226.2,58 228.1,57.9 230,57.8C231.9,57.7 233.8,57.4 235.8,56.8C237.7,56.2 239.6,55.3 241.5,53.6C243.4,52 245.3,49.6 247.2,46.9C249.2,44.2 251.1,41.2 253,39C254.9,36.9 256.8,35.7 258.8,36.1C260.7,36.4 262.6,38.3 264.5,40.9C266.4,43.4 268.3,46.4 270.2,48.9C272.2,51.5 274.1,53.4 276,54.8C277.9,56.1 279.8,56.8 281.8,57.2C283.7,57.6 285.6,57.8 287.5,57.9C289.4,58 291.3,58 293.2,58C295.2,58 297.1,58 299,58C300.9,58 302.8,58 304.8,58C306.7,58 308.6,58 310.5,58C312.4,58 314.3,58 316.2,58C318.2,58 320.1,58 322,58" stroke-width="2"/><path d="M322,32L322,84" stroke-width="1.6"/><circle cx="322" cy="58" r="4" stroke-width="1.6"/><path d="M268,27L288,27" stroke-width="1.5" stroke="#E0B400"/><path d="M292,27L287,29.2L287,24.8Z" fill="#E0B400" stroke="none"/><path class="u" d="M184,124C185.9,124 187.8,124 189.8,124C191.7,124 193.6,124 195.5,124C197.4,124 199.3,124 201.2,124C203.2,124 205.1,124 207,124C208.9,124 210.8,124 212.8,124C214.7,124 216.6,124 218.5,124C220.4,124 222.3,124 224.2,124C226.2,124 228.1,123.9 230,123.8C231.9,123.7 233.8,123.4 235.8,122.8C237.7,122.2 239.6,121.3 241.5,119.6C243.4,118 245.3,115.6 247.2,112.9C249.2,110.2 251.1,107.2 253,105C254.9,102.9 256.8,101.7 258.8,102.1C260.7,102.4 262.6,104.3 264.5,106.9C266.4,109.4 268.3,112.4 270.2,114.9C272.2,117.5 274.1,119.4 276,120.8C277.9,122.1 279.8,122.8 281.8,123.2C283.7,123.6 285.6,123.8 287.5,123.9C289.4,124 291.3,124 293.2,124C295.2,124 297.1,124 299,124C300.9,124 302.8,124 304.8,124C306.7,124 308.6,124 310.5,124C312.4,124 314.3,124 316.2,124C318.2,124 320.1,124 322,124" stroke-width="2"/><path d="M322,98L322,150" stroke-width="1.6"/><circle cx="322" cy="124" r="4" stroke-width="1.6"/><path d="M248,93L228,93" stroke-width="1.5" stroke="#E0B400"/><path d="M224,93L229,90.8L229,95.2Z" fill="#E0B400" stroke="none"/><path d="M168,22L168,160" stroke-width="0.6" stroke-dasharray="2 4"/>
</svg>
<figcaption>Above: on the way there. Below: on the way back.</figcaption>
</figure>

**Fixed end.** The last point cannot move. The rope pulls the wall up, the wall pulls the rope down (third law), and the pulse comes back **upside down**: a phase jump of π.

**Free end.** A light ring on a rod can follow. The pulse comes back **upright**, with no jump. At the ring itself the swing is twice as high.

:::formula Reflection of a wave
Fixed end: phase jump π (upside down)

Free end: no phase jump (upright)
:::

<aside class="side-note"><b>Side note:</b> For a wave a sin (kx − ωt) the book writes the one from a fixed end as −a sin (kx + ωt). The minus stands for the jump of π. In that writing the wall is not at x = 0. If you put the wall at x = 0, the two must cancel there, and that needs +a sin (kx + ωt), as in the next sections.</aside>

```ng-video
id: video-reflect
title: Bell Labs Wave Machine: Reflection
youtube: https://www.youtube.com/watch?v=YQHbRw_hyz4
channel: MIT Physics Instructional Resources Lab
note: Before each run write down “upright” or “upside down”, then check.
```

```ng-explain
id: ends-check
prompt: A hill arrives at a fixed end. Use superposition: what must the returning pulse look like so that the last point never moves?
lines: 2
answer: At the end the two displacements must always add up to zero. So the returning pulse must be a valley of the same size: upside down.
```

**In one breath:** Fixed: upside down. Free: upright.

## Part goes on, part comes back

<figure class="fig" id="joint">
<svg viewBox="0 0 340 150" role="img" aria-label="A pulse meets the joint of a light and a heavy string: a small part returns upside down, a part goes on in the heavy string" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path class="u" d="M10,40C12,40 14,40 16,40C18,40 20,40 22,40C24,40 26,40 28,40C30,40 32,40 34,40C36,40 38,40 40,40C42,40 44,40 46,40C48,40 50,40 52,40C54,40 56,39.9 58,39.8C60,39.6 62,39.3 64,38.6C66,37.9 68,36.7 70,34.7C72,32.7 74,29.9 76,26.7C78,23.6 80,20.2 82,18.2C84,16.1 86,15.5 88,16.6C90,17.7 92,20.5 94,23.6C96,26.7 98,30 100,32.5C102,35 104,36.7 106,37.7C108,38.8 110,39.3 112,39.6C114,39.8 116,39.9 118,39.9C120,40 122,40 124,40C126,40 128,40 130,40C132,40 134,40 136,40C138,40 140,40 142,40C144,40 146,40 148,40C150,40 152,40 154,40C156,40 158,40 160,40C162,40 164,40 166,40" stroke-width="1.6"/><path class="u" d="M166,40L330,40" stroke-width="4"/><path d="M98,12L120,12" stroke-width="1.5" stroke="#E0B400"/><path d="M124,12L119,14.2L119,9.8Z" fill="#E0B400" stroke="none"/><circle cx="166" cy="40" r="4" fill="currentColor" stroke="none"/><path class="u" d="M10,104C12,104 14,104 16,104C18,104 20,104 22,104C24,104 26,104 28,104C30,104 32,104 34,104C36,104 38,104 40,104C42,104 44,104 46,104C48,104 50,104 52,104.1C54,104.2 56,104.3 58,104.7C60,105 62,105.6 64,106.6C66,107.6 68,109.1 70,110.6C72,112.2 74,113.9 76,114.9C78,115.9 80,116.3 82,115.7C84,115.2 86,113.8 88,112.2C90,110.7 92,109 94,107.8C96,106.5 98,105.7 100,105.1C102,104.6 104,104.4 106,104.2C108,104.1 110,104 112,104C114,104 116,104 118,104C120,104 122,104 124,104C126,104 128,104 130,104C132,104 134,104 136,104C138,104 140,104 142,104C144,104 146,104 148,104C150,104 152,104 154,104C156,104 158,104 160,104C162,104 164,104 166,104" stroke-width="1.6"/><path class="u" d="M166,104C168,104 169.9,104 171.9,104C173.8,104 175.8,104 177.7,104C179.7,104 181.6,104 183.6,104C185.5,104 187.5,104 189.4,104C191.4,104 193.3,104 195.3,103.8C197.2,103.7 199.2,103.3 201.1,101.9C203.1,100.6 205,97.9 207,95.2C209,92.5 210.9,90.5 212.9,91.1C214.8,91.8 216.8,94.9 218.7,97.6C220.7,100.2 222.6,102.1 224.6,102.9C226.5,103.7 228.5,103.9 230.4,103.9C232.4,104 234.3,104 236.3,104C238.2,104 240.2,104 242.1,104C244.1,104 246,104 248,104C250,104 251.9,104 253.9,104C255.8,104 257.8,104 259.7,104C261.7,104 263.6,104 265.6,104C267.5,104 269.5,104 271.4,104C273.4,104 275.3,104 277.3,104C279.2,104 281.2,104 283.1,104C285.1,104 287,104 289,104C291,104 292.9,104 294.9,104C296.8,104 298.8,104 300.7,104C302.7,104 304.6,104 306.6,104C308.5,104 310.5,104 312.4,104C314.4,104 316.3,104 318.3,104C320.2,104 322.2,104 324.1,104C326.1,104 328,104 330,104" stroke-width="4"/><path d="M70,126L50,126" stroke-width="1.5" stroke="#E0B400"/><path d="M46,126L51,123.8L51,128.2Z" fill="#E0B400" stroke="none"/><path d="M222,84L240,84" stroke-width="1.5" stroke="#E0B400"/><path d="M244,84L239,86.2L239,81.8Z" fill="#E0B400" stroke="none"/><circle cx="166" cy="104" r="4" fill="currentColor" stroke="none"/><text x="12" y="14" font-size="11" text-anchor="start" fill="currentColor" stroke="none">light string</text><text x="328" y="14" font-size="11" text-anchor="end" fill="currentColor" stroke="none">heavy string</text><text x="40" y="142" font-size="11" text-anchor="start" fill="currentColor" stroke="none">part comes back</text><text x="196" y="142" font-size="11" text-anchor="start" fill="currentColor" stroke="none">part goes on</text>
</svg>
<figcaption>At a joint the energy is shared. The frequency stays, speed and wavelength change.</figcaption>
</figure>

Between wall and free ring lie all real boundaries: a thin string tied to a thick one, air and water, muscle and bone. **Part of the energy comes back, part goes on.** The more the two media differ, the more comes back.

Air and skin differ so much that almost all ultrasound would be sent back. That is why a gel is put under the probe: no air, no lost sound.

```ng-explain
id: joint-check
prompt: You shout at the surface of a swimming pool. Your friend under water hears almost nothing. Where has the sound gone?
lines: 2
answer: Back into the air: water is so much denser and stiffer that nearly all of the energy is reflected at the surface.
```

**In one breath:** Different media share the wave.

## A wave that stands

Send a wave along a rope and let it meet its own reflection: two equal waves in opposite directions.

$$y=a\sin(kx-\omega t)+a\sin(kx+\omega t)$$

:::formula Standing wave
$$y=2a\sin kx\ \cos\omega t$$
:::

x and t have **come apart**. Nothing runs any more. Every point swings with cos ωt, and the place only says **how far**: the amplitude is 2a sin kx. This is a **[[standing wave|standing-wave]]**.

```ng-graph
id: stand-graph
title: Two runners make a stander
x: position (m) | 0 | 4
y: y (cm) | -10 | 10
curve: sum | 5*sin(pi*x-2*pi*t)+5*sin(pi*x+2*pi*t)
curve: runs right | 5*sin(pi*x-2*pi*t)
curve: runs left | 5*sin(pi*x+2*pi*t)
slider: t | time (in T) | 0 | 1 | 0.05 | 0.1
note: Move the time slowly. The two thin waves pass each other; the sum goes up and down on the spot and is always zero at 0, 1, 2, 3 and 4 m.
```

```ng-derive
id: derive-stand
title: Derive the standing wave
prompt: A wave is reflected at a fixed end. Superpose the two waves, show that the result does not travel, and find where the nodes and antinodes lie.
time: 7
check: $y_1=a\sin(kx-\omega t)$, $y_2=a\sin(kx+\omega t)$ | 1
check: Sum: $y=2a\sin kx\cos\omega t$ | 1
check: Not of the form $x\pm vt$; amplitude $2a\sin kx$ depends on the place | 1
check: Nodes: $\sin kx=0$, $x=\frac{n\lambda}2$ | 1
check: Antinodes: $\sin kx=\pm1$, $x=(n+\frac12)\frac\lambda2$ | 1
```

**In one breath:** Two equal waves, opposite ways: one swings on the spot.

## Nodes and antinodes

```ng-figure
id: stand
title: Always at rest, always the largest
svg:
<svg viewBox="0 0 340 160" role="img" aria-label="A standing wave of three loops between two fixed ends: four nodes at rest and three antinodes with the largest swing; the distance between nodes is half a wavelength" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,44L20,116" stroke-width="2"/><path d="M20,46L14,52" stroke-width="0.9"/><path d="M20,54L14,60" stroke-width="0.9"/><path d="M20,62L14,68" stroke-width="0.9"/><path d="M20,70L14,76" stroke-width="0.9"/><path d="M20,78L14,84" stroke-width="0.9"/><path d="M20,86L14,92" stroke-width="0.9"/><path d="M20,94L14,100" stroke-width="0.9"/><path d="M20,102L14,108" stroke-width="0.9"/><path d="M20,110L14,116" stroke-width="0.9"/><path d="M20,80L320,80" stroke-width="0.7"/><path class="u" d="M20,80C24.2,75.8 28.3,71.6 32.5,67.8C36.7,63.9 40.8,60.3 45,57.4C49.2,54.4 53.3,52 57.5,50.4C61.7,48.8 65.8,48 70,48C74.2,48 78.3,48.8 82.5,50.4C86.7,52 90.8,54.4 95,57.4C99.2,60.3 103.3,63.9 107.5,67.8C111.7,71.6 115.8,75.8 120,80C124.2,84.2 128.3,88.4 132.5,92.2C136.7,96.1 140.8,99.7 145,102.6C149.2,105.6 153.3,108 157.5,109.6C161.7,111.2 165.8,112 170,112C174.2,112 178.3,111.2 182.5,109.6C186.7,108 190.8,105.6 195,102.6C199.2,99.7 203.3,96.1 207.5,92.2C211.7,88.4 215.8,84.2 220,80C224.2,75.8 228.3,71.6 232.5,67.8C236.7,63.9 240.8,60.3 245,57.4C249.2,54.4 253.3,52 257.5,50.4C261.7,48.8 265.8,48 270,48C274.2,48 278.3,48.8 282.5,50.4C286.7,52 290.8,54.4 295,57.4C299.2,60.3 303.3,63.9 307.5,67.8C311.7,71.6 315.8,75.8 320,80" stroke-width="2.1"/><path class="u" d="M20,80C24.2,77.5 28.3,75 32.5,72.7C36.7,70.3 40.8,68.2 45,66.4C49.2,64.6 53.3,63.2 57.5,62.3C61.7,61.3 65.8,60.8 70,60.8C74.2,60.8 78.3,61.3 82.5,62.3C86.7,63.2 90.8,64.6 95,66.4C99.2,68.2 103.3,70.3 107.5,72.7C111.7,75 115.8,77.5 120,80C124.2,82.5 128.3,85 132.5,87.3C136.7,89.7 140.8,91.8 145,93.6C149.2,95.4 153.3,96.8 157.5,97.7C161.7,98.7 165.8,99.2 170,99.2C174.2,99.2 178.3,98.7 182.5,97.7C186.7,96.8 190.8,95.4 195,93.6C199.2,91.8 203.3,89.7 207.5,87.3C211.7,85 215.8,82.5 220,80C224.2,77.5 228.3,75 232.5,72.7C236.7,70.3 240.8,68.2 245,66.4C249.2,64.6 253.3,63.2 257.5,62.3C261.7,61.3 265.8,60.8 270,60.8C274.2,60.8 278.3,61.3 282.5,62.3C286.7,63.2 290.8,64.6 295,66.4C299.2,68.2 303.3,70.3 307.5,72.7C311.7,75 315.8,77.5 320,80" stroke-width="1.2" stroke-dasharray="5 3"/><path class="u" d="M20,80C24.2,82.5 28.3,85 32.5,87.3C36.7,89.7 40.8,91.8 45,93.6C49.2,95.4 53.3,96.8 57.5,97.7C61.7,98.7 65.8,99.2 70,99.2C74.2,99.2 78.3,98.7 82.5,97.7C86.7,96.8 90.8,95.4 95,93.6C99.2,91.8 103.3,89.7 107.5,87.3C111.7,85 115.8,82.5 120,80C124.2,77.5 128.3,75 132.5,72.7C136.7,70.3 140.8,68.2 145,66.4C149.2,64.6 153.3,63.2 157.5,62.3C161.7,61.3 165.8,60.8 170,60.8C174.2,60.8 178.3,61.3 182.5,62.3C186.7,63.2 190.8,64.6 195,66.4C199.2,68.2 203.3,70.3 207.5,72.7C211.7,75 215.8,77.5 220,80C224.2,82.5 228.3,85 232.5,87.3C236.7,89.7 240.8,91.8 245,93.6C249.2,95.4 253.3,96.8 257.5,97.7C261.7,98.7 265.8,99.2 270,99.2C274.2,99.2 278.3,98.7 282.5,97.7C286.7,96.8 290.8,95.4 295,93.6C299.2,91.8 303.3,89.7 307.5,87.3C311.7,85 315.8,82.5 320,80" stroke-width="1.2" stroke-dasharray="5 3"/><path class="u" d="M20,80C24.2,84.2 28.3,88.4 32.5,92.2C36.7,96.1 40.8,99.7 45,102.6C49.2,105.6 53.3,108 57.5,109.6C61.7,111.2 65.8,112 70,112C74.2,112 78.3,111.2 82.5,109.6C86.7,108 90.8,105.6 95,102.6C99.2,99.7 103.3,96.1 107.5,92.2C111.7,88.4 115.8,84.2 120,80C124.2,75.8 128.3,71.6 132.5,67.8C136.7,63.9 140.8,60.3 145,57.4C149.2,54.4 153.3,52 157.5,50.4C161.7,48.8 165.8,48 170,48C174.2,48 178.3,48.8 182.5,50.4C186.7,52 190.8,54.4 195,57.4C199.2,60.3 203.3,63.9 207.5,67.8C211.7,71.6 215.8,75.8 220,80C224.2,84.2 228.3,88.4 232.5,92.2C236.7,96.1 240.8,99.7 245,102.6C249.2,105.6 253.3,108 257.5,109.6C261.7,111.2 265.8,112 270,112C274.2,112 278.3,111.2 282.5,109.6C286.7,108 290.8,105.6 295,102.6C299.2,99.7 303.3,96.1 307.5,92.2C311.7,88.4 315.8,84.2 320,80" stroke-width="2.1"/><circle cx="20" cy="80" r="4" fill="currentColor" stroke="none"/><circle cx="120" cy="80" r="4" fill="currentColor" stroke="none"/><circle cx="220" cy="80" r="4" fill="currentColor" stroke="none"/><circle cx="320" cy="80" r="4" fill="currentColor" stroke="none"/><circle cx="70" cy="48" r="3.6" fill="#E0B400" stroke="none"/><circle cx="70" cy="112" r="3.6" fill="#E0B400" stroke="none"/><circle cx="170" cy="48" r="3.6" fill="#E0B400" stroke="none"/><circle cx="170" cy="112" r="3.6" fill="#E0B400" stroke="none"/><circle cx="270" cy="48" r="3.6" fill="#E0B400" stroke="none"/><circle cx="270" cy="112" r="3.6" fill="#E0B400" stroke="none"/><path d="M124.8,136L215.2,136" stroke-width="1.4"/><path d="M220,136L214,138.7L214,133.3Z" fill="currentColor" stroke="none"/><path d="M120,136L126,133.3L126,138.7Z" fill="currentColor" stroke="none"/><text x="170" y="152" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">λ/2</text><path d="M120,86L120,140" stroke-width="0.6" stroke-dasharray="2 3"/><path d="M220,86L220,140" stroke-width="0.6" stroke-dasharray="2 3"/><path d="M320,44L320,116" stroke-width="2"/><path d="M320,46L326,52" stroke-width="0.9"/><path d="M320,54L326,60" stroke-width="0.9"/><path d="M320,62L326,68" stroke-width="0.9"/><path d="M320,70L326,76" stroke-width="0.9"/><path d="M320,78L326,84" stroke-width="0.9"/><path d="M320,86L326,92" stroke-width="0.9"/><path d="M320,94L326,100" stroke-width="0.9"/><path d="M320,102L326,108" stroke-width="0.9"/><path d="M320,110L326,116" stroke-width="0.9"/>
</svg>
caption: Black dots never move. Gold: the largest swing, always at the same places.
part: 120, 60 | Node | sin kx = 0. It never moves.
part: 170, 80 | Antinode | Here the swing reaches 2a, up and down.
part: 48, 80 | A loop | All points between two nodes swing together, up at the same time.
```

- **[[Nodes|node]]** never move: x = 0, λ/2, λ, …
- **[[Antinodes|antinode]]** swing the most: x = λ/4, 3λ/4, …

:::formula Distances in a standing wave
node to node = $\dfrac\lambda2$

node to next antinode = $\dfrac\lambda4$
:::

```ng-mnemonic
id: mn-node
title: Node or antinode?
trick: **NO**de = **NO** motion.
meaning: At a **no**de nothing moves. The antinode is its opposite: the largest swing.
prompt: At which places of a standing wave is the displacement always zero?
```

```ng-draw
id: draw-stand
title: Draw a standing wave with three loops
svg: ref: notes#stand
time: 4
```

```ng-explain
id: node-check
prompt: The nodes of a standing wave are 30 cm apart and it swings 50 times a second. How fast do the two running waves in it go?
lines: 2
answer: λ = 2 × 30 = 60 cm. v = νλ = 50 × 0.60 = 30 m/s.
```

**In one breath:** Half a wavelength from node to node.

## Running or standing?

```ng-fill
id: compare-fill
title: Two kinds of motion
cols: Look at | Running | Standing
row: energy | [[carried on]] | [[stays in the loops]]
row: amplitude | [[same everywhere]] | [[0 to 2a, by place]]
row: phase | [[changes from point to point]] | [[same within a loop]]
row: neighbouring loops | not there | [[opposite, π apart]]
row: equation | [[kx − ωt together]] | [[kx and ωt apart]]
```

```ng-explain
id: standing-check
prompt: y = 0.06 sin (2πx/3) cos (120πt), in SI units. Running or standing? Find the wavelength, the frequency and the speed of the waves in it.
lines: 3
answer: Standing: x and t stand in separate factors. k = 2π/3, so λ = 3 m. ω = 120π, so ν = 60 Hz. v = νλ = 180 m/s.
```

**In one breath:** Together it runs, apart it stands.

## What fits on a string

<figure class="fig" id="harm">
<svg viewBox="0 0 340 226" role="img" aria-label="The first four harmonics of a string fixed at both ends, with one to four loops" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,12L60,44" stroke-width="2"/><path d="M250,12L250,44" stroke-width="2"/><path class="u" d="M60,28C67.9,26 75.8,24.1 83.8,22.3C91.7,20.4 99.6,18.8 107.5,17.4C115.4,16 123.3,14.9 131.2,14.1C139.2,13.4 147.1,13 155,13C162.9,13 170.8,13.4 178.8,14.1C186.7,14.9 194.6,16 202.5,17.4C210.4,18.8 218.3,20.4 226.2,22.3C234.2,24.1 242.1,26 250,28" stroke-width="2"/><path class="u" d="M60,28C67.9,30 75.8,31.9 83.8,33.7C91.7,35.6 99.6,37.2 107.5,38.6C115.4,40 123.3,41.1 131.2,41.9C139.2,42.6 147.1,43 155,43C162.9,43 170.8,42.6 178.8,41.9C186.7,41.1 194.6,40 202.5,38.6C210.4,37.2 218.3,35.6 226.2,33.7C234.2,31.9 242.1,30 250,28" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="155" cy="13" r="3.4" fill="#E0B400" stroke="none"/><circle cx="60" cy="28" r="2.8" fill="currentColor" stroke="none"/><circle cx="250" cy="28" r="2.8" fill="currentColor" stroke="none"/><text x="50" y="32" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">n = 1</text><text x="262" y="32" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">λ = 2L</text><path d="M60,62L60,94" stroke-width="2"/><path d="M250,62L250,94" stroke-width="2"/><path class="u" d="M60,78C64,76 67.9,74.1 71.9,72.3C75.8,70.4 79.8,68.8 83.8,67.4C87.7,66 91.7,64.9 95.6,64.1C99.6,63.4 103.5,63 107.5,63C111.5,63 115.4,63.4 119.4,64.1C123.3,64.9 127.3,66 131.2,67.4C135.2,68.8 139.2,70.4 143.1,72.3C147.1,74.1 151,76 155,78C159,80 162.9,81.9 166.9,83.7C170.8,85.6 174.8,87.2 178.8,88.6C182.7,90 186.7,91.1 190.6,91.9C194.6,92.6 198.5,93 202.5,93C206.5,93 210.4,92.6 214.4,91.9C218.3,91.1 222.3,90 226.2,88.6C230.2,87.2 234.2,85.6 238.1,83.7C242.1,81.9 246,80 250,78" stroke-width="2"/><path class="u" d="M60,78C64,80 67.9,81.9 71.9,83.7C75.8,85.6 79.8,87.2 83.8,88.6C87.7,90 91.7,91.1 95.6,91.9C99.6,92.6 103.5,93 107.5,93C111.5,93 115.4,92.6 119.4,91.9C123.3,91.1 127.3,90 131.2,88.6C135.2,87.2 139.2,85.6 143.1,83.7C147.1,81.9 151,80 155,78C159,76 162.9,74.1 166.9,72.3C170.8,70.4 174.8,68.8 178.8,67.4C182.7,66 186.7,64.9 190.6,64.1C194.6,63.4 198.5,63 202.5,63C206.5,63 210.4,63.4 214.4,64.1C218.3,64.9 222.3,66 226.2,67.4C230.2,68.8 234.2,70.4 238.1,72.3C242.1,74.1 246,76 250,78" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="107.5" cy="63" r="3.4" fill="#E0B400" stroke="none"/><circle cx="202.5" cy="93" r="3.4" fill="#E0B400" stroke="none"/><circle cx="60" cy="78" r="2.8" fill="currentColor" stroke="none"/><circle cx="155" cy="78" r="2.8" fill="currentColor" stroke="none"/><circle cx="250" cy="78" r="2.8" fill="currentColor" stroke="none"/><text x="50" y="82" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">n = 2</text><text x="262" y="82" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">λ = L</text><path d="M60,112L60,144" stroke-width="2"/><path d="M250,112L250,144" stroke-width="2"/><path class="u" d="M60,128C63.5,125.4 67,122.8 70.6,120.5C74.1,118.2 77.6,116.3 81.1,115C84.6,113.7 88.1,113 91.7,113C95.2,113 98.7,113.7 102.2,115C105.7,116.3 109.3,118.2 112.8,120.5C116.3,122.8 119.8,125.4 123.3,128C126.9,130.6 130.4,133.2 133.9,135.5C137.4,137.8 140.9,139.7 144.4,141C148,142.3 151.5,143 155,143C158.5,143 162,142.3 165.6,141C169.1,139.7 172.6,137.8 176.1,135.5C179.6,133.2 183.1,130.6 186.7,128C190.2,125.4 193.7,122.8 197.2,120.5C200.7,118.2 204.3,116.3 207.8,115C211.3,113.7 214.8,113 218.3,113C221.9,113 225.4,113.7 228.9,115C232.4,116.3 235.9,118.2 239.4,120.5C243,122.8 246.5,125.4 250,128" stroke-width="2"/><path class="u" d="M60,128C63.5,130.6 67,133.2 70.6,135.5C74.1,137.8 77.6,139.7 81.1,141C84.6,142.3 88.1,143 91.7,143C95.2,143 98.7,142.3 102.2,141C105.7,139.7 109.3,137.8 112.8,135.5C116.3,133.2 119.8,130.6 123.3,128C126.9,125.4 130.4,122.8 133.9,120.5C137.4,118.2 140.9,116.3 144.4,115C148,113.7 151.5,113 155,113C158.5,113 162,113.7 165.6,115C169.1,116.3 172.6,118.2 176.1,120.5C179.6,122.8 183.1,125.4 186.7,128C190.2,130.6 193.7,133.2 197.2,135.5C200.7,137.8 204.3,139.7 207.8,141C211.3,142.3 214.8,143 218.3,143C221.9,143 225.4,142.3 228.9,141C232.4,139.7 235.9,137.8 239.4,135.5C243,133.2 246.5,130.6 250,128" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="91.7" cy="113" r="3.4" fill="#E0B400" stroke="none"/><circle cx="155" cy="143" r="3.4" fill="#E0B400" stroke="none"/><circle cx="218.3" cy="113" r="3.4" fill="#E0B400" stroke="none"/><circle cx="60" cy="128" r="2.8" fill="currentColor" stroke="none"/><circle cx="123.3" cy="128" r="2.8" fill="currentColor" stroke="none"/><circle cx="186.7" cy="128" r="2.8" fill="currentColor" stroke="none"/><circle cx="250" cy="128" r="2.8" fill="currentColor" stroke="none"/><text x="50" y="132" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">n = 3</text><text x="262" y="132" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">λ = 2L/3</text><path d="M60,162L60,194" stroke-width="2"/><path d="M250,162L250,194" stroke-width="2"/><path class="u" d="M60,178C62.6,175.4 65.3,172.8 67.9,170.5C70.6,168.2 73.2,166.3 75.8,165C78.5,163.7 81.1,163 83.8,163C86.4,163 89,163.7 91.7,165C94.3,166.3 96.9,168.2 99.6,170.5C102.2,172.8 104.9,175.4 107.5,178C110.1,180.6 112.8,183.2 115.4,185.5C118.1,187.8 120.7,189.7 123.3,191C126,192.3 128.6,193 131.2,193C133.9,193 136.5,192.3 139.2,191C141.8,189.7 144.4,187.8 147.1,185.5C149.7,183.2 152.4,180.6 155,178C157.6,175.4 160.3,172.8 162.9,170.5C165.6,168.2 168.2,166.3 170.8,165C173.5,163.7 176.1,163 178.8,163C181.4,163 184,163.7 186.7,165C189.3,166.3 191.9,168.2 194.6,170.5C197.2,172.8 199.9,175.4 202.5,178C205.1,180.6 207.8,183.2 210.4,185.5C213.1,187.8 215.7,189.7 218.3,191C221,192.3 223.6,193 226.2,193C228.9,193 231.5,192.3 234.2,191C236.8,189.7 239.4,187.8 242.1,185.5C244.7,183.2 247.4,180.6 250,178" stroke-width="2"/><path class="u" d="M60,178C62.6,180.6 65.3,183.2 67.9,185.5C70.6,187.8 73.2,189.7 75.8,191C78.5,192.3 81.1,193 83.8,193C86.4,193 89,192.3 91.7,191C94.3,189.7 96.9,187.8 99.6,185.5C102.2,183.2 104.9,180.6 107.5,178C110.1,175.4 112.8,172.8 115.4,170.5C118.1,168.2 120.7,166.3 123.3,165C126,163.7 128.6,163 131.2,163C133.9,163 136.5,163.7 139.2,165C141.8,166.3 144.4,168.2 147.1,170.5C149.7,172.8 152.4,175.4 155,178C157.6,180.6 160.3,183.2 162.9,185.5C165.6,187.8 168.2,189.7 170.8,191C173.5,192.3 176.1,193 178.8,193C181.4,193 184,192.3 186.7,191C189.3,189.7 191.9,187.8 194.6,185.5C197.2,183.2 199.9,180.6 202.5,178C205.1,175.4 207.8,172.8 210.4,170.5C213.1,168.2 215.7,166.3 218.3,165C221,163.7 223.6,163 226.2,163C228.9,163 231.5,163.7 234.2,165C236.8,166.3 239.4,168.2 242.1,170.5C244.7,172.8 247.4,175.4 250,178" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="83.8" cy="163" r="3.4" fill="#E0B400" stroke="none"/><circle cx="131.2" cy="193" r="3.4" fill="#E0B400" stroke="none"/><circle cx="178.8" cy="163" r="3.4" fill="#E0B400" stroke="none"/><circle cx="226.2" cy="193" r="3.4" fill="#E0B400" stroke="none"/><circle cx="60" cy="178" r="2.8" fill="currentColor" stroke="none"/><circle cx="107.5" cy="178" r="2.8" fill="currentColor" stroke="none"/><circle cx="155" cy="178" r="2.8" fill="currentColor" stroke="none"/><circle cx="202.5" cy="178" r="2.8" fill="currentColor" stroke="none"/><circle cx="250" cy="178" r="2.8" fill="currentColor" stroke="none"/><text x="50" y="182" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">n = 4</text><text x="262" y="182" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">λ = L/2</text><path d="M64.8,206L245.2,206" stroke-width="1.3"/><path d="M250,206L244,208.7L244,203.3Z" fill="currentColor" stroke="none"/><path d="M60,206L66,203.3L66,208.7Z" fill="currentColor" stroke="none"/><text x="155" y="221" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">L</text>
</svg>
<figcaption>Only whole loops fit between two fixed ends.</figcaption>
</figure>

A string held at both ends must have a **node at each end**. So only whole loops fit: L = nλ/2. With ν = v/λ:

:::formula String fixed at both ends
$$\nu_n=\frac{nv}{2L},\quad n=1,2,3,\dots$$

$$\nu_1=\frac1{2L}\sqrt{\frac T\mu}$$
:::

A free wave may have any frequency, a string only **these**: its **[[normal modes|normal-mode]]**. The lowest is the **[[fundamental|fundamental-frequency]]** or first **[[harmonic]]**; n = 2 is the second harmonic, and so on.

A plucked string makes many of them at once. The mixture tells a sitar from a violin on the same note.

```ng-draw
id: draw-harm
title: Draw the first four harmonics
svg: ref: notes#harm
time: 5
```

```ng-video
id: video-string
title: Standing waves on strings | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=zvDIYCfTyx0
channel: Khan Academy India - English
note: Then find λ for five loops on a string of length L without looking at the page.
```

```ng-numerical
id: harm-num
title: A string of a guitar
question: A string {{L}} cm long carries waves at {{v}} m/s. Find the frequency of its harmonic number {{n}}.
var: L | 50 | 80 | 5
var: v | 200 | 400 | 20
var: n | 1 | 4 | 1
answer: n*v*100/(2*L)
unit: Hz
dp: 0
tol: 1.5
step: $\nu_1=\dfrac v{2L}=\dfrac{ {{v}} }{2\times{{L/100}} }={{v*100/(2*L):0}}$ Hz
step: $\nu_{ {{n}} }={{n}}\,\nu_1=$ **{{n*v*100/(2*L):0}} Hz**
```

**In one breath:** Whole loops only: ν = nv/2L.

## Tuning a string

ν₁ = (1/2L)√(T/μ) is the whole art of a string instrument:

```ng-fill
id: tune-fill
title: What does the note do?
cols: You … | ν₁ becomes
row: press the string at half its length | [[twice as high]]
row: pull with four times the tension | [[twice as high]]
row: take a string four times as heavy per metre | [[half as high]]
row: turn the peg a little tighter | [[a little higher]]
```

A touch in the middle of a sounding string stops every mode that needs to swing there. Only modes with a **node** in the middle (n = 2, 4, …) go on.

**In one breath:** Short, tight and light sounds high.

## A pipe with one end shut

<figure class="fig" id="closed">
<svg viewBox="0 0 340 164" role="img" aria-label="A pipe closed at the left: one, three and five quarter waves fit" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,10L250,10" stroke-width="1.7"/><path d="M60,38L250,38" stroke-width="1.7"/><path d="M60,10L60,38" stroke-width="3.4"/><path class="u" d="M60,24C70.6,23 81.1,22.1 91.7,21.2C102.2,20.2 112.8,19.3 123.3,18.5C133.9,17.7 144.4,16.9 155,16.2C165.6,15.5 176.1,15 186.7,14.5C197.2,14 207.8,13.6 218.3,13.4C228.9,13.1 239.4,13 250,13" stroke-width="1.9"/><path class="u" d="M60,24C70.6,25 81.1,25.9 91.7,26.8C102.2,27.8 112.8,28.7 123.3,29.5C133.9,30.3 144.4,31.1 155,31.8C165.6,32.5 176.1,33 186.7,33.5C197.2,34 207.8,34.4 218.3,34.6C228.9,34.9 239.4,35 250,35" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="60" cy="24" r="2.8" fill="currentColor" stroke="none"/><circle cx="250" cy="13" r="3.4" fill="#E0B400" stroke="none"/><text x="50" y="28" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">ν₁</text><text x="262" y="28" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">L = λ/4</text><path d="M60,54L250,54" stroke-width="1.7"/><path d="M60,82L250,82" stroke-width="1.7"/><path d="M60,54L60,82" stroke-width="3.4"/><path class="u" d="M60,68C65.3,66.6 70.6,65.1 75.8,63.8C81.1,62.5 86.4,61.2 91.7,60.2C96.9,59.2 102.2,58.4 107.5,57.8C112.8,57.3 118.1,57 123.3,57C128.6,57 133.9,57.3 139.2,57.8C144.4,58.4 149.7,59.2 155,60.2C160.3,61.2 165.6,62.5 170.8,63.8C176.1,65.1 181.4,66.6 186.7,68C191.9,69.4 197.2,70.9 202.5,72.2C207.8,73.5 213.1,74.8 218.3,75.8C223.6,76.8 228.9,77.6 234.2,78.2C239.4,78.7 244.7,79 250,79" stroke-width="1.9"/><path class="u" d="M60,68C65.3,69.4 70.6,70.9 75.8,72.2C81.1,73.5 86.4,74.8 91.7,75.8C96.9,76.8 102.2,77.6 107.5,78.2C112.8,78.7 118.1,79 123.3,79C128.6,79 133.9,78.7 139.2,78.2C144.4,77.6 149.7,76.8 155,75.8C160.3,74.8 165.6,73.5 170.8,72.2C176.1,70.9 181.4,69.4 186.7,68C191.9,66.6 197.2,65.1 202.5,63.8C207.8,62.5 213.1,61.2 218.3,60.2C223.6,59.2 228.9,58.4 234.2,57.8C239.4,57.3 244.7,57 250,57" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="60" cy="68" r="2.8" fill="currentColor" stroke="none"/><circle cx="186.7" cy="68" r="2.8" fill="currentColor" stroke="none"/><circle cx="123.3" cy="57" r="3.4" fill="#E0B400" stroke="none"/><circle cx="250" cy="79" r="3.4" fill="#E0B400" stroke="none"/><text x="50" y="72" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">3ν₁</text><text x="262" y="72" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">L = 3λ/4</text><path d="M60,98L250,98" stroke-width="1.7"/><path d="M60,126L250,126" stroke-width="1.7"/><path d="M60,98L60,126" stroke-width="3.4"/><path class="u" d="M60,112C63.2,110.6 66.3,109.1 69.5,107.8C72.7,106.5 75.8,105.2 79,104.2C82.2,103.2 85.3,102.4 88.5,101.8C91.7,101.3 94.8,101 98,101C101.2,101 104.3,101.3 107.5,101.8C110.7,102.4 113.8,103.2 117,104.2C120.2,105.2 123.3,106.5 126.5,107.8C129.7,109.1 132.8,110.6 136,112C139.2,113.4 142.3,114.9 145.5,116.2C148.7,117.5 151.8,118.8 155,119.8C158.2,120.8 161.3,121.6 164.5,122.2C167.7,122.7 170.8,123 174,123C177.2,123 180.3,122.7 183.5,122.2C186.7,121.6 189.8,120.8 193,119.8C196.2,118.8 199.3,117.5 202.5,116.2C205.7,114.9 208.8,113.4 212,112C215.2,110.6 218.3,109.1 221.5,107.8C224.7,106.5 227.8,105.2 231,104.2C234.2,103.2 237.3,102.4 240.5,101.8C243.7,101.3 246.8,101 250,101" stroke-width="1.9"/><path class="u" d="M60,112C63.2,113.4 66.3,114.9 69.5,116.2C72.7,117.5 75.8,118.8 79,119.8C82.2,120.8 85.3,121.6 88.5,122.2C91.7,122.7 94.8,123 98,123C101.2,123 104.3,122.7 107.5,122.2C110.7,121.6 113.8,120.8 117,119.8C120.2,118.8 123.3,117.5 126.5,116.2C129.7,114.9 132.8,113.4 136,112C139.2,110.6 142.3,109.1 145.5,107.8C148.7,106.5 151.8,105.2 155,104.2C158.2,103.2 161.3,102.4 164.5,101.8C167.7,101.3 170.8,101 174,101C177.2,101 180.3,101.3 183.5,101.8C186.7,102.4 189.8,103.2 193,104.2C196.2,105.2 199.3,106.5 202.5,107.8C205.7,109.1 208.8,110.6 212,112C215.2,113.4 218.3,114.9 221.5,116.2C224.7,117.5 227.8,118.8 231,119.8C234.2,120.8 237.3,121.6 240.5,122.2C243.7,122.7 246.8,123 250,123" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="60" cy="112" r="2.8" fill="currentColor" stroke="none"/><circle cx="136" cy="112" r="2.8" fill="currentColor" stroke="none"/><circle cx="212" cy="112" r="2.8" fill="currentColor" stroke="none"/><circle cx="98" cy="101" r="3.4" fill="#E0B400" stroke="none"/><circle cx="174" cy="123" r="3.4" fill="#E0B400" stroke="none"/><circle cx="250" cy="101" r="3.4" fill="#E0B400" stroke="none"/><text x="50" y="116" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">5ν₁</text><text x="262" y="116" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">L = 5λ/4</text><path d="M64.8,144L245.2,144" stroke-width="1.3"/><path d="M250,144L244,146.7L244,141.3Z" fill="currentColor" stroke="none"/><path d="M60,144L66,141.3L66,146.7Z" fill="currentColor" stroke="none"/><text x="155" y="159" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">L</text>
</svg>
<figcaption>The curves show how far the air swings. Closed end: node. Open end: antinode.</figcaption>
</figure>

Air in a pipe stands in waves too. At the **shut end** the air cannot move: a **node**. At the **open end** it moves freely: an **antinode**. From a node to an antinode is λ/4, then 3λ/4, 5λ/4 …

:::formula Pipe closed at one end
$$\nu_1=\frac v{4L}$$

$$\nu=\nu_1,\ 3\nu_1,\ 5\nu_1,\dots$$

only odd harmonics
:::

:::tip For the pressure it is the other way round
At the shut end the pressure changes most; at the open end it stays that of the outer air.
:::

```ng-video
id: video-closed
title: Standing waves in closed tubes | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=HXmWxa1s-xQ
channel: Khan Academy India - English
note: Pause before each new mode and draw it yourself: node at the shut end, antinode at the open one.
```

```ng-numerical
id: ear-num
title: Your ear canal
question: The canal of the ear is a tube about {{L}} cm long, open outside and shut by the eardrum. At which frequency does it sound along most strongly? (v = 340 m/s)
var: L | 2.2 | 3.0 | 0.1
answer: 34000/(4*L)
unit: Hz
dp: 0
tol: 2
step: $\nu_1=\dfrac v{4L}=\dfrac{340}{4\times{{L/100:3}} }$
step: **{{34000/(4*L):0}} Hz**. Near this note our hearing is sharpest.
```

**In one breath:** Shut: node. Open: antinode. Odd harmonics only.

## A pipe with both ends open

<figure class="fig" id="open">
<svg viewBox="0 0 340 164" role="img" aria-label="A pipe open at both ends: one, two and three half waves fit, with an antinode at each end" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,10L250,10" stroke-width="1.7"/><path d="M60,38L250,38" stroke-width="1.7"/><path class="u" d="M60,13C67.9,13 75.8,13.3 83.8,13.8C91.7,14.4 99.6,15.2 107.5,16.2C115.4,17.2 123.3,18.5 131.2,19.8C139.2,21.1 147.1,22.6 155,24C162.9,25.4 170.8,26.9 178.8,28.2C186.7,29.5 194.6,30.8 202.5,31.8C210.4,32.8 218.3,33.6 226.2,34.2C234.2,34.7 242.1,35 250,35" stroke-width="1.9"/><path class="u" d="M60,35C67.9,35 75.8,34.7 83.8,34.2C91.7,33.6 99.6,32.8 107.5,31.8C115.4,30.8 123.3,29.5 131.2,28.2C139.2,26.9 147.1,25.4 155,24C162.9,22.6 170.8,21.1 178.8,19.8C186.7,18.5 194.6,17.2 202.5,16.2C210.4,15.2 218.3,14.4 226.2,13.8C234.2,13.3 242.1,13 250,13" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="155" cy="24" r="2.8" fill="currentColor" stroke="none"/><circle cx="60" cy="13" r="3.4" fill="#E0B400" stroke="none"/><circle cx="250" cy="35" r="3.4" fill="#E0B400" stroke="none"/><text x="50" y="28" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">ν₁</text><text x="262" y="28" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">L = λ/2</text><path d="M60,54L250,54" stroke-width="1.7"/><path d="M60,82L250,82" stroke-width="1.7"/><path class="u" d="M60,57C64,57 67.9,57.3 71.9,57.8C75.8,58.4 79.8,59.2 83.8,60.2C87.7,61.2 91.7,62.5 95.6,63.8C99.6,65.1 103.5,66.6 107.5,68C111.5,69.4 115.4,70.9 119.4,72.2C123.3,73.5 127.3,74.8 131.2,75.8C135.2,76.8 139.2,77.6 143.1,78.2C147.1,78.7 151,79 155,79C159,79 162.9,78.7 166.9,78.2C170.8,77.6 174.8,76.8 178.8,75.8C182.7,74.8 186.7,73.5 190.6,72.2C194.6,70.9 198.5,69.4 202.5,68C206.5,66.6 210.4,65.1 214.4,63.8C218.3,62.5 222.3,61.2 226.2,60.2C230.2,59.2 234.2,58.4 238.1,57.8C242.1,57.3 246,57 250,57" stroke-width="1.9"/><path class="u" d="M60,79C64,79 67.9,78.7 71.9,78.2C75.8,77.6 79.8,76.8 83.8,75.8C87.7,74.8 91.7,73.5 95.6,72.2C99.6,70.9 103.5,69.4 107.5,68C111.5,66.6 115.4,65.1 119.4,63.8C123.3,62.5 127.3,61.2 131.2,60.2C135.2,59.2 139.2,58.4 143.1,57.8C147.1,57.3 151,57 155,57C159,57 162.9,57.3 166.9,57.8C170.8,58.4 174.8,59.2 178.8,60.2C182.7,61.2 186.7,62.5 190.6,63.8C194.6,65.1 198.5,66.6 202.5,68C206.5,69.4 210.4,70.9 214.4,72.2C218.3,73.5 222.3,74.8 226.2,75.8C230.2,76.8 234.2,77.6 238.1,78.2C242.1,78.7 246,79 250,79" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="107.5" cy="68" r="2.8" fill="currentColor" stroke="none"/><circle cx="202.5" cy="68" r="2.8" fill="currentColor" stroke="none"/><circle cx="60" cy="57" r="3.4" fill="#E0B400" stroke="none"/><circle cx="155" cy="79" r="3.4" fill="#E0B400" stroke="none"/><circle cx="250" cy="57" r="3.4" fill="#E0B400" stroke="none"/><text x="50" y="72" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">2ν₁</text><text x="262" y="72" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">L = λ</text><path d="M60,98L250,98" stroke-width="1.7"/><path d="M60,126L250,126" stroke-width="1.7"/><path class="u" d="M60,101C62.6,101 65.3,101.3 67.9,101.8C70.6,102.4 73.2,103.2 75.8,104.2C78.5,105.2 81.1,106.5 83.8,107.8C86.4,109.1 89,110.6 91.7,112C94.3,113.4 96.9,114.9 99.6,116.2C102.2,117.5 104.9,118.8 107.5,119.8C110.1,120.8 112.8,121.6 115.4,122.2C118.1,122.7 120.7,123 123.3,123C126,123 128.6,122.7 131.2,122.2C133.9,121.6 136.5,120.8 139.2,119.8C141.8,118.8 144.4,117.5 147.1,116.2C149.7,114.9 152.4,113.4 155,112C157.6,110.6 160.3,109.1 162.9,107.8C165.6,106.5 168.2,105.2 170.8,104.2C173.5,103.2 176.1,102.4 178.8,101.8C181.4,101.3 184,101 186.7,101C189.3,101 191.9,101.3 194.6,101.8C197.2,102.4 199.9,103.2 202.5,104.2C205.1,105.2 207.8,106.5 210.4,107.8C213.1,109.1 215.7,110.6 218.3,112C221,113.4 223.6,114.9 226.2,116.2C228.9,117.5 231.5,118.8 234.2,119.8C236.8,120.8 239.4,121.6 242.1,122.2C244.7,122.7 247.4,123 250,123" stroke-width="1.9"/><path class="u" d="M60,123C62.6,123 65.3,122.7 67.9,122.2C70.6,121.6 73.2,120.8 75.8,119.8C78.5,118.8 81.1,117.5 83.8,116.2C86.4,114.9 89,113.4 91.7,112C94.3,110.6 96.9,109.1 99.6,107.8C102.2,106.5 104.9,105.2 107.5,104.2C110.1,103.2 112.8,102.4 115.4,101.8C118.1,101.3 120.7,101 123.3,101C126,101 128.6,101.3 131.2,101.8C133.9,102.4 136.5,103.2 139.2,104.2C141.8,105.2 144.4,106.5 147.1,107.8C149.7,109.1 152.4,110.6 155,112C157.6,113.4 160.3,114.9 162.9,116.2C165.6,117.5 168.2,118.8 170.8,119.8C173.5,120.8 176.1,121.6 178.8,122.2C181.4,122.7 184,123 186.7,123C189.3,123 191.9,122.7 194.6,122.2C197.2,121.6 199.9,120.8 202.5,119.8C205.1,118.8 207.8,117.5 210.4,116.2C213.1,114.9 215.7,113.4 218.3,112C221,110.6 223.6,109.1 226.2,107.8C228.9,106.5 231.5,105.2 234.2,104.2C236.8,103.2 239.4,102.4 242.1,101.8C244.7,101.3 247.4,101 250,101" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="91.7" cy="112" r="2.8" fill="currentColor" stroke="none"/><circle cx="155" cy="112" r="2.8" fill="currentColor" stroke="none"/><circle cx="218.3" cy="112" r="2.8" fill="currentColor" stroke="none"/><circle cx="60" cy="101" r="3.4" fill="#E0B400" stroke="none"/><circle cx="123.3" cy="123" r="3.4" fill="#E0B400" stroke="none"/><circle cx="186.7" cy="101" r="3.4" fill="#E0B400" stroke="none"/><circle cx="250" cy="123" r="3.4" fill="#E0B400" stroke="none"/><text x="50" y="116" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">3ν₁</text><text x="262" y="116" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">L = 3λ/2</text><path d="M64.8,144L245.2,144" stroke-width="1.3"/><path d="M250,144L244,146.7L244,141.3Z" fill="currentColor" stroke="none"/><path d="M60,144L66,141.3L66,146.7Z" fill="currentColor" stroke="none"/><text x="155" y="159" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">L</text>
</svg>
<figcaption>Both ends swing freely. Every whole number of half waves fits.</figcaption>
</figure>

Antinodes at both ends: half waves fit, just as on a string.

:::formula Pipe open at both ends
$$\nu_n=\frac{nv}{2L},\quad n=1,2,3,\dots$$

all harmonics
:::

Puzzle 5: shut one end and v/2L becomes v/4L, **half the frequency**: one octave **lower**, and every second harmonic is gone.

```ng-draw
id: draw-pipes
title: Draw the first three modes of the closed pipe
svg: ref: notes#closed
time: 4
```

```ng-explain
id: pipes-check
prompt: A pipe is 30 cm long (v = 330 m/s). Does it answer to a source of 1100 Hz when both ends are open? And with one end shut?
lines: 3
answer: Open: ν₁ = 330/0.60 = 550 Hz, and 1100 Hz is the second harmonic: yes. Shut: ν₁ = 275 Hz; 1100 Hz would be the fourth, but only odd ones exist: no.
```

**In one breath:** Open pipe like a string: every harmonic.

## Finding v with a tube of water

<figure class="fig" id="tube">
<svg viewBox="0 0 340 212" role="img" aria-label="A tuning fork over a glass tube with water: the tube is loud when the air column is a quarter wave long and again at three quarters" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,40L60,190" stroke-width="1.7"/><path d="M94,40L94,190" stroke-width="1.7"/><rect class="uf" x="60" y="78" width="34" height="112" fill-opacity="0.25" stroke="none"/><path d="M60,78L94,78" stroke-width="1.6"/><path class="u" d="M91,40C91,43.2 90.6,46.3 89.9,49.5C89.2,52.7 88.2,55.8 86.9,59C85.6,62.2 84.1,65.3 82.4,68.5C80.7,71.7 78.8,74.8 77,78" stroke-width="1.8"/><path class="u" d="M63,40C63,43.2 63.4,46.3 64.1,49.5C64.8,52.7 65.8,55.8 67.1,59C68.4,62.2 69.9,65.3 71.6,68.5C73.3,71.7 75.2,74.8 77,78" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="77" cy="78" r="3" fill="currentColor" stroke="none"/><circle cx="91" cy="40" r="3.4" fill="#E0B400" stroke="none"/><path d="M108,44.8L108,73.2" stroke-width="1.3"/><path d="M108,78L105.3,72L110.7,72Z" fill="currentColor" stroke="none"/><path d="M108,40L110.7,46L105.3,46Z" fill="currentColor" stroke="none"/><text x="116" y="63" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">l₁</text><path d="M62,24L82,24" stroke-width="1.8"/><path d="M62,32L82,32" stroke-width="1.8"/><path d="M62,24Q54,24 54,28Q54,32 62,32" stroke-width="1.8"/><path d="M54,28L36,28" stroke-width="1.8"/><path d="M210,40L210,190" stroke-width="1.7"/><path d="M244,40L244,190" stroke-width="1.7"/><rect class="uf" x="210" y="154" width="34" height="36" fill-opacity="0.25" stroke="none"/><path d="M210,154L244,154" stroke-width="1.6"/><path class="u" d="M213,40C213,43.2 213.4,46.3 214.1,49.5C214.8,52.7 215.8,55.8 217.1,59C218.4,62.2 219.9,65.3 221.6,68.5C223.3,71.7 225.2,74.8 227,78C228.8,81.2 230.7,84.3 232.4,87.5C234.1,90.7 235.6,93.8 236.9,97C238.2,100.2 239.2,103.3 239.9,106.5C240.6,109.7 241,112.8 241,116C241,119.2 240.6,122.3 239.9,125.5C239.2,128.7 238.2,131.8 236.9,135C235.6,138.2 234.1,141.3 232.4,144.5C230.7,147.7 228.8,150.8 227,154" stroke-width="1.8"/><path class="u" d="M241,40C241,43.2 240.6,46.3 239.9,49.5C239.2,52.7 238.2,55.8 236.9,59C235.6,62.2 234.1,65.3 232.4,68.5C230.7,71.7 228.8,74.8 227,78C225.2,81.2 223.3,84.3 221.6,87.5C219.9,90.7 218.4,93.8 217.1,97C215.8,100.2 214.8,103.3 214.1,106.5C213.4,109.7 213,112.8 213,116C213,119.2 213.4,122.3 214.1,125.5C214.8,128.7 215.8,131.8 217.1,135C218.4,138.2 219.9,141.3 221.6,144.5C223.3,147.7 225.2,150.8 227,154" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="227" cy="154" r="3" fill="currentColor" stroke="none"/><circle cx="213" cy="40" r="3.4" fill="#E0B400" stroke="none"/><path d="M258,44.8L258,149.2" stroke-width="1.3"/><path d="M258,154L255.3,148L260.7,148Z" fill="currentColor" stroke="none"/><path d="M258,40L260.7,46L255.3,46Z" fill="currentColor" stroke="none"/><text x="266" y="101" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">l₂</text><path d="M212,24L232,24" stroke-width="1.8"/><path d="M212,32L232,32" stroke-width="1.8"/><path d="M212,24Q204,24 204,28Q204,32 212,32" stroke-width="1.8"/><path d="M204,28L186,28" stroke-width="1.8"/><circle cx="227" cy="78" r="3" fill="currentColor" stroke="none"/><text x="77" y="206" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">first loud place</text><text x="227" y="206" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">second loud place</text>
</svg>
<figcaption>Lower the water. From one loud place to the next is exactly λ/2.</figcaption>
</figure>

A fork of known ν sounds over a tube. Lower the water. When the air column has a frequency equal to that of the fork, it is suddenly loud: **[[resonance]]**. The first time L ≈ λ/4, the second time 3λ/4. The difference is **λ/2**:

:::formula Resonance tube
$$v=2\nu\,(l_2-l_1)$$
:::

The antinode really lies a little **outside** the open end. In the difference this small error drops out.

```ng-numerical
id: tube-num
title: Two loud places
question: A fork of {{f}} Hz makes the tube loud at {{a}} cm and next at {{b}} cm. What is the speed of sound?
var: f | 330 | 350 | 5
var: a | 24 | 25 | 0.2
var: b | 74 | 75 | 0.2
answer: 2*f*(b-a)/100
unit: m/s
dp: 0
tol: 0.8
step: $\dfrac\lambda2={{b}}-{{a}}={{b-a:1}}$ cm
step: $v=\nu\lambda={{f}}\times{{2*(b-a)/100:3}}=$ **{{2*f*(b-a)/100:0}} m/s**
```

**In one breath:** Loud to loud is half a wavelength.

## A rod held in the middle

<figure class="fig" id="rod">
<svg viewBox="0 0 340 152" role="img" aria-label="A metal rod clamped in the middle: node at the clamp, antinodes at both free ends, half a wavelength fits" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect class="uf" x="40" y="44" width="250" height="16" rx="2" fill-opacity="0.2" stroke="none"/><rect x="40" y="44" width="250" height="16" rx="2" stroke-width="1.5"/><path d="M157,30L173,30L165,43Z" stroke-width="1.4"/><path d="M157,74L173,74L165,61Z" stroke-width="1.4"/><circle cx="165" cy="52" r="3.2" fill="currentColor" stroke="none"/><path d="M34,52L16.8,52" stroke-width="1.6" stroke="#E0B400"/><path d="M12,52L18,49.3L18,54.7Z" fill="#E0B400" stroke="none"/><path d="M296,52L313.2,52" stroke-width="1.6" stroke="#E0B400"/><path d="M318,52L312,54.7L312,49.3Z" fill="#E0B400" stroke="none"/><path class="u" d="M40,90C50.4,90 60.8,90.4 71.2,91.1C81.7,91.8 92.1,92.8 102.5,94.1C112.9,95.4 123.3,96.9 133.8,98.6C144.2,100.3 154.6,102.2 165,104C175.4,105.8 185.8,107.7 196.2,109.4C206.7,111.1 217.1,112.6 227.5,113.9C237.9,115.2 248.3,116.2 258.8,116.9C269.2,117.6 279.6,118 290,118" stroke-width="1.8"/><path d="M40,104L290,104" stroke-width="0.7"/><circle cx="165" cy="104" r="3" fill="currentColor" stroke="none"/><circle cx="40" cy="90" r="3.4" fill="#E0B400" stroke="none"/><circle cx="290" cy="118" r="3.4" fill="#E0B400" stroke="none"/><text x="165" y="20" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">clamp: node</text><path d="M44.8,132L285.2,132" stroke-width="1.3"/><path d="M290,132L284,134.7L284,129.3Z" fill="currentColor" stroke="none"/><path d="M40,132L46,129.3L46,134.7Z" fill="currentColor" stroke="none"/><text x="165" y="147" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">L = λ/2</text>
</svg>
<figcaption>Held in the middle, free at both ends: half a wave fits, as in an open pipe.</figcaption>
</figure>

Clamp a metal rod in its middle and stroke it along: it sings. The clamp is a **node**, the free ends are **antinodes**, so in the fundamental L = λ/2 and

$$v=\nu\lambda=2L\nu$$

<aside class="side-note"><b>Side note:</b> A tabla skin is held all round its rim, so its nodes are circles and lines. A plain skin gives modes that do not fit together as whole numbers; the black patch brings them close to 1 : 2 : 3, and the drum gets a clear note.</aside>

```ng-explain
id: rod-check
prompt: A steel rod 1.0 m long, clamped in the middle, sings at 2.5 kHz. How fast is sound in it?
lines: 2
answer: λ = 2 × 1.0 = 2.0 m, so v = 2500 × 2.0 = 5000 m/s.
```

**In one breath:** Clamp: node. Free end: antinode. L = λ/2.

## Beats

<figure class="fig" id="beats">
<svg viewBox="0 0 340 188" role="img" aria-label="Two waves of slightly different frequency and their sum, whose size swells and fades three times" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path class="u" d="M40,13C40.9,13 41.8,15.2 42.7,18.5C43.6,21.8 44.5,26.2 45.4,29.5C46.3,32.8 47.2,35 48.1,35C49,35 49.8,32.8 50.7,29.5C51.6,26.2 52.5,21.8 53.4,18.5C54.3,15.2 55.2,13 56.1,13C57,13 57.9,15.2 58.8,18.5C59.7,21.8 60.6,26.2 61.5,29.5C62.4,32.8 63.3,35 64.2,35C65.1,35 66,32.8 66.9,29.5C67.7,26.2 68.6,21.8 69.5,18.5C70.4,15.2 71.3,13 72.2,13C73.1,13 74,15.2 74.9,18.5C75.8,21.8 76.7,26.2 77.6,29.5C78.5,32.8 79.4,35 80.3,35C81.2,35 82.1,32.8 83,29.5C83.9,26.2 84.8,21.8 85.6,18.5C86.5,15.2 87.4,13 88.3,13C89.2,13 90.1,15.2 91,18.5C91.9,21.8 92.8,26.2 93.7,29.5C94.6,32.8 95.5,35 96.4,35C97.3,35 98.2,32.8 99.1,29.5C100,26.2 100.9,21.8 101.8,18.5C102.7,15.2 103.5,13 104.4,13C105.3,13 106.2,15.2 107.1,18.5C108,21.8 108.9,26.2 109.8,29.5C110.7,32.8 111.6,35 112.5,35C113.4,35 114.3,32.8 115.2,29.5C116.1,26.2 117,21.8 117.9,18.5C118.8,15.2 119.7,13 120.6,13C121.5,13 122.3,15.2 123.2,18.5C124.1,21.8 125,26.2 125.9,29.5C126.8,32.8 127.7,35 128.6,35C129.5,35 130.4,32.8 131.3,29.5C132.2,26.2 133.1,21.8 134,18.5C134.9,15.2 135.8,13 136.7,13C137.6,13 138.5,15.2 139.4,18.5C140.2,21.8 141.1,26.2 142,29.5C142.9,32.8 143.8,35 144.7,35C145.6,35 146.5,32.8 147.4,29.5C148.3,26.2 149.2,21.8 150.1,18.5C151,15.2 151.9,13 152.8,13C153.7,13 154.6,15.2 155.5,18.5C156.4,21.8 157.3,26.2 158.1,29.5C159,32.8 159.9,35 160.8,35C161.7,35 162.6,32.8 163.5,29.5C164.4,26.2 165.3,21.8 166.2,18.5C167.1,15.2 168,13 168.9,13C169.8,13 170.7,15.2 171.6,18.5C172.5,21.8 173.4,26.2 174.3,29.5C175.2,32.8 176,35 176.9,35C177.8,35 178.7,32.8 179.6,29.5C180.5,26.2 181.4,21.8 182.3,18.5C183.2,15.2 184.1,13 185,13C185.9,13 186.8,15.2 187.7,18.5C188.6,21.8 189.5,26.2 190.4,29.5C191.3,32.8 192.2,35 193.1,35C194,35 194.8,32.8 195.7,29.5C196.6,26.2 197.5,21.8 198.4,18.5C199.3,15.2 200.2,13 201.1,13C202,13 202.9,15.2 203.8,18.5C204.7,21.8 205.6,26.2 206.5,29.5C207.4,32.8 208.3,35 209.2,35C210.1,35 211,32.8 211.9,29.5C212.7,26.2 213.6,21.8 214.5,18.5C215.4,15.2 216.3,13 217.2,13C218.1,13 219,15.2 219.9,18.5C220.8,21.8 221.7,26.2 222.6,29.5C223.5,32.8 224.4,35 225.3,35C226.2,35 227.1,32.8 228,29.5C228.9,26.2 229.8,21.8 230.6,18.5C231.5,15.2 232.4,13 233.3,13C234.2,13 235.1,15.2 236,18.5C236.9,21.8 237.8,26.2 238.7,29.5C239.6,32.8 240.5,35 241.4,35C242.3,35 243.2,32.8 244.1,29.5C245,26.2 245.9,21.8 246.8,18.5C247.7,15.2 248.5,13 249.4,13C250.3,13 251.2,15.2 252.1,18.5C253,21.8 253.9,26.2 254.8,29.5C255.7,32.8 256.6,35 257.5,35C258.4,35 259.3,32.8 260.2,29.5C261.1,26.2 262,21.8 262.9,18.5C263.8,15.2 264.7,13 265.6,13C266.5,13 267.3,15.2 268.2,18.5C269.1,21.8 270,26.2 270.9,29.5C271.8,32.8 272.7,35 273.6,35C274.5,35 275.4,32.8 276.3,29.5C277.2,26.2 278.1,21.8 279,18.5C279.9,15.2 280.8,13 281.7,13C282.6,13 283.5,15.2 284.4,18.5C285.2,21.8 286.1,26.2 287,29.5C287.9,32.8 288.8,35 289.7,35C290.6,35 291.5,32.8 292.4,29.5C293.3,26.2 294.2,21.8 295.1,18.5C296,15.2 296.9,13 297.8,13C298.7,13 299.6,15.2 300.5,18.5C301.4,21.8 302.3,26.2 303.1,29.5C304,32.8 304.9,35 305.8,35C306.7,35 307.6,32.8 308.5,29.5C309.4,26.2 310.3,21.8 311.2,18.5C312.1,15.2 313,13 313.9,13C314.8,13 315.7,15.2 316.6,18.5C317.5,21.8 318.4,26.2 319.3,29.5C320.2,32.8 321,35 321.9,35C322.8,35 323.7,32.8 324.6,29.5C325.5,26.2 326.4,21.8 327.3,18.5C328.2,15.2 329.1,13 330,13" stroke-width="1.1"/><path class="u" d="M40,47C41.1,47 42.1,49.2 43.2,52.5C44.3,55.8 45.4,60.2 46.4,63.5C47.5,66.8 48.6,69 49.7,69C50.7,69 51.8,66.8 52.9,63.5C54,60.2 55,55.8 56.1,52.5C57.2,49.2 58.3,47 59.3,47C60.4,47 61.5,49.2 62.6,52.5C63.6,55.8 64.7,60.2 65.8,63.5C66.9,66.8 67.9,69 69,69C70.1,69 71.1,66.8 72.2,63.5C73.3,60.2 74.4,55.8 75.4,52.5C76.5,49.2 77.6,47 78.7,47C79.7,47 80.8,49.2 81.9,52.5C83,55.8 84,60.2 85.1,63.5C86.2,66.8 87.3,69 88.3,69C89.4,69 90.5,66.8 91.6,63.5C92.6,60.2 93.7,55.8 94.8,52.5C95.9,49.2 96.9,47 98,47C99.1,47 100.1,49.2 101.2,52.5C102.3,55.8 103.4,60.2 104.4,63.5C105.5,66.8 106.6,69 107.7,69C108.7,69 109.8,66.8 110.9,63.5C112,60.2 113,55.8 114.1,52.5C115.2,49.2 116.3,47 117.3,47C118.4,47 119.5,49.2 120.6,52.5C121.6,55.8 122.7,60.2 123.8,63.5C124.9,66.8 125.9,69 127,69C128.1,69 129.1,66.8 130.2,63.5C131.3,60.2 132.4,55.8 133.4,52.5C134.5,49.2 135.6,47 136.7,47C137.7,47 138.8,49.2 139.9,52.5C141,55.8 142,60.2 143.1,63.5C144.2,66.8 145.3,69 146.3,69C147.4,69 148.5,66.8 149.6,63.5C150.6,60.2 151.7,55.8 152.8,52.5C153.9,49.2 154.9,47 156,47C157.1,47 158.1,49.2 159.2,52.5C160.3,55.8 161.4,60.2 162.4,63.5C163.5,66.8 164.6,69 165.7,69C166.7,69 167.8,66.8 168.9,63.5C170,60.2 171,55.8 172.1,52.5C173.2,49.2 174.3,47 175.3,47C176.4,47 177.5,49.2 178.6,52.5C179.6,55.8 180.7,60.2 181.8,63.5C182.9,66.8 183.9,69 185,69C186.1,69 187.1,66.8 188.2,63.5C189.3,60.2 190.4,55.8 191.4,52.5C192.5,49.2 193.6,47 194.7,47C195.7,47 196.8,49.2 197.9,52.5C199,55.8 200,60.2 201.1,63.5C202.2,66.8 203.3,69 204.3,69C205.4,69 206.5,66.8 207.6,63.5C208.6,60.2 209.7,55.8 210.8,52.5C211.9,49.2 212.9,47 214,47C215.1,47 216.1,49.2 217.2,52.5C218.3,55.8 219.4,60.2 220.4,63.5C221.5,66.8 222.6,69 223.7,69C224.7,69 225.8,66.8 226.9,63.5C228,60.2 229,55.8 230.1,52.5C231.2,49.2 232.3,47 233.3,47C234.4,47 235.5,49.2 236.6,52.5C237.6,55.8 238.7,60.2 239.8,63.5C240.9,66.8 241.9,69 243,69C244.1,69 245.1,66.8 246.2,63.5C247.3,60.2 248.4,55.8 249.4,52.5C250.5,49.2 251.6,47 252.7,47C253.7,47 254.8,49.2 255.9,52.5C257,55.8 258,60.2 259.1,63.5C260.2,66.8 261.3,69 262.3,69C263.4,69 264.5,66.8 265.6,63.5C266.6,60.2 267.7,55.8 268.8,52.5C269.9,49.2 270.9,47 272,47C273.1,47 274.1,49.2 275.2,52.5C276.3,55.8 277.4,60.2 278.4,63.5C279.5,66.8 280.6,69 281.7,69C282.7,69 283.8,66.8 284.9,63.5C286,60.2 287,55.8 288.1,52.5C289.2,49.2 290.3,47 291.3,47C292.4,47 293.5,49.2 294.6,52.5C295.6,55.8 296.7,60.2 297.8,63.5C298.9,66.8 299.9,69 301,69C302.1,69 303.1,66.8 304.2,63.5C305.3,60.2 306.4,55.8 307.4,52.5C308.5,49.2 309.6,47 310.7,47C311.7,47 312.8,49.2 313.9,52.5C315,55.8 316,60.2 317.1,63.5C318.2,66.8 319.3,69 320.3,69C321.4,69 322.5,66.8 323.6,63.5C324.6,60.2 325.7,55.8 326.8,52.5C327.9,49.2 328.9,47 330,47" stroke-width="1.1"/><path class="u" d="M40,96C41,96 42,101.2 42.9,109.1C43.9,116.9 44.9,127.1 45.9,134.8C46.8,142.4 47.8,147.2 48.8,146.9C49.8,146.7 50.7,141.5 51.7,134.1C52.7,126.6 53.7,117.2 54.6,110.4C55.6,103.6 56.6,99.7 57.6,100.1C58.6,100.6 59.5,105.3 60.5,111.8C61.5,118.2 62.5,126 63.4,131.4C64.4,136.8 65.4,139.6 66.4,139C67.3,138.4 68.3,134.4 69.3,129.5C70.3,124.6 71.2,119.1 72.2,115.5C73.2,111.9 74.2,110.4 75.2,111.2C76.1,111.9 77.1,114.8 78.1,117.7C79.1,120.7 80,123.6 81,125.1C82,126.5 83,126.5 83.9,125.7C84.9,124.9 85.9,123.4 86.9,122.6C87.8,121.8 88.8,121.8 89.8,122.6C90.8,123.4 91.8,124.9 92.7,125.7C93.7,126.5 94.7,126.5 95.7,125.1C96.6,123.6 97.6,120.7 98.6,117.7C99.6,114.8 100.5,111.9 101.5,111.2C102.5,110.4 103.5,111.9 104.4,115.5C105.4,119.1 106.4,124.6 107.4,129.5C108.4,134.4 109.3,138.4 110.3,139C111.3,139.6 112.3,136.8 113.2,131.4C114.2,126 115.2,118.2 116.2,111.8C117.1,105.3 118.1,100.6 119.1,100.1C120.1,99.7 121,103.6 122,110.4C123,117.2 124,126.6 124.9,134.1C125.9,141.5 126.9,146.7 127.9,146.9C128.9,147.2 129.8,142.4 130.8,134.8C131.8,127.1 132.8,116.9 133.7,109.1C134.7,101.2 135.7,96 136.7,96C137.6,96 138.6,101.2 139.6,109.1C140.6,116.9 141.5,127.1 142.5,134.8C143.5,142.4 144.5,147.2 145.5,146.9C146.4,146.7 147.4,141.5 148.4,134.1C149.4,126.6 150.3,117.2 151.3,110.4C152.3,103.6 153.3,99.7 154.2,100.1C155.2,100.6 156.2,105.3 157.2,111.8C158.1,118.2 159.1,126 160.1,131.4C161.1,136.8 162.1,139.6 163,139C164,138.4 165,134.4 166,129.5C166.9,124.6 167.9,119.1 168.9,115.5C169.9,111.9 170.8,110.4 171.8,111.2C172.8,111.9 173.8,114.8 174.7,117.7C175.7,120.7 176.7,123.6 177.7,125.1C178.7,126.5 179.6,126.5 180.6,125.7C181.6,124.9 182.6,123.4 183.5,122.6C184.5,121.8 185.5,121.8 186.5,122.6C187.4,123.4 188.4,124.9 189.4,125.7C190.4,126.5 191.3,126.5 192.3,125.1C193.3,123.6 194.3,120.7 195.3,117.7C196.2,114.8 197.2,111.9 198.2,111.2C199.2,110.4 200.1,111.9 201.1,115.5C202.1,119.1 203.1,124.6 204,129.5C205,134.4 206,138.4 207,139C207.9,139.6 208.9,136.8 209.9,131.4C210.9,126 211.9,118.2 212.8,111.8C213.8,105.3 214.8,100.6 215.8,100.1C216.7,99.7 217.7,103.6 218.7,110.4C219.7,117.2 220.6,126.6 221.6,134.1C222.6,141.5 223.6,146.7 224.5,146.9C225.5,147.2 226.5,142.4 227.5,134.8C228.5,127.1 229.4,116.9 230.4,109.1C231.4,101.2 232.4,96 233.3,96C234.3,96 235.3,101.2 236.3,109.1C237.2,116.9 238.2,127.1 239.2,134.8C240.2,142.4 241.1,147.2 242.1,146.9C243.1,146.7 244.1,141.5 245.1,134.1C246,126.6 247,117.2 248,110.4C249,103.6 249.9,99.7 250.9,100.1C251.9,100.6 252.9,105.3 253.8,111.8C254.8,118.2 255.8,126 256.8,131.4C257.7,136.8 258.7,139.6 259.7,139C260.7,138.4 261.6,134.4 262.6,129.5C263.6,124.6 264.6,119.1 265.6,115.5C266.5,111.9 267.5,110.4 268.5,111.2C269.5,111.9 270.4,114.8 271.4,117.7C272.4,120.7 273.4,123.6 274.3,125.1C275.3,126.5 276.3,126.5 277.3,125.7C278.2,124.9 279.2,123.4 280.2,122.6C281.2,121.8 282.2,121.8 283.1,122.6C284.1,123.4 285.1,124.9 286.1,125.7C287,126.5 288,126.5 289,125.1C290,123.6 290.9,120.7 291.9,117.7C292.9,114.8 293.9,111.9 294.8,111.2C295.8,110.4 296.8,111.9 297.8,115.5C298.8,119.1 299.7,124.6 300.7,129.5C301.7,134.4 302.7,138.4 303.6,139C304.6,139.6 305.6,136.8 306.6,131.4C307.5,126 308.5,118.2 309.5,111.8C310.5,105.3 311.4,100.6 312.4,100.1C313.4,99.7 314.4,103.6 315.4,110.4C316.3,117.2 317.3,126.6 318.3,134.1C319.3,141.5 320.2,146.7 321.2,146.9C322.2,147.2 323.2,142.4 324.1,134.8C325.1,127.1 326.1,116.9 327.1,109.1C328,101.2 329,96 330,96" stroke-width="1.3"/><path d="M40,95C44,95 48.1,95.7 52.1,97.1C56.1,98.4 60.1,100.4 64.2,102.9C68.2,105.4 72.2,108.4 76.2,111.7C80.3,114.9 84.3,118.5 88.3,122C92.4,125.5 96.4,129.1 100.4,132.3C104.4,135.6 108.5,138.6 112.5,141.1C116.5,143.6 120.6,145.6 124.6,146.9C128.6,148.3 132.6,149 136.7,149C140.7,149 144.7,148.3 148.8,146.9C152.8,145.6 156.8,143.6 160.8,141.1C164.9,138.6 168.9,135.6 172.9,132.3C176.9,129.1 181,125.5 185,122C189,118.5 193.1,114.9 197.1,111.7C201.1,108.4 205.1,105.4 209.2,102.9C213.2,100.4 217.2,98.4 221.3,97.1C225.3,95.7 229.3,95 233.3,95C237.4,95 241.4,95.7 245.4,97.1C249.4,98.4 253.5,100.4 257.5,102.9C261.5,105.4 265.6,108.4 269.6,111.7C273.6,114.9 277.6,118.5 281.7,122C285.7,125.5 289.7,129.1 293.8,132.3C297.8,135.6 301.8,138.6 305.8,141.1C309.9,143.6 313.9,145.6 317.9,146.9C321.9,148.3 326,149 330,149" stroke-width="1.1" stroke-dasharray="4 3"/><path d="M40,149C44,149 48.1,148.3 52.1,146.9C56.1,145.6 60.1,143.6 64.2,141.1C68.2,138.6 72.2,135.6 76.2,132.3C80.3,129.1 84.3,125.5 88.3,122C92.4,118.5 96.4,114.9 100.4,111.7C104.4,108.4 108.5,105.4 112.5,102.9C116.5,100.4 120.6,98.4 124.6,97.1C128.6,95.7 132.6,95 136.7,95C140.7,95 144.7,95.7 148.8,97.1C152.8,98.4 156.8,100.4 160.8,102.9C164.9,105.4 168.9,108.4 172.9,111.7C176.9,114.9 181,118.5 185,122C189,125.5 193.1,129.1 197.1,132.3C201.1,135.6 205.1,138.6 209.2,141.1C213.2,143.6 217.2,145.6 221.3,146.9C225.3,148.3 229.3,149 233.3,149C237.4,149 241.4,148.3 245.4,146.9C249.4,145.6 253.5,143.6 257.5,141.1C261.5,138.6 265.6,135.6 269.6,132.3C273.6,129.1 277.6,125.5 281.7,122C285.7,118.5 289.7,114.9 293.8,111.7C297.8,108.4 301.8,105.4 305.8,102.9C309.9,100.4 313.9,98.4 317.9,97.1C321.9,95.7 326,95 330,95" stroke-width="1.1" stroke-dasharray="4 3"/><circle cx="40" cy="94" r="3.8" fill="#E0B400" stroke="none"/><circle cx="136.7" cy="94" r="3.8" fill="#E0B400" stroke="none"/><circle cx="233.3" cy="94" r="3.8" fill="#E0B400" stroke="none"/><circle cx="330" cy="94" r="3.8" fill="#E0B400" stroke="none"/><text x="30" y="28" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">ν₁</text><text x="30" y="62" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">ν₂</text><text x="30" y="126" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">sum</text><path d="M141.5,164L228.5,164" stroke-width="1.3"/><path d="M233.3,164L227.3,166.7L227.3,161.3Z" fill="currentColor" stroke="none"/><path d="M136.7,164L142.7,161.3L142.7,166.7Z" fill="currentColor" stroke="none"/><text x="185" y="180" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">one beat: 1/(ν₁ − ν₂)</text><path d="M136.7,98L136.7,168" stroke-width="0.6" stroke-dasharray="2 3"/><path d="M233.3,98L233.3,168" stroke-width="0.6" stroke-dasharray="2 3"/>
</svg>
<figcaption>Gold: the loud moments. In between the two waves work against each other.</figcaption>
</figure>

Two notes of nearly the same frequency start in step. The quicker one gains slowly. Soon they are opposite: silence. Then in step again: loud. This swelling and fading is called **[[beats]]**.

In 1 s the first makes ν₁ swings, the second ν₂. It gains ν₁ − ν₂ whole rounds, and each round gives **one** beat:

:::formula Beat frequency
$$\nu_\text{beat}=|\nu_1-\nu_2|$$

note heard: $\dfrac{\nu_1+\nu_2}2$
:::

Puzzle 6: one note of 441 Hz that swells **twice a second**.

```ng-derive
id: derive-beats
title: Derive the beat frequency
prompt: Superpose s₁ = a cos 2πν₁t and s₂ = a cos 2πν₂t at one place and find how often in a second the sound is loud.
time: 6
check: $s=2a\cos2\pi\frac{\nu_1-\nu_2}2t\ \cos2\pi\frac{\nu_1+\nu_2}2t$ | 2
check: Slowly changing amplitude $2a\cos2\pi\frac{\nu_1-\nu_2}2t$ | 1
check: Loud whenever this cosine is $+1$ **or** $-1$: twice in each of its periods | 1
check: $\nu_\text{beat}=\nu_1-\nu_2$ | 1
```

```ng-video
id: video-beats
title: Beats Demo: Tuning Forks
youtube: https://www.youtube.com/watch?v=yia8spG8OmA
channel: Physics Demos
note: Count the beats in ten seconds and write down the difference of the two frequencies.
```

```ng-explain
id: beat-check
prompt: Two flutes of 512 Hz and 508 Hz play together. How many beats do you hear in 5 s, and how long does one last?
lines: 2
answer: 4 beats a second, so 20 beats in 5 s. One lasts 1/4 s = 0.25 s.
```

**In one breath:** The difference beats, the average sounds.

## Which one is out of tune?

Beats tell you **how far** apart two notes are, never **which** is higher. For that you change one and listen.

String A is 256 Hz. With string B you hear 4 beats: B is **252 or 260**. Now tighten B a little, so B goes **up**.

```ng-fill
id: tuning-fill
title: B is tightened. What do the beats say?
cols: The beats become | So B was
row: slower, 4 → 2 | [[252 Hz: it came nearer]]
row: faster, 4 → 6 | [[260 Hz: it went away]]
```

:::tip Say which way the change goes
Tighter: higher. Wax on a fork: heavier, lower. A filed fork: lighter, higher.
:::

```ng-explain
id: tune-check
prompt: A fork X gives 5 beats a second with a fork of 300 Hz. A little wax is put on X, and the beats become 3. What is the frequency of X without wax?
lines: 2
answer: 305 Hz. Wax makes X lower. It came nearer to 300 Hz, so it was above: 305, not 295.
```

**In one breath:** Change one, listen: nearer or farther?

## The six puzzles, answered

1. **The cork.** Where it was. The wave moves on, the water does not.
2. **Faster shaking.** Same speed, half the wavelength.
3. **The flat moment.** The rope is flat but moving: the energy is all in the motion.
4. **Twice the pressure.** No faster: the density doubles too.
5. **The shut pipe.** Lower by an octave, v/4L instead of v/2L.
6. **The two forks.** One note of 441 Hz, loud twice a second.

```ng-fill
id: say-fill
title: The question says … you write …
cols: The question says | You write
row: “y = a sin (kx − ωt), find v” | [[v = ω/k]]
row: “string under tension” | [[v = √(T/μ), μ = m/L]]
row: “enters another medium” | [[ν stays, λ = v/ν changes]]
row: “fixed at both ends” or “open pipe” | [[ν = nv/2L]]
row: “closed at one end” | [[ν₁ = v/4L, odd ones only]]
row: “distance between nodes” | [[λ/2]]
row: “beats heard” | [[ν₁ − ν₂, then test which is higher]]
```

**In one breath:** The pattern moves on, the matter swings; between two ends only what fits remains.
