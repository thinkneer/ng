# Great Works: what humans built, and how we know

_Niyaz, 2 Jan 2027: "achievements of humans … for now add how great pyramid was made just the biggest one … with timeline which stone goes now … a continuous scroll site until it is done … it must be very accurate with available data." Then: "the most imp how material was moved which kind of ramps were used internal or external." Name picked by Niyaz: Great Works. For every member._

| Piece | Where |
|---|---|
| Words, 203 layer heights (cm), dates, paper task, sources | `content/works/great-pyramid.json` |
| The page (`#/works`): scroll, cards, the part after the story | `app/views/works.js`, `styles/works.css` |
| The drawing: layers, rooms, sledge, river, ramps | `app/pyramid.js` |
| The numbers checked against Petrie and against our own words | `tests/works.mjs` (in the smoke workflow) |
| The door on Home | `.door--works`, `assets/doors/works.svg` (`scripts/art/home-doors.py`) |

## Rules
- The order of single stones was never recorded. Never claim one. The layer is the smallest true step.
- Every step has `sure`: measured, written at the time, best reading or estimate, debated. Ideas get a *For* and an *Against*.
- A step is data: `from` / `to` layer, `scene` for a drawing of its own. Steps join up (the test checks). Every number in the words is computed or sourced.
- On screen the first two thirds are the picture; a step's words stay under about 45.
- Drawn to suggest, and said so on the page: block lengths, the side each layer starts from, the river's course, simplified ramps.
- A second work, or a list page, only when Niyaz asks.

## Facts and limits
- Layer heights: Petrie's column, read through cheops-pyramide.ch; sums agree with Petrie's own levels at layers 19, 25, 50 and the total (138.6 m against 138.5 m).
- Ramps: Hawass (two rubble walls south of the pyramid, route after Lehner: 30 m at the south-west corner, about 1¼ turns); Brier 2007 (straight and inside); Rosell Roig 2026 (edge lanes, a model its author calls a hypothesis).
- The year at the top assumes an even pace over 27 years (about the year of Merer's diary); the latest date for Khufu is about year 28 or 29. Reigns of 23 to 27 years are also argued.
- Tallet's edition of the diary could not be opened from here; the diary facts come through Wikipedia and arXiv 2411.08061, which cite it. The levelling (2.1 cm), block count and granite's origin come through Wikipedia, citing Lehner. Check against the books when possible.
- Watch for news: the 2023 north-face corridor and the 2017 void are still being studied.

## Done
- 2 Jan 2027: first story live, 22 steps.
