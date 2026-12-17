# HVAC · Air-Cooled Chillers: Component by Component — status

_The sixth HVAC book (admin request, 16 Dec 2026; started 17 Dec 2026 on the admin's "yes" once the AHU rebuild was done): an air-cooled chiller taken apart component by component, down to materials and options, for a working engineer in the Middle East. Route `#/hvac/chiller-book`, folder `content/class-hvac/general/chiller-book/`. Admin only like the rest of HVAC; depth-first (CLAUDE.md §1e)._

Plan doc (three product books): https://claude.ai/artifact/9YbqYpzKGU6bFDqEgQpVam. **Water-flow order** (admin decision, 16 Dec 2026): warm water in → evaporator → compressor → condenser coil and fans → expansion → refrigerant → water out; then power, control, the Gulf, and selection to site.

## Rules
Everything in `status/class-hvac/ahu-book.md` rules 1–10 applies here unchanged (seven parts per component, project file, four interview questions per chapter, the **beginner shape**: three big ideas, puzzle first with `chNN-guess`, short sentences, Evidence notes, site walk, project file last with "The puzzle, solved", big-idea cards first, fact-check). Question ids `hv-chl-NN-qMM`. Glossary senses use `"subject": "chiller-book"`.
- Refrigerant numbers come from CoolProp (R-134a unless the chapter says otherwise), computed and stated in the Evidence note. Model estimates are labelled *our model*; only a maker's selection counts on a real job.
- Market claims: one public maker page per claim, linked in Evidence; never "the market standard is…" from one source.

## The project (keep these numbers in every chapter)
Imagined, not a real job: the same 300-bed coastal hospital as the AHU book (about 800 m from the sea, site C5). On the roof: **four air-cooled screw chillers CH-01 to CH-04, three duty + one standby**, each **1200 kW at 46 °C ambient, chilled water 13 → 6 °C (about 41 L/s), R-134a, two circuits**; tender asks for operation to 52 °C and coastal coil protection. Plant duty 3600 kW. Our cycle model (Ch 0): evaporating about 4 °C (3.4 bar abs), condensing about 60 °C on the design day (16.8 bar abs), compressor COP about 2.6, heat rejected about 1660 kW, condenser air about 150 m³/s at a 10 K rise; fans about 40 kW, unit EER about 2.4. Model ratios (Ch 1): 46 °C air and 6 °C leaving water give about 0.85 of nominal capacity at 1.19 of nominal power; about 1.1 % less capacity per kelvin of hotter air.

Puzzles so far (each chapter's first-summer failure, never repeated): Ch 0 a stopped chiller's 11 bar on a 46 °C day read as overcharge, refrigerant removed, circuit 1 trips on low pressure; Ch 1 CH-04, a late stock substitute accepted on a nominal "1200 kW" brochure page, gives about 1020 kW on duty on the design day.

## Chapters
| Ch | Title | Status |
|---|---|---|
| 0 | Before the chiller: water, boiling, the cycle and the air | **done 17 Dec 2026 (beginner shape)** |
| 1 | The family: scroll, screw and oil-free, and how to read a chiller | **done 17 Dec 2026 (beginner shape)** |
| 2 | Water in: connections, strainers, flow switches and flow limits | next |
| 3 | Evaporators: brazed plate, DX shell-and-tube, flooded and falling film | |
| 4 | Compressors: scroll, screw, slide valves, drives and oil | |
| 5 | Condenser coils: fin-and-tube vs microchannel, and coatings | |
| 6 | Condenser fans: AC vs EC, head pressure and sound | |
| 7 | Expansion valves and economisers | |
| 8 | Refrigerants: R-134a to R-1234ze, safety and the phase-down | |
| 9 | Water out: leaving-water control, pumps and buffer tanks | |
| 10 | Electrical: starters, drives, inrush and the panel in the sun | |
| 11 | Controls and BMS: staging, BACnet and alarms | |
| 12 | Engineering for 46 to 55 °C (check the UAE.S 5010-5 edition first) | |
| 13 | Selection, submittals and the factory performance test | |
| 14 | Installation, start-up and maintenance | |
| 15 | An air-cooled chiller site casebook | |

## Sources used so far
- AHRI Standard 551/591 (SI) 2023, Table 4: 12/7 °C, 35 °C air, fouling 0.018 m²·K/kW.
- Carrier 30XA (UAE page): 267–1682 kW, R-134a, flooded evaporator, MCHX coils (uncoated standard, e-coat option), to 55 °C. Carrier 30RBS (AU): 40–156 kW scroll. LG air-cooled oil-free: 480–600 RT, R-513A, to 57 °C. Trane air-cooled magnetic bearing: 300–850 tons. Daikin Applied Middle East blog: inverter single-screw for 46–55 °C, high-ambient kit, coil protection options, near-zero inrush for DEWA.

## Next
Ch 2–3 (water in; evaporators) in one PR, then two chapters a PR. Fact-check every number; puzzles must not repeat (candidates: Ch 2 strainer left with its start-up mesh / flow switch paddle cut for the wrong pipe; Ch 3 evaporator fouled by construction debris, or freeze on low flow).
