# HVAC · HVAC Mastery — status and roadmap

_A class after Class 12 (admin decision, 7 Dec 2026): one combined book for mastery in HVAC, for engineering students, fresh graduates and working engineers. Not CBSE: no board paper. Self-test paper 80 marks, 3 hours (`data/patterns/class-hvac/hvac-mastery.json`). Class id `hvac`, stream `general` (no streams), route `#/hvac/hvac-mastery`._


> **Depth first (admin decision, 12 Dec 2026; CLAUDE.md §1e).** This book is not an exam book: no Formula sheet, Exam eve, Exam mode or marks on its pages. It opens with its **Roadmap** (`roadmap.json`: 7 stages, each with the first principles it builds, the problems you can then solve and a checkpoint on paper), chapters have a **Problems** tab (Check the idea · Reason it out · Deep problems), and every question and answer serves deep understanding. New questions: about 24 a chapter as a ladder with at least 8 deep problems; worked solutions with **Approach / Check / A complete answer shows / Where people slip / Going further**, never minutes or marks. Where the lines below still say "exam", "self-test" or "answer-script", §1e wins.

## Source books — priority (admin decision, 7 Dec 2026: Sapali and ASHRAE Fundamentals are top priority)
1. **S.N. Sapali, *Refrigeration and Air Conditioning*, 2nd ed. (PHI, 2014) — the spine.** Every chapter of our book maps to Sapali sections (table below), and every Sapali section must be covered somewhere, at least at Sapali's depth, with numericals of the same kind and level. Full chapter PDFs (with an OCR text layer) are in the admin's Drive: HVAC → *Sapali chapters (for ng)* (ids in the table at the end of this file).
2. **ASHRAE Handbook—Fundamentals 2021, SI — the practice checklist.** Each chapter adds the practice topics ASHRAE Fundamentals covers for it (column "ASHRAE checklist" below: our own short topic notes from its chapter and section headings). **Nothing from the Handbook's text, tables, figures or examples goes into notes**, and the Handbook is not copied to Drive for the scheduled runs (ASHRAE's policy forbids putting its content into AI tools). Use standard engineering knowledge for the methods it names.
3. C.P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (Tata McGraw-Hill, 2009) — only to fill gaps (solar geometry, building heat transfer, coil design, controls).
4. Çengel & Boles, *Thermodynamics*, 5th ed. — only for Unit A foundations.

**Copyright rule for this subject:** every line is our own wording and every drawing our own SVG. The books give the topic list and the expected depth; the explanations, examples and numbers are written fresh (standard engineering values, all numericals checked by computation). Never copy a book's worked example with its numbers.

## Roadmap: 35 chapters in 7 units (source map)
Units are A–G in the app. Sapali chapter numbers as **S** (top priority: cover every listed section), ASHRAE Fundamentals as **AF** (top priority as a practice checklist), Arora as **A**, Çengel as **Ç** (gap-fillers).

**Unit A · Foundations** (why: every cycle and every load calculation is the first law, a property chart and Q = UAΔT)
| Ch | Title | Sources |
|---|---|---|
| 1 | Units, energy and the first law | S1.1–1.12 · A1.2–1.7 · Ç1, 2, 4, 5 |
| 2 | Pure substances, property tables and the p–h chart | S1.13–1.14 · A1.8–1.15 · Ç3 |
| 3 | The second law: refrigerators, heat pumps and COP | S1.12, 3.5 · A2 · Ç6, 7 |
| 4 | Heat transfer for HVAC engineers | S12.2–12.3 · A1.16–1.26 · AF Heat Transfer, Mass Transfer |
| 5 | Fluid flow: pressure, Bernoulli and friction | S15.4–15.8 · AF Fluid Flow, Two-Phase Flow |

**Unit B · Refrigeration cycles**
| 6 | Methods of refrigeration | S2 · A1.10, 11.4 |
| 7 | Air refrigeration and aircraft cooling | S3 · A11 |
| 8 | The simple vapour compression cycle | S4.3–4.5 · A3.1–3.4 · Ç11 · AF Thermodynamics and Refrigeration Cycles |
| 9 | The real cycle: superheat, subcooling and pressures | S4.6–4.8 · A3.5–3.9 |
| 10 | Refrigerants, the environment and lubricants | S5 · A4 · AF Refrigerants, Secondary Coolants |
| 11 | Multipressure and cascade systems | S6 · A5 |
| 12 | Vapour absorption and ejector systems | S7 · A12, 13 |

**Unit C · Refrigeration components**
| 13 | Compressors | S11 · A6 |
| 14 | Condensers and heat rejection | S12.8 · A7 |
| 15 | Evaporators and liquid chillers | S12.4–12.7 · A9 |
| 16 | Expansion devices | S13 · A8 |
| 17 | The complete system: matching, piping, charging and service | S14 · A10, 4.24 |

**Unit D · Psychrometrics and comfort**
| 18 | Moist air and the psychrometric chart | S8.1–8.3 · A14 · Ç14 · AF Psychrometrics |
| 19 | Air-conditioning processes on the chart | S8.4–8.9 · A15.1–15.3 · Ç14 |
| 20 | Thermal comfort and design conditions | S9.2–9.5 · A16 · AF Thermal Comfort, Climatic Design Information |
| 21 | Ventilation and indoor air quality | S9.10–9.11 · AF Indoor Environmental Health, Air Contaminants, Odors, Ventilation and Infiltration |

**Unit E · Heating and cooling loads**
| 22 | Solar radiation and heat gain through glass | S9.8 · A17 · AF Fenestration |
| 23 | Heat flow through walls and roofs | S9.7 · A18 · AF Heat, Air and Moisture Control |
| 24 | Cooling and heating load calculation | S9.6–9.17 · A19 · AF Residential and Nonresidential Load Calculations |
| 25 | Applied psychrometrics: SHF, bypass factor and supply air | S9.18–9.20 · A15.4–15.6, 19.4–19.8 |

**Unit F · Air-side systems and equipment**
| 26 | Air-conditioning systems: unitary to central | S10.1–10.11 · A23.7 |
| 27 | Coils, air washers, cooling towers, humidifiers and filters | S10.12–10.16 · A20 |
| 28 | Fans and fan laws | S10.17 · A22 |
| 29 | Duct design | S15 · A21.2–21.6 · AF Duct Design |
| 30 | Room air distribution and clean spaces | S15.13 · A21.1, 21.7–21.8 · AF Space Air Diffusion |

**Unit G · Controls, energy and applications**
| 31 | Controls for refrigeration and air conditioning | A23 · AF Fundamentals of Control |
| 32 | Water piping and insulation | AF Pipe Design, Insulation for Mechanical Systems |
| 33 | Energy, sustainability and measurement | A19.10 · AF Energy Estimating, Sustainability, Measurement and Instruments |
| 34 | Sound and vibration in HVAC | AF Sound and Vibration |
| 35 | Food refrigeration, cold storage and cryogenics | S16, 17 · A24 |

Left out on purpose: `subject.json → not_in_syllabus` (compressible flow, combustion chemistry, power cycles, full numerical simulation).

## ASHRAE Fundamentals checklist per chapter (topics to cover; our own wording, no Handbook content)
- ch-01–03: stored energy and energy in transit; first and second laws applied to refrigeration cycles; equations of state.
- ch-02: computing properties of pure fluids; phase equilibrium and why mixtures glide.
- ch-04: conduction, convection, radiation; heat exchangers (LMTD and effectiveness–NTU); fins and heat-transfer augmentation.
- ch-05: fluid properties; Bernoulli and the energy equation; laminar vs turbulent flow; friction and fitting losses; noise in flow.
- ch-08–09: Carnot vs theoretical single-stage cycle; real-system losses; the Lorenz cycle idea for gliding mixtures.
- ch-10: refrigerant properties, performance, safety classes, leak detection, material compatibility; secondary coolants (brines, inhibited glycols); low-GWP options (R-32, R-1234yf/ze, R-290, R-744, R-717).
- ch-11: multistage vapour-compression cycles.
- ch-12: absorption (ideal thermal cycle, working-fluid pairs, glide, cycle diagrams) and adsorption systems.
- ch-14–15: boiling and condensing heat transfer; two-phase pressure drop.
- ch-18–19: moist-air composition, standard atmosphere and altitude, humidity parameters, thermodynamic wet bulb and dew point, chart construction, the standard processes incl. water injection and space heat/moisture gains.
- ch-20: human thermoregulation and the body heat balance; comfort conditions (PMV/PPD idea, adaptive comfort); local discomfort (draught, radiant asymmetry, floor temperature); climatic design conditions (percentile design days, degree-days).
- ch-21: contaminant classes (particles, gases), indoor health factors, odours and dilution, ventilation rate procedure idea, infiltration driving forces (stack, wind), airflow around buildings, tracer-gas measurement.
- ch-22: fenestration components, U-factor, SHGC and visible transmittance, shading attachments, air leakage, daylighting; clear-sky solar radiation on tilted surfaces.
- ch-23: heat, air and moisture in assemblies: R-values in series and parallel, thermal bridges, air barriers, vapour retarders, condensation risk (dew-point method).
- ch-24: internal gains, infiltration and moisture gains, fenestration gains; heat-balance and radiant time series methods (concept and simplified use); CLTD/CLF as the older method students still meet; heating load; residential vs non-residential.
- ch-25: system load effects (fan heat, duct gains, return plenum), supply-air quantity.
- ch-27: simultaneous heat and mass transfer at wetted surfaces (coils, air washers, cooling towers); desiccant dehumidification.
- ch-29: duct design (Bernoulli, system analysis, fitting resistance, fan–system interface, equal friction / static regain).
- ch-30: jets, throw, terminal velocity, mixing vs displacement vs stratified distribution.
- ch-31: control fundamentals (loops, P/PI/PID, sensors, actuators, valves and dampers), building automation networks (BACnet idea), commissioning.
- ch-32: pipe design (sizing, materials, water hammer, expansion), insulation design (condensation control, economic thickness).
- ch-33: energy estimating (degree-day and bin methods, simulation idea, calibration), energy resources, sustainability, measurement and instruments (temperature, humidity, pressure, flow, air velocity).
- ch-34: sound power vs pressure, dB addition, NC/RC ratings, paths and control, vibration isolation.

## How each chapter is written
- Same three layers as every ng subject (CLAUDE.md §4): Read (`notes.md`), Must know, Problems (~24, a ladder: checks → reason it out → at least 8 deep first-principles problems; §1e), formulas sheet, 8–15 cards, and the §4d checklist.
- *Numerical subject*: every formula gets an `ng-numerical` with fresh numbers; every cycle a p–h sketch to draw (`ng-draw`); every process an `ng-steps`.
- Field focus: each chapter adds one **"On site"** tip (how the idea shows up in selection sheets, submittals, commissioning or a fault) and practical units (TR, BTU/h, cfm, in wg next to SI).
- Question ids `hv-<chapter number>-qNN`; block ids `ch<NN>-<name>`; labels: no PYQ tags (no board), stars = how often the idea matters in practice and exams (estimate).

## Mastery schedule (for a learner; the app's Timetable can run it)
About 5 sessions a week of 45–60 minutes, one chapter a week (heavier chapters 1½ weeks), every session ending on paper.
| Weeks | Unit | Milestone on paper |
|---|---|---|
| 1–5 | A Foundations | One-page formula sheet; SFEE applied to 5 devices |
| 6–13 | B Cycles | Draw any cycle on p–h from memory and solve it in 10 minutes |
| 14–19 | C Components | Size a TXV, condenser and compressor for one system |
| 20–23 | D Psychrometrics | Plot any process on a blank chart by hand |
| 24–28 | E Loads | Full cooling load of one room by hand |
| 29–34 | F Air side | Coil + fan + duct design of one zone |
| 35–40 | G Controls & applications | One whole-building problem solved end to end on paper, no clock |

## GCC practice track: Unit H (admin decision, 12 Dec 2026)
Niyaz asked for more than notes: the book must make a working engineer in the Middle East an expert on the **products** of the air side, chillers and controls, with theory, practice and the site problems of a technical role, taught through publicly documented regional projects. Unit H (ch 36–47) does that. It is written **before** the rest of the Sapali spine (ch 07–35); the spine continues after Unit H.

**Rules for every Unit H chapter**
- Voice: a senior HVAC engineer in the GCC market. Gulf conditions throughout: hot and humid design days, dust, sand, salt, long cooling seasons, district cooling, TSE water.
- **Verified facts only, with a source link inline** in notes (`[Source, date](url)`): every project fact, number, date, regulation, edition. Prefer official pages (dm.gov.ae, dlp.dubai.gov.ae, dewa.gov.ae, doe.gov.ae, ashrae.org, fifa.com, company press releases on mediaoffice.ae, wam.ae, zawya.com). If a fact cannot be verified, leave it out or say it is unverified. Quote standards' editions as adopted by the authority, and say "check the edition" where unsure.
- Engineering values (ratings, typical ranges) are labelled *typical*; worked numbers are ours and checked with python3.
- Never name the admin or his employer, and never write as if about one company's products; makers are named only inside sourced project facts.
- Depth-first problems (CLAUDE.md §1e): about 6 checks, 8 reason-it-out, at least 8 deep (la5/case, real plants and rooms). Answers: Approach / Given / Model / Solution / Check / `:::tip A complete answer shows` / Where people slip / Going further.
- `[[terms]]` link the **HVAC glossary** (`data/glossary/hvac/<letter>.json`), never the shared Dictionary.

| Ch | Title | What it must make the reader able to do | Projects and sources to use (verify first) |
|---|---|---|---|
| 36 | Designing for the Gulf: climate, codes and landmark projects | Pick design days, size fresh air, know which rule owns which question | Done (sources in the notes) |
| 37 | Chillers for 50 °C | Read and compare chiller data sheets, judge air- vs water-cooled, diagnose summer trips | Done |
| 38 | Chilled-water plants: pumping, ΔT, thermal storage and optimisation | Lay out primary-variable and primary–secondary plants; fix low ΔT; size TES | Burj Khalifa ice storage (Ch 36 sources); ASHRAE Guideline 36 / plant kW/TR ideas |
| 39 | District cooling in the GCC: plants, networks, ETS and tariffs | Design and commission an ETS; read a DC contract; capacity vs consumption charges | Empower, Tabreed, Emicool, Qatar Cool (press releases), Dubai RSB Resolution 6 of 2021 and the 2025 resolution, Abu Dhabi DoE DC regulations |
| 40 | AHUs and FAHUs: anatomy, selection and heat recovery for humid fresh air | Select a FAHU: coils for latent load, wheels/plates/run-around, filters for dust, condensate | Al Sa'fat / Estidama heat-recovery and IAQ requirements (check text) |
| 41 | FCUs, VAV and terminal units | Select FCUs and VAV boxes, avoid condensation on ceilings, controls and noise | Hotel and office tower practice |
| 42 | Fans and ductwork in practice | Fan selection and arrays, EC fans, SMACNA leakage classes, smoke control interface | Civil defence (UAE Fire and Life Safety Code) for stair pressurisation |
| 43 | BMS and BACnet | Points lists, BACnet objects and services, integration of chillers and DC meters | ASHRAE 135 (BACnet), BTL listing |
| 44 | Sequences of operation and chiller-plant optimisation | Write and test sequences; chiller staging, CHW reset, condenser-water optimisation | ASHRAE Guideline 36; published plant-optimisation case studies in the GCC |
| 45 | Submittals, factory tests and technical compliance | Build a clause-by-clause compliance statement; witness a chiller factory test | AHRI 550/590 test tolerances; UAE.S 5010 registration |
| 46 | Testing, adjusting, balancing and commissioning | Run TAB and functional tests; commissioning documents | ASHRAE Guideline 0 / Standard 202, NEBB/AABC, CIBSE codes |
| 47 | Site problems and failures: a Gulf casebook | Diagnose 20+ real failure patterns from symptoms | Composite cases from public sources only; Qatar 2022, Expo 2020, NEOM only with verified facts |

NEOM: only facts from official or reputable public sources, checked at the time of writing (plans have changed since 2024); say "announced" vs "built" honestly.
After Unit H, add a Unit H stage to `roadmap.json` (once the depth-first PR #10 has merged) and return to ch-07 of the Sapali spine.

## Claimed
- ch-38 · 2026-12-12 19:41 UTC

## Done
- **Sources (7 Dec 2026, later):** admin made Sapali and ASHRAE Fundamentals top priority. Sapali split into 18 chapter PDFs with an OCR text layer in Drive (HVAC → Sapali chapters (for ng)); scheduled runs read the mapped chapter in full. ASHRAE checklist per chapter added above. ch-01 checked against Sapali ch 1 sections 1.1–1.11 (1.12–1.14 go to ch-02 and ch-03).
- **Setup (7 Dec 2026):** `hvac` class live in `data/classes.json`; app taught the new class (router, `streamless`, `className()` labels, admin code check, schemas; `sw.js` dev41); `supabase/migrations/008_hvac_class.sql` (admin must run it once so *New member* and groups accept the HVAC class); `subject.json` with all 35 chapters; self-test pattern.

- **ch-01 Units, energy and the first law (7 Dec 2026):** all six files. Read: 8 sections (units and TR, absolute vs gauge, systems, energy/work/heat, first law, ideal-gas and polytropic processes, SFEE, limits of the first law); figures: pressure levels, closed vs control volume, p–V work area; SFEE loop steps; polytropic `ng-graph`; 6 `ng-numerical`, 1 `ng-derive`, fill, compare, 2 explain, 3 mnemonics; 21 dictionary terms (kind `term`, subject `hvac-mastery`). 11 cards. 28 questions (10 MCQ, 4 A–R, 4 × 2, 4 × 3, 3 × 5, 3 case), every number checked by computation. build-index 0 warnings; content-check 0 FAIL 0 WARN.

- **ch-02 Pure substances, property tables and the p–h chart (7 Dec 2026):** all six files. Sapali covered: S1.13 (pure substance, constant-pressure heating of ice/water with water's anomalies, T–v isobars, triple point, sublimation, critical point, normal substances) and S1.14 (p–v, T–s, h–s and p–h phase diagrams); Sapali's end-of-chapter R22 quality-type numerical done with our own R-134a numbers. Arora gap-fillers: saturation-curve fit ln p = A − B/T, equation of state and compressibility factor (R-K / Peng–Robinson named), Clapeyron equation with a table check, refrigerant reference state (h = 200, s = 1.00 at 0 °C). ASHRAE checklist topics added (own wording): computing pure-fluid properties from equations of state; phase equilibrium of blends (azeotropic vs zeotropic, bubble/dew point, glide, liquid charging). Read: 9 sections; figures: heating curve (`ng-steps`), T–v dome with isobars, p–T phase diagram, T–s dome, **p–h chart skeleton `ch02-ph-chart` (reuse in ch-08 with `svg: ref`)**; 7 `ng-numerical`, 1 `ng-graph` (saturation curve, presets R-134a/R-32/R-717), 1 `ng-derive`, 2 `ng-draw`, 3 `ng-compare`, 2 `ng-fill`, 2 `ng-explain`, 4 mnemonics; 2 On-site tips. R-134a property values computed from a standard equation of state (IIR reference) and rounded. 23 dictionary links; 22 new entries (pure-substance, sensible-heat, latent-heat, saturation-temperature, saturated-liquid, subcooled-liquid, superheated-vapour, critical-point, triple-point, vapour-quality, entropy, isentropic, interpolation, superheat, subcooling, compressibility-factor, clapeyron-equation, azeotrope, zeotropic-blend, bubble-point, dew-point, temperature-glide; new letter files v and z). 13 cards. 28 questions (10 MCQ, 4 A–R, 4 × 2, 4 × 3, 3 × 5, 3 case), every number checked by computation. build-index 0 warnings; content-check 0 FAIL 0 WARN; every figure and pin looked at on a phone-sized screenshot.
- **ch-03 The second law: refrigerators, heat pumps and COP (8 Dec 2026):** all six files. Sapali covered: S1.11 (PMM-I and its converse, limits of the first law, thermal reservoir, source and sink, cyclic heat engine), S1.12 (Kelvin–Planck, PMM-II, Clausius), S3.5 (heat engine, refrigerator, heat pump, COP_R, COP_HP = COP_R + 1, real heat-pump COP falling in cold weather), S3.6.1 (reversed Carnot cycle on p–v and T–s, Carnot COP for cooling and heating, effect of each temperature), S3.6.2 (limitations of the reversed Carnot cycle), S3.6.4 (vapour as refrigerant: wet compression, dry compression and the superheat horn, throttle instead of expander → standard vapour cycle). S3.6.3 (air cycle with constant-pressure processes) only named here; ch-07 covers it with Bell–Coleman. Arora 2 gap-fillers: Carnot principle proof by contradiction, EER and kW/TR (HP/TR idea), heat pump vs resistance heater, selection of evaporating and condensing temperatures (finite ΔT, air- vs water-cooled). Çengel 6–7: reversible/irreversible processes and irreversibilities, thermodynamic temperature scale, Clausius inequality, entropy and T–s areas, entropy change (phase change, solid/liquid, ideal gas), increase of entropy principle. ASHRAE checklist topics added (own wording): second law applied to refrigeration cycles: entropy generation, lost work $T_0 S_\text{gen}$, $W = W_\text{min} + T_0 S_\text{gen}$, second-law efficiency. Read: 9 sections (3 305 prose words); figures: heat engine vs refrigerator between reservoirs `ch03-three-devices`, reversed Carnot on p–v and T–s `ch03-carnot-pv-ts`, `ng-steps` from reversed Carnot to the vapour cycle on the T–s dome `ch03-carnot-to-vcr` (superheat horn, throttle); `ng-graph` Carnot COP vs evaporating temperature (slider: condensing temperature); 8 `ng-numerical`, 3 `ng-derive` (Carnot principle, Carnot COP from T–s, lost work), 2 `ng-draw`, 1 `ng-fill`, 2 `ng-explain`, 3 mnemonics; 2 On-site tips. 23 dictionary links; 19 new entries (thermal-reservoir, heat-engine, thermal-efficiency, kelvin-planck-statement, clausius-statement, coefficient-of-performance, heat-pump, energy-efficiency-ratio, reversible-process, irreversibility, carnot-principle, thermodynamic-temperature-scale, reversed-carnot-cycle, wet-compression, superheat-horn, clausius-inequality, entropy-generation, lost-work, second-law-efficiency); `entropy` entry updated with its second-law definition. 13 cards. 28 questions (10 MCQ, 4 A–R, 4 × 2, 4 × 3, 3 × 5, 3 case), every number checked by computation. build-index 0 warnings; content-check 0 FAIL 0 WARN; every figure and pin looked at on a 360 px screenshot.
- **ch-04 Heat transfer for HVAC engineers (8 Dec 2026):** all six files. Sapali covered: S12.1 (why heat transfer rates rate evaporators and condensers), S12.2 (Fourier's law, k ordering, steady vs unsteady, slab, cylindrical wall, composite wall with films and the electrical analogy, composite cylinder for insulated refrigerant lines, critical radius, overall U for plane wall and tube on inner or outer area with inside/outside fouling resistances), S12.3 (Newton's law, natural vs forced convection with HVAC examples, laminar/turbulent, variables that set h, Pr, Gr, Nu, general correlation $Nu = cRe^mPr^n$, bulk vs film temperature); also the heat-transfer pieces of S12.4 used later (evaporator LMTD with constant refrigerant temperature, AMTD vs LMTD, air temperature falling most across the first row, primary vs secondary fin area). Arora 1.16–1.26 gap-fillers (from standard knowledge; the Arora PDF returns only its first part): radiation (black body, emissivity, Stefan–Boltzmann, radiation coefficient), Dittus–Boelter and laminar Nu, parallel vs counterflow, LMTD derivation, ε–NTU, fin efficiency and surface effectiveness, lumped capacity with Biot number. ASHRAE checklist topics added (own wording): conduction, convection, radiation; LMTD and ε–NTU; fins and heat-transfer augmentation (louvred fins, inner-grooved tubes); mass-transfer analogy (Fick's law, Lewis number near 1, enthalpy-driven wet coils) as a pointer to ch-27. Read: 12 sections (3 461 prose words); figures: composite wall with resistance chain `ch04-composite-wall`, insulated pipe with chain `ch04-insulated-pipe`, parallel vs counterflow profiles `ch04-hx-profiles`, plate-fin coil `ch04-fin-coil`; `ng-steps` heat path through a condenser tube `ch04-tube-heat-path`; 2 `ng-graph` (critical radius, air temperature through a DX coil); 12 `ng-numerical`, 3 `ng-derive` (cylinder, critical radius, LMTD), 2 `ng-draw`, 3 `ng-compare`, 2 `ng-fill`, 4 mnemonics; 4 On-site tips (dew point on cold lines, fouling allowance on chiller sheets, dirty fins, sensor lag). Trade units: BTU/h ft °F, BTU/h ft² °F, R-value, fouling in h ft² °F/BTU. 24 dictionary links, 24 new entries (fouriers-law, thermal-conductivity, thermal-resistance, critical-radius-of-insulation, boundary-layer, heat-transfer-coefficient, natural-convection, forced-convection, reynolds-number, prandtl-number, nusselt-number, grashof-number, bulk-temperature, film-temperature, overall-heat-transfer-coefficient, fouling-factor, black-body, emissivity, counterflow, log-mean-temperature-difference, heat-exchanger-effectiveness, number-of-transfer-units, fin-efficiency, biot-number). 13 cards. 28 questions (10 MCQ, 4 A–R, 4 × 2, 4 × 3, 3 × 5, 3 case), every number and every `ng-numerical` range checked by computation. build-index 0 warnings; content-check 0 FAIL 0 WARN; every figure and pin looked at on a 360 px screenshot.

- **ch-05 Fluid flow: pressure, Bernoulli and friction (9 Dec 2026):** all six files. Sapali covered: S15.4 (steady incompressible flow, continuity, duct resizing for velocity), S15.5 (energy equation for pipe flow with pump head and friction head, pump head for a lift), S15.6 (total, static and velocity pressure, $V = \sqrt{2p_v/\rho}$, manometer arrangements for the three pressures), S15.7 (static regain in a diverging duct, reduced by friction), S15.8 (friction and dynamic losses; Darcy–Weisbach, friction factor: laminar 64/Re, Blasius, rough-pipe formula and Moody chart, Re); also S15.9 (rectangular duct equivalent to circular: equal-flow 1.265 form derived, equal-velocity 2ab/(a+b), aspect ratio) and S15.10 (dynamic losses: sudden enlargement, contraction and vena contracta, entry/exit, bends and tees, equivalent length $KD/f$) at the level the fan/duct chapters need. ASHRAE checklist topics added (own wording): fluid properties and altitude density, Bernoulli and the energy equation, laminar vs turbulent, Swamee–Jain/Colebrook, Darcy vs Fanning, Huebscher equivalent diameter, fitting K values, system curve $\Delta p \propto Q^2$, fan/pump power, two-phase flow patterns and oil return, flow noise and velocity limits, cavitation. Read: 12 sections (about 3 400 words incl. boxes); figures: continuity sketch, pitot-static tube with manometer `ch05-pitot` (ng-figure + ng-draw), diverging duct `ch05-diverging-duct` (ng-figure + ng-draw), `ng-steps` total and static pressure along an air system `ch05-pressure-line`; 2 `ng-graph` (friction factor vs Re with roughness slider; system curve); 11 `ng-numerical`, 2 `ng-derive` (energy equation from SFEE; equal-friction equivalent diameter), 1 `ng-compare`, 2 `ng-fill`, 1 `ng-explain`, 3 mnemonics; 3 On-site tips (filter manometer, pitot traverse averaging, low airflow checks). Trade units: in wg, psi, ft of water, cfm, fpm, $V = 4005\sqrt{p_v}$. 25 dictionary links; 23 new entries (viscosity, incompressible-flow, continuity-equation, manometer, bernoulli-equation, static-pressure, velocity-pressure, total-pressure, pitot-tube, static-regain, laminar-flow, turbulent-flow, darcy-weisbach-equation, friction-factor, relative-roughness, moody-chart, hydraulic-diameter, equivalent-diameter, loss-coefficient, equivalent-length, system-curve, two-phase-flow, cavitation); reused reynolds-number and gauge-pressure. 12 cards. 28 questions (10 MCQ, 4 A–R, 4 × 2, 4 × 3, 3 × 5, 3 case), every number checked by computation. build-index 0 warnings; content-check 0 FAIL 0 WARN; every figure and pin looked at on a 360 px screenshot.

- **ch-06 Methods of refrigeration (9 Dec 2026):** all six files. Sapali covered: S2.1 (definition, history), S2.2 (applications: chillers, ice plants, domestic, dairy, soft drinks, cold storage, transport, industrial humidity control, cryogens and air separation; our own short storage table), S2.3 (non-cyclic / cyclic / other), S2.3.1 ice refrigeration with drawbacks, S2.3.2 evaporative refrigeration (porous pot, cooling towers; snow-making only named), S2.3.3 dry ice, S2.3.4 liquid-gas (LN₂) refrigeration and throttling of gas, S2.3.5 steam-jet with flash calculation, S2.3.6 thermoelectric (Seebeck, Peltier, Q = ΠI), S2.3.7 vortex tube with advantages and limits, S2.3.8 solar (PV, solar Rankine, solar absorption), S2.3.9 magnetic refrigeration and its four-step cycle, S2.3.10 reversed Carnot with air (COP only; full treatment ch-07), S2.3.11 vapour compression overview (high and low sides; full treatment ch-08). Arora gap-fillers (standard knowledge): Joule–Thomson coefficient and inversion curve, isentropic expansion vs throttling, Peltier net cooling $Q_c = \alpha IT_c - \tfrac12I^2R - K\Delta T$, optimum current, figure of merit Z, vortex-tube energy balance and cold fraction, evaporative cooler effectiveness. No ASHRAE checklist row for ch-06. Read: 12 sections (about 3 150 words incl. boxes); figures: inversion curve `ch06-inversion`, steam-jet system `ch06-steam-jet`, Peltier couple `ch06-peltier`, vortex tube `ch06-vortex` (ng-figure; ng-draw for inversion, Peltier, vortex); `ng-steps` desert cooler `ch06-desert-cooler` and magnetic cycle; `ng-graph` Peltier cooling vs current; 9 `ng-numerical`, 1 `ng-derive` (thermoelectric cooler), 1 `ng-compare`, 2 `ng-fill`, 1 `ng-explain`, 3 mnemonics; 2 On-site tips (oxygen displacement by N₂/CO₂; checking "eco cooling" claims). 20 dictionary links; 18 new entries (refrigeration, expendable-refrigerant, evaporative-cooling, wet-bulb-temperature, sublimation, dry-ice, cryogen, joule-thomson-effect, inversion-temperature, steam-jet-refrigeration, ejector, seebeck-effect, peltier-effect, figure-of-merit, vortex-tube, cold-fraction, magnetocaloric-effect, photovoltaic); reused ton-of-refrigeration and latent-heat. 12 cards. 28 questions (10 MCQ, 4 A–R, 4 × 2, 4 × 3, 3 × 5, 3 case), every number checked by computation. build-index 0 warnings; content-check 0 FAIL 0 WARN; every figure and pin looked at on a 360 px screenshot.

- **ch-36 Designing for the Gulf (12 Dec 2026):** all six files. Hot vs humid design days (illustrative psychrometrics, FAHU load and condensate), ASHRAE 62.1 ventilation rate procedure, the five rule layers (ASHRAE 90.1/62.1, Al Sa'fat, Dubai Building Code 2021, Estidama, UAE.S 5010, RSB), kW/TR and COP; sourced case studies: Burj Khalifa (Gulf News 2009, Alfa Laval), Empower (Dubai Media Office Jan 2026), Tabreed (Zawya Feb 2026), Expo 2020 (Emicool), Qatar 2022 (FIFA). Figures: two design days, pressure zones; 25 problems (11 checks, 8 reason, 6 deep), 11 cards, 13 new glossary terms. content-check 0 FAIL 0 WARN.
- **ch-37 Chillers for 50 °C (12 Dec 2026):** all six files. AHRI 550/590 conditions, IPLV, lift and Carnot, air- vs water-cooled, tower make-up and TSE (Empower recycled water 9.22 % in 2025, Technical Review Middle East), scroll/screw/centrifugal and surge map, magnetic-bearing chillers, refrigerants and safety classes, selection steps, summer faults. 22 problems (6 checks, 8 reason, 8 deep), 11 cards, 13 new glossary terms. content-check 0 FAIL 0 WARN.

## Corrections
- ch-02: `dew-point` entry has one hvac-mastery sense covering both blends and moist air; ch-18 may split it into two senses (refrigerant blend vs psychrometrics) if the pop-up reads too long.
- ch-02 Read layer is at 3 499 words (cap 3 500): add nothing more there; extra practice goes into questions.json.
- ch-03: Sapali S3.6.3 (modified reversed Carnot cycle with air, the extra areas from constant-pressure heat exchange) is only mentioned in ch-03; teach it fully in ch-07 with the Bell–Coleman cycle. Sapali's line that the Carnot heating COP lies "between 1 and 2" is a slip: ch-03 teaches 1 to infinity.
- ch-04: boiling and condensing heat-transfer coefficients and two-phase pressure drop (ASHRAE checklist ch-14–15) are only given as typical h ranges here; teach them in ch-14 and ch-15. Simultaneous heat and mass transfer is only pointed to (Lewis relation); ch-27 teaches it. Sapali S12.4–12.8 (evaporator and condenser types) stay in ch-14/15.
- ch-05: Sapali S15.1–15.3 (air distribution layout, duct classification, duct materials) and S15.11–15.13 (equal friction, static regain and velocity reduction design methods, duct arrangements, air distribution) stay in ch-29 and ch-30. Sapali's Example-15.3-style formula uses a Fanning-type factor with hydraulic mean depth; ch-05 teaches Darcy f and flags $f_D = 4f_F$. Water hammer and pipe expansion go to ch-32.
- ch-06: the 19:40 UTC run on 9 Dec was cut off before it started; this chapter was written by the restarted run. Sapali's snow-making nozzle (S2.3.2) is only named; the reversed Carnot cycle with air (S2.3.10) gets its COP here and its full p–v/T–s treatment in ch-07; `wet-bulb-temperature` has one hvac sense: ch-18 may add a psychrometric sense.

## What's next
0. **Unit H first (admin, 12 Dec 2026): ch-38 Chilled-water plants**, then ch-39 … ch-47 in order (table under *GCC practice track*). The Sapali spine resumes with ch-07 when Unit H is done.
1. **ch-07 Air refrigeration and aircraft cooling** (Sapali S3 in full, including S3.6.3 modified reversed Carnot with air; Arora 11): Bell–Coleman (reversed Brayton) cycle on p–v and T–s, COP in terms of pressure ratio, effect of compressor and expander efficiencies, open vs closed (dense-air) systems, aircraft cooling systems (simple, bootstrap, regenerative, reduced ambient), ram air and DART. Needs: Bell–Coleman p–v and T–s figure (`ng-figure` + `ng-draw`), simple and bootstrap aircraft-system schematics, `ng-steps` for the bootstrap system, `ng-graph` COP vs pressure ratio, `ng-derive` for Bell–Coleman COP, `ng-numerical` for cycle COP and air mass flow per TR.
2. Then Unit B onward in roadmap order, one chapter per scheduled run. ch-07 teaches Sapali S3.6.3 in full; ch-08 reuses `ch02-ph-chart` and builds on `ch03-carnot-to-vcr`; ch-14/15 reuse `ch04-hx-profiles`, `ch04-tube-heat-path` and `ch04-fin-coil`; ch-28/29 reuse `ch05-pitot`, `ch05-pressure-line` and the `ch05-system-curve` idea with `svg: ref`.
- Bank target for numbered papers: 16 MCQ + 4 A–R + 5 × 2 + 6 × 3 + 4 × 5 + 3 case per paper.
- ch-36 has 6 deep problems (depth-first asks for 8): add two at the end of questions.json in the next Unit H run.
- Glossary (12 Dec 2026): HVAC terms moved from data/dictionary to data/glossary/hvac; new HVAC chapters link only the glossary.

- **Depth first (12 Dec 2026, admin decision):** the app no longer shows Formula sheet, Exam eve, Exam mode or marks for this book (CLAUDE.md §1e). `roadmap.json` added (7 stages from energy balances to a whole zone designed end to end, each with a checkpoint problem). Every existing written answer reframed: "How much to write · N minutes" removed, "Your answer must contain" → "A complete answer shows", "Marks are lost for" → "Where people slip". One deep first-principles problem added at the end of each chapter (hv-1-q29 … hv-6-q29: coil load and chilled-water flow; refrigerating effect and compressor volume; second-law split of an AC's lost work; insulation against sweating; duct pressure and fan power; the wet-bulb limit of a desert cooler), every number checked in Python. **Next:** bring each chapter's ladder to at least 8 deep problems (rework la5/case, add new ones at the end).
