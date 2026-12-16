# Lesson 12 · Multi-Stage Vapour Compression Refrigeration Systems

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 12 · Vapour Compression Refrigeration Systems (contd.)
youtube: https://www.youtube.com/watch?v=2B3DsUBYWVo
channel: nptelhrd
note: Lecture 12 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions. The video course teaches vapour compression systems over Lectures 10–13 ([Lecture 10](https://www.youtube.com/watch?v=x9yirfC8niI), [Lecture 11](https://www.youtube.com/watch?v=RR-3Uq--4Oo), [Lecture 12](https://www.youtube.com/watch?v=2B3DsUBYWVo), [Lecture 13](https://www.youtube.com/watch?v=-H4E1yYmH_s)), and its split of topics is not the same as these lessons, so use the neighbouring lectures too.
```

## 12.1 Introduction

A single stage vapour compression refrigeration system has one low side pressure (evaporator pressure) and one high side pressure (condenser pressure). The performance of single stage systems shows that these systems are adequate as long as the temperature difference between evaporator and condenser (temperature lift) is small. However, there are many applications where the temperature lift can be quite high. The temperature lift can become large either due to the requirement of very low evaporator temperatures and/or due to the requirement of very high condensing temperatures. For example, in frozen food industries the required evaporator can be as low as –40 °C, while in chemical industries temperatures as low as –150 °C may be required for liquefaction of gases. On the high temperature side the required condensing temperatures can be very high if the refrigeration system is used as a heat pump for heating applications such as process heating, drying etc. However, as the temperature lift increases the single stage systems become inefficient and impractical. For example, Fig. 12.1 shows the effect of decreasing evaporator temperatures on T s and P h diagrams. It can be seen from the T s diagrams that for a given condenser temperature, as evaporator temperature decreases:

i. Throttling losses increase

ii. Superheat losses increase

iii. Compressor discharge temperature increases

iv. Quality of the vapour at the inlet to the evaporator increases

v. Specific volume at the inlet to the compressor increases

As a result of this, the refrigeration effect decreases and work of compression increases as shown in the P h diagram. The volumic refrigeration effect also decreases rapidly as the specific volume increases with decreasing evaporator temperature. Similar effects will occur, though not in the same proportion when the condenser temperature increases for a given evaporator temperature. Due to these drawbacks, single stage systems are not recommended when the evaporator temperature becomes very low and/or when the condenser temperature becomes high. In such cases multi-stage systems are used in practice. Generally, for fluorocarbon and ammonia based refrigeration systems a single stage system is used upto an evaporator temperature of –30 °C. A two-stage system is used upto –60 °C and a three-stage system is used for temperatures below –60 °C.

Apart from high temperature lift applications, multi-stage systems are also used in applications requiring refrigeration at different temperatures. For example, in a dairy plant refrigeration may be required at –30 °C for making ice cream and at 2 °C for chilling milk. In such cases it may be advantageous to use a multi-evaporator system with the low temperature evaporator operating at –30 °C and the high temperature evaporator operating at 2 °C

<figure class="fig" id="fig-12-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-01.png" alt="Fig.12.1(a): Effect of evaporator temperature on cycle performance (T-s diagram)" loading="lazy">
<figcaption>Fig.12.1(a): Effect of evaporator temperature on cycle performance (T-s diagram)</figcaption>
</figure>

<figure class="fig" id="fig-12-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-02.png" alt="Fig.12.1(b): Effect of evaporator temperature on cycle performance (P-h diagram)" loading="lazy">
<figcaption>Fig.12.1(b): Effect of evaporator temperature on cycle performance (P-h diagram)</figcaption>
</figure>

.

A multi-stage system is a refrigeration system with two or more low-side pressures. Multi-stage systems can be classified into:

a) Multi-compression systems

b) Multi-evaporator systems

c) Cascade systems, etc.

Two concepts which are normally integral to multi-pressure systems are, i) flash gas removal, and ii) intercooling. Hence these concepts will be discussed first.

## 12.2 Flash gas removal using flash tank

It is mentioned above that one of the problems with high temperature lift applications is the high quality of vapour at the inlet to the evaporator. This vapour called as flash gas develops during the throttling process. The flash gas has to be compressed to condenser pressure, it does not contribute to the refrigeration effect as it is already in the form of vapour, and it increases the pressure drop in the evaporator. It is possible to improve the COP of the system if the flash gas is removed as soon as it is formed and recompressed to condenser pressure. However, continuous removal of flash gas as soon as it is formed and recompressing it immediately is difficult in practice. One way of improving the performance of the system is to remove the flash gas at an intermediate pressure using a flash tank. Figure 12.2 shows the schematic of a flash tank and Fig.12.3 shows the expansion process employing flash tank. A flash tank is a pressure vessel, wherein the refrigerant liquid and vapour are separated at an intermediate pressure. The refrigerant from condenser is first expanded to an intermediate pressure corresponding to the pressure of flash tank, P<sub>i</sub> using a low side float valve (process 6-7). The float valve also maintains a constant liquid level in the flash tank. In the flash tank, the refrigerant liquid and vapour are separated. The saturated liquid at point 8 is fed to the evaporator after throttling it to the required evaporator pressure, P<sub>e</sub> (point 9) using an expansion valve. Depending upon the type of the system, the saturated vapour in the flash tank (point 3) is either compressed to the condenser pressure or throttled to the evaporator pressure. In the absence of flash tank, the refrigerant condition at the inlet to the evaporator would have been point 9’, which has a considerably high vapour quality compared to point 9. As mentioned, the refrigerant liquid and vapour must get separated in the flash tank. This is possible when the upward velocity of the refrigerant vapour in the flash tank is low enough ( < 1 m/s) for the refrigerant liquid droplets to fall back into the flash tank due to gravity. Thus the surface area of liquid in the flash tank can be obtained from the volumetric flow rate of refrigerant vapour and the required low refrigerant velocity.

<figure class="fig" id="fig-12-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-03.png" alt="Fig.12.2(a): Working principle of a flash tank" loading="lazy">
<figcaption>Fig.12.2(a): Working principle of a flash tank</figcaption>
</figure>

<figure class="fig" id="fig-12-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-04.png" alt="Fig.12.3: Expansion process using a flash tank on P-h diagram" loading="lazy">
<figcaption>Fig.12.3: Expansion process using a flash tank on P-h diagram</figcaption>
</figure>

## 12.3 Intercooling in multi-stage compression

The specific work input, w in reversible, polytropic compression of refrigerant vapour is given by:

<figure class="fig eq" id="eq-12-06-01"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-06-01.png" alt="Equation (12.1), as printed in the lesson" loading="lazy"></figure>

where P<sub>1</sub> and P<sub>2</sub> are the inlet and exit pressures of the compressor, v<sub>1</sub> is the specific volume of the refrigerant vapour at the inlet to the compressor and n is the polytropic exponent. From the above expression, it can be seen that specific work input reduces as specific volume, v<sub>1</sub> is reduced. At a given pressure, the specific volume can be reduced by reducing the temperature. This is the principle behind intercooling in multi-stage compression. Figures 12.4 (a) and (b) show the process of intercooling in two-stage compression on Pressure-specific volume (P-v) and P-h diagrams.

<figure class="fig" id="fig-12-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-05.png" alt="Fig.12.4(a) & (b): Intercooling in two-stage compression" loading="lazy">
<figcaption>Fig.12.4(a) & (b): Intercooling in two-stage compression</figcaption>
</figure>

As shown in the figures, in stead of compressing the vapour in a single stage from state 1 to state 2’, if the refrigerant is compressed from state 1 to an intermediate pressure, state 2, intercooled from 2 to 3 and then compressed to the required pressure (state 4), reduction in work input results. If the processes are reversible, then the savings in specific work is given by the shaded area 2-3-4-2’ on P-v diagram. The savings in work input can also be verified from the P-h diagram. On P-h diagram, lines 1-2-2’ and 3-4 represent isentropes. Since the slope of isentropes on P-h diagram reduces (lines become flatter) as they move away from the saturated vapour line,

<figure class="fig eq" id="eq-12-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-07-01.png" alt="Equation (12.2), as printed in the lesson" loading="lazy"></figure>

Intercooling of the vapour may be achieved by using either a water-cooled heat exchanger or by the refrigerant in the flash tank. Figures 12.5(a) and (b) show these two systems. Intercooling may not be always possible using water-cooled heat exchangers as it depends on the availability of sufficiently cold water to which the refrigerant from low stage compressor can reject heat. Moreover, with water cooling the refrigerant at the inlet to the high stage compressor may not be saturated. Water cooling is commonly used in air compressors. Intercooling not only reduces the work input but also reduces the compressor discharge temperature leading to better lubrication and longer compressor life.

<figure class="fig" id="fig-12-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-06.png" alt="Fig.12.5(a): Intercooling using liquid refrigerant in flash tank" loading="lazy">
<figcaption>Fig.12.5(a): Intercooling using liquid refrigerant in flash tank</figcaption>
</figure>

<figure class="fig" id="fig-12-07">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-07.png" alt="Fig.12.5(b): Intercooling using external water cooled heat exchanger" loading="lazy">
<figcaption>Fig.12.5(b): Intercooling using external water cooled heat exchanger</figcaption>
</figure>

Intercooling using liquid refrigerant from condenser in the flash tank may or may not reduce the power input to the system, as it depends upon the nature of the refrigerant. This is due to the fact that the heat rejected by the refrigerant during intercooling generates additional vapour in the flash tank, which has to be compressed by the high stage compressor. Thus the mass flow rate of refrigerant through the high stage compressor will be more than that of the low stage compressor. Whether total power input to the system decreases or not depends on whether the increased power consumption due to higher mass flow rate is compensated by reduction in specific work of compression or not. For ammonia, the power input usually decreases with intercooling by liquid refrigerant, however, for refrigerants such as R12, R22, the power input marginally increases. Thus intercooling using liquid refrigerant is not effective for R12 and R22. However, as mentioned one benefit of intercooling is the reduction in compressor discharge temperature, which leads to better compressor lubrication and its longer life.

It is also possible to intercool the refrigerant vapour by a combination of water-cooled heat exchanger and the refrigerant liquid in the flash tank. As a result of using both water-cooling and flash-tank, the amount of refrigerant vapour handled by the high-stage compressor reduces leading to lower power consumption. However, the possibility of this again depends on the availability of cooling water at required temperature.

One of the design issues in multi-stage compression is the selection of suitable intermediate pressure. For air compressors with intercooling to the initial temperature, the theoretical work input to the system will be minimum when the pressure ratios are equal for all stages. This also results in equal compressor discharge temperatures for all compressors. Thus for a two-stage air compressor with intercooling, the optimum intermediate pressure, P<sub>i,opt</sub> is:

<figure class="fig eq" id="eq-12-09-01"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-09-01.png" alt="Equation (12.3), as printed in the lesson" loading="lazy"></figure>

where P<sub>low</sub> and P<sub>high</sub> are the inlet pressure to the low-stage compressor and exit pressure from the high-stage compressor, respectively. The above relation is found to hold good for ideal gases. For refrigerants, correction factors to the above equation are suggested, for example one such relation for refrigerants is given by:

<figure class="fig eq" id="eq-12-09-02"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-09-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where P<sub>e</sub> and P<sub>c</sub> are the evaporator and condenser pressures, and T<sub>c</sub> and T<sub>e</sub> are condenser and evaporator temperatures (in K).

Several combinations of multi-stage systems are used in practice. Some of them are discussed below.

## 12.4 Multi-stage system with flash gas removal and intercooling

Figures 12.6(a) and (b) show a two-stage vapour compression refrigeration system with flash gas removal using a flash tank, and intercooling of refrigerant vapour by a water-cooled heat exchanger and flash tank. The superheated vapour from the water cooled heat exchanger bubbles through the refrigerant liquid in the flash tank. It is assumed that in this process the superheated refrigerant vapour gets completely de-superheated and emerges out as a saturated vapour at state 4. However, in practice complete de-superheating may not be possible. As mentioned the use of combination of water cooling with flash tank for intercooling reduces the vapour generated in the flash tank. The performance of this system can be obtained easily by applying mass and energy balance equations to the individual components. It is assumed that the flash tank is perfectly insulated and the potential and kinetic energy changes of refrigerant across each component are negligible.

<figure class="fig" id="fig-12-08">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-08.png" alt="Figure" loading="lazy">
</figure>

Q<sub>e</sub>

Fig.126(a): Two-stage vapour compression refrigeration system with flash gas removal using a flash tank and intercooling

<figure class="fig" id="fig-12-09">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-09.png" alt="Fig.126(b): Two-stage vapour compression refrigeration system with flash gas removal using a flash tank and intercooling – P-h diagram" loading="lazy">
<figcaption>Fig.126(b): Two-stage vapour compression refrigeration system with flash gas removal using a flash tank and intercooling – P-h diagram</figcaption>
</figure>

From mass and energy balance of the flash tank:

<figure class="fig eq" id="eq-12-10-01"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-10-01.png" alt="Equation (12.6), as printed in the lesson" loading="lazy"></figure>

From mass and energy balance across expansion valve,

<figure class="fig eq" id="eq-12-11-01"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-11-01.png" alt="Equation (12.8), as printed in the lesson" loading="lazy"></figure>

From mass and energy balance across evaporator:

<figure class="fig eq" id="eq-12-11-02"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-11-02.png" alt="Equation (12.10), as printed in the lesson" loading="lazy"></figure>

From mass and energy balance across low-stage compressor, Compressor-I:

<figure class="fig eq" id="eq-12-11-03"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-11-03.png" alt="Equation (12.12), as printed in the lesson" loading="lazy"></figure>

where m<sup>.</sup> <sub>I</sub> is the mass flow rate of refrigerant through Compressor-I.

From mass and energy balance across water-cooled intercooler:

<figure class="fig eq" id="eq-12-11-04"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-11-04.png" alt="Equation (12.14), as printed in the lesson" loading="lazy"></figure>

where Q<sub>I</sub> is the heat transferred by the refrigerant to the cooling water in the intercooler.

From mass and energy balance across high-stage compressor, Compressor-II:

<figure class="fig eq" id="eq-12-11-05"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-11-05.png" alt="Equation (12.16), as printed in the lesson" loading="lazy"></figure>

where m<sup>.</sup> <sub>II</sub> is the mass flow rate of refrigerant through Compressor-II.

Finally, from mass and energy balance across condenser:

<figure class="fig eq" id="eq-12-11-06"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-11-06.png" alt="Equation (12.18), as printed in the lesson" loading="lazy"></figure>

Finally, from mass and energy balance across the float valve:

<figure class="fig eq" id="eq-12-11-07"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-11-07.png" alt="Equation (12.20), as printed in the lesson" loading="lazy"></figure>

From the above set of equations, it can be easily shown that for the flash tank:

<figure class="fig eq" id="eq-12-11-08"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-11-08.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

It can be seen from the above expression that the refrigerant flow through the high-stage compression m<sup>.</sup> <sub>II</sub>can be reduced by reducing the enthalpy of refrigerant vapour entering into the flash tank, h<sub>3</sub> from the water-cooled intercooler.

The amount of additional vapour generated due to de-superheating of the refrigerant vapour from the water-cooled intercooler is given by:

<sup>.</sup> ⎡h<sub>3</sub> − h<sub>4</sub> ⎤

<figure class="fig eq" id="eq-12-12-01"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-12-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Thus the vapour generated m<sup>.</sup> <sub>gen</sub> will be zero, if the refrigerant vapour is completely de-superheated in the water-cooled intercooler itself. However, this may not be possible in practice.

For the above system, the COP is given by:

<figure class="fig eq" id="eq-12-12-02"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-12-02.png" alt="Equation (12.25), as printed in the lesson" loading="lazy"></figure>

W + W <sup>.</sup> <sup>I</sup> <sup>II</sup> m<sub>I</sub>(h<sub>2</sub> − h<sub>1</sub>) + m<sub>II</sub>(h<sub>5</sub> − h<sub>4</sub>)

The above system offers several advantages,

a) Quality of refrigerant entering the evaporator reduces thus giving rise to higher refrigerating effect, lower pressure drop and better heat transfer in the evaporator

b) Throttling losses are reduced as vapour generated during throttling from P<sub>c</sub> to P<sub>i</sub> is separated in the flash tank and recompressed by Compressor-II.

c) Volumetric efficiency of compressors will be high due to reduced pressure ratios

d) Compressor discharge temperature is reduced considerably.

However, one disadvantage of the above system is that since refrigerant liquid in the flash tank is saturated, there is a possibility of liquid flashing ahead of the expansion valve due to pressure drop or heat transfer in the pipelines connecting the flash tank to the expansion device. Sometimes this problem is tackled by using a system with a liquid subcooler. As shown in Fig.12.7, in a liquid subcooler the refrigerant liquid from the condenser is subcooled by exchanging heat with the refrigerant liquid in the flash tank. As a result, a small amount of refrigerant vapour is generated in the flash tank, which needs to be compressed in the high-stage compressor. Compared to the earlier system, the temperature of refrigerant liquid from the subcooler will be higher than the saturated refrigerant temperature in the flash tank due to indirect contact heat transfer. However, since the refrigerant at the inlet to the expansion valve is at high pressure and is subcooled, there is less chance of flashing of liquid ahead of expansion valve.

<figure class="fig" id="fig-12-10">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-10.png" alt="Fig.12.7: Refrigeration system with liquid subcooler" loading="lazy">
<figcaption>Fig.12.7: Refrigeration system with liquid subcooler</figcaption>
</figure>

## 12.5 Use of flash tank for flash gas removal

Intercooling of refrigerant vapour using water-cooled heat exchangers is possible in ammonia systems due to high discharge temperature of ammonia. However, this is generally not possible in systems using refrigerants such as R 12 or R 134a due to their low discharge temperatures. In these systems, in stead of passing the refrigerant vapour from the low-stage compressor through the flash tank, vapour from the flash tank is mixed with the vapour coming from the low-stage compressor. As a result, the inlet condition to the high-stage compressor will be slightly superheated. A two-stage compression system with flash tank for flash gas removal for refrigerants such as R 134a is shown in Fig. 12.8 (a). Figure 12.8 (b) shows the corresponding P-h diagram.

<figure class="fig" id="fig-12-11">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-11.png" alt="Fig.12.8: A two-stage compression system with flash tank for flash gas removal only (a) System schematic; (b) Cycle on P-h diagram" loading="lazy">
<figcaption>Fig.12.8: A two-stage compression system with flash tank for flash gas removal only (a) System schematic; (b) Cycle on P-h diagram</figcaption>
</figure>

## 12.6 Use of flash tank for intercooling only

Sometimes the flash tank is used for intercooling of the refrigerant vapour between the low and high-stage compressors. It is not used for flash gas removal. Figures 12.9 (a) and

(b) show the system schematic and P-h diagram of a two-stage compression system where the flash tank is used for intercooling only.

<figure class="fig" id="fig-12-12">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-12.png" alt="Fig.12.9: A two-stage compression system with the flash tank used for intercooling only (a) System schematic (b) Cycle on P-h diagram" loading="lazy">
<figcaption>Fig.12.9: A two-stage compression system with the flash tank used for intercooling only (a) System schematic (b) Cycle on P-h diagram</figcaption>
</figure>

## Questions and answers

1. When the temperature lift of a single stage vapour compression refrigeration system increases:

a) Refrigeration effect increases

b) Work of compression increases

c) Compressor discharge temperature decreases

d) Volumetric efficiency of compressor increases

**Ans.** : b)

2. Multi-stage vapour compression refrigeration systems are used when:

a) Required temperature lift increases

b) Required temperature lift decreases

c) Refrigeration is required at different temperatures

d) Required refrigeration capacity is large

**Ans.** : a) and c)

3. Using a flash tank:

a) Flash gas formed during expansion can be removed at an intermediate pressure

b) Quality of refrigerant at the evaporator inlet can be increased

c) Temperature of refrigerant vapour at the inlet to higher stage compressor can be reduced

d) Pressure drop in evaporator can be reduced

**Ans.** : a) , c) and d)

4. Using intercooling in multi-stage compression systems:

a) Refrigeration effect can be increased

b) Work of compression in higher stage compressor can be reduced

c) Maximum cycle temperature can be increased

d) All of the above

**Ans.** : b)

5. External intercooling of refrigerant vapour:

a) Is feasible for ammonia based systems

b) Commonly used in air compressors

c) Commonly used for halocarbon refrigerants

d) Depends on availability of cold external water

**Ans.** : a) and b)

6. Assuming the refrigerant vapour to behave as an ideal gas and with perfect intercooling, the optimum intermediate pressure of a refrigeration system that operates between 4 bar and 16 bar is equal to:

a) 10 bar

b) 8 bar

c) 6 bar

d) 12 bar

**Ans.** : b)

7. Refrigeration system with liquid subcooler is used to:

a) Prevent the entry of liquid into compressor

b) Prevent flashing of refrigerant liquid ahead of low stage expansion device

c) Reduce work of compression

d) All of the above

**Ans.** b)

8. In two-stage compression system with flash gas removal:

a) Refrigerant mass flow rates in both low and high stage compressors are equal

b) Refrigerant mass flow rates in high stage compressors is greater than that in low stage compressor

c) Refrigerant mass flow rates in high stage compressors is smaller than that in low stage compressor

d) Mass flow rates in low and high stage compressors are equal if the pressure ratios are equal

**Ans.** : b)

9. Use of flash tank for intercooling:

a) Always improves system COP

b) COP increases or decreases depends on the refrigerant used

c) Maximum compressor discharge temperature always decreases

d) Power input to the system always decreases

**Ans.** : b) and c)

10. The required refrigeration capacity of a vapour compression refrigeration system (with R- 22 as refrigerant) is 100 kW at –30 °C evaporator temperature. Initially the system was single-stage with a single compressor compressing the refrigerant vapour from evaporator to a condenser operating at 1500 kPa pressure. Later the system was modified to a two-stage system operating on the cycle shown below. At the intermediate pressure of 600 kPa there is intercooling but no removal of flash gas. Find a) Power requirement of the original single-stage system; b) Total power requirement of the two compressors in the revised two-stage system. Assume that the state of refrigerant at the exit of evaporator, condenser and intercooler is saturated, and the compression processes are isentropic.

condenser

<figure class="fig" id="fig-12-13">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-13.png" alt="Figure" loading="lazy">
</figure>

**Ans.** :

From refrigerant property data, the following values are obtained for R 22:

| Point | Temp.,°C | Pressure,kPa | Dryness fraction | Density,kg/m<sup>3</sup> | Enthalpy, kJ/kg | Entropy, kJ/kg.K |
|---|---|---|---|---|---|---|
| 1 | -30 | 163.9 | 1.0 | 7.379 | 392.7 | 1.802 |
| 3 | 39.1 | 1500 | 0.0 | - | 248.4 | - |
| 2 | 76.93 | 1500 | - | - | 449.9 | 1.802 |
| 2’” | 53.55 | 1500 | - | - | 429.6 | 1.742 |
| 2” | 5.86 | 600 | 1.0 | - | 407.2 | 1.742 |
| 2’ | 28.94 | 600 | - | - | 424.4 | 1.802 |

a) Single stage system:

<figure class="fig" id="fig-12-14">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-14.png" alt="Figure" loading="lazy">
</figure>

Required refrigerant mass flow rate, m<sub>r</sub> is given by:

<figure class="fig eq" id="eq-12-19-01"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-19-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Power input to compressor, W<sub>c</sub> is given by:

<figure class="fig eq" id="eq-12-19-02"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-19-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

COP of the single stage system is given by:

<figure class="fig eq" id="eq-12-19-03"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-19-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Compressor discharge temperature = 76.93 °C (from property data)

Two-stage system with flash tank for intercooling only:

<figure class="fig" id="fig-12-15">
<img src="content/class-hvac/general/rac-iitkgp/ch-12/fig-12-15.png" alt="Figure" loading="lazy">
</figure>

Required refrigerant mass flow rate through evaporator and 1<sup>st</sup> stage compressor (m<sub>r,1</sub>) is same as that of single stage system, i.e.,

<figure class="fig eq" id="eq-12-19-04"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-19-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Power input to 1<sup>st</sup> stage compressor, W<sub>c,1</sub> is given by:

<figure class="fig eq" id="eq-12-20-01"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-20-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The mass flow rate of refrigerant vapour through 2<sup>nd</sup> stage compressor (m<sub>r,2</sub>) is

obtained from energy balance across intercooler:

<figure class="fig eq" id="eq-12-20-02"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-20-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Substituting the values of enthalpy and mass flow rate through 1<sup>st</sup> stage compressor:

<figure class="fig eq" id="eq-12-20-03"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-20-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Power input to 2<sup>nd</sup> stage compressor, W<sub>c,2</sub> is given by:

<figure class="fig eq" id="eq-12-20-04"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-20-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Therefore, total power input, Wc is given by:

<figure class="fig eq" id="eq-12-20-05"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-20-05.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

COP of the two-stage system is given by:

<figure class="fig eq" id="eq-12-20-06"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-20-06.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

From property data, the discharge temperatures at the exit of 1<sup>st</sup> and 2<sup>nd</sup> stage compressors are given, respectively by:

<figure class="fig eq" id="eq-12-20-07"><img src="content/class-hvac/general/rac-iitkgp/ch-12/eq-12-20-07.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Comments:

It is observed from the above example that for the given input data, though the use of a two-stage system with intercooling in place of a single stage system does not increase the COP significantly (≈ 1.2 %), there is a significant reduction in the maximum compressor discharge temperature (≈ 24 °C). The results would be different if the operating conditions and/or the refrigerant used is different.

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 12. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://archive.nptel.ac.in/courses/112/105/112105129).*
