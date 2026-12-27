# HVAC: the building, cut open

_Admin request, 22 Dec 2026: "Dont delete anything but create the building view and lets see how it goes … zoomed/clicked in with never ending components and requests … when a new component/detail is requested it is added with new layers and further each item can be requested in detail. Like web of hvac."_ A first try; Niyaz decides what stays.

`#/hvac` opens one Gulf tower cut open. Every place opens into its parts, every part into its own parts, with no fixed bottom. The six books are untouched: *See as books* (`#/hvac/books`). Admin only, like all of HVAC (CLAUDE.md §1b).

## Files
| What | Where |
|---|---|
| One part | `content/class-hvac/building/<id>.json` (`schemas/building.schema.json`) |
| Its drawing | `content/class-hvac/building/<id>.svg`, written by `scripts/art/hvac-building.py` (`python3 scripts/art/hvac-building.py [id …]`), or `figure` in the JSON to reuse a book figure |
| Index of every part | `data/hvac-building.json`, written by build-index (commit it) |
| Page and look | `app/views/building.js`, `styles/building.css` |
| What is done on paper | on the phone, `progress.building` |

A **drawn** part has its own JSON. A **named** part is only a line in its parent's `parts`; it still has a page (name, line, reading) with a request box. That is how the web keeps growing: drawing one part always names the next ones. **Adding a part is data only, no app code.**

## Format of `<id>.json`
- `id`, `in` (the parent's id), `title`, `line` (one plain sentence).
- `layers[]` (`id`, `title`, `text`): short explanations, one idea each, 2 short paragraphs at most, a small calculation where it helps.
- `parts[]` (`id`, `title`, `line`, optional `read`, `at: [x, y]` = the pin when `figure` is used): 4–8, each something real you could point at.
- `read`, `site`, `problems`: links into the books, `<book>/<chapter>` or `<book>/<chapter>#<exact ## heading>`. build-index fails on a heading that does not exist.
- `links[]` (`to`, `why`): the web. Two or three parts elsewhere in the building, each with the reason in a few words.
- `paper`: one task on paper.
- `figure`: `{ "at": "ahu-book/ch-09", "id": "ch09-coil" }`.

- On a part: `"focus": true` = being studied now (listed first, under *Focus now*); `"later": true` = set aside (faint in the drawing, listed last, never the gold next step). Both are data only.

Ids are unique across the whole building and **never renamed** (they key requests and paper ticks).

## Answering a request (`ref` = `building/<id>`)
1. **`<id>` is only named so far:** write `<id>.json` with `in` = its parent, and its drawing. Name 4–8 parts inside it. In the drawing each part is a `<g data-part="<part id>">` with a `hit` rectangle at least 40 units tall or wide where there is room. The parent's line for it stays as it is.
2. **Note says "Go deeper: <layer>":** draw the thing that layer talks about as a part of its own if it is one; otherwise add one or two layers right after it, going one step further into why.
3. **Any other note on a drawn part:** do what it asks: a missing part, a new layer, a site case.
4. Facts come from our own book chapters first (then link them); anything new needs a source checked as in `ahu-book.md`. Never the ASHRAE Handbook, never Niyaz or his employer, no brand presented as the best.
5. `node scripts/build-index.mjs`; open `#/hvac/building/<id>` at 390 px in light and dark and look: labels clear of lines, pins clear of labels, nothing wider than the screen. Then `node tests/smoke.mjs http://localhost:4173/ng/ hvac`.
6. Tick it in the list below. One part per request; do not draw its children too.

## Focus (admin decision, 22 Dec 2026)
"Focus on air cooled chillers, AHUs, FCUs and controls and rest all. Water cooled we will learn later."
- **First:** `roof` (air-cooled chillers), `ahu`, `fcu`, `bms`. The gold walk goes through them in that order, then the rest of the building.
- **Later:** water-cooled plant: cooling towers, water-cooled chillers, district cooling and its exchanger, absorption machines. Nothing is deleted. Any such part added before he asks for it gets `"later": true`; leave water-cooled examples out of new layers.

## Look
Thin ink lines, one colour family per kind of thing, gold only for *where to go next*. A part starts as pencil and fills with colour once ticked on paper. No percentages, streaks or badges.

## Drawn so far (27 Dec 2026: 25 parts, about 160 named)
- **The building:** air-cooled chillers on the roof, AHU room, fan coil units, BMS room, ducts and rooms, site office, plant room, archive.
- **AHU:** air intake, dampers, filters, heat recovery, cooling coil, drain pan, fans, silencers, fire dampers, casing frame, insulation, panel skins, controls.
- **Cooling coil → fins** (the sample of a deeper level).
- **Air-cooled chiller → compressor** (27 Dec 2026, request d3c54db4): a twin-screw cut open, eight parts named, six layers with the hospital chiller's numbers. Pressures absolute, from the R-134a model in `chiller-path.md`; the ideal volume squeeze (2.8 / 3.7 / 4.9 / 5.8 at 25 / 35 / 46 / 52 °C air) is computed with CoolProp from 4 °C evaporating and 5 K superheat. One compressor per circuit is our assumption.
- **Air-cooled chiller → water in and out** (27 Dec 2026, request a620feac): both pipes cut open at the evaporator, eight parts named, seven layers with the hospital chiller's numbers (13 → 6 °C, 41 L/s). Our assumptions, said on the page: a 250 L evaporator (pump stops, 1,200 kW stays on: freezing in about 5 s) and a 50 kPa data-sheet pressure drop. Pipe: DN150 schedule 40, 47 kg/m full. Mesh sizes and flow-switch trip from a Daikin Applied manual, paddle-switch straight run from a Trane one.

## Next
Only what Niyaz requests. Natural candidates: the chiller's evaporator or condenser coils, the flow switch or strainer, the compressor's rotors or slide valve, the fan coil's drain tray, the control valve.

The chiller on the roof also has its own path to expertise, `#/hvac/chiller`: `chiller-path.md`.
