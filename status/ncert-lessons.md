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
### Sources and tools
- Drive's download limit is about 10 MB: big Science PDFs (Exploration, Class 9) fail `download_file_content`. Then read with `read_file_content` (text only) and say in the recipe row that `reflow()` was not run; try again when a smaller copy exists.
- **Big PDFs come from ncert.nic.in** (allowed since 10 Dec 2026, evening; letsencrypt.org too). Its certificate chains to Let's Encrypt's new *ISRG Root YE*, which the container does not trust yet, so add that root **for the fetch only** (never `-k`): `curl -sS -O https://letsencrypt.org/certs/gen-y/root-ye.pem`, `cat /etc/ssl/certs/ca-certificates.crt root-ye.pem > /tmp/ncert/bundle.pem`, then `curl --cacert /tmp/ncert/bundle.pem -o /tmp/ncert/<code>.pdf https://ncert.nic.in/textbook/pdf/<code>.pdf`. Test the recipe with the real `reflow()`: serve the app (`node scripts/serve.mjs 4173 --test`, root `/ng/`), and in Playwright `import('/ng/app/books.js')`, `readPdf(blob)`, `reflow(pages, recipe)`; check every `sec` block appears and look for junk headings. Science tables (Table 12.3, phylum tables) read badly: `skip` them and `drop` lone tick marks like "X". Class 9 Science ch-10 (iesc110) still needs this check.
- Maths and Science books: use the recipe flag `"maths": true` (Reader changes, 10 Dec) so pieces of printed equations become one *Equation (n)* line.

### Writing notes
- Innovations now have homes (CLAUDE.md §4h, 10 Dec): discovery cards and side notes in notes.md, `ng-lab` living diagrams (lens-bench, field-lines), `sheets.md` derivation sheets and famous problems, the subject's `timeline.json`. Use these before inventing a new format.
- Error-clinic boxes (three wrong answers and why) and living graphs (`ng-graph` with sliders) were the first two innovations tried (Class 12 Physics ch-01, Class 9 Science ch-10); judge them in later runs and say which students would use.

### Carry into Class 10
_(write when Class 9 is finished)_

## Run notes (newest first)
- 2026-12-10 · Class 9 Science ch-01 (Exploration, nature of science): a chapter of ideas with no headings or exercises clicks when every idea gets **one concrete case the student can hold** (cricket shot → model, fuel tanks → units, Lind's sailors → fair test, eclipse forward → checking claims) and one paper task. Write our own `##` headings from the book's paragraph topics and map each to a paragraph opening in the recipe.
- One experiment can carry a whole "thinking" chapter: the falling-ruler reaction-time lab uses model, assumption, prediction, repeats, mean and estimate at once, and gives an `ng-graph` + `ng-numerical` with real numbers. Look for such a lab in every concept-only chapter.
- Estimation teaching works as S-Q-E (see, quantify, estimate) plus a **sense check by a second route**; body-based estimates (blood per day, breaths per day, heartbeats in a life) are the most memorable and carry the silent health depth.
- Dictionary: an entry's file is the **first letter of its id**, not of its word; "law (scientific)" with id scientific-law must go in s.json, so name such words "scientific law". Drop anchors in a recipe are also capped at 6 words.
- Book layout: the Exploration chapters put *Meet a Scientist* and *Pause and Ponder* panels in the margin beside body text; the reader merges their lines with the body line on the same baseline. Neither `columns` nor a layout map fixes it (written up for the Site chat). Note such pages in the recipe row instead of fighting them.
- Display maths over ~22 characters per line (a mean of five numbers with units) fails content-check on 360 px: split it into two `$$` lines from the start.
- 2026-12-10 · Class 9 Science ch-13 (Earth as a System): a systems chapter clicks when every section ends on **cause → effect across spheres** (less snow → lower lake → less grass); the quick checks that worked best asked "which sphere?" and "what changes next?". Start the chapter with one drawn scene holding all five spheres and come back to it.
- Earth-science numbers are few, so make them count: E = I × A × t ending in "1 kWh = 3.6 MJ = one unit on the bill", absorbed = (1 − albedo) × incoming, and 6.5 °C per km; an `ng-graph` with `max(0, cos(...))` gives a living latitude–season picture with no new app code.
- Figures: a pin placed on a short arrow hides the arrow. Draw arrows long enough that the pin sits on the tail and the head stays visible (pressure-belt winds). Arrow labels in a 360-unit drawing at font 9 are too small on a card: give the card its own copy without the small labels and larger box text.
- Recipe: this book's bullets are a symbol-font "y" that maths mode turns into *Equation* links: `drop` "y". Running heads can come out letter-spaced ("Earth as a S ystem"): drop that spelling too. Tables (13.2) read as one jumbled line: `skip` them to the next section anchor. Rotated figure labels still leak as one-letter equations; only a layout map fixes those.
- `sheets.md` takes only `## Derivation sheet:` and `## Famous problem:` headings (build error otherwise); a "diagram sheet" idea goes to the Site chat list, not into the file.
- 2026-12-10 · Class 9 Science ch-12 (Diversity and Classification): a classification chapter clicks when it is taught as **questions you ask an organism** (nucleus? one cell or many? wall of what? makes food?), drawn as a key, then used once on a tricky case (yeast). Lead with the key, then the kingdoms.
- Biology "list" chapters run long: the first draft was 4 170 words. Plan ~180 words a section and move one-fact stories (sacred groves, worm hygiene, mangroves, purple frog) into side notes from the start; the build counts 3 600 as the ceiling.
- Phone width: ng-compare / ng-fill cells must stay short (2–3 words; examples, not lists) and 3 columns at most; a 4-column fill and long example cells both scrolled sideways. Model answers: use bullets, not Markdown tables.
- Card fronts: a formula card's `legend` symbol column is narrow (4.5 rem); use "1st = …", never a long word before `=`. Card backs ≤ ~110 characters to stay within 4 lines.
- `\dfrac{{{p}}}{{{N}}}` breaks the {{…}} template: put spaces inside, `\dfrac{ {{p}} }{ {{N}} }`.
- The Exploration Science PDFs (ch-10, ch-12) are all over Drive's 10 MB limit, so every Class 9 Science recipe so far is unverified by reflow(); collect them for one check when Niyaz adds the PDFs in the app.
- 2026-12-10 · seeded from the first two runs (Class 12 Physics ch-01 NCERT pass, Class 9 Science ch-10 new chapter); see the Run log in `status/ncert-queue.md`.
