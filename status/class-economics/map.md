# Economics: one economy on a page

_Niyaz, 22 Dec 2026: "Economics also shall be like map macro micro shares etc. A wholesome view of economy not just lectures."_ `#/economics` opens a drawn map instead of the book shelf. A first try; Niyaz decides what stays. The book *Economics from First Principles* is untouched: *See as a book* (`#/economics/books`), and every place on the map links to the sections that teach it.

**Every member sees it** (unlike the HVAC building). Only the admin sees *Go deeper on this*, *To request* and the request boxes.

## Files
| What | Where |
|---|---|
| One place or part | `content/class-economics/map/<id>.json` (`schemas/building.schema.json`, shared with HVAC) |
| Its drawing | `content/class-economics/map/<id>.svg`, written by `scripts/art/economy-map.py [id …]` |
| Index | `data/economics-map.json`, written by build-index (commit it) |
| Page | `app/views/building.js` + `styles/building.css`, shared with HVAC; what differs is in `app/maps.js` |
| Done on paper | on the phone, `progress.economy` |

The format is the one in `status/class-hvac/building.md` (`layers`, `parts`, `read`, `problems`, `links`, `paper`; ids never renamed). Added for this map:
- `group` on a part: the heading it is listed under (the first page: micro, money and shares, macro, the world). All parts of a page have one, or none.
- `word` on a part: a Dictionary id. Until the part is drawn, its page shows that meaning, so a member never meets an empty page.
- `ripples` on a page: **What happens if…** One change followed from place to place (`steps[]`: `at` = a part of this drawing, `text` ≤ 160 characters; `end` = a question for paper). The reader guesses on paper first.

## Rules
- Plain words first, then a small sum with round numbers that a reader can redo on paper. Check every number by computation.
- Real figures only with a source and a year in the text; example prices and rates are called examples. Figures here were checked on 22 Dec 2026: Union Budget 2026–27 rupee in and out (Budget at a Glance shares as reported in the press), crude import dependence 88.7 % in 2025–26, provisional (Rajya Sabha reply, July 2026), food and drink a little over a third of the CPI basket (base 2024), deposit insurance ₹5 lakh (DICGC), Sensex 2008 fall (20,873 on 8 Jan, 8,510 on 27 Oct, closing). **Recheck the budget bars each February** (`government()` in the drawing script, and the text of `government.json`).
- A ripple states the usual direction and says so. Where economists disagree, say that they do.
- It explains; it never tells anyone what to buy or sell.
- Nothing may name the admin or his work.

## Answering a request (`ref` = `economy/<id>`)
As in `status/class-hvac/building.md`: draw the named part (4–8 parts inside it, own drawing, 2–3 layers, links, a paper task), or add the layer or ripple the note asks for. One part per request, data only, no app code. Then `node scripts/build-index.mjs`, look at `#/economics/map/<id>` at 390 px in light and dark, and run `node tests/smoke.mjs http://localhost:4173/ng/ hvac`.

## Look
Thin ink lines as in the building, one colour per place, **green dashes = money on the move**, gold only for where to go next and for the place a ripple has reached.

## Drawn so far (22 Dec 2026: 13 drawings)
- **The economy** (first page) with five ripples: interest rate up, oil dearer, rains fail, a new highway, a share crash.
- **Micro:** homes, markets → the price, firms. **Money:** banks, the share market → one share. **Macro:** the central bank, the government, the lookout → inflation. **World trade.**

## Next
Only what Niyaz requests. Natural candidates: the index, the repo rate, the exchange rate, unemployment.
