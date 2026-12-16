# Lesson 13 · Multi-Evaporator and Cascade Systems

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 13 · Vapour Compression Refrigeration Systems (contd.)
youtube: https://www.youtube.com/watch?v=-H4E1yYmH_s
channel: nptelhrd
note: Lecture 13 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions. The video course teaches vapour compression systems over Lectures 10–13 ([Lecture 10](https://www.youtube.com/watch?v=x9yirfC8niI), [Lecture 11](https://www.youtube.com/watch?v=RR-3Uq--4Oo), [Lecture 12](https://www.youtube.com/watch?v=2B3DsUBYWVo), [Lecture 13](https://www.youtube.com/watch?v=-H4E1yYmH_s)), and its split of topics is not the same as these lessons, so use the neighbouring lectures too.
```

## 13.1 Introduction

As mentioned in Chapter 12, there are many applications where refrigeration is required at different temperatures. For example, in a typical food processing plant, cold air may be required at –30 °C for freezing and at +7 °C for cooling of food products or space cooling. One simple alternative is to use different refrigeration systems to cater to these different loads. However, this may not be economically viable due to the high total initial cost. Another alternative is to use a single refrigeration system with one compressor and two evaporators both operating at −30 °C. The schematic of such a system and corresponding operating cycle on P-h diagram are shown in Figs. 13.1(a) and (b). As shown in the figure the system consists of a single compressor and a single condenser but two evaporators. Both evaporators-I and II operate at same evaporator temperature (-30 °C) one evaporator (say Evaporator-I) caters to freezing while the other (Evaporator-II) caters to product cooling/space conditioning at 7 °C. It can be seen that operating the evaporator at – 30 °C when refrigeration is required at +7 °C is thermodynamically inefficient as the system irreversibilities increase with increasing temperature difference for heat transfer.

The COP of this simple system is given by:

<figure class="fig eq" id="eq-13-03-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-03-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

In addition to this there will also be other difficulties such as: evaporator catering to space cooling (7 °C) may collect frost leading to blockage of air-flow passages, if a liquid is to chilled then it may freeze on the evaporator and the moisture content of air may become too low leading to water losses in the food products. In such cases multi-stage systems with multiple evaporators can be used. Several multi-evaporator combinations are possible in practice. Some of the most common ones are discussed below.

## 13.2 Individual evaporators and a single compressor with a

pressure-reducing valve

### 13.2.1 Individual expansion valves

Figures 13.2 (a) and (b) show system schematic and P-h diagram of a multi-evaporator system that uses two evaporators at two different temperatures and a single compressor. This system also uses individual expansion valves and a pressure regulating valve (PRV) for reducing the pressure from that corresponding to the high temperature evaporator to the compressor suction pressure. The PRV also maintains the required pressure in high temperature evaporator (Evaporator-II). Compared to the earlier system, this system offers the advantage of higher refrigeration effect at the high temperature evaporator [(h<sub>6</sub>-h<sub>4</sub>) against (h<sub>7</sub>-h<sub>5</sub>)]. However, this advantage is counterbalanced by higher specific work input due to the operation of compressor in

<figure class="fig" id="fig-13-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-01.png" alt="Fig.13.1(a) & (b): A single stage system with two evaporators" loading="lazy">
<figcaption>Fig.13.1(a) & (b): A single stage system with two evaporators</figcaption>
</figure>

superheated region. Thus ultimately there may not be any improvement in system COP due to this arrangement. It is easy to see that this modification does not result in significant improvement in performance due to the fact that the refrigerant vapour at the intermediate pressure is reduced first using the PRV and again increased using compressor. Obviously this is inefficient. However, this system is still preferred to the earlier system due to proper operation of high temperature evaporator.

<figure class="fig" id="fig-13-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-02.png" alt="Fig.13.2(a) & (b): Multi-evaporator system with single compressor and individual expansion valves" loading="lazy">
<figcaption>Fig.13.2(a) & (b): Multi-evaporator system with single compressor and individual expansion valves</figcaption>
</figure>

The COP of the above system is given by:

<figure class="fig eq" id="eq-13-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-07-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where m<sup>.</sup> <sub>I</sub> and m<sup>.</sup> <sub>II</sub>are the refrigerant mass flow rates through evaporator I and II respectively. They are given by:

<figure class="fig eq" id="eq-13-07-02"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-07-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

<figure class="fig eq" id="eq-13-07-03"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-07-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Enthalpy at point 2 (inlet to compressor) is obtained by applying mass and energy balance to the mixing of two refrigerant streams, i.e.,

<figure class="fig eq" id="eq-13-07-04"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-07-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

If the expansion across PRV is isenthalpic, then specific enthalpy h<sub>8</sub> will be equal to h<sub>6</sub>.

### 13.2.2 Multiple expansion valves

Figures 13.3 (a) and (b) show system schematic and P-h diagram of a multi-evaporator with a single compressor and multiple expansion valves. It can be seen from the P-h diagram that the advantage of this system compared to the system with individual expansion valves is that the refrigeration effect of the low temperature evaporator increases as saturated liquid enters the low stage expansion valve. Since the flash gas is removed at state 4, the low temperature evaporator operates more efficiently.

The COP of this system is given by:

<figure class="fig eq" id="eq-13-07-05"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-07-05.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where m<sup>.</sup> <sub>I</sub> and m<sup>.</sup> <sub>II</sub>are the refrigerant mass flow rates through evaporator I and II respectively. They are given by:

<figure class="fig eq" id="eq-13-07-06"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-07-06.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

<figure class="fig eq" id="eq-13-07-07"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-07-07.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

<figure class="fig" id="fig-13-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-03.png" alt="Fig.13.3(a) & (b): Multi-evaporator system with single compressor and multiple expansion valves" loading="lazy">
<figcaption>Fig.13.3(a) & (b): Multi-evaporator system with single compressor and multiple expansion valves</figcaption>
</figure>

Enthalpy at point 2 (inlet to compressor) is obtained by applying mass and energy balance to the mixing of two refrigerant streams, i.e.,

<figure class="fig eq" id="eq-13-09-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-09-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

If the expansion across PRV is isenthalpic, then specific enthalpy h<sub>7</sub> will be equal to h<sub>9</sub>.

COP obtained using the above multi-evaporator systems is not much higher compared to single stage system as refrigerant vapour at intermediate pressure is first throttled then compressed, and compressor inlet is in superheated region. Performance can be improved significantly if multiple compressors are used in place of a single compressor.

## 13.3 Multi-evaporator system with multi-compression,

intercooling and flash gas removal

Figures 13.4(a) and (b) show the schematic and P-h diagram of a multi-evaporator system which employs multiple compressors, a flash tank for flash gas removal and intercooling. This system is good for low temperature lift applications with different refrigeration loads. For example one evaporator operating at say –40 °C for quick freezing of food products and other evaporator operating at –25 °C for storage of frozen food. As shown in the system schematic, the pressure in the high temperature evaporator (Evaporator-II) is same as that of flash tank. Superheated vapour from the low-stage compressor is cooled to the saturation temperature in the flash tank. The low temperature evaporator operates efficiently as flash gas is removed in the flash tank. In addition the high-stage compressor (Compressor-II) operates efficiently as the suction vapour is saturated. Even though the high stage compressor has to handle higher mass flow rate due to de-superheating of refrigerant in the flash tank, still the total power input to the system can be reduced substantially, especially with refrigerants such as ammonia.

The COP of this system is given by:

<figure class="fig eq" id="eq-13-10-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-10-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where m<sup>.</sup> <sub>I</sub> and m<sup>.</sup> <sub>e,II</sub>are the refrigerant mass flow rates through evaporator I and II respectively. They are given by:

<figure class="fig eq" id="eq-13-10-02"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-10-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

<figure class="fig eq" id="eq-13-10-03"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-10-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

m<sup>.</sup> <sub>II</sub>is the mass flow rate of refrigerant through the high-stage compressor which can be obtained by taking a control volume which includes the flash tank and high temperature evaporator (as shown by dashed line in the schematic) and applying mass and energy balance:

mass balance:

<figure class="fig eq" id="eq-13-10-04"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-10-04.png" alt="Equation (13.13), as printed in the lesson" loading="lazy"></figure>

energy balance:

<figure class="fig eq" id="eq-13-11-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-11-01.png" alt="Equation (13.14), as printed in the lesson" loading="lazy"></figure>

from known operating temperatures and evaporator loads (Q<sub>e,I</sub> and Q<sub>e,II</sub>) one can get the mass flow rate through the high stage compressor and system COP from the above

<figure class="fig" id="fig-13-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-04.png" alt="Fig.13.4(a) & (b): Multi-evaporator system with multiple compressors and a flash tank for flash gas removal and intercooling" loading="lazy">
<figcaption>Fig.13.4(a) & (b): Multi-evaporator system with multiple compressors and a flash tank for flash gas removal and intercooling</figcaption>
</figure>

## 13.4 Multi-evaporator system with individual compressors and

multiple expansion valves

Figures 13.5(a) and (b) show the schematic and P-h diagram of a multi-evaporator system which employs individual compressors and multiple expansion valves.

The COP of this combined system is given by:

<figure class="fig eq" id="eq-13-12-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-12-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where m<sup>.</sup> <sub>I</sub> and m<sup>.</sup> <sub>II</sub>are the refrigerant mass flow rates through evaporator I and II respectively. They are given by:

<figure class="fig eq" id="eq-13-12-02"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-12-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

<figure class="fig eq" id="eq-13-12-03"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-12-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The inlet to the condenser (state 5) is obtained by applying mass and energy balance to the process of mixing of refrigerant vapours from Compressors I and II.

## 13.5 Limitations of multi-stage systems

Though multi-stage systems have been very successful, they have certain limitations. These are:

a) Since only one refrigerant is used throughout the system, the refrigerant used should have high critical temperature and low freezing point.

b) The operating pressures with a single refrigerant may become too high or too low. Generally only R12, R22 and NH<sub>3</sub> systems have been used in multi-stage systems as other conventional working fluids may operate in vacuum at very low evaporator temperatures. Operation in vacuum leads to leakages into the system and large compressor displacement due to high specific volume.

c) Possibility of migration of lubricating oil from one compressor to other leading to compressor break-down.

The above limitations can be overcome by using cascade systems.

<figure class="fig" id="fig-13-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-05.png" alt="Fig.13.5(a) & (b): Multi-evaporator system with individual compressors and multiple expansion valves" loading="lazy">
<figcaption>Fig.13.5(a) & (b): Multi-evaporator system with individual compressors and multiple expansion valves</figcaption>
</figure>

## 13.6 Cascade Systems

In a cascade system a series of refrigerants with progressively lower boiling points are used in a series of single stage units. The condenser of lower stage system is coupled to the evaporator of the next higher stage system and so on. The component where heat of condensation of lower stage refrigerant is supplied for vaporization of next level refrigerant is called as cascade condenser. Figures 13.6(a) and (b) show the schematic and P-h diagrams of a two-stage cascade refrigeration system. As shown, this system employs two different refrigerants operating in two individual cycles. They are thermally coupled in the cascade condenser. The refrigerants selected should have suitable pressure-temperature characteristics. An example of refrigerant combination is the use of carbon dioxide (NBP = -78.4 °C, T<sub>cr</sub> = 31.06 °C) in low temperature cascade and ammonia (NBP = -33.33 °C, T<sub>cr</sub> = 132.25 °C) in high temperature cascade. It is possible to use more than two cascade stages, and it is also possible to combine multi-stage systems with cascade systems.

Applications of cascade systems:

i. Liquefaction of petroleum vapours

ii. Liquefaction of industrial gases

iii. Manufacturing of dry ice

iv. Deep freezing etc.

Advantages of cascade systems:

i. Since each cascade uses a different refrigerant, it is possible to select a refrigerant that is best suited for that particular temperature range. Very high or very low pressures can be avoided

ii. Migration of lubricating oil from one compressor to the other is prevented

In practice, matching of loads in the cascade condenser is difficult, especially during the system pull-down. Hence the cascade condensers are normally oversized. In addition, in actual systems a temperature difference between the condensing and evaporating refrigerants has to be provided in the cascade condenser, which leads to loss of efficiency. In addition, it is found that at low temperatures, superheating (useful or useless) is detrimental from volumetric refrigeration effect point-of-view, hence in cascade systems, the superheat should be just enough to prevent the entry of liquid into compressor, and no more for all refrigerants.

Optimum cascade temperature:

For a two-stage cascade system working on Carnot cycle, the optimum cascade temperature at which the COP will be maximum, T<sub>cc,opt</sub> is given by:

<figure class="fig eq" id="eq-13-14-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-14-01.png" alt="Equation (13.18), as printed in the lesson" loading="lazy"></figure>

where T<sub>e</sub> and T<sub>c</sub> are the evaporator temperature of low temperature cascade and condenser temperature of high temperature cascade, respectively.

<figure class="fig" id="fig-13-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-06.png" alt="Fig.13.6(a) & (b): A two-stage cascade refrigeration system" loading="lazy">
<figcaption>Fig.13.6(a) & (b): A two-stage cascade refrigeration system</figcaption>
</figure>

For cascade systems employing vapour compression refrigeration cycle, the optimum cascade temperature assuming equal pressure ratios between the stages is given by:

<figure class="fig eq" id="eq-13-15-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-15-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where b<sub>1</sub> and b<sub>2</sub> are the constants in Clausius-Clayperon equation: lnP=a− for low T and high temperature refrigerants, respectively.

## 13.7 Auto-cascade systems

An auto-cascade system may be considered as a variation of cascade system, in which a single compressor is used. The concept of auto-cascade system was first proposed by Ruhemann in 1946. Figure 13.7(a) shows the schematic of a two-stage auto-cascade cycle and Fig.137(b) shows the vapour pressure curves of the two

<figure class="fig" id="fig-13-07">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-07.png" alt="Fig.13.7(a): Schematic of a two-stage auto-cascade system" loading="lazy">
<figcaption>Fig.13.7(a): Schematic of a two-stage auto-cascade system</figcaption>
</figure>

refrigerants used in the cycle on D˘hring plot. In a two-stage auto-cascade system two different working fluids; a low boiling point (low temperature) refrigerant and a high boiling point (high temperature) refrigerant are used. The vapour mixture consisting of both these refrigerants is compressed in the compressor to a discharge pressure (P<sub>discharge</sub>). When this high pressure mixture flows through the partial condenser, the high temperature refrigerant

<figure class="fig" id="fig-13-08">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-08.png" alt="Fig.13.7(b): Schematic illustrating principle of two-stage auto-cascade system on D˘hring plot Version 1 ME, IIT Kharagpur 16" loading="lazy">
<figcaption>Fig.13.7(b): Schematic illustrating principle of two-stage auto-cascade system on D˘hring plot Version 1 ME, IIT Kharagpur 16</figcaption>
</figure>

can condense by rejecting heat (Q<sub>c,out</sub>) to the external heat sink, if its partial pressure in the mixture is such that the saturation temperature corresponding to the partial pressure is higher than the external heat sink temperature. Since the saturation temperature of the low temperature refrigerant is much lower than the external heat sink temperature at its partial pressure, it cannot condense in the partial condenser, hence, remains as vapour. Thus it is possible theoretically to separate the high temperature refrigerant in liquid form from the partial condenser. Next this high temperature, high pressure liquid is expanded through the expansion valve into the condenser operating at a pressure P<sub>suction</sub>. Due to the expansion of the high temperature refrigerant liquid from P<sub>discharge</sub> to P<sub>suction</sub>, its temperature drops to a sufficiently low value (T<sub>e,h</sub>) so that when the low temperature, high pressure refrigerant vapour comes in contact with the high temperature, low pressure refrigerant in the condenser it can condense at a temperature T<sub>c,l</sub>. This condensed, high pressure, low temperature refrigerant is then throttled to the suction pressure and is then made to flow through the evaporator, where it can provide the required refrigeration effect at a very low temperature T<sub>e</sub>. Both the high temperature refrigerant from condenser and low temperature refrigerant vapour from evaporator can be mixed as they are at the same pressure. This mixture is then compressed in the compressor to complete the cycle. Thus using a single compressor, it is possible to obtain refrigeration at very low temperatures using the auto-cascade system. In practice, more than two stages with more than two refrigerants can be used to achieve very high temperature lifts. However, in actual systems, it is not possible to separate pure refrigerants in the partial condenser as some amount of low temperature refrigerant condenses in the partial condenser and some amount of high temperature refrigerant leaves the partial condenser in vapour form. Thus everywhere in the system, one encounters refrigerant mixtures of varying composition. These systems are widely used in the liquefaction of natural gas.

## Questions and answers

1. Multi-evaporator systems are:

a) Widely used when refrigeration is required at different temperatures

b) When humidity control in the refrigerated space is required

c) When the required temperature lift is small

d) All of the above

**Ans.** : a) and b)

2. Multi-evaporator systems with a single compressor and a pressure reducing valve:

a) Yield very high COPs compared to multi-evaporator, single stage systems

b) Yield lower compressor discharge temperature compared to single stage systems

c) Yield slightly higher refrigeration effect in the low temperature evaporator compared to single stage systems

d) Yield slightly higher refrigeration effect in the high temperature evaporator compared to single stage systems

**Ans.** : d)

3. Compared to individual expansion valves, multiple expansion valves:

a) Yield higher refrigeration effect in the low temperature evaporator

b) Yield higher refrigeration effect in the high temperature evaporator

c) Yield lower compressor discharge temperature

d) Decrease the quality of refrigerant at the inlet to low temperature evaporator

**Ans.** : a) and d)

4. Compared to multi-evaporator and single compressor systems, multi-evaporator systems with multiple compressors:

a) Yield higher COP

b) Decrease maximum cycle temperature

c) Yield higher refrigeration effect

d) All of the above

**Ans.** : a) and b)

5. In multi-stage systems:

a) The refrigerant used should have high critical temperature and high freezing point

b) The refrigerant used should have high critical temperature and low freezing point

c) There is a possibility of migration of lubricating oil from one compressor to other

d) Operating pressures can be too high or too low

**Ans.** : b), c) and d)

6. In cascade systems:

a) Different refrigerants are used in individual cascade cycles

b) There is no mixing of refrigerants and no migration of lubricating oil

c) Higher COPs compared to multi-stage systems can be obtained

d) Operating pressures need not be too high or too low

**Ans.** : a), b) and d)

7. Cascade systems are widely used for:

a) Large refrigeration capacity systems

b) Applications requiring large temperature lifts

c) Applications requiring very high efficiencies

d) All of the above

**Ans.** : b)

8. For a two-stage cascade system working on Carnot cycle and between low and high temperatures of –90 °C and 50 °C, the optimum cascade temperature at which the COP will be maximum is given by:

a) –20 °C

b) –30 °C

c) –67 °C

d) 0 °C

**Ans.** : b)

9. In a two stage, auto-cascade system:

a) Two compressors and two refrigerants are used

b) A single compressor and a single refrigerant are used

c) A single compressor and two refrigerants are used

d) Two compressors and a single refrigerant are used

**Ans.** : c)

10. In a two stage, auto-cascade system:

a) Compressor compresses refrigerant mixture

b) Refrigerants are separated in partial condenser

c) Condensing temperature of low temperature refrigerant at discharge pressure is higher than the boiling temperature of high temperature refrigerant at suction pressure

d) Condensing temperature of low temperature refrigerant at discharge pressure is lower than the boiling temperature of high temperature refrigerant at suction pressure

**Ans.** : a), b) and c)

11. The figure given below shows a multi-evaporator, vapour compression refrigeration system working with ammonia. The refrigeration capacity of the high temperature evaporator operating at –6.7 °C is 5 TR, while it is 10 TR for the low temperature evaporator operating at –34.4 °C. The condenser pressure is 10.8 bar. Assuming saturated conditions at the exit of evaporators and condenser, ammonia vapour to behave as an ideal gas with a gas constant of 0.4882 kJ/kg.K and isentropic index (c<sub>p</sub>/c<sub>v</sub>) of 1.29, and isentropic compression:

a) Find the required power input to compressor in kW

b) Find the required power input if instead of using a single compressor, individual compressors are used for low and high temperature evaporators. Use the data given in the table:

<figure class="fig" id="fig-13-09">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-09.png" alt="Figure" loading="lazy">
</figure>

10 TR

| T,°C | P<sub>sat</sub> (kPa) | h<sub>f</sub> (kJ/kg) (sat.liquid) | h<sub>g</sub>( kJ/kg) sat. vapour |
|---|---|---|---|
| -34.4 | 95.98 | 44.0 | 1417 |
| -6.7 | 331.8 | 169.1 | 1455 |
| 27.7 | 1080.0 | 330.4 | 1485 |

Data for Problem 11

**Ans.** :

a) Single compressor: The P-h diagram for the above system is shown below:

<figure class="fig" id="fig-13-10">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-10.png" alt="Figure" loading="lazy">
</figure>

The required mass flow rate through the low temperature evaporator (m<sub>r,l</sub>) is given by:

<figure class="fig eq" id="eq-13-21-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-21-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The required mass flow rate through the high temperature evaporator (m<sub>r,h</sub>) is given by:

<figure class="fig eq" id="eq-13-21-02"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-21-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Assuming the refrigerant vapour to behave as an ideal gas, and assuming the variation in specific heat of the vapour to be negligible, the temperature of the refrigerant after mixing, i.e., at point 1 is given by:

<figure class="fig eq" id="eq-13-21-03"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-21-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Assuming isentropic compression and ideal gas behaviour, the power input to the compressor,W<sub>c</sub> is given by:

<figure class="fig eq" id="eq-13-21-04"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-21-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where m<sub>r</sub> is the refrigerant flow rate through the compressor (m<sub>r</sub> = m<sub>r,l</sub> + m<sub>r,h</sub>), R is the gas constant (0.4882 kJ/kg.K), P<sub>c</sub> and P<sub>e</sub> are the discharge and suction pressures and k is the isentropic index of compression ( = 1.29).

Substituting these values, the power input to the compressor is found to be:

<figure class="fig eq" id="eq-13-22-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-22-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Since the refrigerant vapour is assumed to behave as an ideal gas with constant specific heat, and the compression process is assumed to be isentropic, the discharge temperature T<sub>2</sub> can be obtained using the equation:

<figure class="fig eq" id="eq-13-22-02"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-22-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Substituting the values of m<sub>r</sub>, C<sub>p</sub> (=2.1716 kJ/kg.K) and T<sub>1</sub>, the discharge temperature is found to be:

<figure class="fig eq" id="eq-13-22-03"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-22-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

b) Individual compressors:

The P-h diagram with individual compressors is shown below:

<figure class="fig" id="fig-13-11">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-11.png" alt="Figure" loading="lazy">
</figure>

The mass flow rates through evaporators will be same as before.

The power input to low temperature compressor (process 3 to 4), W<sub>c,l</sub> is given by:

<figure class="fig eq" id="eq-13-22-04"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-22-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

substituting the values, we obtain:

<figure class="fig eq" id="eq-13-22-05"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-22-05.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Similarly, for the high temperature compressor (process 1-2), the power input W<sub>c,h</sub> is given by:

<figure class="fig eq" id="eq-13-23-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-23-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Therefore total power input is given by:

<figure class="fig eq" id="eq-13-23-02"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-23-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The compressor discharge temperatures for the low temperature and high temperature compressor are found to be:

<figure class="fig eq" id="eq-13-23-03"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-23-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Comments:

1. Using individual compressors in place of a single compressor, the power input to the system could be reduced considerably (≈ 20.3%).

2. In addition, the maximum compressor discharge temperature also could be reduced by about 15 °C.

3. In addition to this, the high temperature compressor operates at much lower compression ratio, leading to low discharge temperatures and high volumetric efficiency.

These are the advantages one could get by using individual compressors, instead of a pressure regulating valve and a single compressor. However, in actual systems these benefits will be somewhat reduced since smaller individual compressors generally have lower isentropic and volumetric efficiencies.

4. A cascade refrigeration system shown in the figure given below uses CO<sub>2</sub> as refrigerant for the low-stage and NH<sub>3</sub> as the refrigerant for the high-stage. The system has to provide a refrigeration capacity of 10 TR and maintain the refrigerated space at –36 °C, when the ambient temperature (heat sink) is at 43 °C. A temperature difference of 7 K is required for heat transfer in the evaporator, condenser and the cascade condenser. Assume the temperature lift (T<sub>cond</sub>-T<sub>evap</sub>) to be same for both CO<sub>2</sub> and NH<sub>3</sub> cycles and find a) Total power input to the system; b) Power input if the cascade system is replaced with a single stage NH<sub>3</sub> system operating between same refrigerated space and heat sink. The actual COP of the vapour compression system (COP<sub>act</sub>) can be estimated using

<figure class="fig" id="fig-13-12">
<img src="content/class-hvac/general/rac-iitkgp/ch-13/fig-13-12.png" alt="Figure" loading="lazy">
</figure>

the equation:

<figure class="fig eq" id="eq-13-24-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-24-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

**Ans.** : Since a temperature difference of & K is required for heat transfer, the CO<sub>2</sub> evaporator and NH<sub>3</sub> condenser temperatures are given by:

<figure class="fig eq" id="eq-13-24-02"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-24-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

In the cascade condenser,

<figure class="fig eq" id="eq-13-24-03"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-24-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Since the temperature lifts of CO2 and NH3 cycles are same, (T<sub>c,CO2</sub> − T<sub>e,CO2</sub>) = (T<sub>c,NH3</sub> − T<sub>e,NH3</sub>)

From the above 4 equations, we obtain:

<figure class="fig eq" id="eq-13-24-04"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-24-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Substituting the values of temperatures in the expression for actual COP, we obtain:

<figure class="fig eq" id="eq-13-24-05"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-24-05.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The power input to CO<sub>2</sub> compressor is given by,

<figure class="fig eq" id="eq-13-24-06"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-24-06.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Since the heat rejected by the condenser of CO2 system is the refrigeration load for the evaporator of NH3 system, the required refrigeration capacity of NH3 system is given by:

<figure class="fig eq" id="eq-13-24-07"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-24-07.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Hence power input to NH3 compressor is given by:

<figure class="fig eq" id="eq-13-24-08"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-24-08.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Therefore, the total power input to the system is given by:

<figure class="fig eq" id="eq-13-24-09"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-24-09.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

b) If instead of a cascade system, a single stage NH3 is used then, the actual COP of the system is:

<figure class="fig eq" id="eq-13-25-01"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-25-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Power input to single stage ammonia system is given by:

<figure class="fig eq" id="eq-13-25-02"><img src="content/class-hvac/general/rac-iitkgp/ch-13/eq-13-25-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Comments:

1) Using a cascade system the power consumption could be reduced by about 9.5 %.

2) More importantly, in actual systems, the compared to the single stage system, the compressors of cascade systems will be operating at much smaller pressure ratios, yielding high volumetric and isentropic efficiencies and lower discharge temperatures. Thus cascade systems are obviously beneficial compared to single stage systems for large temperature lift applications.

3. The performance of the cascade system can be improved by reducing the temperature difference for heat transfer in the evaporator, condenser and cascade condenser, compared to larger compressors.

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 13. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://archive.nptel.ac.in/courses/112/105/112105129).*
