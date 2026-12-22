# Economics from First Principles (class `economics`, after Class 12)

Admin request, 21 Dec 2026: "Add a subject after 12" for Economics, with an X explainer post added to the notes. Route `#/economics/econ-first-principles`, folder `content/class-economics/general/econ-first-principles/`.

## Rules
- Depth-first (CLAUDE.md §1e): roadmap first, Problems tab by depth, worked solutions as Approach → Given / To find / Model / Solution → boxed answer → Check → tip → Where people slip → Going further. No marks, minutes, exams or boards on screen.
- Visible to every member; read in order (`LOCKED_CLASSES`). Nothing may name the admin or his work.
- Our own words, numbers and drawings. Economists' ideas are told in our words with the year; no quotes longer than 8 words. Every number in a worked answer is computed before commit.
- Question labels: `Lecture-style` (ideas), `Field-style` (real firms, families, cities), `Estimate-style` (growth and orders of magnitude). Ids `efp-<ch>-qNN`, new ones at the end.
- Every chapter: You need from earlier box, one quick check per section, In one breath per section, 2+ mnemonics, an `ng-figure` + `ng-draw` for each graph students must draw, an `ng-graph` or `ng-numerical` per relation, 15–30 Dictionary links (economics senses use `subject: "econ-first-principles"`).
- X posts: admin-only `aside.x-link` cards (§1e); students get our own redrawn figure with a credit line when the visual is worth having. X cannot be fetched from the build container: the admin pastes the post's text or a screenshot.
- Built on request only (§6a): one chapter per request.

## Plan (20 chapters, 5 stages; roadmap.json)
I Thinking like an economist (1–3) · II How markets work (4–8) · III When markets fail (9–12) · IV The whole economy (13–17) · V India and the world (18–20).

## Done
- 21 Dec 2026: class set up (data/classes.json, app support, schemas), roadmap, subject plan, Ch 1 *Scarcity, Choice and Opportunity Cost* (notes, must know, key equations, 12 cards, 24 problems), 5 new Dictionary entries (sunk cost, incentive, marginal benefit, command economy, specialisation) + an economics sense of marginal cost.

- 21 Dec 2026: Ch 0 *Economics in Sixteen Ideas*, a one-sitting map of the book built from the admin's X post (@BookNoteApp, "Economics Explained in 8 Pages", sent as 8 screenshots): the same sixteen ideas in our own words with Indian examples (RBI 4 % target, rupee figures), 10 redrawn SVG figures each credited "Idea from a chart by @BookNoteApp on X" (no link for students), an admin-only `x-link` card, 14 cards, 24 problems, 12 new Dictionary entries + an economics sense of division of labour. Facts checked: Smith 1776 pins, Hayek 1945 tin, rule of 70, BoE 2014 (97 % deposits, UK), RBI target 4 % ± 2 % through March 2031.

- 22 Dec 2026: `#/economics` now opens the economy map (`status/class-economics/map.md`); this book is under *See as a book*. When a chapter is written, link its sections from the map's places (`read`, `problems`). Dictionary: exchange rate, unemployment, business cycle, stock index.

## Open
- No Big ideas timeline yet (add one with Ch 2–3: Smith 1776, Ricardo 1817, Bastiat 1850, Robbins 1932).
- Optional SQL: `admin_create_user` / `group_save` do not list `economics` (like `ai`); only needed to create members whose class is Economics.

## Next
Ch 2 Trade and Comparative Advantage, when requested.
