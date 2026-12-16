# Lesson 28 · Psychrometric Processes

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 35 · Psychrometric Processes
youtube: https://www.youtube.com/watch?v=rsWy68JwfQM
channel: nptelhrd
note: Lecture 35 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions.
```

## 28.1 Introduction

In the design and analysis of air conditioning plants, the fundamental requirement is to identify the various processes being performed on air. Once identified, the processes can be analyzed by applying the laws of conservation of mass and energy. All these processes can be plotted easily on a psychrometric chart. This is very useful for quick visualization and also for identifying the changes taking place in important properties such as temperature, humidity ratio, enthalpy etc. The important processes that air undergoes in a typical air conditioning plant are discussed below.

## 28.2 Important psychrometric processes

a) Sensible cooling:

During this process, the moisture content of air remains constant but its temperature decreases as it flows over a cooling coil. For moisture content to remain constant, the surface of the cooling coil should be dry and its surface temperature should be greater than the dew point temperature of air. If the cooling coil is 100% effective, then the exit temperature of air will be equal to the coil temperature. However, in practice, the exit air temperature will be higher than the cooling coil temperature. Figure 28.1 shows the sensible cooling process O-A on a psychrometric chart. The heat transfer rate during this process is given by:

<figure class="fig" id="fig-28-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-28/fig-28-01.png" alt="Fig.28.1: Sensible cooling process O-A on psychrometric chart" loading="lazy">
<figcaption>Fig.28.1: Sensible cooling process O-A on psychrometric chart</figcaption>
</figure>

b) Sensible heating (Process O-B):

During this process, the moisture content of air remains constant and its temperature increases as it flows over a heating coil. The heat transfer rate during this process is given by:

<figure class="fig eq" id="eq-28-03-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-03-01.png" alt="Equation: Qh = ma(hB −hO) = macpm(TB − TO) (28.2)" loading="lazy"></figure>

where c<sub>pm</sub> is the humid specific heat (≈1.0216 kJ/kg dry air) and m<sub>a</sub> is the mass flow rate of dry air (kg/s). Figure 28.2 shows the sensible heating process on a psychrometric chart.

<figure class="fig" id="fig-28-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-28/fig-28-02.png" alt="Fig.28.2: Sensible heating process on psychrometric chart" loading="lazy">
<figcaption>Fig.28.2: Sensible heating process on psychrometric chart</figcaption>
</figure>

c) Cooling and dehumidification (Process O-C):

When moist air is cooled below its dew-point by bringing it in contact with a cold surface as shown in Fig.28.3, some of the water vapor in the air condenses and leaves the air stream as liquid, as a result both the temperature and humidity ratio of air decreases as shown. This is the process air undergoes in a typical air conditioning system. Although the actual process path will vary depending upon the type of cold surface, the surface temperature, and flow conditions, for simplicity the process line is assumed to be a straight line. The heat and mass transfer rates can be expressed in terms of the initial and final conditions by applying the conservation of mass and conservation of energy equations as given below:

By applying mass balance for the water:

<figure class="fig eq" id="eq-28-04-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-04-01.png" alt="Equation: ma.wO = ma.wC + mw (28.3)" loading="lazy"></figure>

<figure class="fig" id="fig-28-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-28/fig-28-03.png" alt="Fig.28.3: Cooling and dehumidification process (O-C)" loading="lazy">
<figcaption>Fig.28.3: Cooling and dehumidification process (O-C)</figcaption>
</figure>

By applying energy balance:

<figure class="fig eq" id="eq-28-05-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-05-01.png" alt="Equation: ma.hO = Qt + mw.hw + ma.hC (28.4)" loading="lazy"></figure>

from the above two equations, the load on the cooling coil, Q<sub>t</sub> is given by:

<figure class="fig eq" id="eq-28-05-02"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-05-02.png" alt="Equation: Qt = ma(hO −hC)−ma(wO − wC)hw (28.5)" loading="lazy"></figure>

the 2<sup>nd</sup> term on the RHS of the above equation is normally small compared to the other terms, so it can be neglected. Hence,

<figure class="fig eq" id="eq-28-05-03"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-05-03.png" alt="Equation: Qt = ma(hO −hC) (28.6)" loading="lazy"></figure>

It can be observed that the cooling and de-humidification process involves both latent and sensible heat transfer processes, hence, the total, latent and sensible heat transfer rates (Q<sub>t</sub>, Q<sub>l</sub> and Q<sub>s</sub>) can be written as:

<figure class="fig eq" id="eq-28-05-04"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-05-04.png" alt="Equation: Qt = Ql + Qs where Ql = ma(hO −hw) = ma.hfg(wO − wC) (28.7) Qs = ma(hw −hC) = ma.cpm(TO − TC)" loading="lazy"></figure>

By separating the total heat transfer rate from the cooling coil into sensible and latent heat transfer rates, a useful parameter called Sensible Heat Factor (SHF) is defined. SHF is defined as the ratio of sensible to total heat transfer rate, i.e.,

<figure class="fig eq" id="eq-28-05-05"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-05-05.png" alt="Equation: SHF = Qs /Qt = Qs /(Qs +Ql) (28.8)" loading="lazy"></figure>

From the above equation, one can deduce that a SHF of 1.0 corresponds to no latent heat transfer and a SHF of 0 corresponds to no sensible heat transfer. A SHF of 0.75 to 0.80 is quite common in air conditioning systems in a normal dry-climate. A lower value of SHF, say 0.6, implies a high latent heat load such as that occurs in a humid climate.

From Fig.28.3, it can be seen that the slope of the process line O-C is given by:

<figure class="fig eq" id="eq-28-06-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-06-01.png" alt="Equation: Δw tan c = (28.9) ΔT" loading="lazy"></figure>

From the definition of SHF,

<figure class="fig eq" id="eq-28-06-02"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-06-02.png" alt="Equation: 1−SHF = Ql = mahfgΔw = 2501Δw = 2451Δw (28.10) SHF Qs macpmΔT 1.0216ΔT ΔT" loading="lazy"></figure>

From the above equations, we can write the slope as:

<figure class="fig eq" id="eq-28-06-03"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-06-03.png" alt="Equation: 1 ⎛1−SHF⎞ tan c = ⎜ ⎟ (28.11) 2451⎝ SHF ⎠" loading="lazy"></figure>

Thus we can see that the slope of the cooling and de-humidification line is purely a function of the sensible heat factor, SHF. Hence, we can draw the cooling and de-humidification line on psychrometric chart if the initial state and the SHF are known. In some standard psychrometric charts, a protractor with different values of SHF is provided. The process line is drawn through the initial state point and in parallel to the given SHF line from the protractor as shown in Fig.28.4.

<figure class="fig" id="fig-28-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-28/fig-28-04.png" alt="Fig.28.4: A psychrometric chart with protractor for SHF lines" loading="lazy">
<figcaption>Fig.28.4: A psychrometric chart with protractor for SHF lines</figcaption>
</figure>

In Fig.28.3, the temperature T<sub>s</sub> is the effective surface temperature of the cooling coil, and is known as apparatus dew-point (ADP) temperature. In an ideal situation, when all the air comes in perfect contact with the cooling coil surface, then the exit temperature of air will be same as ADP of the coil. However, in actual case the exit temperature of air will always be greater than the apparatus dew-point temperature due to boundary layer development as air flows over the cooling coil surface and also due to temperature variation along the fins etc. Hence, we can define a by-pass factor (BPF) as:

<figure class="fig eq" id="eq-28-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-07-01.png" alt="Equation: BPF = TC − TS (28.12) TO − TS" loading="lazy"></figure>

It can be easily seen that, higher the by-pass factor larger will be the difference between air outlet temperature and the cooling coil temperature. When BPF is 1.0, all the air by-passes the coil and there will not be any cooling or de-humidification. In practice, the by-pass factor can be increased by increasing the number of rows in a cooling coil or by decreasing the air velocity or by reducing the fin pitch.

Alternatively, a contact factor(CF) can be defined which is given by:

<figure class="fig eq" id="eq-28-07-02"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-07-02.png" alt="Equation: CF = 1−BPF (28.13)" loading="lazy"></figure>

d) Heating and Humidification (Process O-D):

During winter it is essential to heat and humidify the room air for comfort. As shown in Fig.28.5., this is normally done by first sensibly heating the air and then adding water vapour to the air stream through steam nozzles as shown in the figure.

<figure class="fig" id="fig-28-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-28/fig-28-05.png" alt="Fig.28.5: Heating and humidification process" loading="lazy">
<figcaption>Fig.28.5: Heating and humidification process</figcaption>
</figure>

Mass balance of water vapor for the control volume yields the rate at which steam has to be added, i.e., m<sub>w</sub>:

<figure class="fig eq" id="eq-28-07-03"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-07-03.png" alt="Equation: mw = ma(wD − wO) (28.14)" loading="lazy"></figure>

where m<sub>a</sub> is the mass flow rate of dry air.

From energy balance:

<figure class="fig eq" id="eq-28-08-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-08-01.png" alt="Equation: Qh = ma(hD −hO) −mwhw (28.15)" loading="lazy"></figure>

where Q<sub>h</sub> is the heat supplied through the heating coil and h<sub>w</sub> is the enthalpy of steam.

Since this process also involves simultaneous heat and mass transfer, we can define a sensible heat factor for the process in a way similar to that of a coolind and dehumidification process.

e) Cooling & humidification (Process O-E):

As the name implies, during this process, the air temperature drops and its humidity increases. This process is shown in Fig.28.6. As shown in the figure, this can be achieved by spraying cool water in the air stream. The temperature of water should be lower than the dry-bulb temperature of air but higher than its dew-point temperature to avoid condensation (T<sub>DPT</sub> < T<sub>w</sub> < T<sub>O</sub>).

<figure class="fig" id="fig-28-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-28/fig-28-06.png" alt="Fig.28.6: Cooling and humdification process" loading="lazy">
<figcaption>Fig.28.6: Cooling and humdification process</figcaption>
</figure>

m<sub>a</sub> m<sub>a</sub> w<sub>E</sub> T<sub>O</sub> T<sub>E</sub> w<sub>O</sub> w<sub>E</sub> w<sub>O</sub> h<sub>O</sub> h<sub>E</sub>


It can be seen that during this process there is sensible heat transfer from air to water and latent heat transfer from water to air. Hence, the total heat transfer depends upon the water temperature. If the temperature of the water sprayed is equal to the wet-bulb temperature of air, then the net transfer rate will be zero as the sensible heat transfer from air to water will be equal to latent heat transfer from water to air. If the water temperature is greater than WBT, then there will be a net heat transfer from water to air. If the water temperature is less than WBT, then the net heat transfer will be from air to water. Under a special case when the spray water is entirely recirculated and is neither heated nor cooled, the system is perfectly insulated and the make-up water is supplied at WBT, then at steady-state, the air undergoes an adiabatic saturation process, during which its WBT remains constant. This is the process of adiabatic saturation discussed in Chapter 27. The process of cooling and humidification is encountered in a wide variety of devices such as evaporative coolers, cooling towers etc.

f) Heating and de-humidification (Process O-F):

This process can be achieved by using a hygroscopic material, which absorbs or adsorbs the water vapor from the moisture. If this process is thermally isolated, then the enthalpy of air remains constant, as a result the temperature of air increases as its moisture content decreases as shown in Fig.28.7. This hygroscopic material can be a solid or a liquid. In general, the absorption of water by the hygroscopic material is an exothermic reaction, as a result heat is released during this process, which is transferred to air and the enthalpy of air increases.

<figure class="fig" id="fig-28-07">
<img src="content/class-hvac/general/rac-iitkgp/ch-28/fig-28-07.png" alt="Fig.28.7. Chemical de-humidification process" loading="lazy">
<figcaption>Fig.28.7. Chemical de-humidification process</figcaption>
</figure>

g) Mixing of air streams:

Mixing of air streams at different states is commonly encountered in many processes, including in air conditioning. Depending upon the state of the individual streams, the mixing process can take place with or without condensation of moisture.

i) Without condensation: Figure 28.8 shows an adiabatic mixing of two moist air streams during which no condensation of moisture takes place. As shown in the figure, when two air streams at state points 1 and 2 mix, the resulting mixture condition 3 can be obtained from mass and energy balance.

From the mass balance of dry air and water vapor:

<figure class="fig eq" id="eq-28-09-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-09-01.png" alt="Equation: ma,1w1 + ma,2w2 = ma,3w3 = (ma,1 + ma,2)w3 (28.16)" loading="lazy"></figure>

From energy balance:

<figure class="fig eq" id="eq-28-09-02"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-09-02.png" alt="Equation: ma,1h1 + ma,2h2 = ma,3h3 = (ma,1 + ma,2)h3 (28.17)" loading="lazy"></figure>

From the above equations, it can be observed that the final enthalpy and humidity ratio of mixture are weighted averages of inlet enthalpies and humidity ratios. A generally valid approximation is that the final temperature of the mixture is the weighted average of the inlet temperatures. With this approximation, the point on the psychrometric chart representing the mixture lies on a straight line connecting the two inlet states. Hence, the ratio of distances on the line, i.e., (1-3)/(2-3) is equal to the ratio of flow rates m<sub>a,2</sub>/m<sub>a,1</sub>. The resulting error (due to the assumption that the humid specific heats being constant) is usually less than 1 percent.

<figure class="fig" id="fig-28-08">
<img src="content/class-hvac/general/rac-iitkgp/ch-28/fig-28-08.png" alt="Fig.28.8. Mixing of two air streams without condensation" loading="lazy">
<figcaption>Fig.28.8. Mixing of two air streams without condensation</figcaption>
</figure>

ii) Mixing with condensation:

As shown in Fig.28.9, when very cold and dry air mixes with warm air at high relative humidity, the resulting mixture condition may lie in the two-phase region, as a result there will be condensation of water vapor and some amount of water will leave the system as liquid water. Due to this, the humidity ratio of the resulting mixture (point

3) will be less than that at point 4. Corresponding to this will be an increase in temperature of air due to the release of latent heat of condensation. This process rarely occurs in an air conditioning system, but this is the phenomenon which results in the formation of fog or frost (if the mixture temperature is below 0 °C). This happens in winter when the cold air near the earth mixes with the humid and warm air, which develops towards the evening or after rains.

<figure class="fig" id="fig-28-09">
<img src="content/class-hvac/general/rac-iitkgp/ch-28/fig-28-09.png" alt="Fig.28.9. Mixing of two air streams with condensation" loading="lazy">
<figcaption>Fig.28.9. Mixing of two air streams with condensation</figcaption>
</figure>

## 28.3 Air Washers

An air washer is a device for conditioning air. As shown in Fig.28.10, in an air washer air comes in direct contact with a spray of water and there will be an exchange of heat and mass (water vapour) between air and water. The outlet condition of air depends upon the temperature of water sprayed in the air washer. Hence, by controlling the water temperature externally, it is possible to control the outlet conditions of air, which then can be used for air conditioning purposes.

<figure class="fig" id="fig-28-10">
<img src="content/class-hvac/general/rac-iitkgp/ch-28/fig-28-10.png" alt="Fig.28.10: Air washer" loading="lazy">
<figcaption>Fig.28.10: Air washer</figcaption>
</figure>

Air in


In the air washer, the mean temperature of water droplets in contact with air decides the direction of heat and mass transfer. As a consequence of the 2<sup>nd</sup> law, the heat transfer between air and water droplets will be in the direction of decreasing temperature gradient. Similarly, the mass transfer will be in the direction of decreasing vapor pressure gradient. For example,

a) Cooling and dehumidification: t<sub>w</sub> < t<sub>DPT</sub>. Since the exit enthalpy of air is less than its inlet value, from energy balance it can be shown that there is a transfer of total energy from air to water. Hence to continue the process, water has to be externally cooled. Here both latent and sensible heat transfers are from air to water. This is shown by Process O-A in Fig.28.11.

b) Adiabatic saturation: t<sub>w</sub> = t<sub>WBT</sub>. Here the sensible heat transfer from air to water is exactly equal to latent heat transfer from water to air. Hence, no external cooling or heating of water is required. That is this is a case of pure water recirculation. This is shown by Process O-B in Fig.28.11. This the process that takes place in a perfectly insulated evaporative cooler.

c) Cooling and humidification: t<sub>DPT</sub> < t<sub>w</sub> < t<sub>WBT</sub>. Here the sensible heat transfer is from air to water and latent heat transfer is from water to air, but the total heat transfer is from air to water, hence, water has to be cooled externally. This is shown by Process O-C in Fig.28.11.

d) Cooling and humidification: t<sub>WBT</sub> < t<sub>w</sub> < t<sub>DBT</sub>. Here the sensible heat transfer is from air to water and latent heat transfer is from water to air, but the total heat transfer is from water to air, hence, water has to be heated externally. This is shown by Process O-D in Fig.28.11. This is the process that takes place in a cooling tower. The air stream extracts heat from the hot water coming from the condenser, and the cooled water is sent back to the condenser.

e) Heating and humidification: t<sub>w</sub> > t<sub>DBT</sub>. Here both sensible and latent heat transfers are from water to air, hence, water has to be heated externally. This is shown by Process O-E in Fig.28.11.

Thus, it can be seen that an air washer works as a year-round air conditioning system. Though air washer is a and extremely useful simple device, it is not commonly used for comfort air conditioning applications due to concerns about health resulting from bacterial or fungal growth on the wetted surfaces. However, it can be used in industrial applications.

<figure class="fig" id="fig-28-11">
<img src="content/class-hvac/general/rac-iitkgp/ch-28/fig-28-11.png" alt="Fig.28.11: Various psychrometric processes that can take place in an air washer" loading="lazy">
<figcaption>Fig.28.11: Various psychrometric processes that can take place in an air washer</figcaption>
</figure>

## 28.4 Enthalpy potential

As shown in case of an air washer, whenever water (or a wetted surface) and air contact each other, there is possibility of heat and moisture transfer between them. The directions of heat and moisture transfer depend upon the temperature and vapor pressure differences between air and water. As a result, the direction of the total heat transfer rate, which is a sum of sensible heat transfer and latent heat transfers also depends upon water and air conditions. The concept of enthalpy potential is very useful in quantifying the total heat transfer in these processes and its direction.

The sensible (Q<sub>S</sub>) and latent (Q<sub>L</sub>) heat transfer rates are given by:

<figure class="fig eq" id="eq-28-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-13-01.png" alt="Equation: QS = hCAS(ti − ta) . (28.18) QL = mw .hfg = hD.AS(wi − wa).hfg" loading="lazy"></figure>

the total heat transfer Q<sub>T</sub> is given by:

<figure class="fig eq" id="eq-28-13-02"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-13-02.png" alt="Equation: QT = QS + QL = hCAS(ti − ta)+hD.AS(wi − wa).hfg (28.19)" loading="lazy"></figure>

where t<sub>a</sub> = dry-bulb temperature of air, °C

t<sub>i</sub> = temperature of water/wetted surface, °C

w<sub>a</sub> = humidity ratio of air, kg/kg

w<sub>i</sub> = humidity ratio of saturated air at t<sub>i</sub>, kg/kg

h<sub>c</sub> = convective heat transfer coefficient, W/m<sup>2</sup>.°C

h<sub>D</sub> = convective mass transfer coefficient, kg/m<sup>2</sup>

h<sub>fg</sub> = latent heat of vaporization, J/kg

Since the transport mechanism that controls the convective heat transfer between air and water also controls the moisture transfer between air and water, there exists a relation between heat and mass transfer coefficients, h<sub>c</sub> and h<sub>D</sub> as discussed in an earlier chapter. It has been shown that for air-water vapor mixtures,

<figure class="fig eq" id="eq-28-13-03"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-13-03.png" alt="Equation: hD ≈ hC or hc =Lewis number ≈ 1.0 (28.20) cpm hD.cpm" loading="lazy"></figure>

where c<sub>pm</sub> is the humid specific heat ≈ 1.0216 kJ/kg.K.

Hence the total heat transfer is given by:

<figure class="fig eq" id="eq-28-13-04"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-13-04.png" alt="Equation: QT = QS + QL = hCAS[(ti − ta)+ (wi − wa).hfg] (28.21) cpm" loading="lazy"></figure>

by manipulating the term in the parenthesis of RHS, it can be shown that:

<figure class="fig eq" id="eq-28-14-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-14-01.png" alt="Equation: QT = QS + QL = hCAS [(hi −ha)] (28.22) cpm" loading="lazy"></figure>

thus the total heat transfer and its direction depends upon the enthalpy difference (or potential) between water and air (h<sub>i</sub>-h<sub>a</sub>).

if h<sub>i</sub> > h<sub>a</sub>; then the total heat transfer is from water to air and water gets cooled

if h<sub>i</sub> < h<sub>a</sub>; then the total heat transfer is from air to water and water gets heated

if h<sub>i</sub> = h<sub>a</sub>; then the net heat transfer is zero, i.e., the sensible heat transfer rate is equal to but in the opposite direction of latent heat transfer. Temperature of water remains at its wet bulb temperature value

The concept of enthalpy potential is very useful in psychrometric calculations and is frequently used in the design and analysis of evaporative coolers, cooling towers, air washers etc.

## Questions and answers

1. Which of the following statements are TRUE?

a) During sensible cooling of air, both dry bulb and wet bulb temperatures decrease

b) During sensible cooling of air, dry bulb temperature decreases but wet bulb temperature remains constant

c) During sensible cooling of air, dry and wet bulb temperatures decrease but dew point temperature remains constant

d) During sensible cooling of air, dry bulb, wet bulb and dew point temperatures decrease

**Ans.** : a) and c)

2. Which of the following statements are TRUE?

a) The sensible heat factor for a sensible heating process is 1.0

b) The sensible heat factor for a sensible cooling process is 0.0

c) Sensible heat factor always lies between 0.0 and 1.0

d) Sensible heat factor is low for air conditioning plants operating in humid climates

**Ans.** : a) and d)

3. Which of the following statements are TRUE?

a) As the by-pass factor (BPF) of the cooling coil increases, temperature difference between air at the outlet of the coil and coil ADP decreases

b) The BPF of the coil increases as the velocity of air through the coil increases

c) The BPF of the coil increases as the fin pitch increases

d) The BPF of the coil decreases as the number of rows in the flow direction increase

**Ans.** : b), c) and d)

4. Which of the following statements are TRUE?

a) During cooling and humidification process, the enthalpy of air decreases

b) During cooling and humidification process, the enthalpy of air increases

c) During cooling and humidification process, the enthalpy of air remains constant

d) During cooling and humidification process, the enthalpy of air may increase, decrease or remain constant depending upon the temperature of the wet surface

**Ans.** : d)

5. An air stream at a flow rate of 1 kg/s and a DBT of 30 °C mixes adiabatically with another air stream flowing with a mass flow rate of 2 kg/s and at a DBT of 15 °C. Assuming no condensation to take place, the temperature of the mixture is approximately equal to:

a) 20 °C

b) 22.5 °C

c) 25 °C

d) Cannot be found

**Ans.** : a)

6. Which of the following statements are TRUE?

a) In an air washer, water has to be externally cooled if the temperature at which it is sprayed is equal to the dry bulb temperature of air

b) In an air washer, water has to be externally heated if the temperature at which it is sprayed is equal to the dry bulb temperature of air

c) In an air washer, if water is simply recirculated, then the enthalpy of air remains nearly constant at steady state

d) In an air washer, if water is simply recirculated, then the moisture content of air remains nearly constant at steady state

**Ans.** : b) and c)

7. Which of the following statements are TRUE?

a) When the enthalpy of air is equal to the enthalpy of saturated air at the wetted surface temperature, then there is no sensible heat transfer between air and the wetted surface

b) When the enthalpy of air is equal to the enthalpy of saturated air at the wetted surface temperature, then there is no latent heat transfer between air and the wetted surface

c) When the enthalpy of air is equal to the enthalpy of saturated air at the wetted surface temperature, then there is no net heat transfer between air and the wetted surface

d) When the enthalpy of air is equal to the enthalpy of saturated air at the wetted surface temperature, then the wet bulb temperature of air remains constant

**Ans.** : c) and d)

8. What is the required wattage of an electrical heater that heats 0.1 m<sup>3</sup>/s of air from 15 °C and 80% RH to 55 °C? The barometric pressure is 101.325 kPa.

**Ans.** : Air undergoes sensible heating as it flows through the electrical heater

From energy balance, the required heater wattage (W) is given by:

<figure class="fig eq" id="eq-28-16-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-16-01.png" alt="Equation: W = ma(he−hi) ≈ (Va/νa).cpm(Te−Ti)" loading="lazy"></figure>

Where V<sub>a</sub> is the volumetric flow rate of air in m<sup>3</sup>/s and ν<sub>a</sub> is the specific volume of dry air. T<sub>e</sub> and T<sub>i</sub> are the exit and inlet temperatures of air and cpm is the average specific heat of moist air (≈1021.6 J/kg.K).

Using perfect gas model, the specific volume of dry air is found to be:

<figure class="fig eq" id="eq-28-16-02"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-16-02.png" alt="Equation: νa = (Ra.T/Pa) = (Ra.T/( Pt −Pv))" loading="lazy"></figure>

At 15 °C and 80% RH, the vapour pressure p<sub>v</sub> is found to be 1.364 kPa using psychrometric chart or equations.

Substituting the values of R<sub>a</sub>, T, p<sub>t</sub> and p<sub>v</sub> in the equation for specific volume, we find the value of specific volume to be 0.8274 m<sup>3</sup>/kg

∴ Heater wattage, W ≈ (V<sub>a</sub>/ν<sub>a</sub>).c<sub>pm</sub>(T<sub>e</sub>−T<sub>i</sub>)=(0.1/0.8274)x1021.6(55-15) = 4938.8 W

(ans.)

9. 0.2 kg/s of moist air at 45 °C (DBT) and 10% RH is mixed with 0.3 kg/s of moist air at 25 °C and a humidity ratio of 0.018 kgw/kgda in an adiabatic mixing chamber. After mixing, the mixed air is heated to a final temperature of 40 °C using a heater. Find the temperature and relative humidity of air after mixing. Find the heat transfer rate in the heater and relative humidity of air at the exit of heater. Assume the barometric pressure to be 1 atm.

**Ans.** : Given:

Stream 1: mass flow rate, m<sub>1</sub> = 0.2 kg/s; T<sub>1</sub> = 45 °C and RH = 10%.

Using psychrometric equations or psychrometric chart, the humidity ratio and enthalpy of stream 1 are found to be:

<figure class="fig eq" id="eq-28-17-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-17-01.png" alt="Equation: W1 = 0.006 kgw/kgda & h1 = 61.0 kJ/kgda" loading="lazy"></figure>

Stream 2: mass flow rate, m<sub>2</sub> = 0.3 kg/s; T<sub>2</sub> = 45 °C and W<sub>2</sub> = 0.018 kgw/kgda

Using psychrometric equations or psychrometric chart, enthalpy of stream 2 is found to be:

<figure class="fig eq" id="eq-28-17-02"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-17-02.png" alt="Equation: h1 = 71.0 kJ/kgda" loading="lazy"></figure>

For the adiabatic mixing process, from mass balance:

ma,1w1 + ma,2w2 0.2x0.006 + 0.3x0.018 W3 = = = 0.0132 kgw /kgda ma,1 + ma,2 0.2 + 0.3

From energy balance (assuming the specific heat of moist air to remain constant):

<figure class="fig eq" id="eq-28-17-03"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-17-03.png" alt="Equation: T3 = ma,1T1 + ma,2T2 = 0.2x45 + 0.3x25 = 33oC (ans.) ma,1 + ma,2 0.2 + 0.3" loading="lazy"></figure>

From T<sub>3</sub> and W<sub>3</sub>, the relative humidity of air after mixing is found to be:

<figure class="fig eq" id="eq-28-17-04"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-17-04.png" alt="Equation: RH3 = 41.8% (ans.)" loading="lazy"></figure>

For the sensible heating process in the heater:

Q<sub>s</sub> = m<sub>a</sub>(h<sub>e</sub>−h<sub>i</sub>) ≈ m<sub>a</sub>.c<sub>pm</sub>(T<sub>e</sub>−T<sub>i</sub>) = 0.5x1.0216(40-33) = 3.5756 kW (ans.)

The relative humidity at the exit of heater is obtained from the values of DBT (40 °C) and humidity ratio (0.0132 kgw/kgda) using psychrometric chart/equations. This is found to be:

<figure class="fig eq" id="eq-28-17-05"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-17-05.png" alt="Equation: RH at 40oC and 0.0132 kgw/kgda = 28.5 % (ans.)" loading="lazy"></figure>

10. A cooling tower is used for cooling the condenser water of a refrigeration system having a heat rejection rate of 100 kW. In the cooling tower air enters at 35 °C (DBT) and 24 °C (WBT) and leaves the cooling tower at a DBT of 26 °C relative humidity of 95%. What is the required flow rate of air at the inlet to the cooling tower in m<sup>3</sup>/s. What is the amount of make-up water to be supplied? The temperature of make-up water is at 30 °C, at which its enthalpy (h<sub>w</sub>) may be taken as 125.4 kJ/kg. Assume the barometric pressure to be 1 atm.

**Ans.** :

At the inlet to cooling tower: DBT = 35 °C and WBT = 24 °C

From psychrometric chart/equations the following values are obtained for the inlet:

<figure class="fig eq" id="eq-28-18-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-18-01.png" alt="Equation: Humidity ratio, Wi = 0.01426 kgw/kgda Enthalpy, hi = 71.565 kJ/kgda Sp. volume, νi = 0.89284 m3/kgda" loading="lazy"></figure>

At the outlet to cooling tower: DBT = 26 °C and RH = 95%

From psychrometric chart/equations the following values are obtained for the outlet:

<figure class="fig eq" id="eq-28-18-02"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-18-02.png" alt="Equation: Humidity ratio, Wo = 0.02025 kgw/kgda Enthalpy, hi = 77.588 kJ/kgda" loading="lazy"></figure>

From mass and energy balance across the cooling tower:

<figure class="fig eq" id="eq-28-18-03"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-18-03.png" alt="Equation: Qc = ma{(ho−hi) − (Wo−Wi)hw} = 100 kW" loading="lazy"></figure>

Substituting the values of enthalpy and humidity ratio at the inlet and outlet of cooling tower and enthalpy of make-up water in the above expression, we obtain:

<figure class="fig eq" id="eq-28-18-04"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-18-04.png" alt="Equation: ma = 18.97 kg/s, hence, the volumetric flow rate, Vi = ma x νi = 16.94 m3/s (ans.)" loading="lazy"></figure>

Amount of make-up water required mw is obtained from mass balance as:

m<sub>w</sub> = m<sub>a</sub>(W<sub>o</sub> - W<sub>i</sub>) = 18.97(0.02025 − 0.01426) = 0.1136 kg/s = 113.6 grams/s (ans.)

11. In an air conditioning system air at a flow rate of 2 kg/s enters the cooling coil at 25 °C and 50% RH and leaves the cooling coil at 11 °C and 90% RH. The apparatus dew point of the cooling coil is 7 °C. Find a) The required cooling capacity of the coil, b) Sensible Heat Factor for the process, and c) By-pass factor of the cooling coil. Assume the barometric pressure to be 1 atm. Assume the condensate water to leave the coil at ADP (h<sub>w</sub> = 29.26 kJ/kg)

**Ans.** : At the inlet to the cooling coil; T<sub>i</sub> = 25 °C and RH = 50%

From psychrometric chart; W<sub>i</sub> = 0.00988 kgw/kgda and h<sub>i</sub> = 50.155 kJ/kgda At the outlet of the cooling coil; T<sub>o</sub> = 11 °C and RH = 90%

From psychrometric chart; W<sub>o</sub> = 0.00734 kgw/kgda and h<sub>o</sub> = 29.496 kJ/kgda

a) From mass balance across the cooling coil, the condesate rate, m<sub>w</sub> is:

<figure class="fig eq" id="eq-28-19-01"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-19-01.png" alt="Equation: mw = ma(Wi − Wo) = 2.0(0.00988 − 0.00734) = 0.00508 kg/s" loading="lazy"></figure>

From energy balance across the cooling tower, the required capacity of the cooling coil, Q<sub>c</sub> is given by:;

Q<sub>c</sub> = m<sub>a</sub>(h<sub>i</sub> − h<sub>o</sub>) – m<sub>w</sub>.h<sub>w</sub> = 2.0(50.155 − 29.496) − 0.00508 x 29.26 = 41.17 kW (ans.)

b) The sensible heat transfer rate, Q<sub>s</sub> is given by:

<figure class="fig eq" id="eq-28-19-02"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-19-02.png" alt="Equation: Qs = macpm(Ti − To) = 2.0 x 1.0216 x (25 − 11) = 28.605 kW" loading="lazy"></figure>

The latent heat transfer rate, Q<sub>l</sub> is given by:

Q<sub>s</sub> = m<sub>a</sub>h<sub>fg</sub>(W<sub>i</sub> − W<sub>o</sub>) = 2.0 x 2501.0 x (0.00988 − 0.00734) = 12.705 kW<sup>1</sup>

The Sensible Heat Factor (SHF) is given by:

<figure class="fig eq" id="eq-28-19-03"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-19-03.png" alt="Equation: SHF = Qs/(Qs + Ql) = 28.605/(28.605 + 12.705) = 0.692 (ans.)" loading="lazy"></figure>

c) From its definition, the by-pass factor of the coil, BPF is given by:

<figure class="fig eq" id="eq-28-19-04"><img src="content/class-hvac/general/rac-iitkgp/ch-28/eq-28-19-04.png" alt="Equation: BPF = (To − ADP)/(Ti − ADP) = (11 − 7)/(25 − 7) = 0.222 (ans.)" loading="lazy"></figure>

<sup>1</sup> The small difference between Q<sub>c</sub> and (Q<sub>s</sub> + Q<sub>l</sub>) is due to the use of average values for specific heat, c<sub>pm</sub> and latent heat of vaporization, h<sub>fg</sub>.

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 28. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://nptel.ac.in/courses/112105129?tab=lessons).*
