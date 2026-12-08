import json, sys
def F(id, title, tex, legend, back, stars=2):
    return {"id": id, "kind": "formula", "title": title, "tex": tex, "legend": legend, "back": back, "stars": stars}
def X(id, big, small, title, back, kind="compare", stars=2):
    fs = min(36, int(250 / (0.56 * max(1, len(big)))))
    svg = ('<svg viewBox="0 0 300 160" role="img" aria-label="%s" fill="none" stroke="currentColor" stroke-width="1.5">'
           '<rect x="14" y="14" width="272" height="132" rx="14" class="u"/>'
           '<g fill="currentColor" stroke="none"><text x="150" y="84" font-size="' + str(fs) + '" font-weight="700" text-anchor="middle">%s</text>'
           '<text x="150" y="116" font-size="14" text-anchor="middle">%s</text></g></svg>') % (title, big, small)
    return {"id": id, "kind": kind, "title": title, "svg": svg, "back": back, "stars": stars}
C = {}
C[4] = [
 F("first-law-closed", "First law, closed system", r"Q-W=\Delta E", ["Q = heat added", "W = work done by system", "ΔE = change in energy"], "Energy is conserved: heat in minus work out equals the rise in stored energy.", 3),
 F("sfee", "Steady-flow energy equation", r"\begin{gathered}\dot Q-\dot W=\\\dot m\,\Delta\!\left(h+\tfrac{V^2}{2}+gz\right)\end{gathered}", ["h = specific enthalpy", "V = velocity", "z = height"], "First law for an open system in steady flow.", 3),
 F("cop-refrigerator", "COP of a refrigerator", r"COP_R=\dfrac{Q_L}{W}", ["Q_L = heat removed from cold space", "W = work input"], "Useful output is the heat extracted at low temperature.", 3),
 F("cop-heat-pump", "COP of a heat pump", r"COP_{HP}=\dfrac{Q_H}{W}=COP_R+1", ["Q_H = heat delivered"], "Useful output is the heat rejected at high temperature.", 3),
 F("carnot-cop", "Carnot refrigerator COP", r"COP_{Carnot}=\dfrac{T_L}{T_H-T_L}", ["T_L, T_H = absolute temperatures"], "Upper limit for any refrigerator working between two temperatures.", 3),
 X("heat-work-path", "Path functions", "heat and work", "Heat and work", "Both are energy in transit across a boundary; they depend on the path, not on the state."),
 X("state-postulate", "Two properties", "fix the state", "State postulate", "The state of a simple compressible system is fixed by two independent intensive properties."),
 X("second-law-statements", "Kelvin–Planck · Clausius", "two statements, one law", "Second law statements", "No engine turns all heat into work; heat cannot flow from cold to hot without work input.", stars=3),
]
C[5] = [
 F("tds-1", "First Tds relation", r"Tds=du+P\,dv", ["s = specific entropy", "u = internal energy"], "Relates property changes; valid for any process between equilibrium states.", 3),
 F("tds-2", "Second Tds relation", r"Tds=dh-v\,dP", ["h = enthalpy", "v = specific volume"], "At constant pressure, Tds = dh.", 3),
 F("ideal-gas", "Ideal gas equation", r"Pv=RT", ["R = gas constant", "v = specific volume"], "For an ideal gas u and h depend on temperature only.", 2),
 F("wet-enthalpy", "Enthalpy of wet vapour", r"h=h_f+x\,h_{fg}", ["x = dryness fraction", "h_fg = latent heat"], "Same form for v and s: mix liquid and vapour values by quality.", 3),
 F("polytropic", "Polytropic process", r"Pv^n=\text{constant}", ["n = polytropic index"], "n = 0 isobaric, 1 isothermal (ideal gas), γ isentropic, ∞ isochoric.", 2),
 X("property-charts", "T–s · P–h", "charts of a pure substance", "Property diagrams", "Refrigeration cycles are drawn on T–s and P–h diagrams; P–h is the working chart.", stars=3),
 X("regions", "Subcooled · wet · superheated", "three regions", "Regions of a pure substance", "Left of the saturated-liquid line subcooled; inside the dome wet; right of it superheated."),
 X("isentropic", "Δs = 0", "reversible and adiabatic", "Isentropic process", "Ideal compression in a refrigeration cycle is taken as isentropic."),
]
C[6] = [
 F("continuity", "Conservation of mass", r"\dot m=\rho AV", ["ρ = density", "A = flow area", "V = velocity"], "In steady flow the mass flow rate is the same at every section.", 3),
 F("bernoulli", "Bernoulli's equation", r"\dfrac{P}{\rho}+\dfrac{V^2}{2}+gz=\text{const}", ["P = static pressure", "z = height"], "Steady, incompressible, frictionless flow along a streamline.", 3),
 F("darcy", "Pressure loss in a pipe", r"\Delta P=f\,\dfrac{L}{D}\,\dfrac{\rho V^2}{2}", ["f = friction factor", "L, D = length, diameter"], "Darcy–Weisbach equation for frictional loss.", 3),
 F("reynolds", "Reynolds number", r"Re=\dfrac{\rho VD}{\mu}", ["μ = dynamic viscosity"], "Ratio of inertia to viscous forces; decides laminar or turbulent flow.", 3),
 F("laminar-f", "Laminar friction factor", r"f=\dfrac{64}{Re}", ["Re = Reynolds number"], "Fully developed laminar pipe flow.", 2),
 F("total-pressure", "Total pressure", r"P_t=P_s+\dfrac{\rho V^2}{2}", ["P_s = static pressure", "ρV²/2 = velocity pressure"], "Used for fans and ducts; total pressure falls along the flow.", 2),
 F("minor-loss", "Loss in a fitting", r"\Delta P=K\,\dfrac{\rho V^2}{2}", ["K = loss coefficient"], "Bends, valves and fittings add dynamic losses.", 2),
 X("fan-energy", "Fan = control volume", "work raises total pressure", "Fan in a duct", "Apply the energy equation between fan inlet and outlet to find the power."),
]
C[7] = [
 F("fourier", "Fourier's law of conduction", r"Q=-kA\dfrac{dT}{dx}", ["k = thermal conductivity", "A = area"], "Heat flows down the temperature gradient.", 3),
 F("convection", "Newton's law of cooling", r"Q=hA\,(T_s-T_\infty)", ["h = heat transfer coefficient"], "Convective heat transfer between a surface and a fluid.", 3),
 F("radiation", "Stefan–Boltzmann law", r"Q=\varepsilon\sigma A\,T^4", ["ε = emissivity", "σ = 5.67×10⁻⁸ W/m²K⁴"], "Radiation from a surface; T in kelvin.", 2),
 F("wall-resistance", "Conduction resistance of a wall", r"R=\dfrac{L}{kA}", ["L = thickness"], "Resistances in series add, like electric resistances.", 3),
 F("overall-u", "Overall heat transfer coefficient", r"\dfrac{1}{UA}=\dfrac{1}{h_iA}+\dfrac{L}{kA}+\dfrac{1}{h_oA}", ["U = overall coefficient"], "Multimode heat transfer through a wall.", 3),
 F("lmtd", "Log mean temperature difference", r"\Delta T_{lm}=\dfrac{\Delta T_1-\Delta T_2}{\ln(\Delta T_1/\Delta T_2)}", ["ΔT₁ = difference at one end", "ΔT₂ = difference at other end"], "Heat exchanger duty Q = UA ΔT_lm.", 3),
 F("fick", "Fick's law of diffusion", r"\dot m_A=-D_{AB}A\dfrac{dC_A}{dx}", ["D_AB = diffusion coefficient"], "Mass diffuses down a concentration gradient.", 2),
 X("analogy", "Heat · mass · momentum", "Reynolds and Colburn analogies", "Transport analogies", "Similar equations let one transfer coefficient be estimated from another."),
]
C[8] = [
 F("jt-coefficient", "Joule–Thomson coefficient", r"\mu_{JT}=\left(\dfrac{\partial T}{\partial P}\right)_h", ["h = constant enthalpy"], "Throttling cools a gas only where μ_JT > 0 (below the inversion curve).", 3),
 X("inversion", "Inversion curve", "μ_JT = 0", "Inversion temperature", "Above the maximum inversion temperature throttling heats a gas instead of cooling it.", stars=3),
 X("phase-change", "Phase change", "latent heat at low T", "Cooling by phase change", "Melting, sublimation or evaporation absorb latent heat: ice, dry ice, boiling refrigerant."),
 X("endothermic-mixing", "Endothermic mixing", "salt + water", "Mixing substances", "Dissolving some salts absorbs heat and lowers the solution temperature."),
 X("expansion", "Turbine vs valve", "work vs throttling", "Expansion of gases", "Expansion with work output always cools a gas; throttling cools only below the inversion curve."),
 X("peltier", "Peltier effect", "current pumps heat", "Thermoelectric cooling", "Direct current through a junction of dissimilar materials absorbs heat at one junction.", stars=3),
 F("te-cop", "Maximum COP of a thermoelectric cooler", r"\begin{gathered}COP_{max}=\dfrac{T_1}{T_2-T_1}\\\times\dfrac{\sqrt{1+ZT_m}-T_2/T_1}{\sqrt{1+ZT_m}+1}\end{gathered}", ["Z = figure of merit", "T_m = mean temperature"], "Higher ZT, better performance; limited by materials.", 2),
 X("demagnetization", "Adiabatic demagnetization", "below 1 K", "Magnetic cooling", "A paramagnetic salt is magnetised, cooled, isolated and demagnetised to reach very low temperatures."),
]
C[9] = [
 F("gas-carnot", "Reversed Carnot cycle with a gas", r"COP=\dfrac{T_l}{T_h-T_l}", ["T_l, T_h = sink and source"], "Ideal but impractical: isothermal heat transfer with a gas is too slow.", 3),
 F("brayton-cop", "Reverse Brayton cycle COP", r"COP=\dfrac{1}{r_p^{(\gamma-1)/\gamma}-1}", ["r_p = pressure ratio", "γ = cp/cv"], "COP falls as the pressure ratio rises.", 3),
 F("ram", "Ram temperature rise", r"T_0=T+\dfrac{V^2}{2c_p}", ["V = aircraft speed"], "Ram air is heated by its kinetic energy before entering the system.", 2),
 X("air-cycle-why", "Light · safe · air", "why air cycle in aircraft", "Air cycle in aircraft", "Low weight and volume, air is safe and free, and compressed air is already available.", stars=3),
 X("simple-system", "Simple system", "ram air + one turbine", "Simple aircraft refrigeration", "Bleed air cooled in a heat exchanger by ram air, then expanded in a cooling turbine.", stars=2),
 X("bootstrap", "Bootstrap system", "turbine drives a compressor", "Bootstrap system", "The cooling turbine drives a secondary compressor; suited to aircraft with low ram air."),
 X("dart", "DART", "dry air rated temperature", "DART", "Temperature of air at the exit of the cooling turbine; systems are rated by mass flow at design DART.", stars=2),
 X("reduced-ambient", "Reduced ambient", "high Mach numbers", "Reduced ambient system", "Best suited for very high Mach number, supersonic aircraft."),
]
C[10] = [
 F("carnot-vcrs", "Carnot refrigeration COP", r"COP_{Carnot}=\dfrac{T_e}{T_c-T_e}", ["T_e = evaporator temperature", "T_c = condenser temperature"], "Raise T_e and lower T_c to improve any cycle.", 3),
 F("vcrs-cop", "COP of the standard VCRS cycle", r"COP=\dfrac{h_1-h_4}{h_2-h_1}", ["1 = compressor inlet", "2 = compressor outlet"], "Refrigeration effect over compressor work, from the P–h chart.", 3),
 F("mass-flow", "Refrigerant mass flow rate", r"\dot m_r=\dfrac{\dot Q_e}{h_1-h_4}", ["Q_e = refrigeration capacity"], "Capacity divided by refrigeration effect per kg.", 3),
 F("throttle", "Throttling in the expansion valve", r"h_3=h_4", ["3 = condenser exit", "4 = evaporator inlet"], "Isenthalpic expansion replaces the Carnot turbine.", 3),
 F("vol-ref-effect", "Volumetric refrigeration effect", r"\dfrac{h_1-h_4}{v_1}", ["v₁ = specific volume at suction"], "kJ/m³; decides compressor size for a given capacity.", 2),
 X("evans-perkins", "Evans–Perkins cycle", "reverse Rankine", "Standard VCRS cycle", "Carnot cycle with dry compression and throttling instead of a turbine."),
 X("dry-compression", "Dry compression", "saturated vapour at suction", "Why dry compression?", "Wet compression risks liquid damage to the compressor; dry compression is used in practice.", stars=3),
 X("cycle-losses", "Areas A₁ and A₂", "superheat and throttling losses", "VCRS vs Carnot", "Superheat horn adds work (A₁); throttling loses refrigeration effect (A₂)."),
]
C[11] = [
 X("te-effect", "Te up, COP up", "evaporator temperature", "Effect of evaporator temperature", "COP rises sharply as the evaporator temperature increases.", stars=3),
 X("tc-effect", "Tc up, COP down", "condenser temperature", "Effect of condenser temperature", "A higher condensing temperature lowers COP and raises discharge temperature.", stars=3),
 X("subcooling", "Subcooling", "more refrigeration effect", "Liquid subcooling", "Cooling the liquid below saturation increases refrigeration effect with no extra work.", stars=3),
 X("superheat", "Superheat", "helps some refrigerants", "Useful superheat", "Superheat inside the evaporator raises COP for some refrigerants and lowers it for others."),
 F("lshx", "Liquid–suction heat exchanger", r"h_3-h_4=h_1-h_6", ["3→4 = liquid cooled", "6→1 = vapour heated"], "Heat lost by the liquid equals heat gained by the suction vapour.", 2),
 X("lshx-use", "LSHX", "subcool liquid, protect compressor", "Why use an LSHX?", "Subcools liquid and ensures dry vapour at the compressor; COP gain depends on refrigerant."),
 X("actual-cycle", "Actual cycle", "pressure drops, heat transfer", "Real VCRS cycle", "Pressure drops, non-isentropic compression, superheat and subcooling make the real cycle differ."),
 X("sss-cycle", "SSS cycle", "saturated–saturated–standard", "Standard SSS cycle", "Saturated vapour at suction and saturated liquid at condenser exit."),
]
C[12] = [
 F("pi-opt", "Optimum intermediate pressure", r"P_{i,opt}=\sqrt{P_e\,P_c}", ["P_e, P_c = evaporator and condenser"], "Geometric mean for minimum total work (ideal gas, equal efficiencies).", 3),
 X("flash-gas", "Flash gas removal", "flash tank at P_i", "Removing flash gas", "Flash vapour formed in expansion is removed at an intermediate pressure, so it is not compressed from P_e.", stars=3),
 X("intercooling", "Intercooling", "less compression work", "Intercooling between stages", "Cooling vapour between stages brings compression closer to isothermal and lowers discharge temperature.", stars=3),
 X("why-multistage", "Large P_c / P_e", "why multi-stage", "When multi-stage?", "High pressure ratios give high discharge temperature and low volumetric efficiency in one stage.", stars=3),
 F("flash-balance", "Flash tank energy balance", r"\sum \dot m\,h_{in}=\sum \dot m\,h_{out}", ["ṁ = mass flow", "h = enthalpy"], "Adiabatic flash tank: mass and energy balances fix the high-stage flow.", 2),
 X("water-intercooler", "Water intercooler", "limited by water temperature", "Water-cooled intercooling", "Cannot cool vapour below the cooling water temperature; flash-tank intercooling can."),
 X("two-stage-cop", "COP 2.52 → 2.55", "worked example", "Two-stage benefit", "Lesson example: two-stage compression with intercooling lowers work and raises COP slightly."),
 X("float-valve", "Low-side float valve", "feeds the flash tank", "Expansion to P_i", "Liquid from the condenser expands to the flash tank pressure, then again to the evaporator."),
]
C[13] = [
 X("multi-evap", "Multi-evaporator", "different temperatures", "Multi-evaporator systems", "One plant serving loads at different temperatures with one or more compressors.", stars=3),
 X("bpv", "Back-pressure valve", "keeps high-temp evaporator pressure", "Individual expansion valves", "A pressure-regulating valve holds the warmer evaporator at its pressure before vapour mixes.", stars=2),
 X("individual-comp", "Individual compressors", "each evaporator its own", "Multi-evaporator, individual compressors", "Each evaporator has its own compressor, avoiding throttling losses of back-pressure valves."),
 X("cascade", "Cascade system", "two refrigerants, two loops", "Cascade refrigeration", "A low-temperature loop rejects heat to a high-temperature loop in a cascade condenser.", stars=3),
 X("cascade-why", "Very low T", "why cascade", "When to use cascade", "No single refrigerant suits both very low evaporator and normal condenser temperatures.", stars=3),
 X("cascade-condenser", "Cascade condenser", "evaporator of the high stage", "Cascade heat exchanger", "Condenses the low-stage refrigerant while evaporating the high-stage refrigerant."),
 X("auto-cascade", "Auto-cascade", "one compressor, a mixture", "Auto-cascade systems", "A refrigerant mixture is partly condensed and separated to reach low temperatures with one compressor."),
 X("nh3-co2", "NH₃ – CO₂", "a common cascade pair", "Example cascade", "Lesson example: NH₃ high-temperature loop with a CO₂ low-temperature loop."),
]
C[14] = [
 F("ideal-vars-cop", "Maximum COP of an absorption system", r"COP_{max}=\left(1-\dfrac{T_o}{T_g}\right)\dfrac{T_e}{T_o-T_e}", ["T_g = generator", "T_o = ambient", "T_e = evaporator"], "Ideal heat engine driving an ideal refrigerator.", 3),
 X("vars-principle", "Absorber + generator", "replace the compressor", "Absorption principle", "Vapour is absorbed into a liquid, pumped to high pressure and driven off by heat.", stars=3),
 F("raoult", "Raoult's law", r"P=x_1P_1^{sat}+x_2P_2^{sat}", ["x = mole fraction"], "Vapour pressure of an ideal binary solution.", 2),
 X("real-mix", "Negative deviation", "strong affinity", "Real refrigerant–absorbent mixtures", "Good pairs show negative deviation from Raoult's law and release heat on mixing.", stars=2),
 X("heat-of-mixing", "Δh mixing", "heat released in absorber", "Heat of mixing", "Absorption is exothermic, so the absorber must be cooled."),
 X("pair-requirements", "Good pair", "affinity · volatility · safety", "Refrigerant–absorbent requirements", "Strong affinity, large boiling-point difference, stability, safety and low cost."),
 X("pump-work", "Pump work ≈ 0", "liquid is pumped", "Why absorption saves work", "Pumping liquid needs far less work than compressing vapour; heat is the main input."),
 X("pairs", "NH₃–H₂O · H₂O–LiBr", "the two common pairs", "Common working pairs", "Ammonia–water for refrigeration; water–lithium bromide for air conditioning.", stars=3),
]
C[15] = [
 X("libr-water", "Water is the refrigerant", "LiBr is the absorbent", "Water–LiBr system", "Works under vacuum; evaporator above 0 °C, so used for air conditioning.", stars=3),
 X("libr-cop", "0.6–0.8", "single effect COP", "COP of LiBr systems", "Single effect 0.6–0.8; double effect as high as 1.2 to 1.4.", stars=3),
 X("crystallization", "Crystallization", "LiBr solidifies", "Crystallization risk", "At high concentration and low temperature the salt solidifies and blocks the flow.", stars=3),
 X("duhring", "Dühring plot", "P–T–ξ chart", "Dühring plot", "Vapour pressure against temperature for lines of constant concentration."),
 F("lambda", "Circulation ratio", r"\lambda=\dfrac{\dot m_{weak}}{\dot m_{ref}}", ["weak = solution returning to absorber"], "Solution flow per unit refrigerant flow; appears in the energy balances.", 2),
 X("double-effect", "Double effect", "two generators", "Double-effect cycle", "Vapour from the high-pressure generator heats a second generator, raising COP."),
 X("heat-sources", "Steam · hot water · gas", "heat sources", "Driving heat", "Steam, hot water, exhaust heat, direct firing or solar collectors."),
 X("practical", "Air leaks · corrosion", "practical problems", "Practical problems", "Vacuum operation, crystallization and corrosion need purging, inhibitors and controls."),
]
C[16] = [
 X("bubble-dew", "Bubble and dew points", "boiling over a range", "Binary mixtures boil over a range", "At fixed pressure the mixture starts boiling at the bubble point and ends at the dew point.", stars=3),
 X("h-xi", "h–ξ diagram", "enthalpy–composition", "Enthalpy–composition chart", "The working chart for ammonia–water processes.", stars=3),
 X("adiabatic-mixing", "Straight line", "mixing on h–ξ", "Adiabatic mixing", "The mixed state lies on the straight line joining the two streams on the h–ξ chart."),
 X("throttling-mix", "h and ξ constant", "throttling a mixture", "Throttling of a mixture", "Enthalpy and composition stay the same; the state point does not move on h–ξ."),
 X("vapour-not-pure", "Vapour has water", "unlike LiBr", "Ammonia vapour is not pure", "Water is volatile, so generator vapour carries water and needs rectification.", stars=3),
 X("aux-lines", "Auxiliary lines", "find vapour composition", "Auxiliary lines on h–ξ", "Used to find the vapour in equilibrium with a given liquid."),
 X("nh3-low-t", "Below 0 °C", "ammonia–water can", "Why ammonia–water?", "Ammonia as refrigerant allows evaporator temperatures below 0 °C."),
 X("steady-flow-mix", "Mass, species, energy", "balances on h–ξ", "Steady-flow processes", "Mixing, heating, cooling and throttling are analysed with three balances."),
]
C[17] = [
 X("rectification", "Rectification column", "strips water from vapour", "Rectification", "Vapour rising through the column meets reflux and is enriched in ammonia.", stars=3),
 X("dephlegmator", "Dephlegmator", "partial condenser at the top", "Dephlegmator", "Cools vapour so water condenses and returns as reflux.", stars=3),
 X("nh3-system", "Generator · rectifier · absorber", "the NH₃–H₂O system", "Ammonia–water system", "Heat exchangers between streams improve COP."),
 X("platen-munters", "Platen–Munters", "triple fluid, no pump", "Triple-fluid system", "Hydrogen keeps total pressure uniform; a bubble pump circulates solution.", stars=3),
 X("bubble-pump", "Bubble pump", "heat lifts liquid", "Bubble pump", "Vapour bubbles raise solution in a small tube, replacing a mechanical pump."),
 X("compare-abs", "Compression vs absorption", "work vs heat", "Compression or absorption?", "Absorption runs on low-grade heat with few moving parts but has a lower COP.", stars=3),
 X("water-carryover", "Water carry-over", "raises evaporator temperature", "Why remove water", "Water reaching the evaporator raises its temperature and lowers capacity."),
 X("hotel-rooms", "Hotel-room fridges", "silent, no moving parts", "Uses of triple-fluid units", "Small silent refrigerators in hotel rooms and caravans."),
]
C[18] = [
 X("comp-classes", "Positive displacement · dynamic", "two families", "Classification of compressors", "Reciprocating, rotary, screw, scroll vs centrifugal.", stars=3),
 X("hermetic", "Open · semi · hermetic", "how the motor is housed", "Compressor construction", "Hermetic seals motor and compressor in a welded shell; open drives through a shaft seal.", stars=3),
 F("vol-eff-clearance", "Clearance volumetric efficiency", r"\eta_{V,cl}=1+\varepsilon-\varepsilon\left(\dfrac{P_c}{P_e}\right)^{1/n}", ["ε = clearance ratio", "n = polytropic index"], "Falls as the pressure ratio rises; zero at the limiting ratio.", 3),
 F("mass-flow-comp", "Mass flow of a compressor", r"\dot m=\dfrac{\eta_V\,\dot V_{sw}}{v_1}", ["V_sw = swept volume rate", "v₁ = suction specific volume"], "Capacity follows volumetric efficiency and suction density.", 3),
 F("poly-work", "Polytropic compression work", r"w=\dfrac{n}{n-1}P_1v_1\left[\left(\dfrac{P_2}{P_1}\right)^{\frac{n-1}{n}}-1\right]", ["n = polytropic index"], "Work per kg; clearance does not change it in the ideal case.", 2),
 X("clearance", "Clearance volume", "re-expands each stroke", "Effect of clearance", "Trapped gas re-expands and reduces the volume drawn in."),
 X("pv-diagram", "P–V diagram", "suction, compression, discharge", "Ideal compressor cycle", "Area of the P–V diagram is the work per cycle."),
 X("ref-compressors", "Heart of the system", "maintains pressures, circulates", "Role of the compressor", "Keeps evaporator pressure low, condenser pressure high and circulates refrigerant."),
]
C[19] = [
 X("te-mass-flow", "Te up, flow up", "denser suction gas", "Effect of evaporator temperature", "Mass flow and capacity rise sharply as the evaporator temperature increases.", stars=3),
 X("power-peak", "Power peak", "at an intermediate Te", "Compressor power vs Te", "Power rises then falls; the motor must handle the peak during pull-down.", stars=3),
 X("tc-capacity", "Tc up, capacity down", "condenser temperature", "Effect of condenser temperature", "Higher condensing temperature lowers volumetric efficiency and capacity."),
 F("discharge-temp", "Compressor discharge temperature", r"T_2=T_1\left(\dfrac{P_c}{P_e}\right)^{\frac{n-1}{n}}", ["n = polytropic index"], "High discharge temperature breaks down oil; ammonia runs hottest.", 3),
 X("actual-losses", "Heat · ΔP · leakage", "actual compression", "Actual compression losses", "Heat transfer, valve pressure drops and leakage reduce volumetric efficiency."),
 X("capacity-control", "On-off · bypass · unloading · speed", "capacity control", "Capacity control methods", "Speed control is among the most efficient; hot gas bypass allows control down to 0 %.", stars=3),
 X("hot-gas-bypass", "Hot gas bypass", "discharge gas to suction", "Hot gas bypass", "Hot discharge gas flows back to the suction side when evaporator pressure falls too low."),
 X("lubrication", "Splash · forced feed", "lubrication methods", "Compressor lubrication", "Small compressors use splash lubrication; large ones a forced-feed oil pump."),
]
C[20] = [
 X("rolling-piston", "Rolling piston", "fixed vane", "Rolling piston compressor", "An eccentric roller with one spring-loaded vane; common in small units.", stars=3),
 X("multi-vane", "Multiple vane", "vanes slide in a rotor", "Multiple-vane compressor", "Vanes in an off-centre rotor form shrinking pockets."),
 X("rotary-traits", "Few parts · balanced", "rotary vane traits", "Rotary vane characteristics", "Compact and smooth but need close clearances."),
 X("twin-screw", "Twin screw", "male and female rotors", "Twin-screw compressor", "Helical rotors trap and compress gas; for medium to large capacities.", stars=3),
 X("single-screw", "Single screw", "one screw, two gate rotors", "Single-screw compressor", "One helical screw meshes with two gate rotors."),
 X("built-in-vr", "Built-in volume ratio", "fixed by port position", "Built-in volume ratio", "Efficiency is best when system pressure ratio matches the built-in ratio.", stars=3),
 X("scroll", "Scroll", "orbiting and fixed spirals", "Scroll compressor", "Gas pockets move inward and shrink; quiet and efficient for small systems.", stars=3),
 X("pd-rotary", "Positive displacement", "but rotary", "Rotary compressors", "Trap a fixed volume and reduce it, with rotary rather than reciprocating motion."),
]
base = 'content/class-hvac/general/rac-iitkgp'
for n, cs in C.items():
    ids = [c['id'] for c in cs]; assert len(ids) == len(set(ids)), n
    json.dump(cs, open(f'{base}/ch-{n:02d}/cards.json', 'w'), indent=2, ensure_ascii=False)
print({k: len(v) for k, v in C.items()})
