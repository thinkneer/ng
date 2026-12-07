# HVAC · HVAC Mastery — status and roadmap

_A class after Class 12 (admin decision, 7 Dec 2026): one combined book for mastery in HVAC, for engineering students, fresh graduates and working engineers. Not CBSE: no board paper. Self-test paper 80 marks, 3 hours (`data/patterns/class-hvac/hvac-mastery.json`). Class id `hvac`, stream `general` (no streams), route `#/hvac/hvac-mastery`._

## The four source books (in the admin's Google Drive, folder HVAC)
| Book | Role in our book | What could be read |
|---|---|---|
| S.N. Sapali, *Refrigeration and Air Conditioning*, 2nd ed. (PHI, 2014) — "Engg book" | **Spine**: the order of topics and the level of numericals | Full contents list (17 chapters) + opening chapters |
| C.P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (Tata McGraw-Hill, 2009) | Depth: components, solar, building heat transfer, coil design, controls | Full contents list (24 chapters) + opening chapters |
| Çengel & Boles, *Thermodynamics: An Engineering Approach*, 5th ed. (McGraw-Hill, 2006) | Foundations (Unit A) and psychrometrics checks | Chapter 1 only (the PDF has no contents pages); chapter list from the known 5th-edition layout |
| ASHRAE Handbook—Fundamentals, 2021, SI | A checklist of practice topics only (comfort, IAQ, climate data, fenestration, load methods, duct and pipe design, insulation, sound, energy) | Not opened (file too large); **chapter titles only, from ashrae.org's public contents list**. ASHRAE's policy forbids putting Handbook content into AI tools, so **nothing from the Handbook text, tables or figures is used here** |

**Copyright rule for this subject:** every line is our own wording and every drawing our own SVG. The books give the topic list; the explanations, examples and numbers are written fresh (standard engineering values, all numericals checked by computation).

## Roadmap: 35 chapters in 7 units (source map)
Units are A–G in the app. Sapali chapter numbers as **S**, Arora as **A**, Çengel as **Ç**, ASHRAE Fundamentals chapter titles as **AF**.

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

## How each chapter is written
- Same three layers as every ng subject (CLAUDE.md §4): Read (`notes.md`), Must know, Practice (~25 questions, warm-up → exam level → harder), formulas sheet, 8–15 cards, and the §4d checklist.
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
| 35–40 | G Controls & applications | One 3-hour self-test paper written on paper |

## Done
- **Setup (7 Dec 2026):** `hvac` class live in `data/classes.json`; app taught the new class (router, `streamless`, `className()` labels, admin code check, schemas; `sw.js` dev41); `supabase/migrations/008_hvac_class.sql` (admin must run it once so *New member* and groups accept the HVAC class); `subject.json` with all 35 chapters; self-test pattern.

- **ch-01 Units, energy and the first law (7 Dec 2026):** all six files. Read: 8 sections (units and TR, absolute vs gauge, systems, energy/work/heat, first law, ideal-gas and polytropic processes, SFEE, limits of the first law); figures: pressure levels, closed vs control volume, p–V work area; SFEE loop steps; polytropic `ng-graph`; 6 `ng-numerical`, 1 `ng-derive`, fill, compare, 2 explain, 3 mnemonics; 21 dictionary terms (kind `term`, subject `hvac-mastery`). 11 cards. 28 questions (10 MCQ, 4 A–R, 4 × 2, 4 × 3, 3 × 5, 3 case), every number checked by computation. build-index 0 warnings; content-check 0 FAIL 0 WARN.

## Corrections
- none yet

## What's next
1. **ch-02 Pure substances, property tables and the p–h chart** (phases, saturation p–T, quality and wet-vapour properties, superheat and subcooling, reading saturated and superheated tables with interpolation, T–s and p–h charts drawn by hand, where the refrigeration cycle sits on the p–h chart). Needs: T–v dome figure, p–h chart skeleton with regions (reused by ch-08), ng-numerical on quality and interpolation.
2. ch-03 The second law · ch-04 Heat transfer · ch-05 Fluid flow (finish Unit A).
3. Then Unit B onward in roadmap order, one chapter per scheduled run.
- Bank target for numbered papers: 16 MCQ + 4 A–R + 5 × 2 + 6 × 3 + 4 × 5 + 3 case per paper.
