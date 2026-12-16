# Lesson 15 · Vapour Absorption Refrigeration Systems Based on Water–Lithium Bromide Pair

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 15 · Vapour Absorption Refrigeration System
youtube: https://www.youtube.com/watch?v=Ghp-O1bMMuU
channel: nptelhrd
note: Lecture 15 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions. The video course teaches vapour absorption systems over Lectures 14–17 ([Lecture 14](https://www.youtube.com/watch?v=wo2mGZzFBj0), [Lecture 15](https://www.youtube.com/watch?v=Ghp-O1bMMuU), [Lecture 16](https://www.youtube.com/watch?v=It2ZlVcR-_4), [Lecture 17](https://www.youtube.com/watch?v=SLuN4xxkTZE)), and its split of topics is not the same as these lessons, so use the neighbouring lectures too.
```

## 15.1 Introduction

Vapour absorption refrigeration systems using water-lithium bromide pair are extensively used in large capacity air conditioning systems. In these systems water is used as refrigerant and a solution of lithium bromide in water is used as absorbent. Since water is used as refrigerant, using these systems it is not possible to provide refrigeration at sub-zero temperatures. Hence it is used only in applications requiring refrigeration at temperatures above 0 °C. Hence these systems are used for air conditioning applications. The analysis of this system is relatively easy as the vapour generated in the generator is almost pure refrigerant (water), unlike ammonia-water systems where both ammonia and water vapour are generated in the generator.

## 15.2 Properties of water-lithium bromide solutions

### 15.2.1 Composition

The composition of water-lithium bromide solutions can be expressed either in mass fraction (ξ) or mole fraction (x). For water-lithium bromide solutions, the mass fraction ξ is defined as the ratio of mass of anhydrous lithium bromide to the total mass of solution, i.e.,

<figure class="fig eq" id="eq-15-03-01"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-03-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where m<sub>L</sub> and m<sub>W</sub> are the mass of anhydrous lithium bromide and water in solution, respectively.

The composition can also be expressed in terms of mole fraction of lithium bromide as:

<figure class="fig eq" id="eq-15-03-02"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-03-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where n<sub>L</sub> and n<sub>W</sub> are the number of moles of anhydrous lithium bromide and water in solution, respectively. The number moles of lithium bromide and water can easily be obtained from their respective masses in solution and molecular weights, thus;

<figure class="fig eq" id="eq-15-03-03"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-03-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where M<sub>L</sub> (= 86.8 kg/kmol) and M<sub>W</sub> (= 18.0 kg/kmol) are the molecular weights of anhydrous lithium bromide and water respectively.

### 15.2.2 Vapour pressure of water-lithium bromide solutions

Applying Raoult’s law, the vapour pressure of water-lithium bromide solution with the vapour pressure exerted by lithium bromide being negligibly small is given by:

<figure class="fig eq" id="eq-15-03-04"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-03-04.png" alt="Equation (15.4), as printed in the lesson" loading="lazy"></figure>

where P<sub>W</sub> is the saturation pressure of pure water at the same temperature as that of the solution and x is the mole fraction of lithium bromide in solution. It is observed that Raoult’s law is only approximately correct for very dilute solutions of water lithium bromide (i.e., as x → 0). Strong aqueous solutions of water-lithium bromide are found to deviate strongly from Raoult’s law in a negative manner.

For example, at 50 percent mass fraction of lithium bromide and 25 °C, Raoult’s law predicts a vapour pressure of 26.2 mbar, whereas actual measurements show that it is only 8.5 mbar.

The ratio of actual vapour pressure to that predicted by Raoult’s law is known as activity coefficient. For the above example, the activity coefficient is 0.324.

The vapour pressure data of water-lithium bromide solutions can be very conveniently represented in a Dühring plot. In a Dühring plot, the temperature of the solution is plotted as abscissa on a linear scale, the saturation temperature of pure water is plotted as ordinate on the right hand side (linear scale) and the pressure on a logarithmic scale is plotted as ordinate on the left hand side. The plot shows the pressure-temperature values for various constant concentration lines (isosters), which are linear on Dühring plot. Figures 15.1 shows the Dühring plot. The Dühring plot can be used for finding the vapour pressure data and also for plotting the operating cycle. Figure 15.2 shows the water-lithium bromide based absorption refrigeration system on Dühring plot. Other types of charts showing vapour pressure data for water-lithum bromide systems are also available in literature. Figure 15.3 shows another chart wherein the mass fraction of lithium bromide is plotted on abscissa, while saturation temperature of pure water and vapour pressure are plotted as ordinates. Also shown are lines of constant solution temperature on the chart. Pressure-temperature-composition data are also available in the form of empirical equations.

<figure class="fig" id="fig-15-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-15/fig-15-01.png" alt="Fig.15.1.: A typical Dühring plot" loading="lazy">
<figcaption>Fig.15.1.: A typical Dühring plot</figcaption>
</figure>

P Pg Condenser 5 Generator 6 Qg Q 9 <sup>c</sup> 4 Heat exchanger

10 3

Pe Evaporator Absorber Qe 2

Qa Solution pump

Te T∞ Tg T

BFaisgic.1 v5a.2p:o Hur<sub>2</sub> Oab-sLoiBrprt isoyns treemfr iwgietrha tai osno lsuytsiotenm h ewait he xscohluatniogenr h oena tD eüxhcrhianngg perlo t

<figure class="fig" id="fig-15-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-15/fig-15-02.png" alt="Fig.15.3: Pressure-Temperature-Concentration diagram for H2O-LiBr solution" loading="lazy">
<figcaption>Fig.15.3: Pressure-Temperature-Concentration diagram for H<sub>2</sub>O-LiBr solution</figcaption>
</figure>

### 15.2.3 Enthalpy of water-lithium bromide solutions

Since strong water-lithium bromide solution deviates from ideal solution behaviour, it is observed that when water and anhydrous lithium bromide at same temperature are mixed adiabatically, the temperature of the solution increases considerably. This indicates that the mixing is an exothermic process with a negative heat of mixing. Hence the specific enthalpy of the solution is given by:

<figure class="fig eq" id="eq-15-05-01"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-05-01.png" alt="Equation (15.5), as printed in the lesson" loading="lazy"></figure>

where h<sub>L</sub> and h<sub>W</sub> are the specific enthalpies of pure lithium bromide and water, respectively at the same temperature. Figure 15.4 shows a chart giving the specific enthalpy-temperature-mass fraction data for water-lithium bromide solutions. The chart is drawn by taking reference enthalpy of 0 kJ/kg for liquid water at 0 °C and solid anhydrous lithium bromide salt at 25 °C.

<figure class="fig" id="fig-15-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-15/fig-15-03.png" alt="Fig.15.4: Enthalpy –Temperature - Concentration diagram for H2O-LiBr solution" loading="lazy">
<figcaption>Fig.15.4: Enthalpy –Temperature - Concentration diagram for H<sub>2</sub>O-LiBr solution</figcaption>
</figure>

### 15.2.4 Enthalpy values for pure water (liquid and superheated vapour)

The enthalpy of pure water vapour and liquid at different temperatures and pressures can be obtained from pure water property data. For all practical purposes, liquid water enthalpy, h<sub>W,liquid</sub> at any temperature T can be obtained from the equation:

<figure class="fig eq" id="eq-15-06-01"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-06-01.png" alt="Equation (15.6), as printed in the lesson" loading="lazy"></figure>

where T<sub>ref</sub> is the reference temperature, 0 °C.

The water vapour generated in the generator of water-lithium bromide system is in super heated condition as the generator temperature is much higher than the saturation water temperature at that pressure. The enthalpy of superheated water vapour, h<sub>W,sup</sub> at low pressures and temperature T can be obtained approximately by the equation:

<figure class="fig eq" id="eq-15-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-07-01.png" alt="Equation (15.7), as printed in the lesson" loading="lazy"></figure>

### 15.2.5 Crystallization

The pressure-temperature-mass fraction and enthalpy-temperature-mass fraction charts (Figs. 15.3 and 15.4) show lines marked as crystallization in the lower right section. The region to the right and below these crystallization lines indicates solidification of LiBr salt. In the crystallization region a two-phase mixture (slush) of water-lithium bromide solution and crystals of pure LiBr exist in equilibrium. The water-lithium bromide system should operate away from the crystallization region as the formation of solid crystals can block the pipes and valves. Crystallization can occur when the hot solution rich in LiBr salt is cooled in the solution heat exchanger to low temperatures. To avoid this the condenser pressure reduction below a certain value due to say, low cooling water temperature in the condenser should be avoided. Hence in commercial systems, the condenser pressure is artificially maintained high even though the temperature of the available heat sink is low. This actually reduces the performance of the system, but is necessary for proper operation of the system.

It should be noted from the property charts that the entire water-lithium bromide system operates under vacuum.

## 15.3 Steady flow analysis of Water-Lithium Bromide Systems

Figure 15.5 shows the schematic of the system indicating various state points. A steady flow analysis of the system is carried out with the following assumptions:

i. Steady state and steady flow

ii. Changes in potential and kinetic energies across each component are negligible

iii. No pressure drops due to friction

iv. Only pure refrigerant boils in the generator.

The nomenclature followed is: m<sup>.</sup> = mass flow rate of refrigerant, kg/s m<sup>.</sup> <sub>ss</sub>= mass flow rate of strong solution (rich in LiBr), kg/s m<sup>.</sup> <sub>ws</sub>= mass flow rate of weak solution (weak in LiBr), kg/s

<figure class="fig" id="fig-15-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-15/fig-15-04.png" alt="Figure" loading="lazy">
</figure>

P Fig.15.5: Schematic of a H2O-LiBr system A: Absorber; C: Condenser; E: Evaporator; G: Generator; P: Solution Pump SHX: Solution HX; ER: Refrigerant Expansion valve; ES: Solution Expansion valve

The circulation ratio (λ) is defined as the ratio of strong solution flow rate to refrigerant flow rate. It is given by:

<figure class="fig eq" id="eq-15-08-01"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-08-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

this implies that the strong solution flow rate is given by:

<figure class="fig eq" id="eq-15-08-02"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-08-02.png" alt="Equation (15.8), as printed in the lesson" loading="lazy"></figure>

The analysis is carried out by applying mass and energy balance across each component.

Condenser:

<figure class="fig eq" id="eq-15-08-03"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-08-03.png" alt="Equation (15.11), as printed in the lesson" loading="lazy"></figure>

where T<sub>c</sub> is the condenser temperature Expansion valve (refrigerant):

<figure class="fig eq" id="eq-15-09-01"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-09-01.png" alt="Equation (15.13), as printed in the lesson" loading="lazy"></figure>

Evaporator:

<figure class="fig eq" id="eq-15-09-02"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-09-02.png" alt="Equation (15.16), as printed in the lesson" loading="lazy"></figure>

where T<sub>e</sub> is the evaporator temperature

Absorber:

From total mass balance:

m<sup>.</sup> +m<sup>.</sup> <sub>ss</sub> = m<sup>.</sup> <sub>ws</sub>

<figure class="fig eq" id="eq-15-09-03"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-09-03.png" alt="Equation (15.17), as printed in the lesson" loading="lazy"></figure>

m<sup>.</sup> <sub>ss</sub> =λm<sup>.</sup> ⇒ m<sup>.</sup> <sub>ws</sub> =(1+λ)m

From mass balance for pure water:

. . .

m+ (1− ξss)mss =(1− ξws)mws

<figure class="fig eq" id="eq-15-09-04"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-09-04.png" alt="Equation (15.18), as printed in the lesson" loading="lazy"></figure>

⇒λ= ξws

<figure class="fig eq" id="eq-15-09-05"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-09-05.png" alt="Equation (15.19), as printed in the lesson" loading="lazy"></figure>

<figure class="fig eq" id="eq-15-09-06"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-09-06.png" alt="Equation (15.20), as printed in the lesson" loading="lazy"></figure>

The first term in the above equation m<sup>.</sup> (h<sub>4</sub> −h<sub>5</sub>)represents the enthalpy change of water as changes its state from vapour at state 4 to liquid at state 5. The second term m<sup>.</sup> λ(h<sub>10</sub> −h<sub>5</sub>)represents the sensible heat transferred as solution at state 10 is cooled to solution at state 5.

Solution pump:

<figure class="fig eq" id="eq-15-09-07"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-09-07.png" alt="Equation (15.22), as printed in the lesson" loading="lazy"></figure>

however, if we assume the solution to be incompressible, then:

<figure class="fig eq" id="eq-15-10-01"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-10-01.png" alt="Equation (15.23), as printed in the lesson" loading="lazy"></figure>

where v<sub>sol</sub> is the specific volume of the solution which can be taken to be approximately equal to 0.00055 m<sup>3</sup>/kg. Even though the solution pump work is small it is still required in the selection of suitable pump.

Solution heat exchanger:

m<sup>.</sup> <sub>6</sub> =m<sup>.</sup> <sub>7</sub> =m<sup>.</sup> <sub>ws</sub>

<figure class="fig eq" id="eq-15-10-02"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-10-02.png" alt="Equation (15.24), as printed in the lesson" loading="lazy"></figure>

m<sub>8</sub> =m<sub>9</sub> =m<sub>ss</sub>

heat transfer rate in the solution heat exchanger, Q<sub>HX</sub> is given by:

<figure class="fig eq" id="eq-15-10-03"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-10-03.png" alt="Equation (15.25), as printed in the lesson" loading="lazy"></figure>

Generator:

<figure class="fig eq" id="eq-15-10-04"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-10-04.png" alt="Equation (15.26), as printed in the lesson" loading="lazy"></figure>

Heat input to the generator is given by:

<figure class="fig eq" id="eq-15-10-05"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-10-05.png" alt="Equation (15.28), as printed in the lesson" loading="lazy"></figure>

in the above equation the 1<sup>st</sup> term on the RHS m<sup>.</sup> (h<sub>1</sub> −h<sub>7</sub>)represents energy required to generate water vapour at state 1 from solution at state 7 and the 2<sup>nd</sup> term m<sup>.</sup> λ(h<sub>8</sub> −h<sub>7</sub>) represents the sensible heat required to heat the solution from state 7 to state 8.

Solution expansion vave:

<figure class="fig eq" id="eq-15-10-06"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-10-06.png" alt="Equation (15.30), as printed in the lesson" loading="lazy"></figure>

The COP of the system is given by:

<figure class="fig eq" id="eq-15-10-07"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-10-07.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The second law (exergetic) efficiency of the system η<sub>II</sub> is given by:

<figure class="fig eq" id="eq-15-11-01"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-11-01.png" alt="Equation (15.32), as printed in the lesson" loading="lazy"></figure>

In order to find the steady-state performance of the system from the above set of equations, one needs to know the operating temperatures, weak and strong solution concentrations, effectiveness of solution heat exchanger and the refrigeration capacity. It is generally assumed that the solution at the exit of absorber and generator is at equilibrium so that the equilibrium P-T-ξ and h-T-ξ charts can be used for evaluating solution property data. The effectiveness of solution heat exchanger, ε<sub>HX</sub> is given by:

<figure class="fig eq" id="eq-15-11-02"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-11-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

From the above equation the temperature of the weak solution entering the generator (T<sub>7</sub>) can be obtained since T<sub>6</sub> is almost equal to T<sub>5</sub> and T<sub>8</sub> is equal to the generator temperature T<sub>g</sub>. The temperature of superheated water vapour at state 1 may be assumed to be equal to the strong solution temperature T<sub>8</sub>.

## 15.4 Practical problems in water-lithium bromide systems

Practical problems typical to water-lithium bromide systems are:

1. Crystallization

2. Air leakage, and

3. Pressure drops

As mentioned before to prevent crystallization the condenser pressure has to be maintained at certain level, irrespective of cooling water temperature. This can be done by regulating the flow rate of cooling water to the condenser. Additives are also added in practical systems to inhibit crystallization. Since the entire system operates under vacuum, outside air leaks into the system. Hence an air purging system is used in practical systems. Normally a two-stage ejector type purging system is used to remove air from the system. Since the operating pressures are very small and specific volume of vapour is very high, pressure drops due to friction should be minimized. This is done by using twin-and single-drum arrangements in commercial systems.

## 15.5 Commercial systems

Commercial water-lithium bromide systems can be:

1. Single stage or single-effect systems, and

2. Multi stage or multi-effect systems Single stage systems operate under two pressures – one corresponding to the condenser-generator (high pressure side) and the other corresponding to evaporator-absorber. Single stage systems can be either:

1. Twin drum type, or

2. Single drum type

Since evaporator and absorber operate at the same pressure they can be housed in a single vessel, similarly generator and condenser can be placed in another vessel as these two components operate under a single pressure. Thus a twin drum system consists of two vessels operating at high and low pressures. Figure 15.6 shows a commercial, single stage, twin drum system.

<figure class="fig" id="fig-15-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-15/fig-15-05.png" alt="Fig.15.6: A commercial, twin-drum type, water-lithium bromide system" loading="lazy">
<figcaption>Fig.15.6: A commercial, twin-drum type, water-lithium bromide system</figcaption>
</figure>

As shown in the figure, the cooling water (which acts as heat sink) flows first to absorber, extracts heat from absorber and then flows to the condenser for condenser heat extraction. This is known as series arrangement. This arrangement is advantageous as the required cooling water flow rate will be small and also by sending the cooling water first to the absorber, the condenser can be operated at a higher pressure to prevent crystallization. It is also possible to have cooling water flowing parallelly to condenser and absorber, however, the cooling water requirement in this case will be high. A refrigerant pump circulates liquid water in evaporator and the water is sprayed onto evaporator tubes for good heat and mass transfer. Heater tubes (steam or hot water or hot oil) are immersed in the strong solution pool of generator for vapour generation. Pressure drops between evaporator and absorber and between generator and condenser are minimized, large sized vapour lines are eliminated and air leakages can also be reduced due to less number of joints.

Figure 15.7 shows a single stage system of single drum type in which all the four components are housed in the same vessel. The vessel is divided into high and low pressure sides by using a diaphragm.

<figure class="fig" id="fig-15-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-15/fig-15-06.png" alt="Fig.15.7: A commercial, single-drum type, water-lithium bromide system" loading="lazy">
<figcaption>Fig.15.7: A commercial, single-drum type, water-lithium bromide system</figcaption>
</figure>

In multi-effect systems a series of generators operating at progressively reducing pressures are used. Heat is supplied to the highest stage generator operating at the highest pressure. The enthalpy of the steam generated from this generator is used to generate some more refrigerant vapour in the lower stage generator and so on. In this manner the heat input to the system is used efficiently by generating more refrigerant vapour leading to higher COPs. However, these systems are more complex in construction and require a much higher heat source temperatures in the highest stage generator. Figures 15.8 and 15.9 show commercial double-effect systems. Figure 15.10 shows the double effect cycle on Dühring plot.

<figure class="fig" id="fig-15-07">
<img src="content/class-hvac/general/rac-iitkgp/ch-15/fig-15-07.png" alt="Fig.15.8: A commercial, double-effect, water-lithium bromide system" loading="lazy">
<figcaption>Fig.15.8: A commercial, double-effect, water-lithium bromide system</figcaption>
</figure>

<figure class="fig" id="fig-15-08">
<img src="content/class-hvac/general/rac-iitkgp/ch-15/fig-15-08.png" alt="Fig.15.9: A commercial, double-effect, water-lithium bromide system" loading="lazy">
<figcaption>Fig.15.9: A commercial, double-effect, water-lithium bromide system</figcaption>
</figure>

<figure class="fig" id="fig-15-09">
<img src="content/class-hvac/general/rac-iitkgp/ch-15/fig-15-09.png" alt="Fig.15.10: Double effect VARS on Dühring plot" loading="lazy">
<figcaption>Fig.15.10: Double effect VARS on Dühring plot</figcaption>
</figure>

## 15.6 Heat sources for water-lithium bromide systems

Water-lithium bromide systems can be driven using a wide variety of heat sources. Large capacity systems are usually driven by steam or hot water. Small capacity systems are usually driven directly by oil or gas. A typical single effect system requires a heat source at a temperature of about 120 °C to produce chilled water at 7 °C when the condenser operates at about 46 °C and the absorber operates at about 40 °C. The COPs obtained aor in the range of 0.6 to 0.8 for single effect systems while it can be as high as 1.2 to 1.4 for multi-effect systems.

## 15.7 Minimum heat source temperatures for LiBr-Water

systems

Application data for a single-stage water-lithium bromide vapour absorption system with an output chilled water temperature of 6.7 °C (for air conditioning applications) is shown in Table 15.1.

| Cooling water temperature (inlet to absorber & conden<sub>o</sub>ser) | Minimum Heat source temperature (Inlet to g<sub>o</sub>enerator) | COP |
|---|---|---|
| 23.9°<sub>o</sub>C | 65 °C ° | 0.75 |
| 26.7°<sub>o</sub>C | 75 °C ° | 0.74 |
| 29.4°<sub>o</sub>C | 85 °C ° | 0.72 |
| 32.2 °C | 95 °C | 0.71 |

*Table 15.1. Application data for a single-stage water-lithium bromide system*

The above values are simulated values, which were validated on actual commercial systems with very efficient heat and mass transfer design. If the heat and mass transfer is not very efficient, then the actual required heat source temperatures will be higher than the reported values. For a given cooling water temperature, if the heat source temperature drops below the minimum temperature given above, then the COP drops significantly. For a given cooling water temperature, if the heat source temperature drops below a certain temperature (minimum generation temperature), then the system will not function. Minimum generation temperature is typically 10 to 15 °C lower than the minimum heat source temperature. If air cooled condensers and absorbers are used, then the required minimum heat source temperatures will be much higher (≈ 150 °C). The COP of the system can be increased significantly by multi-effect (or mult-stage) systems. However, addition of each stage increases the required heat source temperature by approximately 50 °C.

## 15.7 Capacity control

Capacity control means capacity reduction depending upon load as the capacity will be maximum without any control. Normally under both full as well as part loads the outlet temperature of chilled water is maintained at a near constant value. The refrigeration capacity is then regulated by either:

1. Regulating the flow rate of weak solution pumped to the generator through the solution pump

2. Reducing the generator temperature by throttling the supply steam, or by reducing the flow rate of hot water

3. Increasing the condenser temperature by bypassing some of the cooling water supplied to the condenser

Method 1 does not affect the COP significantly as the required heat input reduces with reduction in weak solution flow rate, however, since this may lead to the problem of crystallization, many a time a combination of the above three methods are used in commercial systems to control the capacity.

## Questions and answers

1. Vapour absorption refrigeration systems using water-lithium bromide:

a) Are used in large air conditioning systems

b) Are used in large frozen food storage applications

c) Operate under vacuum

c) All of the above

**Ans.** a) and c)

2. For a required refrigeration capacity, the solution heat exchanger used in water-lithium bromide systems:

a) Reduces the required heat input to generator

b) Reduces the heat rejection rate at absorber

c) Reduces heat rejection rate at condenser

d) Reduces the required heat source temperature

**Ans.** a) and b)

3. In water-lithium bromide systems:

a) Crystallization of solution is likely to occur in absorber

b) Crystallization of solution is likely to occur in solution heat exchanger

c) Crystallization is likely to occur when generator temperature falls

d) Crystallization is likely to occur when condenser pressure falls

**Ans.** a) and d)

4. In commercial water-lithium bromide systems

a) Crystallization is avoided by regulating cooling water flow rate to condenser

b) Crystallization is avoided by adding additives

c) An air purging system is used to maintain vacuum

d) All of the above

**Ans.** d)

5. Commercial multi-effect absorption systems:

a) Yield higher COPs

b) Yield higher refrigeration temperatures

c) Require lower heat source temperatures

d) Require higher heat source temperatures

**Ans.** a) and d)

6. In water-lithium bromide systems:

a) The required heat source temperature should be higher than minimum heat generation temperature

b) The required heat source temperature decreases as cooling water temperature increases

c) The required heat source temperature is higher for air cooled condensers, compared to water cooled condensers

d) All of the above

**Ans.** a) and c)

7. In commercial water-lithium bromide systems, the system capacity is regulated by:

a) Controlling the weak solution flow rate to generator

b) Controlling the flow rate of chilled water to evaporator

c) Controlling the temperature of heating fluid to generator

d) All of the above

**Ans.** a) and c)

8. A single stage vapour absorption refrigeration system based on H<sub>2</sub>O-LiBr has a refrigeration capacity of 300 kW. The system operates at an evaporator temperature of 5 °C (P<sub>sat</sub>=8.72 mbar) and a condensing temperature of 50 °C (P<sub>sat</sub>=123.3 mbar). The exit temperatures of absorber and generator are 40 °C and 110 °C respectively. The concentration of solution at the exit of absorber and generator are 0.578 and 0.66, respectively. Assume 100 percent effectiveness for the solution heat exchanger, exit condition of refrigerant at evaporator and condenser to be saturated and the condition of the solution at the exit of absorber and generator to be at equilibrium. Enthalpy of strong solution at the inlet to the absorber may be obtained from the equilibrium solution data.

Find:

a) The mass flow rates of refrigerant, weak and strong solutions

b) Heat transfer rates at the absorber, evaporator, condenser, generator and solution heat exchanger

c) System COP and second law efficiency, and

d) Solution pump work (density of solution = 1200 kg/m<sup>3</sup>).

Given:

Refrigeration capacity : 300 kW

Evaporator temperature : 5 °C

Condenser temperature : 50 °C

Absorber temperature : 40 °C

Generator temperature : 110 °C

Weak solution concentration,ξ<sub>WS</sub> : 0.578

Strong solution concentration, ξ<sub>SS</sub> : 0.66

Effectiveness of solution HX, ε<sub>HX</sub> : 1.0

Density of solution,ρ<sub>sol</sub> : 1200 kg/m<sup>3</sup>

Refrigerant exit at evaporator & condenser : Saturated

Solution at the exit of absorber & generator : Equilibrium

Referring to Fig.15.5;

Assuming the refrigerant vapour at the exit of generator to be in equilibrium with the strong solution leaving the generator

<figure class="fig eq" id="eq-15-19-01"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-19-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

From the definition of effectiveness of solution HX;

<figure class="fig eq" id="eq-15-19-02"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-19-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

From the above equation, the following property data at various points are obtained using refrigerant property charts and water – LiBr solution property charts

| State point | Temperature (°C) | Pressure (mbar) | Mass fraction, ξ | Enthalpy (kJ/kg) |
|---|---|---|---|---|
| 1 | 110 | 123.3 | - | 2708 |
| 2 | 50 | 123.3 | - | 209 |
| 3 | 5 | 8.72 | - | 209 |
| 4 | 5 | 8.72 | - | 2510 |
| 5 | 40 | 8.72 | 0.578 | -154 |
| 6 | 40 | 123.3 | 0.578 | -154 |
| 7 | - | 123.3 | 0.578 | -37.5 |
| 8 | 110 | 123.3 | 0.66 | -13 |
| 9 | 40 | 123.3 | 0.66 | -146 |
| 10 | 40 | 8.72 | 0.66 | -146 |

The enthalpy of superheated water vapour (h<sub>v</sub>) may be obtained by using the equation:

h<sub>v</sub> = 2501 + 1.88 t, where h<sub>v</sub> is in kJ/kg and t is in °C.

Enthalpy of weak solution at the exit of solution HX is obtained from the energy balance equation:m<sub>WS</sub>(h<sub>7</sub>-h<sub>6</sub>) = m<sub>SS</sub>(h<sub>8</sub>-h<sub>9</sub>) ⇒ h<sub>7</sub> = h<sub>6</sub>+m<sub>SS</sub>(h<sub>8</sub>-h<sub>9</sub>)/m<sub>WS</sub> = -37.5 kJ/kg

a) Required mass flow rate of refrigerant, m = Q<sub>e</sub>/(h<sub>4</sub>-h<sub>3</sub>) = 0.1304 kg/s (Ans.)

<figure class="fig eq" id="eq-15-20-01"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-20-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

∴mass flow rate of strong solution, m<sub>SS</sub> = λm = 0.9193 kg/s (Ans.)

mass flow rate of weak solution, m<sub>WS</sub> = (λ+1)m = 1.05 kg/s (Ans.)

b) Heat transfer rates at various components:

Evaporator: Qe = 300 kW (input data)

Absorber: From energy balance:

<figure class="fig eq" id="eq-15-20-02"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-20-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Generator: From energy balance:

<figure class="fig eq" id="eq-15-21-01"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-21-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Condenser: From energy balance:

<figure class="fig eq" id="eq-15-21-02"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-21-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Solution heat exchanger: From energy balance:

<figure class="fig eq" id="eq-15-21-03"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-21-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

c) System COP (neglecting pump work) = Q<sub>e</sub>/Q<sub>g</sub> = 0.7884 (Ans.)

<figure class="fig eq" id="eq-15-21-04"><img src="content/class-hvac/general/rac-iitkgp/ch-15/eq-15-21-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

d) Solution pump work (assuming the solution to be incompressible)

W<sub>P</sub> = v<sub>sol</sub>(P<sub>6</sub>-P<sub>5</sub>) = (P<sub>6</sub>-P<sub>5</sub>)/ρ<sub>sol</sub> = (123.3-8.72)*10<sup>-1</sup>/1200 = 0.0095 kW (Ans.)

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 15. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://archive.nptel.ac.in/courses/112/105/112105129).*
