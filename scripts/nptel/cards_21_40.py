import json, sys
C = {}
def F(id, title, tex, legend, back, stars=2):
    return {"id": id, "kind": "formula", "title": title, "tex": tex, "legend": legend, "back": back, "stars": stars}
def X(id, big, small, title, back, kind="compare", stars=2):
    fs = min(36, int(250 / (0.56 * max(1, len(big)))))
    svg = ('<svg viewBox="0 0 300 160" role="img" aria-label="%s" fill="none" stroke="currentColor" stroke-width="1.5">'
           '<rect x="14" y="14" width="272" height="132" rx="14" class="u"/>'
           '<g fill="currentColor" stroke="none"><text x="150" y="84" font-size="' + str(fs) + '" font-weight="700" text-anchor="middle">%s</text>'
           '<text x="150" y="116" font-size="14" text-anchor="middle">%s</text></g></svg>') % (title, big, small)
    return {"id": id, "kind": kind, "title": title, "svg": svg, "back": back, "stars": stars}
# Decks for Lessons 21–40 (facts and formulas from each lesson; 8 cards each)
C[21] = [
 X("turbo", "Roto-dynamic", "angular momentum → pressure", "Centrifugal compressor", "A high-speed impeller gives the vapour angular momentum, which the diffuser and volute turn into static pressure.", stars=3),
 X("tip-speed", "Tip speed", "sets the pressure rise", "What fixes the pressure rise", "For a given refrigerant the pressure rise depends only on the impeller tip speed, i.e. on speed and diameter.", stars=3),
 F("work-impeller", "Work of an ideal impeller", r"W=\dot m\,u_2^{2}", ["u₂ = tip speed", "ṁ = mass flow rate"], "With radial blades and no inlet whirl, the specific work equals the square of the tip speed.", 3),
 X("large-volume", "Large volume flow", "low-pressure refrigerants", "Where centrifugals fit", "Best for large capacities with high-volume, low-pressure refrigerants such as R 11 and R 123.", stars=2),
 X("surging", "Surging", "flow reverses, pressure oscillates", "Surging", "At low flow the compressor cannot hold the pressure ratio; flow oscillates, causing noise and bearing damage.", stars=3),
 X("capacity-control", "Inlet guide vanes", "or speed control", "Capacity control", "Pre-rotation vanes at the inlet, variable speed, or a hot-gas bypass reduce capacity.", stars=2),
 X("speed-sensitive", "Very speed-sensitive", "compared with reciprocating", "Effect of speed", "Capacity and pressure ratio of a centrifugal compressor change much faster with speed than a reciprocating one's."),
 X("no-valves", "No valves", "steady flow, little vibration", "Steady-flow machine", "Continuous flow, no suction or discharge valves, so less vibration and noise than reciprocating compressors."),
]
C[22] = [
 X("condenser-role", "Desuperheat · condense · subcool", "three zones", "What a condenser does", "Superheated vapour is first desuperheated, then condensed, sometimes subcooled, by rejecting heat to air or water.", stars=3),
 X("condenser-types", "Air · water · evaporative", "by the cooling medium", "Types of condensers", "Condensers are classed as air cooled, water cooled or evaporative.", stars=3),
 X("water-cooled", "Shell-and-tube · shell-and-coil · double pipe", "water-cooled forms", "Water-cooled condensers", "Water in tubes, refrigerant condensing outside them, is the common large-plant layout.", stars=2),
 X("evap-condenser", "Spray + air", "evaporative condenser", "Evaporative condenser", "Water sprayed over the coil evaporates into the air stream, so condensing approaches the wet-bulb temperature.", stars=3),
 F("hrr", "Heat rejection ratio", r"HRR=\dfrac{Q_c}{Q_e}=1+\dfrac{W}{Q_e}", ["Q_c = condenser load", "Q_e = refrigeration capacity"], "The condenser rejects the cooling load plus the compressor work.", 3),
 F("fin-efficiency", "Fin efficiency", r"\eta_f=\dfrac{Q_{\text{fin}}}{Q_{\text{fin at base temp}}}", ["Q = heat transferred"], "Real fin heat over the heat if the whole fin were at the base temperature.", 2),
 X("non-condensables", "Air in the condenser", "raises the pressure", "Non-condensable gases", "Air collects at the condenser, raises its pressure and blankets the tubes; purge it out.", stars=3),
 X("optimum-pressure", "Lowest running cost", "compressor vs water cost", "Optimum condenser pressure", "Higher pressure saves water or fan cost but costs compressor power; the optimum minimises the total.", stars=2),
]
C[23] = [
 X("evap-types", "Natural · forced", "convection; flooded · dry", "Types of evaporators", "Evaporators are classed by circulation of air or liquid and by whether they are flooded or dry (DX).", stars=3),
 X("flooded", "Flooded", "liquid fills the evaporator", "Flooded evaporator", "Surfaces stay wetted with liquid refrigerant, giving high heat transfer; needs a float or accumulator.", stars=3),
 X("dx", "Direct expansion", "fed by an expansion valve", "Dry (DX) evaporator", "Refrigerant evaporates fully inside the tubes and leaves slightly superheated.", stars=3),
 X("shell-tube-chiller", "Shell-and-tube chiller", "water or brine chilled", "Shell-and-tube liquid chiller", "Flooded types have refrigerant in the shell; DX types have refrigerant in the tubes and water in the shell.", stars=2),
 X("baudelot", "Liquid falls as a film", "over the evaporator tubes", "Baudelot evaporator", "Liquid cooled near its freezing point, as in milk or water chilling, flows as a thin film over the tubes."),
 X("plate-evap", "Plate evaporators", "plate freezers, ice cream", "Plate surface evaporators", "Tubes bonded to or pressed into plates; products are frozen by contact."),
 X("rohsenow", "Rohsenow", "nucleate pool boiling", "Rohsenow's correlation", "Gives boiling heat transfer on clean surfaces from liquid properties and a surface–fluid constant C_sf.", stars=2),
 X("frost", "Frost on the coil", "reduces heat transfer", "Frosting", "Below 0 °C coil surfaces collect frost, which insulates and blocks air flow; defrost is needed."),
]
C[24] = [
 X("expansion-role", "Drop pressure · meter flow", "two jobs", "What an expansion device does", "It reduces the pressure from condenser to evaporator and regulates the refrigerant flow to match the load.", stars=3),
 X("capillary", "Capillary tube", "fixed restriction", "Capillary tube", "A long narrow tube; cheap and simple, used in small hermetic systems with a critical charge.", stars=3),
 X("cap-load", "Cannot adjust", "to load changes", "Capillary tube limitation", "Flow is fixed by length and bore, so efficiency falls away from the design point.", stars=2),
 X("aev", "Constant evaporator pressure", "automatic expansion valve", "Automatic expansion valve", "Holds evaporator pressure constant; suited to steady loads like water coolers.", stars=2),
 X("tev", "Constant superheat", "thermostatic expansion valve", "Thermostatic expansion valve", "A bulb at the evaporator exit senses superheat and opens the valve as load rises.", stars=3),
 X("equalizer", "External equalizer", "for large pressure drop", "TEV with external equalizer", "Senses evaporator-exit pressure so a large evaporator pressure drop does not starve the coil.", stars=2),
 X("float-valves", "Float valves", "high side · low side", "Float type expansion valves", "Keep a liquid level constant; used with flooded evaporators."),
 X("eev", "Electronic valve", "sensor + controller", "Electronic expansion valve", "A controller drives the valve from temperature or pressure sensors for close superheat control."),
]
C[25] = [
 X("balance-point", "Balance point", "components agree", "Balance point", "The system settles where compressor, condenser, evaporator and expansion device all pass the same flow.", stars=3),
 X("compressor-char", "Capacity rises", "with evaporator temperature", "Compressor characteristic", "Reciprocating compressor capacity rises with evaporator temperature and falls with condenser temperature.", stars=3),
 X("condensing-unit", "Condensing unit", "compressor + condenser", "Condensing unit", "Compressor and condenser sold together; its capacity curve meets the evaporator curve at the balance point.", stars=2),
 X("evap-char", "Capacity ∝ ΔT", "evaporator characteristic", "Evaporator characteristic", "Evaporator capacity is roughly proportional to the difference between fluid and evaporating temperatures.", stars=2),
 X("sensitivity", "Sensitivity analysis", "% change in capacity", "Sensitivity analysis", "Shows which component's change most affects capacity, guiding where to spend on the system."),
 X("water-temp", "Warmer condenser water", "lower capacity", "Condenser water temperature", "Higher inlet water temperature raises condensing temperature and lowers the cooling capacity.", stars=2),
 X("brine-flow", "More brine flow", "more capacity, smaller gain", "Brine flow rate", "Raising brine flow increases capacity, but the gain falls off at higher flow."),
 X("valve-effect", "Starved or flooded", "expansion valve effect", "Effect of the expansion valve", "Too little flow starves the evaporator; too much floods it and risks liquid reaching the compressor."),
]
C[26] = [
 X("primary-secondary", "Primary · secondary", "refrigerants", "Primary and secondary refrigerants", "Primary refrigerants undergo the cycle; secondary ones (brines, glycols) carry cooling without phase change.", stars=3),
 X("selection", "Thermodynamic · safety · environment · cost", "selection criteria", "Choosing a refrigerant", "Properties, safety, environmental impact (ODP, GWP) and economics decide the choice.", stars=3),
 X("designation", "R + number", "designation", "Refrigerant numbering", "Synthetic: R XYZ from the formula. Inorganic: 7 + molecular weight (R 717 ammonia).", stars=3),
 X("r717", "R 717", "ammonia", "Ammonia", "R 717: highly efficient and cheap, but toxic, flammable and incompatible with copper.", stars=3),
 X("r744", "R 744", "carbon dioxide", "Carbon dioxide", "R 744: eco-friendly but with a very low critical temperature (31.1 °C), so cycles run transcritical.", stars=2),
 X("cfc-phaseout", "CFCs out", "ozone depletion", "Why CFCs went", "R 11 and R 12 have ODP 1.0 and very high GWP; they were phased out.", stars=3),
 X("mixtures", "Azeotropic · zeotropic", "mixtures", "Refrigerant mixtures", "Azeotropes boil at one temperature; zeotropes glide in temperature as they boil."),
 X("natural", "NH₃ · CO₂ · HCs · H₂O", "natural refrigerants", "Natural refrigerants", "A revival of once-discarded fluids, now in better systems."),
]
C[27] = [
 X("moist-air", "Dry air + water vapour", "moist air", "Moist air", "Treated as an ideal-gas mixture of dry air and water vapour.", stars=3),
 F("humidity-ratio", "Humidity ratio", r"W=0.622\,\dfrac{p_v}{p_t-p_v}", ["p_v = vapour pressure", "p_t = total pressure"], "Mass of water vapour per kg of dry air.", 3),
 F("rh", "Relative humidity", r"\phi=\dfrac{p_v}{p_{v,sat}}", ["p_v,sat = saturation pressure at DBT"], "How close the air is to saturation at its own dry-bulb temperature.", 3),
 F("enthalpy-moist", "Enthalpy of moist air", r"h=1.005\,t+W\,(2501+1.88\,t)", ["t = DBT in °C", "h = kJ per kg dry air"], "Sensible heat of dry air plus the enthalpy of the vapour.", 3),
 X("dew-point", "Dew point", "saturation at p_v", "Dew point temperature", "The temperature at which water vapour starts to condense when air is cooled at constant pressure.", stars=3),
 X("adiabatic-sat", "Adiabatic saturation", "≈ wet-bulb for air–water", "Thermodynamic wet bulb", "Air leaves an adiabatic saturator saturated at a temperature close to the wet-bulb temperature.", stars=2),
 X("psychrometer", "Sling · aspirated", "psychrometers", "Psychrometer", "Dry-bulb and wet-bulb thermometers, with air moved past the wick, give DBT and WBT.", stars=2),
 X("chart", "Psychrometric chart", "DBT on x, W on y", "Psychrometric chart", "Bounded by the saturation line on the left; drawn for 101.325 kPa at sea level."),
]
C[28] = [
 X("sensible", "Sensible heating · cooling", "W constant", "Sensible processes", "Only the dry-bulb temperature changes; the humidity ratio stays constant.", stars=3),
 X("cool-dehum", "Cool and dehumidify", "below the dew point", "Cooling and dehumidification", "Air passed over a coil below its dew point loses both heat and moisture.", stars=3),
 F("bpf", "By-pass factor", r"X=\dfrac{t_{\text{out}}-t_{\text{ADP}}}{t_{\text{in}}-t_{\text{ADP}}}", ["ADP = apparatus dew point"], "Fraction of air that behaves as if it by-passed the coil.", 3),
 F("shf", "Sensible heat factor", r"SHF=\dfrac{Q_s}{Q_s+Q_l}", ["Q_s = sensible heat", "Q_l = latent heat"], "Slope of the process line on the chart.", 3),
 X("mixing", "Mixing of streams", "on a straight line", "Adiabatic mixing", "The mixed state lies on the line joining the two states, divided by the mass ratio.", stars=3),
 X("evap-cooling", "Constant WBT", "evaporative cooling", "Evaporative cooling", "Air cooled by evaporating water follows a line of nearly constant wet-bulb temperature.", stars=2),
 X("air-washer", "Air washer", "spray chamber", "Air washer", "Air passes through water sprays; spray temperature decides whether it is cooled, heated, humidified or dried."),
 X("enthalpy-potential", "Enthalpy potential", "drives heat and mass", "Enthalpy potential", "Simultaneous heat and mass transfer is driven by the difference in enthalpy of saturated and bulk air."),
]
C[29] = [
 X("comfort-def", "Comfort", "mind satisfied with surroundings", "Thermal comfort", "The condition of mind that expresses satisfaction with the thermal environment.", stars=3),
 X("heat-balance", "Generation = loss", "human heat balance", "Heat balance of a human body", "Metabolic heat minus work equals heat lost by convection, radiation, evaporation and breathing.", stars=3),
 X("met", "1 met", "≈ 58 W/m², sedentary", "Metabolic rate unit", "One met is the metabolic rate per unit body area of a sedentary person, about 58 W/m².", stars=2),
 X("clo", "Clothing", "insulation in clo", "Clothing insulation", "Clothing resistance is measured in clo; it shifts the comfortable temperature.", stars=2),
 X("factors", "DBT · humidity · air speed · MRT", "plus activity and clothing", "Factors affecting comfort", "Air temperature, humidity, air velocity, surface temperatures, activity and clothing.", stars=3),
 X("et", "Effective temperature", "DBT + humidity in one", "Effective temperature", "Combines dry-bulb temperature and humidity into one index.", stars=2),
 X("pmv-ppd", "PMV · PPD", "vote and dissatisfied", "PMV and PPD", "Predicted Mean Vote on a −3 to +3 scale; PPD is the percentage expected to be dissatisfied.", stars=2),
 X("outside-design", "Outside design conditions", "not the extreme", "Outside design conditions", "Chosen so the system meets the load for all but a small fraction of hours; extremes oversize the plant."),
]
C[30] = [
 X("rshf", "RSHF line", "through the room state", "Room sensible heat factor", "Supply states that can meet the room loads lie on the RSHF line through the room state.", stars=3),
 X("ohs", "Outdoor air", "for ventilation adds load", "Ventilation air", "Mixing outdoor air with return air raises the coil load beyond the room load.", stars=3),
 X("cshf", "CSHF", "coil sensible heat factor", "Coil sensible heat factor", "Ratio of sensible to total load on the cooling coil, including the outdoor air.", stars=2),
 X("adp", "ADP", "apparatus dew point", "Apparatus dew point", "Effective coil surface temperature; with zero by-pass, air leaves the coil at the ADP.", stars=3),
 X("bypass-real", "Non-zero by-pass", "real coils", "Effect of by-pass factor", "With a by-pass factor the coil exit lies between the coil inlet state and the ADP.", stars=2),
 F("supply-flow", "Supply air flow from sensible load", r"\dot m_s=\dfrac{Q_{s,r}}{c_{pm}(t_i-t_s)}", ["t_i = room DBT", "t_s = supply DBT"], "The supply temperature sets how much air is needed.", 3),
 X("reheat", "Reheat", "when RSHF is low", "Reheat", "If the RSHF line does not meet the saturation curve, air is over-cooled and reheated."),
 X("supply-guideline", "Supply temperature", "set by draft and dew point", "Choosing the supply state", "Too cold supply causes drafts; the coil ADP must still remove the latent load."),
]
C[31] = [
 X("evap-ac", "Evaporative air conditioning", "hot, dry climates", "Evaporative air conditioning", "Cools air by evaporating water; cheap and simple where outdoor humidity is low.", stars=3),
 X("direct", "Direct", "air touches water", "Direct evaporative cooling", "Air is cooled and humidified along a line of constant wet-bulb temperature.", stars=3),
 X("indirect", "Indirect", "no added moisture", "Indirect evaporative cooling", "Secondary air is evaporatively cooled and cools the primary air through a heat exchanger.", stars=3),
 X("two-stage", "Two stage", "indirect then direct", "Multi-stage evaporative cooling", "Indirect then direct stages reach lower temperatures than either alone.", stars=2),
 X("evap-limits", "High humidity", "limits evaporative cooling", "Where it works", "Works best when wet-bulb temperature is low; not suited to humid climates.", stars=2),
 X("winter-ac", "Heat + humidify", "winter air conditioning", "Winter air conditioning", "Air is heated and humidified; a pre-heater may avoid freezing and help humidification.", stars=3),
 X("all-year", "All-year system", "summer and winter", "All-year air conditioning", "Filter, cooling coil, heaters and humidifier in one system serve both seasons.", stars=2),
 X("humidifiers", "Wetted surface · sprays · steam", "humidification", "Ways to humidify", "Air can be humidified over wetted surfaces, through water sprays or by steam injection."),
]
C[32] = [
 X("solar-constant", "1370 W/m²", "solar constant", "Solar constant", "Solar flux outside the atmosphere on a surface normal to the sun's rays.", stars=3),
 X("direct-diffuse", "Direct · diffuse · reflected", "three parts", "Components of solar radiation", "Beam radiation from the sun, diffuse from the sky, and reflected from the ground.", stars=3),
 X("declination", "±23.5°", "declination", "Declination angle", "Angle between the sun's rays and the equatorial plane; +23.5° on 21 June, −23.5° on 21 December.", stars=2),
 X("hour-angle", "15° per hour", "hour angle", "Hour angle", "Zero at solar noon, changing 15° for each hour away from it.", stars=2),
 X("altitude-azimuth", "Altitude · azimuth", "sun's position", "Solar altitude and azimuth", "They fix the sun's position in the sky for any place and time.", stars=2),
 X("incidence", "Angle of incidence", "θ between ray and normal", "Angle of incidence", "Direct radiation on a surface is I_DN cos θ.", stars=3),
 X("solar-time", "Solar time", "from local time", "Solar time", "Corrected from local standard time using longitude and the equation of time."),
 X("clouds", "Clouds", "cut direct radiation", "Effect of clouds", "Clouds reduce direct radiation and change the share of diffuse radiation."),
]
C[33] = [
 X("fenestration", "Fenestration", "glass in walls and roofs", "Fenestration", "Windows and skylights let in solar radiation, often the largest part of the cooling load.", stars=3),
 X("shgf", "SHGF", "solar heat gain factor", "Solar heat gain factor", "Solar heat flux through a reference single clear glass.", stars=3),
 X("sc", "SC", "shading coefficient", "Shading coefficient", "Heat gain of a given glass and shading over that of the reference glass.", stars=3),
 X("overhang", "External shading", "cuts sunlit area", "External shading", "Overhangs and insets shade part of the window, reducing the unshaded area.", stars=2),
 X("iaq", "Ventilation for IAQ", "dilutes pollutants", "Ventilation", "Outdoor air is supplied to keep indoor air quality acceptable.", stars=3),
 X("infiltration", "Wind + stack", "drive infiltration", "Infiltration", "Outdoor air leaks in through cracks and openings, driven by wind and indoor–outdoor temperature difference.", stars=3),
 X("air-change", "Air change method", "ACH", "Estimating infiltration", "Infiltration is estimated by the air change method or the crack method.", stars=2),
 F("vent-sensible", "Sensible load of outdoor air", r"Q_s=\dot m\,c_{pm}(t_o-t_i)", ["t_o = outdoor DBT", "t_i = indoor DBT"], "Ventilation and infiltration add both sensible and latent loads.", 3),
]
C[34] = [
 F("u-value", "Overall heat transfer coefficient", r"\dfrac{1}{U}=\dfrac{1}{h_i}+\sum\dfrac{L}{k}+\dfrac{1}{h_o}", ["h_i, h_o = surface conductances"], "Resistances of the films and layers add in series.", 3),
 F("steady-q", "Steady heat transfer through a wall", r"Q=U\,A\,(t_o-t_i)", ["A = wall area"], "Valid when temperatures stay constant.", 3),
 X("sol-air", "Sol-air temperature", "radiation as a temperature", "Sol-air temperature", "An outdoor temperature that gives the same heat flow as the actual air temperature plus solar radiation.", stars=3),
 X("time-lag", "Time lag", "delay of the peak", "Time lag", "Heavy walls delay the peak heat flow into the room by hours.", stars=3),
 X("decrement", "Decrement factor", "damping of the swing", "Decrement factor", "Ratio by which the wall damps the amplitude of the heat flow swing.", stars=2),
 X("cltd", "CLTD", "cooling load temperature difference", "CLTD method", "A temperature difference that, multiplied by U and A, gives the cooling load from walls and roofs.", stars=3),
 X("air-space", "Air spaces", "add resistance", "Air spaces in walls", "Their conductance depends on width, direction of heat flow and surface emissivity."),
 X("unsteady", "Unsteady", "sun and outdoor swing", "Why walls are unsteady", "Solar radiation and outdoor temperature vary through the day, so heat flow through walls is periodic."),
]
C[35] = [
 X("heat-vs-cool", "Heating vs cooling load", "worst case differs", "Heating and cooling loads", "Heating load is taken at night without sun or internal gains; cooling load includes them all.", stars=3),
 X("methods", "Rules of thumb · CLTD/CLF · TFM", "methods", "Methods of load estimation", "From quick rules of thumb to CLTD/CLF and computer methods like the transfer function method.", stars=3),
 X("external-loads", "Walls · glass · roof", "external loads", "External loads", "Heat through the fabric and solar heat through glass.", stars=3),
 X("internal-loads", "People · lights · equipment", "internal loads", "Internal loads", "Occupants give sensible and latent heat; lights and appliances give mostly sensible heat.", stars=3),
 X("clf", "CLF", "cooling load factor", "Cooling load factor", "Radiant heat becomes cooling load only after the room surfaces release it, so loads lag.", stars=2),
 X("ballast", "1.25", "ballast factor, fluorescent", "Lighting load", "Lighting load = wattage × usage factor × ballast factor × CLF; ballast factor ≈ 1.25 for fluorescent.", stars=2),
 X("coil-load", "Room load + outdoor air", "coil load", "Required cooling capacity", "The coil handles the room load plus the ventilation load, then a safety factor is added.", stars=3),
 X("tr", "TR", "tons of refrigeration", "Capacity unit", "1 TR = 3.5167 kW of cooling."),
]
C[36] = [
 X("criteria", "Building · climate · cost", "selection criteria", "Choosing a system", "Load, zoning, space, first and running cost and maintenance decide the system.", stars=3),
 X("classes", "All-air · all-water · air-water · unitary", "four classes", "Classification of AC systems", "Grouped by the fluid that carries cooling or heat to the conditioned space.", stars=3),
 X("cav", "Constant volume", "vary the temperature", "Constant volume systems", "Supply flow stays fixed; supply temperature changes with load.", stars=2),
 X("vav", "Variable air volume", "vary the flow", "VAV systems", "Supply temperature stays fixed; flow to each zone changes with its load, saving fan energy.", stars=3),
 X("dual-duct", "Dual duct", "hot and cold decks mixed", "Dual duct systems", "Each zone mixes air from a cold and a hot duct; flexible but costly.", stars=2),
 X("fcu", "Fan coil units", "all-water", "All-water systems", "Chilled or hot water pumped to fan coil units in each room.", stars=3),
 X("air-water", "Induction · fan coil + primary air", "air-water", "Air-water systems", "Primary air for ventilation plus secondary water for most of the load."),
 X("unitary", "Window · split · package", "unitary", "Unitary refrigerant systems", "Factory-built units with their own refrigeration cycle."),
]
C[37] = [
 X("transmission", "Fans + ducts", "move the air", "Transmission of air", "Air is moved from the plant to the spaces by fans through ducts.", stars=3),
 X("total-pressure", "Static + velocity", "total pressure", "Total pressure", "Total pressure is the sum of static pressure and velocity pressure.", stars=3),
 F("vp", "Velocity pressure", r"p_v=\dfrac{\rho V^{2}}{2}", ["ρ = air density", "V = mean velocity"], "Velocity pressure of the air stream.", 3),
 F("darcy", "Frictional pressure drop", r"\Delta p_f=f\,\dfrac{L}{D}\,\dfrac{\rho V^{2}}{2}", ["f = friction factor", "D = diameter"], "Darcy–Weisbach equation for straight ducts.", 3),
 X("equivalent-d", "Equivalent diameter", "for rectangular ducts", "Equivalent diameter", "A circular duct with the same friction loss and flow as the rectangular duct.", stars=2),
 X("dynamic-losses", "Fittings", "dynamic losses", "Dynamic losses", "Bends, enlargements, contractions and branches cause losses proportional to velocity pressure.", stars=3),
 X("static-regain", "Static regain", "velocity → static", "Static regain", "Static pressure rises when velocity falls at an enlargement.", stars=2),
 X("roughness", "Duct roughness", "raises friction", "Duct materials", "Rougher materials raise the friction factor."),
]
C[38] = [
 X("duct-rules", "Short · straight · smooth", "duct design rules", "General rules for duct design", "Keep ducts short and direct, avoid abrupt changes and use reasonable velocities.", stars=3),
 X("velocity-method", "Velocity method", "pick velocities", "Velocity method", "Velocities are chosen for each section and sizes follow; dampers then balance flows.", stars=2),
 X("equal-friction", "Equal friction", "same loss per metre", "Equal friction method", "Simple and most widely used; all sections share one frictional loss per metre.", stars=3),
 X("static-regain-design", "Static regain method", "same static at each outlet", "Static regain method", "Sizes each section so the static regain covers the next section's loss; balanced system.", stars=3),
 X("index-run", "Index run", "highest loss path", "Index run", "The path with the largest pressure loss sets the fan pressure.", stars=3),
 X("fan-laws", "Fan laws", "Q ∝ N, Δp ∝ N², P ∝ N³", "Fan laws", "Flow, pressure and power change with speed as N, N² and N³.", stars=3),
 X("operating-point", "Fan curve ∩ system curve", "operating point", "Fan–duct interaction", "The fan runs where its curve meets the duct system curve.", stars=2),
 X("balancing", "Balancing", "dampers set flows", "System balancing", "Dampers adjust each branch so every outlet gets its design flow."),
]
C[39] = [
 X("air-distribution", "Air distribution", "comfort in the occupied zone", "Purpose of air distribution", "Spread conditioned air so that temperature and velocity are uniform in the occupied zone.", stars=3),
 X("throw-drop", "Throw · drop", "jet terms", "Throw and drop", "Throw is how far the jet travels to a terminal velocity; drop is how far it falls.", stars=3),
 X("jet-decay", "Velocity ∝ 1/x", "circular jet", "Free circular jet", "Centreline velocity falls inversely with distance from the outlet.", stars=2),
 X("coanda", "Coanda effect", "jet clings to surfaces", "Coanda (surface) effect", "A jet near a ceiling or wall attaches to it and throws further.", stars=2),
 X("outlets", "Grilles · registers · diffusers", "supply outlets", "Air distribution devices", "Grilles, registers, ceiling and slot diffusers shape the supply jet.", stars=3),
 X("adpi", "ADPI", "air diffusion performance index", "ADPI", "Percentage of occupied-zone points meeting the effective draft temperature criterion.", stars=3),
 X("displacement", "Displacement flow", "low velocity, from below", "Displacement ventilation", "Cool air enters near the floor at low velocity and rises with the heat."),
 X("spot", "Spot cooling", "local jets", "Spot cooling and heating", "Air is directed at a person or workstation instead of the whole space."),
]
C[40] = [
 X("ventilation-cooling", "Ventilation for cooling", "air movement, not refrigeration", "Ventilation for cooling", "Air movement and outdoor air can give comfort without refrigeration in suitable climates.", stars=3),
 X("natural-mech", "Natural · mechanical", "two ways", "Natural vs mechanical ventilation", "Natural ventilation uses wind and buoyancy; mechanical uses fans.", stars=3),
 X("wind", "Wind effect", "pressure on facades", "Wind-driven ventilation", "Wind creates positive pressure on the windward side and suction on the leeward side.", stars=3),
 X("stack", "Stack effect", "warm air rises", "Stack effect", "Indoor–outdoor temperature difference drives air in low and out high.", stars=3),
 X("combined", "Wind + stack", "combined effect", "Combined effect", "Wind and stack effects act together; their flows do not simply add."),
 X("openings", "Inlets low, outlets high", "guideline", "Guidelines for natural ventilation", "Place openings to use prevailing winds and buoyancy, with cross ventilation.", stars=2),
 X("fans", "Ceiling and pedestal fans", "raise air speed", "Electric fans", "Fans raise air speed at the body, extending the comfortable temperature range.", stars=2),
 X("interior", "Interior air movement", "set by openings", "Interior air movement", "Size and position of openings decide the air speed and path inside."),
]
base = 'content/class-hvac/general/rac-iitkgp'
for n, cs in C.items():
    ids = [c['id'] for c in cs]; assert len(ids) == len(set(ids)), n
    json.dump(cs, open(f'{base}/ch-{n:02d}/cards.json', 'w'), indent=2, ensure_ascii=False)
print({k: len(v) for k, v in C.items()})
