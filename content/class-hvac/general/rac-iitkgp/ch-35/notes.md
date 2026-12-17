# Lesson 35 · Cooling and Heating Load Calculations – Estimation of Required Cooling/Heating Capacities

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 42 · Cooling and Heating Load Calculations (contd.)
youtube: https://www.youtube.com/watch?v=2Z3Q32CG9xQ
channel: nptelhrd
note: Lecture 42 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions. The video course teaches cooling and heating loads over Lectures 39–42 ([Lecture 39](https://www.youtube.com/watch?v=Dj8ATzgrxyA), [Lecture 40](https://www.youtube.com/watch?v=-qklYqy0mQA), [Lecture 41](https://www.youtube.com/watch?v=rdlAbd5_8aA), [Lecture 42](https://www.youtube.com/watch?v=2Z3Q32CG9xQ)), and its split of topics is not the same as these lessons, so use the neighbouring lectures too.
```

## 35.1 Introduction

As mentioned in an earlier chapter, heating and cooling load calculations are carried out to estimate the required capacity of heating and cooling systems, which can maintain the required conditions in the conditioned space. To estimate the required cooling or heating capacities, one has to have information regarding the design indoor and outdoor conditions, specifications of the building, specifications of the conditioned space (such as the occupancy, activity level, various appliances and equipment used etc.) and any special requirements of the particular application. For comfort applications, the required indoor conditions are fixed by the criterion of thermal comfort, while for industrial or commercial applications the required indoor conditions are fixed by the particular processes being performed or the products being stored. As discussed in an earlier chapter, the design outdoor conditions are chosen based on design dry bulb and coincident wet bulb temperatures for peak summer or winter months for cooling and heating load calculations, respectively.

## 35.2 Heating versus cooling load calculations

As the name implies, heating load calculations are carried out to estimate the heat loss from the building in winter so as to arrive at required heating capacities. Normally during winter months the peak heating load occurs before sunrise and the outdoor conditions do not vary significantly throughout the winter season. In addition, internal heat sources such as occupants or appliances are beneficial as they compensate some of the heat losses. As a result, normally, the heat load calculations are carried out assuming steady state conditions (no solar radiation and steady outdoor conditions) and neglecting internal heat sources. This is a simple but conservative approach that leads to slight overestimation of the heating capacity. For more accurate estimation of heating loads, one has to take into the thermal capacity of the walls and internal heat sources, which makes the problem more complicated.

For estimating cooling loads, one has to consider the unsteady state processes, as the peak cooling load occurs during the day time and the outside conditions also vary significantly throughout the day due to solar radiation. In addition, all internal sources add on to the cooling loads and neglecting them would lead to underestimation of the required cooling capacity and the possibility of not being able to maintain the required indoor conditions. Thus cooling load calculations are inherently more complicated as it involves solving unsteady equations with unsteady boundary conditions and internal heat sources.

For any building there exists a balance point at which the solar radiation (Q<sub>solar</sub>) and internal heat generation rate (Q<sub>int</sub>) exactly balance the heat losses from the building. Thus from sensible heat balance equation, at balanced condition:

<figure class="fig eq" id="eq-35-03-01"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-03-01.png" alt="Equation: (Qsolar + Qint)sensible =UA(Tin − Tout) (35.1)" loading="lazy"></figure>

where UA is the product of overall heat transfer coefficient and heat transfer area of the building, T<sub>in</sub> is the required indoor temperature and T<sub>out</sub> is the outdoor temperature.

From the above equation, the outside temperature at balanced condition (T<sub>out,bal</sub>) is given by:

<figure class="fig eq" id="eq-35-03-02"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-03-02.png" alt="Equation: (Q + Q ) Tout,bal =Tin − solar int sensible (35.2) UA" loading="lazy"></figure>

If the outdoor temperature is greater than the balanced outdoor temperature given by the above equation, i.e., when T<sub>out</sub> > T<sub>out,bal</sub>, then there is a need for cooling the building. On the other hand, when the outdoor temperature is less than the balanced outdoor temperature, i.e., when T<sub>out</sub> < T<sub>out,bal</sub>, then there is a need for heating the building. When the outdoor temperature exactly equals the balanced outdoor temperature, i.e., when T<sub>out</sub> = T<sub>out,bal</sub>, then there is no need for either cooling or heating the building For residential buildings (with fewer internal heat sources), the balanced outdoor temperature may vary from 10 to 18 °C. As discussed before, this means that if the balanced outdoor temperature is 18 °C, then a cooling system is required when the outdoor temperature exceeds 18 °C. This implies that buildings need cooling not only during summer but also during spring and fall as well. If the building is well insulated (small UA) and/or internal loads are high, then from the energy balance equation (35.2), the balanced outdoor temperature will reduce leading to extended cooling season and shortened heating season. Thus a smaller balanced outdoor temperature implies higher cooling requirements and smaller heating requirements, and vice versa. For commercial buildings with large internal loads and relatively smaller heat transfer areas, the balanced outdoor temperature can be as low as 2 °C, implying a lengthy cooling season and a small heating season. If there are no internal heat sources and if the solar radiation is negligible, then from the heat balance equation, T<sub>out,bal</sub> = T<sub>in</sub>, this implies that if the outside temperature exceeds the required inside temperature (say, 25 °C for comfort) then there is a need for cooling otherwise there is a need for heating. Thus depending upon the specific conditions of the building, the need for either cooling system or a heating system depends. This also implies a need for optimizing the building insulation depending upon outdoor conditions and building heat generation so that one can use during certain periods free cooling provided by the environment without using any external cooling system.

## 35.3 Methods of estimating cooling and heating loads

Generally, heating and cooling load calculations involve a systematic, stepwise procedure, using which one can arrive at the required system capacity by taking into account all the building energy flows. In practice, a variety of methods ranging from simple rules-of-thumb to complex Transfer Function Methods are used in practice to arrive at the building loads. For example, typical rules-of-thumb methods for cooling loads specify the required cooling capacity based on the floor area or occupancy. Table 35.1 shows typical data on required cooling capacities based on the floor area or application. Such rules-of-thumb are useful in preliminary estimation of the equipment size and cost. The main conceptual drawback of rules-of-thumb methods is the presumption that the building design will not make any difference. Thus the rules for a badly designed building are typically the same as for a good design.

| Sl.no | Application | Required cooling capacity (TR) for 1000 ft<sup>2</sup> of floor area |
|---|---|---|
| 1. | Office buildings: External zones Internal zones | 25% glass: 3.5 TR 50% glass: 4.5 TR 75% glass: 5.0 TR 2.8 TR |
| 2. | Computer rooms | 6.0 – 12.0 TR |
| 3. | Hotels Bedrooms Restaurants | Single room: 0.6 TR per room Double room: 1.0 TR per room 5.0 - 9.0 TR |
| 4. | Department stores Basement & ground floors Upper floors | 4.5 – 5.0 TR 3.5 – 4.5 TR |
| 5. | Shops | 5.0 TR |
| 6. | Banks | 4.5 – 5.5 TR |
| 7. | Theatres & Auditoriums | 0.07 TR per seat |

*Table 35.1: Required cooling capacities for various applications based on rules-of-thumb (Croome and Roberts, 1981)*

<aside class="side-note"><b>ASHRAE Handbook companion:</b> The nonresidential load calculation is in Fundamentals Ch 18, <a href="#/hvac/ashrae-companion/ch-18">Nonresidential Cooling and Heating Load Calculations</a>: our own notes in the Handbook's order, with your Handbook PDF's pages for it beside them.</aside>

More accurate load estimation methods involve a combination of analytical methods and empirical results obtained from actual data, for example the use of Cooling Load Temperature Difference (CLTD) for estimating fabric heat gain and the use of Solar Heat Gain Factor (SHGF) for estimating heat transfer through fenestration. These methods are very widely used by air conditioning engineers as they yield reasonably accurate results and estimations can be carried out manually in a relatively short time. Over the years, more accurate methods that require the use of computers have been developed for estimating cooling loads, e.g. the Transfer Function Method (TFM). Since these methods are expensive and time consuming they are generally used for estimating cooling loads of large commercial or institutional buildings. ASHRAE suggests different methods for estimating cooling and heating loads based on applications, such as for residences, for commercial buildings etc.

## 35.4 Cooling load calculations

As mentioned before, load calculations involve a systematic and stepwise procedure that takes into account all the relevant building energy flows. The cooling load experienced by a building varies in magnitude from zero (no cooling required) to a maximum value. The design cooling load is a load near the maximum magnitude, but is not normally the maximum. Design cooling load takes into account all the loads experienced by a building under a specific set of assumed conditions.

The assumptions behind design cooling load are as follows:

1. Design outside conditions are selected from a long-term statistical database. The conditions will not necessarily represent any actual year, but are representative of the location of the building. Design data for outside conditions for various locations of the world have been collected and are available in tabular form in various handbooks.

2. The load on the building due to solar radiation is estimated for clear sky conditions.

3. The building occupancy is assumed to be at full design capacity.

4. All building equipment and appliances are considered to be operating at a reasonably representative capacity.

The total building cooling load consists of heat transferred through the building envelope (walls, roof, floor, windows, doors etc.) and heat generated by occupants, equipment, and lights. The load due to heat transfer through the envelope is called as external load, while all other loads are called as internal loads. The percentage of external versus internal load varies with building type, site climate, and building design. The total cooling load on any building consists of both sensible as well as latent load components. The sensible load affects dry bulb temperature, while the latent load affects the moisture content of the conditioned space.

Buildings may be classified as externally loaded and internally loaded. In externally loaded buildings the cooling load on the building is mainly due to heat transfer between the surroundings and the internal conditioned space. Since the surrounding conditions are highly variable in any given day, the cooling load of an externally loaded building varies widely. In internally loaded buildings the cooling load is mainly due to internal heat generating sources such as occupants or appliances or processes. In general the heat generation due to internal heat sources may remain fairly constant, and since the heat transfer from the variable surroundings is much less compared to the internal heat sources, the cooling load of an internally loaded building remains fairly constant. Obviously from energy efficiency and economics points of view, the system design strategy for an externally loaded building should be different from an internally loaded building. Hence, prior knowledge of whether the building is externally loaded or internally loaded is essential for effective system design.

As mentioned before, the total cooling load on a building consists of external as well as internal loads. The external loads consist of heat transfer by conduction through the building walls, roof, floor, doors etc, heat transfer by radiation through fenestration such as windows and skylights. All these are sensible heat transfers. In addition to these the external load also consists of heat transfer due to infiltration, which consists of both sensible as well as latent components. The heat transfer due to ventilation is not a load on the building but a load on the system. The various internal loads consist of sensible and latent heat transfer due to occupants, products, processes and appliances, sensible heat transfer due to lighting and other equipment. Figure 35.1 shows various components that constitute the cooling load

<figure class="fig" id="fig-35-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-35/fig-35-01.png" alt="Fig.35.1: Various cooling load components" loading="lazy">
<figcaption>Fig.35.1: Various cooling load components</figcaption>
</figure>

Estimation of cooling load involves estimation of each of the above components from the given data. In the present chapter, the cooling load calculations are carried out based on the CLTD/CLF method suggested by ASHRAE. For more advanced methods such as TFM, the reader should refer to ASHRAE and other handbooks.

### 35.4.1 Estimation of external loads

a) Heat transfer through opaque surfaces: This is a sensible heat transfer process. The heat transfer rate through opaque surfaces such as walls, roof, floor, doors etc. is given by:

<figure class="fig eq" id="eq-35-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-07-01.png" alt="Equation: Qopaque =U.A.CLTD (35.3)" loading="lazy"></figure>

where U is the overall heat transfer coefficient and A is the heat transfer area of the surface on the side of the conditioned space. CLTD is the cooling load temperature difference.

For sunlit surfaces, CLTD has to be obtained from the CLTD tables as discussed in the previous chapter. Adjustment to the values obtained from the table is needed if actual conditions are different from those based on which the CLTD tables are prepared.

For surfaces which are not sunlit or which have negligible thermal mass (such as doors), the CLTD value is simply equal to the temperature difference across the wall or roof. For example, for external doors the CLTD value is simply equal to the difference between the design outdoor and indoor dry bulb temperatures, T<sub>out</sub>-T<sub>in</sub>.

For interior air conditioned rooms surrounded by non-air conditioned spaces, the CLTD of the interior walls is equal to the temperature difference between the surrounding non-air conditioned space and the conditioned space. Obviously, if an air conditioned room is surrounded by other air conditioned rooms, with all of them at the same temperature, the CLTD values of the walls of the interior room will be zero.

Estimation of CLTD values of floor and roof with false ceiling could be tricky. For floors standing on ground, one has to use the temperature of the ground for estimating CLTD. However, the ground temperature depends on the location and varies with time. ASHRAE suggests suitable temperature difference values for estimating heat transfer through ground. If the floor stands on a basement or on the roof of another room, then the CLTD values for the floor are the temperature difference across the floor (i.e., difference between the temperature of the basement or room below and the conditioned space). This discussion also holds good for roofs which have non-air conditioned rooms above them. For sunlit roofs with false ceiling, the U value may be obtained by assuming the false ceiling to be an air space. However, the CLTD values obtained from the tables may not exactly fit the specific roof. Then one has to use his judgement and select suitable CLTD values.

b) Heat transfer through fenestration: Heat transfer through transparent surface such as a window, includes heat transfer by conduction due to temperature difference across the window and heat transfer due to solar radiation through the window. The heat transfer through the window by convection is calculated using Eq.(35.3), with CLTD being equal to the temperature difference across the window and A equal to the total area of the window. The heat transfer due to solar radiation through the window is given by:

<figure class="fig eq" id="eq-35-08-01"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-08-01.png" alt="Equation: Qtrans =Aunshaded.SHGFmax.SC.CLF (35.4)" loading="lazy"></figure>

where A<sub>unshaded</sub> is the area exposed to solar radiation, SHGF<sub>max</sub> and SC are the maximum Solar Heat Gain Factor and Shading Coefficient, respectively, and CLF is the Cooling Load Factor. As discussed in a previous chapter, the unshaded area has to be obtained from the dimensions of the external shade and solar geometry. SHGF<sub>max</sub> and SC are obtained from ASHRAE tables based on the orientation of the window, location, month of the year and the type of glass and internal shading device.

The Cooling Load Factor (CLF) accounts for the fact that all the radiant energy that enters the conditioned space at a particular time does not become a part of the cooling load<sup>1</sup> instantly. As solar radiation enters the conditioned space, only a negligible portion of it is absorbed by the air particles in the conditioned space instantaneously leading to a minute change in its temperature. Most of the radiation is first absorbed by the internal surfaces, which include ceiling, floor, internal walls, furniture etc. Due to the large but finite thermal capacity of the roof, floor, walls etc., their temperature increases slowly due to absorption of solar radiation. As the surface temperature increases, heat transfer takes place between these surfaces and the air in the conditioned space. Depending upon the thermal capacity of the wall and the outside temperature, some of the absorbed energy due to solar radiation may be conducted to the outer surface and may be lost to the outdoors. Only that fraction of the solar radiation that is transferred to the air in the conditioned space becomes a load on the building, the heat transferred to the outside is not a part of the cooling load. Thus it can be seen that the radiation heat transfer introduces a time lag and also a decrement factor depending upon the dynamic characteristics of the surfaces. Due to the time lag, the effect of radiation will be felt even when the source of radiation, in this case the sun is removed. The CLF values for various surfaces have been calculated as functions of solar time and orientation and are available in the form of tables in ASHRAE Handbooks. Table 35.2 gives typical CLF values for glass with interior shading.

| Solar Time, h | Direction the sunlit window is facing |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
|   | N | NE | E | SE | S | SW | W | NW | Horiz. |
| 6 | 0.73 | 0.56 | 0.47 | 0.30 | 0.09 | 0.07 | 0.06 | 0.07 | 0.12 |
| 7 | 0.66 | 0.76 | 0.72 | 0.57 | 0.16 | 0.11 | 0.09 | 0.11 | 0.27 |
| 8 | 0.65 | 0.74 | 0.80 | 0.74 | 0.23 | 0.14 | 0.11 | 0.14 | 0.44 |
| 9 | 0.73 | 0.58 | 0.76 | 0.81 | 0.38 | 0.16 | 0.13 | 0.17 | 0.59 |
| 10 | 0.80 | 0.37 | 0.62 | 0.79 | 0.58 | 0.19 | 0.15 | 0.19 | 0.72 |
| 11 | 0.86 | 0.29 | 0.41 | 0.68 | 0.75 | 0.22 | 0.16 | 0.20 | 0.81 |
| 12 | 0.89 | 0.27 | 0.27 | 0.49 | 0.83 | 0.38 | 0.17 | 0.21 | 0.85 |
| 13 | 0.89 | 0.26 | 0.26 | 0.33 | 0.80 | 0.59 | 0.31 | 0.22 | 0.85 |
| 14 | 0.86 | 0.24 | 0.24 | 0.28 | 0.68 | 0.75 | 0.53 | 0.30 | 0.81 |
| 15 | 0.82 | 0.22 | 0.22 | 0.25 | 0.50 | 0.83 | 0.72 | 0.52 | 0.71 |
| 16 | 0.75 | 0.20 | 0.20 | 0.22 | 0.35 | 0.81 | 0.82 | 0.73 | 0.58 |
| 17 | 0.78 | 0.16 | 0.16 | 0.18 | 0.27 | 0.69 | 0.81 | 0.82 | 0.42 |
| 18 | 0.91 | 0.12 | 0.12 | 0.13 | 0.19 | 0.45 | 0.61 | 0.69 | 0.25 |

*Table 35.2: Cooling Load Factor (CLF) for glass with interior shading and located in north latitudes (ASHRAE)*

*Our own notes on this topic: [Fundamentals Ch 18, Nonresidential Cooling and Heating Load Calculations](#/hvac/ashrae-companion/ch-18).*

c) Heat transfer due to infiltration: Heat transfer due to infiltration consists of both sensible as well as latent components. The sensible heat transfer rate due to infiltration is given by:

<sup>1</sup> At any point of time, cooling load may be equated to the heat transfer rate to the air in the conditioned space. If heat is transferred to the walls or other solid objects, then it does not become a part of the cooling load at that instant

<figure class="fig eq" id="eq-35-10-01"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-10-01.png" alt="Equation: Qs,inf =m. o cp,m(To − Ti)=V. o ρocp,m(To − Ti) (35.5)" loading="lazy"></figure>

where V<sup>.</sup> <sub>o</sub>is the infiltration rate ( in m<sup>3</sup>/s), ρ<sub>o</sub> and c<sub>p,m</sub> are the density and specific heat of the moist, infiltrated air, respectively. T<sub>o</sub> and T<sub>i</sub> are the outdoor and indoor dry bulb temperatures.

The latent heat transfer rate due to infiltration is given by:

<figure class="fig eq" id="eq-35-10-02"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-10-02.png" alt="Equation: Ql,inf =m. o hfg(Wo − Wi)=V. o ρohfg(Wo − Wi) (35.6)" loading="lazy"></figure>

where h<sub>fg</sub> is the latent heat of vaporization of water, W<sub>o</sub> and W<sub>i</sub> are the outdoor and indoor humidity ratio, respectively.

As discussed in an earlier chapter, the infiltration rate depends upon several factors such as the tightness of the building that includes the walls, windows, doors etc and the prevailing wind speed and direction. As mentioned before, the infiltration rate is obtained by using either the air change method or the crack method.

The infiltration rate by air change method is given by:

<figure class="fig eq" id="eq-35-10-03"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-10-03.png" alt="Equation: V. o =(ACH).V /3600 m3 /s (35.7)" loading="lazy"></figure>

where ACH is the number of air changes per hour and V is the gross volume of the conditioned space in m<sup>3</sup>. Normally the ACH value varies from 0.5 ACH for tight and well-sealed buildings to about 2.0 for loose and poorly sealed buildings. For modern buildings the ACH value may be as low as 0.2 ACH. Thus depending upon the age and condition of the building an appropriate ACH value has to be chose, using which the infiltration rate can be calculated.

The infiltration rate by the crack method is given by:

<figure class="fig eq" id="eq-35-10-04"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-10-04.png" alt="Equation: V. o =A.C.ΔPn m3 /s (35.8)" loading="lazy"></figure>

where A is the effective leakage area of the cracks, C is a flow coefficient which depends on the type of the crack and the nature of the flow in the crack, ΔP is the difference between outside and inside pressure (P<sub>o</sub>-P<sub>i</sub>) and n is an exponent whose value depends on the nature of the flow in the crack. The value of n varies between 0.4 to 1.0, i.e., 0.4 ≤ n ≤ 1.0. The pressure difference ΔP arises due to pressure difference due to the wind (ΔP<sub>wind</sub>), pressure difference due to the stack effect (ΔP<sub>stack</sub>) and pressure difference due to building pressurization (ΔP<sub>bld</sub>), i.e.,

<figure class="fig eq" id="eq-35-10-05"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-10-05.png" alt="Equation: ΔP=ΔPwind + ΔPstack + ΔPbld (35.9)" loading="lazy"></figure>

Semi-empirical expressions have been obtained for evaluating pressure difference due to wind and stack effects as functions of prevailing wind velocity and direction, inside and outside temperatures, building dimensions and geometry etc.

Representative values of infiltration rate for different types of windows, doors walls etc. have been measured and are available in tabular form in air conditioning design handbooks.

d) Miscellaneous external loads: In addition to the above loads, if the cooling coil has a positive by-pass factor (BPF > 0), then some amount of ventilation air directly enters the conditioned space, in which case it becomes a part of the building cooling load. The sensible and latent heat transfer rates due to the by-passed ventilation air can be calculated using equations (35.5) and (35.6) by replacing V<sup>.</sup> <sub>o</sub> with V<sup>.</sup> <sub>vent</sub> .BPF, where V<sup>.</sup> <sub>vent</sub>is the ventilation rate and BPF is the by-pass factor of the cooling coil.

In addition to this, sensible and latent heat transfer to the building also occurs due to heat transfer and air leakage in the supply ducts. A safety factor is usually provided to account for this depending upon the specific details of the supply air ducts.

If the supply duct consists of supply air fan with motor, then power input to the fan becomes a part of the external sensible load on the building. If the duct consists of the electric motor, which drives the fan, then the efficiency of the fan motor also must be taken into account while calculating the cooling load. Most of the times, the power input to the fan is not known a priori as the amount of supply air required is not known at this stage. To take this factor into account, initially it is assumed that the supply fan adds about 5% of the room sensible cooling load and cooling loads are then estimated. Then this value is corrected in the end when the actual fan selection is done.

### 35.4.2 Estimation of internal loads

The internal loads consist of load due to occupants, due to lighting, due to equipment and appliances and due to products stored or processes being performed in the conditioned space.

a) Load due to occupants: The internal cooling load due to occupants consists of both sensible and latent heat components. The rate at which the sensible and latent heat transfer take place depends mainly on the population and activity level of the occupants. Since a portion of the heat transferred by the occupants is in the form of radiation, a Cooling Load Factor (CLF) should be used similar to that used for radiation heat transfer through fenestration. Thus the sensible heat transfer to the conditioned space due to the occupants is given by the equation:

Q <sub>s</sub>, <sub>occupants</sub> =(No.of people).(Sensible heat gain /person).CLF (35.10)

Table 35.3 shows typical values of total heat gain from the occupants and also the sensible heat gain fraction as a function of activity in an air conditioned space. However, it should be noted that the fraction of the total heat gain that is sensible depends on the conditions of the indoor environment. If the conditioned space temperature is higher, then the fraction of total heat gain that is sensible decreases and the latent heat gain increases, and vice versa.

| Activity | Total heat gain, W | Sensible heat gain fraction |
|---|---|---|
| Sleeping | 70 | 0.75 |
| Seated, quiet | 100 | 0.60 |
| Standing | 150 | 0.50 |
| Walking @ 3.5 kmph | 305 | 0.35 |
| Office work | 150 | 0.55 |
| Teaching | 175 | 0.50 |
| Industrial work | 300 to 600 | 0.35 |

*Table 35.3: Total heat gain, sensible heat gain fraction from occupants*

The value of Cooling Load Factor (CLF) for occupants depends on the hours after the entry of the occupants into the conditioned space, the total hours spent in the conditioned space and type of the building. Values of CLF have been obtained for different types of buildings and have been tabulated in ASHRAE handbooks.

Since the latent heat gain from the occupants is instantaneous the CLF for latent heat gain is 1.0, thus the latent heat gain due to occupants is given by:

Q<sub>l,occupants</sub> =(No.of people).(Latent heat gain/person) (35.11)

b) Load due to lighting: Lighting adds sensible heat to the conditioned space. Since the heat transferred from the lighting system consists of both radiation and convection, a Cooling Load Factor is used to account for the time lag. Thus the cooling load due to lighting system is given by:

Qs,lighting=(Installed wattage)(Usage Factor)(Ballast factor)CLF(35.12)

The usage factor accounts for any lamps that are installed but are not switched on at the time at which load calculations are performed. The ballast factor takes into account the load imposed by ballasts used in fluorescent lights. A typical ballast factor value of 1.25 is taken for fluorescent lights, while it is equal to 1.0 for incandescent lamps. The values of CLF as a function of the number of hours after the lights are turned on, type of lighting fixtures and the hours of operation of the lights are available in the form of tables in ASHRAE handbooks.

c) Internal loads due to equipment and appliances: The equipment and appliances used in the conditioned space may add both sensible as well as latent loads to the conditioned space. Again, the sensible load may be in the form of radiation and/or convection. Thus the internal sensible load due to equipment and appliances is given by:

<figure class="fig eq" id="eq-35-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-13-01.png" alt="Equation: Qs,appliances =(Installed wattage).(Usage Factor).CLF (35.13)" loading="lazy"></figure>

The installed wattage and usage factor depend on the type of the appliance or equipment. The CLF values are available in the form of tables in ASHARE handbooks.

The latent load due to appliances is given by:

Q<sub>l,appliance</sub> =(Installed wattage).(Latent heat fraction) (35.11)

Table 35.4 shows typical load of various types of appliances.

| Appliance | Sensible load, W | Latent load, W | Total load, W |
|---|---|---|---|
| Coffee brewer, 0.5 gallons | 265 | 65 | 330 |
| Coffee warmer, 0.5 gallons | 71 | 27 | 98 |
| Toaster, 360 slic<sub>2</sub>es/h | 1500 | 382 | 1882 |
| Food warmer/m<sup>2</sup> plate area | 1150 | 1150 | 2300 |

*Table 35.4: Typical appliance load (C.P. Arora)*

For other equipment such as computers, printers etc, the load is in the form of sensible heat transfer and is estimated based on the rated power consumption. The CLF value for these equipment may be taken as 1.0 as the radiative heat transfer from these equipment is generally negligible due to smaller operating temperatures. When the equipment are run by electric motors which are also kept inside the conditioned space, then the efficiency of the electric motor must be taken into account. Though the estimation of cooling load due to appliance and equipment appears to be simple as given by the equations, a large amount of uncertainty is introduced on account of the usage factor and the difference between rated (nameplate) power consumption at full loads and actual power consumption at part loads. Estimation using nameplate power input may lead to overestimation of the loads, if the equipment operates at part load conditions most of the time.

If the conditioned space is used for storing products (e.g. cold storage) or for carrying out certain processes, then the sensible and latent heat released by these specific products and or the processes must be added to the internal cooling loads. The sensible and latent heat release rate of a wide variety of live and dead products commonly stored in cold storages are available in air conditioning and refrigeration handbooks. Using these tables, one can estimate the required cooling capacity of cold storages.

Thus using the above equations one can estimate the sensible (Q<sub>s,r</sub>), latent (Q<sub>l,r</sub>) and total cooling load (Q<sub>t,r</sub>) on the buildings. Since the load due to sunlit surfaces varies as a function of solar time, it is preferable to calculate the cooling loads at different solar times and choose the maximum load for estimating the system capacity. From the sensible and total cooling loads one can calculate the Room Sensible Heat Factor (RSHF) for the building. As discussed in an earlier chapter, from the RSHF value and the required indoor conditions one can draw the RSHF line on the psychrometric chart and fix the condition of the supply air.

## 35.5 Estimation of the cooling capacity of the system

In order to find the required cooling capacity of the system, one has to take into account the sensible and latent loads due to ventilation, leakage losses in the return air ducts and heat added due to return air fan (if any).

37.5.1. Load on the system due to ventilated air:

Figure 35.2 shows a schematic of an air conditioning system with the cooling coil, supply and return ducts, ventilation and fans. The cooling coil has a by-pass factor X. Then the cooling load on the coil due to sensible heat transfer of the ventilated air is given by:

<figure class="fig eq" id="eq-35-14-01"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-14-01.png" alt="Equation: Qs,vent =m. vent(1− X).cp,m(To − Ti)=V. vent ρo(1− X).cp,m(To − Ti) (35.12)" loading="lazy"></figure>

where m<sup>.</sup> <sub>vent</sub> and V<sup>.</sup> <sub>vent</sub> are the mass and volumetric flow rates of the ventilated air and X is the by-pass factor of the coil.

The latent heat load on the coil due to ventilation is given by:

<figure class="fig eq" id="eq-35-14-02"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-14-02.png" alt="Equation: Ql,vent =m. vent(1− X).hfg(Wo − Wi)=V. vent ρo(1− X).hfg(Wo − Wi) (35.13)" loading="lazy"></figure>

where W<sub>o</sub> and W<sub>i</sub> are the humidity ratios of the ambient and conditioned air, respectively and h<sub>fg</sub> is the latent heat of vapourization of water.

### 35.4.2 Load on the coil due to leakage in return air duct and due to return air fan

If there is leakage of air and heat from or to the return air duct, additional capacity has to be provided by the cooling coil to take care of this. The sensible heat transfer to the return duct due to heat transfer from the surroundings to the return duct depends on the surface area of the duct that is exposed to outside air (A<sub>exposed</sub>), amount of insulation (U<sub>ins</sub>) and temperature difference between outdoor air and return air, i.e.,

<figure class="fig eq" id="eq-35-14-03"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-14-03.png" alt="Equation: Qs,duct =Uins.Aexposed(To − Ti) (35.14)" loading="lazy"></figure>

The amount of sensible and latent heat transfer rates due to air leakage from or to the system depends on the effectiveness of the sealing provided and the condition of the outdoor air and return air. Since the load due to return air duct including the return air fan (Q<sub>return</sub> <sub>duct</sub>) are not known a priori an initial value (e.g. as a fraction of total building cooling load) is assumed and calculations are performed. This value is modified at the end by taking into account the actual leakage losses

<figure class="fig" id="fig-35-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-35/fig-35-02.png" alt="Fig.35.2: A typical summer air conditioning system with a cooling coil of non-zero by-pass factor" loading="lazy">
<figcaption>Fig.35.2: A typical summer air conditioning system with a cooling coil of non-zero by-pass factor</figcaption>
</figure>

and return fan power consumption.

Now the total sensible load on the coil (Q<sub>s,c</sub>) is obtained by summing up the total sensible load on the building (Q<sub>s,r</sub>), sensible load due to ventilation (Q<sub>s,vent</sub>) and sensible load due to return air duct and fan (Q<sub>s,retrun</sub> <sub>duct</sub>), that is:

<figure class="fig eq" id="eq-35-15-01"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-15-01.png" alt="Equation: Qs,c =Qs,r + Qs,vent + Qs,return duct (35.15)" loading="lazy"></figure>

Similarly the total latent load on the coil (Q<sub>l,c</sub>) is obtained by summing up the total latent load on the building (Q<sub>l.r</sub>), latent load due to ventilation (Q<sub>l,vent</sub>) and latent load due to return air duct and fan (Q<sub>l,retrun</sub> <sub>duct</sub>), that is:

<figure class="fig eq" id="eq-35-15-02"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-15-02.png" alt="Equation: Ql,c =Ql,r + Ql,vent + Ql,return duct (35.15)" loading="lazy"></figure>

Finally the required cooling capacity of the system which is equal to the total load on the coil is obtained from the equation:

<figure class="fig eq" id="eq-35-15-03"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-15-03.png" alt="Equation: Required cooling capacity,Qt,c =Qs,c + Ql,c (35.16)" loading="lazy"></figure>

One can also calculate the sensible heat factor for the coil (CSHF) and draw the process line on the psychrometric chart and find the required coil Apparatus Dew Point Temperature (coil ADP) from the above data as discussed in an earlier chapter.

As mentioned, the method discussed above is based on CLTD/CLF as suggested by ASHRAE. It can be seen that with the aid of suitable input data and building specifications one can manually estimate the cooling load on the building and the required cooling capacity of the system. A suitable safety factor is normally used in the end to account for uncertainties in occupants, equipment, external infiltration, external conditions etc. This relatively simple method offers reasonably accurate results for most of the buildings. However, it should be noted that the data available in ASHRAE handbooks (e.g. CLTD tables, SHGF tables) have been obtained for a specific set of conditions. Hence, any variation from these conditions introduces some amount of error. Though this is generally taken care by the safety factor (i.e., by selecting a slightly oversized cooling system), for more accurate results one has to resort actual building simulation taking into account on all relevant factors that affect the cooling load. However, this could be highly complex mathematically and hence time consuming and expensive. The additional cost and effort may be justified for large buildings with large amount of cooling loads, but may not be justified for small buildings. Thus depending upon the specific case one has to select suitable load calculation method.

## 35.6 Heating load calculations

As mentioned before, conventionally steady state conditions are assumed for estimating the building heating loads and the internal heat sources are neglected. Then the procedure for heating load calculations becomes fairly simple. One has to estimate only the sensible and latent heat losses from the building walls, roof, ground, windows, doors, due to infiltration and ventilation. Equations similar to those used for cooling load calculations are used with the difference that the CLTD values are simply replaced by the design temperature difference between the conditioned space and outdoors. Since a steady state is assumed, the required heating capacity of the system is equal to the total heat loss from the building. As already mentioned, by this method, the calculated heating system capacity will always be more than the actual required cooling capacity. However, the difference may not be very high as long as the internal heat generation is not very large (i.e., when the building is not internally loaded). However, when the internal heat generation rate is large and/or when the building has large thermal capacity with a possibility of storing solar energy during day time, then using more rigorous unsteady approach by taking the internal heat sources into account yields significantly small heating small capacities and hence low initial costs. Hence, once again depending on the specific case one has to select a suitable and economically justifiable method for estimating heating loads.

## Questions and answers

1. Which of the following statements are TRUE?

a) Steady state methods are justified in case of heating load calculations as the outside temperatures during winter are normally very low

b) Steady state methods are justified in case of heating load calculations as the peak load normally occurs before sunrise

c) Steady state methods are justified in case of heating load calculations as the outside temperature variation is normally low during winter months

d) Neglecting internal heat sources while calculating heating loads underestimates the required capacity

**Ans.** : b) and c)

2. Which of the following statements are TRUE?

a) An all year air conditioning system has to be switched from winter mode to summer mode as the outdoor temperature exceeds the outdoor temperature at balance point

b) An all year air conditioning system has to be switched from summer mode to winter mode as the outdoor temperature exceeds the outdoor temperature at balance point

c) The outdoor temperature at balance point increases as the amount of insulation increases

d) The outdoor temperature at balance point decreases as the amount of insulation increases

**Ans.** : a) and d)

3. Which of the following statements are TRUE?

a) Methods based on rules-of-thumb are not always useful as they are not based on practical systems

b) Methods based on rules-of-thumb are not always useful as they do not distinguish between a good building design and a bad building design

c) Methods based on Transfer Function Method are not always useful as they do not yield accurate results

d) Methods based on Transfer Function Method are not always useful as they are complex and time consuming

**Ans.** : b) and d)

4. Which of the following statements are TRUE?

a) An internally loaded building requires a system with variable cooling capacity

b) An externally loaded building requires a system with variable cooling capacity

c) An auditorium is a good example of an internally loaded building

d) A residence is a good example of an internally loaded building

**Ans.** : b) and d)

5. Which of the following statements are TRUE?

a) External loads consist of only sensible components, where as internal loads consist of both sensible and latent components

b) Both external and internal loads consist of sensible as well as latent components

c) Fabric heat gain consists of both sensible and latent components

d) Heat transfer due to occupancy consists of both sensible and latent components

**Ans.** : b) and d)

6. Which of the following statements are TRUE?

a) Cooling Load Factor is used for radiative component only

b) Cooling Load Factor is used for both radiative as well as convective components

c) The value of cooling load factor always lies between 0 and 1

d) The cooling load factor increases as the thermal capacity of the walls increase

**Ans.** : a) and c)

7. Which of the following statements are TRUE?

a) Infiltration load is a part of the building load

b) Infiltration load is not a part of the building load

c) Infiltration rate increases as the pressure difference across the building decreases

d) Infiltration rate is uncontrollable

**Ans.** : a)

8. Which of the following statements are TRUE?

a) Ventilation is to be considered while calculating load on the coil, not on buildings

b) Ventilation is to be considered while calculating load on the coil, not on buildings only when the by-pass factor of the cooling coil is zero

c) Ventilation is to be considered while calculating load on the coil, not on buildings only when the by-pass factor of the cooling coil is non-zero

d) Losses in supply duct are a part of the building load, while losses in return duct are a part of the coil load

**Ans.** : b) and d)

9. A building has a U-value of 0.5 W/m<sup>2</sup>.K and a total exposed surface area of 384 m<sup>2</sup>. The building is subjected to an external load (only sensible) of 2 kW and an internal load of 1.2 kW (sensible). If the required internal temperature is 25 °C, state whether a cooling system is required or a heating system is required when the external temperature is 3 °C. How the results will change, if the U-value of the building is reduced to 0.36 W/m.K?

**Ans.** : From energy balance,

Tout,bal =Tin − (Qsolar + Qint)sensible = 25 − (2 +1.2)x1000 = 8.33 °C UA 0.5x384

Since the outdoor temperature at balance point is greater than the external temperature (T<sub>ext</sub> < T<sub>out,bal</sub>);

the building requires heating (Ans.)

When the U-value of the building is reduced to 0.36 W/m.K, the new balanced outdoor temperature is given by:

Tout,bal =Tin − (Qsolar + Qint)sensible = 25 − (2 +1.2)x1000 = 1.85 °C UA 0.36x384

Since now the outdoor temperature at balance point is smaller than the external temperature (T<sub>ext</sub> > T<sub>out,bal</sub>);

the building now requires cooling (Ans.)

The above example shows that adding more insulation to a building extends the cooling season and reduces the heating season.

10. An air conditioned room that stands on a well ventilated basement measures 3 m wide, 3 m high and 6 m deep. One of the two 3 m walls faces west and contains a double glazed glass window of size 1.5 m by 1.5 m, mounted flush with the wall with no external shading. There are no heat gains through the walls other than the one facing west. Calculate the sensible, latent and total heat gains on the room, room sensible heat factor from the following information. What is the required cooling capacity? Inside conditions : 25 °C dry bulb, 50 percent RH Outside conditions : 43 °C dry bulb, 24 °C wet bulb U-value for wall : 1.78 W/m<sup>2</sup>.K U-value for roof : 1.316 W/m<sup>2</sup>.K U-value for floor : 1.2 W/m<sup>2</sup>.K Effective Temp. Difference (ETD) for wall: 25 °C Effective Temp. Difference (ETD) for roof: 30 °C U-value for glass ; 3.12 W/m<sup>2</sup>.K Solar Heat Gain (SHG) of glass ; 300 W/m<sup>2</sup> Internal Shading Coefficient (SC) of glass: 0.86

Occupancy : 4 (90 W sensible heat/person) (40 W latent heat/person) Lighting load : 33 W/m<sup>2</sup> of floor area Appliance load : 600 W (Sensible) + 300 W(latent) Infiltration : 0.5 Air Changes per Hour Barometric pressure : 101 kPa

**Ans.** : From psychrometric chart,

For the inside conditions of 25 °C dry bulb, 50 percent RH:

<figure class="fig eq" id="eq-35-20-01"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-20-01.png" alt="Equation: Wi = 9,9167 x 10-3 kgw/kgda" loading="lazy"></figure>

For the outside conditions of 43 °C dry bulb, 24 °C wet bulb:

<figure class="fig eq" id="eq-35-20-02"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-20-02.png" alt="Equation: Wo = 0.0107 kgw/kgda, density of dry air = 1.095 kg/m3" loading="lazy"></figure>

External loads:

a) Heat transfer rate through the walls: Since only west wall measuring 3m x 3m with a glass windows of 1.5m x 1.5m is exposed; the heat transfer rate through this wall is given by:

Q<sub>wall</sub> = U<sub>wall</sub>A<sub>wall</sub>ETD<sub>wall</sub> = 1.78 x (9-2.25) x 25 = 300.38 W (Sensible)

b) Heat transfer rate through roof:

<figure class="fig eq" id="eq-35-20-03"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-20-03.png" alt="Equation: Qroof = UroofAroofETDroof = 1.316 x 18 x 30 = 710.6 W (Sensible)" loading="lazy"></figure>

c) Heat transfer rate through floor: Since the room stands on a well-ventilated basement, we can assume the conditions in the basement to be same as that of the outside (i.e., 43 °C dry bulb and 24 °C wet bulb), since the floor is not exposed to solar radiation, the driving temperature difference for the roof is the temperature difference between the outdoor and indoor, hence:

<figure class="fig eq" id="eq-35-20-04"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-20-04.png" alt="Equation: Qfloor = UfloorAfloorETDfloor = 1.2 x 18 x 18 = 388.8 W (Sensible)" loading="lazy"></figure>

d) Heat transfer rate through glass: This consists of the radiative as well as conductive components. Since no information is available on the value of CLF, it is taken as 1.0. Hence the total heat transfer rate through the glass window is given by:

Q<sub>glass</sub> = A<sub>glass</sub> [U<sub>glass</sub>(T<sub>o</sub>−T<sub>i</sub>)+SHGF<sub>max</sub>SC] = 2.25[3.12 x 18 + 300 x 0.86] = 706.9 W

(Sensible)

e) Heat transfer due to infiltration: The infiltration rate is 0.5 ACH, converting this into mass flow rate, the infiltration rate in kg/s is given by:

m<sub>inf</sub> = density of air x (ACH x volume of the room)/3600 = 1.095 x (0.5 x 3x3x6)/3600

<figure class="fig eq" id="eq-35-20-05"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-20-05.png" alt="Equation: minf = 8.2125 x 10-3 kg/s" loading="lazy"></figure>

Sensible heat transfer rate due to infiltration,Q<sub>s,inf;</sub>

Q<sub>s,inf</sub> = m<sub>inf</sub>c<sub>pm</sub>(T<sub>o</sub>−T<sub>i</sub>) = 8.2125 x 10<sup>-3</sup> x 1021.6 x (43 – 25) = 151 W (Sensible)

Latent heat transfer rate due to infiltration, Q<sub>l,inf</sub>:

Q<sub>l,inf</sub> = m<sub>inf</sub>h<sub>fg</sub>(W<sub>o</sub>−W<sub>i</sub>) = 8.8125x10<sup>-3</sup> x 2501x10<sup>3</sup>(0.0107−0.0099)=16.4 W (sensible)

Internal loads:

a) Load due to occupants: The sensible and latent load due to occupants are:

<figure class="fig eq" id="eq-35-21-01"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-21-01.png" alt="Equation: Qs,occ = no.of occupants x SHG = 4 x 90 = 360 W Ql,occ = no.of occupants x LHG = 4 x 40 = 160 W" loading="lazy"></figure>

b) Load due to lighting: Assuming a CLF value of 1.0, the load due to lighting is:

<figure class="fig eq" id="eq-35-21-02"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-21-02.png" alt="Equation: Qlights = 33 x floor area = 33 x 18 = 594 W (Sensible)" loading="lazy"></figure>

c) Load due to appliance:

<figure class="fig eq" id="eq-35-21-03"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-21-03.png" alt="Equation: Qs,app = 600 W (Sensible) Ql,app = 300 W (Latent)" loading="lazy"></figure>

Total sensible and latent loads are obtained by summing-up all the sensible and latent load components (both external as well as internal) as:

Q<sub>s,total</sub> = 300.38+710.6+388.8+706.9+151+360+594+600 = 3811.68 W (Ans.)

<figure class="fig eq" id="eq-35-21-04"><img src="content/class-hvac/general/rac-iitkgp/ch-35/eq-35-21-04.png" alt="Equation: Ql,total = 16.4+160+300 = 476.4 W (Ans.)" loading="lazy"></figure>

Total load on the building is:

Q<sub>total</sub> = Q<sub>s,total</sub> + Q<sub>l,total</sub> = 3811.68 + 476.4 = 4288.08 W (Ans.)

Room Sensible Heat Factor (RSHF) is given by:

RSHF = Q<sub>s,total</sub>/Q<sub>total</sub> = 3811.68/4288.08 = 0.889 (Ans.)

To calculate the required cooling capacity, one has to know the losses in return air ducts. Ventilation may be neglected as the infiltration can take care of the small ventilation requirement. Hence using a safety factor of 1.25, the required cooling capacity is:

Required cooling capacity = 4288.08 x 1.25 = 5360.1 W ≈ 1.5 TR (Ans.)

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 35. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://nptel.ac.in/courses/112105129?tab=lessons).*
