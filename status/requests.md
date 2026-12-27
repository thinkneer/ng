# Read and request: how the 4-hourly run works

_Admin decisions, 19 Dec 2026 (Niyaz): "Rather than creating everything in one go … I read a book and request a new chapter. Scheduler runs every 4 hours, picks what is requested (only by admin) and makes those things." · "No new request → it doesn't create anything." · "This goes for NCERT and everything from now." · "For existing chapters and books: request upgrade, and let me type what is needed." · "Nothing gets created until requested, within 4-hour limits, and it can carry on in the next run: small blocks of creation." · "Whenever you create something remember our rules, logics, decided plans; just improve things over it, nothing over the top."_
Rule: CLAUDE.md §6a.

## Pieces
| Piece | Where |
|---|---|
| Table, admin-only rows, run functions | `supabase/migrations/015_requests.sql` (Niyaz runs it once in the SQL editor) |
| App: buttons, upgrade box, suggestions, `#/requests` | `app/requests.js`, `app/views/requests.js` (hooks in chapter.js, reader.js, subject.js) |
| Books like a finished book (names only) | `data/suggestions.json` (`schemas/suggestions.schema.json`; build-index checks keys) |
| The run's door to Supabase | `scripts/requests.mjs open · progress · done` |
| Run key | `/mnt/project-files/requests/run-key.txt` (private project folder; never committed; its SHA-256 is in 015) |
| Network | the cloud environment allows `kschtxkqurkzhfencyko.supabase.co` (added 19 Dec 2026) |

## Request kinds
- `chapter`: write that chapter (class, subject, chapter id). Done when it is written; the admin's phone also marks a chapter request done once the chapter is in the index.
- `chapter` with class `ai`, subject `road`, chapter `mile-<n>`: build that one milestone of the AI road, and no other (`status/class-ai/road.md`). An `upgrade` with subject `road` changes `content/class-ai/road/<chapter>/`.
- `upgrade`: change a written chapter (chapter id set) or a whole book (chapter empty; `ref` = `library/<id>` for a Library book) exactly as the note says.
- `upgrade` with `ref` = `building/<part>`: a part of the HVAC building (`#/hvac`). Draw that part, or add the layer the note names, as `status/class-hvac/building.md` → *Answering a request* says; data only, no app code. Done route: `#/hvac/building/<part>`.
- `upgrade` with `ref` = `economy/<part>`: a place or part of the economy map (`#/economics`, every member sees it). Same job, by `status/class-economics/map.md` → *Answering a request*.
- `upgrade` with `ref` = `value-chain/<id>`: a page of the value chain (`#/management/chain`, admin only), by `status/class-management/value-chain.md` → *Answering a request*.
- `upgrade` with `ref` = `lessons/<id>`: a page of the working day (`#/management/lessons`, admin only), by `status/class-management/lessons.md` → *Answering a request*.
- `book`: `ref` empty = set up that subject (it exists in classes.json as coming soon) with roadmap/plan and chapter 1. `ref` = `<book key>#<suggestion id>` = a suggested book: add it the way its kind belongs (a Library work with intro + Kindle link per §4g, a piece in full per collector's pieces if free and short, or a new book after Class 12 with its own status file); if unsure where it belongs, build the smallest sensible start and say so in the done line.
- `article`: a link the admin pasted in *My articles* (`#/articles`). Write our notes straight to Supabase as `status/articles.md` says: no branch, no PR, nothing about it in the repo.
- `private`: a question in the private guide (`#/guide`). Answer it straight in Supabase as `status/private-guide.md` says: no branch, no PR, and nothing about it anywhere else.
- `suggest`: add 3–6 real titles (checked: author, year) for `ref` (the book key) to `data/suggestions.json`.

## The run, step by step (the scheduled task's prompt says the same)
1. Run order (§6 step 7, `status/run-order.md`).
2. `cd ng && NODE_USE_ENV_PROXY=1 node --no-warnings scripts/requests.mjs open`. `[]` → end at once: no branch, no PR, no message beyond one line. Exit code 2 → say why in one line and end.
3. Take the oldest open request (read its `result`: a line from an earlier run means carry on from there). Read CLAUDE.md, the subject's status file, the roadmap/plan and the chapter recipe for its class. Before every story drawing follow CLAUDE.md §4c *Picture brief before every story drawing* (hidden brief above the plate, then pen-and-ink with `scripts/art/ink.py`). Build one small block that ends well inside 4 hours (one chapter with all its layers, or one upgrade, or one book set-up + chapter 1). If time is left and the next request is small, take it too.
4. build-index + content-check, PR, merge (§6 step 6), status file updated.
5. `done <id> "<what was built> · <route>"`, or `progress <id> "<how far, what is next>"` when it did not fit.
6. One short summary: what was built, links, what is still open.

## Scheduled task
**On.** Paused on the morning of 23 Dec 2026, switched back on that evening (Niyaz: "Yes"), at times that fit between the NCERT and likely-questions runs.
`ng: build requested chapters (every 4 h)` (trig_01SH4aP7oqByxcuHJXFEPStU), 4:04, 8:04, 10:04, 14:04, 16:04, 20:04 and 22:04 Dubai time, a new thread per run named `ng: requests run`.

## Log
- 19 Dec 2026: built (PR in thread "Build read-and-request chapter system"). Suggestions seeded for Alice and HVAC History.
- 19 Dec 2026: Read in order for every member (app/locks.js; CLAUDE.md §6a): AI, Feynman, HVAC and Alice open a chapter at a time, 2 new chapters per 4 hours; NCERT never locks (Niyaz).
- 19 Dec 2026 (request run): suggestions for उसने कहा था (Guleri: सुखमय जीवन, बुद्धू का काँटा; Premchand: पूस की रात, कफ़न; Prasad: आकाशदीप), request 98aa705f.
- 19 Dec 2026 (Niyaz, after the pause until Wed 23 Dec): build all five उसने कहा था suggestions, one per run, as collector's pieces in full where free (§4g, §4f). **Copyright check before building:** सुखमय जीवन, बुद्धू का काँटा (Guleri, d. 1922), पूस की रात (1930) and आकाशदीप (1929; Prasad d. 1937) are free in India and the US. **कफ़न (1936) is free in India (Premchand d. 1936) but still protected in the US until 1 Jan 2032** (published + 95): no full text; build it as a protected work (our note, ≤ 3 famous lines, Read on Hindwi / Kavita Kosh) and say so in the done line.
- 19 Dec 2026 (Niyaz in a thread, outside the pause: "make one story live now, one by गुलेरी"): सुखमय जीवन built as a collector's piece, request d4a8f9f0 marked done. बुद्धू का काँटा, पूस की रात, कफ़न, आकाशदीप stay open for the Wednesday run.
- 22 Dec 2026 (request run): बुद्धू का काँटा built as a collector's piece in full (request 29d673b5). Still open, oldest first: पूस की रात (full text), कफ़न (protected in the US until 2032: note, ≤ 3 famous lines, Read on link), आकाशदीप (full text).
- 22 Dec 2026 (request run, evening): पूस की रात built as a collector's piece in full (request 906bf926), with three suggestions for its last page. Still open, oldest first: कफ़न (note, ≤ 3 famous lines, Read on link), आकाशदीप (full text).
- 22 Dec 2026 (same run): कफ़न built as a protected work (request 70339c7d): intro, note, two famous lines, Read on Hindwi; no full text until 1 January 2032 (Hindi printing *चाँद*, April 1936; Urdu *जामिया*, December 1935; dates from *प्रेमचंद रचनावली* खंड 15). Still open: आकाशदीप (full text; hi.wikisource has scans of old story collections, look there first).
- 22 Dec 2026 (request run, night): आकाशदीप built as a collector's piece in full (request 2ae1f901), with three suggestions for its last page (stories from the same 1929 book, on hi.wikisource). All five उसने कहा था suggestions are now done; nothing else was open.
- 27 Dec 2026 (request run): the compressor of the air-cooled chiller drawn and opened into eight parts in the HVAC building (request d3c54db4). Nothing else was open.
- 27 Dec 2026 (request run, evening): the chiller's water in and out drawn and opened into eight parts in the HVAC building (request a620feac). Nothing else was open.
