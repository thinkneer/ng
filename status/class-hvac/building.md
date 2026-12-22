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

Ids are unique across the whole building and **never renamed** (they key requests and paper ticks).

## Answering a request (`ref` = `building/<id>`)
1. **`<id>` is only named so far:** write `<id>.json` with `in` = its parent, and its drawing. Name 4–8 parts inside it. In the drawing each part is a `<g data-part="<part id>">` with a `hit` rectangle at least 40 units tall or wide where there is room. The parent's line for it stays as it is.
2. **Note says "Go deeper: <layer>":** draw the thing that layer talks about as a part of its own if it is one; otherwise add one or two layers right after it, going one step further into why.
3. **Any other note on a drawn part:** do what it asks: a missing part, a new layer, a site case.
4. Facts come from our own book chapters first (then link them); anything new needs a source checked as in `ahu-book.md`. Never the ASHRAE Handbook, never Niyaz or his employer, no brand presented as the best.
5. `node scripts/build-index.mjs`; open `#/hvac/building/<id>` at 390 px in light and dark and look: labels clear of lines, pins clear of labels, nothing wider than the screen. Then `node tests/smoke.mjs http://localhost:4173/ng/ hvac`.
6. Tick it in the list below. One part per request; do not draw its children too.

## Look
Thin ink lines, one colour family per kind of thing (`t-…` classes in the generator), gold only for *where to go next*. A part starts as pencil and fills with colour once ticked on paper. No percentages, streaks or badges.

## Drawn so far (22 Dec 2026: 22 parts, about 138 named)
- **The building:** roof, AHU room, ducts and rooms, BMS room, site office, plant room, archive.
- **AHU:** air intake, dampers, filters, heat recovery, cooling coil, drain pan, fans, silencers, fire dampers, casing frame, insulation, panel skins, controls.
- **Cooling coil → fins** (the sample of a deeper level).

## Next
Only what Niyaz requests. Natural candidates: the chiller on the roof (from `chiller-book`), the fan impeller, the chilled-water valve.
