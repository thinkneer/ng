# Management: one working day, seventeen business books

_Niyaz, 23 Dec 2026, with seventeen one-page book summaries: "In management (make book it visible to only me). Now its only value chain, along with it need these lessons and with beautiful day to day uae work like hvac background examples to implement in daily life not just theory."_

`#/management/lessons` (Career → Management), **admin only** (`ADMIN_ONLY_CLASSES` in `app/access.js`). A drawn map (`app/maps.js` → `lessons`, page `app/views/building.js`), no book and no entry in `data/classes.json`.

## Files
| What | Where |
|---|---|
| One page | `content/class-management/lessons/<id>.json` (`schemas/building.schema.json`); `day` = the first page |
| Its drawing | `content/class-management/lessons/<id>.svg`, written by `scripts/art/lessons.py [id …]` |
| Index | `data/management-lessons.json`, written by build-index (commit it) |
| Used at work | on the phone, `progress.lessons` |

## The day (100 lessons)
Early morning: `effective` · `goal` · `output` · `spin`. Late morning: `positioning` · `ogilvy` · `offers` · `adventures` (four lessons). Afternoon: `hard` · `creativity` · `innovator` · `chasm`. Evening: `zero` · `strategy` · `powers` · `outsiders` · `emyth`. Six lessons each otherwise. The first page also has six troubles at work (`ripples`), each a path through the lessons.

## Shape of a page
*The moment* (hour, place, book and year) → numbered lessons: the idea in two to four sentences, `**On the job.**` one invented case with numbers, `> **Do this.**` one act small enough for this week → *Where it bends* (what the book gets wrong or has not shown) → one or two problems in `solve`, their sums checked → a paper task → links. One picture a page that holds the main idea, gold on the thing to remember.

## Rules
- Our own words, cases and drawings. Never text from the books or from the summaries he sent, no covers. Titles of lessons are ours too.
- The firm is **Barchan** from the value chain, and its numbers hold here: 200 chillers a year at AED 400,000, 271,000 comes with each, so one more brings 129,000; AED 18.6 million a year shared; margin 7.2 million. Test bay: 48 h a week, 12 h a chiller. People: Meera (factory), Omar (sales), Layla (design), Farid (site), Joseph (service), Mr Haddad (consultant), Noura (hotel plant), Rashid (friend, six vans).
- Everything is imagined and says so. Nothing names or hints at the admin, his work or his employer: the files are public.
- Facts checked 23 Dec 2026: midday break 15 June to 15 September, 12:30 to 3; labour law notice 30 to 90 days, dues within 14 days, no-compete at most two years; King and Baatartogtokh 2015 (77 cases, about 9 %). Recheck when a page is touched.
- `$` starts a formula in the text: write *100M Offers* there.

## Answering a request (`ref` = `lessons/<id>`)
"Go deeper: <lesson>" = add one more case or a harder problem after it. A new book = a new page with `in: day`, a cell in `day()` and a drawing of its own. Data and drawing only. Then `node scripts/build-index.mjs`, look at 390 px in light and dark, `node tests/smoke.mjs`.

## Next
His verdict on this first try, and which part of the work he wants more examples from (sales and tenders, design, projects and site, leading a team). For now all four are mixed.
