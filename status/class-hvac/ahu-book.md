# HVAC · Air Handling Units and FAHUs: Component by Component — status

_A fourth book in the HVAC class (admin request, 16 Dec 2026): the AHU taken apart component by component, down to materials and options, for a working engineer in the Middle East. Route `#/hvac/ahu-book`, folder `content/class-hvac/general/ahu-book/`. Admin only like the rest of HVAC; depth-first (CLAUDE.md §1e): Roadmap first, Problems tab, worked solutions with Approach / Check / A complete answer shows / Where people slip / Going further._

Plan doc (three product books: AHU, FCU, air-cooled chillers): https://claude.ai/artifact/9YbqYpzKGU6bFDqEgQpVam. The FCU and chiller books follow this one (admin chose AHU first, 16 Dec 2026).

## How every component is written (admin request: "down to component details")
1. What it is, with our own cut-away SVG (`ng-figure` with pins + `ng-draw`).
2. The options on the market as a compare table, with typical values.
3. The physics behind the choice, as a worked calculation with fresh numbers (`ng-numerical`).
4. How to choose by location: plant room, roof, coast, hospital, kitchen, pool.
5. The submittal check: what to ask for and what proves it.
6. Factory, delivery and site checks.
7. Site faults: symptom → cause → test → fix.

## Rules
- **Market claims are sourced.** Every "standard is …" or "option is …" links a maker's public catalogue, a standard or a regulator page, read at the time of writing. Single catalogues are examples, not a census: say so. Ranges are labelled *typical*. Makers named only beside a cited source; vendor-neutral otherwise; no catalogue text copied.
- **Codes:** UAE Fire and Life Safety Code, Dubai Municipality, Civil Defence, Al Sa'fat, Estidama, DEWA: state only what was read, with the edition; otherwise say the authority decides project by project.
- Never name the admin or his employer. No ASHRAE Handbook content (CLAUDE.md §1b).
- `[[terms]]` link the HVAC glossary (`data/glossary/hvac/`), senses with `"subject": "ahu-book"`.
- Question ids `hv-ahu-<NN>-qNN`; block ids `ch<NN>-<name>`; about 24 problems a chapter with at least 8 deep ones; labels `Field-style`.
- Numbers checked with python3 before commit.

## Chapters
| Ch | Title | State |
|---|---|---|
| 1 | The AHU family: types and how to read a unit | next |
| 2 | Frame and casing performance: EN 1886 classes | next |
| 3 | Panel insulation: PUF vs mineral wool | **done 16 Dec 2026** |
| 4 | Panel skins: GI, pre-painted GI and stainless steel | **done 16 Dec 2026** |
| 5 | Drain pans, traps and the wet section | |
| 6 | Cooling and heating coils | |
| 7 | Fans, motors and drives | |
| 8 | Filters for dust and sand | |
| 9 | Heat recovery for humid fresh air | |
| 10 | Dampers, mixing boxes, silencers, UV and humidifiers | |
| 11 | Electrical, controls and BMS points | |
| 12 | Selection and the data sheet | |
| 13 | Factory tests, delivery, installation and commissioning | |
| 14 | An AHU site casebook | |

Ch 3 and 4 were written first because the admin named panel insulation (PUF vs mineral wool) and skins (SS304, GI, coated GI) in his request.

## Sources used (read 16 Dec 2026)
- Panels and skins: Carrier 39HQM (SA), Acson CAT-AHU-2502, Daikin India air-side catalogue, Daikin D-AHU Hygienic 2024 (daikinmea.com), HNG AHU Eurovent catalogue, Shinko AHU catalogue (UAE), Rosenberg Airbox F40, Carrier 42MEL/MEH (FCU, for G90/Z275).
- Zinc: SSAB zinc coating page (Z275 ≈ 20 µm a face); American Galvanizers Association page on ISO 9223 zinc rates.
- Paint: Tata Steel Colorcoat PE 25 (RC3, 360 h, not for marine). Stainless: Wikipedia, marine grade stainless (316 composition, 316L near the sea).
- Fire: Dubai Municipality test procedure for thermal insulation under the UAE Fire and Life Safety Code (how the code applies to AHU casings not stated: authority decides).
- Daikin's UAE modular AHU PDF (daikinmea.com, Modular AHU UAE) did not open on 16 Dec 2026; try again for Ch 1–2.

## Next
Ch 1 and 2 (AHU family; frame and EN 1886 classes in full: D, L, filter bypass, T, TB, with test methods), then Ch 5 drain pans. Add a Gulf-maker catalogue for each claim where one is public.
