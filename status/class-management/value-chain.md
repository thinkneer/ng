# Management: the value chain, to mastery

_Niyaz, 22 Dec 2026: "Career to have management too, and the concept i want to master is value chain by michael porter. Only one topic but must make me master."_

`#/management/chain` (Career → Management → The value chain). **Admin only since 23 Dec 2026** (Niyaz: "visible to only me"). One topic to mastery; the seventeen business books he asked for on 23 Dec stand beside it as a second map (`lessons.md`). A new topic comes only when Niyaz asks for one.

It uses the drawn-map page of HVAC and Economics (`app/maps.js`, `app/views/building.js`), but has no book, no chapters and no entry in `data/classes.json`: Career lists it from `app/maps.js` + `app/views/career.js`.

## Files
| What | Where |
|---|---|
| One page | `content/class-management/map/<id>.json` (`schemas/building.schema.json`) |
| Its drawing | `content/class-management/map/<id>.svg`, written by `scripts/art/value-chain.py [id …]` |
| Index | `data/value-chain.json`, written by build-index (commit it) |
| Done on paper | on the phone, `progress.valuechain` |

Format as in `status/class-hvac/building.md`. Added here: `solve[]` (`id`, `title`, `q`, `check`), problems for paper whose check opens on a tap; `parts` may be left out, so a page is complete by itself.

## The path (24 pages, in walking order)
1. **The chain** (first page: the idea, the firm, how to master it, five *What happens if…*), then the nine activities and the margin.
2. **Eight skills:** cost it · cost drivers · links · being different · the value system · a rival · choose (fit, trade-offs) · limits (value shop and network, digital, what the chain does not show).
3. **True cases:** IKEA, Southwest, Aravind, Amul.
4. **The master's test:** a new firm (Subah Batter), six tasks with checks, a ten-line mastery list, then a real firm of the reader's own.

## The numbers must stay consistent
**Barchan Chillers** (imagined, Gulf coast): 200 chillers a year at AED 400,000. Cost 364 (thousand): inbound 10, operations 262 (parts 220 + own work 42), outbound 12, marketing 24, service 14 (start-up 8 + warranty 6), procurement 4, technology 16, people 6, infrastructure 16. Margin 36. Of the 364, 271 comes with each chiller and 93 is AED 18.6 million a year shared by 200.
**Lowline** (imagined rival): price 340, cost 310 = 6, 236, 26, 12, 8, 3, 6, 3, 10 in the same order.
**Value system:** owner pays 460 = part makers 187 + 33, Barchan 144 + 36, contractor 40 + 20.
**Subah Batter:** ₹80 a pack, cost 72 = 2, 37, 11, 6, 7, 1, 2, 1, 5; 10,000 packs a day.
The drawing script checks these totals. Change a number in one place and every page that uses it must follow.

## Rules
- Own words, own firm, own drawings; Porter's text is never copied. Sources are named on the first page and on each case.
- Imagined firms are called imagined. Case facts carry a source, the labels in the drawings included (checked 22 Dec 2026); a claim by an interested party is called a claim (Amul's farmer share). Recheck Southwest, Amul and Aravind figures when a case is touched.
- Nothing may name the admin, his work or his employer. Barchan is not modelled on any real firm.
- No `$` for dollars in the text (it starts a formula).

## Answering a request (`ref` = `value-chain/<id>`)
"Go deeper: <layer>" = add one or two layers after it, or a harder problem at the end of `solve`. A new case = a page with `in: value-chain`, listed in `value-chain.json` under *True cases* and drawn on the first page. Data and drawing only, no app code. Then `node scripts/build-index.mjs`, look at 390 px in light and dark, `node tests/smoke.mjs http://localhost:4173/ng/ hvac`.

## Next
Only what Niyaz requests. His verdict on this first try is still to come.
