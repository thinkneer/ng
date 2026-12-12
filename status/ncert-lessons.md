# NCERT lessons · notes from each run to the next (admin decision, 10 Dec 2026)

_Niyaz: "on the go learn and improve note taking … leave notes for AI … so that when it comes to Class 10 the quality of notes improves." The NCERT task (`status/ncert-queue.md`) goes class by class, 9 → 10 → 11 → 12. Every run **reads this file first and applies it**, and **writes to it last**. CLAUDE.md always wins over a lesson; a lesson that seems to clash with CLAUDE.md goes under "Ideas for the Site chat" in the queue file instead._

## Standing rules from Niyaz (apply every run; never move or condense these away)
- **Science is written for a future doctor, silently** (10 Dec 2026). Class 9–10 Science and Class 11–12 Physics, Chemistry and Biology: write as if the student will one day study medicine. Deep concepts, not just exam lines; strong Biology and Chemistry foundations; links to the human body, health, disease, medicines and lab practice wherever they genuinely fit (e.g. sound → hearing and ultrasound, atoms → isotopes in scans, reproduction → human health). **Never say this on the site:** no mention of doctors, medicine as a career, NEET or entrance exams as the goal (CLAUDE.md §1 keeps entrance prep paused). It shows in the depth and the examples, not in words.
- **Maths stays strong too.** Clear reasoning, enough worked examples and practice; it is not second to Science.

## Rules for this file
- **Run notes:** 3–6 short lines per run, dated, under the newest-first list below. Write what you can now do better and why, in plain words, e.g. "I can now tell when a Class 9 student needs a worked example before the definition: …", "The Exploration books put the key activity in a box that pdftotext splits; anchor on the box title", "Students lose marks on …; a quick check right after the formula catches it".
- Good notes are about: what made a section click (order, picture, analogy, story), what the book's layout needed in the recipe, mistakes you made and fixed (build, content-check, numbers), what a student of this class finds hard, which innovation worked, and what to carry into the next class.
- No book text, no Drive ids, no personal details. One idea per line.
- **Condense** every 8th run, or when Run notes pass about 40 lines: fold them into **Lessons** (merge repeats, drop what is now routine, keep the sharpest wording), then delete the folded notes. Keep the whole file under about 6 KB.
- Before moving to a new class, write a short **Carry into Class N** block under Lessons: what changes for older students (depth, pace, board weighting, derivations) and what stays.

## Lessons (condensed; apply every run)
_Condensed on 12 Dec 2026 (run 7) from the run notes of Class 12 Physics ch-01 and Class 9 Science ch-10, 12, 13, 01, 02, 03._

### Sources and tools
- **Big PDFs come from ncert.nic.in** (allowed since 10 Dec 2026; Drive's download limit is about 10 MB, so most Exploration PDFs fail there). Its certificate chains to Let's Encrypt's *ISRG Root YE*, which the container does not trust yet, so add that root **for the fetch only** (never `-k`): `curl -sS -O https://letsencrypt.org/certs/gen-y/root-ye.pem`, `cat /etc/ssl/certs/ca-certificates.crt root-ye.pem > /tmp/ncert/bundle.pem`, then `curl --cacert /tmp/ncert/bundle.pem -o /tmp/ncert/<code>.pdf https://ncert.nic.in/textbook/pdf/<code>.pdf`. Class 9 Science ch-10 (iesc110) still needs its recipe checked this way.
- **Quickest real `reflow()` test:** `node scripts/bookmap.mjs /tmp/<code>.pdf <chapter folder> --review` (no `--write`). It prints "N notes sections linked"; read `/tmp/bookmap/<code>/items.txt` for junk headings and label pieces. Playwright is only needed for figures.
- **Exploration recipes:** `"maths": true`; `drop` the running heads ("Exploration|Grade 9", the chapter title, letter-spaced variants) and the "y" bullet glyph; `skip` each table from its title to the next body sentence; end a figure skip at its caption so the caption stays. A drop or skip anchor is a **segment prefix** (over 3 characters it matches as a prefix), so never drop a common word ("plant", "solution", "soil"); unique figure-label words can be dropped one by one and then fall into the picture block (Fig. 3.19 in ch-03). Known limits: margin panels (*Meet a Scientist*, *Pause and Ponder*, *Ready to Go Beyond*) merge with the body; rotated labels show as *Equation*; so no `bookmap.json` yet for these chapters (Site chat idea).
- `sheets.md` takes only `## Derivation sheet:` and `## Famous problem:` headings. `chapter.json → summary` is at most 300 characters.
- **Dictionary:** an entry's file is the first letter of its **id** (a new letter file needs `$schema`, `letter`, `entries`; x.json was made for xylem). Before linking, check the entry's senses for the **same subject and class** (`nucleus` has only the atom's Class 9 sense); add a Class 9 science sense to an entry from another subject (neuron) rather than a new id. Keep links to about 25–30 a chapter.

### Writing notes
- **One concrete case per idea, and one question running through the chapter.** Cell: the factory line (ribosome → ER → Golgi → vesicle → membrane). Classification: questions you ask an organism, drawn as a key. Earth: cause → effect across spheres. Tissues: "how does the shape of these cells suit the job?", with one everyday object each (potato, coriander stalk, coconut shell, straw for xylem, door hinge for the knee).
- **Find the one experiment that carries a concept chapter** (falling-ruler reaction time in ch-01, onion root tips in ch-03) and give it an `ng-graph` + `ng-numerical`; `min`/`max` make steps (a cut root: `r*min(x,3) - min(1, max(0,(x-3)*100))`).
- **Give every biology idea a number:** magnification, field-of-view cell size, % mass change, SA/V = 6/a, 2ⁿ, ring width = radius ÷ rings, plasma = 55 %, signal time = d ÷ v, and cross-chapter ones (forearm as the ch-07 lever: biceps pulls 8 × the load). Biology chapters then get real `ng-numerical` quick checks.
- **Silent health depth, one sentence at the exact concept, never a "health" section:** saline drip, penicillin and walls, anaemia and iron, pus, sprains, heart attack and cardiac muscle, cancers starting in epithelia, marrow transplants for thalassaemia.
- **Body activities become quick checks:** touch the elbow, fold the ear, wiggle the fingers, lift the knee → a "which tissue?" fill.
- **Length:** plan about 180 words a section; one-fact stories go into side notes or discovery cards from the start (3–5 discovery cards a chapter); the build ceiling is about 3 600 words.
- **Phone:** `ng-compare` / `ng-fill` at most 3 columns with 2–3-word cells; model answers in bullets, not tables; display maths at most ~22 characters a line; write `\dfrac{ {{p}} }{ {{N}} }` with spaces.
- **Figures:** labels in one right-hand column with leader lines, pins on the drawn part at least ~30 units apart (move the drawing, not just the pin); a narrow drawing in a wide viewBox renders small, so crop the viewBox (`24 0 290 260`); arrows long enough that a pin leaves the head visible. Card copies of a figure drop the small second-row labels and use font 12 (labels under 9 px on a 360 px card are a WARN).
- **Seeing figures:** blocks render lazily; run `_renderAll()` on every `.prose`, then screenshot each `[data-ngb]` element (block ids are not on the element). Plain `<figure id>` figures can be found by id.
- **Cards:** every card needs `svg` or `tex` (a ref to a notes figure is fine); `legend` symbols short ("1st = …"); backs at most ~110 characters.
- **Innovations:** use CLAUDE.md §4h homes first: discovery cards, side notes, `ng-lab`, `sheets.md` famous problems (two a chapter work well: one force or number puzzle, one body estimate), the subject `timeline.json`. Living graphs with sliders are the most reused innovation so far; the error clinic was tried once (Class 12 Physics ch-01).

### Carry into Class 10
_(write when Class 9 is finished)_

## Run notes (newest first)
- 2026-12-12 · Class 9 Science ch-03 (Tissues): a "list of tissues" chapter clicks when one question repeats in every section (*shape suits job*) and each tissue has an object the student can touch or picture; the quick checks that worked were short fills built from the book's own body activities.
- Cross-chapter numbers made biology solid: the forearm as a ch-07 lever (biceps pulls 8 × the load, gains 8 × the speed), nerve signal time, red cells made per second (~2.4 million) in Sheets. Look for one such link in every biology chapter.
- Recipe: `bookmap.mjs --review` gave the real `reflow()` result in one command (18/18 sections); dropping the carrot-figure label segments one by one moved them into the picture block without losing body lines. Compare items.txt before and after every drop.
- Pins: the knee drawing sat in a wide viewBox and its pins overlapped; cropping the viewBox enlarged it more than moving pins did.
