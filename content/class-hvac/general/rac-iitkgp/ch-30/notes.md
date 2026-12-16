# Lesson 30 · Psychrometry of Air Conditioning Systems

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 37 · Psychrometry of Air Conditioning Systems
youtube: https://www.youtube.com/watch?v=yqpR7udHBEA
channel: nptelhrd
note: Lecture 37 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions.
```

## 30.1 Introduction

Generally from the building specifications, inside and outside design conditions; the latent and sensible cooling or heating loads on a building can be estimated. Normally, depending on the ventilation requirements of the building, the required outdoor air (fresh air) is specified. The topic of load estimation will be discussed in a later chapter. From known loads on the building and design inside and outside conditions, psychrometric calculations are performed to find:

1. Supply air conditions (air flow rate, DBT, humidity ratio & enthalpy)

2. Coil specifications (Latent and sensible loads on coil, coil ADP & BPF)

In this chapter fixing of supply air conditions and coil specifications for summer air conditioning systems are discussed. Since the procedure is similar for winter air conditioning system, the winter air conditioning systems are not discussed here.

## 30.2 Summer air conditioning systems

### 30.2.1 Simple system with 100 % re-circulated air

In this simple system, there is no outside air and the same air is recirculated as shown in Fig.30.1. Figure 30.2 also shows the process on a psychrometric chart. It can be seen that cold and dry air is supplied to the room and the air that leaves the condition space is assumed to be at the same conditions as that of the conditioned space. The supply air condition should be such that as it flows through the conditioned space it can counteract the sensible and latent heat transfers taking place from the outside to the conditioned space, so that the space can be maintained at required low temperature and humidity. Assuming no heat gains in the supply and return ducts and no energy addition due to fans, and applying energy balance across the room; the Room Sensible Cooling load (Q<sub>s,r</sub>), Room Latent Cooling Load (Q<sub>l,r</sub>) and Room Total Cooling load (Q<sub>t,r</sub>) are given by:

<figure class="fig eq" id="eq-30-03-01"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-03-01.png" alt="Equation: Qs,r =msCpm(ti − ts) (30.1) Ql,r =mshfg(Wi − Ws) (30.2) Qt,r =Qs,r + Ql,r =ms(hi −hs) (30.3)" loading="lazy"></figure>

From cooling load calculations, the sensible, latent and total cooling loads on the room are obtained. Hence one can find the Room Sensible Heat Factor (RSHF) from the equation:

<figure class="fig eq" id="eq-30-03-02"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-03-02.png" alt="Equation: Qs,r Qs,r RSHF= = (30.4) Qs,r +Ql,r Qt,r" loading="lazy"></figure>

<figure class="fig" id="fig-30-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-30/fig-30-01.png" alt="Fig.30.1: A simple, 100% re-circulation type air conditioning system" loading="lazy">
<figcaption>Fig.30.1: A simple, 100% re-circulation type air conditioning system</figcaption>
</figure>

Q<sub>s,r</sub> t<sub>i</sub>,W<sub>i</sub>,h<sub>i</sub> Q<sub>l</sub> <sub>r</sub>


From the RSHF value one can calculate the slope of the process undergone by the air as it flows through the conditioned space (process s-i) as:

<figure class="fig eq" id="eq-30-04-01"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-04-01.png" alt="Equation: 1 ⎛1−RSHF⎞ slope of process line s −i, tanθ = ⎜ ⎟ (30.5) 2451⎝ RSHF ⎠" loading="lazy"></figure>

Since the condition i is known say, from thermal comfort criteria, knowing the slope, one can draw the process line s-i through i. The intersection of this line with the saturation curve gives the ADP of the cooling coil as shown in Fig.30.1. It should be noted that for the given room sensible and latent cooling loads, the supply condition must always lie on this line so that the it can extract the sensible and latent loads on the conditioned space in the required proportions.

Since the case being considered is one of 100 % re-circulation, the process that the air undergoes as it flows through the cooling coil (i.e. process i-s) will be exactly opposite to the process undergone by air as it flows through the room (process s-i). Thus, the temperature and humidity ratio of air decrease as it flows through the cooling coil and temperature and humidity ratio increase as air flows through the conditioned space. Assuming no heat transfer due to the ducts and fans, the sensible and latent heat transfer rates at the cooling coil are exactly equal to the sensible and latent heat transfer rates to the conditioned space; i.e.,

<figure class="fig eq" id="eq-30-04-02"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-04-02.png" alt="Equation: Qs,r =Qs,c & Ql,r =Ql,c (30.6)" loading="lazy"></figure>

Fixing of supply condition:

The supply condition has to be fixed using Eqns.(30.1) to (30.3). However, since there are 4 unknowns (m<sub>s</sub>, t<sub>s</sub>, W<sub>s</sub> and h<sub>s</sub>) and 3 equations, (Eqns.(30.1) to (30.3)), one parameter has to be fixed to find the other three unknown parameters from the three equations.

If the by-pass factor (X) of the cooling coil is known, then, from room conditions, coil ADP and by-pass factor, the supply air temperature t<sub>s</sub> is obtained using the definition of by-pass factor as:

<figure class="fig eq" id="eq-30-05-01"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-05-01.png" alt="Equation: X = ⎛⎜⎜⎝ttsi −−ttAADDPP ⎞⎟⎟⎠ ⇒ts =tADP + X(ti − tADP) (30.7)" loading="lazy"></figure>

Once the supply temperature t<sub>s</sub> is known, then the mass flow rate of supply air is obtained from Eqn.(30.1) as:

<figure class="fig eq" id="eq-30-05-02"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-05-02.png" alt="Equation: Qs,r Qs,r ms = = (30.8) Cpm(ti − ts) Cpm(ti − tADP)(1− X)" loading="lazy"></figure>

From the mass flow rate of air and condition i, the supply air humidity ratio and enthalpy are obtained using Eqns.(30.2) and (30.3) as:

<figure class="fig eq" id="eq-30-05-03"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-05-03.png" alt="Equation: Ql,r Ws =Wi − (30.9) mshfg Qt,r" loading="lazy"></figure>

<figure class="fig eq" id="eq-30-05-04"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-05-04.png" alt="Equation: hs =hi − (30.10) ms" loading="lazy"></figure>

From Eqn.(30.8), it is clear that the required mass flow rate of supply air decreases as the by-pass factor X decreases. In the limiting case when the by-pass factor is zero, the minimum amount of supply air flow rate required is:

<figure class="fig eq" id="eq-30-05-05"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-05-05.png" alt="Equation: Qs,r ms,min = (30.11) Cpm(ti − tADP)" loading="lazy"></figure>

Thus with 100 % re-circulated air, the room ADP is equal to coil ADP and the load on the coil is equal to the load on the room.

### 30.2.2 System with outdoor air for ventilation

In actual air conditioning systems, some amount of outdoor (fresh) air is added to take care of the ventilation requirements. Normally, the required outdoor air for ventilation purposes is known from the occupancy data and the type of the building (e.g. operation theatres require 100% outdoor air). Normally either the quantity of outdoor air required is specified in absolute values or it is specified as a fraction of the re-circulated air.

Fixing of supply condition:

Case i) By-pass factor of the cooling coil is zero:

Figure 30.2 shows the schematic of the summer air conditioning system with outdoor air and the corresponding process on psychrometric chart, when the by-pass factor X is zero. Since the sensible and latent cooling loads on the conditioned space are assumed to be known from cooling load calculations, similar to the earlier case, one can draw the process line s-i, from the RSHF and state i. The intersection of this line with the saturation curve gives the room ADP. As shown on the psychrometric chart, when the by-pass factor is zero, the room ADP is equal to coil ADP, which in turn is equal to the temperature of the supply air. Hence from the supply temperature one can calculate the required supply air mass flow rate (which is the minimum required as X is zero) using the equation:

<figure class="fig eq" id="eq-30-06-01"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-06-01.png" alt="Equation: Qs,r Qs,r ms = = (30.12) Cpm(ti − ts) Cpm(ti − tADP)" loading="lazy"></figure>

From the supply mass flow rate, one can find the supply air humidity ratio and enthalpy using Eqns.(30.9) and (30.10).

<figure class="fig" id="fig-30-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-30/fig-30-02.png" alt="Fig.30.2: A summer air conditioning system with outdoor air for ventilation and a zero by-pass factor" loading="lazy">
<figcaption>Fig.30.2: A summer air conditioning system with outdoor air for ventilation and a zero by-pass factor</figcaption>
</figure>

Q<sub>s,r</sub> o Q<sub>l</sub> <sub>r</sub>

From mass balance of air;

<figure class="fig eq" id="eq-30-06-02"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-06-02.png" alt="Equation: ms =mrc +mo (30.13)" loading="lazy"></figure>

Where m<sub>rc</sub> is the re-circulated air flow rate and m<sub>o</sub> is the outdoor air flow rate. Since either m<sub>o</sub> or the ratio m<sub>o</sub> : m<sub>rc</sub> are specified, one can calculate the amount of re-circulated air from Eqn.(30.13).

Calculation of coil loads:

From energy balance across the cooling coil; the sensible, latent and total heat transfer rates, Q<sub>s,c</sub>, Q<sub>l,c</sub> and Q<sub>t,c</sub> at the cooling coil are given by:

<figure class="fig eq" id="eq-30-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-07-01.png" alt="Equation: Qs,c =msCpm(tm − ts) Ql,c =mshfg(Wm − Ws) (30.14) Qt,c =Qs,c + Ql,c =ms(hm −hs)" loading="lazy"></figure>

Where ‘m’ refers to the mixing condition which is a result of mixing of the recirculated air with outdoor air. Applying mass and energy balance to the mixing process one can obtain the state of the mixed air from the equation:

<figure class="fig eq" id="eq-30-07-02"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-07-02.png" alt="Equation: mo = Wm − Wi =hm −hi ≈ tm − ti (30.15) ms Wo − Wi ho −hi to − ti" loading="lazy"></figure>

Since (m<sub>o</sub>/m<sub>s</sub>) > 0, from the above equation it is clear that W<sub>m</sub> > W<sub>i</sub>, h<sub>m</sub> > h<sub>i</sub> and t<sub>m</sub> > t<sub>i</sub>. This implies that m<sub>s</sub>(h<sub>m</sub> - h<sub>s</sub>) > m<sub>s</sub>(h<sub>i</sub> - h<sub>s</sub>), or the load on the cooling coil is greater than the load on the conditioned space. This is of course due to the fact that during mixing, some amount of hot and humid air is added and the same amount of relative cool and dry air is exhausted (m<sub>o</sub> = m<sub>e</sub>).

From Eqn.(30.1) to (30.3) and (30.14), the difference between the cooling load on the coil and cooling load on the conditioned space can be shown to be equal to:

<figure class="fig eq" id="eq-30-07-03"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-07-03.png" alt="Equation: Qs,c −Qs,r = moCpm(to − ti) Ql,c −Ql,r = mohfg(Wo − Wi) (30.16) Qt,c −Qt,r = mo(ho −hi)" loading="lazy"></figure>

From the above equation it is clear that the difference between cooling coil and conditioned space increases as the amount of outdoor air (m<sub>o</sub>) increases and/or the outdoor air becomes hotter and more humid.

The line joining the mixed condition ‘m’ with the coil ADP is the process line undergone by the air as it flows through the cooling coil. The slope of this line depends on the Coil Sensible Heat Factor (CSHF) given by:

<figure class="fig eq" id="eq-30-07-04"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-07-04.png" alt="Equation: Qs,c Qs,c CSHF= = (30.17) Qs,c +Ql,c Qt,c" loading="lazy"></figure>

Case ii: Coil by-pass factor, X > 0:

For actual cooling coils, the by-pass factor will be greater than zero, as a result the air temperature at the exit of the cooling coil will be higher than the coil ADP. This is shown in Fig.30.3 along with the process on psychrometric chart. It can be seen from the figure that when X > 0, the room ADP will be different from the coil ADP. The system shown in Fig.30.3 is adequate when the RSHF is high ( > 0.75).

<figure class="fig" id="fig-30-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-30/fig-30-03.png" alt="Fig.30.3: A summer air conditioning system with outdoor air for ventilation and a non-zero by-pass factor" loading="lazy">
<figcaption>Fig.30.3: A summer air conditioning system with outdoor air for ventilation and a non-zero by-pass factor</figcaption>
</figure>

Q<sub>t,c</sub>=Q<sub>s,c</sub>+Q<sub>l,c</sub>

Normally in actual systems, either the supply temperature (t<sub>s</sub>) or the temperature rise of air as it flows through the conditioned space (t<sub>i</sub>-t<sub>s</sub>) will be specified. Then the step-wise procedure for finding the supply air conditions and the coil loads are as follows:

i. Since the supply temperature is specified one can calculate the required supply air flow rate and supply conditions using Eqns. (30.8) to (30.10).

ii. Since conditions ‘i’, supply air temperature t<sub>s</sub> and RSHF are known, one can draw the line i-s. The intersection of this line with the saturation curve gives the room ADP.

iii. Condition of air after mixing (point ‘m’) is obtained from known values of m<sub>s</sub> and m<sub>o</sub> using Eqn.(30.15).

iv. Now joining points ‘m’ and ‘s’ gives the process line of air as it flows through the cooling coil. The intersection of this line with the saturation curve gives the coil ADP. It can be seen that the coil ADP is lower than the room ADP.

v. The capacity of the cooling coil is obtained from Eqn.(30.14).

vi. From points ‘m’, ‘s’ and coil ADP, the by-pass factor of the cooling coil can be calculated.

If the coil ADP and coil by-pass factor are given instead of the supply air temperature, then a trial-and-error method has to be employed to obtain the supply air condition.

### 30.2.3 High latent cooling load applications (low RSHF)

When the latent load on the building is high due either to high outside humidity or due to large ventilation requirements (e.g. hospitals) or due to high internal latent loads (e.g. presence of kitchen or laundry), then the simple system discussed above leads to very low coil ADP. A low coil ADP indicates operation of the refrigeration system at low evaporator temperatures. Operating the system at low evaporator temperatures decreases the COP of the refrigeration system leading to higher costs. Hence a reheat coil is sometimes used so that the cooling coil can be operated at relatively high ADP, and at the same time the high latent load can also be taken care of. Figure 30.4 shows an air conditioning system with reheat coil along with the psychrometric representation of the process. As shown in the figure, in a system with reheat coil, air is first cooled and dehumidified from point ‘m’ to point ’c’ in the cooling coil and is then reheated sensibly to the required supply temperature t<sub>s</sub> using the reheat coil. If the supply temperature is specified, then the mass flow rate and state of the supply air and condition of the air after mixing can be obtained using equations given above. Since the heating process in the reheat coil is sensible, the process line c-s will be horizontal. Thus if the coil ADP is known, then one can draw the coil condition line and the intersection of this line with the horizontal line drawn from supply state ‘s’ gives the condition of the air at the exit of the cooling coil. From this condition, one can calculate the load on the cooling coil using the supply mass flow rate and state of air after mixing. The capacity of the reheat coil is then obtained from energy balance across it, i.e.,

<figure class="fig" id="fig-30-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-30/fig-30-04.png" alt="Fig.30.4: A summer air conditioning system with reheat coil for high latent cooling load applications" loading="lazy">
<figcaption>Fig.30.4: A summer air conditioning system with reheat coil for high latent cooling load applications</figcaption>
</figure>

Advantages and disadvantages of reheat coil:

a) Refrigeration system can be operated at reasonably high evaporator temperatures leading to high COP and low running cost.

b) However, mass flow rate of supply air increases due to reduced temperature rise (t<sub>i</sub>-t<sub>s</sub>) across the conditioned space

c) Wasteful use of energy as air is first cooled to a lower temperature and then heated. Energy is required for both cooling as well as reheat coils. However, this can be partially offset by using waste heat such as heat rejected at the condenser for reheating of air.

Thus the actual benefit of reheat coil depends may vary from system.

## 30.3 Guidelines for selection of supply state and cooling coil

i. As much as possible the supply air quantity should be minimized so that smaller ducts and fans can be used leading savings in cost of space, material and power. However, the minimum amount should be sufficient to prevent the feeling of stagnation. If the required air flow rate through the cooling coil is insufficient, then it is possible to mix some amount of re-circulated air with this air so that amount of air supplied to the conditioned space increases. This merely increases the supply air flow rate, but does not affect sensible and cooling loads on the conditioned space. Generally, the temperature rise (t<sub>i</sub>-t<sub>s</sub>) will be in the range of 8 to 15 °C.

ii. The cooling coil should have 2 to 6 rows for moderate climate and 6 to 8 rows in hot and humid climate. The by-pass factor of the coil varies from 0.05 to 0.2. The by-pass factor decreases as the number of rows increases and vice versa. The fin pitch and air velocity should be suitable.

iii. If chilled water is used for cooling and dehumidification, then the coil ADP will be higher than about 4 °C.

## Questions and answers

1. State which of the following statements are TRUE?

a) The purpose of psychrometric calculations is to fix the supply air conditions

b) The purpose of psychrometric calculations is to find the load on the building

c) In a 100% re-circulation system, the coil ADP is equal to room ADP

d) In a 100% re-circulation system, the coil ADP is less than room ADP

**Ans.** : a) and c)

2. State which of the following statements are TRUE?

a) In a 100% re-circulation system, the load on coil is equal to the load on building

b) In a system with outdoor air for ventilation, the load on building is greater than the load on coil

c) In a system with outdoor air for ventilation, the load on building is less than the load on coil

d) In a system with outdoor air for ventilation, the Coil ADP is less than room ADP

**Ans.** : a), c) and d)

3. Which of the following statements are TRUE?

a) Systems with reheat are used when the Room Sensible Heat Factor is low

b) Systems with reheat are used when the Room Sensible Heat Factor is high

c) When reheat coils are used, the required coil ADP can be increased

d) When reheat coils are used, the required supply airflow rate increases

**Ans.** : a), c) and d)

4. A 100% outdoor summer air conditioning system has a room sensible heat load of 400 kW and a room latent heat load of 100 kW. The required inside conditions are 24 °C and 50% RH, and the outdoor design conditions are 34 °C and 40% RH. The air is supplied to the room at a dry bulb temperature of 14 °C. Find a) the required mass flow rate of air b) moisture content of supply air, c) Sensible, latent heat loads on the coil, and d) The required cooling capacity of the coil, Coil Sensible Heat Factor and coil ADP if the by-pass factor of the coil is 0.2. Barometric pressure = 1 atm. Comment on the results.

**Ans.** : The psychrometric process for this system is shown in Fig.30.5.

The psychrometric properties at inside and outside conditions are:

Inside conditions: t<sub>i</sub> =24 °C(DBT) and RH<sub>i</sub> = 50%

From psychrometric chart or using psychrometric equations; the moisture content and enthalpy of inside air are:

<figure class="fig eq" id="eq-30-12-01"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-12-01.png" alt="Equation: Wi = 0.0093 kgw/kgda, hi = 47.66 kJ/kgda" loading="lazy"></figure>

<figure class="fig" id="fig-30-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-30/fig-30-05.png" alt="Fig.30.5: A summer air conditioning system with 100% outdoor air" loading="lazy">
<figcaption>Fig.30.5: A summer air conditioning system with 100% outdoor air</figcaption>
</figure>

outside conditions: t<sub>i</sub> =34 °C(DBT) and RH<sub>i</sub> = 40%

From psychrometric chart or using psychrometric equations; the moisture content and enthalpy of inside air are:

<figure class="fig eq" id="eq-30-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-13-01.png" alt="Equation: Wo = 0.01335 kgw/kgda, h1 = 68.21 kJ/kgda" loading="lazy"></figure>

a) From sensible energy balance equation for the room, we find the required mass flow rate of air as:

Qs,r 400 ms = = =39.154 kg/s (Ans.) Cpm(ti − ts) 1.0216(24 −14)

b) The moisture content of supply air is obtained from latent energy balance of the room as:

Ql,r 100 Ws =Wi − = 0.0093− =0.0083 kgw /kgda (Ans.) mshfg 39.154x2501

c) From energy balance, the sensible and latent loads on the coil are obtained as:

Qs,c =msCpm(to −ts)=39.154x1.0216x(34−14)=800 kW (Ans.) Ql,c =mshfg(Wo − Ws)=39.154x2501x(0.01335 −0.0083) =494.5 kW

d) The required cooling capacity of the coil is equal to the total load on the coil, Q<sub>t,c</sub>:

Q<sub>t,c</sub> = Q<sub>s,c</sub> + Q<sub>l,c</sub> = 800 + 494.5 = 1294.5 kW (Ans.)

Coil Sensible Heat Factor, CSHF = Q<sub>s,c</sub>/Q<sub>t,c</sub> = 0.618 (Ans.) Coil ADP is obtained by using the definition of by-pass factor (X) as:

<figure class="fig eq" id="eq-30-14-01"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-14-01.png" alt="Equation: tADP(1 − X) = ts − X.to" loading="lazy"></figure>

⇒ t<sub>ADP</sub> = (t<sub>s</sub> − X.t<sub>o</sub>)/(1-X) = (14 − 0.2 x 34)/(1 − 0.2) = 9 °C (Ans.)

Comments:

1. It is seen that with 100% outdoor air, the load on the coil (or required cooling capacity of the coil) is much higher compared to the cooling load on the building (Required coil capacity = 1294.5 kW whereas the total load on the room is 500 kW). Since 100% outdoor air is used, the relatively cold and dry indoor air is exhausted without re-circulation and the hot and humid air is conditioned using the coil coil. Thus the required cooling capacity is very high as the cooling coil has to cool and dehumidify outdoor air.

2. It is observed that the CSHF (0.618) is much smaller compared to the room SHF (0.8), hence, the coil ADP is much smaller than the room ADP.

5. A room is air conditioned by a system that maintains 25 °C dry bulb and 50 % RH inside, when the outside conditions are 34 °C dry bulb and 40% RH. The room sensible and latent heat gains are 60 kW and 12 kW respectively. As shown in the figure below, The outside fresh air first flows over a first cooler coil and is reduced to state 1 of 10 °C dry bulb and a relative humidity of 85%. It is then mixed with re-circulated air, the mixture (state 2) being handled by a fan, passed over a second cooler coil and sensibly cooled to 12 °C dry bulb (state 3). The air is then delivered to the room. If the outside fresh air is used for dealing with the whole of the room latent heat gain and if the effects of fan power and duct heat gains are ignored, find: a) mass flow rates of outside fresh air and supply air; b) DBT and enthalpy of the air handled by the fan (state 2); and c) required cooling capacity of first cooler coil and second sensible cooler coil.

<figure class="fig" id="fig-30-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-30/fig-30-06.png" alt="Figure" loading="lazy">
</figure>

**Ans.** : From psychrometric chart, the following properties are obtained:

Inside conditions: t<sub>i</sub> =24 °C(DBT) and RH<sub>i</sub> = 50%

<figure class="fig eq" id="eq-30-14-02"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-14-02.png" alt="Equation: Wi = 0.0093 kgw/kgda, hi = 47.66 kJ/kgda" loading="lazy"></figure>

outside conditions: t<sub>o</sub> =34 °C(DBT) and RH<sub>o</sub> = 40%

<figure class="fig eq" id="eq-30-15-01"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-15-01.png" alt="Equation: Wo = 0.01335 kgw/kgda, hi = 68.21 kJ/kgda" loading="lazy"></figure>

At state 1: t<sub>1</sub> = 10 °C(DBT) and RH<sub>1</sub> = 85%

<figure class="fig eq" id="eq-30-15-02"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-15-02.png" alt="Equation: W1 = 0.00647 kgw/kgda, h1 = 26.31 kJ/kgda" loading="lazy"></figure>

a) Since the air is supplied to the room at 12 °C, the mass flow rate of supply air m<sub>3</sub> is obtained from sensible energy balance across the room, i.e.,

<figure class="fig eq" id="eq-30-15-03"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-15-03.png" alt="Equation: Qs,r 60 m3 = = =4.894 kg/s (Ans.) Cpm(ti − t3) 1.0216(24 −12)" loading="lazy"></figure>

The moisture content of supply air is obtained from latent energy balance across the room as:

<figure class="fig eq" id="eq-30-15-04"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-15-04.png" alt="Equation: Ql,r 12 Ws =Wi − = 0.0093− =0.0083 kgw /kgda m3hfg 4.894x2501" loading="lazy"></figure>

Since the fresh air takes care of the entire latent load, the heat transfer across coil 2 is only sensible heat transfer. This implies that:

<figure class="fig eq" id="eq-30-15-05"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-15-05.png" alt="Equation: W2 = W3 = 0.0083 kgw/kgda" loading="lazy"></figure>

Applying mass balance across the mixing of re-circulated and fresh air (1-2), we obtain:

<figure class="fig eq" id="eq-30-15-06"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-15-06.png" alt="Equation: m1W1+(m2-m1)Wi = m2.W2" loading="lazy"></figure>

From the above equation, we get m<sub>1</sub> as:

<figure class="fig eq" id="eq-30-15-07"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-15-07.png" alt="Equation: m1= m2(Wi –W2)/(Wi – W1) = 1.73 kg/s" loading="lazy"></figure>

Hence the mass flow rate of re-circulated air is:

<figure class="fig eq" id="eq-30-15-08"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-15-08.png" alt="Equation: mrc = m2 – m1 = (4.894 - 1.73) = 3.164 kg/s" loading="lazy"></figure>

b) From energy balance across the mixing process 1-2, assuming the variation in cpm to be negligible, the temperature of mixed air at 2 is given by:

<figure class="fig eq" id="eq-30-15-09"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-15-09.png" alt="Equation: t2 = (m1t1 + mrcti)/m2 = 19.05oC (Ans.)" loading="lazy"></figure>

From total enthalpy balance for the mixing process, the enthalpy of mixed air at 2 is:

<figure class="fig eq" id="eq-30-15-10"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-15-10.png" alt="Equation: h2 = (m1h1 + mrchi)/m2 = 40.11 kJ/kgda (Ans.)" loading="lazy"></figure>

c) From energy balance, cooling capacity of 1<sup>st</sup> cooler coil is given by:

Q<sub>c,1</sub> = m<sub>1</sub>(h<sub>o</sub> – h<sub>1</sub>) = 1.73 x (68.21 – 26.31) = 72.49 kW (Ans.)

From energy balance across the 2<sup>nd</sup> cooler coil, the cooling capacity of the second coil is given by:

Q<sub>c,2</sub> = m<sub>2</sub>.c<sub>pm</sub>(t<sub>2</sub> – t<sub>3</sub>) = 4.894 x 1.0216 x (19.05 – 12.0) = 35.25 kW (Ans.)

Comment: It can be seen that the combined cooling capacity (72.49 + 35.25 = 107.74 kW) is larger than the total cooling load on the building (60 + 12 = 72 kW). The difference between these two quantities (107.74 – 72 = 35.74 kW) is equal to the cooling capacity required to reduce the enthalpy of the fresh air from outdoor conditions to the required indoor conditions. This is the penalty one has to pay for providing fresh air to the conditioned space. Larger the fresh air requirement, larger will be the required cooling capacity.

6) An air conditioned building has a sensible cooling load of 60 kW and latent load of 40 kW. The room is maintained at 24 °C (DBT) and 50% RH, while the outside design conditions are: 34 °C (DBT) and 40% RH. To satisfy the ventilation requirement, outdoor air is mixed with re-circulated air in the ratio of 1:3 (by mass). Since the latent load on the building is high, a reheat coil is used along with a cooling and dehumidifying coil. Air is supplied to the conditioned space at 14 °C (DBT). If the by-pass factor of the cooling coil is 0.15 and the barometric pressure is 101.325 kPa, find: a) Mass flow rate of supply air, b) Required cooling capacity of the cooling coil and heating capacity of the reheat coil

**Ans.** : From psychrometric chart, the following properties are obtained:

Inside conditions: t<sub>i</sub> =24 °C(DBT) and RH<sub>i</sub> = 50%

<figure class="fig eq" id="eq-30-16-01"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-16-01.png" alt="Equation: Wi = 0.0093 kgw/kgda, hi = 47.66 kJ/kgda" loading="lazy"></figure>

outside conditions: t<sub>o</sub> =34 °C(DBT) and RH<sub>o</sub> = 40%

<figure class="fig eq" id="eq-30-16-02"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-16-02.png" alt="Equation: Wo = 0.01335 kgw/kgda, hi = 68.21 kJ/kgda" loading="lazy"></figure>

Since the air is supplied to the room at 12 °C, the mass flow rate of supply air m<sub>3</sub> is obtained from sensible energy balance across the room, i.e.,

<figure class="fig eq" id="eq-30-16-03"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-16-03.png" alt="Equation: Qs,r 60 m3 = = =5.873 kg/s (Ans.) Cpm(ti − ts) 1.0216(24 −14)" loading="lazy"></figure>

The moisture content of supply air is obtained from latent energy balance across the room as:

<figure class="fig eq" id="eq-30-16-04"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-16-04.png" alt="Equation: Ql,r 40 Ws =Wi − = 0.0093− =0.0066 kgw /kgda m3hfg 5.873x2501" loading="lazy"></figure>

Since 25% of the supply air is fresh air, the mass flow rates of fresh and re-circulated air are:

m<sub>o</sub> = 0.25 x 5.873 = 1.468 kg/s and m<sub>rc</sub> = 0.75 x 5.873 = 4.405 kg/s (Ans.)

b) From sensible energy balance for the mixing process of fresh air with re-circulated air (Fig.30.4), we obtain the mixed air conditions as:

<figure class="fig eq" id="eq-30-17-01"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-17-01.png" alt="Equation: tm = (mo.to + mrc.ti)/(mo+mrc) = 26.5oC Wm = (mo.Wo + mrc.Wi)/(mo+mrc) = 0.0103 kgw/kgda hm = (mo.ho + mrc.hi)/(mo+mrc) = 52.75 kJ/kgda" loading="lazy"></figure>

Since heating in the reheat coil is a sensible heating process, the moisture content of air remains constant during this process. Then from Fig.30.4., writing the by-pass factor in terms of humidity ratios as:

<figure class="fig eq" id="eq-30-17-02"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-17-02.png" alt="Equation: X= (Ws − WADP) = (0.0066 − WADP) =0.15 (Wm − WADP) (0.0103 − WADP)" loading="lazy"></figure>

From the above expression, the humidity ratio at coil ADP condition is found to be:

W<sub>ADP</sub>=(W<sub>s</sub> – X.W<sub>m</sub>)/(1–X) = (0.0066 – 0.15x0.0103)/(1.0–0.15) = 0.00595 kgw/kgda

The Coil ADP is the saturation temperature corresponding to a humidity ratio of W<sub>ADP</sub>, hence, from psychrometric chart or using psychrometric equations, it is found to be:

<figure class="fig eq" id="eq-30-17-03"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-17-03.png" alt="Equation: tADP = 6.38oC" loading="lazy"></figure>

Hence, the temperature of air at the exit of the cooling coil (t<sub>C</sub> in Fig.30.4) is obtained from the by-pass factor as:

<figure class="fig eq" id="eq-30-17-04"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-17-04.png" alt="Equation: tc = tADP + X (tm – tADP) = 9.4oC" loading="lazy"></figure>

From W<sub>c</sub> (= W<sub>s</sub>) and t<sub>c</sub>, the enthalpy of air at the exit of the cooling coil is found from psychrometric chart as:

<figure class="fig eq" id="eq-30-17-05"><img src="content/class-hvac/general/rac-iitkgp/ch-30/eq-30-17-05.png" alt="Equation: hc = 26.02 kJ/kgda" loading="lazy"></figure>

Hence, from energy balance across cooling coil and reheater:

Required capacity of cooling coil, Q<sub>c</sub> = m<sub>s</sub>(h<sub>m</sub> – h<sub>c</sub>) = 157.0 kW (Ans.)

Required capacity of reheat coil, Q<sub>rh</sub> = m<sub>s</sub>c<sub>pm</sub>(t<sub>s</sub>–t<sub>c</sub>) = 27.6 kW (Ans.)

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 30. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://nptel.ac.in/courses/112105129?tab=lessons).*
