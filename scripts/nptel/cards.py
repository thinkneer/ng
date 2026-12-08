import json, sys
def ev(id, year, name, back, stars=2):
    svg = ('<svg viewBox="0 0 300 160" role="img" aria-label="%s, %s" fill="none" stroke="currentColor" stroke-width="1.5">'
           '<path d="M24,118 H276" class="u"/><circle cx="60" cy="118" r="5" fill="#E0B400" stroke="none"/>'
           '<g fill="currentColor" stroke="none"><text x="24" y="70" font-size="40" font-weight="700">%s</text>'
           '<text x="24" y="100" font-size="15">%s</text></g></svg>') % (year, name, year, name)
    return {"id": id, "kind": "event", "title": f"{year} · {name}", "svg": svg, "back": back, "stars": stars, "tags": ["history"]}
def fact(id, big, small, title, back, kind="compare", stars=2):
    fs = min(36, int(250 / (0.56 * max(1, len(big)))))
    svg = ('<svg viewBox="0 0 300 160" role="img" aria-label="%s" fill="none" stroke="currentColor" stroke-width="1.5">'
           '<rect x="14" y="14" width="272" height="132" rx="14" class="u"/>'
           '<g fill="currentColor" stroke="none"><text x="150" y="84" font-size="' + str(fs) + '" font-weight="700" text-anchor="middle">%s</text>'
           '<text x="150" y="116" font-size="14" text-anchor="middle">%s</text></g></svg>') % (title, big, small)
    return {"id": id, "kind": kind, "title": title, "svg": svg, "back": back, "stars": stars}
VCRS = ('<svg viewBox="0 0 300 170" role="img" aria-label="Vapour compression loop" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">'
        '<rect x="100" y="14" width="100" height="26" rx="4"/><rect x="100" y="130" width="100" height="26" rx="4"/><circle cx="250" cy="85" r="18"/>'
        '<path d="M36,75 L50,85 L36,95 Z M64,75 L50,85 L64,95 Z"/><path d="M200,143 H250 V103 M250,67 V27 H200 M100,27 H50 V75 M50,95 V143 H100" class="u"/>'
        '<g fill="currentColor" stroke="none"><text x="150" y="31" text-anchor="middle">condenser</text><text x="150" y="147" text-anchor="middle">evaporator</text>'
        '<text x="250" y="89" text-anchor="middle" font-size="9">comp</text><text x="8" y="70" font-size="10">valve</text></g></svg>')
C = {}
C['ch-01'] = [
 ev("cullen-1755", "1755", "William Cullen", "First refrigerating machine: ether evaporating under a vacuum pump froze water.", 3),
 ev("perkins-1834", "1834", "Jacob Perkins", "Patented a closed vapour compression cycle using ether; John Hague built the machine."),
 ev("harrison-1856", "1856", "James Harrison", "Patented the first practical vapour compression system, using ether, alcohol or ammonia."),
 ev("carre-1860", "1860", "Ferdinand Carré", "Invented the aqua-ammonia absorption system: water absorbs ammonia vapour, a pump and generator replace the compressor.", 3),
 ev("carrier-1904", "1904", "Willis Carrier", "Designed a central air conditioning plant with an air washer; studied humidity control from 1902.", 3),
 ev("leblanc-1907", "1907–08", "Maurice Leblanc", "Developed the steam jet refrigeration system: high-velocity motive steam entrains water vapour from a flash chamber."),
 ev("platen-munters-1922", "1922", "Platen and Munters", "Invented the triple-fluid absorption system with no pump: hydrogen lowers the partial pressure of ammonia in the evaporator."),
 ev("ranque-1931", "1931", "Georges Ranque", "Discovered the vortex effect: compressed air spun in a tube splits into a hot stream and a cold stream (Ranque–Hilsch tube)."),
 {"id": "vcrs-components", "kind": "process", "title": "Basic vapour compression system", "svg": VCRS, "back": "Evaporator takes heat in; compressor raises pressure; condenser rejects heat; expansion valve drops pressure.", "stars": 3},
 fact("natural-vs-artificial", "Natural vs artificial", "ice, evaporation, salt  ·  machines", "Natural or artificial refrigeration?", "Natural methods are uncertain and depend on local conditions; artificial methods are continuous, reliable and work almost anywhere."),
]
C['ch-02'] = [
 ev("tellier-1864", "1864", "Charles Tellier", "Introduced dimethyl ether (NBP −23.6 °C); chilled meat by ship in 1876."),
 ev("lowe-1866", "1866", "T.S.C. Lowe", "Introduced the CO₂ compressor; commercial in the 1880s via Windhausen and Linde."),
 ev("boyle-1872", "1872", "David Boyle", "Granted the first patent for an ammonia compressor; Carl von Linde commercialised ammonia compressors in Munich from 1876.", 3),
 ev("pictet-1874", "1874", "Raoul Pictet", "Introduced sulphur dioxide (normal boiling point −10 °C) and the SO₂ compressor, lubricated by the refrigerant itself."),
 ev("freon12-1931", "1931", "Freon-12", "First commercial refrigerant from Thomas Midgley's work on synthetic fluorocarbons; Freon-11 followed in 1932 for centrifugal systems.", 3),
 ev("rowland-molina-1974", "1974", "Rowland and Molina", "Raised the ozone layer depletion issue, ending about fifty years of CFC dominance.", 3),
 fact("after-ods", "HFCs or natural?", "two routes after ozone depletion", "Two routes after ozone depletion", "Zero-ODP synthetics (HFCs) or natural fluids (CO₂, water, hydrocarbons, ammonia).", stars=3),
 fact("compressor-speeds", "40 → 220 rpm", "mean speed, 300 kW plant, 1890–1916", "Compressors got faster", "300 kW plant: 40 rpm in 1890, 220 rpm by 1916; “high speed” meant over 150 rpm."),
 fact("open-vs-hermetic", "Open vs hermetic", "seal leakage  ·  motor sealed in", "Open or hermetic compressor?", "Open: shaft seal, leaks. Hermetic: motor and compressor sealed in one shell."),
]
C['ch-03'] = [
 fact("refrig-ac-overlap", "Refrigeration ∩ AC", "cooling and dehumidification", "Refrigeration and air conditioning", "They overlap in cooling and dehumidification; refrigeration also preserves food, AC also heats and humidifies.", stars=3),
 fact("storage-life", "0 °C vs 38 °C", "meat: 6–10 days vs under 1 day", "Storage temperature and food life", "Colder storage, longer life: meat keeps 6–10 days at 0 °C, under a day at 38 °C."),
 fact("cold-chain-loss", "30 %", "post-harvest loss in India", "Why the cold chain matters", "India's post-harvest loss from poor cold storage: up to 30 % of output.", stars=3),
 fact("dairy-milk", "73 °C → 4 °C", "pasteurise, then cool", "Milk in a dairy", "Cooled to 10–15 °C at the farm, pasteurised at 73 °C for 20 s, then cooled to 3–4 °C."),
 fact("chemical-uses", "Chemical and process", "separation · condensation · drying", "Refrigeration in process industries", "Separating and condensing gases, drying air, removing heat of reaction, recovering solvents."),
 fact("special-uses", "Special uses", "metals · medicine · rinks · concrete", "Special applications", "Cold treatment of metals, freeze-drying, ice rinks, cooling concrete, desalination, ice making."),
 fact("industrial-ac", "Industrial AC", "conditions for products and processes", "Industrial air conditioning", "Conditions that products and processes need: textiles, printing, computer rooms, power plants."),
 fact("comfort-ac", "Comfort AC", "conditions for people", "Comfort air conditioning", "Conditions for people in homes, offices and shops; energy efficiency and IAQ are key issues.", stars=3),
]
base = '/home/claude/ng/content/class-hvac/general/rac-iitkgp'
for ch, cs in C.items():
    json.dump(cs, open(f'{base}/{ch}/cards.json', 'w'), indent=2, ensure_ascii=False)
print({k: len(v) for k, v in C.items()})
