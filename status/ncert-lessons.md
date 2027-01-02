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
_Condensed on 13 Dec 2026 (run 13) from the run notes of Class 12 Physics ch-01, Class 9 Science ch-01 to ch-06, ch-10, ch-12, ch-13, English poem-08 and Maths ch-01, ch-02; again on 14 Dec 2026 (run 20) with Class 12 Physics ch-08, ch-13, Chemistry ch-06, ch-07, ch-10 (question banks) and Class 9 Maths ch-03, ch-04._

### Sources and tools
- **Big PDFs come from ncert.nic.in** (Drive's download limit is about 10 MB). Its certificate chains to Let's Encrypt's *ISRG Root YE*: add that root **for the fetch only** (never `-k`): `curl -sS -O https://letsencrypt.org/certs/gen-y/root-ye.pem`, `cat /etc/ssl/certs/ca-certificates.crt root-ye.pem > /tmp/ncert/bundle.pem`, `curl --cacert /tmp/ncert/bundle.pem -o /tmp/ncert/<code>.pdf https://ncert.nic.in/textbook/pdf/<code>.pdf`. Class 9 Science ch-10 (iesc110) still needs its recipe checked this way. Maths PDFs (2–3 MB) come from Drive.
- **CBSE curriculum PDFs** (cbseacademic.nic.in) are blocked for curl but readable with WebFetch: check unit marks there before setting up a subject.
- **Recipe test in one command:** `node scripts/bookmap.mjs /tmp/<code>.pdf <chapter folder> --review` (no `--write`) prints "N notes sections linked"; read `/tmp/bookmap/<code>/items.txt` after every change. `sections` go in **book** order. A `skip` whose `to` is never found swallows the rest of the chapter: after adding skips, check the section count and the last item again.
- **Exploration (Science) recipes:** `"maths": true`; `drop` the running heads and the "y" bullet glyph; `skip` tables from title to the next body sentence; end a figure skip at its caption. Drop/skip anchors are **segment prefixes** (over 3 characters), so never drop a common word. Margin panels merge with the body and side-by-side tables can't be skipped: no `bookmap.json` for these yet.
- **Ganita Manjari (Maths) recipes:** start at "N.1 Introduction", end before "Chapter Summary"/"Chapter summary" (check the case), drop the two running heads, `maths: true`. Small-caps headings extract with odd capitals. Graph tick labels come out as *Equation* items; only skips whose `from` is a whole extracted segment work (e.g. "(4, 12)", "3y = 2x y = x"), so test each one. No bookmap yet (map check reads blocks back differently).
- **Build rules that bite:** `sheets.md` takes only `## Derivation sheet:` / `## Famous problem:`; `summary` ≤ 300 characters; `ng-numerical` `tol` > 0; `ng-compare` rows start with an aspect cell and show an empty first header (use a 2-column `ng-fill` for lists); card `legend` items contain "="; `[[shown|id]]` order (`[[axes|axis]]`).
- **Dictionary:** the file is the first letter of the **id**; insert new entries at their sorted place and write back with `json.dumps(…, indent=1)` + newline (never re-sort the file). Check the senses for the same subject and class before linking; add a sense to an existing entry (slope, neuron) rather than a new id. 18–30 links a chapter.
- **Timeline file:** one event per line; insert lines by year as text (re-dumping reformats the file). Wikimedia: `index.php?action=raw` for the licence; `upload.wikimedia.org/wikipedia/commons/<a>/<ab>/<name>` for the original when it is small; resize to 400 px.

- **Class 12 Part 2 PDFs** (leph2xx, lech201–205) are not in Drive: fetch them from ncert.nic.in with the Root YE bundle (works every time).
- **JSON with LaTeX: write strings as Python raw strings** (`r"…"`); a plain `"\nu"` becomes newline + u and `\b`/`\v` vanish (old Physics ch-05, ch-10, ch-12 la5 schemes still show `\x08oxed`; fix them when those chapters come up). Scan for control characters before writing.
- **KaTeX and phones:** `{}^1_1\text{H}`, not `\,^1_1`; long display `\ce{…}` split at the arrow into `aligned`; `ng-compare` cells sized by their longest word (use short words or a soft hyphen U+00AD); `[[…]]` inside a raw-HTML `<aside>` is not linked (link in the next paragraph); `ng-graph` presets split on `|`; a long inline formula in a `:::skeleton` needs splitting into two `$…$`.
- **Ganita Manjari anchors differ by chapter:** "3.1. The Dawn" and "4.4. More Identities" have an extra full stop; the end is "Chapter Summary" in ch-03 but "Chapter summary" in ch-02 and ch-04. Read the extract before writing anchors; chapters without graphs need no skips.

### Writing notes
- **One concrete case per idea and one question through the chapter.** Cell: the factory line. Tissues: "shape suits job". Mixtures: "how are the parts different?". Motion: where → how fast → how fast that changes. Forces: the opening puzzle answered by all three laws at the end. Linear polynomials: *start + step × how many*, from expressions to the line.
- **Find the experiment or object that carries the chapter** (falling ruler, onion root tips, bus braking, matchstick row) and give it an `ng-graph` + `ng-numerical`. `min`/`max` make thresholds and steps.
- **Give every idea a number**, in biology too (magnification, SA/V, % change, signal time), and look for one cross-chapter number (forearm as a lever).
- **Silent health depth:** one sentence at the exact concept (saline drip 0.9 %, a drip bag as linear decay, body temperature 37 °C = 98.6 °F, whiplash, bent knees), never a "health" section.
- **Maths:** every book exercise idea becomes one worked example with **our own numbers** plus one quick check; story problems retold in a line, never copied. One idea in three places works best (a living graph, a Sheets famous problem, the last la5). Graph chapters: one labelled `ng-figure` per graph type plus one `ng-graph` with sliders; a curve can be a difference with `max(0, …)`.
- **Maths chapters of ideas (numbers, identities): one question through every section** (*what can this new number do?*, *what shape is this expression hiding?*) and, for each rule, **picture → numbers → proof**: a cut square, tiles or a cube first, a check with negatives and fractions second, the distributive-law proof third. Crop the viewBox of small constructions so they read on a phone.
- **Question banks (Class 12 Priority runs):** each book exercise idea once with fresh numbers; worked examples turned round (read the wave equation instead of writing it); 5-markers that join two ideas (definition + estimate, mechanism + a practical number, identification + stoichiometry); one question per classic trap (halve the deuterons, two gases from SOCl₂, direction of B). Check the current book says a fact before building on it. Read old schemes as well as answers: strip "[1]" from case parts and write OR steps as "A (or: B)".
- **Literature:** one picture can carry a short poem (stanza labels on one figure + `ng-draw`); the common-error clinic (three `:::tip Wrong: …` boxes + a wrong → right fill) fits well.
- **Traps at the point of error:** net force vs applied force, cancelling third-law pairs, adding years to only one age, "first 2 km" fares, brackets on negative inputs.
- **Length:** about 180 words a section; one-fact stories go into side notes or 3–5 discovery cards from the start; build ceiling about 3 600 words.
- **Phone:** tables at most 3 columns and **vertical** (a 6-column value table is a WARN: make it rows); `ng-fill` 2–3 columns with short cells; display maths ≤ ~22 characters a line, long boxed answers stacked with `aligned`; `\dfrac{ {{p}} }{ {{N}} }` with spaces.
- **Figures:** labels in one column with leader lines; pins on the drawn part, ≥ ~20–30 units from labels and from each other, never where two lines cross; crop the viewBox of a narrow drawing; widen to 320–340 if text nears the right edge. Labels crossed by lines: move them to a free side and add a dotted leader.
- **Seeing figures:** serve with `node scripts/serve.mjs 4173 --test`, open `/ng/?autologin#/9/<subject>/<chapter>`, call `el._renderAll()` on every `.prose`, then screenshot each `.ngb` element.
- **Cards:** every card needs `svg` or `tex`; backs ≤ ~100 characters; card text at font 12 ≤ ~30 characters on a 240-wide card.
- **Innovations:** CLAUDE.md §4h homes first: discovery cards, side notes, `ng-lab`, `sheets.md` (a derivation sheet + one or two famous problems), the subject `timeline.json` (1–4 events + a picture when one exists). Living graphs with sliders are the most reused; the error clinic suits literature.

### Maths chapters ch-05 to ch-11 (condensed 15 Dec 2026, run 27)
- **One picture or one cancelling quantity carries a chapter**, and it should appear three times (notes, Sheets famous problem, last la5): radius cancels (rope round the Earth), see-saw of a mixture, if-then as one region inside another, Euclid's squares on a floor.
- **Short chapters need more of our own teaching, not less** (ch-09 had 7 pages, ch-11 14): 12–14 sections of ~150–200 words built from every example and exercise idea, with **one pair of numbers carried through** (84 and 120 from divisor lists to Euclid's ladder).
- **Teach conditions with non-examples first** (equally likely: drawing pin, two coins as three results; converse: multiples of 6 inside multiples of 3) and the trap that follows from the condition (counting kinds of result; examples are not proof).
- **Data and chart chapters:** one small table drawn as every chart type; pick numbers so the trap shows itself (biggest share, smallest amount).
- **Famous problems that work at Class 9:** Simpson's paradox (kidney stones), Fermat's 641, grains on a chessboard, Virahāṅka's rhythms, the hardest Euclid pair (89, 55) with Lamé's bound.
- **Living graphs can show cost and uncertainty, not randomness:** the p ± 2√(p(1−p)/n) band; log of time against digits (counting vs columns). Keep curves on the axes with `max`/`min`.
- **Figures by script:** generate geometry from exact coordinates (centre + r(cos, −sin)) and check pin-to-label distances in the script; pins ≥ 30 units apart in small drawings and never on a circle crossing or a line; trees: stop branches ~14 units before node text; bars: number in the lower half, pin in the upper half. **Monospace `<text>` renders wider than 0.6 em:** put each character of a written layout (long division) in its own centred `<text>` on a 10-unit grid.
- **Build/check slips seen:** card legend symbols over ~72 px fail ("m ≥ n"; write "m = the larger number"); `ng-fill` cells must not contain `[ … ]` lists (they clash with `[[ … ]]`); f-string TeX braces doubled; raw strings keep `\"`; ≥ 6-character sample spaces as plain text; a word with a diacritic needs `[[shown|id]]`.
- **Ganita Manjari Part II recipes:** pages from a later print run carry running heads with odd spacing ("The W orld of Algorithms", "Ganita Manjari | Grade 9 | Part II" not matched by the "| Grade 9" drop): drop "Ganita Manjari" alone plus each spelling of the title. Chapters with no "N.1 Introduction" start at the first body words; the small-caps end heading anchors as "End - of". Side examples set beside the body interleave line by line and cannot be skipped. Add the Recipes-table row when ticking.

### Maths ch-11 to ch-14 and Social Science ch-03 to ch-07 (condensed 15 Dec 2026, run 35)
- **One question in every section** carries a chapter: *wrap it or fill it?* (mensuration), *what must we check and what comes free?* (quadrilaterals), *is it right and how much work?* (algorithms), *where does power come from and who checks it?* (democracy), *how do crores of votes become a fair result?* (elections), *what changed lives most and how do we know?* (early history). One rule can do most of the work (hot air rises → low pressure → wind, at every scale).
- **One quantity in three places** (notes, Sheets famous problem, last la5 or case) keeps working: the best can (h = 2r), 84 and 120 through every gcd method, the half-turn tiling, one canteen bill finished by a second, one set of votes counted three ways.
- **SST needs numbers too:** oxygen in a classroom, air on a palm, a history clock, doubling Harappan weights, 1 % a month interest, seats for a majority, people per MP, the STV quota, turnout, "one seat per 25". Each becomes an `ng-numerical` or a Sheets problem that *proves* the idea (1 840 years of one-minute speeches → representation).
- **Survey chapters overflow:** write ~150–180 words a section, one-fact paragraphs as side notes or discovery cards from the start (first drafts ran to 3 800–4 000 words).
- **Check the book's facts and add what changed since printing** in a side note: articles 243D/243T (book prints 243(d)/(t)), the 106th Amendment, the Papyrus Ebers, rough *Homo* dates, prisoners cannot vote (RPA 1951) even when an exercise asks for "reforms" for them.
- **Tables on a 360 px phone:** at most 2–3 columns; fold two columns into one cell ("P 45 · Q 35 · R 20"); 4-column `ng-compare` always WARNs, use a 3-column `ng-fill`; short `ng-compare` heads with soft hyphens; `ng-fill` cells are a whole `[[…]]`. Card `tex` over ~22 characters a line FAILs: stack with `gathered`.
- **Understanding Society recipes:** fetch from ncert.nic.in (Root YE bundle); drop the four running heads ("Understanding Society:", "India and Beyond", "Grade 9 – Part 1", "N– Title" with no space before the dash). Section anchors match case-insensitively inside earlier sentences, so anchor on the first body words after a heading. Skips work only from a real segment start (read `items.txt`: "Electoral Systems", "Any policy/law", "ETPBS (Electronically Transmitted", "Year"); LET'S EXPLORE and the next section's anchor make reliable `to`s. Side-by-side flowcharts and margin glossaries interleave and cannot be skipped. One `drop` per timeline-strip entry; one skip per map. No bookmap.json for these yet.
- **Ganita Manjari Part II:** set `pages` to the printed chapter only (graph paper and cut-out nets follow); running heads with odd spacing need their own `drop`s.
- **Build and check slips seen:** `ng-steps` needs `data-step="1"` on the base drawing; single-letter `ng-graph` axis labels WARN ("y (output)"); long `=` chains break onto a second `$$…$$`; no `[[…]]` inside `ng-` blocks; `[[shown|id]]` order; a dictionary `short` over 90 characters fails the whole letter file; card legend symbols over ~72 px fail (lead with a short symbol).
- **Videos and X (from 15 Dec):** search candidates, then oEmbed every id via WebFetch (titles change: copy the current one). Opinion pieces or other countries' systems (CGP Grey on FPTP, TED-Ed on gerrymandering) go `audience: admin`; videos that teach the exact idea (STV counting, Vox on India's election logistics, Khan Academy identities) are for everyone. X search (`site:x.com …`) found nothing credible for civics topics in three runs: say so, never force one. Khan Academy's NCERT sitemaps list the video slugs; rosetta.to pages give the YouTube id.

### SST ch-07 to ch-14 and the English reading bank (condensed 15 Dec 2026, run 43)
- **Give every SST chapter one number that carries it** and use it in notes, a living graph, an `ng-numerical`, the Sheets famous problem and the la5 or case: votes counted three ways, a tomato market (100 − P, 2P − 20), a millet/cotton PPC, tsunami speed √(g·d), the 10 % energy rule, siege days, sapling survival, compounding (early vs late saver). The number turns a claim into something *worked out*.
- **Teach the ideas the book's exercises need but never name** in a short section (inferior goods, along vs shift); every book exercise idea becomes a question with **our own numbers and names**; the book's tables and charts become our own fills, figures or made-up data.
- **Famous problems that work:** myth checks (lungs of the Earth, the Delhi cobra story), perverse rewards (Hanoi rats 1902), comparative advantage, Condorcet, the early-saver paradox, insurance pooling. Estimate-then-explain (EEZ strip twice too big) teaches better than the definition.
- **Sensitive or political content:** keep the book's hedges ("scholars suggest"), say "the book stresses", summarise verse and religious or political boxes neutrally with a paper task; add what changed since printing in a side note (articles, amendments, tax rebate and cess, new Acts), never silently correct the book.
- **Length:** first drafts run 3 700–3 900 words; write ~150–180 words a section and trim activity paraphrases and example lists first (build warns above ~3 600).
- **Phone:** card legend symbols ≤ ~72 px ("save", "fee", not "Savings", "premium"); slider labels ≤ ~20 characters; no ₹ inside `$…$` or card `tex` (write rupees or put the unit in the legend); 4-column tables WARN even inside skeletons.
- **Understanding Society recipes:** start at the first body words, `end_before` "Before we move on"; drop the running heads in both spaced and squashed forms; skips fire only from a real segment start (often the first word or label of a figure: "Pillars of Personal Finance", "Risk refers to the", "Liquidity:") and the `to` is kept; never skip a heading whose text also starts a later body line ("Step 1"/"Step 2" in a budgeting figure vs a worked tax example); check `items.txt` after every change.
- **Videos:** ed.ted.com lesson pages give TED-Ed YouTube ids (og:video), rosetta.to gives Khan Academy and CrashCourse ids; Khan's own NCERT-2026 video pages hide the id. oEmbed every id; never add an end time you have not seen.

### Hindi ch-01 to ch-04, SST ch-01/02 pass and ch-14–15, English Core banks (condensed 15 Dec 2026, run 51)
- **A Hindi chapter is one section per turn of the text** (the book's own parts, an essay's turns, an interview's topics) plus sections for characters or personality, genre craft, the lesson's grammar and one writing skill; a mnemonic on one shared sound carries the order (भागे-बँधे…, पाँच "स", आठ "प").
- **Draw the hinge idea of a literary text:** who talks to whom (संवादहीन), time as distance (क्या लिखूँ?), the singer walking to the mic (ऐसी भी बातें). One figure becomes the ng-draw, a card and the la5 plan.
- **Even literature takes a number or a law that makes the text true:** the Cattle Trespass Act, inverse-square loudness, a crowd per day, the WPA 1972, sa → pa ratio. Check each by search and hedge dates.
- **Name the trap readings in tip boxes:** irony read as the author's view, a well-meaning character called a villain, legends believed or mocked (Lata's balanced view), "grief = poverty", qualities lists with decoys (अमरता, घमंड). "Both sides" answers win marks.
- **Hindi conventions:** notes use **एक साँस में:**, Must know keeps English headings with Hindi lines, model answers use कितना लिखें · उत्तर में ये बातें ज़रूर हों · अंक कटते हैं जब; letters and diaries need `<br>`; every link is `[[हिंदी|latin-id]]`; reuse an English entry by adding a hindi sense (raga).
- **Ganga recipes:** pdftotext reads the PDFs, pdf.js garbles the font: recipe = pages (text only, the bio page left out) + `end_before` "अभ्यास" + drops of the garbled running heads and title as pdf.js reads them (≤ 6 words); no sections. The exercise pages list NCERT OFFICIAL / Prasar Bharati links: oEmbed each, keep only those whose content you can match to a section.
- **In-copyright texts and interviews:** paraphrase everything; case questions describe the passage in our words; a great line only from a folk saying or an out-of-copyright author, else a key phrase ≤ 8 words.
- **Intro and survey chapters:** one section per discipline or idea; turn every *Let's analyse/explore* box into a quick check; old chapters predate the Dictionary, so count real links outside `ng-` blocks.
- **Money and business chapters:** carry one small business or one rupee with real numbers (break-even living graph, pool arithmetic for insurance, compounding two-saver graph, tax-slab staircase); put what changed since printing (rebate, cess, new Acts) in one side note, checked by search.
- **Question banks:** build them with a small Python helper that asserts scheme sums and case totals and writes the case answer from its parts; ladder MCQ per trick → 2-markers per skill → full tasks; count body words of writing answers with a script.
- **Phone and build slips:** notes over ~3 600 words warn (trim the overview list and anecdote retellings first); one-word Must-know fronts WARN; a skip from a box title that repeats a heading swallows sections; 4-column compares WARN; i.ytimg.com is blocked in content-check (tiles still pass).
- **Videos:** Prasar Bharati Archives, NCERT OFFICIAL, Sandeep Das (raga), Journey to the Microcosmos (protists), CrashCourse, MinuteEarth, SciShow, NatGeo, Vox fit Class 9; rosetta.to and blog embeds give ids; oEmbed every one. X found nothing credible for Hindi literature, school geography or civics; Sahil Bloom's compounding thread was the one finance exception.

### Hindi ch-04 to ch-11 and English Core writing banks (condensed 16 Dec 2026, run 60)
- **One section per turn of the text, by genre:** interview = one per topic; travelogue = one per stop; one-act play = one per scene; question-answer essay = one per question the reader asks; pads = one per pad turn; epic dialogue = one per speaker's turn; short descriptive poem = one per body part of the image; narrative ballad = one per episode (in stanza order). Then craft, metre, grammar, writing sections; a shared-sound mnemonic holds the order (आठ "प", छह "द", पाँच "च", सात "ब").
- **The hinge picture comes from the text's own structure:** a who-felt-what table drawn as a hub with a reason on each pin; a two-column pair figure with what each pair *produces* in gold; the eye's order (feet → crown = south → north); a list the author stops short of; the route a narrative poem travels (Jhansi → Kalpi → Gwalior on a schematic map with "not to scale" in the caption). One figure = ng-figure + ng-draw + a card + the la5 plan.
- **One sentence often hides science or law:** walk-to-the-mic (inverse square), the high dune (d ≈ 3.57√h), the spine (forward-head load), borax as flux, a kalp in half-blinks, glacier retreat, a hundred-mile ride in summer (sweat, heat removal, dehydration %; heatstroke first aid as a side note). Check every fact by search and hedge disputed dates (birth years, ages in the poem vs history).
- **Metre is countable:** count the book's own lines by hand (conjuncts: the short vowel before them = 2; a closed syllable like सन् = 2) and pick clean lines (16 + 14 = 30, 12, 16, 13 + 11); say "ज़्यादातर" when one line breaks the pattern; name a chhand only with a hedge.
- **Traps deserve a tip each:** irony or satire read as the author's view; "both sides" for every adult; the book's MCQ distractors; the alankar edge case (संदेह has "या", उपमा has "सी"; a pair without वाचक is closer to रूपक); who "यह दासी" or "यह" refers to.
- **Copyright:** in-copyright authors only in phrases ≤ 8 words and `full_line: false`; out-of-copyright poems (Raidas, Tulsidas, Subhadra Kumari Chauhan in *Mukul* 1930) still single lines only, two great lines at most, case stems describe the passage.
- **Length and links:** first drafts run 4 000+ words; turn one-fact paragraphs (dates, places, "today's women", disputes) into side notes first, then trim retellings. 25–30 links: unlink grammar terms already linked in earlier chapters first.
- **Ganga recipes:** pdftotext reads the text, pdf.js garbles it, so no sections; `"verse": true` (one item per printed line), `"play": true` for plays, pages without the bio page, `end_before` "अभ्यास" or the garbled form of a boxed note; bookmap's folder argument is relative to the repo root.
- **Videos:** the book's own link list is a lead, not a guarantee: oEmbed showed one "NCERT OFFICIAL" link was a private upload (skip it). Search pages that list a poet's videos (hindwi.org poet pages, library blogs) give real NCERT OFFICIAL ids; a foreign-channel history video goes `audience: admin`.
- **English Core writing banks:** check the current syllabus wording first (2026–27: editor letter and job application only); schemes use the official split Format 1 · Organisation 1 · Content 2 · Accuracy 1; check weekdays with python before writing dates; teach the parts that lose marks (suitability paragraph, Encl.) as separate items.

### English Core Flamingo banks, Hindi ch-11–12, Class 9 recipe leftovers (condensed 16 Dec 2026, run 68)
- **Read the whole PDF against our old notes before writing a bank** (10 minutes): every Flamingo chapter so far had 2–6 slips (wrong person, wrong scene order, wrong day, details the book never gives, even invented lines). Check old MCQ keys too: flamingo-06 q02 was built on a reversed order of events.
- **Keep the author's hedges** ("perhaps", "I am not sure", three guesses) and never name what the book leaves unnamed: extract cases test exactly who says what, when, and how sure.
- **Bank recipe for a prose chapter:** 6 MCQs (incl. one word-meaning) → 3 extract cases (passage described in our words in the stem, 3 short parts + 1 option part, top-level script answer) → 5 two-markers → 3 five-markers (one from *Understanding the text*, one from *Talking about the text*, one original: diary, then-and-now, compare two characters). Assert body word counts in the generator (40–50, 120–150): first drafts overflow.
- **Every old prose chapter needs:** a *Words and form* section from the book's word/language exercises with an `ng-fill` quick check; an `ng-explain` before each **In one breath**; 18–26 real dictionary links (count links outside `ng-` blocks; fill cells are not links). Card backs ~90 characters; one-word recall fronts fixed with a possessive or a following noun.
- **Writing-skill banks:** check every *day, date* pair with python (old banks had wrong weekdays); assert notice bodies 44–56 words; a 3-column `ng-compare` is 4 columns on a phone, so use a 3-column `ng-fill`.
- **Hindi poems:** two-column poems need `"columns": true` with `"verse": true`; a narrative ballad works as one section per episode in stanza order, with a schematic map when the poem names places; count matras on 3–4 lines before naming a chhand; hedge history facts in side notes.
- **Exploration recipes:** skips fire from a table's first cell word; never drop "Chapter N" when a body line starts with it; lab sections map to the book's main Activity in book order; `curl -C -` resumes cut ncert.nic.in transfers.

### English Core literature banks: Flamingo 07–08, poems 03–04, Vistas 01–04 (condensed 17 Dec 2026, run 76)
- **Check the old notes line by line against the PDF before writing a single question.** Every bank found invented or shifted details that had spread to 5–10 places (notes, mnemonic, questions, Must know, formulas, cards): grep every file for the slip's key word before ticking.
- The slips cluster in four places: **who said or did it** (reported speech, satire targets, who proposed a plan: list each speaker's lines and each decision's owner first); **numbers, settings and time words** ('within a week', 'for days', whose 3,000 copies): turn each into a fact check; **invented atmosphere or motives** (a band in the park, a general's hint, 'wars', 'gave nothing'): strike any trait or detail the PDF cannot show; **merged events or images** (two tax orders, two images in one stanza): keep them apart and test the pair with an A–R.
- **Notes order = the book's order:** numbered parts, subheadings, stanzas or the questions of an interview, one section each, themes last, a *Words and form* section where the exercises ask about language. Keep a twist or reveal where the author puts it.
- The book's *Reading with Insight* / *Understanding the text* questions and margin questions map straight onto 2- and 5-markers; a book exercise that points to another book's text (Cronin's *Birth*, *Adventure*) is left out unless that text is checked in the run.
- Where the book is dated or its footnote wrong (Gondwana dates, Kimball O'Hara), keep the book's version for the exam and add one side note; never copy the slip into an answer.
- Numbers hide even in literature (latitudes, a coin premium, a toy's markup): one honest `ng-numerical` quick check; one silent body or health line where the plot turns on it (a splinter wound, wound packing and blood flow).
- Poems: poem-0N = lefl11N; Drive's `read_file_content` gives a short poem cheaply; extract cases 6 × 1 in line order; check form claims against the *Notice* box; Frost and other post-1930 poets: our words and short phrases only.
- Mechanics: dictionary links are `[[shown|id]]` (check before the first build); insert new entries in place by word, never re-sort a letter file; plot-strip labels at font-size 11 and short last labels, never a wider viewBox; count model-answer bodies by script (40–50, 120–150 words).

### English Core poem/Vistas banks and Class 12 Physics latest-rules passes ch-02 to ch-11 (condensed 17 Dec 2026, run 84)
- **Literature banks:** grep every file of the chapter (notes, Must know, formulas, cards, figure labels, old answers) for each slip's key phrase; the slips were invented adjectives ('old'), guide readings quoted as the poet's words ('winter/spring'), facts from guides not the PDF ('Carlisle'), wrong scene counts and who-said-it swaps. Search the PDF text for every quoted phrase before reusing it.
- **Short poems and memoirs:** *About the poet*, *Before you read*, glossary and *Notice* box carry half the examinable facts: give them sections and an ng-fill each; read a poem as a chain of verbs and test each; hedges ('perhaps', 'the poem suggests') are taught and scored as evidence; one word with several meanings makes a clean fill + 2-marker + extract part; a translated poem names the original in a side note, quotes only a few words.
- **Latest-rules passes (Class 12 Physics):** old notes had **0 real dictionary links** (the `[[…]]` hits were ng-fill cells): count links outside `ng-` blocks and expect 20–33 new physics entries per pair of chapters; check `not_in_syllabus` first; add a physics sense to an existing entry or widen a sense (superposition, quantisation) instead of new ids; build entries in one script asserting short ≤ 90, unique ids, existing `related`.
- **Quick checks:** a numerical on the section's own formula with the trap in the last step (sphere centre = surface value, stretched wire n²R, λ/n with ν fixed); ng-fill or ng-explain for qualitative sections; read the section's existing numericals first so the check is not a repeat.
- **Silent health side notes, one per idea:** membrane capacitor, defibrillator ½CV², skin resistance, MRI solenoid, heart fields, fMRI, gadolinium, PET isotopes, TMS, cochlear-implant coil, 50 Hz vs RF, cornea vs lens focusing, OCT, pupil diffraction limit, UV-B photons and thymine dimers, electron microscopes.
- **Escapes:** write every replacement as an r-string, then scan decoded strings for control characters and for TeX words without a backslash (`\x08eta`, bare `lambda`, `chi`, `mu_r`, `propto`); questions repeat notes figures, so a label fix in notes is repeated in questions.json.
- **Figures and layout:** raising labels to 14 px exposes pins on labels: screenshot and move pins; a 4-column ng-fill WARNs (fold two columns into one cell); widen a viewBox (-10 0 340 200) when a card's reused drawing touches the edge.
- **Videos and X:** Khan Academy India - English has clips per Class 12 topic (worked examples too); oEmbed every id and copy titles exactly (double spaces included). X search for Class 12 physics and English poems found nothing credible in every run: say so.

### Carry into Class 10
- Check which Class 10 book is current for 2026–27 before each subject's first chapter (new NCF books may have replaced the old ones); Class 10 is a **board year**: CBSE sample-paper pattern, "not in boards", PYQ labels only when verified, ★ estimates for board papers.
- Keep the Class 9 recipe of a chapter: one question through every section, one number carried into notes + living graph + `ng-numerical` + Sheets + la5/case, picture → numbers → proof, traps at the point of error, ~150–180 words a section, discovery cards and side notes for one-fact paragraphs.
- Go deeper for boards: full derivations as `ng-derive` with step marks, more 3- and 5-mark script-style answers, a case question per unit, and bank-check towards 4 fresh papers per subject.
- Every chapter ships with its recipe (`book.json` tested by `bookmap.mjs --review`), 1–4 timeline events, 2–5 oEmbed-checked videos and X cards only when a credible post exists.

### Chemistry latest-rules passes and Kaleidoscope (condensed 17 Dec 2026, run 93)
- **Chemistry passes:** the first pass of a subject costs ~30 new dictionary entries (none existed); later chapters reuse them. Bold named reactions and tests are the link points (`**[[Tollens' test|tollens-reagent]].**`); apostrophes and dashes need the explicit id.
- **Quick checks by section kind:** reagent → product or structure → name = a 2-column ng-fill; property → reason = a fill whose cells are the examiner's line; descriptive or "why" sections = an ng-explain with `answer:`; a hidden number (k from k′ with 55.5 mol L⁻¹, starch → glucose mass, n − 1 peptide bonds, cumene → phenol + acetone) = an ng-numerical.
- **Silent health side notes at one structural fact:** K⁺ Nernst potential of a nerve, Gd³⁺ in MRI, alcohol as zero order, cisplatin, CO and haem, sickle-cell Glu → Val, lactase, methanol and its antidote, Benedict's test. Grep new side notes for doctor/medicine/NEET before committing ("A blood test can measure…").
- **Phone slips:** a 3-column fill with two hidden formula cells or an IUPAC column WARNs (fold into one cell, soft hyphens); no square brackets inside fill cells; figure and card labels at 10–11, never 8–9.
- **Videos:** Khan Academy India - English and FranklyChemistry cover most Class 12 chemistry; Khan Academy's main channels fill gaps; X gave one credible post (a functional-groups chart) in five runs.
- **Book-name pages:** read the prelims (Foreword, Note for the Teacher, contents); if the book never explains its name, write "the name suggests". Shape: the object (figure + one number), the word (roots fill + mnemonic), why it fits, the pieces by unit (one figure, a pin per unit), using the title (tip + final explain). Name only texts already checked against the PDF.

### Kaleidoscope literature (condensed 18 Dec 2026, run 102, from runs 93–101)
- **Copyright first, per text:** author's death + 60 (India) *and* first printing before 1931 (US). Check the first printing of each poem or talk, not just the death (Dickinson's *Trees* 1930s; Shaw's *Freedom* 1935). In copyright: key phrases ≤ 8 words, extracts described in the case stem, great lines `full_line: false`.
- **PDF codes:** stories lekl101–103, poems lekl111–117, non-fiction from lekl121 (intro + prose 1); deleted texts still have PDFs (104, 105, 118) and some codes return an HTML page: check `head -c 5`.
- **Shape:** one section per movement of the text in the book's order (per stanza, per step of an argument, per movement of a mind), then method, symbols/themes, Language Work, answering. The book's own questions name what to teach; every Stop and Think, Understanding, Talking and Appreciation question must be answerable from the notes.
- **One object carries the chapter** (tug-of-war railing, river journey, tree of Deceit, weight-driven clock, three towers, Shaw's 24-hour bar): it gives the figure, the draw, a card, a mnemonic and the la5 plan. Pins 10–15 units off small parts; enlarge objects and crop the viewBox; screenshot before shipping.
- **Give the text a real number:** shadow length, plummet pace, sound lag between clocks, cricket thermometer, years asleep: a literature chapter's quick checks become concrete.
- **Readings:** keep open endings open ("strongly suggests"), name a book's misprint or numbering slip once in a tip, hedge what is not verified (first collections, unlocated places), and keep communal themes even-handed.
- **Full texts:** Gutenberg / Wikisource (`Page:…djvu/<n>` with `action=raw`) compared line by line with the book; strip editors' insertions; check a cover's licence before planning it. Wikimedia rate-limits: start a 60 s retry loop for the plate first, use the original file URL, ship plate-only and say so.
- **Videos:** credible clips on Kaleidoscope texts are rare; museums' channels (British Library, Ashmolean) and craft essays (Nerdwriter) worked; random uploads never. None is fine.
- **content-check** treats case model answers as written answers: length line, `:::tip Your answer must contain`, **Marks are lost for**. Card tags lower-case.

### Kaleidoscope prose and drama, Class 12 Maths latest-rules ch-01 to ch-06 (condensed 18 Dec 2026, run 110, from runs 102–110)
- **Prose with no plot:** one section per move of the argument or per train of thought; a hub figure (one spoke per thought, clockwise in text order) or a chain-of-voices line carries the chapter; a claim → evidence fill answers Appreciation questions. Two-author chapters: two runs of sections joined by one compare, plus a "keep the writers apart" trap. Plays: one section per movement of the action; name a character known only through others in a trap tip.
- **Copyright by first printing and translation:** check the first printing (Lawrence's essay 1936 → not free in the US) and the translator (Tagore in Sykes' translation → notes only); word-diff the book against a free edition before choosing it; Gutenberg illustrated editions are a quick source of first-printing pictures.
- **Honest numbers in literature:** keep the writer's own figures and build numericals on them (Bergman's Fahrenheit snow, Shaw's day redrawn as our bar); date a talk from internal evidence and say so; fictional bylines are "by a Class XII student".
- **Pins and figures:** pins on an edge of a small sketch, never its centre; hub spokes stop at the label box; leader lines from end-anchored labels start past the label.
- **Class 12 Maths had no dictionary links:** reuse Class 9 maths entries by adding "12" to their sense, then write the Class 12 terms fresh; insert entries at their place and never re-sort a letter file; no `[[a, b]]`-looking matrix notation in examples.
- **Phone fixes that recur:** `\lvert x\rvert` inside fill and compare cells; 4-column compares become 3-column fills; long sets named $R_1$… above the fill; 3×3 products row by row; one-letter `ng-graph` y labels WARN (use two words, never a `|`).
- **Quick checks:** one fresh-number `ng-numerical` per technique (chain, implicit, xˣ, parametric) with ranges that never give 0; "name the matrix" and split fills; an end-point numerical for absolute extremes.
- **Videos:** Khan Academy (US AP Calculus, Precalculus) covers Class 12 Maths section by section; rosetta.to / letsplayindex give the ids; MIT OCW goes `audience: admin`; CrashCourse Philosophy fits ethics essays.

### Class 12 latest-rules pass: Maths ch-07 to ch-13, Biology ch-01 to ch-04, about-kaveri (condensed 23 Dec 2026)
- **Pictures that carry an idea:** conditional probability as dots thrown away (36 → ring 5 → fill 2) with the "before" number beside it; total probability and Bayes as one unit square; skew lines on a floor and a ceiling; Z = k sliding to a corner; two small family trees side by side for a pedigree (dominant or recessive first, then autosome or X).
- **Quick checks that teach:** "name the type and the first step"; swap E and F in neighbouring rows; "what does it stop, and what does it *not* change?" (outbreeding devices, vasectomy); a table of totals creeping to a limit. Biology has countable ideas: 8 nuclei × n, N + N/4 meioses for N seeds, cycle length − 14.
- **Core paper set:** a new `ng-numerical` placed early becomes one of the chapter's first paper tasks: use a fill or an explain for warm-ups.
- **Maths numbers:** a differential equation is checked by its value at a second point (verify with Runge–Kutta); integrals as "integrand | answer" fills (verify by differentiating); fix directions so cross products have whole-number size; start coefficient ranges at 2; ratios in lowest terms.
- **Fills on a phone:** the first of two columns is about 100 px (≤ 35 characters); `[[ … ]]` must be the whole cell or the brackets print raw and no check notices; no 5-column tables; long display formulas in `aligned`.
- **Figures:** in a pedigree, pins go beside the symbols, never on the shading. Sketch maps: plot true longitude and latitude in a script, 3–4 labels, pins for the rest.
- **Dictionary:** Biology's words were first written on 23 Dec 2026: reuse them. Link a word in the section that teaches it, after the first `##`, never inside `<aside>`.
- **Videos and X:** oEmbed through WebFetch three or four at a time; if an id fails twice, leave the video out and name it in the run line. Khan Academy India - English titles end "| Grade 12 | … | Khan Academy": search for that in extended mode. Freya Holmér is the credible X source for vectors.
- **Book-name pages:** search the prelims for the name first; if it is not explained, say "the name suggests…"; one structural picture (units = tributaries) serves as figure, `ng-draw`, card and 3-mark answer; origins of river names are legends, not facts.
- **Queue:** the same chapter can stand in two lanes; tick by position, not by text.

### Class 12 Biology latest-rules runs, ch-05 to ch-19 (condensed 24 Dec 2026)
- **Ask for a prediction, not a list:** break one part (no promoter, broken i gene), skip one step of a practical and predict the slide, choose the plate, host or test, name the idea from what is seen. "What do you start first?" beats a list of precautions.
- **Read the exercises against the notes even in a light pass:** in ch-13 five of ten questions had no answer on our page. A section that holds five interactions is split into five; add new headings to `book.json` too.
- **Draw the result, not only the steps** (Meselson–Stahl tubes, a gel with one false clue, one area cut into 1, 4 and 25 pieces). Use the same numbers in the drawing and the check.
- **Numbers suit name-heavy chapters:** helper T-cells falling to 200, 30 doublings, mg per litre × million litres = kg of BOD, a small crop renewed 200 times a year. Read a formula backwards for a second lesson (species–area line). Memory in immunity is one slider at 0.
- **Where the book is out of date,** a side note gives today's position and then says which wording to write in the exam.
- **Pins:** beside the thing, 15–25 units away, at least 30 from a text label; list parts in the order of the numbered steps. A new pinned figure or early `ng-draw` can push a board favourite out of the core paper set: add it later in the file.
- **Slips:** Markdown is not read inside a raw `<aside>` (use `<i>`); never put data in an `ng-fill` heading; find a block for a photo by its title text; oEmbed through WebFetch is rate-limited, so one or two ids a step.
- **Videos:** Khan Academy India - English covers almost every Biotechnology section; ed.ted.com lesson pages give ids; HHMI BioInteractive for life cycles, Melbourne Water for sewage; skip re-uploads (e.g. "Arthur Cassell").

### Class 12 Physics and Chemistry practicals, seven runs (condensed 24 Dec 2026)
- **Sources:** NCERT lab manuals: `ncert.nic.in/pdf/publication/sciencelaboratorymanuals/classXII/chemistry/lelm101.pdf` to `111`, physics `…/physics/lelm301.pdf` …; curl with the Root YE bundle (the plain `textbook/pdf/` address answers 200 with a web page: check with `file`). Official lists: `CurriculumMain27/SecPart2/<Subject>_SecP2_2026-27.pdf`, WebFetch only. The manual holds more than the list (arsenic), so go by the list.
- **Group experiments by the idea they share**, not in list order: nine optics experiments in five pages, seven chemistry pages by "what do you measure?"; shared bench skills get their own page first. Give each its official number or an Aim line.
- **One set of sample readings through a page** (one wire or one bottle through several), generated by script with a little scatter and labelled as samples; compute every answer from them. Two experiments that measure the same thing check each other.
- **Sort long lists by *why*:** anions by which acid frees them, cations as sieves from fine to coarse, functional groups as six questions in a fixed order. Teach look-alikes as pairs; "which first, and why?" is one rule with its own fill.
- **Show the logic of a full worked case** (clue, negatives, final proof), then hide only the inferences in a second one. Never hide a plan or timetable in an `ng-fill`.
- **Check a manual's reason and units by calculation** before printing them (ZnS and group II; heat of solution with the calorimeter constant; which reagent limits a yield). If schools do it two ways, say so in one tip.
- **Yields:** divide moles by the number in the equation and draw the results as bars; the shortest bar is the limiting reagent. It beats a paragraph every time.
- **Projects:** name the graph that answers the question; one project worked to the end teaches more than eight described.
- **Figures:** pins in the clear liquid of a tube, on the wire beside a circuit symbol, never over a caption under a beaker. White solids are shaded grey and the caption says so. Compute ray diagrams from Snell's law; one script-drawn circuit gives its faulty twin for free. An `ng-figure` needs `part:` lines; a flow chart without pins is a plain `<figure class="fig" id="…">` and can still be used by `ng-draw`.
- **Blocks:** `[[…]]` prints raw inside any `ng-` block (neither check catches every case: search for it). `log` is base 10, `ln` natural; curves use `x`; tame poles with `min`/`max`. Table heads show in capitals (write "Internal resistance", not "r"). A lone formula ending a list item can wrap with its full stop: use plain text. Ranges in KaTeX go in one `\text{50–60 °C}`; runs of spaces in SVG text need non-breaking spaces.
- **Photographing pages:** open `?autologin`, change the hash and **reload** for each chapter (a hash change alone can keep the old page); then compare file sizes, identical ones mean the same page twice.
- **Videos:** OLabs (channel amritacreate, "… - MeitY OLabs") covers most physics practicals and the organic tests; Allery Chemistry for halides; Khan Academy sitemaps and ocw.mit.edu pages give ids. Check each with oEmbed, slowly (it limits the rate). No clip is better than a coaching clip.

### Class 12 Physics detailed pass ch-02 to ch-08, activities and projects (condensed 25 Dec 2026)
- **Where the gaps are:** not in the formulas but in the *reasons* (why the zero is at infinity, why ½, why sharp ends leak). Go through the book's proofs, exercises and Points to Ponder with "do we say why?". Read the chapter's `likely.json` note first; compare `formulas.md` with the notes: a formula with no home marks a missing section.
- **An idea hidden in one line, an example or an exercise of the book gets its own section** (field in a thick wire, the settling heater, E × B). That is where the 3-mark questions come from, and the bank questions stop being tricks.
- **One question through the whole chapter:** *are v and i in step?*, *what is the same for both?* (radii), *what does not depend on time?* (induced charge), *what is held constant?* It replaces four separate tricks with one habit.
- **Pictures that answer:** a flux graph with its emf graph below on one time axis; heat made against heat lost, the crossing is the answer; four field drawings to judge with three tests; which waves the air stops. Compute field lines and equipotentials from the charges by script; check ring arrows with the right-hand rule after drawing.
- **Openers:** the book's results that sound like riddles (voltages adding to 311 V on 220 V), with round numbers of our own. Compare the book's own numbers with each other and say in a side note when they do not fit.
- **Paper set:** a second `ng-derive` or `ng-draw` earlier in the file pushes the core one out, so put other derivations on Sheets and late sections last.
- **Order of topics:** the book moves topics between chapters (AC generator): give the idea here, link the page with the full machine. A recipe section may start at an example when the book has no heading.
- **Pins and labels:** a new label at least 20 units to the side of the arrow it names; a pin on a junction moves along the wire; a pin on a small slab hides its arrow, so name the arrow in the caption.
- **Colours:** the unit colour differs by unit, so never write "blue" in a caption; beside a gold curve use dark ink; `ng-graph` has three curve colours. A `class="uf"` shape also needs `fill="currentColor"` for Sheets and answers.
- **Fill cells:** one starting with ">", "+ " or "− " prints as a quotation or bullet; the short hidden answer goes in the narrow first column. No underscores or Greek letters in titles. One fraction chain per line in a `:::skeleton`.
- **content-check does not open Sheets:** test `.katex-display` there for sideways scroll yourself. Full-page pictures need the window made tall first; over about 32 000 px, cut the page into parts.
- **Activities (Maths manual `…/classXII/mathematics/lelm501.pdf` to `503`):** the model verifies, the algebra proves; pick whole-number models by working backwards; check the manual's method too (unequal axis units break the mirror in y = x).
- **Projects and experiments:** include a sample with a known answer; do the arithmetic on a popular project before printing it; give a short experiment one visible moment to wait for; a deleted theory chapter must be taught from zero for the viva. Chemistry projects: `lelm1pr.pdf` beside `lelm101.pdf`.
- **English listening, speaking, project:** one invented project through every page, labelled as made up; put a number on a skill (speak 130 words a minute, write 25, so note one word in five); listening scripts in a closed `<details>`.

### Class 12 Physics ch-09 to ch-14 and Chemistry ch-01, ch-02, detailed pass (condensed 26 Dec 2026)
- **One question for the whole chapter**, answered in every section: *how big does it look?* (lenses), *in step?* (waves), *how many, and how energetic?* (photons), *which rung, how big a jump?* (atoms), *held more tightly afterwards?* (nuclei), *how many particles?* (solutions). If a chapter keeps mixing two ideas, ask two questions: Electrochemistry has *who pulls electrons harder?* and *how many ions, how free?*
- **Draw it to scale once** and rules disappear: energy levels, energy released as a drop, electrode potentials as a ladder (a cell voltage is a gap, so E° is never multiplied), blocks for Kohlrausch's subtraction.
- **Draw abstract quantities as something to climb or count:** stopping potential as a hill, work function as a wall, ten squares that split or pair for i.
- **Put the exam's algebra on an axis:** cell voltage against powers of ten of ions left shows why a cell seems strong, then fails. One set of axes with several curves beats several figures.
- Draw the case where a construction fails, and put look-alike rules side by side (photon all or nothing, electron keeps the change; λ bright for two slits, dark for one).
- **Make the number convince:** three hours against a nanosecond; one atom in a million gives three million times more carriers.
- **Famous problems:** old measurements (Chadwick's speeds, the 1913 counts), or a book constant run backwards (conductivity of pure water gives pH 7; a current and a balance give Avogadro's number). Exercises with no section in the book often hold the hard ideas.
- **Test the old notes by calculation and against the book:** wrong lines found so far: dimer molar mass, collapse time, "minima not fully dark", fuel-cell electrolyte.
- **Length:** plan 20–25 sections of about 130 words. First drafts ran to 4 100–4 400; cut lines that repeat a caption, move proofs to Sheets, one-fact lines to side notes (not counted), and count after each edit.
- **Pins:** photograph every `ng-figure` with its pins on one contact sheet, old figures too. Put a pin on empty space beside its part, on a level line run out to the left, or after a side label with a dotted leader; names go below items, never beside a pinned point.
- **Phone:** inline maths with several "=" or starting with "=", or inside a bracket, drops to its own line: plain text in **In one breath**. Two fraction chains need two display lines.
- Core paper set takes the first two drawings: move the others to a last section, *Drawings to have ready*. YouTube oEmbed: three or four at a time.

### Class 12 Chemistry ch-03 to ch-10, detailed pass (condensed 27 Dec 2026)
- **One question carries a chapter of facts.** Ask it in every section: *what holds the reaction back?* (kinetics), *how many d electrons, how many alone?* (d-block), *what sits opposite this ligand?* (isomers), *pushed out, or leaves first?* (haloalkanes), *which bond breaks, O–H or C–O?* (alcohols), *who attacks the carbon, and what next?* (carbonyls), *where is the lone pair?* (amines), *which units, which link?* (biomolecules).
- **One colour for one thing** all through a chapter: the lone pair, or the link, is gold in every drawing.
- **Turn a "give reason" into a sum or a count:** exchange pairs as lines between dots, ΔaH + IE − hydration against hydrogen's, Δ against P. One data set used for rate, tangent, line and k lets each section check the one before.
- **A plain picture beats a rule:** the anomeric –OH as a hand, free or held, sorts reducing sugars without a list.
- **Famous problems come from true history** (labelled oxygen, Sandmeyer's surprise, Sanger's overlapping pieces). The real clue is already a fair puzzle, and it also gives a question and a timeline event.
- **Draw with a small helper** that measures labels and reports overlaps and pins on words. It cannot see a pin lying on a label inside a ring, so still photograph every figure **with** pins. Safe places: between columns, the end of a row, under an edge. Every `ng-figure` needs two pins.
- **Reuse:** one function per octahedron, ring or orbital box serves notes, cards and model answers. A formula card often says more as a drawing (`ref: notes#…`).
- **Recipe anchors:** a bare "6.3" also matches intext question 6.3, and side-column headings are not in the text flow. Use the first words of the paragraph; with that, all 29 sections of ch-10 linked. Print the unlinked ones.
- **`\ce` traps no check catches:** `CH3CO-` prints an ion (`\bond{-}`), "dil." in an arrow needs `\text{…}`, long arrows need stacking with `gathered`.
- **Look yourself:** `content-check` does not open Sheets and no script reads numbers inside a drawing; compute those too. The reader scrolls inside its own box, so use a very tall window and photograph it in parts (a long chapter passes 70 000 px).
- **Check old notes against the current book**, not only new ones: 2,4-DNP, 300 atm and TiX₄ were all left from older editions. Where the book's number is odd, quote it for the exam and give the measured one in a side note.
- **Over 3 600 words:** move comparisons into `ng-compare` / `ng-fill` and long working into Sheets before cutting explanation.

### English Core book-name pages and Flamingo 01–07, detailed pass (condensed 27 Dec 2026)
- **One question carries a text**, best when it takes the text's own image or title literally: what is this child carrying; who is in the trap now; whose fear goes, and when; what does the label hide; what does an interview take and give. It becomes the main figure, the `ng-draw`, a mnemonic, a card and a five-mark plan. Say that the question, the grouping or the count is ours.
- **Shapes that work:** a house cut open with every sign in its place; one line of feeling over time (two lines crossing = the turning point); one object counted through the story, one word for each time; two columns round one thing; a chain for transitions or linkers; order of telling beside order of happening.
- **Check against the book again, even after an earlier check:** who says it, who knows what and when, which event came first, how many times an action really happens, what is only *believed* or *said*. Then search every file for cousins of the slip: Must know, cards and old answers keep it longest.
- **Every text gets:** one 6 × 1 extract, one five-marker joining two texts, a *partners* fill (shared idea, difference), a short section for the book's *Talking about the text* and *Things to do*, a *You need from earlier* box.
- **Turn numbers into something to see** (one square = 3,000 copies; one seat in 400), and test a writer's scientific image by computation in a side note. A checked study from psychology or a law read at its source (labour.gov.in through WebFetch) can stand beside a claim. Tell the uncomfortable half too.
- **Book-name pages:** find the one true fact in the title that can be drawn, sort the texts by it, give the groups a count.
- **Drawing:** `scripts/art/*.py` helpers import with `importlib.import_module('last-lesson')` (needs `pip install shapely`); 100 × 80 motifs serve beats, who-is-who and the main figure; motifs with words need a wordless version below scale 0.9 (9 px rule); a plain `<figure>` prints in a wider serif, leave 10 % more room; dark panels use fixed `#33312c`.
- oEmbed answers plain curl; Wikimedia's image host answers 429 for some minutes, retry in the background.

### English Core flamingo-08, poems 01–05, Vistas 01–02, detailed pass (condensed 28 Dec 2026)
- **Where the one question comes from:** an idiom in the title taken literally (*Going Places*: where feet go, where the mind goes); the small word that repeats (three *buts*); what stops and what begins; what pulls against the band; one request and all its answers; the subject of each verb; the book's own word (*intersection* = who crosses); what a character never learns and who hides it. It gives the main figure, the `ng-draw`, a mnemonic, a card and a five-mark plan.
- **Count by script:** words, commas, full stops, rhyme partners, syllables, turns in unmarked dialogue, details told to each listener, animals shot. A count corrects old notes ("no rhyme scheme", *wool / pull*, *nearly three hundred*, "killed a hundred").
- **Read hedges and modals:** *nearly*, *perhaps*, *will* against *would*, brackets as stage directions, a loose phrase that leans on the wrong person. Teach a safe wording instead of taking a side.
- **Search every file for the slip you just fixed**, and for words the text never uses. Old case answers, model diaries and Must know keep it longest.
- **Give the open question its own section** with yes, no and both. For proofs, say what each shows and what it leaves open. For a book question on today's politics, name the condition and the cure, never a person or party.
- **One real, checked thing beside a fiction:** a ring's weight, growers' share of ₹100, a stamp's first day, a policeman treated with penicillin in 1941. Tell the uncomfortable half too, and say when a fact is background, not evidence.
- **A satire's jokes are dated:** list its references (planes, bulletins, rules) as clues to the time. If the first printing cannot be found, give no year.
- **Turn a big number into dots or squares:** 4,800 dots for 300 rupees with 2¼ in gold; 70 + 29 + 1 squares. A dashed line with a dash of 0 and round caps draws thousands of dots in 2 KB.
- **Drawing:** `aunt-jennifer.py` has a good tiger and a hand, `tiger-king.py` a tiger's face, a crown and a wooden toy, `third-level.py` hats, station and envelopes. Things that must stay dark need `SLATE`, never `currentColor`. Raw `<figcaption>` needs `<em>`. Leave 10 % on the right of a plain `<figure>`. Pins go in a motif's empty upper corner.
- **Rerun safely:** keep the first notes in `/tmp` and rebuild from them with one script; a second run then changes nothing twice.

### English Core Vistas 03–06 and Class 12 Maths ch-01 to ch-03, detailed pass (condensed 29 Dec 2026)
- **Maths: one question the student can always ask** carries a chapter: *what do they share? how many arrows land here?* (relations, functions), *is the angle at home?* (inverse trig), *who is in the rows, what is in the columns?* (matrices). Every trap is then the same question missed.
- **Maths: check against the book first.** Several of our worked examples used the book's exact numbers: change ours, keep that idea in the bank. Check counts by listing everything, and show the smallest true counter-example for each law that fails.
- **Maths: the same numbers** in the text, a drawing, a card and a question; a new story for each idea costs the student more than it gives.
- **Maths on a phone:** one relation per line in a formula box (spaces vanish, so use `<br>`); a formula that ends a sentence drops to its own line and strands the full stop, so end in words; `aligned` for sums of four products; a list of pairs over ~40 characters goes in two `$…$`.
- **Pins:** never on a loop, a short arrow or a gold line; use the empty middle or beyond the end. In motif drawings `uf` overrides the fill, so a cream or gold shape must not carry it.
- **Recipe anchors** are the start of a printed line pdf.js reads whole; when *Example N* melts into an equation, use the first words of its solution.
- **Queue ticks** can belong to another class: look for the pass in the subject's status file before skipping a line.
- **Stories and plays:** list the objects; draw *says / does* columns and a *who knows what* grid; count a small word per speaker by script; ask who hears a line and "who really did that?"; reread the first scene after the ending.
- **Essays and memoirs:** look for a title with two readings, or one thing that happens in opposite ways; search the texts by script for shared words; test the writer's numbers and draw one at true scale; say what happened since it was written.
- For *do you agree?* give yes, not quite, and both. Cut the old retelling before adding sections. Read every Must-know box, not only the lines: slips fixed in the notes survive there. Look up first-aid advice each time.

### Class 12 Maths ch-04 to ch-11, detailed pass (condensed 29 Dec 2026)
- **One idea named in the first paragraph** holds a chapter, and each section answers it: area stretched (determinants), zoom in (continuity), size, sign and zeros of the slope (applications), *what was differentiated?* (integrals), one strip (areas), what the slope says (differential equations), along and across (vectors), a point and a direction (lines). Name sections by the act (*Undo the product rule*), not the topic.
- **Carry one object with friendly numbers** from the first page to the last: one matrix with |M| = 6, vectors of length 3 and 5, one room with a wire, a cable and a lamp. Each new result can then be checked against the old ones. Leave one small puzzle open on page one and solve it late.
- **Open a chapter of methods with a picture that needs none** (slope field, cut-up box, a real room). Give each answer a second way to be known: a box round the area, the solution put back, a scale drawing.
- **A famous problem can show where the method fails** (the ladder past the speed of light) or where a word misleads (two paths cross, the aircraft do not).
- **Say the exact truth:** *infinitely many or none* for |A| = 0; net change against total area. Check our older worked examples against the book's numbers one by one: many repeated them.
- **Compute everything in one script** (exact fractions, sympy, numerical integration) and draw figures from the same numbers.
- **Look at Read, Sheets and Must know at 390 px, five screens to a picture.** content-check passes a stranded full stop, a raw `*` beside a tall fraction, a label under a pin, a raw `[[link]]` in a box title, a line cut by one character. Scroll the reader's inner box; open once at `/ng/?autologin`.
- **Phone maths:** no inline maths before a comma or full stop at a line's end: put the stop inside `$…$`, or use a display line and go on in words. Never wrap `*…*` round tall fractions. Two lines given as equations go in one `gathered` with `[4pt]`. Each fraction line in a formula box is its own paragraph. No `$…$` in headings or box titles. No mark after `$$\boxed{…}$$`.
- **Pins** cover 26 px: put them on the curve or string, at the tail of a short arrow, never on a number.
- **Recipe anchors** are searched in the book's order: when one will not link, it usually sits before the one above it.
- In JSON from Python, look for a backslash before a prime: KaTeX prints it wrongly without an error. A formula card may keep its id and become a picture (`ref: notes#…`).
- Over 3,600 words: cut the prose round the display lines, never the working.

### Class 12 Maths ch-11 to ch-13 and Biology ch-01 to ch-05, detailed pass (condensed 29 Dec 2026)
- **Biology: one question the student can ask of every tissue or method:** *whose cells are these?* (flowers), *who is waiting, and for what signal?* (hormones), *where on the road does it act?* (contraceptives, ART), *two carried, one given: which one?* (crosses), *which strand is read, and what is written from it?* (molecular genetics). A chapter of lists becomes one map or one repeated sentence.
- **Open with a puzzle or a real object and solve it on the last page:** sour pollen on a sweet tree, an O child of A and B, 24 real letters of the β-globin gene copied, read and broken. Every section must add one line to the answer.
- **One colour, one meaning** through a chapter (gold = the new plant, the new strand); reuse one base drawing for the opening and the closing.
- **Count before formulas:** 100 squares become the unit square (conditional = height, total = area, Bayes = my block over all the gold); dots for people beat percentages; multiply chances right after the 16 boxes.
- **Teach what proves and what only suggests:** one recessive offspring proves, many dominant ones suggest; an affected child of healthy parents proves recessive.
- **Maths:** a room for 3-D (skew = one line on the floor, one on the ceiling), one workshop with whole-number corners for LPP, figures computed from the same constraints as the table. Give each Bayes answer a second short argument.
- **Check older figures as facts, not only as drawings:** the replication fork had its leading strand on the wrong template for six weeks. Mark 5′ and 3′ on every end and follow them with a finger. Compare the book's own numbers too (2,000 bp a second and 18 minutes agree only with two forks).
- **Check the current reprint and later research:** amniocentesis wording changed; the 10,000-year lupine seed is modern. Exam answer first, correction in a side note.
- **Pins:** photograph every `ng-figure` with its pins, old ones too: many sat on their own labels. A dense table or a row of letters has no room for pins; use a plain `<figure>` there. Pins sit in gaps between rows, before an arrow's tail, or beside a loop.
- **Phone:** `ng-fill` cells must be wholly `[[…]]`; no-break spaces inside ratios; no `$…$` in box titles; step marks on a Conclusion line; variables of fresh numbers start at 2 where a 1 would print. Never name the unit colour.
- **Method:** save the old files to `/tmp` first and rebuild with a template (`{{B:id}}` keeps old blocks); compare worked examples and question stems with the book and the bank; write short from the start, since trimming 700 words takes longer than any figure.

### Class 12 Biology ch-06 to ch-13, detailed pass (condensed 29 Dec 2026)
- **Open with one object or choice, close by reading it again:** the student's own arm, two plates with missing colonies, five gold genes, six unnamed charts, a sealed jar, three valleys and money for one. A *choice* works best of all: the student commits on page one and has a reason to change their mind.
- **One test turns a list into a story:** what does it take and leave behind (microbes); take the partner away and count (interactions); of what? (per cents of light); could we find it anywhere else? (biodiversity: it explains Z on continents, hotspots, extinction and seed banks at once).
- **One colour, one meaning, old figures included:** gold = intruder, gene, energy passed on, a kind found nowhere else. Recolour old drawings that break it.
- **Tie each tool to its sign** (a band, a thread, a missing colony) and each idea to a number that agrees with the book's other numbers; look for two numbers that turn out equal or two that disagree.
- **Two pictures with one difference** teach a trap faster than a tip (Lamarck and Darwin, epiphyte and parasite, one forest whole and in pieces). Two printed sentences the student doubts make good Sheets problems (*20 to 50 million* = Erwin's beetles; *100 to 1,000 times* = which normal rate?).
- **Compare with the current reprint and the syllabus list:** the reprint holds things the syllabus does not name (tissue culture), and the syllabus names things the book does not explain (Red Data Book, Ramsar sites). Exam answer first, correction in a side note.
- **Look for near-copies before adding questions**, rewrite the older one and keep its id; check that `likely.json` practice ids exist.
- **Figures:** one script with small actors (bird, fish, frog, tree, bee as functions) draws 20 in one go; a contact sheet first, then photograph every `ng-figure` with its pins by the SVG's `aria-label`. Pins go to the corner of a box, beside a label or outside a bar, never on the gold spot they name. `font-family="sans-serif"` on every svg. Assert in the script what the picture claims (kinds counted in each square).
- **Length:** 28 to 36 sections fit when a section is about 90 words, tables are `ng-fill` and one-fact stories are side notes.
- **Method that fits one hour:** figures script → notes template with `{{B:old-id}}` → questions through helpers that assert the marks → build, content-check, pins.

### Class 11 Biology ch-01 to ch-08, new chapters (condensed 30 Dec 2026)
- **One question for the whole chapter, asked of every item:** *do these two meet here yet?* (ranks), *wrapped in what, fed how?* (kingdoms), *what carries the male gamete?* (plants), *what gives it away?* (animals), *where is it joined?* (morphology), *where is the xylem, and why there?* (anatomy), *what travels, by which road?* (frog), *what stops if this part breaks?* (cell). A list of a hundred terms becomes one story.
- **Open with a fair puzzle** made of things the student knows (kitchen vegetables, misnamed sea animals, six cells in trouble) and solve it on the last page. A real fault or a medicine that works on one group only tests understanding better than a definition.
- **Give the why from load, need or place:** a root is pulled, a stem is bent; then layers are reasons, not a list. Two life cycles in the **same layout** show the one change.
- **Exam answer in the book's words, correction in a side note** (Casparian walls, mesosomes, frog circulation). Check the book against itself, and read the CBSE line beside the reprint: *three domains* is in the syllabus and not in the chapter.
- **Figures by script:** draw each actor once as a function and reuse it in puzzle, section, card and answer; divide the line width by the scale. One list of leader lines gives two pictures: numbered pins for Read (crop to the middle 244 units), text at the line ends for model answers (font-size 10.7, viewBox 13 units wider on each side). Pins at least 15 units from the edge. Captions under small stages need font-size 11.
- **Phone:** `***A***, ***B***`, never `***A*, *B***`; boxed answers on Sheets about 25 characters; `⚥` outside `$…$`; soft hyphen as U+00AD; `[[…]]` never inside `ng-` blocks. Open the `<details>` on Sheets yourself: content-check does not. A tall reader page must be scrolled in its inner box to photograph it.
- **Length:** examples and characters in bullets and quick checks, prose only for the why.
- **Dictionary:** a word may be there with another meaning (*aestivation*): new entry or added sense. build-index names every `[[word]]` without an entry.
- **Recipes:** chapters start after title pages, on the first body words (the sidebar repeats the first heading). Skip loose figure labels up to the figure's own caption; skip a table from its title segment; four-number subheadings (8.5.3.3) may vanish, so anchor on the body words.
- **Videos:** Khan Academy India - English has short clips for each chapter; a WebSearch limited to youtube.com with "Cell: The Unit of Life | Biology | Khan Academy" finds them. oEmbed and upload.wikimedia.org slow down after many calls: go on and come back.

### Class 11 Biology ch-09 to ch-15, new chapters (condensed 30 Dec 2026)
- **Follow one thing through the whole chapter, always in gold:** the working part (biomolecules), the hold (cell division), the light's energy (photosynthesis), the hydrogen (respiration), the growing place, incoming oxygen, oxygen-rich blood. One question goes with it (*where is the pressure higher?*, *what keeps it moving, and what would stop it?*) and is asked again at every stage.
- **Six puzzles, one per block of the chapter**, on the first page and answered at the end; a real danger (fast breathing before a dive, a gas heater, the wrong blood bag) teaches regulation better than a definition. Give the safety line in the answer.
- **History as *what did this test rule out?*** Sheets problems from real experiments carry an idea one step further (Pasteur, Anfinsen, Harvey's sum, Landsteiner, Loewi). Check the original figure in an old free edition.
- **One map with every number of a table on it** answers most questions. Build a bill (ATP, NADPH, cardiac output) from one turn or one beat before the total.
- **Sisters and partners, carriers coming back empty, room first and air second:** give the usual mix-up its own section before the hard part.
- **Figures:** write each drawing once with three versions: pinned, labelled, word-free (cards and drawings over 340 wide need the last). Pins at x = 66 and 274, never on a small part, rows at least 40 units apart so that a pin does not cover the row below. Letters in small circles 9.7 or more. A shape that leaves the viewBox is a WARN: close it at the edge.
- **Phone:** a Sheets table of 7 columns is cut although content-check passes: turn a plus-and-minus grid into *serum of → clumps*. Tables in answers 2–3 columns with short words; equations in question stems on two lines.
- **Length:** 24–31 sections need about 85–105 prose words each; use-lists go into an `ng-fill`.
- **Recipes:** numbered headings or the first body words link at the first try; a skip anchor is the first text piece of a line; margin boxes and figure labels cannot be skipped. Exercises on a deleted topic: one side note, "not in the syllabus". Read the CBSE line for *topics excluded*.
- **YouTube's oEmbed is rate-limited:** one id at a time, retry later in the run.

### Class 11 Biology ch-16 to ch-19 and Chemistry ch-01 to ch-03, new chapters (condensed 30 Dec 2026)
- **The question picks the order:** *what pulls here, and on what?*, *where is the message now?*, *who sends it, and who can read it?*, *how many are there?*, *how far out is the last electron?* Teach the tool before the first trend (receptor, effective nuclear charge) even when the book has it later.
- **Hard mechanisms in small steps, never the finished figure first** (counter current: why a U, one step, then the gradient). Give the two halves that get swapped their own section (the limbs of the loop, calcium and ATP, Na⁺ in and K⁺ out).
- **Teach the brake once** (thyroid with and without iodine, same layout) and the disorders follow. A list of parts sticks when each part explains one patient or puzzle.
- **Draw to scale from one formula or one table** (sarcomere, energy levels, radii, ionisation enthalpies): dips and crowding then ask the questions. Let totals add up (206 bones, 125 mL in and 1 mL out).
- **History as a search:** each model is dropped because one observation breaks it. A control experiment, or an Indian one, makes a good Sheets problem; use only numbers a source really prints.
- **Numbers:** the book's constants in every answer, all computed by script first; exercise data can carry a wrong unit. One number trap per section. Unknown elements in a case never get letters that are symbols (P, S, U).
- **Book against syllabus:** a term can be in the CBSE line and missing from the reprint, or in an exercise after its section was dropped. Teach it, side note.
- **Figures:** look at a living graph at its default sliders; check the direction of curves in side views; lay one surface-coloured base under an `ng-steps` drawing. The whole periodic table fits a phone at 18 units a column, symbols at size 10.
- **Phone:** at most 3 columns in an `ng-fill`; a short `$…$` with a power at a line's end strands its unit; headers and box titles are shown in capitals, so no Greek letters there.
- **Recipes (Chemistry):** `columns` and `maths` true, `checked` set, sections in the order of `/tmp/bookmap/<code>/items.txt` (a right column can come first).
- **Length and time:** 33–37 sections of about 90–100 words; `:::skeleton` examples count. content-check in four parallel `--only=` parts.

### Class 11 Chemistry ch-04 to ch-09 and Physics ch-01 to ch-03, new chapters (condensed 31 Dec 2026)
- **One question joins what the book keeps apart:** *where is the pair of electrons?*, *Q against K*, *who gives, who takes?*, *which electrons can be reached?*, *compared with what, and how sure?*, *how much this way, and how much that way?* Use the plain word first (giver), the term second (reducing agent).
- **Six puzzles open and close a chapter.** The best have a number everyone guesses wrong (70 and 100 km/h: 71, not 30); they return as sheet, question and graph.
- **Settle the usual mix-up before the formula:** signs before the equations of motion, the energy sum before the octet, the system's side before ΔU = q + w, tail and head before the triangle law.
- **One case, several ways** beats several cases: one gas in one, three and endless steps; O₂ with four charges; one throw read across and read down.
- **A limit** is taught by a table of shrinking intervals beside one line of algebra. **Dimensional analysis** lands when it finds something (the mass drops out of the pendulum).
- **Test the book's data** (K, ΔG°, rain speeds, section numbers) before using it; script-check every equation for atoms and charge.
- **Figures:** a small drawing helper and one contact sheet before the notes; look for labels touching lines there, and rebuild the sheet after a fix before judging it. Dense grids become `ng-steps`, not pins. Pins go beside bonds, not on them. Name colours "coloured", not "green": the unit colour changes.
- **Text slips at 390 px:** no Greek or lower-case symbols in box titles and table heads (shown in capitals; use KaTeX in heads); a cell starting with `+ ` or `>` turns into a bullet or quote; `**bold**` stays raw in `<figcaption>`; `R–H` needs a word joiner; number + unit needs a non-breaking space (one post-processing script for all files, run last).
- **Blocks:** `atan` does not exist in `ng-` expressions: ask for the speed, not the angle. `\vec r^{\,\prime}`, not `\vec r'`. Start–change–end tables as a KaTeX `array`.
- **PDFs:** try Drive first below 10 MB (ncert.nic.in sometimes hangs). kech104, 202 and 203 have scrambled fonts, Physics Part I interleaves its columns: check page 1 of the reflow, then skip the recipe.
- **Length:** write to 85 words a section from the start; 550 words of cutting at the end costs more than it gives.

### Class 11 Physics ch-04 to ch-11, new chapters (condensed 31 Dec 2026)
- One plain question carries a chapter: *who pushes, and what is left over?* (forces) · *who gave energy, who took it?* (work) · *how much, and how far out?* (rotation) · *towards which centre, how far?* (gravitation) · *how hard on each square metre?* (solids) · *what is the pressure here, why different there?* (fluids) · *how hot, how much heat, how fast?* (heat) · *what came in, went out, stayed inside?* (thermodynamics). Close with a fill table “the question says … you write …”.
- Gold means one thing per chapter (net force, distance, r, heat, work). Then lifts, slopes and bends, or four gas processes, read as the same drawing.
- One test body with round numbers goes through the whole chapter (steel wire 2 m, 1 mm²; 1 mol of air at 300 K and 100 kPa): every new formula is checked in one line and the results can be compared.
- Say the giver before the sign: force “by whom”, work “by whom, on whom”, heat in and work **by** the gas. Name Chemistry's opposite sign (ΔU = q + w) once, in its own tip.
- Draw to scale (a station 400 km up, latent heats, bars V + K of equal height, mass × s against ΔT): the picture settles what sentences do not.
- Teach the misread cause first: suction is a push from outside; fast water was speeded up by a higher pressure behind it; free expansion pushes nobody, so W = 0.
- Teach the area before the integral, each turning law beside its straight twin, *end to end* and *side by side* apart, and the ice check before any balance.
- Length: about 36 to 40 short sections; the first draft always overshoots 3600 words. Cut prose, never checks (blocks and side notes are not counted).
- Phone traps content-check does not see: two long `\dfrac`s joined by "=" in a box; `\qquad\text{…}` over about 18 letters; μ, m, g in box titles (shown as capitals); raw `T_s` in plain-text blocks; repeated tick labels on a narrow graph axis; a pin less than 20 units from a small label. Look at the 390 px pages.
- Full-page pictures: switch off `content-visibility`, and set `html, body, #app, .main` (chapter pages) or the reader's scroll containers to `height: auto; overflow: visible`.
- One contact sheet of all figures before the notes are written saves a whole round. Drive has the keph PDFs when ncert.nic.in answers with nothing. Scrambled fonts (keph107): read the pages as pictures.
- Videos: Khan Academy's per-chapter sitemap.xml lists YouTube ids; oEmbed also shows which are MCAT or college clips (drop them). oEmbed refuses fast repeats: one every few seconds.
- A one-letter dictionary link (`[[g|…]]`) does not become a link.

### Class 11 Physics ch-12 to ch-14 and Maths ch-01 to ch-03, new chapters (condensed 31 Dec 2026)
- One question a chapter again: *how many, how fast?* (kinetic theory) · *where is home?* (oscillations) · *what moves on, what only swings?* (waves) · *in or out?* (sets) · *does every x have exactly one y?* (functions) · *how far round the circle?* (trigonometry).
- One test object with round numbers from first to last section (nitrogen at 300 K; a rope of 10 N and 0.10 kg/m; the sets inside 1 to 12; one point on the unit circle) lets a student check each law by eye before proving it.
- Picture before formula: the reference circle before v and a; a photograph over place beside a film over time before v = νλ; a bag inside a bag for ∈ and ⊂; two small sets with one member left over on each side for domain, codomain and range.
- Turn a feared question into a short checklist: "two gates" for a domain, "three ways" to a range, "name, then sign" for allied angles, "which length goes in?" for swings.
- Check a book's sign by putting in the place where it must hold; work out every `ng-numerical` once by hand (two had a wrong factor that build-index cannot see).
- Read the CBSE line beside the book: some topics are only in one of them, some are formative only.
- Class 11 Maths PDFs reflow with `maths: true`; the box map fails. If ncert.nic.in resets the connection, Drive has the PDF.
- Breaks silently, look at 390 px: `[[…]]` inside any `ng-` block; `|` in `ng-graph` labels; bold round a sign (`**+**ωt`); "1. … 2. …" on one line; four-column tables; symbols in tip titles; signs outside `$…$` without no-break spaces; a long inline formula before a comma or full stop (no `.math-wide` on any page). Dictionary `forms` is a list.

### Class 11 Maths ch-04 to ch-08, new chapters (condensed 1 Jan 2027)
- **One moving picture carries a Maths chapter:** arrows (add = walk on, times i = a quarter turn), three moves of the number line (slide, stretch, mirror), boxes for counting, "one letter from each bracket", two rows of boxes moved one place. The algebra then only confirms the picture.
- **One pair or row of numbers through the chapter**, chosen so results are whole or round (3 + i and 1 + 2i; 3, 6, 12, 24, 48), and some numbers that expose the wrong way (126 "teams" where there are only 126 in all).
- **Posts and gaps:** n terms, n − 1 steps; n numbers put in between make n + 1 steps. Give every expansion a ten-second test (x = 1) and every sum one with n = 2.
- **A short chapter grows sideways:** the same answer on a graph, a test with two numbers, the cases where nothing or everything works; one growing, one shrinking and one level example.
- **Read CBSE's line before the book:** the infinite G.P. is examined but gone from the reprint; sums of squares are the other way round.
- **Check by script:** `itertools` lists for counting, a grid of twelfths for inequalities.
- **Typesetting, one script over all files at the end:** `${x\ge8}$` braces, full stop or comma inside `$…$`, no-break spaces in plain text. Never separate equations with a middle dot. Bold words, not signs, at the start of a list item. In `ng-numerical` keep a space between a TeX brace and `{{`. A table cell starting with + or − loses its sign: put it inside `$…$` and tap *Show all* once. No `|r|` in an `ng-fill` cell.
- **Pins and labels:** pins at the margin or the end of a row with a dotted line, staggered between rows; labels where sloping lines are widest apart. A log₁₀ axis is "power of ten".
- **Sources:** go to Drive after ncert.nic.in's first refusal. Wikimedia refuses after a few tries: publish the event without a picture and say so.

### Class 11 Maths ch-09 to ch-14, new chapters (condensed 1 Jan 2027)
- **One question again carries each chapter:** *how steep, and through which point?* (lines) · *how far from where?* (conics) · *along, across, up?* (space) · *where is it heading?* (limits and slopes) · *how far from the middle?* (statistics) · *which outcomes are in, and how much do they weigh?* (probability).
- **Search the test object by script before writing:** 3x + 4y = 24 with (7, 7); the 3-4-5 triangle in all four curves; (2, 3, 6) with distance 7; eight waiting times with mean 10, median 8, σ 5; two events on the 36 squares of two dice (6, 11, both 2, union 15).
- **Show why the first idea fails** (deviations add up to 0, 6 + 11 is not 15, “two outcomes, so ½”); the formula is then a cure, not a recipe. Growing shapes carry the derivative rules; the distance of a point is “vertical gap, then tilt it”.
- **Check the book's converse in the new setting** (equal opposite sides in space) and read CBSE's line first: class work only, or examined but gone from the reprint.
- **A short chapter grows sideways** through uses that need only its own formula: CT voxels, methane, satellites, blood groups, a clinic's four regions.
- **Typesetting:** box titles print in capitals, so words only, and data go on the first line. A line that begins with “+ ” turns into a bullet (write `\+`); “−” does not. Never start a numbered answer with a number. Long sums on a display line. No `[[…]]` in `ng-` blocks.
- **Pictures of whole pages:** set `content-visibility` to visible, free the height of the inner scroll box, render all blocks, then cut the picture into strips of five. Look at Sheets with the solutions open, and at model answers through `renderMarkdown`.
- **Sources:** Khan Academy's NCERT sitemaps give the YouTube ids (then oEmbed). “Summary” can head a box early in the book: test `end_before`. If ncert.nic.in hangs, stop it after a minute and take the PDF from Drive.

### Carry into Class 11
- School year: provisional pattern, `NCERT-based` labels, no PYQ. New chapters, so no old blocks to keep: start from the puzzle, then the figures script.
- Class 12 chapters now lean on Class 11 ideas ("You need from earlier"): when writing a Class 11 chapter, search Class 12 notes for its name and teach what they assume.

### Class 11 English: About Hornbill, three prose texts, four poems (condensed 1 Jan 2027)
- **One question carries a text, and the best ones have two sides:** what are her hands doing (Portrait), who is looking and when (Photograph), what holds them together (Not Afraid), what does each look find and cost (Tut), what does the bird bring and leave (Laburnum), what does the rain take and bring back (Rain), what does each discovery give and take (Childhood). The two columns are the figure, the best card and the six-mark plan.
- **Count, do not describe:** lines as bars of their printed length, coloured by voice, by refrain or by rhyme; sound words per line; quotation marks (none = she is never heard). Count from the PDF.
- **Draw the text's own word or object:** ten beads, a gold bread, an engine, a shadow for *seemed*, an atlas index with no page for Heaven. One outline drawn two or three times explains a simile or a change faster than a paragraph; a slow fade shows why nobody can name the day.
- **Test the text against the world:** 65 km or 10 km, laburnums in September, a map that once did show Paradise. Give the text's figure in answers and the true one in a side note marked *beyond the book*.
- **Argue fairly:** set a speaker's reasoning out as premise and conclusion and ask for a counter-example. With belief, report ("the speaker concluded"), never judge.
- **Say what the text does not say** (nest, chicks, cause of death, the poet's life) and teach "this suggests". When a poet's life or a first printing cannot be traced to a good source, say so and give no date: websites copy each other.
- **Where a word has two readings** (*both*, *alone*, *its silence*), put both in the notes and ask for a reason.
- Extracts are `case` 3 × 1, short answers `sa3` 40–50 words, long answers `la5` with **6** marks (four content, one organisation, one expression). Assert word counts and sums in the build script.
- **Book-name pages:** one true habit of the bird holds the texts; a count students know (4-3-3) is a strong hook. Check the printed book against CBSE's list text by text.
- **Drawing slips:** pins go off small drawings and emblems on leaders; white faces only on a white card with dark ink; a card crop must be drawn as a crop; `<em>` in raw HTML captions; `fig scene` images take no width or height; group opacity for a shadow, so that limbs do not show through.
- **Hornbill recipes:** the drop capital splits off ("M y grandmother…"); delete the border strip from the box map; a repeated anchor matches the next place each time, so one refrain can open several stanzas.
- `shapely` is not installed in a new container: `pip install shapely` before `scripts/art/*.py`, and run with `PYTHONDONTWRITEBYTECODE=1`.

### Class 11 English: last Hornbill texts, About Snapshots, first two Snapshots (condensed 1 Jan 2027)
- **Find the object or measure on the text's own pages** before drawing: the railway line that splits, the writer's watch that gives heights, the burn mark, one object per text in a book-name page.
- **Two matching scenes or two columns** plan everything (eyes and heart, the same table twice, what he reaches out with and what stops his hand). Draw the gap, not the people.
- **When the telling jumps, plot it:** real time across, order of telling down; or a fill "order in time | where the story tells it".
- **Separate the layers** and say which is which: the text, tested fact, the writer's invention. Test the text's asides against sources; the text's version for answers, the true one in a side note.
- **Name what never happens** (the kora, an accusation, a claim): students finish the story for the characters. Ask whether a character got what was asked for.
- **Look up the old sense of a key word** (*shot*, *anger*): it often is the theme.
- Real pictures: public-domain photographs or a book's own plates answer a text well. Crop and say "detail".
- **Wikimedia:** it often refuses with 429. Run one slow background loop (a request a minute, generic User-Agent, page with `action=raw` and the original file) while you write; ship without it if it never answers.
- **Phone:** the first column of an `ng-fill` two or three words; no `|` link inside `[[ ]]`; fixed pale fills for white things; cut shapes with shapely, because clipped parts still count as outside the viewBox.
- **Before choosing an item** fetch `main` on its own line and look at the chapter's folder on `origin/main`.
- Snapshots recipes: no drop capital; the "Reading with Insight" strip may need deleting from the box map.

### Class 11 English snapshots-03 to -05 and the writing and grammar chapters (condensed 2 Jan 2027)
- **One question per skills chapter, asked from the reader's side:** what will a stranger ask (advertisement), what does a walker take away (poster), what else in the sentence knows the answer (gaps), what must stay (transformation), does it still say the same (summary). Gold in every picture is the answer to it.
- **One piece of work carried through:** a single passage underlined, named, cut and squeezed; one true fact (Peak XV) put through every transformation. Work out a limit as a number first (distance ÷ speed × words a second = about ten words on a poster) and the rules follow.
- **Teach the format by its pairs and its failures:** have it / need it, come / change, the same object in a vague and a clear text with the phone calls each brings, the one case where the rule turns round (a Found notice hides a fact; a sign that says "many do it" does harm).
- **Let scripts check the words:** keep model texts in one dictionary, assert their length, check that a jumble and its answer use the same words. When the answer is itself a picture, one function that draws a model from its words makes fourteen as cheap as one.
- **Grammar:** tenses are four shapes in three places; set English beside Hindi (seats against name tags ने, को); give the verb in brackets in every gap; accept both answers where good English allows two.
- **Plays and stories:** one coloured thread for each mind or life on a shared clock; count the stage brackets; follow one object (the crown); add up the times; list the targets of a satire; give both readings of an open ending. Grim moments are never drawn. An old treatment gets a tip: this is history, and this is done today.
- **Build and phone:** `ng-explain` takes no `title`; `ng-fill` has the short hidden answer first, the sentence second, and a hidden cell is the whole cell; write `<br>` in a `:::skeleton` without a newline after it unless the lines are numbered; pins at least 35 units apart in a figure about 358 wide; a page over about 16 000 px is photographed in slices by setting `scrollTop` on its own scroll box.
- **Wikimedia:** ask for the original file, not the thumbnail, and try again every minute or two while you write.
- **Recipes:** a section anchor inside a speech or paragraph cuts it in two, so start on a paragraph or stage direction; delete page-head strips from the box map; small capitals read as "T hough"; verse needs `"verse": true` and first-line anchors.

## Run notes (newest first)
_Runs up to Class 11 English writing-poster were folded into Lessons on 2 Jan 2027. Next condense after 8 more runs or 40 lines._

**2 Jan 2027 · Class 11 English project-viva**
- A chapter about answering needs a test and not more advice: one true story in which an answer had nothing behind it (Clever Hans) gives the question for every section.
- Let the reader fail safely first: *draw a bicycle before you scroll* shows the gap between seen and understood better than any warning.
- Sort endless lists by kind. Four kinds of question (what, how do you know, so what, what if) replace a bank of twenty.
- Press pages and the paper itself can quote different experiments: 81 and 75 belong to experiment 1, 83 and 71 to experiment 2. Take all the numbers of one chart from one experiment.
- Import the numbers of the earlier chapter's script instead of typing them again; the viva then cannot contradict the report.

**2 Jan 2027 · Class 11 English project-report**
- The question of the last chapter can turn round on the writer: Meher asked who is missing from an album, and now she decides what is missing from her report. A pair of chapters that answer each other needs no introduction.
- Draw a famous mistake as the same chart twice, once with the missing dots. Nobody has to be told what was left out. Say fairly who had asked to wait.
- Make the model report a dictionary of numbers that must add up (160 = 40 + 120, 120 = 30 + 31 + 21 + 38) before writing a sentence of it, and let one number stay unexplained on purpose.
- A 3-column `ng-compare` with a long quotation turns into a ribbon on the phone, and content-check passes it: use a `:::skeleton`.
- Before linking a word, read its senses: *draft* would have opened the army meaning for English. A wrong meaning is worse than no link.

**2 Jan 2027 · Class 11 English project-plan**
- Let the model project fail on its trial evening. A guess that explains 4 gaps out of 34 teaches testing better than any rule, and it gives the viva its best minute.
- Find the true thing that *is* the chapter's question: the first person on the Moon, missing from the photographs because he held the camera.
- An invented study needs its numbers in the script from the start (40 = 6 + 4 + 30), so that figure, text, sum and proposal cannot disagree. Write them in the status file for the chapters that go on with it.
- Check famous stories before using them: Wald's armour tale and the "30 per cent better" premortem are both tidier than their sources.
- Wikimedia refuses the original file (429) but often gives the `1280px-` or `1920px-` thumbnail at once: try that first.

**2 Jan 2027 · Class 11 English skills-speaking**
- Read the Class 12 chapter on the same skill first and choose another centre: that one teaches the shape of a turn, this one what passes between two turns.
- One measured number can carry a chapter: a gap of 0.2 s against 0.6 s to find a word proves that speaking is made of listening. Draw it to scale.
- Write the model discussion as data (speaker, words, word picked up): the script draws the map and refuses a label that is not in the turn.
- A Hindi line that turns round with one pause (*Roko mat jaane do*) teaches pausing faster than any English example.
- To look at a page on the phone, the local test server lives under `/ng/`: `localhost:<port>/ng/?autologin#/…`; without it you see only the sign-in page.

**2 Jan 2027 · Class 11 English skills-listening**
- Teach why the skill fails before how to do it: a misheard ballad, a cough nobody noticed, two voices at once. Each experiment gives one rule for the test.
- A listening test works on paper when the script sits folded under the questions, and the answers say *how you know* (a fact, an update, something worked out).
- `[[word]]` links stay raw inside `ng-compare` and `ng-graph` notes, and content-check does not flag them: grep the blocks for letters in double brackets, or look at the page.
- Put the short hidden answer in the first column of an `ng-fill` and the long quotation in the second; the other way round makes a ribbon five lines deep.
- When two good sources disagree on a detail (which owl ear hears the higher sounds), write the part they share.

**2 Jan 2027 · Class 11 English reading-case**
- Real data teach more than made-up data: the tiger count brought the estimate, the range, the slower growth and "more cameras or more tigers?" with it. Check each figure at its source, and label every invented survey.
- Divide a famous table again before printing it: Snow's own rates do not match his own counts. The slip became a side note.
- Draw every chart from a list of numbers in one script, with no gold inside a passage; the same function serves Read, question stems and cards.
- Give each passage one weak place of its own (a changed rule, a missed gate, a second cause), so that the last 2-mark item needs thought and not arithmetic.
- To look at question stems and answers at 390 px, append what `renderMarkdown` returns (an element, not a string) to an empty page.

**2 Jan 2027 · Class 11 English reading-unseen**
- Let the practice passage teach the method: ours is about how the eye reads, so its facts (jumps, guesses, the question steers the gaze) are the advice, and the reader can test them in a mirror and on a painting.
- Check the famous name before it goes in: Javal is usually credited with seeing the eye jump, but Hering and Lamare did the listening. The true version was the better story.
- Name how a wrong option is made (too wide, too narrow, turned round, from elsewhere), draw it, then let students sort the faults. That is worth more than more passages.
- Store the passage in the drawing script; the figure draws one bar for each word and the word count cannot go wrong.
- `<figure class="fig scene">` images take no `width` or `height`: with them the phone stretches the picture. content-check does not see this, so look at the page.

**2 Jan 2027 · Class 11 English writing-debate**
- What makes this genre different from the one before it? Here it is two blocks, the objection and the answer, a third of the words. Name that part, colour it gold, and the whole chapter follows.
- Write one motion from both sides and draw lines between the answers. The points left with a question mark teach more than the points that were met.
- Three ways to answer (not so, outweighed, turned) free students who think that they must prove everything false.
- Keep our own claims as small as their proof: a model debate may say that satellites helped, and the notes then show what else did.
- A portrait may already be in another subject's `art/` folder: look there before asking Wikimedia, which still answers 429.

**2 Jan 2027 · Class 11 English writing-speech**
- Work out the limit first again: 150 words are about one minute, heard once. One idea, short sentences and signposts all follow from that.
- Store each model speech by its parts (greeting, hook, purpose, points, call, end) in the drawing script: the block plan, the sentence bars and the word counts then come from the same words and cannot disagree.
- Most students list points. *Named against developed*, side by side, and then *what, so what, now what*, shows the difference faster than advice.
- A 5-mark task in a subject where `la5` is 6 marks: a `case` with one part, the full script in the top-level `model_answer`.
- Notes of 16 sections passed 3,700 words; cut to 3,600 by dropping second examples, not ideas. Plan 14 sections for the debate.
