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
_Condensed on 13 Dec 2026 (run 13) from the run notes of Class 12 Physics ch-01, Class 9 Science ch-01 to ch-06, ch-10, ch-12, ch-13, English poem-08 and Maths ch-01, ch-02._

### Sources and tools
- **Big PDFs come from ncert.nic.in** (Drive's download limit is about 10 MB). Its certificate chains to Let's Encrypt's *ISRG Root YE*: add that root **for the fetch only** (never `-k`): `curl -sS -O https://letsencrypt.org/certs/gen-y/root-ye.pem`, `cat /etc/ssl/certs/ca-certificates.crt root-ye.pem > /tmp/ncert/bundle.pem`, `curl --cacert /tmp/ncert/bundle.pem -o /tmp/ncert/<code>.pdf https://ncert.nic.in/textbook/pdf/<code>.pdf`. Class 9 Science ch-10 (iesc110) still needs its recipe checked this way. Maths PDFs (2–3 MB) come from Drive.
- **CBSE curriculum PDFs** (cbseacademic.nic.in) are blocked for curl but readable with WebFetch: check unit marks there before setting up a subject.
- **Recipe test in one command:** `node scripts/bookmap.mjs /tmp/<code>.pdf <chapter folder> --review` (no `--write`) prints "N notes sections linked"; read `/tmp/bookmap/<code>/items.txt` after every change. `sections` go in **book** order. A `skip` whose `to` is never found swallows the rest of the chapter: after adding skips, check the section count and the last item again.
- **Exploration (Science) recipes:** `"maths": true`; `drop` the running heads and the "y" bullet glyph; `skip` tables from title to the next body sentence; end a figure skip at its caption. Drop/skip anchors are **segment prefixes** (over 3 characters), so never drop a common word. Margin panels merge with the body and side-by-side tables can't be skipped: no `bookmap.json` for these yet.
- **Ganita Manjari (Maths) recipes:** start at "N.1 Introduction", end before "Chapter Summary"/"Chapter summary" (check the case), drop the two running heads, `maths: true`. Small-caps headings extract with odd capitals. Graph tick labels come out as *Equation* items; only skips whose `from` is a whole extracted segment work (e.g. "(4, 12)", "3y = 2x y = x"), so test each one. No bookmap yet (map check reads blocks back differently).
- **Build rules that bite:** `sheets.md` takes only `## Derivation sheet:` / `## Famous problem:`; `summary` ≤ 300 characters; `ng-numerical` `tol` > 0; `ng-compare` rows start with an aspect cell and show an empty first header (use a 2-column `ng-fill` for lists); card `legend` items contain "="; `[[shown|id]]` order (`[[axes|axis]]`).
- **Dictionary:** the file is the first letter of the **id**; insert new entries at their sorted place and write back with `json.dumps(…, indent=1)` + newline (never re-sort the file). Check the senses for the same subject and class before linking; add a sense to an existing entry (slope, neuron) rather than a new id. 18–30 links a chapter.
- **Timeline file:** one event per line; insert lines by year as text (re-dumping reformats the file). Wikimedia: `index.php?action=raw` for the licence; `upload.wikimedia.org/wikipedia/commons/<a>/<ab>/<name>` for the original when it is small; resize to 400 px.

### Writing notes
- **One concrete case per idea and one question through the chapter.** Cell: the factory line. Tissues: "shape suits job". Mixtures: "how are the parts different?". Motion: where → how fast → how fast that changes. Forces: the opening puzzle answered by all three laws at the end. Linear polynomials: *start + step × how many*, from expressions to the line.
- **Find the experiment or object that carries the chapter** (falling ruler, onion root tips, bus braking, matchstick row) and give it an `ng-graph` + `ng-numerical`. `min`/`max` make thresholds and steps.
- **Give every idea a number**, in biology too (magnification, SA/V, % change, signal time), and look for one cross-chapter number (forearm as a lever).
- **Silent health depth:** one sentence at the exact concept (saline drip 0.9 %, a drip bag as linear decay, body temperature 37 °C = 98.6 °F, whiplash, bent knees), never a "health" section.
- **Maths:** every book exercise idea becomes one worked example with **our own numbers** plus one quick check; story problems retold in a line, never copied. One idea in three places works best (a living graph, a Sheets famous problem, the last la5). Graph chapters: one labelled `ng-figure` per graph type plus one `ng-graph` with sliders; a curve can be a difference with `max(0, …)`.
- **Literature:** one picture can carry a short poem (stanza labels on one figure + `ng-draw`); the common-error clinic (three `:::tip Wrong: …` boxes + a wrong → right fill) fits well.
- **Traps at the point of error:** net force vs applied force, cancelling third-law pairs, adding years to only one age, "first 2 km" fares, brackets on negative inputs.
- **Length:** about 180 words a section; one-fact stories go into side notes or 3–5 discovery cards from the start; build ceiling about 3 600 words.
- **Phone:** tables at most 3 columns and **vertical** (a 6-column value table is a WARN: make it rows); `ng-fill` 2–3 columns with short cells; display maths ≤ ~22 characters a line, long boxed answers stacked with `aligned`; `\dfrac{ {{p}} }{ {{N}} }` with spaces.
- **Figures:** labels in one column with leader lines; pins on the drawn part, ≥ ~20–30 units from labels and from each other, never where two lines cross; crop the viewBox of a narrow drawing; widen to 320–340 if text nears the right edge. Labels crossed by lines: move them to a free side and add a dotted leader.
- **Seeing figures:** serve with `node scripts/serve.mjs 4173 --test`, open `/ng/?autologin#/9/<subject>/<chapter>`, call `el._renderAll()` on every `.prose`, then screenshot each `.ngb` element.
- **Cards:** every card needs `svg` or `tex`; backs ≤ ~100 characters; card text at font 12 ≤ ~30 characters on a 240-wide card.
- **Innovations:** CLAUDE.md §4h homes first: discovery cards, side notes, `ng-lab`, `sheets.md` (a derivation sheet + one or two famous problems), the subject `timeline.json` (1–4 events + a picture when one exists). Living graphs with sliders are the most reused; the error clinic suits literature.

### Carry into Class 10
_(write when Class 9 is finished)_

## Run notes (newest first)
- 2026-12-14 · Class 12 Chemistry ch-07 (question bank, Priority): lech202 from ncert.nic.in with the Root YE bundle again. Chemistry bank reached 4 fresh papers with this chapter; the next Priority runs are English Core.
- Organic chapters hide honest numbers in the reactions students already know: H₂ from Na (two ROH per H₂, so M from a gas volume), three Br₂ per phenol, 1 : 2 : 2 in fermentation. Pair each number with an identification so the 5-marker tests both.
- The book's "rearrangement" hint (exercise on HBr) is best mirrored with a different substrate and a different shift (methyl, not hydride): same idea, not the same question, and it catches students who learnt "always a hydride shift".
- Any `$$\ce{… -> …}$$` over about 30 characters overflows 288 px: a small regex that splits every long display `\ce` at its arrow into `aligned` fixed all of them in one pass.
- `ng-compare` cells are sized by their longest unbreakable word (Markovnikov, carbocation, salicylaldehyde); a soft hyphen (U+00AD) inside the word fixes the width without changing the text. To find which table overflows, open the notes in Playwright, call `_renderAll()` on every `.prose` and print each table's cell widths.
- 2026-12-14 · Class 12 Chemistry ch-06 (question bank, Priority): lech201 came straight from ncert.nic.in with the Root YE bundle again (Part 2 = lech201–205).
- An organic chapter gets honest numbers from stoichiometry that students skip: Wurtz halves the moles (2 RX → 1 R–R), SOCl₂ gives **two** gases (count both), yield last. A chirality clue ("optically active C₄H₉Cl") makes a clean identify-A-to-D 5-marker without copying the book's exercise.
- Counting monochlorination products is a good 3-marker when the three C₅H₁₂ isomers give 1, 3 and 4: the book's worked example uses one of them, so ask all three together instead.
- `ng-compare` cells must not hold one long unbreakable word (Stereochemistry, Configuration): the table scrolls at 360 px. Short aspect words (Product, Steps, Fastest) fixed both tables.
- Old case questions written with "[1]" inside part answers and OR schemes naming only one option: strip the bracket marks and write each scheme step as "A (or: B)".
- 2026-12-13 · Class 12 Chemistry ch-10 (question bank, Priority): **lech205 (Part 2) came straight from ncert.nic.in** with the Root YE bundle; Chemistry Part 2 is lech201–205 (ch-06 = lech201).
- A descriptive chapter still gives honest numericals from the book's own data: hydrolysis masses (water adds in: 34.2 g sucrose → 18.0 g + 18.0 g), invert-sugar rotation as the average of +52.5° and −92.4°, pentaacetate +42 per OH, glycogen units at 162 g mol⁻¹, and NCERT's enzyme Eₐ values in an Arrhenius ratio (a cross-chapter 5-marker).
- Check what the book actually says before building a number on it: mutarotation rotations (+112°/+18.7°) are not in the current NCERT, so they stayed out.
- Old Expert-sheet schemes were split badly by an earlier script ("(a) Any two" as a step); read every old scheme, not just the answer, when a chapter comes up.
- `\underline` inside `\ce{}` is risky; break long `\ce` chains with `aligned` after a bond (`…CO-NH}\\&\ce{-CH(CH3)…`) and name the bond in words.
- 2026-12-13 · Class 12 Physics ch-13 (question bank, Priority): **Class 12 Part 2 PDFs (leph2xx) are not in Drive**; fetch them from ncert.nic.in with the Root YE bundle (works). Drive holds leph104–108 only.
- KaTeX rejects a superscript on a spacing command: `\,^1_1\text{H}` fails; write `{}^1_1\text{H}`. Long nuclear equations go in `aligned`, one break after the arrow.
- A short, mostly-descriptive chapter still gives three 5-markers by joining two ideas: definition + a BE/A estimate; a derivation + an order-of-magnitude (neutron-star radius); a mechanism + a practical number (fuel running a heater). Students remember the surprising number.
- The classic traps are worth a whole question each: halve the deuterons (two per reaction), sum of radii for the barrier, atomic masses cancel electrons, sign of Q.
- Physics bank reached 4 fresh papers with this chapter: the next Priority runs are Chemistry, thinnest first.
- 2026-12-13 · Class 12 Physics ch-08 (question bank, Priority): **write JSON with raw strings.** In Python, a non-raw `"…\nu…"` becomes a newline + `u`, and `\b`/`\v` vanish (that is exactly how old Physics schemes broke: ch-05, ch-10 and ch-12 la5 schemes still show `\x08oxed`, `chi`, `lambda`, `Rightarrow`; fix them when those chapters come up). Use `r"…"` for every string with LaTeX and scan for control characters before writing.
- A thin, mostly-qualitative chapter still fills a 25-question ladder from the book's own shape: each exercise idea once with fresh numbers, each worked example turned round (read a given wave equation instead of writing one), plus the spectrum's production / detection / use table as a 3-marker.
- Direction questions are the cheapest hard questions: E along +k̂ with travel along +x gives B along −ĵ, which most students get wrong by guessing +ĵ. Put the cross product in the answer, not just the result.
- Long sinusoid expressions (`E_x=60\sin(0.52z-1.57\times10^8t)`) overflow 288 px even unboxed: stack them with `aligned` after `\sin(…z` and put the unit in a line of text below.
- SVG labels with subscripts: `i<tspan dy="4" font-size="10.5">c</tspan>`; leave ~10 units below the lowest baseline or content-check reports the drawing outside its viewBox.
- 2026-12-13 · Class 9 Maths ch-02 (Linear Polynomials): the chapter clicks as one thread, *start + step × how many*: the same two numbers are the fee and the rate in a bill, the patch and the step in a pattern, and $b$ and $a$ on the graph. Say it in every section and the slope stops being a new idea.
- "a tilts, b lifts" plus one `ng-graph` with an `a` and a `b` slider (and $y=x$ as a fixed reference curve) teaches slope, intercept and parallel lines in one place; presets for growth and decay tie it back to the earlier sections.
- Famous problems for algebra: Diophantus' age (one linear equation with four fractions; LCM 84) and "where Celsius = Fahrenheit" (−40, two non-parallel lines must meet). Both are short, old and ours to retell.
- Maths content-check WARNs came only from wide value tables (Stage 1…5 across) and a long boxed sentence: write value tables as rows from the start.
- Ganita Manjari graph pages: most axis-number skips fail or run away (a missing `to` swallowed the end of the chapter); keep only skips that pass the section-count check.
