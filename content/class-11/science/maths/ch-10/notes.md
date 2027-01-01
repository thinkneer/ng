# Ch 10 · Conic Sections

A plate, the path of a planet, a satellite dish, the spot of a torch on the wall: all of them are slices of one cone. And one question opens them all: **how far from where?**

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 10](https://ncert.nic.in/textbook.php?kemh1=10-14). The italic line under a heading names the place there. In the drawings **gold shows the distances that the rule compares**; the coloured curve is what the rule draws.

:::tip You need from earlier
- **Distance formula** and mid-point (Class 10).
- **Distance of a point from a line** (Ch 9).
- **Completing the square** (Class 10).
- **The triangle 3, 4, 5** and Pythagoras.
:::

## Six puzzles to settle

*NCERT 10.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 172" role="img" aria-label="Six small question cards" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">1</text><text x="58" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a torch, tilted</text><text x="58" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">which shapes?</text><rect x="118" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">2</text><text x="170" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">two pegs, a loop</text><text x="170" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">which bed?</text><rect x="230" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">3</text><text x="282" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a dish, 60 by 9</text><text x="282" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">listen where?</text><rect x="6" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">4</text><text x="58" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a stone inside</text><text x="58" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">no cut: how?</text><rect x="118" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">5</text><text x="170" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">one clap</text><text x="170" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">two phones?</text><rect x="230" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">6</text><text x="282" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a cat, a ladder</text><text x="282" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">which path?</text></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. A torch shines straight at a wall: a round spot. Tilt it slowly. Which shapes follow?
2. Two pegs, a loop of string, a stick that keeps it tight. Which flower bed does the stick draw?
3. A dish is 60 cm wide and 9 cm deep. Where must the receiver sit?
4. A kidney stone is broken to sand **without a cut**. How does the shock wave hit the stone and spare the rest?
5. Two phones record the same clap, one a moment later. What does that tell you about the place?
6. A ladder slides down a wall. A cat sits on it, nearer to the foot. On which path does the cat ride?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** One cone, four curves, one question: how far from where?

## One cone, four cuts

*NCERT 10.2, 10.2.1*

Turn a slanting line about an upright one: a **double cone**, open at both ends. The upright line is the axis, the point in the middle the vertex, each half a [[nappe]]. Now cut it with a plane. The edge of the cut is a [[conic section|conic-section]].

<figure class="fig" id="cuts">
<svg viewBox="0 0 340 194" role="img" aria-label="Four double cones, each cut by a plane: circle, ellipse, parabola and hyperbola" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="44" cy="22" rx="31.6" ry="11.1" stroke-width="1.5" stroke-opacity="0.75"/><path d="M13,24.1 L44,80 L75,24.1" stroke-width="1.5" stroke-opacity="0.75"/><ellipse cx="44" cy="138" rx="31.6" ry="11.1" stroke-width="1.5" stroke-opacity="0.75"/><path d="M13,135.9 L44,80 L75,135.9" stroke-width="1.5" stroke-opacity="0.75"/><path d="M61,41.2 L61.4,41.4 L61.8,41.7 L62.1,42 L62.4,42.3 L62.6,42.6 L62.8,42.9 L63,43.2 L63.2,43.5 L63.3,43.8 L63.3,44.1 L63.4,44.4 L63.3,44.7 L63.3,45 L63.2,45.3 L63.1,45.6 L62.9,45.9 L62.7,46.2 L62.5,46.5 L62.2,46.8 L61.9,47.1 L61.5,47.4 L61.1,47.6 L60.7,47.9 L60.2,48.2 L59.7,48.4 L59.2,48.7 L58.7,48.9 L58.1,49.1 L57.5,49.3 L56.8,49.5 L56.2,49.7 L55.5,49.9 L54.8,50.1 L54,50.3 L53.3,50.4 L52.5,50.6 L51.7,50.7 L50.9,50.8 L50.1,50.9 L49.3,51 L48.4,51.1 L47.6,51.1 L46.7,51.2 L45.9,51.2 L45,51.2 L44.1,51.3 L43.3,51.3 L42.4,51.2 L41.5,51.2 L40.7,51.2 L39.8,51.1 L39,51 L38.1,50.9 L37.3,50.8 L36.5,50.7 L35.7,50.6 L34.9,50.5 L34.2,50.3 L33.4,50.2 L32.7,50 L32,49.8 L31.4,49.6 L30.7,49.4 L30.1,49.2 L29.5,49 L28.9,48.7 L28.4,48.5 L27.9,48.2 L27.4,48 L27,47.7 L26.6,47.4 L26.2,47.2 L25.9,46.9 L25.6,46.6 L25.4,46.3 L25.2,46 L25,45.7 L24.8,45.4 L24.7,45.1 L24.7,44.8 L24.6,44.5 L24.7,44.2 L24.7,43.9 L24.8,43.6 L24.9,43.3 L25.1,43 L25.3,42.7 L25.5,42.4 L25.8,42.1 L26.1,41.8 L26.5,41.5 L26.9,41.2 L27.3,41 L27.8,40.7 L28.3,40.5 L28.8,40.2 L29.3,40 L29.9,39.8 L30.5,39.5 L31.2,39.3 L31.8,39.1 L32.5,38.9 L33.2,38.8 L34,38.6 L34.7,38.5 L35.5,38.3 L36.3,38.2 L37.1,38.1 L37.9,38 L38.7,37.9 L39.6,37.8 L40.4,37.7 L41.3,37.7 L42.1,37.6 L43,37.6 L43.9,37.6 L44.7,37.6 L45.6,37.6 L46.5,37.7 L47.3,37.7 L48.2,37.8 L49,37.8 L49.9,37.9 L50.7,38 L51.5,38.1 L52.3,38.3 L53.1,38.4 L53.8,38.6 L54.6,38.7 L55.3,38.9 L56,39.1 L56.6,39.3 L57.3,39.5 L57.9,39.7 L58.5,39.9 L59.1,40.1 L59.6,40.4 L60.1,40.6 L60.6,40.9 L61,41.2 Z" class="uf" fill-opacity="0.3" stroke="none"/><path d="M61,41.2 L61.4,41.4 L61.8,41.7 L62.1,42 L62.4,42.3 L62.6,42.6 L62.8,42.9 L63,43.2 L63.2,43.5 L63.3,43.8 L63.3,44.1 L63.4,44.4 L63.3,44.7 L63.3,45 L63.2,45.3 L63.1,45.6 L62.9,45.9 L62.7,46.2 L62.5,46.5 L62.2,46.8 L61.9,47.1 L61.5,47.4 L61.1,47.6 L60.7,47.9 L60.2,48.2 L59.7,48.4 L59.2,48.7 L58.7,48.9 L58.1,49.1 L57.5,49.3 L56.8,49.5 L56.2,49.7 L55.5,49.9 L54.8,50.1 L54,50.3 L53.3,50.4 L52.5,50.6 L51.7,50.7 L50.9,50.8 L50.1,50.9 L49.3,51 L48.4,51.1 L47.6,51.1 L46.7,51.2 L45.9,51.2 L45,51.2 L44.1,51.3 L43.3,51.3 L42.4,51.2 L41.5,51.2 L40.7,51.2 L39.8,51.1 L39,51 L38.1,50.9 L37.3,50.8 L36.5,50.7 L35.7,50.6 L34.9,50.5 L34.2,50.3 L33.4,50.2 L32.7,50 L32,49.8 L31.4,49.6 L30.7,49.4 L30.1,49.2 L29.5,49 L28.9,48.7 L28.4,48.5 L27.9,48.2 L27.4,48 L27,47.7 L26.6,47.4 L26.2,47.2 L25.9,46.9 L25.6,46.6 L25.4,46.3 L25.2,46 L25,45.7 L24.8,45.4 L24.7,45.1 L24.7,44.8 L24.6,44.5 L24.7,44.2 L24.7,43.9 L24.8,43.6 L24.9,43.3 L25.1,43 L25.3,42.7 L25.5,42.4 L25.8,42.1 L26.1,41.8 L26.5,41.5 L26.9,41.2 L27.3,41 L27.8,40.7 L28.3,40.5 L28.8,40.2 L29.3,40 L29.9,39.8 L30.5,39.5 L31.2,39.3 L31.8,39.1 L32.5,38.9 L33.2,38.8 L34,38.6 L34.7,38.5 L35.5,38.3 L36.3,38.2 L37.1,38.1 L37.9,38 L38.7,37.9 L39.6,37.8 L40.4,37.7 L41.3,37.7 L42.1,37.6 L43,37.6 L43.9,37.6 L44.7,37.6 L45.6,37.6 L46.5,37.7 L47.3,37.7 L48.2,37.8 L49,37.8 L49.9,37.9 L50.7,38 L51.5,38.1 L52.3,38.3 L53.1,38.4 L53.8,38.6 L54.6,38.7 L55.3,38.9 L56,39.1 L56.6,39.3 L57.3,39.5 L57.9,39.7 L58.5,39.9 L59.1,40.1 L59.6,40.4 L60.1,40.6 L60.6,40.9 L61,41.2 Z" class="u" stroke-width="2.6"/><text x="44" y="168" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">circle</text><text x="44" y="184" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">straight across</text><ellipse cx="128" cy="22" rx="31.6" ry="11.1" stroke-width="1.5" stroke-opacity="0.75"/><path d="M97,24.1 L128,80 L159,24.1" stroke-width="1.5" stroke-opacity="0.75"/><ellipse cx="128" cy="138" rx="31.6" ry="11.1" stroke-width="1.5" stroke-opacity="0.75"/><path d="M97,135.9 L128,80 L159,135.9" stroke-width="1.5" stroke-opacity="0.75"/><path d="M150.9,27.7 L151.4,28.1 L151.8,28.6 L152.2,29.2 L152.4,29.8 L152.6,30.6 L152.7,31.4 L152.7,32.2 L152.6,33.1 L152.4,34.1 L152.2,35.1 L151.9,36.1 L151.5,37.1 L151.1,38.2 L150.6,39.2 L150,40.3 L149.4,41.4 L148.8,42.5 L148.1,43.5 L147.4,44.6 L146.7,45.6 L145.9,46.6 L145.1,47.6 L144.4,48.5 L143.6,49.4 L142.8,50.3 L142,51.2 L141.2,52 L140.4,52.8 L139.6,53.6 L138.8,54.3 L138.1,55 L137.3,55.6 L136.5,56.3 L135.8,56.9 L135.1,57.4 L134.4,58 L133.7,58.5 L133,58.9 L132.3,59.4 L131.7,59.8 L131,60.2 L130.4,60.6 L129.8,60.9 L129.2,61.2 L128.6,61.5 L128.1,61.8 L127.5,62 L127,62.3 L126.5,62.5 L126,62.7 L125.5,62.8 L125,63 L124.6,63.1 L124.2,63.2 L123.7,63.3 L123.3,63.4 L122.9,63.4 L122.5,63.5 L122.2,63.5 L121.8,63.5 L121.5,63.5 L121.1,63.5 L120.8,63.5 L120.5,63.4 L120.2,63.3 L119.9,63.3 L119.7,63.2 L119.4,63.1 L119.2,62.9 L119,62.8 L118.7,62.7 L118.5,62.5 L118.3,62.3 L118.2,62.1 L118,61.9 L117.9,61.7 L117.7,61.5 L117.6,61.2 L117.5,60.9 L117.4,60.7 L117.3,60.4 L117.2,60.1 L117.2,59.7 L117.1,59.4 L117.1,59.1 L117.1,58.7 L117.1,58.3 L117.2,57.9 L117.2,57.5 L117.3,57 L117.4,56.6 L117.5,56.1 L117.6,55.6 L117.7,55.1 L117.9,54.6 L118.1,54.1 L118.3,53.5 L118.5,52.9 L118.8,52.3 L119.1,51.7 L119.4,51 L119.7,50.4 L120.1,49.7 L120.5,49 L120.9,48.3 L121.4,47.6 L121.9,46.8 L122.4,46 L123,45.2 L123.6,44.4 L124.2,43.6 L124.8,42.8 L125.6,41.9 L126.3,41 L127.1,40.2 L127.9,39.3 L128.7,38.4 L129.6,37.5 L130.5,36.7 L131.5,35.8 L132.5,34.9 L133.5,34.1 L134.5,33.3 L135.6,32.5 L136.7,31.7 L137.7,31 L138.8,30.3 L139.9,29.7 L141,29.1 L142.1,28.6 L143.2,28.1 L144.2,27.7 L145.2,27.4 L146.2,27.2 L147.2,27.1 L148,27 L148.8,27 L149.6,27.2 L150.3,27.4 L150.9,27.7 Z" class="uf" fill-opacity="0.3" stroke="none"/><path d="M150.9,27.7 L151.4,28.1 L151.8,28.6 L152.2,29.2 L152.4,29.8 L152.6,30.6 L152.7,31.4 L152.7,32.2 L152.6,33.1 L152.4,34.1 L152.2,35.1 L151.9,36.1 L151.5,37.1 L151.1,38.2 L150.6,39.2 L150,40.3 L149.4,41.4 L148.8,42.5 L148.1,43.5 L147.4,44.6 L146.7,45.6 L145.9,46.6 L145.1,47.6 L144.4,48.5 L143.6,49.4 L142.8,50.3 L142,51.2 L141.2,52 L140.4,52.8 L139.6,53.6 L138.8,54.3 L138.1,55 L137.3,55.6 L136.5,56.3 L135.8,56.9 L135.1,57.4 L134.4,58 L133.7,58.5 L133,58.9 L132.3,59.4 L131.7,59.8 L131,60.2 L130.4,60.6 L129.8,60.9 L129.2,61.2 L128.6,61.5 L128.1,61.8 L127.5,62 L127,62.3 L126.5,62.5 L126,62.7 L125.5,62.8 L125,63 L124.6,63.1 L124.2,63.2 L123.7,63.3 L123.3,63.4 L122.9,63.4 L122.5,63.5 L122.2,63.5 L121.8,63.5 L121.5,63.5 L121.1,63.5 L120.8,63.5 L120.5,63.4 L120.2,63.3 L119.9,63.3 L119.7,63.2 L119.4,63.1 L119.2,62.9 L119,62.8 L118.7,62.7 L118.5,62.5 L118.3,62.3 L118.2,62.1 L118,61.9 L117.9,61.7 L117.7,61.5 L117.6,61.2 L117.5,60.9 L117.4,60.7 L117.3,60.4 L117.2,60.1 L117.2,59.7 L117.1,59.4 L117.1,59.1 L117.1,58.7 L117.1,58.3 L117.2,57.9 L117.2,57.5 L117.3,57 L117.4,56.6 L117.5,56.1 L117.6,55.6 L117.7,55.1 L117.9,54.6 L118.1,54.1 L118.3,53.5 L118.5,52.9 L118.8,52.3 L119.1,51.7 L119.4,51 L119.7,50.4 L120.1,49.7 L120.5,49 L120.9,48.3 L121.4,47.6 L121.9,46.8 L122.4,46 L123,45.2 L123.6,44.4 L124.2,43.6 L124.8,42.8 L125.6,41.9 L126.3,41 L127.1,40.2 L127.9,39.3 L128.7,38.4 L129.6,37.5 L130.5,36.7 L131.5,35.8 L132.5,34.9 L133.5,34.1 L134.5,33.3 L135.6,32.5 L136.7,31.7 L137.7,31 L138.8,30.3 L139.9,29.7 L141,29.1 L142.1,28.6 L143.2,28.1 L144.2,27.7 L145.2,27.4 L146.2,27.2 L147.2,27.1 L148,27 L148.8,27 L149.6,27.2 L150.3,27.4 L150.9,27.7 Z" class="u" stroke-width="2.6"/><text x="128" y="168" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ellipse</text><text x="128" y="184" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">a little tilted</text><ellipse cx="212" cy="22" rx="31.6" ry="11.1" stroke-width="1.5" stroke-opacity="0.75"/><path d="M181,24.1 L212,80 L243,24.1" stroke-width="1.5" stroke-opacity="0.75"/><ellipse cx="212" cy="138" rx="31.6" ry="11.1" stroke-width="1.5" stroke-opacity="0.75"/><path d="M181,135.9 L212,80 L243,135.9" stroke-width="1.5" stroke-opacity="0.75"/><path d="M240.5,27.3 L239.4,29 L238.4,30.7 L237.4,32.3 L236.4,33.9 L235.5,35.3 L234.7,36.7 L233.9,38 L233.1,39.3 L232.3,40.5 L231.6,41.6 L230.9,42.7 L230.2,43.7 L229.6,44.7 L228.9,45.7 L228.3,46.6 L227.8,47.5 L227.2,48.3 L226.7,49.1 L226.1,49.9 L225.6,50.6 L225.2,51.3 L224.7,52 L224.2,52.7 L223.8,53.3 L223.4,53.9 L223,54.5 L222.6,55.1 L222.2,55.6 L221.8,56.1 L221.4,56.6 L221.1,57.1 L220.7,57.6 L220.4,58 L220.1,58.5 L219.8,58.9 L219.5,59.3 L219.2,59.7 L218.9,60 L218.6,60.4 L218.3,60.8 L218,61.1 L217.8,61.4 L217.5,61.7 L217.3,62 L217,62.3 L216.8,62.6 L216.6,62.9 L216.3,63.2 L216.1,63.4 L215.9,63.7 L215.7,63.9 L215.5,64.2 L215.3,64.4 L215.1,64.6 L214.9,64.8 L214.7,65 L214.5,65.2 L214.4,65.4 L214.2,65.6 L214,65.8 L213.8,65.9 L213.7,66.1 L213.5,66.3 L213.4,66.4 L213.2,66.6 L213.1,66.7 L212.9,66.9 L212.8,67 L212.6,67.2 L212.5,67.3 L212.3,67.4 L212.2,67.5 L212.1,67.7 L212,67.8 L211.8,67.9 L211.7,68 L211.6,68.1 L211.5,68.2 L211.3,68.3 L211.2,68.4 L211.1,68.5 L211,68.6 L210.9,68.6 L210.8,68.7 L210.7,68.8 L210.6,68.9 L210.5,69 L210.4,69 L210.3,69.1 L210.2,69.2 L210.1,69.2 L210,69.3 L209.9,69.3 L209.8,69.4 L209.7,69.4 L209.6,69.5 L209.5,69.5 L209.4,69.6 L209.3,69.6 L209.3,69.7 L209.2,69.7 L209.1,69.7 L209,69.8 L208.9,69.8 L208.9,69.8 L208.8,69.9 L208.7,69.9 L208.6,69.9 L208.6,69.9 L208.5,70 L208.4,70 L208.3,70 L208.3,70 L208.2,70 L208.1,70 L208.1,70.1 L208,70.1 L207.9,70.1 L207.9,70.1 L207.8,70.1 L207.8,70.1 L207.7,70.1 L207.6,70.1 L207.6,70.1 L207.5,70.1 L207.5,70.1 L207.4,70.1 L207.3,70.1 L207.3,70.1 L207.2,70 L207.2,70 L207.1,70 L207.1,70 L207,70 L207,70 L206.9,70 L206.9,69.9 L206.8,69.9 L206.8,69.9 L206.7,69.9 L206.7,69.8 L206.6,69.8 L206.6,69.8 L206.5,69.7 L206.5,69.7 L206.5,69.7 L206.4,69.6 L206.4,69.6 L206.3,69.6 L206.3,69.5 L206.2,69.5 L206.2,69.4 L206.2,69.4 L206.1,69.3 L206.1,69.3 L206.1,69.2 L206,69.2 L206,69.1 L205.9,69.1 L205.9,69 L205.9,69 L205.8,68.9 L205.8,68.8 L205.8,68.8 L205.7,68.7 L205.7,68.6 L205.7,68.6 L205.7,68.5 L205.6,68.4 L205.6,68.4 L205.6,68.3 L205.5,68.2 L205.5,68.1 L205.5,68 L205.5,67.9 L205.4,67.9 L205.4,67.8 L205.4,67.7 L205.4,67.6 L205.3,67.5 L205.3,67.4 L205.3,67.3 L205.3,67.2 L205.3,67.1 L205.2,67 L205.2,66.9 L205.2,66.8 L205.2,66.6 L205.2,66.5 L205.2,66.4 L205.1,66.3 L205.1,66.2 L205.1,66 L205.1,65.9 L205.1,65.8 L205.1,65.6 L205.1,65.5 L205.1,65.3 L205.1,65.2 L205.1,65 L205,64.9 L205,64.7 L205,64.6 L205,64.4 L205,64.2 L205,64.1 L205,63.9 L205,63.7 L205,63.5 L205,63.3 L205,63.1 L205.1,62.9 L205.1,62.7 L205.1,62.5 L205.1,62.3 L205.1,62.1 L205.1,61.9 L205.1,61.6 L205.1,61.4 L205.2,61.1 L205.2,60.9 L205.2,60.6 L205.2,60.4 L205.3,60.1 L205.3,59.8 L205.3,59.6 L205.3,59.3 L205.4,59 L205.4,58.7 L205.4,58.4 L205.5,58.1 L205.5,57.7 L205.6,57.4 L205.6,57 L205.7,56.7 L205.7,56.3 L205.8,55.9 L205.8,55.6 L205.9,55.2 L206,54.8 L206,54.3 L206.1,53.9 L206.2,53.5 L206.3,53 L206.4,52.5 L206.4,52 L206.5,51.5 L206.6,51 L206.7,50.5 L206.8,49.9 L207,49.4 L207.1,48.8 L207.2,48.2 L207.3,47.5 L207.5,46.9 L207.6,46.2 L207.8,45.5 L207.9,44.8 L208.1,44.1 L208.3,43.3 L208.5,42.5 L208.7,41.7 L208.9,40.8 L209.1,39.9 L209.3,39 L209.5,38.1 L209.8,37.1 L210,36.1 L210.3,35 L210.6,33.9 L210.9,32.7 L211.2,31.5 L211.6,30.2 L211.9,28.9 L212.3,27.5 L212.7,26.1 L213.1,24.6 L213.5,23.1 L214,21.4 L214.5,19.7 L215,17.9 L215.5,16 L216.1,14 L216.7,12" class="uf" fill-opacity="0.3" stroke="none"/><path d="M240.5,27.3 L239.4,29 L238.4,30.7 L237.4,32.3 L236.4,33.9 L235.5,35.3 L234.7,36.7 L233.9,38 L233.1,39.3 L232.3,40.5 L231.6,41.6 L230.9,42.7 L230.2,43.7 L229.6,44.7 L228.9,45.7 L228.3,46.6 L227.8,47.5 L227.2,48.3 L226.7,49.1 L226.1,49.9 L225.6,50.6 L225.2,51.3 L224.7,52 L224.2,52.7 L223.8,53.3 L223.4,53.9 L223,54.5 L222.6,55.1 L222.2,55.6 L221.8,56.1 L221.4,56.6 L221.1,57.1 L220.7,57.6 L220.4,58 L220.1,58.5 L219.8,58.9 L219.5,59.3 L219.2,59.7 L218.9,60 L218.6,60.4 L218.3,60.8 L218,61.1 L217.8,61.4 L217.5,61.7 L217.3,62 L217,62.3 L216.8,62.6 L216.6,62.9 L216.3,63.2 L216.1,63.4 L215.9,63.7 L215.7,63.9 L215.5,64.2 L215.3,64.4 L215.1,64.6 L214.9,64.8 L214.7,65 L214.5,65.2 L214.4,65.4 L214.2,65.6 L214,65.8 L213.8,65.9 L213.7,66.1 L213.5,66.3 L213.4,66.4 L213.2,66.6 L213.1,66.7 L212.9,66.9 L212.8,67 L212.6,67.2 L212.5,67.3 L212.3,67.4 L212.2,67.5 L212.1,67.7 L212,67.8 L211.8,67.9 L211.7,68 L211.6,68.1 L211.5,68.2 L211.3,68.3 L211.2,68.4 L211.1,68.5 L211,68.6 L210.9,68.6 L210.8,68.7 L210.7,68.8 L210.6,68.9 L210.5,69 L210.4,69 L210.3,69.1 L210.2,69.2 L210.1,69.2 L210,69.3 L209.9,69.3 L209.8,69.4 L209.7,69.4 L209.6,69.5 L209.5,69.5 L209.4,69.6 L209.3,69.6 L209.3,69.7 L209.2,69.7 L209.1,69.7 L209,69.8 L208.9,69.8 L208.9,69.8 L208.8,69.9 L208.7,69.9 L208.6,69.9 L208.6,69.9 L208.5,70 L208.4,70 L208.3,70 L208.3,70 L208.2,70 L208.1,70 L208.1,70.1 L208,70.1 L207.9,70.1 L207.9,70.1 L207.8,70.1 L207.8,70.1 L207.7,70.1 L207.6,70.1 L207.6,70.1 L207.5,70.1 L207.5,70.1 L207.4,70.1 L207.3,70.1 L207.3,70.1 L207.2,70 L207.2,70 L207.1,70 L207.1,70 L207,70 L207,70 L206.9,70 L206.9,69.9 L206.8,69.9 L206.8,69.9 L206.7,69.9 L206.7,69.8 L206.6,69.8 L206.6,69.8 L206.5,69.7 L206.5,69.7 L206.5,69.7 L206.4,69.6 L206.4,69.6 L206.3,69.6 L206.3,69.5 L206.2,69.5 L206.2,69.4 L206.2,69.4 L206.1,69.3 L206.1,69.3 L206.1,69.2 L206,69.2 L206,69.1 L205.9,69.1 L205.9,69 L205.9,69 L205.8,68.9 L205.8,68.8 L205.8,68.8 L205.7,68.7 L205.7,68.6 L205.7,68.6 L205.7,68.5 L205.6,68.4 L205.6,68.4 L205.6,68.3 L205.5,68.2 L205.5,68.1 L205.5,68 L205.5,67.9 L205.4,67.9 L205.4,67.8 L205.4,67.7 L205.4,67.6 L205.3,67.5 L205.3,67.4 L205.3,67.3 L205.3,67.2 L205.3,67.1 L205.2,67 L205.2,66.9 L205.2,66.8 L205.2,66.6 L205.2,66.5 L205.2,66.4 L205.1,66.3 L205.1,66.2 L205.1,66 L205.1,65.9 L205.1,65.8 L205.1,65.6 L205.1,65.5 L205.1,65.3 L205.1,65.2 L205.1,65 L205,64.9 L205,64.7 L205,64.6 L205,64.4 L205,64.2 L205,64.1 L205,63.9 L205,63.7 L205,63.5 L205,63.3 L205,63.1 L205.1,62.9 L205.1,62.7 L205.1,62.5 L205.1,62.3 L205.1,62.1 L205.1,61.9 L205.1,61.6 L205.1,61.4 L205.2,61.1 L205.2,60.9 L205.2,60.6 L205.2,60.4 L205.3,60.1 L205.3,59.8 L205.3,59.6 L205.3,59.3 L205.4,59 L205.4,58.7 L205.4,58.4 L205.5,58.1 L205.5,57.7 L205.6,57.4 L205.6,57 L205.7,56.7 L205.7,56.3 L205.8,55.9 L205.8,55.6 L205.9,55.2 L206,54.8 L206,54.3 L206.1,53.9 L206.2,53.5 L206.3,53 L206.4,52.5 L206.4,52 L206.5,51.5 L206.6,51 L206.7,50.5 L206.8,49.9 L207,49.4 L207.1,48.8 L207.2,48.2 L207.3,47.5 L207.5,46.9 L207.6,46.2 L207.8,45.5 L207.9,44.8 L208.1,44.1 L208.3,43.3 L208.5,42.5 L208.7,41.7 L208.9,40.8 L209.1,39.9 L209.3,39 L209.5,38.1 L209.8,37.1 L210,36.1 L210.3,35 L210.6,33.9 L210.9,32.7 L211.2,31.5 L211.6,30.2 L211.9,28.9 L212.3,27.5 L212.7,26.1 L213.1,24.6 L213.5,23.1 L214,21.4 L214.5,19.7 L215,17.9 L215.5,16 L216.1,14 L216.7,12" class="u" stroke-width="2.6"/><text x="212" y="168" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">parabola</text><text x="212" y="184" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">along the side</text><ellipse cx="296" cy="22" rx="31.6" ry="11.1" stroke-width="1.5" stroke-opacity="0.75"/><path d="M265,24.1 L296,80 L327,24.1" stroke-width="1.5" stroke-opacity="0.75"/><ellipse cx="296" cy="138" rx="31.6" ry="11.1" stroke-width="1.5" stroke-opacity="0.75"/><path d="M265,135.9 L296,80 L327,135.9" stroke-width="1.5" stroke-opacity="0.75"/><path d="M291.5,11 L292.2,14 L292.9,16.9 L293.6,19.9 L294.3,22.8 L295,25.8 L295.7,28.6 L296.4,31.5 L297.1,34.3 L297.8,37 L298.6,39.7 L299.3,42.3 L300,44.8 L300.7,47.2 L301.4,49.4 L302.1,51.5 L302.8,53.4 L303.5,55 L304.2,56.3 L304.9,57.3 L305.7,57.9 L306.4,58.2 L307.1,58.1 L307.8,57.7 L308.5,57 L309.2,56.1 L309.9,54.9 L310.6,53.6 L311.3,52.1 L312,50.5 L312.8,48.8 L313.5,47.1 L314.2,45.3 L314.9,43.4 L315.6,41.4 L316.3,39.5 L317,37.5 L317.7,35.5 L318.4,33.4 L319.1,31.4 L319.9,29.3" class="uf" fill-opacity="0.3" stroke="none"/><path d="M291.5,11 L292.2,14 L292.9,16.9 L293.6,19.9 L294.3,22.8 L295,25.8 L295.7,28.6 L296.4,31.5 L297.1,34.3 L297.8,37 L298.6,39.7 L299.3,42.3 L300,44.8 L300.7,47.2 L301.4,49.4 L302.1,51.5 L302.8,53.4 L303.5,55 L304.2,56.3 L304.9,57.3 L305.7,57.9 L306.4,58.2 L307.1,58.1 L307.8,57.7 L308.5,57 L309.2,56.1 L309.9,54.9 L310.6,53.6 L311.3,52.1 L312,50.5 L312.8,48.8 L313.5,47.1 L314.2,45.3 L314.9,43.4 L315.6,41.4 L316.3,39.5 L317,37.5 L317.7,35.5 L318.4,33.4 L319.1,31.4 L319.9,29.3" class="u" stroke-width="2.6"/><path d="M291.5,127 L292.2,124.9 L292.9,122.9 L293.6,120.8 L294.3,118.8 L295,116.8 L295.7,114.8 L296.4,112.9 L297.1,111 L297.8,109.2 L298.6,107.4 L299.3,105.8 L300,104.2 L300.7,102.7 L301.4,101.4 L302.1,100.2 L302.8,99.3 L303.5,98.6 L304.2,98.2 L304.9,98.1 L305.7,98.3 L306.4,99 L307.1,100 L307.8,101.3 L308.5,102.9 L309.2,104.8 L309.9,106.9 L310.6,109.1 L311.3,111.5 L312,114 L312.8,116.6 L313.5,119.3 L314.2,122 L314.9,124.8 L315.6,127.7 L316.3,130.5 L317,133.4 L317.7,136.4 L318.4,139.3 L319.1,142.3 L319.9,145.3" class="uf" fill-opacity="0.3" stroke="none"/><path d="M291.5,127 L292.2,124.9 L292.9,122.9 L293.6,120.8 L294.3,118.8 L295,116.8 L295.7,114.8 L296.4,112.9 L297.1,111 L297.8,109.2 L298.6,107.4 L299.3,105.8 L300,104.2 L300.7,102.7 L301.4,101.4 L302.1,100.2 L302.8,99.3 L303.5,98.6 L304.2,98.2 L304.9,98.1 L305.7,98.3 L306.4,99 L307.1,100 L307.8,101.3 L308.5,102.9 L309.2,104.8 L309.9,106.9 L310.6,109.1 L311.3,111.5 L312,114 L312.8,116.6 L313.5,119.3 L314.2,122 L314.9,124.8 L315.6,127.7 L316.3,130.5 L317,133.4 L317.7,136.4 L318.4,139.3 L319.1,142.3 L319.9,145.3" class="u" stroke-width="2.6"/><text x="296" y="168" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">hyperbola</text><text x="296" y="184" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">steeper still</text></svg>
<figcaption>The more you tilt the knife, the more the curve opens.</figcaption>
</figure>

Two angles decide, both measured **from the axis**: ${\alpha}$ for the side of the cone, ${\beta}$ for the plane.

<figure class="fig" id="side">
<svg viewBox="0 0 340 236" role="img" aria-label="Side view of the cone with four cutting planes and their angles beta with the axis" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M41.9,18 L152.5,226" stroke-width="2"/><path d="M178.1,18 L67.5,226" stroke-width="2"/><path d="M110,8 L110,230" stroke-width="1.3" stroke-dasharray="5 4" stroke-opacity="0.7"/><path d="M110,190 L112.7,189.9 L115.4,189.7 L118,189.3 L120.6,188.7 L123.2,188 L125.8,187.1 L128.2,186 L130.7,184.8" stroke-width="1.5"/><text x="123" y="208" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">α</text><path d="M75.9,226 L105.1,18" class="u" stroke-width="2.4"/><path d="M105.1,18 L218,20" stroke-width="1" stroke-dasharray="2 4" stroke-opacity="0.6"/><text x="224" y="24" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">hyperbola</text><text x="224" y="40" font-size="12" text-anchor="start" fill="currentColor" stroke="none">β &lt; α</text><path d="M91.9,112 L141.9,18" class="u" stroke-width="2.4"/><path d="M141.9,18 L218,70" stroke-width="1" stroke-dasharray="2 4" stroke-opacity="0.6"/><text x="224" y="74" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">parabola</text><text x="224" y="90" font-size="12" text-anchor="start" fill="currentColor" stroke="none">β = α</text><path d="M91.9,112 L146.2,78.1" class="u" stroke-width="2.4"/><path d="M146.2,78.1 L218,120" stroke-width="1" stroke-dasharray="2 4" stroke-opacity="0.6"/><text x="224" y="124" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">ellipse</text><text x="224" y="140" font-size="12" text-anchor="start" fill="currentColor" stroke="none">α &lt; β &lt; 90°</text><path d="M91.9,112 L128.1,112" class="u" stroke-width="2.4"/><path d="M128.1,112 L218,170" stroke-width="1" stroke-dasharray="2 4" stroke-opacity="0.6"/><text x="224" y="174" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">circle</text><text x="224" y="190" font-size="12" text-anchor="start" fill="currentColor" stroke="none">β = 90°</text><circle cx="91.9" cy="112" r="4" fill="currentColor" stroke="none" stroke-width="1"/></svg>
<figcaption>The same cone from the side. Each coloured line is a plane seen edge-on.</figcaption>
</figure>

```ng-fill
id: cut-fill
title: Which cut gives which curve?
cols: The plane | Curve
row: ${\beta=90^\circ}$ | [[circle]]
row: ${\alpha<\beta<90^\circ}$ | [[ellipse]]
row: ${\beta=\alpha}$ | [[parabola]]
row: ${0\le\beta<\alpha}$ | [[hyperbola, two branches]]
```

A torch throws a **cone of light**, and the wall is the plane. Straight on: a circle. Tilted: an ellipse. When the edge of the beam runs along the wall: a parabola. Beyond that: a branch of a hyperbola, the shape a lamp shade throws on the wall beside it. That is puzzle 1.

```ng-video
id: video-cuts
title: Intro to conic sections | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=vc71xYspy5U
channel: Khan Academy India - English
note: Then take a torch to a dark wall and draw the four spots you can make.
```

```ng-mnemonic
id: mn-tilt
title: Order of the cuts
trick: **C**ut **E**very **P**aper **H**at, tilting more each time.
meaning: **C**ircle, **E**llipse, **P**arabola, **H**yperbola, from a flat cut to a steep one.
prompt: A flat cut is tilted more and more. In which order do the four conics appear?
```

**In one breath:** Flat gives a circle, along the side a parabola; an ellipse lies between, a hyperbola beyond.

## Cuts through the tip

*NCERT 10.2.2*

Push the plane until it passes through the vertex. The curve shrinks or straightens. These are the [[degenerate|degenerate-conic]] cases.

<figure class="fig" id="degen">
<svg viewBox="0 0 340 178" role="img" aria-label="Three cones cut through the tip: a point, one line, two lines" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="58" cy="18.5" rx="28.5" ry="8.4" stroke-width="1.5" stroke-opacity="0.75"/><path d="M29.8,19.8 L58,72 L86.2,19.8" stroke-width="1.5" stroke-opacity="0.75"/><ellipse cx="58" cy="125.5" rx="28.5" ry="8.4" stroke-width="1.5" stroke-opacity="0.75"/><path d="M29.8,124.2 L58,72 L86.2,124.2" stroke-width="1.5" stroke-opacity="0.75"/><path d="M12,78 L38,62 L104,66 L78,82 Z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M12,78 L38,62 L104,66 L78,82 Z" stroke-width="1.3"/><circle cx="58" cy="72" r="5" fill="currentColor" stroke="none" stroke-width="1"/><text x="58" y="154" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a point</text><text x="58" y="170" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">β &gt; α</text><ellipse cx="170" cy="18.5" rx="28.5" ry="8.4" stroke-width="1.5" stroke-opacity="0.75"/><path d="M141.8,19.8 L170,72 L198.2,19.8" stroke-width="1.5" stroke-opacity="0.75"/><ellipse cx="170" cy="125.5" rx="28.5" ry="8.4" stroke-width="1.5" stroke-opacity="0.75"/><path d="M141.8,124.2 L170,72 L198.2,124.2" stroke-width="1.5" stroke-opacity="0.75"/><path d="M144.3,129 L195.7,15" class="u" stroke-width="3"/><text x="170" y="154" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">one line</text><text x="170" y="170" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">β = α</text><ellipse cx="282" cy="18.5" rx="28.5" ry="8.4" stroke-width="1.5" stroke-opacity="0.75"/><path d="M253.8,19.8 L282,72 L310.2,19.8" stroke-width="1.5" stroke-opacity="0.75"/><ellipse cx="282" cy="125.5" rx="28.5" ry="8.4" stroke-width="1.5" stroke-opacity="0.75"/><path d="M253.8,124.2 L282,72 L310.2,124.2" stroke-width="1.5" stroke-opacity="0.75"/><path d="M266.3,132.5 L297.7,11.5" class="u" stroke-width="3"/><path d="M297.7,132.5 L266.3,11.5" class="u" stroke-width="3"/><text x="282" y="154" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">two lines</text><text x="282" y="170" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">β &lt; α</text></svg>
<figcaption>The same three tilts, now through the tip.</figcaption>
</figure>

- ${\beta>\alpha}{:}$ the plane touches only the tip, **a point**.
- ${\beta=\alpha}{:}$ it lies along the side, **one line** (a parabola that closed up).
- ${\beta<\alpha}{:}$ it cuts both halves, **two crossing lines** (a hyperbola that closed up).

```ng-explain
id: check-degen
prompt: The equation x² − y² = 0 is a conic through the tip. What does it draw? And x² + y² = 0?
lines: 2
answer: (x − y)(x + y) = 0: two crossing lines. And x² + y² = 0 only for (0, 0): a point.
```

**In one breath:** Through the tip: point, line, or two lines.

## Four rules of distance

*NCERT 10.3 to 10.6, the four definitions*

Nobody cuts a cone to find an equation. Each curve also has a rule **in the plane**, and every rule speaks of distances.

<figure class="fig" id="rules">
<svg viewBox="0 0 340 252" role="img" aria-label="Four distance rules: circle, parabola, ellipse, hyperbola, with the distances in gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="160" height="116" rx="8" stroke-opacity="0.35"/><text x="86" y="98" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">circle</text><text x="86" y="114" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">one distance, always r</text><rect x="174" y="6" width="160" height="116" rx="8" stroke-opacity="0.35"/><text x="254" y="98" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">parabola</text><text x="254" y="114" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">two distances, equal</text><rect x="6" y="130" width="160" height="116" rx="8" stroke-opacity="0.35"/><text x="86" y="222" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ellipse</text><text x="86" y="238" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">two distances, same sum</text><rect x="174" y="130" width="160" height="116" rx="8" stroke-opacity="0.35"/><text x="254" y="222" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">hyperbola</text><text x="254" y="238" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">same difference</text><ellipse cx="86" cy="48" rx="34" ry="34" class="u" stroke-width="2.4"/><path d="M86,48 L114.1,28.8" stroke="#E0B400" stroke-width="2.6"/><path d="M86,48 L63.3,73.4" stroke="#E0B400" stroke-width="2.6"/><circle cx="86" cy="48" r="4" fill="currentColor" stroke="none" stroke-width="1"/><path d="M270.2,83.1 L265.8,80.8 L261.7,78.4 L257.9,76.1 L254.4,73.7 L251.2,71.4 L248.3,69.1 L245.7,66.7 L243.5,64.4 L241.5,62 L239.8,59.7 L238.4,57.4 L237.4,55 L236.6,52.7 L236.2,50.3 L236,48 L236.2,45.7 L236.6,43.3 L237.4,41 L238.4,38.6 L239.8,36.3 L241.5,34 L243.5,31.6 L245.7,29.3 L248.3,26.9 L251.2,24.6 L254.4,22.3 L257.9,19.9 L261.7,17.6 L265.8,15.2 L270.2,12.9" class="u" stroke-width="2.4"/><path d="M227,14 L227,82" stroke-width="1.8"/><path d="M245,48 L256.2,21 L227,21" stroke="#E0B400" stroke-width="2.6"/><circle cx="245" cy="48" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="256.2" cy="21" r="3" fill="currentColor" stroke="none" stroke-width="1"/><ellipse cx="86" cy="172" rx="48" ry="34.4" class="u" stroke-width="2.4"/><path d="M52.5,172 L100,139.1 L119.5,172" stroke="#E0B400" stroke-width="2.6"/><circle cx="52.5" cy="172" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="119.5" cy="172" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="100" cy="139.1" r="3" fill="currentColor" stroke="none" stroke-width="1"/><path d="M283,206 L281.5,203.8 L280.1,201.5 L278.6,199.2 L277.3,197 L275.9,194.7 L274.6,192.4 L273.4,190.2 L272.2,187.9 L271.2,185.6 L270.2,183.3 L269.4,181.1 L268.7,178.8 L268.2,176.5 L267.9,174.3 L267.8,172 L267.9,169.7 L268.2,167.5 L268.7,165.2 L269.4,162.9 L270.2,160.7 L271.2,158.4 L272.2,156.1 L273.4,153.8 L274.6,151.6 L275.9,149.3 L277.3,147 L278.6,144.8 L280.1,142.5 L281.5,140.2 L283,138" class="u" stroke-width="2.4"/><path d="M225,206 L226.5,203.8 L227.9,201.5 L229.4,199.2 L230.7,197 L232.1,194.7 L233.4,192.4 L234.6,190.2 L235.8,187.9 L236.8,185.6 L237.8,183.3 L238.6,181.1 L239.3,178.8 L239.8,176.5 L240.1,174.3 L240.2,172 L240.1,169.7 L239.8,167.5 L239.3,165.2 L238.6,162.9 L237.8,160.7 L236.8,158.4 L235.8,156.1 L234.6,153.8 L233.4,151.6 L232.1,149.3 L230.7,147 L229.4,144.8 L227.9,142.5 L226.5,140.2 L225,138" class="u" stroke-width="2.4"/><path d="M231,172 L276.1,149 L277,172" stroke="#E0B400" stroke-width="2.6"/><circle cx="231" cy="172" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="277" cy="172" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="276.1" cy="149" r="3" fill="currentColor" stroke="none" stroke-width="1"/></svg>
<figcaption>Gold: the distances. Each rule says what stays the same.</figcaption>
</figure>

The fixed point of such a rule is called a [[focus|focus-of-a-conic]] (plural *foci*). Why the cut of the cone and the rule give the same curve is a lovely story with two balls: see **Sheets**.

```ng-explain
id: check-rules
prompt: A point moves so that (a) it is always 6 from A; (b) its distances from A and B add up to 12; (c) it is as far from A as from a road. Name the three curves.
lines: 2
answer: (a) circle, (b) ellipse if AB is shorter than 12, (c) parabola.
```

**In one breath:** Same distance, equal distances, same sum, same difference.

## Circle: always r away

*NCERT 10.3, Example 1, 2*

A [[circle]] is the set of all points at the distance r from the centre ${C(h,k)}.$ Write that with the distance formula and square it.

<figure class="fig" id="circle">
<svg viewBox="0 0 332 312" role="img" aria-label="Circle with centre C (4, 3) and radius 5; from C to P (7, 7) the steps are 3 across and 4 up" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,231 L326,231" stroke-width="1.4" stroke-opacity="0.7"/><path d="M320.9,227.9 L326,231 L320.9,234.1" stroke-width="1.4" stroke-opacity="0.7"/><path d="M71,306 L71,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M67.9,11.1 L71,6 L74.1,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="324" y="224" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="64" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><ellipse cx="171" cy="156" rx="125" ry="125" class="u" stroke-width="2.6"/><path d="M171,156 L246,156 L246,56" stroke-width="1.6" stroke-dasharray="4 4"/><path d="M171,156 L246,56" stroke="#E0B400" stroke-width="3.2"/><path d="M271,228 L271,234" stroke-width="1.5"/><text x="271" y="247" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">8</text><path d="M68,81 L74,81" stroke-width="1.5"/><text x="65" y="85" font-size="12" text-anchor="end" fill="currentColor" stroke="none">6</text><circle cx="171" cy="156" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="246" cy="56" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="165" y="172" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">C (4, 3)</text><text x="254" y="52" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P (x, y)</text><text x="208.5" y="173" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x − 4</text><text x="252" y="117.5" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">y − 3</text><text x="198.5" y="98" font-size="15" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">5</text></svg>
<figcaption>3 across, 4 up, so 5 away. The circle through O comes back later.</figcaption>
</figure>

:::formula Circle with centre and radius
$$(x-h)^2+(y-k)^2=r^2$$
centre ${(h,k)}{;}$ for the origin ${x^2+y^2=r^2}$
:::

In the drawing: ${(x-4)^2+(y-3)^2=25}.$

:::tip Signs turn round
${(x+3)^2+(y-2)^2=16}$ has its centre at ${(-3,2)}$ and the radius 4, **not** 16.
:::

```ng-explain
id: check-circle
prompt: Write the circle with centre (−2, 5) and radius √7. Then the circle with centre (1, 1) that passes through (4, 5).
lines: 2
answer: (x + 2)² + (y − 5)² = 7. Second: r = √(9 + 16) = 5, so (x − 1)² + (y − 1)² = 25.
```

**In one breath:** Pythagoras from the centre to the point.

## Reading a circle backwards

*NCERT Example 3 · Exercise 10.1, Q 6 to 9*

Multiplied out, a circle hides its centre: ${x^2+y^2-8x-6y=0}.$ [[Completing the square|completing-the-square]] brings it back.

:::skeleton Centre and radius (2 marks)
$$\begin{aligned}(x^2-8x+16)&\\+(y^2-6y+9)&=16+9\quad[1]\end{aligned}$$
$$(x-4)^2+(y-3)^2=25$$
Centre ${(4,3)}{,}$ radius 5 [1]
:::

**Halve, square, add on both sides.** If ${x^2}$ and ${y^2}$ carry a number, such as ${2x^2+2y^2-x=0}{,}$ divide by it first.

:::tip Not every such equation is a circle
${x^2+y^2+2x+2=0}$ becomes ${(x+1)^2+y^2=-1}.$ No point can do that.
:::

```ng-video
id: video-circle
title: Features of a circle from its standard equation | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=5PMDvVeLhEQ
channel: Khan Academy India - English
note: Then read centre and radius of (x + 1)² + (y − 6)² = 10 and draw the circle.
```

```ng-numerical
id: num-radius
title: Radius from the long form
question: Find the radius of the circle x² + y² − {{2*h}}x − {{2*k}}y − {{c}} = 0.
var: h | 1 | 5 | 1
var: k | 1 | 5 | 1
var: c | 1 | 12 | 1
answer: sqrt(h^2+k^2+c)
unit: units
dp: 2
tol: 1
step: Centre: half of each, ({{h}}, {{k}})
step: Right side: {{c}} + {{h^2}} + {{k^2}} = {{h^2+k^2+c}}
step: Radius = √{{h^2+k^2+c}} = **{{sqrt(h^2+k^2+c):2}}**
```

**In one breath:** Halve, square, add on both sides; then read.

## Inside, on or outside?

*NCERT Exercise 10.1, Q 15*

Put the point into the left side and compare with ${r^2}.$

For ${(x-4)^2+(y-3)^2=25}{:}$

- ${(8,5)}{:}$ ${16+4=20}{,}$ less than 25: **inside**
- ${(1,-1)}{:}$ ${9+16=25}{:}$ **on the circle**
- ${(0,8)}{:}$ ${16+25=41}{,}$ more than 25: **outside**

No square root is needed.

```ng-explain
id: check-inside
prompt: Does (−2, 4) lie inside, on or outside x² + y² = 20? And (3.5, −3)?
lines: 2
answer: 4 + 16 = 20: on the circle. 12.25 + 9 = 21.25: outside.
```

**In one breath:** Less is inside, equal is on, more is outside.

## A circle from three facts

*NCERT Example 4 · Exercise 10.1, Q 10 to 12*

Three unknowns, h, k and r, need three facts. Two points on the circle are equally far from the centre, so r drops out.

:::skeleton Two points and a line for the centre (3 marks)
Through ${(5,5)}$ and ${(6,4)}{,}$ centre on ${x+3y=5}$

Equal distances from ${(h,k)}{:}$
$$\begin{aligned}(5-h)^2&+(5-k)^2\\=(6-h)^2&+(4-k)^2\end{aligned}$$
${h-k=1}$ [1]

Centre on the line: ${h+3k=5}{,}$ so ${h=2,\ k=1}$ [1]

${r^2=9+16=25}$
$$\boxed{(x-2)^2+(y-1)^2=25}\quad[1]$$
:::

The squares of h and k cancel **every time**: the condition is a line, the perpendicular bisector of the two points.

```ng-explain
id: check-three
prompt: A circle of radius 5 has its centre on the x-axis and passes through (2, 4). Find both circles.
lines: 3
answer: (2 − h)² + 16 = 25, so 2 − h = ±3 and h = −1 or 5. Circles: (x + 1)² + y² = 25 and (x − 5)² + y² = 25.
```

**In one breath:** Two points give a line for the centre.

## Circles and the axes

*NCERT Exercise 10.1, Q 13*

<figure class="fig" id="inter">
<svg viewBox="0 0 332 312" role="img" aria-label="The circle through the origin with intercepts 8 and 6; the chord from (8, 0) to (0, 6) is a diameter" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,231 L326,231" stroke-width="1.4" stroke-opacity="0.7"/><path d="M320.9,227.9 L326,231 L320.9,234.1" stroke-width="1.4" stroke-opacity="0.7"/><path d="M71,306 L71,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M67.9,11.1 L71,6 L74.1,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="324" y="224" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="64" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><ellipse cx="171" cy="156" rx="125" ry="125" class="u" stroke-width="2.6"/><path d="M71,81 L271,231" stroke="#E0B400" stroke-width="3.2"/><path d="M171,156 L171,231" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M171,156 L71,156" stroke-width="1.5" stroke-dasharray="4 4"/><circle cx="171" cy="156" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="71" cy="231" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="271" cy="231" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="71" cy="81" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="178" y="149" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">C</text><text x="283" y="248" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">8</text><text x="57" y="85" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><text x="62" y="247" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">O</text><text x="171" y="247" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="63" y="160" font-size="12" text-anchor="end" fill="currentColor" stroke="none">3</text></svg>
<figcaption>A right angle at O makes the chord a diameter.</figcaption>
</figure>

A circle through O cuts off 8 and 6 on the axes. The angle at O is 90°, so the chord from ${(8,0)}$ to ${(0,6)}$ is a **diameter**: centre in its middle ${(4,3)}{,}$ radius 5. In general, with intercepts a and b: ${x^2+y^2-ax-by=0}.$

<figure class="fig" id="touch">
<svg viewBox="0 0 337 222" role="img" aria-label="Three circles: one touches the x-axis, one the y-axis, one both" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,191 L331,191" stroke-width="1.4" stroke-opacity="0.7"/><path d="M325.9,187.9 L331,191 L325.9,194.1" stroke-width="1.4" stroke-opacity="0.7"/><path d="M31,216 L31,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M27.9,11.1 L31,6 L34.1,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="329" y="184" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="24" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><ellipse cx="81" cy="141" rx="50" ry="50" class="u" stroke-width="2.6"/><ellipse cx="231" cy="116" rx="75" ry="75" class="u" stroke-width="2.6"/><path d="M81,141 L81,191" stroke="#E0B400" stroke-width="3"/><path d="M81,141 L31,141" stroke="#E0B400" stroke-width="3"/><path d="M231,116 L231,191" stroke="#E0B400" stroke-width="3"/><circle cx="81" cy="141" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="231" cy="116" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="87" y="133" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">(2, 2)</text><text x="231" y="106" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">(8, 3)</text><text x="239" y="157.5" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">r = 3</text><text x="231" y="208" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="81" y="208" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text></svg>
<figcaption>Touching means: the distance of the centre from the axis is the radius.</figcaption>
</figure>

Touching the x-axis: ${r=|k|}.$ The y-axis: ${r=|h|}.$ Both: ${r=|h|=|k|}.$

```ng-explain
id: check-axes
prompt: Write the circle through the origin that cuts off 10 on the x-axis and 24 on the y-axis. Then a circle of radius 2 that touches both axes in the second quadrant.
lines: 3
answer: x² + y² − 10x − 24y = 0, centre (5, 12), r = 13. Second: centre (−2, 2), so (x + 2)² + (y − 2)² = 4.
```

**In one breath:** Right angle at O gives a diameter; touching gives r.

## Parabola: point against line

*NCERT 10.4*

Fix a point F, the focus, and a line, the [[directrix]]. Collect all points that are **as far from F as from the line**. They form a [[parabola]].

```ng-steps
id: parsteps
title: A parabola, point by point
svg:
<svg viewBox="0 0 322 346.8" role="img" aria-label="A parabola built point by point from a focus F and a line l" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><path d="M55.6,337.7 L55.6,9.1" stroke-width="2.4"/><circle cx="117.6" cy="173.4" r="5" fill="currentColor" stroke="none" stroke-width="1"/><text x="126.6" y="189.4" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F</text><text x="49.6" y="326.2" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">line l</text></g><g data-step="2"><path d="M55.6,173.4 L117.6,173.4" stroke="#E0B400" stroke-width="3"/><circle cx="86.6" cy="173.4" r="4.5" fill="currentColor" stroke="none" stroke-width="1"/><text x="77.6" y="190.4" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">O</text></g><g data-step="3"><path d="M117.6,173.4 L117.6,111.4 L55.6,111.4" stroke="#E0B400" stroke-width="3"/><path d="M117.6,173.4 L117.6,235.4 L55.6,235.4" stroke="#E0B400" stroke-width="3"/><circle cx="117.6" cy="111.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="117.6" cy="235.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="86.6" y="104.4" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="124.6" y="146.4" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">2</text></g><g data-step="4"><path d="M117.6,173.4 L210.6,49.4 L55.6,49.4" stroke="#E0B400" stroke-width="3"/><circle cx="210.6" cy="49.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="133.1" y="42.4" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="176.3" y="121.4" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">5</text><text x="219.6" y="57.4" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P</text></g><g data-step="5"><path d="M296.2,334.6 L282.4,329.2 L269.2,323.9 L256.3,318.5 L244,313.1 L232.1,307.7 L220.7,302.4 L209.8,297 L199.3,291.6 L189.3,286.2 L179.7,280.9 L170.7,275.5 L162,270.1 L153.9,264.7 L146.2,259.4 L139,254 L132.2,248.6 L126,243.3 L120.1,237.9 L114.8,232.5 L109.9,227.1 L105.5,221.8 L101.5,216.4 L98,211 L95,205.6 L92.4,200.3 L90.3,194.9 L88.7,189.5 L87.5,184.1 L86.8,178.8 L86.6,173.4 L86.8,168 L87.5,162.7 L88.7,157.3 L90.3,151.9 L92.4,146.5 L95,141.2 L98,135.8 L101.5,130.4 L105.5,125 L109.9,119.7 L114.8,114.3 L120.1,108.9 L126,103.5 L132.2,98.2 L139,92.8 L146.2,87.4 L153.9,82.1 L162,76.7 L170.7,71.3 L179.7,65.9 L189.3,60.6 L199.3,55.2 L209.8,49.8 L220.7,44.4 L232.1,39.1 L244,33.7 L256.3,28.3 L269.2,22.9 L282.4,17.6 L296.2,12.2" class="u" stroke-width="2.8"/></g></svg>
step: A point F and a line l, 2 apart.
step: The first point is easy: **halfway**, at O. It is called the vertex.
step: Above and below F: 2 to F, 2 to the line.
step: Further out: P is **5** from F and **5** from the line. Remember the triangle 3, 4, 5.
step: Join them. The curve opens away from the line and never closes.
```

The line through F at a right angle to the directrix is the **axis**. The curve is its own mirror image in it.

```ng-video
id: video-focus
title: Focus and directrix introduction | Conic sections | Algebra II | Khan Academy
youtube: https://www.youtube.com/watch?v=pe8Dm_FUpdU
channel: Khan Academy
note: Then draw a line and a point 4 cm away, and find seven points of the parabola with ruler and compass.
```

```ng-draw
id: draw-parabola
title: Build the parabola from F and the line
svg: ref: notes#parsteps
time: 5
```

```ng-explain
id: check-parabola
prompt: The focus is 6 cm from the directrix. How far is the vertex from each? How long is the curve's width straight across the focus?
lines: 2
answer: 3 cm from each. At the focus a point is 6 cm from the line, so 6 cm from F, above and below: 12 cm wide.
```

**In one breath:** As far from the focus as from the line.

## The equation y² = 4ax

*NCERT 10.4.1, Example 5*

Put the vertex at O and the axis along x. Call the distance from O to the focus **a**. Then ${F(a,0)}{,}$ and the directrix is ${x=-a}.$

```ng-figure
id: parts
title: The parts of a parabola
svg:
<svg viewBox="0 0 330 312" role="img" aria-label="The parabola y squared equals 4x with focus F (1, 0), directrix x = −1, vertex O and the latus rectum" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,156 L324,156" stroke-width="1.4" stroke-opacity="0.7"/><path d="M318.9,152.9 L324,156 L318.9,159.1" stroke-width="1.4" stroke-opacity="0.7"/><path d="M90,306 L90,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M86.9,11.1 L90,6 L93.1,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="322" y="149" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="83" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M60,303 L60,9" stroke-width="2.2"/><path d="M270.1,303 L258.3,298.1 L246.9,293.2 L235.9,288.3 L225.3,283.4 L215.1,278.5 L205.2,273.6 L195.8,268.7 L186.8,263.8 L178.2,258.9 L170,254 L162.2,249.1 L154.8,244.2 L147.8,239.3 L141.2,234.4 L135,229.5 L129.2,224.6 L123.8,219.7 L118.8,214.8 L114.2,209.9 L110,205 L106.2,200.1 L102.8,195.2 L99.8,190.3 L97.2,185.4 L95,180.5 L93.2,175.6 L91.8,170.7 L90.8,165.8 L90.2,160.9 L90,156 L90.2,151.1 L90.8,146.2 L91.8,141.3 L93.2,136.4 L95,131.5 L97.2,126.6 L99.8,121.7 L102.8,116.8 L106.2,111.9 L110,107 L114.2,102.1 L118.8,97.2 L123.8,92.3 L129.2,87.4 L135,82.5 L141.2,77.6 L147.8,72.7 L154.8,67.8 L162.2,62.9 L170,58 L178.2,53.1 L186.8,48.2 L195.8,43.3 L205.2,38.4 L215.1,33.5 L225.3,28.6 L235.9,23.7 L246.9,18.8 L258.3,13.9 L270.1,9" class="u" stroke-width="2.8"/><path d="M120,216 L120,96" stroke-width="2.6"/><path d="M120,156 L210,36 L60,36" stroke="#E0B400" stroke-width="3"/><circle cx="120" cy="156" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="210" cy="36" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="90" cy="156" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="127" y="172" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F (1, 0)</text><text x="218" y="50" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P (x, y)</text><text x="53" y="41" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">B</text><text x="54" y="265" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">x = −1</text></svg>
caption: Here a = 1, so y² = 4x.
part: 135, 36 | Two equal distances | PF = PB for every point of the curve.
part: 60, 232 | Directrix x = −a | The line of the rule. It never meets the curve.
part: 90, 156 | Vertex | Halfway between focus and directrix.
part: 120, 204 | Latus rectum | Straight across the focus, 4a long.
part: 272, 156 | Axis | The mirror line of the curve.
```

Write PF = PB and square. The terms ${x^2}{,}$ ${a^2}$ and ${y^2}$ behave well:

$$\begin{aligned}(x-a)^2+y^2&=(x+a)^2\\y^2&=4ax\end{aligned}$$

:::formula Parabola, opening to the right
$$y^2=4ax\qquad(a>0)$$
focus ${(a,0)}{,}$ directrix ${x=-a}$
:::

${4a}$ is **one** number: the one in front of x. For ${y^2=10x}$ it is 10, so ${a=2.5}.$

```ng-derive
id: derive-parabola
title: Derive the equation of a parabola
prompt: The focus is F(a, 0) with a > 0, the directrix is x = −a. Derive the equation of the parabola. Show also that every point of y² = 4ax obeys the rule.
time: 6
check: Sketch with F, directrix, P(x, y) and the foot B(−a, y) | 1
check: PF = PB written with the distance formula | 1
check: Squared and multiplied out | 1
check: y² = 4ax | 1
check: The way back: PF² = (x − a)² + 4ax = (x + a)² = PB² | 1
```

```ng-graph
id: graph-parabola
title: Move the focus
x: x (to the right) | -1 | 10
y: y (height) | -8 | 8
curve: upper half | 2*sqrt(a*x)
curve: lower half | -2*sqrt(a*x)
slider: a | $a$ | 0.25 | 3 | 0.25 | 1
preset: y² = 4x | a=1
preset: y² = 10x | a=2.5
note: The further the focus is from the vertex, the wider the curve opens.
```

**In one breath:** The number in front of x is 4a.

## Four ways to open

*NCERT 10.4.1, observations*

<figure class="fig" id="four">
<svg viewBox="0 0 340 130" role="img" aria-label="Four parabolas: opening right, left, up and down, with focus and directrix" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,48 L82,48" stroke-width="1.1" stroke-opacity="0.6"/><path d="M78.6,45.9 L82,48 L78.6,50.1" stroke-width="1.1" stroke-opacity="0.6"/><path d="M44,88 L44,8" stroke-width="1.1" stroke-opacity="0.6"/><path d="M41.9,11.4 L44,8 L46.1,11.4" stroke-width="1.1" stroke-opacity="0.6"/><path d="M73.2,80.4 L69.4,78.2 L65.9,76.1 L62.7,73.9 L59.7,71.8 L57,69.6 L54.5,67.4 L52.3,65.3 L50.4,63.1 L48.7,61 L47.2,58.8 L46.1,56.6 L45.2,54.5 L44.5,52.3 L44.1,50.2 L44,48 L44.1,45.8 L44.5,43.7 L45.2,41.5 L46.1,39.4 L47.2,37.2 L48.7,35 L50.4,32.9 L52.3,30.7 L54.5,28.6 L57,26.4 L59.7,24.2 L62.7,22.1 L65.9,19.9 L69.4,17.8 L73.2,15.6" class="u" stroke-width="2.6"/><path d="M35,80.4 L35,15.6" stroke-width="1.6" stroke-dasharray="4 3"/><circle cx="53" cy="48" r="3.5" fill="currentColor" stroke="none" stroke-width="1"/><text x="44" y="106" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">y² = 4ax</text><text x="44" y="122" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">F (a, 0)</text><path d="M90,48 L166,48" stroke-width="1.1" stroke-opacity="0.6"/><path d="M162.6,45.9 L166,48 L162.6,50.1" stroke-width="1.1" stroke-opacity="0.6"/><path d="M128,88 L128,8" stroke-width="1.1" stroke-opacity="0.6"/><path d="M125.9,11.4 L128,8 L130.1,11.4" stroke-width="1.1" stroke-opacity="0.6"/><path d="M98.8,80.4 L102.6,78.2 L106.1,76.1 L109.3,73.9 L112.3,71.8 L115,69.6 L117.5,67.4 L119.7,65.3 L121.6,63.1 L123.3,61 L124.8,58.8 L125.9,56.6 L126.8,54.5 L127.5,52.3 L127.9,50.2 L128,48 L127.9,45.8 L127.5,43.7 L126.8,41.5 L125.9,39.4 L124.8,37.2 L123.3,35 L121.6,32.9 L119.7,30.7 L117.5,28.6 L115,26.4 L112.3,24.2 L109.3,22.1 L106.1,19.9 L102.6,17.8 L98.8,15.6" class="u" stroke-width="2.6"/><path d="M137,80.4 L137,15.6" stroke-width="1.6" stroke-dasharray="4 3"/><circle cx="119" cy="48" r="3.5" fill="currentColor" stroke="none" stroke-width="1"/><text x="128" y="106" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">y² = −4ax</text><text x="128" y="122" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">F (−a, 0)</text><path d="M174,48 L250,48" stroke-width="1.1" stroke-opacity="0.6"/><path d="M246.6,45.9 L250,48 L246.6,50.1" stroke-width="1.1" stroke-opacity="0.6"/><path d="M212,88 L212,8" stroke-width="1.1" stroke-opacity="0.6"/><path d="M209.9,11.4 L212,8 L214.1,11.4" stroke-width="1.1" stroke-opacity="0.6"/><path d="M179.6,18.8 L181.8,22.6 L183.9,26.1 L186.1,29.3 L188.2,32.3 L190.4,35 L192.6,37.5 L194.7,39.7 L196.9,41.6 L199,43.3 L201.2,44.8 L203.4,45.9 L205.5,46.8 L207.7,47.5 L209.8,47.9 L212,48 L214.2,47.9 L216.3,47.5 L218.5,46.8 L220.6,45.9 L222.8,44.8 L225,43.3 L227.1,41.6 L229.3,39.7 L231.4,37.5 L233.6,35 L235.8,32.3 L237.9,29.3 L240.1,26.1 L242.2,22.6 L244.4,18.8" class="u" stroke-width="2.6"/><path d="M179.6,57 L244.4,57" stroke-width="1.6" stroke-dasharray="4 3"/><circle cx="212" cy="39" r="3.5" fill="currentColor" stroke="none" stroke-width="1"/><text x="212" y="106" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x² = 4ay</text><text x="212" y="122" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">F (0, a)</text><path d="M258,48 L334,48" stroke-width="1.1" stroke-opacity="0.6"/><path d="M330.6,45.9 L334,48 L330.6,50.1" stroke-width="1.1" stroke-opacity="0.6"/><path d="M296,88 L296,8" stroke-width="1.1" stroke-opacity="0.6"/><path d="M293.9,11.4 L296,8 L298.1,11.4" stroke-width="1.1" stroke-opacity="0.6"/><path d="M263.6,77.2 L265.8,73.4 L267.9,69.9 L270.1,66.7 L272.2,63.7 L274.4,61 L276.6,58.5 L278.7,56.3 L280.9,54.4 L283,52.7 L285.2,51.2 L287.4,50.1 L289.5,49.2 L291.7,48.5 L293.8,48.1 L296,48 L298.2,48.1 L300.3,48.5 L302.5,49.2 L304.6,50.1 L306.8,51.2 L309,52.7 L311.1,54.4 L313.3,56.3 L315.4,58.5 L317.6,61 L319.8,63.7 L321.9,66.7 L324.1,69.9 L326.2,73.4 L328.4,77.2" class="u" stroke-width="2.6"/><path d="M263.6,39 L328.4,39" stroke-width="1.6" stroke-dasharray="4 3"/><circle cx="296" cy="57" r="3.5" fill="currentColor" stroke="none" stroke-width="1"/><text x="296" y="106" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x² = −4ay</text><text x="296" y="122" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">F (0, −a)</text></svg>
<figcaption>Dot: focus. Dashed: directrix. They always lie on opposite sides of O.</figcaption>
</figure>

Two looks settle it. **Which letter is single?** The curve opens along that axis. **Which sign?** Plus: in the positive direction. Minus: the other way.

```ng-mnemonic
id: mn-single
title: Which way does it open?
trick: The **lonely** letter shows the **way**.
meaning: The letter **without** a square names the axis; its sign names the direction. In x² = −8y the lonely y has a minus: downwards.
prompt: How do you see from the equation of a parabola which way it opens?
```

```ng-fill
id: four-fill
title: Read the parabola
cols: Equation | Focus, directrix
row: ${y^2=20x}$ | [[(5, 0), x = −5]]
row: ${y^2=-6x}$ | [[(−1.5, 0), x = 1.5]]
row: ${x^2=12y}$ | [[(0, 3), y = −3]]
row: ${x^2=-y}$ | [[(0, −¼), y = ¼]]
```

**In one breath:** The single letter names the axis, its sign the direction.

## The width at the focus

*NCERT 10.4.2*

The chord through the focus at a right angle to the axis is the [[latus rectum|latus-rectum]]. Its end is **2a** from the directrix, so also 2a from F. Above and below together:

:::formula Latus rectum of a parabola
$$4a$$
the number in front of the single letter
:::

Use it for sketching: for ${y^2=20x}$ go to the focus ${(5,0)}{,}$ then 10 up and 10 down. Three points, one good curve.

```ng-explain
id: check-latus
prompt: Find the ends and the length of the latus rectum of x² = −12y. Then the area of the triangle that joins them to the vertex.
lines: 3
answer: a = 3, focus (0, −3), ends (6, −3) and (−6, −3), length 12. Area = ½ × 12 × 3 = 18.
```

**In one breath:** Across the focus, 2a to each side.

## Find the parabola

*NCERT Example 6 to 8 · Exercise 10.2, Q 7 to 12*

Sketch first: the sketch picks one of the four forms. Then one number is missing, a.

:::skeleton Vertex O, symmetric about the y-axis, through (3, −6) (3 marks)
The point lies **below**, so it opens downwards: ${x^2=-4ay}$ [1]

Put in: ${9=24a}{,}$ so ${4a=\dfrac32}$ [1]
$$\boxed{x^2=-\tfrac32\,y}\quad[1]$$
Test: ${-\frac32\cdot(-6)=9}$
:::

Given focus ${(0,-3)}$ and directrix ${y=3}{?}$ The focus lies below: ${x^2=-12y}.$

```ng-explain
id: check-find-par
prompt: Find the parabola with vertex O that passes through (−2, 6) and has its axis along the x-axis.
lines: 2
answer: It opens to the left: y² = −4ax. 36 = 8a, so 4a = 18 and y² = −18x.
```

**In one breath:** Sketch, choose the form, find a.

## Why a dish collects

*NCERT Example 17 · Miscellaneous Exercise, Q 1*

Rays that come in **parallel to the axis** are all thrown to one point, the focus. And all of them have travelled equally far, so the waves arrive in step. The reason is the rule itself: as far from F as from the line (**Sheets**).

<figure class="fig" id="dish">
<svg viewBox="0 0 346.4 329.6" role="img" aria-label="A dish 60 cm wide and 9 cm deep: parallel rays meet at the focus F, 25 cm from the middle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M129.8,297.8 L125.8,290.9 L121.9,284 L118.3,277.1 L114.9,270.2 L111.7,263.3 L108.7,256.4 L105.9,249.5 L103.3,242.6 L100.9,235.7 L98.8,228.8 L96.8,221.9 L95,215 L93.5,208.1 L92.1,201.2 L91,194.3 L90.1,187.4 L89.3,180.5 L88.8,173.6 L88.5,166.7 L88.4,159.8 L88.5,152.9 L88.8,146 L89.3,139.1 L90.1,132.2 L91,125.3 L92.1,118.4 L93.5,111.5 L95,104.6 L96.8,97.7 L98.8,90.8 L100.9,83.9 L103.3,77 L105.9,70.1 L108.7,63.2 L111.7,56.3 L114.9,49.4 L118.3,42.5 L121.9,35.6 L125.8,28.7 L129.8,21.8" class="u" stroke-width="3.4"/><path d="M88.4,159.8 L254,159.8" stroke-width="1.2" stroke-dasharray="6 4" stroke-opacity="0.6"/><path d="M290.8,274.8 L181.6,274.8" stroke="#E0B400" stroke-width="2"/><path d="M187.5,278.5 L181.6,274.8 L187.5,271.1" stroke="#E0B400" stroke-width="2"/><path d="M181.6,274.8 L117.2,274.8 L203.4,159.8" stroke="#E0B400" stroke-width="2"/><path d="M290.8,224.2 L161.8,224.2" stroke="#E0B400" stroke-width="2"/><path d="M167.8,227.9 L161.8,224.2 L167.8,220.5" stroke="#E0B400" stroke-width="2"/><path d="M161.8,224.2 L97.4,224.2 L203.4,159.8" stroke="#E0B400" stroke-width="2"/><path d="M290.8,95.4 L161.8,95.4" stroke="#E0B400" stroke-width="2"/><path d="M167.8,99.1 L161.8,95.4 L167.8,91.7" stroke="#E0B400" stroke-width="2"/><path d="M161.8,95.4 L97.4,95.4 L203.4,159.8" stroke="#E0B400" stroke-width="2"/><path d="M290.8,44.8 L181.6,44.8" stroke="#E0B400" stroke-width="2"/><path d="M187.5,48.5 L181.6,44.8 L187.5,41.1" stroke="#E0B400" stroke-width="2"/><path d="M181.6,44.8 L117.2,44.8 L203.4,159.8" stroke="#E0B400" stroke-width="2"/><circle cx="203.4" cy="159.8" r="5" fill="currentColor" stroke="none" stroke-width="1"/><text x="212.4" y="151.8" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F</text><path d="M129.8,297.8 L129.8,21.8" stroke-width="1.2" stroke-dasharray="3 4" stroke-opacity="0.7"/><text x="137.8" y="19.8" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">60 cm wide</text><text x="96.4" y="315.8" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">9 cm deep</text><text x="79.4" y="164.8" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">O</text></svg>
<figcaption>The receiver of a dish sits at the focus.</figcaption>
</figure>

:::skeleton Where to put the receiver (3 marks)
Vertex at O, axis along x: ${y^2=4ax}$ [1]

The rim point is ${(9,30)}{:}$ half the width! [1]
$$900=36a,\quad\boxed{a=25\text{ cm}}\quad[1]$$
:::

Puzzle 3: 25 cm from the deepest point, well outside the dish. Backwards it works too: a bulb at the focus gives a parallel beam, as in a headlight or a dentist's lamp.

:::tip Half the width
The rim is at ${y=30}{,}$ not 60. This slip makes the answer four times too big.
:::

```ng-numerical
id: num-dish
title: Focus of a dish
question: A dish is {{w}} cm wide and {{d}} cm deep. How far from its deepest point is the focus?
var: w | 40 | 120 | 10
var: d | 5 | 20 | 1
answer: w^2/(16*d)
unit: cm
dp: 1
tol: 1
step: Rim point: x = {{d}}, y = {{w/2}}
step: y² = 4ax: {{w^2/4}} = 4a × {{d}}
step: a = {{w^2/4}} ÷ {{4*d}} = **{{w^2/(16*d):1}} cm**
```

**In one breath:** Parallel in, focus out; use half the width.

## Arches, beams and cables

*NCERT Example 18 · Miscellaneous Exercise, Q 2, 3*

<figure class="fig" id="arch">
<svg viewBox="0 0 328.8 262.8" role="img" aria-label="A parabolic arch 12 m wide and 9 m high; 4 m below the top it is 8 m wide" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,230.4 L322.8,230.4" stroke-width="2"/><path d="M6,32.4 L322.8,32.4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M317.7,29.3 L322.8,32.4 L317.7,35.5" stroke-width="1.4" stroke-opacity="0.7"/><path d="M164.4,256.8 L164.4,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M161.3,11.1 L164.4,6 L167.5,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="318.4" y="25.4" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="157.4" y="16.2" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M32.4,230.4 L37.7,214.9 L43,200 L48.2,185.7 L53.5,172.1 L58.8,159.1 L64.1,146.8 L69.4,135 L74.6,124 L79.9,113.5 L85.2,103.7 L90.5,94.5 L95.8,85.9 L101,78 L106.3,70.7 L111.6,64.1 L116.9,58.1 L122.2,52.7 L127.4,47.9 L132.7,43.8 L138,40.3 L143.3,37.5 L148.6,35.3 L153.8,33.7 L159.1,32.7 L164.4,32.4 L169.7,32.7 L175,33.7 L180.2,35.3 L185.5,37.5 L190.8,40.3 L196.1,43.8 L201.4,47.9 L206.6,52.7 L211.9,58.1 L217.2,64.1 L222.5,70.7 L227.8,78 L233,85.9 L238.3,94.5 L243.6,103.7 L248.9,113.5 L254.2,124 L259.4,135 L264.7,146.8 L270,159.1 L275.3,172.1 L280.6,185.7 L285.8,200 L291.1,214.9 L296.4,230.4" class="u" stroke-width="3.2"/><path d="M76.4,120.4 L252.4,120.4" stroke="#E0B400" stroke-width="3.2"/><path d="M76.4,120.4 L76.4,230.4" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M252.4,120.4 L252.4,230.4" stroke-width="1.4" stroke-dasharray="4 4"/><circle cx="252.4" cy="120.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="296.4" cy="230.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="261.4" y="117.4" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">(4, −4)</text><text x="288.4" y="249.4" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">(6, −9)</text><text x="206.2" y="112.4" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">how wide?</text><text x="160.4" y="249.4" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">12 m</text></svg>
<figcaption>Put the origin at the top: then x² = −4ay.</figcaption>
</figure>

An arch is 12 m wide and 9 m high. How wide is it 4 m below the top?

${(6,-9)}$ lies on ${x^2=-4ay}{:}$ ${36=36a}{,}$ so ${a=1}$ and ${x^2=-4y}.$ At ${y=-4}{:}$ ${x=\pm4}.$ It is **8 m** wide.

A bent beam or the cable of a loaded bridge is the same curve upside down. Put the origin at the lowest point, and **watch the units**: a beam sags by centimetres over metres.

```ng-explain
id: check-cable
prompt: The cable of a bridge hangs as a parabola between two towers 60 m apart. In the middle it is 4 m above the road, at the towers 22 m. How long is the hanger 10 m from the middle?
lines: 4
answer: Origin at the lowest point: x² = 4ay. 900 = 4a × 18, so 4a = 50. At x = 10: y = 2. The hanger is 4 + 2 = 6 m long.
```

**In one breath:** Origin at the vertex, one known point, then ask.

## A triangle in a parabola

*NCERT Miscellaneous Exercise, Q 6, 8*

<figure class="fig" id="equi">
<svg viewBox="0 0 318.6 348" role="img" aria-label="An equilateral triangle in the parabola y squared equals 4x with one corner at the vertex" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,174 L312.6,174" stroke-width="1.4" stroke-opacity="0.7"/><path d="M307.5,170.9 L312.6,174 L307.5,177.1" stroke-width="1.4" stroke-opacity="0.7"/><path d="M31.2,342 L31.2,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M28.1,11.1 L31.2,6 L34.3,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="310.6" y="167" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="24.2" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M303.4,325.2 L285.5,320.2 L268.3,315.1 L251.6,310.1 L235.6,305 L220.2,300 L205.4,295 L191.2,289.9 L177.6,284.9 L164.6,279.8 L152.2,274.8 L140.4,269.8 L129.2,264.7 L118.6,259.7 L108.6,254.6 L99.2,249.6 L90.5,244.6 L82.3,239.5 L74.7,234.5 L67.8,229.4 L61.4,224.4 L55.7,219.4 L50.6,214.3 L46,209.3 L42.1,204.2 L38.8,199.2 L36,194.2 L33.9,189.1 L32.4,184.1 L31.5,179 L31.2,174 L31.5,169 L32.4,163.9 L33.9,158.9 L36,153.8 L38.8,148.8 L42.1,143.8 L46,138.7 L50.6,133.7 L55.7,128.6 L61.4,123.6 L67.8,118.6 L74.7,113.5 L82.3,108.5 L90.5,103.4 L99.2,98.4 L108.6,93.4 L118.6,88.3 L129.2,83.3 L140.4,78.2 L152.2,73.2 L164.6,68.2 L177.6,63.1 L191.2,58.1 L205.4,53 L220.2,48 L235.6,43 L251.6,37.9 L268.3,32.9 L285.5,27.8 L303.4,22.8" class="u" stroke-width="2.8"/><path d="M31.2,174 L283.2,28.5 L283.2,319.5 Z" class="uf" fill-opacity="0.12" stroke="none"/><path d="M31.2,174 L283.2,28.5 L283.2,319.5 Z" stroke-width="2"/><path d="M283.2,174 L283.2,28.5" stroke="#E0B400" stroke-width="3.2"/><path d="M31.2,174 L283.2,174" stroke="#E0B400" stroke-width="3.2"/><circle cx="283.2" cy="28.5" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="283.2" cy="319.5" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="31.2" cy="174" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="281.2" y="20" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="281.2" y="338" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="102.6" y="166" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">30°</text><text x="190.8" y="190" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x</text><text x="290.2" y="110.8" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">y</text><text x="22.2" y="189" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">O</text></svg>
<figcaption>The axis cuts the 60° at O into two angles of 30°.</figcaption>
</figure>

An equilateral triangle sits in ${y^2=4x}$ with one corner at O. From the 30° triangle: ${y=\dfrac x{\sqrt3}}.$ Put that into the curve:

$$\frac{x^2}3=4x,\quad x=12,\quad y=4\sqrt3$$

The side is ${2y=8\sqrt3}{,}$ and for ${y^2=4ax}$ it is ${8\sqrt3\,a}.$

```ng-explain
id: check-equi
prompt: A square has one corner at O and its diagonal on the axis of y² = 8x; two corners lie on the curve. Find the length of that diagonal.
lines: 3
answer: The sides leave O at 45°, so y = x. x² = 8x gives x = 8. That is half the diagonal: 16.
```

**In one breath:** The angle gives a line; the line meets the curve.

## Ellipse: two pins, one string

*NCERT 10.5*

<figure class="fig" id="string">
<svg viewBox="0 0 330.6 268.6" role="img" aria-label="An ellipse drawn with two pins and a string; the two golden parts of the string add up to 10" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="165.3" cy="138.3" rx="135" ry="108" class="u" stroke-width="2.8"/><path d="M84.3,138.3 L219.3,39.3 L246.3,138.3" stroke="#E0B400" stroke-width="3.2"/><circle cx="84.3" cy="138.3" r="5" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="246.3" cy="138.3" r="5" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="219.3" cy="39.3" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="84.3" y="157.3" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">F₁</text><text x="246.3" y="157.3" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">F₂</text><text x="225.3" y="30.3" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P</text></svg>
<figcaption>The string is 10 long all the time. Only its two parts change.</figcaption>
</figure>

Hammer in two pins, lay a loose string between them, pull it tight with a pencil and go round. The two distances change, their **sum** does not. This is an [[ellipse]]; the pins are its foci. Puzzle 2 is solved: gardeners lay out oval beds like this.

The sum must be **longer** than the distance of the pins. If it is equal, only the straight piece between them is left. If both pins stand in one hole, you get a circle.

```ng-video
id: video-cone-string
title: Why slicing a cone gives an ellipse (beautiful proof)
youtube: https://www.youtube.com/watch?v=pQa_tWZmlGs
channel: 3Blue1Brown
note: Afterwards draw the side view of the cone with the two balls from memory. Sheets has the picture.
```

```ng-explain
id: check-string
prompt: Pins 8 cm apart, sum of the distances 10 cm. How far can the pencil get from the middle, along the line of the pins and across it?
lines: 3
answer: Along: half of 10, so 5 cm. Across: both parts are 5 cm, half the pin distance is 4, so √(25 − 16) = 3 cm.
```

**In one breath:** The sum of two distances stays the same.

## Three lengths, one triangle

*NCERT 10.5.1*

Call the longest half-width **a**, the shortest **b**, and the distance from the centre to a focus **c**. At the end A the two distances add up to 2a. So the sum is always **2a**. Now go to the top, Q: two equal parts, a each.

<figure class="fig" id="abc">
<svg viewBox="0 0 330.6 292.8" role="img" aria-label="From the end Q of the minor axis to a focus the distance is 5: a right triangle with sides 3, 4, 5" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,146.4 L324.6,146.4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M319.5,143.3 L324.6,146.4 L319.5,149.5" stroke-width="1.4" stroke-opacity="0.7"/><path d="M165.3,286.8 L165.3,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M162.2,11.1 L165.3,6 L168.4,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="322.6" y="139.4" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="158.3" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><ellipse cx="165.3" cy="146.4" rx="135" ry="108" class="u" stroke-width="2.8"/><path d="M165.3,146.4 L246.3,146.4 L165.3,38.4 Z" fill="#E0B400" fill-opacity="0.25" stroke="none"/><path d="M165.3,146.4 L246.3,146.4" stroke-width="2.6"/><path d="M165.3,146.4 L165.3,38.4" stroke-width="2.6"/><path d="M165.3,38.4 L246.3,146.4" stroke="#E0B400" stroke-width="3.4"/><path d="M165.3,38.4 L84.3,146.4" stroke="#E0B400" stroke-width="2.2" stroke-dasharray="5 4"/><circle cx="84.3" cy="146.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="246.3" cy="146.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="165.3" cy="38.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="205.8" y="163.4" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">c = 3</text><text x="158.3" y="126.1" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">b = 4</text><text x="221.9" y="88.4" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">a = 5</text><text x="156.3" y="33.4" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">Q</text><text x="84.3" y="164.4" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">F₁</text><text x="252.3" y="164.4" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F₂</text></svg>
<figcaption>At Q the string shows a right triangle with the sides 3, 4 and 5.</figcaption>
</figure>

:::formula The three lengths of an ellipse
$$a^2=b^2+c^2$$
a is the longest: half the [[major axis|major-axis]]
:::

```ng-mnemonic
id: mn-abc
title: a, b, c in an ellipse
trick: The string is the **hypotenuse**.
meaning: At the top each half of the string is **a**, and it stands over **b** and **c**. So a² = b² + c².
prompt: Which of a, b, c is the hypotenuse in an ellipse, and why?
```

```ng-explain
id: check-abc
prompt: a = 13 and c = 5. Find b. Then: major axis 20, minor axis 12. Find the distance between the foci.
lines: 2
answer: b = √(169 − 25) = 12. Second: a = 10, b = 6, c = 8, so the foci are 16 apart.
```

**In one breath:** In an ellipse a is the biggest, and a² = b² + c².

## The equation of the ellipse

*NCERT 10.5.3*

```ng-figure
id: eparts
title: The parts of an ellipse
svg:
<svg viewBox="0 0 330.6 292.8" role="img" aria-label="The ellipse x squared over 25 plus y squared over 16 equals 1 with foci (±3, 0)" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,146.4 L324.6,146.4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M319.5,143.3 L324.6,146.4 L319.5,149.5" stroke-width="1.4" stroke-opacity="0.7"/><path d="M165.3,286.8 L165.3,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M162.2,11.1 L165.3,6 L168.4,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="322.6" y="139.4" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="158.3" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><ellipse cx="165.3" cy="146.4" rx="135" ry="108" class="u" stroke-width="2.8"/><path d="M246.3,232.8 L246.3,60" stroke-width="2.6"/><path d="M165.3,38.4 L246.3,146.4" stroke="#E0B400" stroke-width="3.2"/><circle cx="84.3" cy="146.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="246.3" cy="146.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="300.3" cy="146.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="30.3" cy="146.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="165.3" cy="38.4" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="84.3" y="164.4" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">F₁</text><text x="254.3" y="164.4" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F₂</text><text x="292.3" y="138.4" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">A</text><text x="157.3" y="54.4" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">Q</text></svg>
caption: a = 5, b = 4, c = 3, so x²/25 + y²/16 = 1.
part: 206, 90 | Length a | From the end of the minor axis to a focus.
part: 30, 146 | Vertex | End of the major axis, at (−a, 0).
part: 122, 146 | Major axis | 2a long, through both foci.
part: 165, 214 | Minor axis | 2b long, across the middle.
part: 246, 206 | Latus rectum | Across a focus, 2b²/a long.
```

The rule ${PF_1+PF_2=2a}$ holds two roots. Move one over, square, tidy, square again. What remains is short:

:::formula Ellipse, foci on the x-axis
$$\frac{x^2}{a^2}+\frac{y^2}{b^2}=1\qquad(a>b)$$
foci ${(\pm c,0)}$ with ${c^2=a^2-b^2}$
:::

On the way a useful line appears: ${PF_2=a-\dfrac cax}{,}$ ${PF_1=a+\dfrac cax}.$ At ${x=3}$ on our ellipse: 3.2 and 6.8, together 10.

Since no square is negative, ${x^2\le a^2}$ and ${y^2\le b^2}{:}$ the whole curve lies in a box 2a by 2b.

```ng-derive
id: derive-ellipse
title: Derive the equation of the ellipse
prompt: The foci are (−c, 0) and (c, 0), the sum of the distances is 2a. Derive x²/a² + y²/b² = 1 with b² = a² − c².
time: 9
check: Sketch and PF₁ + PF₂ = 2a with both roots | 1
check: One root alone, then squared | 1
check: √((x − c)² + y²) = a − (c/a)x | 1
check: Squared again and sorted | 1
check: b² = a² − c² put in, final equation | 1
```

```ng-draw
id: draw-ellipse
title: Draw the ellipse with all its parts
svg: ref: notes#eparts
time: 5
```

```ng-explain
id: check-eq-ellipse
prompt: Which of these points lie on x²/25 + y²/16 = 1: (0, −4), (3, 3.2), (4, 3)?
lines: 2
answer: (0, −4): yes. (3, 3.2): 0.36 + 0.64 = 1, yes. (4, 3): 0.64 + 0.5625 > 1, no, it lies outside.
```

**In one breath:** x over a, y over b, squares add up to 1.

## Wide or tall?

*NCERT 10.5.3, observations · Example 10*

<figure class="fig" id="tall">
<svg viewBox="0 0 340 194" role="img" aria-label="A wide and a tall ellipse with their foci on the longer axis" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10,76 L162,76" stroke-width="1.1" stroke-opacity="0.6"/><path d="M158.6,73.9 L162,76 L158.6,78.1" stroke-width="1.1" stroke-opacity="0.6"/><path d="M86,148 L86,4" stroke-width="1.1" stroke-opacity="0.6"/><path d="M83.9,7.4 L86,4 L88.1,7.4" stroke-width="1.1" stroke-opacity="0.6"/><ellipse cx="86" cy="76" rx="65" ry="39" class="u" stroke-width="2.8"/><path d="M34,76 L138,76" stroke="#E0B400" stroke-width="3.2"/><circle cx="34" cy="76" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="138" cy="76" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="86" y="168" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x²/25 + y²/9 = 1</text><text x="86" y="185" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">larger number under x²</text><path d="M178,76 L330,76" stroke-width="1.1" stroke-opacity="0.6"/><path d="M326.6,73.9 L330,76 L326.6,78.1" stroke-width="1.1" stroke-opacity="0.6"/><path d="M254,148 L254,4" stroke-width="1.1" stroke-opacity="0.6"/><path d="M251.9,7.4 L254,4 L256.1,7.4" stroke-width="1.1" stroke-opacity="0.6"/><ellipse cx="254" cy="76" rx="39" ry="65" class="u" stroke-width="2.8"/><path d="M254,24 L254,128" stroke="#E0B400" stroke-width="3.2"/><circle cx="254" cy="24" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="254" cy="128" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="254" y="168" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x²/9 + y²/25 = 1</text><text x="254" y="185" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">larger number under y²</text></svg>
<figcaption>The foci always lie on the longer axis.</figcaption>
</figure>

**The larger number tells the direction.** Larger under ${x^2}{:}$ wide. Larger under ${y^2}{:}$ tall, and then ${a^2}$ is the number under ${y^2}.$

:::skeleton Everything about a tall ellipse (3 marks)
${25x^2+9y^2=225}$

Divide by 225: ${\dfrac{x^2}9+\dfrac{y^2}{25}=1}$ [1]

Larger under ${y^2}{:}$ ${a=5,\ b=3,\ c=4}$ [1]

Foci ${(0,\pm4)}{,}$ vertices ${(0,\pm5)}{,}$ axes 10 and 6 [1]
:::

:::tip First make the right side 1
In ${4x^2+y^2=16}$ the 4 is not ${a^2}.$ Divide: ${\dfrac{x^2}4+\dfrac{y^2}{16}=1}.$
:::

```ng-video
id: video-ellipse-foci
title: Foci of an ellipse from equation | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=9OhDD1dOl6I
channel: Khan Academy India - English
note: Then do the same for x²/36 + y²/100 = 1 and mark the foci in a sketch.
```

```ng-explain
id: check-tall
prompt: Find foci and vertices of x² + 4y² = 36.
lines: 2
answer: x²/36 + y²/9 = 1, wide. a = 6, b = 3, c = √27 = 3√3. Foci (±3√3, 0), vertices (±6, 0).
```

**In one breath:** The larger number shows the longer axis.

## How flat is it?

*NCERT 10.5.2*

<figure class="fig" id="flat">
<svg viewBox="0 0 340 112" role="img" aria-label="Four ellipses of the same length with eccentricity 0, 0.5, 0.8 and 0.95" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="44" cy="46" rx="36" ry="36" class="u" stroke-width="2.6"/><circle cx="44" cy="46" r="3.6" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="44" cy="46" r="2" fill="currentColor" stroke="none" stroke-width="1"/><text x="44" y="104" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">e = 0</text><ellipse cx="128" cy="46" rx="36" ry="31.2" class="u" stroke-width="2.6"/><path d="M128,46 L146,46" stroke="#E0B400" stroke-width="3.2"/><circle cx="146" cy="46" r="3.6" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="110" cy="46" r="3.6" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="128" cy="46" r="2" fill="currentColor" stroke="none" stroke-width="1"/><text x="128" y="104" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">e = 0.5</text><ellipse cx="212" cy="46" rx="36" ry="21.6" class="u" stroke-width="2.6"/><path d="M212,46 L240.8,46" stroke="#E0B400" stroke-width="3.2"/><circle cx="240.8" cy="46" r="3.6" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="183.2" cy="46" r="3.6" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="212" cy="46" r="2" fill="currentColor" stroke="none" stroke-width="1"/><text x="212" y="104" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">e = 0.8</text><ellipse cx="296" cy="46" rx="36" ry="11.2" class="u" stroke-width="2.6"/><path d="M296,46 L330.2,46" stroke="#E0B400" stroke-width="3.2"/><circle cx="330.2" cy="46" r="3.6" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="261.8" cy="46" r="3.6" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="296" cy="46" r="2" fill="currentColor" stroke="none" stroke-width="1"/><text x="296" y="104" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">e = 0.95</text></svg>
<figcaption>All four have the same a. Gold is c.</figcaption>
</figure>

Divide c by a. This number, the [[eccentricity]] e, measures how far the foci have moved out.

:::formula Eccentricity
$$e=\frac ca$$
circle 0, ellipse between 0 and 1
:::

Our ellipse has ${e=\frac35=0.6}.$ Look at ${e=0.5}$ in the drawing: the foci are far out, yet it still looks almost round.

<aside class="side-note"><b>Side note:</b> The Earth's orbit has e ≈ 0.017. On paper you could not tell it from a circle. But the Sun stands 2.5 million km off the centre, and we are nearest to it in early January. So the seasons do not come from the distance; they come from the tilt of the Earth's axis.</aside>

```ng-graph
id: graph-ecc
title: Pull the foci apart
x: x (along) | -6 | 6
y: y (across) | -6 | 6
curve: upper half | 5*sqrt(1-q^2)*sqrt(1-x^2/25)
curve: lower half | -5*sqrt(1-q^2)*sqrt(1-x^2/25)
slider: q | $e$ | 0 | 0.98 | 0.02 | 0.6
preset: circle | q=0
preset: our ellipse | q=0.6
preset: a comet | q=0.96
note: Up to about e = 0.4 the eye still says “circle”.
```

```ng-explain
id: check-ecc
prompt: An ellipse has b = a/2. Find e. Then: e = 2/3 and foci (±4, 0). Find the equation.
lines: 3
answer: c² = a² − a²/4, so e = √3/2 ≈ 0.87. Second: a = 4 ÷ 2/3 = 6, b² = 36 − 16 = 20: x²/36 + y²/20 = 1.
```

**In one breath:** e = c/a: 0 is round, near 1 is thin.

## Across the focus of an ellipse

*NCERT 10.5.4, Example 9*

Put ${x=c}$ into the equation: ${\dfrac{y^2}{b^2}=1-\dfrac{c^2}{a^2}=\dfrac{b^2}{a^2}}{,}$ so ${y=\dfrac{b^2}a}.$ Up and down together:

:::formula Latus rectum of an ellipse
$$\frac{2b^2}a$$
the same formula as for the hyperbola
:::

For ours: ${\dfrac{2\cdot16}5=6.4}{,}$ twice the 3.2 from before.

```ng-explain
id: check-lr-ellipse
prompt: For x²/49 + y²/24 = 1 find c, e and the latus rectum.
lines: 2
answer: a = 7, c = √(49 − 24) = 5, e = 5/7, latus rectum = 48/7.
```

**In one breath:** b squared over a, twice.

## Find the ellipse

*NCERT Example 11 to 13 · Exercise 10.3, Q 10 to 20*

Two facts give ${a^2}$ and ${b^2}.$ Vertex gives a, the end of the short axis b, focus c; the triangle gives the third.

Two **points**? Then ${u=\dfrac1{a^2}}$ and ${v=\dfrac1{b^2}}$ make two simple equations.

:::skeleton Major axis along x, through (4, 1) and (2, 2) (3 marks)
${\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1}$ with ${u,\ v}{:}$
$$\begin{aligned}16u+v&=1\\4u+4v&=1\quad[1]\end{aligned}$$
${v=\dfrac15,\ u=\dfrac1{20}}$ [1]
$$\boxed{\frac{x^2}{20}+\frac{y^2}5=1}\quad[1]$$
Test: ${\frac{16}{20}+\frac15=1}$
:::

```ng-explain
id: check-find-ell
prompt: Length of the major axis 26, foci (0, ±5). Find the ellipse.
lines: 2
answer: Foci on the y-axis: tall. a = 13, c = 5, b = 12: x²/144 + y²/169 = 1.
```

**In one breath:** Which axis, then two numbers.

## From focus to focus

*NCERT Miscellaneous Exercise, Q 4, 7, and beyond*

What starts at one focus of an elliptical mirror is thrown to the **other** focus, whatever way it takes. And every way is 2a long, so everything arrives **at the same moment**.

<figure class="fig" id="litho">
<svg viewBox="0 0 340 212" role="img" aria-label="Half an elliptical reflector sends the waves from the spark at F1 to the kidney stone at F2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M206,18 C268,10 326,30 330,104 C332,170 282,200 214,196 C196,160 196,60 206,18 Z" class="uf" fill-opacity="0.13" stroke="currentColor" stroke-opacity="0.45" stroke-width="1.4"/><path d="M119.6,33.8 L111.9,35.7 L104.6,37.9 L97.4,40.3 L90.5,43 L83.9,45.8 L77.6,48.9 L71.6,52.2 L66,55.7 L60.8,59.4 L55.9,63.3 L51.5,67.3 L47.5,71.4 L43.9,75.7 L40.8,80.1 L38.1,84.6 L35.9,89.2 L34.2,93.8 L33,98.5 L32.2,103.3 L32,108 L32.2,112.7 L33,117.5 L34.2,122.2 L35.9,126.8 L38.1,131.4 L40.8,135.9 L43.9,140.3 L47.5,144.6 L51.5,148.7 L55.9,152.7 L60.8,156.6 L66,160.3 L71.6,163.8 L77.6,167.1 L83.9,170.2 L90.5,173 L97.4,175.7 L104.6,178.1 L111.9,180.3 L119.6,182.2" class="u" stroke-width="3.8"/><path d="M119.6,182.2 L128.1,184 L136.9,185.4 L145.8,186.6 L154.8,187.4 L163.9,187.9 L173,188 L182.1,187.8 L191.2,187.2 L200.2,186.4 L209,185.2 L217.7,183.6 L226.3,181.7 L234.5,179.6 L242.6,177.1 L250.3,174.3 L257.7,171.3 L264.7,167.9 L271.3,164.4 L277.6,160.6 L283.3,156.5 L288.6,152.3 L293.4,147.8 L297.7,143.2 L301.4,138.5 L304.6,133.6 L307.3,128.6 L309.3,123.5 L310.8,118.4 L311.7,113.2 L312,108 L311.7,102.8 L310.8,97.6 L309.3,92.5 L307.3,87.4 L304.6,82.4 L301.4,77.5 L297.7,72.8 L293.4,68.2 L288.6,63.7 L283.3,59.5 L277.6,55.4 L271.3,51.6 L264.7,48.1 L257.7,44.7 L250.3,41.7 L242.6,38.9 L234.5,36.4 L226.3,34.3 L217.7,32.4 L209,30.8 L200.2,29.6 L191.2,28.8 L182.1,28.2 L173,28 L163.9,28.1 L154.8,28.6 L145.8,29.4 L136.9,30.6 L128.1,32 L119.6,33.8" class="u" stroke-width="1.3" stroke-dasharray="3 5"/><path d="M57.1,108 L106.3,37.4 L286.9,108" stroke="#E0B400" stroke-width="1.9"/><path d="M57.1,108 L68,54.5 L286.9,108" stroke="#E0B400" stroke-width="1.9"/><path d="M57.1,108 L40.4,80.6 L286.9,108" stroke="#E0B400" stroke-width="1.9"/><path d="M57.1,108 L40.4,135.4 L286.9,108" stroke="#E0B400" stroke-width="1.9"/><path d="M57.1,108 L68,161.5 L286.9,108" stroke="#E0B400" stroke-width="1.9"/><path d="M57.1,108 L106.3,178.6 L286.9,108" stroke="#E0B400" stroke-width="1.9"/><circle cx="57.1" cy="108" r="5" fill="currentColor" stroke="none" stroke-width="1"/><path d="M279.9,111 l4,-9 l8,-1 l5,7 l-5,8 l-8,1 Z" fill="currentColor" stroke="none"/><text x="65.1" y="113" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F₁ spark</text><text x="282.9" y="92" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">stone</text><text x="262" y="189" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">body</text></svg>
<figcaption>The spark is outside the body, the stone exactly at the second focus.</figcaption>
</figure>

This is puzzle 4. A spark under water at ${F_1}$ sends out a shock wave. Half an ellipsoid of metal gathers it. The person lies so that the stone is exactly at ${F_2}.$ On the way the wave is spread over a wide area and harms little; only at the stone does it all meet. The stone breaks, the pieces leave with the urine.

With ${a=14}$ cm and ${b=8}$ cm: ${c=\sqrt{196-64}\approx11.5}{,}$ so the stone must lie 23 cm from the spark.

In a room with an elliptical ceiling the same happens to a whisper.

```ng-explain
id: check-litho
prompt: A whispering room is a half ellipse, 50 m long and 15 m high in the middle. Where must two friends stand?
lines: 2
answer: a = 25, b = 15, c = √(625 − 225) = 20. Each stands 20 m from the middle, 5 m from the end wall.
```

**In one breath:** Out of one focus, into the other, all at the same time.

## The cat on the ladder

*NCERT Example 19 · Miscellaneous Exercise, Q 5*

<figure class="fig" id="ladder">
<svg viewBox="0 0 335.4 318.6" role="img" aria-label="A ladder of 6 m slides down a wall; the cat 2 m from the foot moves on a quarter of an ellipse" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,283.2 L329.4,283.2" stroke-width="1.4" stroke-opacity="0.7"/><path d="M324.3,280.1 L329.4,283.2 L324.3,286.3" stroke-width="1.4" stroke-opacity="0.7"/><path d="M35.4,312.6 L35.4,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M32.3,11.1 L35.4,6 L38.5,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="327.4" y="276.2" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="28.4" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M100.6,283.2 L35.4,39.8" stroke-width="1.4" stroke-opacity="0.4"/><path d="M179.9,283.2 L35.4,76.8" stroke-width="1.4" stroke-opacity="0.4"/><path d="M275.1,283.2 L35.4,205.3" stroke-width="1.4" stroke-opacity="0.4"/><path d="M203.4,283.2 L203.3,279.9 L202.9,276.6 L202.2,273.3 L201.3,270.1 L200.2,266.8 L198.8,263.6 L197.1,260.4 L195.2,257.2 L193,254.1 L190.6,251.1 L188,248 L185.1,245.1 L182,242.2 L178.6,239.3 L175.1,236.5 L171.3,233.8 L167.3,231.2 L163.1,228.6 L158.8,226.2 L154.2,223.8 L149.4,221.5 L144.5,219.3 L139.4,217.2 L134.1,215.2 L128.7,213.4 L123.2,211.6 L117.5,209.9 L111.7,208.4 L105.7,206.9 L99.7,205.6 L93.5,204.4 L87.3,203.3 L81,202.4 L74.6,201.5 L68.2,200.8 L61.7,200.2 L55.1,199.8 L48.6,199.5 L42,199.3 L35.4,199.2" class="u" stroke-width="3"/><path d="M237,283.2 L35.4,132" stroke="#E0B400" stroke-width="3.6"/><path d="M169.8,283.2 L169.8,232.8 L35.4,232.8" stroke-width="1.5" stroke-dasharray="4 4"/><circle cx="169.8" cy="232.8" r="5" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="237" cy="283.2" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="35.4" cy="132" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="177.8" y="222.8" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">cat P (x, y)</text><text x="208.4" y="252" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">2</text><text x="110.6" y="178.4" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">4</text><text x="237" y="301.2" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="26.4" y="136" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">B</text><text x="212" y="278.2" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">θ</text></svg>
<figcaption>The ladder is 6 m long, the cat sits 2 m from the foot.</figcaption>
</figure>

The ladder makes the angle ${\theta}$ with the ground. The upper part, 4 m, gives the step across; the lower part, 2 m, the height:

$$x=4\cos\theta,\qquad y=2\sin\theta$$

Since ${\cos^2\theta+\sin^2\theta=1}{:}$

$$\frac{x^2}{16}+\frac{y^2}4=1$$

Puzzle 6: a quarter of an ellipse. In the **middle** of the ladder both parts are 3, and the path is part of a circle. Such a path of all possible points is called a [[locus]].

```ng-explain
id: check-ladder
prompt: A rod of 9 cm slides with its ends on the two axes. P is 3 cm from the end on the x-axis. Find its path.
lines: 2
answer: x = 6 cos θ, y = 3 sin θ, so x²/36 + y²/9 = 1.
```

**In one breath:** cos for x, sin for y, squares add to 1.

## Hyperbola: a fixed difference

*NCERT 10.6, 10.6.1*

Two foci again, but now the longer distance **minus** the shorter one stays the same. The curve is a [[hyperbola]]. It has two branches: one for points nearer to ${F_1}{,}$ one for points nearer to ${F_2}.$

```ng-figure
id: hyp
title: The parts of a hyperbola
svg:
<svg viewBox="0 0 330.2 300.6" role="img" aria-label="The hyperbola x squared over 9 minus y squared over 16 equals 1; P is 13 from one focus and 7 from the other" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,154 L324.2,154" stroke-width="1.4" stroke-opacity="0.7"/><path d="M319.1,150.9 L324.2,154 L319.1,157.1" stroke-width="1.4" stroke-opacity="0.7"/><path d="M165.1,294.6 L165.1,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M162,11.1 L165.1,6 L168.2,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="322.2" y="147" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="158.1" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M283,292.8 L279.4,287.2 L275.8,281.7 L272.2,276.1 L268.6,270.6 L265.2,265 L261.7,259.4 L258.3,253.9 L255,248.3 L251.8,242.8 L248.6,237.2 L245.6,231.7 L242.6,226.2 L239.8,220.6 L237,215.1 L234.5,209.5 L232.1,203.9 L229.8,198.4 L227.8,192.8 L226,187.3 L224.4,181.8 L223,176.2 L222,170.7 L221.2,165.1 L220.8,159.6 L220.6,154 L220.8,148.5 L221.2,142.9 L222,137.3 L223,131.8 L224.4,126.2 L226,120.7 L227.8,115.2 L229.8,109.6 L232.1,104.1 L234.5,98.5 L237,92.9 L239.8,87.4 L242.6,81.8 L245.6,76.3 L248.6,70.8 L251.8,65.2 L255,59.7 L258.3,54.1 L261.7,48.6 L265.2,43 L268.6,37.4 L272.2,31.9 L275.8,26.3 L279.4,20.8 L283,15.2" class="u" stroke-width="2.8"/><path d="M47.2,292.8 L50.8,287.2 L54.4,281.7 L58,276.1 L61.6,270.6 L65,265 L68.5,259.4 L71.9,253.9 L75.2,248.3 L78.4,242.8 L81.6,237.2 L84.6,231.7 L87.6,226.2 L90.4,220.6 L93.2,215.1 L95.7,209.5 L98.1,203.9 L100.4,198.4 L102.4,192.8 L104.2,187.3 L105.8,181.8 L107.2,176.2 L108.2,170.7 L109,165.1 L109.4,159.6 L109.6,154 L109.4,148.5 L109,142.9 L108.2,137.3 L107.2,131.8 L105.8,126.2 L104.2,120.7 L102.4,115.2 L100.4,109.6 L98.1,104.1 L95.7,98.5 L93.2,92.9 L90.4,87.4 L87.6,81.8 L84.6,76.3 L81.6,70.8 L78.4,65.2 L75.2,59.7 L71.9,54.1 L68.5,48.6 L65,43 L61.6,37.4 L58,31.9 L54.4,26.3 L50.8,20.8 L47.2,15.2" class="u" stroke-width="2.8"/><path d="M72.6,154 L276.1,25.8" stroke="#E0B400" stroke-width="3"/><path d="M276.1,25.8 L257.6,154" stroke="#E0B400" stroke-width="3"/><circle cx="72.6" cy="154" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="257.6" cy="154" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="276.1" cy="25.8" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="220.6" cy="154" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="109.6" cy="154" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="68.6" y="172" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">F₁</text><text x="263.6" y="172" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F₂</text><text x="266.1" y="25.8" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">P</text><text x="158.4" y="88.8" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">13</text><text x="276.7" y="101.1" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">7</text></svg>
caption: 13 − 7 = 6, and it is 6 for every point.
part: 165, 154 | Centre | The middle between the foci.
part: 220, 154 | Vertex | Where a branch meets the line of the foci, at (±a, 0).
part: 128, 154 | Transverse axis | From vertex to vertex, 2a long.
part: 165, 232 | Conjugate axis | At a right angle through the centre. The curve never meets it.
```

Go to a vertex: there the difference is exactly the gap between the two vertices, **2a**. The line through the foci is the [[transverse axis|transverse-axis]].

The difference must be **smaller** than the distance of the foci: one side of a triangle is always longer than the difference of the other two. So ${c>a}{,}$ and ${e=\dfrac ca}$ is **greater than 1**.

```ng-explain
id: check-hyp
prompt: Foci 10 apart, difference of the distances 8. Find a, c and e. What would a difference of 10 give?
lines: 3
answer: a = 4, c = 5, e = 1.25. A difference of 10 leaves only the two rays that start at the foci and go straight outwards.
```

**In one breath:** Longer minus shorter is always 2a.

## The equation of the hyperbola

*NCERT 10.6.2*

The same two squarings as for the ellipse. Now ${c>a}{,}$ so we name ${b^2=c^2-a^2}.$

:::formula Hyperbola, foci on the x-axis
$$\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$$
foci ${(\pm c,0)}$ with ${c^2=a^2+b^2}$
:::

In our drawing ${a=3,\ c=5,\ b=4}{:}$ ${\dfrac{x^2}9-\dfrac{y^2}{16}=1}.$ The old triangle, but now **c** is the longest side.

${\dfrac{x^2}{a^2}=1+\dfrac{y^2}{b^2}\ge1}$ shows: nothing lies between ${x=-a}$ and ${x=a}.$ Hence the gap.

:::tip The one line to keep apart
Ellipse: ${a^2=b^2+c^2}.$ Hyperbola: ${c^2=a^2+b^2}.$ Ask which is the longest: in the hyperbola the focus lies **behind** the vertex, so c is.
:::

```ng-video
id: video-hyperbola
title: Foci of a hyperbola from equation | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=Jo_zVDI9WnU
channel: Khan Academy India - English
note: Then find the foci of x²/64 − y²/36 = 1 and sketch both branches.
```

```ng-explain
id: check-eq-hyp
prompt: Test the point (6, 4√3) in x²/9 − y²/16 = 1. Then find the two points of the curve with x = 5.
lines: 2
answer: 36/9 − 48/16 = 4 − 3 = 1, yes. For x = 5: y²/16 = 16/9, so y = ±16/3.
```

**In one breath:** A minus between the squares, and c is the longest.

## The two lines it never reaches

*Not in the book: a help for sketching*

<figure class="fig" id="guide">
<svg viewBox="0 0 330.2 308" role="img" aria-label="The box 6 wide and 8 high: its diagonals are the lines the hyperbola comes ever closer to" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,154 L324.2,154" stroke-width="1.4" stroke-opacity="0.7"/><path d="M319.1,150.9 L324.2,154 L319.1,157.1" stroke-width="1.4" stroke-opacity="0.7"/><path d="M165.1,302 L165.1,6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M162,11.1 L165.1,6 L168.2,11.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="322.2" y="147" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="158.1" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M109.6,228 L220.6,228 L220.6,80 L109.6,80 Z" fill="#E0B400" fill-opacity="0.16" stroke="none"/><path d="M109.6,228 L220.6,228 L220.6,80 L109.6,80 Z" stroke-width="1.5"/><path d="M55.9,299.5 L274.2,8.5" stroke-width="1.5" stroke-dasharray="6 4"/><path d="M55.9,8.5 L274.2,299.5" stroke-width="1.5" stroke-dasharray="6 4"/><path d="M283,292.8 L279.4,287.2 L275.8,281.7 L272.2,276.1 L268.6,270.6 L265.2,265 L261.7,259.4 L258.3,253.9 L255,248.3 L251.8,242.8 L248.6,237.2 L245.6,231.7 L242.6,226.2 L239.8,220.6 L237,215.1 L234.5,209.5 L232.1,203.9 L229.8,198.4 L227.8,192.8 L226,187.3 L224.4,181.8 L223,176.2 L222,170.7 L221.2,165.1 L220.8,159.6 L220.6,154 L220.8,148.5 L221.2,142.9 L222,137.3 L223,131.8 L224.4,126.2 L226,120.7 L227.8,115.2 L229.8,109.6 L232.1,104.1 L234.5,98.5 L237,92.9 L239.8,87.4 L242.6,81.8 L245.6,76.3 L248.6,70.8 L251.8,65.2 L255,59.7 L258.3,54.1 L261.7,48.6 L265.2,43 L268.6,37.4 L272.2,31.9 L275.8,26.3 L279.4,20.8 L283,15.2" class="u" stroke-width="2.8"/><path d="M47.2,292.8 L50.8,287.2 L54.4,281.7 L58,276.1 L61.6,270.6 L65,265 L68.5,259.4 L71.9,253.9 L75.2,248.3 L78.4,242.8 L81.6,237.2 L84.6,231.7 L87.6,226.2 L90.4,220.6 L93.2,215.1 L95.7,209.5 L98.1,203.9 L100.4,198.4 L102.4,192.8 L104.2,187.3 L105.8,181.8 L107.2,176.2 L108.2,170.7 L109,165.1 L109.4,159.6 L109.6,154 L109.4,148.5 L109,142.9 L108.2,137.3 L107.2,131.8 L105.8,126.2 L104.2,120.7 L102.4,115.2 L100.4,109.6 L98.1,104.1 L95.7,98.5 L93.2,92.9 L90.4,87.4 L87.6,81.8 L84.6,76.3 L81.6,70.8 L78.4,65.2 L75.2,59.7 L71.9,54.1 L68.5,48.6 L65,43 L61.6,37.4 L58,31.9 L54.4,26.3 L50.8,20.8 L47.2,15.2" class="u" stroke-width="2.8"/><path d="M165.1,154 L220.6,80" stroke="#E0B400" stroke-width="3.4"/><circle cx="72.6" cy="154" r="4" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="257.6" cy="154" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="182.2" y="114.8" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">5</text><text x="214.6" y="126.5" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">4</text><text x="192.8" y="169" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="262.6" y="171" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F₂</text><text x="67.6" y="171" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">F₁</text></svg>
<figcaption>Box 2a by 2b. Half its diagonal is c = 5.</figcaption>
</figure>

Far out the 1 no longer matters, and ${\dfrac{x^2}9-\dfrac{y^2}{16}=1}$ is almost ${y=\pm\dfrac43x}.$ At ${x=30}$ the curve is at 39.8, the line at 40. Such a line is an [[asymptote]].

So sketch in this order: box, diagonals, vertices, curve. If ${a=b}{,}$ the box is a square, the lines are perpendicular: an **equilateral** hyperbola. The graph of ${xy=1}$ is one, turned by 45°.

```ng-draw
id: draw-guide
title: Box, diagonals, curve
svg: ref: notes#guide
time: 4
```

```ng-explain
id: check-guide
prompt: Which lines guide x²/16 − y²/9 = 1? And e of an equilateral hyperbola?
lines: 2
answer: y = ±(3/4)x. With a = b: c = a√2, so e = √2 ≈ 1.41.
```

**In one breath:** Box, diagonals, then the curve leans on them.

## Sideways or up?

*NCERT 10.6.2, 10.6.3, Example 14*

<figure class="fig" id="updown">
<svg viewBox="0 0 340 196" role="img" aria-label="One hyperbola opens sideways, the other up and down" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14,78 L158,78" stroke-width="1.1" stroke-opacity="0.6"/><path d="M154.6,75.9 L158,78 L154.6,80.1" stroke-width="1.1" stroke-opacity="0.6"/><path d="M86,148 L86,8" stroke-width="1.1" stroke-opacity="0.6"/><path d="M83.9,11.4 L86,8 L88.1,11.4" stroke-width="1.1" stroke-opacity="0.6"/><path d="M137.2,139.9 L135.1,136.8 L133,133.7 L131,130.6 L129,127.5 L127,124.4 L125,121.3 L123.1,118.2 L121.3,115.2 L119.5,112.1 L117.7,109 L116.1,105.9 L114.5,102.8 L113,99.7 L111.7,96.6 L110.5,93.5 L109.5,90.4 L108.7,87.3 L108.1,84.2 L107.7,81.1 L107.6,78 L107.7,74.9 L108.1,71.8 L108.7,68.7 L109.5,65.6 L110.5,62.5 L111.7,59.4 L113,56.3 L114.5,53.2 L116.1,50.1 L117.7,47 L119.5,43.9 L121.3,40.8 L123.1,37.8 L125,34.7 L127,31.6 L129,28.5 L131,25.4 L133,22.3 L135.1,19.2 L137.2,16.1" class="u" stroke-width="2.6"/><path d="M34.8,139.9 L36.9,136.8 L39,133.7 L41,130.6 L43,127.5 L45,124.4 L47,121.3 L48.9,118.2 L50.7,115.2 L52.5,112.1 L54.3,109 L55.9,105.9 L57.5,102.8 L59,99.7 L60.3,96.6 L61.5,93.5 L62.5,90.4 L63.3,87.3 L63.9,84.2 L64.3,81.1 L64.4,78 L64.3,74.9 L63.9,71.8 L63.3,68.7 L62.5,65.6 L61.5,62.5 L60.3,59.4 L59,56.3 L57.5,53.2 L55.9,50.1 L54.3,47 L52.5,43.9 L50.7,40.8 L48.9,37.8 L47,34.7 L45,31.6 L43,28.5 L41,25.4 L39,22.3 L36.9,19.2 L34.8,16.1" class="u" stroke-width="2.6"/><circle cx="50" cy="78" r="3.6" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="122" cy="78" r="3.6" fill="currentColor" stroke="none" stroke-width="1"/><path d="M64.4,78 L107.6,78" stroke="#E0B400" stroke-width="3.4"/><text x="86" y="170" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x²/9 − y²/16 = 1</text><text x="86" y="187" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">x² is positive: sideways</text><path d="M182,78 L326,78" stroke-width="1.1" stroke-opacity="0.6"/><path d="M322.6,75.9 L326,78 L322.6,80.1" stroke-width="1.1" stroke-opacity="0.6"/><path d="M254,148 L254,8" stroke-width="1.1" stroke-opacity="0.6"/><path d="M251.9,11.4 L254,8 L256.1,11.4" stroke-width="1.1" stroke-opacity="0.6"/><path d="M210.8,13.6 L213,16.2 L215.1,18.7 L217.3,21.2 L219.4,23.7 L221.6,26.1 L223.8,28.5 L225.9,30.8 L228.1,33 L230.2,35.2 L232.4,37.3 L234.6,39.3 L236.7,41.1 L238.9,42.8 L241,44.4 L243.2,45.8 L245.4,47 L247.5,47.9 L249.7,48.6 L251.8,49.1 L254,49.2 L256.2,49.1 L258.3,48.6 L260.5,47.9 L262.6,47 L264.8,45.8 L267,44.4 L269.1,42.8 L271.3,41.1 L273.4,39.3 L275.6,37.3 L277.8,35.2 L279.9,33 L282.1,30.8 L284.2,28.5 L286.4,26.1 L288.6,23.7 L290.7,21.2 L292.9,18.7 L295,16.2 L297.2,13.6" class="u" stroke-width="2.6"/><path d="M210.8,142.4 L213,139.8 L215.1,137.3 L217.3,134.8 L219.4,132.3 L221.6,129.9 L223.8,127.5 L225.9,125.2 L228.1,123 L230.2,120.8 L232.4,118.7 L234.6,116.7 L236.7,114.9 L238.9,113.2 L241,111.6 L243.2,110.2 L245.4,109 L247.5,108.1 L249.7,107.4 L251.8,106.9 L254,106.8 L256.2,106.9 L258.3,107.4 L260.5,108.1 L262.6,109 L264.8,110.2 L267,111.6 L269.1,113.2 L271.3,114.9 L273.4,116.7 L275.6,118.7 L277.8,120.8 L279.9,123 L282.1,125.2 L284.2,127.5 L286.4,129.9 L288.6,132.3 L290.7,134.8 L292.9,137.3 L295,139.8 L297.2,142.4" class="u" stroke-width="2.6"/><circle cx="254" cy="42" r="3.6" fill="currentColor" stroke="none" stroke-width="1"/><circle cx="254" cy="114" r="3.6" fill="currentColor" stroke="none" stroke-width="1"/><path d="M254,49.2 L254,106.8" stroke="#E0B400" stroke-width="3.4"/><text x="254" y="170" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">y²/16 − x²/9 = 1</text><text x="254" y="187" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">y² is positive: up, down</text></svg>
<figcaption>Gold: the transverse axis, 2a.</figcaption>
</figure>

Here **size does not matter, only the sign**. The positive term names the axis, and its number is ${a^2}.$ The latus rectum is again ${\dfrac{2b^2}a}.$

:::skeleton Everything about a hyperbola (3 marks)
${9y^2-16x^2=144}$

Divide by 144: ${\dfrac{y^2}{16}-\dfrac{x^2}9=1}$ [1]

Positive ${y^2}{:}$ ${a=4,\ b=3,\ c=5}$ [1]

Foci ${(0,\pm5)}{,}$ vertices ${(0,\pm4)}{,}$ ${e=\dfrac54}{,}$ latus rectum ${\dfrac{18}4=4.5}$ [1]
:::

```ng-mnemonic
id: mn-sign
title: Ellipse by size, hyperbola by sign
trick: **E**llipse: **e**normous number. **H**yperbola: **h**appy sign.
meaning: In an ellipse the **larger** number shows the axis of the foci; in a hyperbola the **plus** sign does.
prompt: How do you see the axis of the foci in an ellipse, and how in a hyperbola?
```

```ng-fill
id: updown-fill
title: Where are the foci?
cols: Equation | Foci
row: ${\frac{x^2}{16}-\frac{y^2}{9}=1}$ | [[(±5, 0)]]
row: ${\frac{x^2}{16}+\frac{y^2}{9}=1}$ | [[(±√7, 0)]]
row: ${\frac{y^2}{9}-\frac{x^2}{16}=1}$ | [[(0, ±5)]]
row: ${\frac{x^2}{9}+\frac{y^2}{16}=1}$ | [[(0, ±√7)]]
```

**In one breath:** Ellipse: look at the size. Hyperbola: look at the sign.

## Find the hyperbola

*NCERT Example 15, 16 · Exercise 10.4, Q 7 to 15*

:::skeleton Foci (±6, 0), latus rectum 10 (3 marks)
${\dfrac{2b^2}a=10}{,}$ so ${b^2=5a}$ [1]

${c^2=a^2+b^2}{:}$ ${36=a^2+5a}$
$$(a+9)(a-4)=0$$
${a=4}$ (a length is positive), ${b^2=20}$ [1]
$$\boxed{\frac{x^2}{16}-\frac{y^2}{20}=1}\quad[1]$$
:::

```ng-explain
id: check-find-hyp
prompt: Vertices (0, ±6) and e = 5/3. Find the hyperbola.
lines: 2
answer: a = 6, c = 10, b² = 100 − 36 = 64. Foci on the y-axis: y²/36 − x²/64 = 1.
```

**In one breath:** c squared is a squared plus b squared, and one fact more.

## Who heard it first?

*Beyond the book: the rule at work*

<figure class="fig" id="phones">
<svg viewBox="0 0 339.4 261.2" role="img" aria-label="Two phones 100 m apart; the clap lies on the branch of a hyperbola round the phone that heard it first" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9.7,158.5 L329.6,158.5" stroke-width="1.2" stroke-opacity="0.5"/><path d="M259,251.5 L256.2,246.7 L253.5,241.8 L250.8,237 L248.2,232.2 L245.7,227.3 L243.3,222.5 L241,217.7 L238.8,212.8 L236.7,208 L234.8,203.2 L233,198.3 L231.3,193.5 L229.9,188.7 L228.6,183.8 L227.6,179 L226.7,174.1 L226.1,169.3 L225.7,164.5 L225.5,159.6 L225.5,154.8 L225.8,150 L226.4,145.1 L227.1,140.3 L228.1,135.5 L229.3,130.6 L230.6,125.8 L232.2,120.9 L233.9,116.1 L235.8,111.3 L237.8,106.4 L239.9,101.6 L242.2,96.8 L244.6,91.9 L247,87.1 L249.6,82.3 L252.2,77.4 L254.9,72.6 L257.7,67.8 L260.5,62.9 L263.4,58.1 L266.4,53.2 L269.3,48.4 L272.4,43.6 L275.4,38.7 L278.5,33.9 L281.7,29.1 L284.8,24.2 L288,19.4 L291.2,14.6 L294.5,9.7" class="u" stroke-width="3"/><path d="M80.4,251.5 L83.2,246.7 L85.9,241.8 L88.6,237 L91.2,232.2 L93.7,227.3 L96.1,222.5 L98.4,217.7 L100.6,212.8 L102.7,208 L104.6,203.2 L106.4,198.3 L108,193.5 L109.5,188.7 L110.7,183.8 L111.8,179 L112.7,174.1 L113.3,169.3 L113.7,164.5 L113.9,159.6 L113.8,154.8 L113.5,150 L113,145.1 L112.2,140.3 L111.3,135.5 L110.1,130.6 L108.7,125.8 L107.2,120.9 L105.5,116.1 L103.6,111.3 L101.6,106.4 L99.4,101.6 L97.2,96.8 L94.8,91.9 L92.3,87.1 L89.8,82.3 L87.1,77.4 L84.4,72.6 L81.7,67.8 L78.8,62.9 L75.9,58.1 L73,53.2 L70,48.4 L67,43.6 L63.9,38.7 L60.8,33.9 L57.7,29.1 L54.5,24.2 L51.4,19.4 L48.1,14.6 L44.9,9.7" class="u" stroke-width="1.3" stroke-dasharray="3 5"/><path d="M76.7,158.5 L270.3,46.9 L262.7,158.5" stroke="#E0B400" stroke-width="3"/><circle cx="270.3" cy="46.9" r="5" fill="currentColor" stroke="none" stroke-width="1"/><rect x="70.7" y="148.5" width="12" height="20" rx="2.5" fill="currentColor" stroke="none"/><rect x="256.7" y="148.5" width="12" height="20" rx="2.5" fill="currentColor" stroke="none"/><text x="261.3" y="42.9" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">clap</text><text x="76.7" y="185.5" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">phone 1</text><text x="266.7" y="185.5" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">phone 2</text><text x="169.7" y="80.4" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">60 m longer</text></svg>
<figcaption>Sound takes 0.18 s more to phone 1: it is 60 m further away.</figcaption>
</figure>

Puzzle 5. Two phones lie 100 m apart. Phone 1 hears the clap about 0.18 s later. At 340 m/s this is 60 m. So the clap is somewhere on **one branch of a hyperbola** with ${2a=60}{,}$ ${2c=100}{:}$

$$\frac{x^2}{900}-\frac{y^2}{1600}=1$$

One delay gives a curve, not a place. A **third phone** gives a second curve, and the two cross where the clap was. Ships once found their way by radio like this.

Your two ears do it all day. The brain reads delays of less than a thousandth of a second. In front or behind? The same delay! So you turn your head.

```ng-explain
id: check-phones
prompt: Both phones hear the clap at the same moment. Where can it have been?
lines: 2
answer: Equal distances: on the perpendicular bisector of the line between the phones, here the y-axis. The hyperbola has become a line.
```

**In one breath:** A delay is a difference of distances.

## One number for all of them

*Beyond the book: a look back*

The parabola compares a point with a **line**. The others can do that too. Take one focus and one line and ask for

$$\text{distance to F}=e\times\text{distance to the line}$$

<figure class="fig" id="onee">
<svg viewBox="0 0 342 312" role="img" aria-label="One focus, one line, three values of e: an ellipse, a parabola and a hyperbola branch" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M36,303.5 L36,8.5" stroke-width="2.2"/><path d="M223.5,156 L223.5,154.2 L223.4,152.5 L223.2,150.7 L222.9,149 L222.6,147.2 L222.3,145.5 L221.8,143.8 L221.3,142.1 L220.7,140.4 L220.1,138.7 L219.4,137.1 L218.6,135.5 L217.8,133.9 L217,132.3 L216,130.8 L215.1,129.3 L214,127.8 L213,126.4 L211.8,125 L210.7,123.6 L209.5,122.3 L208.2,121 L206.9,119.7 L205.6,118.5 L204.3,117.4 L202.9,116.2 L201.5,115.1 L200.1,114.1 L198.6,113.1 L197.2,112.1 L195.7,111.2 L194.2,110.3 L192.6,109.4 L191.1,108.6 L189.6,107.9 L188,107.1 L186.4,106.4 L184.9,105.8 L183.3,105.2 L181.7,104.6 L180.2,104.1 L178.6,103.6 L177,103.1 L175.5,102.7 L173.9,102.3 L172.4,101.9 L170.8,101.6 L169.3,101.2 L167.8,101 L166.3,100.7 L164.8,100.5 L163.3,100.3 L161.8,100.2 L160.3,100 L158.9,99.9 L157.4,99.9 L156,99.8 L154.6,99.8 L153.2,99.8 L151.9,99.8 L150.5,99.8 L149.2,99.8 L147.8,99.9 L146.5,100 L145.2,100.1 L144,100.2 L142.7,100.4 L141.5,100.5 L140.3,100.7 L139.1,100.9 L137.9,101.1 L136.7,101.3 L135.6,101.5 L134.5,101.8 L133.4,102 L132.3,102.3 L131.2,102.6 L130.1,102.9 L129.1,103.2 L128.1,103.5 L127.1,103.8 L126.1,104.1 L125.1,104.4 L124.2,104.8 L123.2,105.1 L122.3,105.5 L121.4,105.8 L120.5,106.2 L119.6,106.6 L118.8,107 L117.9,107.3 L117.1,107.7 L116.3,108.1 L115.5,108.5 L114.7,108.9 L113.9,109.3 L113.2,109.7 L112.4,110.2 L111.7,110.6 L111,111 L110.3,111.4 L109.6,111.9 L108.9,112.3 L108.3,112.7 L107.6,113.2 L107,113.6 L106.4,114 L105.8,114.5 L105.2,114.9 L104.6,115.4 L104,115.8 L103.4,116.3 L102.9,116.7 L102.3,117.2 L101.8,117.6 L101.3,118.1 L100.7,118.5 L100.2,119 L99.8,119.4 L99.3,119.9 L98.8,120.4 L98.3,120.8 L97.9,121.3 L97.4,121.7 L97,122.2 L96.6,122.6 L96.1,123.1 L95.7,123.6 L95.3,124 L94.9,124.5 L94.6,124.9 L94.2,125.4 L93.8,125.9 L93.5,126.3 L93.1,126.8 L92.8,127.2 L92.4,127.7 L92.1,128.2 L91.8,128.6 L91.4,129.1 L91.1,129.5 L90.8,130 L90.5,130.5 L90.3,130.9 L90,131.4 L89.7,131.8 L89.4,132.3 L89.2,132.7 L88.9,133.2 L88.7,133.7 L88.4,134.1 L88.2,134.6 L87.9,135 L87.7,135.5 L87.5,135.9 L87.3,136.4 L87.1,136.8 L86.9,137.3 L86.7,137.7 L86.5,138.2 L86.3,138.6 L86.1,139.1 L86,139.5 L85.8,140 L85.6,140.4 L85.5,140.9 L85.3,141.3 L85.2,141.8 L85,142.2 L84.9,142.7 L84.7,143.1 L84.6,143.6 L84.5,144 L84.4,144.5 L84.3,144.9 L84.1,145.4 L84,145.8 L83.9,146.3 L83.8,146.7 L83.8,147.1 L83.7,147.6 L83.6,148 L83.5,148.5 L83.4,148.9 L83.4,149.4 L83.3,149.8 L83.2,150.3 L83.2,150.7 L83.1,151.1 L83.1,151.6 L83.1,152 L83,152.5 L83,152.9 L83,153.3 L82.9,153.8 L82.9,154.2 L82.9,154.7 L82.9,155.1 L82.9,155.6 L82.9,156 L82.9,156.4 L82.9,156.9 L82.9,157.3 L82.9,157.8 L82.9,158.2 L83,158.7 L83,159.1 L83,159.5 L83.1,160 L83.1,160.4 L83.1,160.9 L83.2,161.3 L83.2,161.7 L83.3,162.2 L83.4,162.6 L83.4,163.1 L83.5,163.5 L83.6,164 L83.7,164.4 L83.8,164.9 L83.8,165.3 L83.9,165.7 L84,166.2 L84.1,166.6 L84.3,167.1 L84.4,167.5 L84.5,168 L84.6,168.4 L84.7,168.9 L84.9,169.3 L85,169.8 L85.2,170.2 L85.3,170.7 L85.5,171.1 L85.6,171.6 L85.8,172 L86,172.5 L86.1,172.9 L86.3,173.4 L86.5,173.8 L86.7,174.3 L86.9,174.7 L87.1,175.2 L87.3,175.6 L87.5,176.1 L87.7,176.5 L87.9,177 L88.2,177.4 L88.4,177.9 L88.7,178.3 L88.9,178.8 L89.2,179.3 L89.4,179.7 L89.7,180.2 L90,180.6 L90.3,181.1 L90.5,181.5 L90.8,182 L91.1,182.5 L91.4,182.9 L91.8,183.4 L92.1,183.8 L92.4,184.3 L92.8,184.8 L93.1,185.2 L93.5,185.7 L93.8,186.1 L94.2,186.6 L94.6,187.1 L94.9,187.5 L95.3,188 L95.7,188.4 L96.1,188.9 L96.6,189.4 L97,189.8 L97.4,190.3 L97.9,190.7 L98.3,191.2 L98.8,191.6 L99.3,192.1 L99.8,192.6 L100.2,193 L100.7,193.5 L101.3,193.9 L101.8,194.4 L102.3,194.8 L102.9,195.3 L103.4,195.7 L104,196.2 L104.6,196.6 L105.2,197.1 L105.8,197.5 L106.4,198 L107,198.4 L107.6,198.8 L108.3,199.3 L108.9,199.7 L109.6,200.1 L110.3,200.6 L111,201 L111.7,201.4 L112.4,201.8 L113.2,202.3 L113.9,202.7 L114.7,203.1 L115.5,203.5 L116.3,203.9 L117.1,204.3 L117.9,204.7 L118.8,205 L119.6,205.4 L120.5,205.8 L121.4,206.2 L122.3,206.5 L123.2,206.9 L124.2,207.2 L125.1,207.6 L126.1,207.9 L127.1,208.2 L128.1,208.5 L129.1,208.8 L130.1,209.1 L131.2,209.4 L132.3,209.7 L133.4,210 L134.5,210.2 L135.6,210.5 L136.7,210.7 L137.9,210.9 L139.1,211.1 L140.3,211.3 L141.5,211.5 L142.7,211.6 L144,211.8 L145.2,211.9 L146.5,212 L147.8,212.1 L149.2,212.2 L150.5,212.2 L151.9,212.2 L153.2,212.2 L154.6,212.2 L156,212.2 L157.4,212.1 L158.9,212.1 L160.3,212 L161.8,211.8 L163.3,211.7 L164.8,211.5 L166.3,211.3 L167.8,211 L169.3,210.8 L170.8,210.4 L172.4,210.1 L173.9,209.7 L175.5,209.3 L177,208.9 L178.6,208.4 L180.2,207.9 L181.7,207.4 L183.3,206.8 L184.9,206.2 L186.4,205.6 L188,204.9 L189.6,204.1 L191.1,203.4 L192.6,202.6 L194.2,201.7 L195.7,200.8 L197.2,199.9 L198.6,198.9 L200.1,197.9 L201.5,196.9 L202.9,195.8 L204.3,194.6 L205.6,193.5 L206.9,192.3 L208.2,191 L209.5,189.7 L210.7,188.4 L211.8,187 L213,185.6 L214,184.2 L215.1,182.7 L216,181.2 L217,179.7 L217.8,178.1 L218.6,176.5 L219.4,174.9 L220.1,173.3 L220.7,171.6 L221.3,169.9 L221.8,168.2 L222.3,166.5 L222.6,164.8 L222.9,163 L223.2,161.3 L223.4,159.5 L223.5,157.8 L223.5,156" class="u" stroke-width="2.4"/><path d="M217.9,8.8 L212.5,11.6 L207.3,14.3 L202.3,17 L197.6,19.6 L193.1,22.1 L188.8,24.5 L184.6,26.9 L180.7,29.2 L177,31.4 L173.4,33.6 L169.9,35.7 L166.6,37.8 L163.4,39.8 L160.4,41.8 L157.5,43.8 L154.7,45.6 L152,47.5 L149.4,49.3 L146.9,51 L144.5,52.8 L142.2,54.5 L140,56.1 L137.9,57.7 L135.8,59.3 L133.8,60.9 L131.9,62.4 L130.1,63.9 L128.3,65.3 L126.6,66.8 L124.9,68.2 L123.3,69.6 L121.7,70.9 L120.2,72.3 L118.8,73.6 L117.4,74.9 L116,76.1 L114.7,77.4 L113.4,78.6 L112.2,79.8 L111,81 L109.8,82.2 L108.7,83.3 L107.6,84.5 L106.6,85.6 L105.5,86.7 L104.5,87.8 L103.6,88.8 L102.6,89.9 L101.7,90.9 L100.9,91.9 L100,93 L99.2,94 L98.4,94.9 L97.6,95.9 L96.8,96.9 L96.1,97.8 L95.3,98.8 L94.6,99.7 L94,100.6 L93.3,101.5 L92.7,102.4 L92,103.3 L91.4,104.2 L90.8,105 L90.2,105.9 L89.7,106.7 L89.1,107.6 L88.6,108.4 L88.1,109.2 L87.6,110 L87.1,110.8 L86.6,111.6 L86.2,112.4 L85.7,113.2 L85.3,114 L84.8,114.8 L84.4,115.5 L84,116.3 L83.6,117 L83.2,117.8 L82.9,118.5 L82.5,119.3 L82.1,120 L81.8,120.7 L81.5,121.4 L81.1,122.1 L80.8,122.8 L80.5,123.5 L80.2,124.2 L79.9,124.9 L79.7,125.6 L79.4,126.3 L79.1,127 L78.9,127.7 L78.6,128.3 L78.4,129 L78.1,129.7 L77.9,130.3 L77.7,131 L77.5,131.6 L77.3,132.3 L77,132.9 L76.9,133.6 L76.7,134.2 L76.5,134.8 L76.3,135.5 L76.1,136.1 L76,136.7 L75.8,137.4 L75.7,138 L75.5,138.6 L75.4,139.2 L75.2,139.9 L75.1,140.5 L75,141.1 L74.9,141.7 L74.8,142.3 L74.6,142.9 L74.5,143.5 L74.4,144.1 L74.3,144.7 L74.3,145.3 L74.2,145.9 L74.1,146.5 L74,147.1 L74,147.7 L73.9,148.3 L73.8,148.9 L73.8,149.5 L73.7,150.1 L73.7,150.7 L73.6,151.3 L73.6,151.9 L73.6,152.5 L73.6,153.1 L73.5,153.6 L73.5,154.2 L73.5,154.8 L73.5,155.4 L73.5,156 L73.5,156.6 L73.5,157.2 L73.5,157.8 L73.5,158.4 L73.6,158.9 L73.6,159.5 L73.6,160.1 L73.6,160.7 L73.7,161.3 L73.7,161.9 L73.8,162.5 L73.8,163.1 L73.9,163.7 L74,164.3 L74,164.9 L74.1,165.5 L74.2,166.1 L74.3,166.7 L74.3,167.3 L74.4,167.9 L74.5,168.5 L74.6,169.1 L74.8,169.7 L74.9,170.3 L75,170.9 L75.1,171.5 L75.2,172.1 L75.4,172.8 L75.5,173.4 L75.7,174 L75.8,174.6 L76,175.3 L76.1,175.9 L76.3,176.5 L76.5,177.2 L76.7,177.8 L76.9,178.4 L77,179.1 L77.3,179.7 L77.5,180.4 L77.7,181 L77.9,181.7 L78.1,182.3 L78.4,183 L78.6,183.7 L78.9,184.3 L79.1,185 L79.4,185.7 L79.7,186.4 L79.9,187.1 L80.2,187.8 L80.5,188.5 L80.8,189.2 L81.1,189.9 L81.5,190.6 L81.8,191.3 L82.1,192 L82.5,192.7 L82.9,193.5 L83.2,194.2 L83.6,195 L84,195.7 L84.4,196.5 L84.8,197.2 L85.3,198 L85.7,198.8 L86.2,199.6 L86.6,200.4 L87.1,201.2 L87.6,202 L88.1,202.8 L88.6,203.6 L89.1,204.4 L89.7,205.3 L90.2,206.1 L90.8,207 L91.4,207.8 L92,208.7 L92.7,209.6 L93.3,210.5 L94,211.4 L94.6,212.3 L95.3,213.2 L96.1,214.2 L96.8,215.1 L97.6,216.1 L98.4,217.1 L99.2,218 L100,219 L100.9,220.1 L101.7,221.1 L102.6,222.1 L103.6,223.2 L104.5,224.2 L105.5,225.3 L106.6,226.4 L107.6,227.5 L108.7,228.7 L109.8,229.8 L111,231 L112.2,232.2 L113.4,233.4 L114.7,234.6 L116,235.9 L117.4,237.1 L118.8,238.4 L120.2,239.7 L121.7,241.1 L123.3,242.4 L124.9,243.8 L126.6,245.2 L128.3,246.7 L130.1,248.1 L131.9,249.6 L133.8,251.1 L135.8,252.7 L137.9,254.3 L140,255.9 L142.2,257.5 L144.5,259.2 L146.9,261 L149.4,262.7 L152,264.5 L154.7,266.4 L157.5,268.2 L160.4,270.2 L163.4,272.2 L166.6,274.2 L169.9,276.3 L173.4,278.4 L177,280.6 L180.7,282.8 L184.6,285.1 L188.8,287.5 L193.1,289.9 L197.6,292.4 L202.3,295 L207.3,297.7 L212.5,300.4 L217.9,303.2" class="u" stroke-width="2.4"/><path d="M127,11.3 L124.3,15.4 L121.8,19.2 L119.4,22.9 L117.1,26.4 L115,29.7 L112.9,32.9 L111,36 L109.2,39 L107.4,41.8 L105.7,44.5 L104.2,47.2 L102.6,49.7 L101.2,52.2 L99.8,54.5 L98.5,56.8 L97.2,59.1 L96,61.2 L94.8,63.3 L93.7,65.3 L92.6,67.3 L91.6,69.2 L90.6,71 L89.7,72.9 L88.7,74.6 L87.9,76.3 L87,78 L86.2,79.6 L85.4,81.2 L84.6,82.8 L83.9,84.3 L83.2,85.8 L82.5,87.2 L81.9,88.7 L81.2,90.1 L80.6,91.4 L80,92.8 L79.4,94.1 L78.9,95.4 L78.4,96.6 L77.8,97.9 L77.3,99.1 L76.8,100.3 L76.4,101.4 L75.9,102.6 L75.5,103.7 L75.1,104.9 L74.7,106 L74.3,107.1 L73.9,108.1 L73.5,109.2 L73.1,110.2 L72.8,111.3 L72.4,112.3 L72.1,113.3 L71.8,114.3 L71.5,115.2 L71.2,116.2 L70.9,117.1 L70.6,118.1 L70.3,119 L70.1,119.9 L69.8,120.8 L69.6,121.7 L69.4,122.6 L69.1,123.5 L68.9,124.4 L68.7,125.3 L68.5,126.1 L68.3,127 L68.1,127.8 L67.9,128.6 L67.7,129.5 L67.5,130.3 L67.4,131.1 L67.2,131.9 L67.1,132.7 L66.9,133.5 L66.8,134.3 L66.6,135.1 L66.5,135.9 L66.4,136.7 L66.3,137.5 L66.1,138.2 L66,139 L65.9,139.8 L65.8,140.5 L65.7,141.3 L65.7,142 L65.6,142.8 L65.5,143.5 L65.4,144.3 L65.3,145 L65.3,145.8 L65.2,146.5 L65.2,147.3 L65.1,148 L65.1,148.7 L65,149.5 L65,150.2 L65,150.9 L64.9,151.6 L64.9,152.4 L64.9,153.1 L64.9,153.8 L64.9,154.5 L64.8,155.3 L64.8,156 L64.8,156.7 L64.9,157.5 L64.9,158.2 L64.9,158.9 L64.9,159.6 L64.9,160.4 L65,161.1 L65,161.8 L65,162.5 L65.1,163.3 L65.1,164 L65.2,164.7 L65.2,165.5 L65.3,166.2 L65.3,167 L65.4,167.7 L65.5,168.5 L65.6,169.2 L65.7,170 L65.7,170.7 L65.8,171.5 L65.9,172.2 L66,173 L66.1,173.8 L66.3,174.5 L66.4,175.3 L66.5,176.1 L66.6,176.9 L66.8,177.7 L66.9,178.5 L67.1,179.3 L67.2,180.1 L67.4,180.9 L67.5,181.7 L67.7,182.5 L67.9,183.4 L68.1,184.2 L68.3,185 L68.5,185.9 L68.7,186.7 L68.9,187.6 L69.1,188.5 L69.4,189.4 L69.6,190.3 L69.8,191.2 L70.1,192.1 L70.3,193 L70.6,193.9 L70.9,194.9 L71.2,195.8 L71.5,196.8 L71.8,197.7 L72.1,198.7 L72.4,199.7 L72.8,200.7 L73.1,201.8 L73.5,202.8 L73.9,203.9 L74.3,204.9 L74.7,206 L75.1,207.1 L75.5,208.3 L75.9,209.4 L76.4,210.6 L76.8,211.7 L77.3,212.9 L77.8,214.1 L78.4,215.4 L78.9,216.6 L79.4,217.9 L80,219.2 L80.6,220.6 L81.2,221.9 L81.9,223.3 L82.5,224.8 L83.2,226.2 L83.9,227.7 L84.6,229.2 L85.4,230.8 L86.2,232.4 L87,234 L87.9,235.7 L88.7,237.4 L89.7,239.1 L90.6,241 L91.6,242.8 L92.6,244.7 L93.7,246.7 L94.8,248.7 L96,250.8 L97.2,252.9 L98.5,255.2 L99.8,257.5 L101.2,259.8 L102.6,262.3 L104.2,264.8 L105.7,267.5 L107.4,270.2 L109.2,273 L111,276 L112.9,279.1 L115,282.3 L117.1,285.6 L119.4,289.1 L121.8,292.8 L124.3,296.6 L127,300.7" class="u" stroke-width="2.4"/><circle cx="111" cy="156" r="5" fill="currentColor" stroke="none" stroke-width="1"/><text x="120" y="161" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F</text><text x="31" y="285" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">line</text><text x="217.5" y="161" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">ellipse</text><text x="226" y="23.5" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">parabola</text><text x="112.2" y="26" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">hyperbola</text></svg>
<figcaption>The same F, the same line: only e changes.</figcaption>
</figure>

${e<1}{:}$ ellipse. ${e=1}{:}$ parabola. ${e>1}{:}$ hyperbola. The parabola is the one narrow pass between closed and open. On the cone the same number is ${e=\dfrac{\cos\beta}{\cos\alpha}}.$

A comet with ${e<1}$ comes back. With ${e>1}$ it visits the Sun once and never again.

```ng-explain
id: check-one-e
prompt: For our ellipse x²/25 + y²/16 = 1 the line is x = 25/3. Check the rule at the point (3, 3.2), which is 3.2 from F₂.
lines: 2
answer: Distance to the line: 25/3 − 3 = 16/3. Times e = 3/5: 16/5 = 3.2. It fits.
```

**In one breath:** Below 1 closed, at 1 a parabola, above 1 open.

## Which curve is it?

*NCERT, the whole chapter*

```ng-fill
id: which-fill
title: You see … it is …
cols: You see | It is
row: ${x^2+y^2}{,}$ equal numbers | [[a circle]]
row: only one letter squared | [[a parabola]]
row: both squared, plus, unequal | [[an ellipse]]
row: both squared, minus | [[a hyperbola]]
row: sum of distances fixed | [[an ellipse]]
row: difference fixed | [[a hyperbola]]
row: dish, arch, loaded cable | [[a parabola]]
row: sliding rod or ladder | [[an ellipse]]
```

```ng-explain
id: check-which
prompt: Name each curve: 3x² + 3y² = 12, 3x² = 12y, 3x² + y² = 12, 3x² − y² = 12.
lines: 2
answer: Circle of radius 2, parabola x² = 4y, tall ellipse x²/4 + y²/12 = 1, hyperbola x²/4 − y²/12 = 1.
```

**In one breath:** Look at the squares: how many, which signs, which numbers.

## Six answers

*Back to the first section*

1. **Ellipse, parabola, hyperbola.** The beam is a cone, the wall is the plane.
2. **An ellipse**, with the pegs as foci.
3. **25 cm** from the deepest point, at the focus.
4. **The stone lies at the second focus.** Only there do all the waves meet.
5. **One branch of a hyperbola** round the phone that heard it first. A third phone finds the place.
6. **A quarter of an ellipse.** Only from the middle would it be a circle.

```ng-explain
id: six-final
prompt: Compare with your guesses. Draw the four curves from memory, each with its foci and its gold distances.
lines: 2
answer: Check against the drawing in “Four rules of distance”.
```

**In one breath:** How far from where? The rule draws the curve.
