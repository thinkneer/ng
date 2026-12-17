# HVAC · ASHRAE Fundamentals: Companion Notes — status

_A fifth book in the HVAC class (admin request, 16 Dec 2026: "run ashrae handbook chapters every 5 hours and push to finish it too, so we have a solid base for hvac. anything referring to ashrae handbook must link to ashrae handbook notes … so that i can download and keep and read it offline along with note"). The admin chose **"Companion notes + your own PDF"**. Route `#/hvac/ashrae-companion`, folder `content/class-hvac/general/ashrae-companion/`. Admin only like the rest of HVAC; depth-first (CLAUDE.md §1e)._

## What this book is
- One chapter per chapter of the **ASHRAE Handbook—Fundamentals, 2021 (SI)**, the edition on the admin's Drive (admin: "we have to just focus on the drive book"). Same order, same chapter names, so a reader with the Handbook open always finds the matching notes. The titles come from ASHRAE's public table of contents (https://www.ashrae.org/technical-resources/ashrae-handbook/table-of-contents-2021-ashrae-handbook-fundamentals). The 2025 edition has the same 41 chapters; only Ch 22 is renamed (*Pipe and Tube Design*).
- **Our own notes, never the Handbook.** CLAUDE.md §1b: no text, tables, figures, data sets, worked examples or equation layouts from the ASHRAE Handbook, not even summarised, because ASHRAE's policy forbids using its content with AI tools. **Never open, download or read the Handbook PDF on Drive** (file "ASHRAE Handbook - Fundamentals 2021 - SI.pdf"), not even to check a heading: the chapter titles above are the whole checklist. Section topics inside a chapter come from the open sources below and from what the subject itself needs.
- **Sources:** S.N. Sapali (Drive → HVAC → *Sapali chapters (for ng)*), the IIT Kharagpur NPTEL course (`rac-iitkgp`, in this repo, CC BY-SA), C.P. Arora, Çengel (heat transfer, thermodynamics), and open sources: NIST (REFPROP documentation pages, Chemistry WebBook), IAPWS releases, NOAA / NASA / Copernicus climate data, government and regulator pages (DEWA, Dubai Municipality, US DOE / NREL, EU), open textbooks, peer-reviewed open-access papers, standards' public summaries. Property values are computed (python3, CoolProp from PyPI if needed) or taken from those open sources, never from Handbook tables. Each chapter ends its notes with `## Sources for this chapter` (links + what each gave).
- **Your Handbook PDF** (`app/handbook.js`, `app/views/handbook.js`; subject.json → `handbook`): the admin adds his own copy of the Handbook in the app (route `#/hvac/ashrae-companion/handbook`, tile on the book's page). It stays on his phone (IndexedDB `ng-handbook`): never uploaded, synced or read by anything but pdf.js on the device. Chapter starts are found by title (PDF bookmarks first, else "CHAPTER n" at the top of a page); only the start page of each chapter is stored. Each chapter row opens its pages with a **Notes** button (to our chapter) and **Wrong page?** (set the start by hand). `#/hvac/ashrae-companion/handbook/ch-NN` opens the PDF at that chapter.
- **Handbook as text with our notes** (Niyaz, 18 Dec 2026): tapping a chapter row, or the chapter's *Handbook* tile, opens `#/hvac/ashrae-companion/ch-NN/book`: the chapter's pages are read with pdf.js on the phone each time (text kept in memory only, never stored) and reflowed by the NCERT engine (`app/bookflow.js`, two columns found by itself). After each Handbook section whose heading shares words with one of our `##` headings (loose match: words with the same first 5 letters count), our *In one breath* appears with a link; the reader's switch offers Notes · Handbook · Mixed (Mixed puts unmatched notes sections under *More in our notes* at the end). The row's **Pages** button still opens the printed pages. **So writers know:** headings that name the topic plainly ("Humidity parameters", "Psychrometric chart") match more Handbook sections than playful ones ("The chart, built by hand"); never check a heading against the Handbook itself. Tested only on a stand-in two-column PDF (we never open the real one), so tables and figures in the real Handbook may reflow untidily: Niyaz's first read decides what to fix.

## How every chapter is written
1. `notes.md` opens with a one-line link: `<aside class="side-note"><b>Your Handbook:</b> <a href="#/hvac/ashrae-companion/handbook/ch-NN">open Fundamentals Ch N on this phone</a> to read it beside these notes.</aside>`, then a 2–3 sentence opening, `:::tip Three big ideas` (three numbered, bold-led lines) and `:::tip You need from earlier` (earlier companion chapters, written HVAC Mastery chapters, IIT KGP lessons).
2. Teaching sections in the order the physics builds, short sentences, own SVG (`ng-figure` with pins + `ng-draw` for what must be drawn), `:::formula` boxes, a worked example per idea, one quick check (`ng-numerical` / `ng-fill` / `ng-explain`) per section, *In one breath* at the end of each section (§4a, §4d).
3. `## In the Gulf` near the end: what the chapter means at 46–50 °C design days, high dew points, dust, coastal corrosion and district cooling, with sourced facts (CLAUDE.md §1b GCC direction).
4. `## Sources for this chapter` last.
5. `mustknow.md` (six headings, first section = problem types without marks), `formulas.md` (*Key equations*), `questions.json` about 24 as a ladder (about 6 checks → 8 reason-it-out → at least 8 deep problems; §1e worked solutions: Approach / Given / To find / Model / Solution / boxed answer / Check / `:::tip A complete answer shows` / Where people slip / Going further), `cards.json` 8–15 (the first three = the three big ideas, kind process), `chapter.json`.
6. Ids: questions `hv-ash-<NN>-qNN`, blocks `ch<NN>-<name>`. Labels `Textbook-style` / `Field-style`. `[[terms]]` link the HVAC glossary (`data/glossary/hvac/`, sense `"subject": "ashrae-companion"`). Numbers checked with python3 before commit. 1 500–3 500 words of reading; split into `##` groups rather than run longer.
7. **Links in:** when a chapter is written, find every place in the HVAC books that refers to the ASHRAE Handbook on that chapter's topic (`grep -rn "ASHRAE" content/class-hvac`) and make sure it links to the chapter (already done 16 Dec 2026 for the places listed below). Add the chapter to the `also` links of the matching HVAC Mastery / IIT KGP roadmap stage when it helps.
8. Never name the admin or his employer.

## Links already in place (16 Dec 2026)
- `rac-iitkgp`: side notes before the ASHRAE mentions in Lessons 6 (→ Ch 3), 24 (→ Ch 5), 26 (→ Ch 29), 27 (→ Ch 1), 29 (→ Ch 9), 32 (→ Ch 14), 33 (→ Ch 15, Ch 16), 34 and 35 (→ Ch 18); the ten ASHRAE tables and figures (restored in the course on 17 Dec 2026, admin decision) are each followed by a link: Figures 24.7–24.8 → Ch 5, Figure 29.3 and Table 29.3 → Ch 9, Tables 33.1–33.2 → Ch 15, Table 33.3 → Ch 16, Tables 34.4–34.5 and 35.2 → Ch 18. Lesson 40's reading list links the book.
- `hvac-mastery` Ch 36 (outdoor design points) → Ch 14.
- Mentions of ASHRAE *Standards* (62.1, 90.1, Guideline 36…) are not Handbook chapters and are not linked. Lesson 3's mention is of the *Applications* volume (not covered).

## The 5-hourly run
A scheduled task writes the next unwritten chapter (lowest number first), runs `node scripts/build-index.mjs` and `node scripts/content-check.mjs ashrae-companion ch-NN --class=hvac` (no FAIL), commits `ashrae-companion: ch N <title>`, opens a PR, waits for build + smoke and merges it (CLAUDE.md §6 step 6), then ticks the table below. When all 41 are done it switches itself off and tells the admin.

## Chapters
| Ch | Title | State |
|---|---|---|
| 1 | Psychrometrics | done 16 Dec 2026: moist air as two gases, Magnus fit checked against IAPWS, wet bulb from the saturation balance, chart built by hand, coil/mixing/evaporative processes, Gulf coast vs inland; 24 problems (10 deep), 13 cards, 8 glossary terms |
| 2 | Thermodynamics and Refrigeration Cycles | done 17 Dec 2026: steady-flow and entropy balances, Carnot COP and lift (3.4 %/K), ideal and real R-134a cycles on p–h (CoolProp), exergy audit of a 1000 kW chiller, Lorenz cycle, flash economiser, absorption ceiling, Gulf air- vs water-cooled; 24 problems (10 deep), 13 cards, 5 glossary terms; HVAC Mastery roadmap `also` links to Ch 1–2 |
| 3 | Fluid Flow | done 17 Dec 2026: viscosity and Hagen–Poiseuille (glycol goes laminar), Colebrook and the viscous sublayer (new vs corroded DN200), Borda–Carnot from momentum, Kv / Venturi / orifice / balancing valves, series–parallel networks and balancing, Joukowsky water hammer (steel vs HDPE), NPSH of a Gulf tower pump, district-cooling pumping and low ΔT; 24 problems (10 deep), 14 cards, 10 glossary terms |
| 4 | Heat Transfer | done 17 Dec 2026: Fourier and the heat equation, parallel-path thermal bridges (UAE wall limit counts columns), cold-pipe insulation sized on surface temperature vs dew point (bright cladding needs twice the thickness), Gnielinski vs Dittus–Boelter near transition, Rayleigh, sunlit roof balance with Berdahl–Martin sky (dark 78 °C vs white 55 °C), balanced counterflow NTU = ΔT/approach (ETS plate area), Biot and the daily heat wave; 24 problems (10 deep), 14 cards, 7 glossary terms; HVAC Mastery roadmap `also` link; no Handbook mentions on this topic to link |
| 5 | Two-Phase Flow | done 17 Dec 2026: quality vs void fraction (homogeneous and Zivi slip, charge doubles), flow patterns, nucleation superheat, Cooper and Zuber CHF in a flooded evaporator, Chen flow boiling and the cost of DX superheat, Nusselt film condensation, Kern tube banks, air in condensers by Dalton, Lockhart–Martinelli friction, Clausius–Clapeyron suction penalty (12 vs 29 kPa per K), Wallis oil return and double risers, R-410A condensing near its critical point in Gulf heat; 24 problems (10 deep), 13 cards, 11 glossary terms; HVAC Mastery roadmap `also` link (components stage) |
| 6 | Mass Transfer | done 17 Dec 2026: Fick and Stefan diffusion (a still drain trap lasts 520 days, so fast drying means airflow), Sc, Sh and Chilton–Colburn (Le 0.88), hotel pool evaporation, the enthalpy potential (wet fin moves 1.5–2.9× its sensible heat), pad effectiveness 1 − e^−NTU, Merkel NTU by Chebyshev (+1 K wet bulb = +34 % NTU), tower water balance and Dubai's TSE directive, wet-coil depth set by leaving humidity ratio; 24 problems (10 deep), 13 cards, 11 glossary terms; HVAC Mastery roadmap `also` link (psychrometrics stage); no Handbook mentions on this topic to link |
| 7 | Fundamentals of Control | next |
| 8 | Sound and Vibration | |
| 9 | Thermal Comfort | |
| 10 | Indoor Environmental Health | |
| 11 | Air Contaminants | |
| 12 | Odors | |
| 13 | Indoor Environmental Modeling | |
| 14 | Climatic Design Information | |
| 15 | Fenestration | |
| 16 | Ventilation and Infiltration | |
| 17 | Residential Cooling and Heating Load Calculations | |
| 18 | Nonresidential Cooling and Heating Load Calculations | |
| 19 | Energy Estimating and Modeling Methods | |
| 20 | Space Air Diffusion | |
| 21 | Duct Design | |
| 22 | Pipe Design | |
| 23 | Insulation for Mechanical Systems | |
| 24 | Airflow Around Buildings | |
| 25 | Heat, Air, and Moisture Control in Building Assemblies: Fundamentals | |
| 26 | Heat, Air, and Moisture Control in Building Assemblies: Material Properties | |
| 27 | Heat, Air, and Moisture Control in Building Assemblies: Examples | |
| 28 | Combustion and Fuels | |
| 29 | Refrigerants | |
| 30 | Thermophysical Properties of Refrigerants | |
| 31 | Physical Properties of Secondary Coolants (Brines) | |
| 32 | Sorbents and Desiccants | |
| 33 | Physical Properties of Materials | |
| 34 | Energy Resources | |
| 35 | Sustainability | |
| 36 | Global Climate Change | |
| 37 | Moisture Management in Buildings | |
| 38 | Measurement and Instruments | |
| 39 | Abbreviations and Symbols | |
| 40 | Units and Conversions | |
| 41 | Codes and Standards | |

Property chapters (30, 31, 33) and reference chapters (39–41) are written as *how to find, compute and check* the values (method, open data source, a short table we computed ourselves, traps), not as data dumps.
