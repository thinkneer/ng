# HVAC: the air-cooled chiller path, zero to expert

_Niyaz, 26 Dec 2026: "plan and try to make me air cooled chiller expert, middle east projects egs common questions challenges etc, from zero to hero kind of path". A first try; Niyaz decides what stays._

`#/hvac/chiller` (door on `#/hvac` and on the building's chiller). Admin only, like all of HVAC. One machine on one roof, climbed in six levels up **one thermometer**: each level is a hotter day. A level's piece of the tube fills with colour once its gate is passed on paper.

| Level | Day | The skill | State |
|---|---|---|---|
| 1 Read the machine | 25 °C | heat flow, gauges, P–h chart, superheat and subcooling, hot afternoon | **done 26 Dec 2026** |
| 2 Know every part | 35 °C (rating day) | components, materials, coast | on request |
| 3 Select it | 46 °C (Dubai design) | site capacity, part load, spacing, offers | on request |
| 4 Run it | 48.8 °C (Al Ain design) | staging, flow, buffer, head pressure, BMS | on request |
| 5 Save it | 52 °C | commissioning, logs, fault finding | on request |
| 6 Defend it | the review room | standards, factory test, life-cycle cost, phase-down, product view | on request |

What each level teaches, its Gulf trouble, its questions and its gate are written on the page itself (`path.json`, *The plan*). Build to that plan.

## Files
Same page and format as the building (`building.md`): `content/class-hvac/chiller/<id>.json` + `<id>.svg` from `scripts/art/chiller-path.py`; index `data/chiller-path.json` (build-index); done on paper in `progress.chiller`. `gateLast` in `app/maps.js` walks a level's steps before the level itself. A level needs no app code.

## Recipe for a level (request `ref` = `chiller/level-N`)
1. `level-N.json`: `in: path`, 4–6 steps as `parts`, one layer on how to walk it, and the **gate** in `solve`: five tasks with checks, four right to pass.
2. One file per step, `in: level-N`: 3–5 short layers, one of them a **real, sourced Gulf project or rule** (say honestly what is the source's fact and what is our reading), then 3 questions **asked on the job** in `solve` (a client, a consultant, a technician, an interviewer), links into the chiller book, one paper task. One plain drawing each.
3. A real project appears once. Used: Burj Khalifa's four air-cooled chillers, Dubai airport-area residence, Al Ain mosque, Riyadh hotel, DHA Part E (46 / 47.6 °C), Abu Dhabi Cooling Load Manual (822 → 873 kW). JAFZA's 15 chillers (2019): the source does not say air-cooled, so check before using.
4. A level may take several runs: finish whole steps, leave the request open with `progress`.
5. The chiller book stays the deep reading. When a level needs a book chapter that is not written, teach what the level needs and link what exists.

A note like "go straight to the hard cases" means: keep the gate, cut the easy layers. "Go deeper: <layer>" as in `building.md`.

## Numbers (keep them the same everywhere)
The hospital of `chiller-book.md`. Our CoolProp model, R-134a: evaporating 4 °C, 5 K superheat, 5 K subcooling, isentropic efficiency 0.70, condensing 14 K above the air, fans left out; capacity scaled to 1,200 kW at 46 °C.

| Air °C | Cond. °C | bar gauge | kJ/kg cooling / work | COP | kW cooling | kW power |
|---|---|---|---|---|---|---|
| 25 | 39 | 8.9 | 157.9 / 32.8 | 4.82 | 1,500 | 310 |
| 35 | 49 | 11.8 | 143.1 / 40.8 | 3.51 | 1,360 | 390 |
| 46 | 60 | 15.8 | 126.1 / 49.0 | 2.58 | 1,200 | 465 |
| 52 | 66 | 18.3 | 116.5 / 53.2 | 2.19 | 1,110 | 505 |

These keep 6 °C water throughout; the book's 1,020 kW (0.85) also counts the change from 7 to 6 °C water.
