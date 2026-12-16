# HVAC · Air Handling Units and FAHUs: Component by Component — status

_A fourth book in the HVAC class (admin request, 16 Dec 2026): the AHU taken apart component by component, down to materials and options, for a working engineer in the Middle East. Route `#/hvac/ahu-book`, folder `content/class-hvac/general/ahu-book/`. Admin only like the rest of HVAC; depth-first (CLAUDE.md §1e): Roadmap first, Problems tab, worked solutions with Approach / Check / A complete answer shows / Where people slip / Going further._

Plan doc (three product books: AHU, FCU, air-cooled chillers): https://claude.ai/artifact/9YbqYpzKGU6bFDqEgQpVam. The FCU and chiller books follow this one (admin chose AHU first, 16 Dec 2026). The chiller book will follow the water: chilled water in, evaporator, the refrigerant circuit that cools it, chilled water out (admin decision, 16 Dec 2026).

## How every component is written (admin request: "down to component details")
1. What it is, with our own cut-away SVG (`ng-figure` with pins + `ng-draw`).
2. The options on the market as a compare table, with typical values.
3. The physics behind the choice, as a worked calculation with fresh numbers (`ng-numerical`).
4. How to choose by location: plant room, roof, coast, hospital, kitchen, pool.
5. The submittal check: what to ask for and what proves it.
6. Factory, delivery and site checks.
7. Site faults: symptom → cause → test → fix.
8. **Project file** (admin request, 16 Dec 2026: "image one project from tender to installation stage and challenges at each stage"): the last `##` section of every chapter, `## Project file: the coastal hospital FAHUs`, follows that component through the same imagined project in seven stages: 1 Tender (read the clause, find its traps, tender query, compliance line with alternatives), 2 Submittal (what gets *Revise and resubmit* and why), 3 Factory (witness test), 4 Delivery and storage, 5 Installation, 6 Start-up and commissioning, 7 First summer (defects). One worked number where the stage needs it, an `ng-explain` that has the reader write a compliance line or query on paper, *In one breath*, and two case problems at the end of questions.json labelled *Project file (imagined)*. Clauses are our own wording of a typical spec, never copied from a real one.

9. **Interview questions** (admin request, 16 Dec 2026: "keep adding interview questions for 15 year exp product engineer trying to become product manager", for the AHU, chiller and FCU books): four at the end of every chapter's questions.json, label `Interview-style`, topic `Interview: product engineer` (2, sa3: depth, field diagnosis, explaining to sales) or `Interview: product manager` (2, la5: standard offer vs options, make or buy, pricing, business cases, competitor response, claims, honesty in compliance). Model answer: **Approach:** what the panel is testing, numbered points, `:::tip A complete answer shows`, **Where people slip:**, **Going further:** (a likely follow-up). Generic reader, never the admin.

10. **Beginner shape (admin decision, 16 Dec 2026, after a beginner review: "Yes i agree lets rebuilt your way").** Every chapter, in this order:
   - a 2–3 sentence opening, then `:::tip Three big ideas` (three numbered, bold-led lines), then `:::tip You need from earlier` pointing to **Ch 0** (the primer in this book) and earlier chapters, never to unwritten HVAC Mastery chapters;
   - `## The puzzle: …` first: that chapter's first-summer failure from the project, told in short sentences, an `ng-explain` with id `chNN-guess` asking for a written guess, "Keep your guess";
   - teaching sections in **short sentences** (aim ≤ 15 words on average); maker names, catalogue numbers, standard clauses and links go in a tap-to-open note: `<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>` + blank line + Markdown + blank line + `</details>`, before the section's *In one breath*;
   - `## Site walk` before the project file: find, touch and photograph five things at a real unit ("Photos stay on your phone") + an `ng-explain`;
   - `## Project file` last, stage 7 headed **The puzzle, solved**.
   - cards.json opens with three cards `big-idea-1…3` (kind process) = the three big ideas.
   - Fact-check pass when a chapter is reworked: every number and claim either sourced in its Evidence note, computed, or labelled as our illustration / a rule of thumb.

### The project (keep these numbers in every chapter)
Imagined, not a real job: a 300-bed hospital on a Gulf coast, about 800 m from the sea (site C5). Four rooftop FAHUs, FAHU-01 to FAHU-04, each 5.5 m³/s of 100 % outdoor air: sand-trap louvre → dampers → filters → enthalpy wheel → chilled-water coil (off-coil about 12 °C) → drain pan → plug-fan array → silencer → fire damper at the outlet. Casing about 12 × 2.2 × 2.2 m (about 115 m² of panel). Summer design about 46 °C by day; humid nights about 34 °C with a 30 °C dew point. Casing clause: 50 mm, non-combustible or fire-rated, ≥ 40 kg/m³, EN 1886 T2 TB2 L1 (Ch 3). Skin clause: pre-painted GI "suitable for a coastal environment", GI inner, SS304 in wet sections (Ch 4). Ch 16 walks the whole project stage by stage; Ch 17 collects its site faults.

## Rules
- **Market claims are sourced.** Every "standard is …" or "option is …" links a maker's public catalogue, a standard or a regulator page, read at the time of writing. Single catalogues are examples, not a census: say so. Ranges are labelled *typical*. Makers named only beside a cited source; vendor-neutral otherwise; no catalogue text copied.
- **Codes:** UAE Fire and Life Safety Code, Dubai Municipality, Civil Defence, Al Sa'fat, Estidama, DEWA: state only what was read, with the edition; otherwise say the authority decides project by project.
- Never name the admin or his employer. No ASHRAE Handbook content (CLAUDE.md §1b).
- `[[terms]]` link the HVAC glossary (`data/glossary/hvac/`), senses with `"subject": "ahu-book"`.
- Question ids `hv-ahu-<NN>-qNN`; block ids `ch<NN>-<name>`; about 24 problems a chapter with at least 8 deep ones; labels `Field-style`.
- Numbers checked with python3 before commit.

## Chapters (in airflow order: admin decision, 16 Dec 2026)
Niyaz: "AHU book shall follow airflow direction with construction or panel appearing first then dampers filters coils fans fire dampers etc." So Unit A is the casing; Unit B walks the air from the intake to the outlet; Unit C is selection to site.

| Ch | Title | Down to | State |
|---|---|---|---|
| 0 | Before the AHU: air, water vapour, heat and fans (primer) | density and mass flow, moist air (w, RH, dew point, enthalpy), coil load and condensate, heat through walls and sweating, fan and system curves, fan laws | **done 16 Dec 2026** (beginner shape) |
| 1 | The AHU family: types and how to read a unit | unit types (modular double-skin AHU, FAHU, HRU, DX, packaged, rooftop, hygienic, pool, kitchen); section order; reading a GA drawing and section list; project file | **done 16 Dec 2026** |
| 2 | Frame and casing performance: EN 1886 classes | aluminium profiles, pentapost, corner pieces, thermal-break strip, base frame (GI channel height, lifting lugs), access doors (hinges, handles, viewports, marine lights), gaskets; EN 1886 D, L, filter bypass, T/U, TB with test methods, 2025 changes; project file | **done 16 Dec 2026** |
| 3 | Panel insulation: PUF vs mineral wool | PUF / PIR / mineral wool, U-value, kb and sweating, fire classes, leakage; project file | **done 16 Dec 2026** (project file added the same day) |
| 4 | Panel skins: GI, pre-painted GI and stainless steel | Z275 GI, pre-painted GI, SS304/316, aluminium, zinc life, edges, galvanic; project file | **done 16 Dec 2026** (project file added the same day) |
| 5 | Air intake: louvres, sand traps and weather hoods | louvre blade profile, free area, face velocity and water penetration class, sand-trap louvres and separation efficiency, bird and insect mesh, weather hoods and rain cowls, materials and coatings | **done 16 Dec 2026** |
| 6 | Dampers and mixing boxes | blade types (opposed, parallel, aerofoil), frame and blade material, seals (EPDM, silicone, edge and jamb), leakage classes (EN 1751), linkages and bearings, actuators (torque, spring return, modulating vs on/off), damper authority, mixing and stratification | **done 16 Dec 2026** |
| 7 | Filters for dust and sand | ISO 16890 classes vs EN 779 legacy, panel / pleated / bag / rigid / HEPA, frames and holding frames, gaskets and bypass, initial and final pressure drop, dust-holding capacity in Gulf dust, differential pressure gauges, change intervals and energy | **done 16 Dec 2026** |
| 8 | Heat recovery for humid fresh air | enthalpy and sensible wheels (media, desiccant, purge sector, seals, drive and VFD), plate exchangers (aluminium, polymer, bypass), heat pipes, run-around coils; efficiency, leakage (EATR, OACF), cross-contamination, condensate, Al Sa'fat / Estidama asks | **done 16 Dec 2026** |
| 9 | Cooling and heating coils | tubes (diameter, wall, rifled), fins (aluminium, copper, hydrophilic, pre-coated), fin spacing, rows and circuits, headers and connections, coil casing (SS), coatings (epoxy, Heresite-type, Blygold-type, e-coat), face velocity and carryover, eliminators, DX vs chilled water, test pressure | **done 16 Dec 2026** |
| 10 | Drain pans, traps and condensate | pan material (SS304, coated GI), slope in two or three directions, insulation under the pan, drain connection, trap height from fan pressure (draw-through vs blow-through), air locks, intermediate pans for stacked coils | **done 16 Dec 2026** |
| 11 | Fans, motors and drives | impeller (forward-curved, backward-curved, aerofoil, plug; steel, aluminium, composite), housing and inlet cone, shaft and bearings (L10 life), motor (IE3/IE4/IE5, EC vs AC with VFD, insulation class, IP rating, derating at 50 °C), belt vs direct drive, balancing grade, anti-vibration mounts and flexible connections, fan and system curves, fan arrays and redundancy, sound power by octave band (inlet, outlet, casing breakout), fan efficiency rules | **done 16 Dec 2026** |
| 12 | Silencers, humidifiers and UV lamps | splitter silencers (pod width, media, facing, insertion loss by octave band, pressure drop, self-noise), humidifiers (steam, evaporative, spray; water quality), UV lamps (wavelength, coil irradiation, lamp life, safety interlocks) | **done 16 Dec 2026** |
| 13 | Fire and smoke dampers at the unit | fire dampers (curtain, blade; fusible link, rating), smoke and fire-smoke dampers (actuators, end switches, testing), where they sit at the unit outlet, Civil Defence approval and listing | **done 16 Dec 2026** |
| 14 | Electrical, controls and BMS points | motor starters, VFDs and harmonics, MCC or unit-mounted panels, sensors (temperature, humidity, DP, airflow, CO2), a FAHU points list, sequences, BACnet | **done 16 Dec 2026** |
| 15 | Selection and the data sheet | reading a selection printout line by line, the technical compliance statement, Eurovent and other certificates, Dubai Municipality conformity | **done 16 Dec 2026** (beginner shape) |
| 16 | Factory tests, delivery, installation and commissioning | factory tests (casing leakage, run test, witness), delivery and storage, rigging, installation, start-up, TAB | **done 16 Dec 2026** (beginner shape) |
| 17 | An AHU site casebook | fault patterns from symptom to fix across all components | **done 16 Dec 2026** (beginner shape) |

Ch 3 and 4 were written first because the admin named panel insulation (PUF vs mineral wool) and skins (SS304, GI, coated GI) in his request. **Depth (admin, 16 Dec 2026):** every chapter goes down to the sub-components ("under fans impeller, motor, sound data etc"): the *Down to* column lists them. Order of the air path in a real unit varies (e.g. heat recovery before or after the filters, a pre-cool coil before the wheel): each chapter says where its part sits and why.

## Sources used (read 16 Dec 2026)
- Ch 5: Designing Buildings and H-V-C pages on EN 13030 classes; Colt sand-trap data sheet (EN 13181: 97.6 % at 0.5 m/s, 65.1 % at 1.3, 34.2 % at 2.0 m/s); AMCA guide to certified sand louvers (AMCA 500-L, test sand 74–699 µm). Ch 6: Engineering ToolBox (EN 1751 classes, 1999 edition; 2024 edition exists), Ruskin on AMCA 511 leakage classes and seals.
- Ch 1–2: Carrier 39HQ catalogue (Alarko, frame Z225 steel, ABS corners, base 62–160 mm); Swegon blog on casing classes (D, F9/F7 bypass, U1–U3, M vs R); iTeh summary of EN 1886:2025 (CEN foreword changes); KLIMARC blog (L classes at +700 Pa; marketing page, used only for numbers that match the standard's known limits).
- Panels and skins: Carrier 39HQM (SA), Acson CAT-AHU-2502, Daikin India air-side catalogue, Daikin D-AHU Hygienic 2024 (daikinmea.com), HNG AHU Eurovent catalogue, Shinko AHU catalogue (UAE), Rosenberg Airbox F40, Carrier 42MEL/MEH (FCU, for G90/Z275).
- Zinc: SSAB zinc coating page (Z275 ≈ 20 µm a face); American Galvanizers Association page on ISO 9223 zinc rates.
- Paint: Tata Steel Colorcoat PE 25 (RC3, 360 h, not for marine). Stainless: Wikipedia, marine grade stainless (316 composition, 316L near the sea).
- Fire: Dubai Municipality test procedure for thermal insulation under the UAE Fire and Life Safety Code (how the code applies to AHU casings not stated: authority decides).
- Daikin's UAE modular AHU PDF (daikinmea.com, Modular AHU UAE) did not open on 16 Dec 2026; try again for Ch 1–2.

- Ch 7: REHVA Journal on ISO 16890 (ePM1 / ePM2.5 / ePM10 / Coarse, conditioning step); MANN+HUMMEL filter guide; MANN+HUMMEL on Eurovent 4/21 energy classes. Ch 8: AHRI Standard 1061-2023 (EATR, OACF, sensible / latent / total effectiveness).

- Ch 9: Trane coil catalogue COIL-PRC002M (tubes, fins per foot, carryover charts, working pressures); AHRI 410-2023 (rating ranges); NIH 2015 coil and drain pan guide (2.0 m/s, 8 rows, 10 fpi); Alfa Laval e-coat leaflet (coating table, maker figures); Kaltra 2024 (e-coat ΔP and SWAAT results). Ch 10: NIH 2015 (slope 10 mm/m, pan length); Des Champs Air-Trap white paper (H = SP + 1 in, J = H/2; vendor-authored); CSE magazine condensate design (3/4 in, 1 % fall, US IMC example); Al Sa'fat version 2.0 copy on u.ae (601.02 air break 25 mm; 601.03 reuse from 350 kW; 502.10); a 2023 edition exists on dm.gov.ae, not yet read.

- Ch 11: AMCA 204-20 (BV categories, G 6.3, vibration limits); ABB technical note on IEC 60034-30-1 (IE2–IE4 values; a 2025 edition exists); Swedish Energy Agency review of EU 327/2011 (N 61/62); ebm-papst EC plug fan best-practice guide (spacing, ambient limits 40–60 °C by model); NIH 2023 fan array bulletin (N+1, damper per fan, VFD per motor, ≤ 8 fans). Ch 12: TROX MS splitter attenuator page (IL example 5…34 dB, ISO 7235, A1 wool, VDI 6022); CSE magazine on UV-C (≈ 9 000 h life, ≈ 50 % derating in cold moving air, interlocks; its ASHRAE Handbook irradiance figure deliberately not used); Schoen, ASHRAE Journal Aug 2021 (life ≈ 10 000 h, dose model, door and airflow switches).

- Ch 13: UL dampers marking and application guide (UL 555 1½ h / 3 h ratings, dynamic closure ≥ 2000 fpm and ≥ 4 in. wg; UL 555S leakage Class I 8, II 20, III 80 cfm/ft²); Swegon blog on EN 15650 / EN 1366-2 classification (E, I, S, ve/ho, i↔o); BSI guide for UAE exporters (Civil Defence listing). Ch 14: DEWA Electricity Wiring Regulations 2017 (PF 0.9–1, 0.95 recommended; IP55 outdoor isolators; starting current limits); power-quality summary of IEEE 519-2022 (TDD 5 % for Isc/IL < 20 up to 20 %; voltage THD 8 % at ≤ 1 kV); Chipkin on BACnet device profiles (B-AAC, B-ASC, BTL).

- Ch 0: own computations (Magnus coefficients of Alduchov and Eskridge 1996; ideal-gas moist-air relations); no market claims.
- Ch 15: Eurovent Certification news on the 2016 AHU energy classes (RS 6/C/005-2016, A+ new, old A → C); REHVA Journal table of class criteria (speed, HR efficiency and drop, fan efficiency); Eurovent programme focus on AHUs (model box, software, one real unit per range every 3 years); AHRI programme pages for AHU supply fans (430/431-2020) and casings (1350/1351-2014); Zawya 2016 press release on a Dubai Central Laboratory panel certificate (ASTM C 518, EN 13501-1, EN ISO 11925-2). Ch 16: prEN 1886:2024 sample (±400 Pa; classes only for the real unit); an ebm-papst plug-fan data sheet (inlet ring k-factor 348). Ch 17: no new sources (each case rests on its chapter).

## Next
Ch 1–17 are written; Ch 15–17 in the beginner shape (rule 10). Next, in this thread, quality over speed: Ch 0 primer done (unit P, roadmap stage `primer`). Now rework **Ch 1–14** into the beginner shape with a fact-check pass, two chapters a PR (known item: Ch 8 model answer "EATR well under 1 %" for hospitals has no source). Then the chiller book (water-flow order) and FCU book, both in the beginner shape from the start.
**EN 1886:2025** replaced the 2007 edition (U1–U3 replace T1–T5; leakage at ±400 Pa): Ch 2 explains it; Ch 3 still quotes 2007 T classes, which specs still use. Add a Gulf-maker catalogue for each claim where one is public.
