# Lesson 9 · Air Cycle Refrigeration Systems

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 9 · Air Cycle Refrigeration Systems
youtube: https://www.youtube.com/watch?v=OXIZhqypNUI
channel: nptelhrd
note: Lecture 9 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions.
```

## 9.1 Introduction

Air cycle refrigeration systems belong to the general class of gas cycle refrigeration systems, in which a gas is used as the working fluid. The gas does not undergo any phase change during the cycle, consequently, all the internal heat transfer processes are sensible heat transfer processes. Gas cycle refrigeration systems find applications in air craft cabin cooling and also in the liquefaction of various gases. In the present chapter gas cycle refrigeration systems based on air are discussed.

## 9.2 Air Standard Cycle analysis

Air cycle refrigeration system analysis is considerably simplified if one makes the following assumptions:

i. The working fluid is a fixed mass of air that behaves as an ideal gas

ii. The cycle is assumed to be a closed loop cycle with all inlet and exhaust processes of open loop cycles being replaced by heat transfer processes to or from the environment

iii. All the processes within the cycle are reversible, i.e., the cycle is internally reversible

iv. The specific heat of air remains constant throughout the cycle

An analysis with the above assumptions is called as cold Air Standard Cycle (ASC) analysis. This analysis yields reasonably accurate results for most of the cycles and processes encountered in air cycle refrigeration systems. However, the analysis fails when one considers a cycle consisting of a throttling process, as the temperature drop during throttling is zero for an ideal gas, whereas the actual cycles depend exclusively on the real gas behavior to produce refrigeration during throttling.

## 9.3 Basic concepts

The temperature of an ideal gas can be reduced either by making the gas to do work in an isentropic process or by sensible heat exchange with a cooler environment. When the gas does adiabatic work in a closed system by say, expanding against a piston, its internal energy drops. Since the internal energy of the ideal gas depends only on its temperature, the temperature of the gas also drops during the process, i.e.,

<figure class="fig eq" id="eq-09-03-01"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-03-01.png" alt="Equation (9.1), as printed in the lesson" loading="lazy"></figure>

where m is the mass of the gas, u<sub>1</sub> and u<sub>2</sub> are the initial and final internal energies of the gas, T<sub>1</sub> and T<sub>2</sub> are the initial and final temperatures and c<sub>v</sub> is the specific heat at constant volume. If the expansion is reversible and adiabatic, by using the ideal gas equation Pv= RT and the equation for isentropic process P<sub>1</sub>v<sub>1</sub><sup>γ</sup> =P<sub>2</sub>v<sub>2</sub><sup>γ</sup> the final temperature (T<sub>2</sub>) is related to the initial temperature (T<sub>1</sub>) and initial and final pressures (P<sub>1</sub> and P<sub>2</sub>) by the equation:

<figure class="fig eq" id="eq-09-03-02"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-03-02.png" alt="Equation (9.2), as printed in the lesson" loading="lazy"></figure>

where γ is the coefficient of isentropic expansion given by:

<figure class="fig eq" id="eq-09-03-03"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-03-03.png" alt="Equation (9.3), as printed in the lesson" loading="lazy"></figure>

Isentropic expansion of the gas can also be carried out in a steady flow in a turbine which gives a net work output. Neglecting potential and kinetic energy changes, the work output of the turbine is given by:

<figure class="fig eq" id="eq-09-03-04"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-03-04.png" alt="Equation (9.4), as printed in the lesson" loading="lazy"></figure>

The final temperature is related to the initial temperature and initial and final pressures by Eq. (9.2).

## 9.4 Reversed Carnot cycle employing a gas

Reversed Carnot cycle is an ideal refrigeration cycle for constant temperature external heat source and heat sinks. Figure 9.1(a) shows the schematic of a reversed Carnot refrigeration system using a gas as the working fluid along with the cycle diagram on T-s and P-v coordinates. As shown, the cycle consists of the following four processes:

Process 1-2: Reversible, adiabatic compression in a compressor Process 2-3: Reversible, isothermal heat rejection in a compressor Process 3-4: Reversible, adiabatic expansion in a turbine Process 4-1: Reversible, isothermal heat absorption in a turbine

<figure class="fig" id="fig-09-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-09/fig-09-01.png" alt="Fig. 9.1(a). Schematic of a reverse Carnot refrigeration system" loading="lazy">
<figcaption>Fig. 9.1(a). Schematic of a reverse Carnot refrigeration system</figcaption>
</figure>

<figure class="fig" id="fig-09-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-09/fig-09-02.png" alt="Fig. 9.1(b). Reverse Carnot refrigeration system in P-v and T-s coordinates" loading="lazy">
<figcaption>Fig. 9.1(b). Reverse Carnot refrigeration system in P-v and T-s coordinates</figcaption>
</figure>

The heat transferred during isothermal processes 2-3 and 4-1 are given by:

<figure class="fig eq" id="eq-09-04-01"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-04-01.png" alt="Equation (9.6), as printed in the lesson" loading="lazy"></figure>

Applying first law of thermodynamics to the closed cycle,

<figure class="fig eq" id="eq-09-04-02"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-04-02.png" alt="Equation (9.7), as printed in the lesson" loading="lazy"></figure>

the work of isentropic expansion, w<sub>3-4</sub> exactly matches the work of isentropic compression w<sub>1-2</sub>. the COP of the Carnot system is given by:

<figure class="fig" id="fig-09-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-09/fig-09-04.png" alt="Figure" loading="lazy">
</figure>

<figure class="fig eq" id="eq-09-05-01"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-05-01.png" alt="Equation (9.8), as printed in the lesson" loading="lazy"></figure>

Thus the COP of the Carnot system depends only on the refrigeration (T<sub>l</sub>) and heat rejection (T<sub>h</sub>) temperatures only.

Limitations of Carnot cycle:

Carnot cycle is an idealization and it suffers from several practical limitations. One of the main difficulties with Carnot cycle employing a gas is the difficulty of achieving isothermal heat transfer during processes 2-3 and 4-1. For a gas to have heat transfer isothermally, it is essential to carry out work transfer from or to the system when heat is transferred to the system (process 4-1) or from the system (process 2-3). This is difficult to achieve in practice. In addition, the volumetric refrigeration capacity of the Carnot system is very small leading to large compressor displacement, which gives rise to large frictional effects. All actual processes are irreversible, hence completely reversible cycles are idealizations only.

## 9.5 Ideal reverse Brayton cycle

<figure class="fig" id="fig-09-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-09/fig-09-03.png" alt="Fig. 9.2(a). Schematic of a closed reverse Brayton cycle" loading="lazy">
<figcaption>Fig. 9.2(a). Schematic of a closed reverse Brayton cycle</figcaption>
</figure>

This is an important cycle frequently employed in gas cycle refrigeration systems. This may be thought of as a modification of reversed Carnot cycle, as the two isothermal processes of Carnot cycle are replaced by two isobaric heat transfer processes. This cycle is also called as Joule or Bell-Coleman cycle. Figure 9.2(a) and

(b) shows the schematic of a closed, reverse Brayton cycle and also the cycle on T-s diagram. As shown in the figure, the ideal cycle consists of the following four processes:

Process 1-2: Reversible, adiabatic compression in a compressor Process 2-3: Reversible, isobaric heat rejection in a heat exchanger Process 3-4: Reversible, adiabatic expansion in a turbine Process 4-1: Reversible, isobaric heat absorption in a heat exchanger

<figure class="fig" id="fig-09-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-09/fig-09-05.png" alt="Fig. 9.2(b). Reverse Brayton cycle in T-s plane" loading="lazy">
<figcaption>Fig. 9.2(b). Reverse Brayton cycle in T-s plane</figcaption>
</figure>

Process 1-2: Gas at low pressure is compressed isentropically from state 1 to state 2. Applying steady flow energy equation and neglecting changes in kinetic and potential energy, we can write:

<figure class="fig eq" id="eq-09-06-01"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-06-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where r<sub>p</sub> = (P<sub>2</sub>/P<sub>1</sub>) = pressure ratio

Process 2-3: Hot and high pressure gas flows through a heat exchanger and rejects heat sensibly and isobarically to a heat sink. The enthalpy and temperature of the gas drop during the process due to heat exchange, no work transfer takes place and the entropy of the gas decreases. Again applying steady flow energy equation and second T ds equation:

<figure class="fig eq" id="eq-09-06-02"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-06-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Process 3-4: High pressure gas from the heat exchanger flows through a turbine, undergoes isentropic expansion and delivers net work output. The temperature of the gas drops during the process from T<sub>3</sub> to T<sub>4</sub>. From steady flow energy equation:

<figure class="fig eq" id="eq-09-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-07-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where r<sub>p</sub> = (P<sub>3</sub>/P<sub>4</sub>) = pressure ratio

Process 4-1: Cold and low pressure gas from turbine flows through the low temperature heat exchanger and extracts heat sensibly and isobarically from a heat source, providing a useful refrigeration effect. The enthalpy and temperature of the gas rise during the process due to heat exchange, no work transfer takes place and the entropy of the gas increases. Again applying steady flow energy equation and second T ds equation:

<figure class="fig eq" id="eq-09-07-02"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-07-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

From the above equations, it can be easily shown that:

<figure class="fig eq" id="eq-09-07-03"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-07-03.png" alt="Equation (9.13), as printed in the lesson" loading="lazy"></figure>

Applying 1<sup>st</sup> law of thermodynamics to the entire cycle:

<figure class="fig eq" id="eq-09-07-04"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-07-04.png" alt="Equation (9.14), as printed in the lesson" loading="lazy"></figure>

The COP of the reverse Brayton cycle is given by:

<figure class="fig eq" id="eq-09-07-05"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-07-05.png" alt="Equation (9.15), as printed in the lesson" loading="lazy"></figure>

using the relation between temperatures and pressures, the COP can also be written as:

<figure class="fig eq" id="eq-09-07-06"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-07-06.png" alt="Equation (9.16), as printed in the lesson" loading="lazy"></figure>

From the above expression for COP, the following observations can be made:

a) For fixed heat rejection temperature (T<sub>3</sub>) and fixed refrigeration temperature (T<sub>1</sub>), the COP of reverse Brayton cycle is always lower than the COP of

<figure class="fig" id="fig-09-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-09/fig-09-06.png" alt="Fig. 9.3. Comparison of reverse Carnot and reverse Brayton cycle in T-s plane" loading="lazy">
<figcaption>Fig. 9.3. Comparison of reverse Carnot and reverse Brayton cycle in T-s plane</figcaption>
</figure>

b) COP of Brayton cycle approaches COP of Carnot cycle as T<sub>1</sub> approaches T<sub>4</sub> (thin cycle), however, the specific refrigeration effect [c<sub>p</sub>(T<sub>1</sub>-T<sub>4</sub>)] also reduces simultaneously.

c) COP of reverse Brayton cycle decreases as the pressure ratio r<sub>p</sub> increases

Actual reverse Brayton cycle:

The actual reverse Brayton cycle differs from the ideal cycle due to:

i. Non-isentropic compression and expansion processes

ii. Pressure drops in cold and hot heat exchangers

<figure class="fig" id="fig-09-07">
<img src="content/class-hvac/general/rac-iitkgp/ch-09/fig-09-07.png" alt="Fig. 9.4. Comparison of ideal and actual Brayton cycles T-s plane" loading="lazy">
<figcaption>Fig. 9.4. Comparison of ideal and actual Brayton cycles T-s plane</figcaption>
</figure>

Figure 9.4 shows the ideal and actual cycles on T-s diagram. Due to these irreversibilities, the compressor work input increases and turbine work output reduces. The actual work transfer rates of compressor and turbine are then given by:

<figure class="fig eq" id="eq-09-09-01"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-09-01.png" alt="Equation (9.18), as printed in the lesson" loading="lazy"></figure>

where η<sub>c,isen</sub> and η<sub>t,isen</sub> are the isentropic efficiencies of compressor and turbine, respectively. In the absence of pressure drops, these are defined as:

<figure class="fig eq" id="eq-09-09-02"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-09-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The actual net work input, w<sub>net,act</sub> is given by:

<figure class="fig eq" id="eq-09-09-03"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-09-03.png" alt="Equation (9.22), as printed in the lesson" loading="lazy"></figure>

thus the net work input increases due to increase in compressor work input and reduction in turbine work output. The refrigeration effect also reduces due to the irreversibilities. As a result, the COP of actual reverse Brayton cycles will be considerably lower than the ideal cycles. Design of efficient compressors and turbines plays a major role in improving the COP of the system.

In practice, reverse Brayton cycles can be open or closed. In open systems, cold air at the exit of the turbine flows into a room or cabin (cold space), and air to the compressor is taken from the cold space. In such a case, the low side pressure will be atmospheric. In closed systems, the same gas (air) flows through the cycle in a closed manner. In such cases it is possible to have low side pressures greater than atmospheric. These systems are known as dense air systems. Dense air systems are advantageous as it is possible to reduce the volume of air handled by the compressor and turbine at high pressures. Efficiency will also be high due to smaller pressure ratios. It is also possible to use gases other than air (e.g. helium) in closed systems.

## 9.6 Aircraft cooling systems

In an aircraft, cooling systems are required to keep the cabin temperatures at a comfortable level. Even though the outside temperatures are very low at high altitudes, still cooling of cabin is required due to:

i. Large internal heat generation due to occupants, equipment etc.

ii. Heat generation due to skin friction caused by the fast moving aircraft

iii. At high altitudes, the outside pressure will be sub-atmospheric. When air at this low pressure is compressed and supplied to the cabin at pressures close to atmospheric, the temperature increases significantly. For example, when outside air at a pressure of 0.2 bar and temperature of 223 K (at 10000 m altitude) is compressed to 1 bar, its temperature increases to about 353 K. If the cabin is maintained at 0.8 bar, the temperature will be about 332 K. This effect is called as ram effect. This effect adds heat to the cabin, which needs to be taken out by the cooling system.

iv. Solar radiation

For low speed aircraft flying at low altitudes, cooling system may not be required, however, for high speed aircraft flying at high altitudes, a cooling system is a must.

Even though the COP of air cycle refrigeration is very low compared to vapour compression refrigeration systems, it is still found to be most suitable for aircraft refrigeration systems as:

i. Air is cheap, safe, non-toxic and non-flammable. Leakage of air is not a problem

ii. Cold air can directly be used for cooling thus eliminating the low temperature heat exchanger (open systems) leading to lower weight

iii. The aircraft engine already consists of a high speed turbo-compressor, hence separate compressor for cooling system is not required. This reduces the weight per kW cooling considerably. Typically, less than 50% of an equivalent vapour compression system

iv. Design of the complete system is much simpler due to low pressures. Maintenance required is also less.

### 9.6.1 Simple aircraft refrigeration cycle

<figure class="fig" id="fig-09-08">
<img src="content/class-hvac/general/rac-iitkgp/ch-09/fig-09-08.png" alt="Fig. 9.5. Schematic of a simple aircraft refrigeration cycle" loading="lazy">
<figcaption>Fig. 9.5. Schematic of a simple aircraft refrigeration cycle</figcaption>
</figure>

Figure 9.5 shows the schematic of a simple aircraft refrigeration system and the operating cycle on T-s diagram. This is an open system. As shown in the T-s diagram, the outside low pressure and low temperature air (state 1) is compressed due to ram effect to ram pressure (state 2). During this process its temperature increases from 1 to

2. This air is compressed in the main compressor to state 3, and is cooled to state 4 in the air cooler. Its pressure is reduced to cabin pressure in the turbine (state 5), as a result its temperature drops from 4 to 5. The cold air at state 5 is supplied to the cabin. It picks up heat as it flows through the cabin providing useful cooling effect. The power output of the turbine is used to drive the fan, which maintains the required air flow over the air cooler. This simple system is good for ground cooling (when the aircraft is not moving) as fan can continue to maintain airflow over the air cooler.

By applying steady flow energy equation to the ramming process, the temperature rise at the end of the ram effect can be shown to be:

<figure class="fig eq" id="eq-09-11-01"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-11-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where M is the Mach number, which is the ratio of velocity of the aircraft (C) to the sonic velocity a (a= γRT<sub>1</sub> ), i.e.,

<figure class="fig eq" id="eq-09-11-02"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-11-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Due to irreversibilities, the actual pressure at the end of ramming will be less than the pressure resulting from isentropic compression. The ratio of actual pressure rise to the isentropic pressure rise is called as ram efficiency, η<sub>Ram</sub>, i.e.,

<figure class="fig eq" id="eq-09-12-01"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-12-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The refrigeration capacity of the simple aircraft cycle discussed, Q<sup>.</sup> is given by:

<figure class="fig eq" id="eq-09-12-02"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-12-02.png" alt="Equation (9.26), as printed in the lesson" loading="lazy"></figure>

where m<sup>.</sup> is the mass flow rate of air through the turbine.

### 9.6.2 Bootstrap system

Figure 9.6 shows the schematic of a bootstrap system, which is a modification of the simple system. As shown in the figure, this system consists of two heat exchangers (air cooler and aftercooler), in stead of one air cooler of the simple system. It also incorporates a secondary compressor, which is driven by the turbine of the cooling system. This system is suitable for high speed aircraft, where in the velocity of the aircraft provides the necessary airflow for the heat exchangers, as a result a separate fan is not required. As shown in the cycle diagram, ambient air state 1 is pressurized to state 2 due to the ram effect. This air is further compressed to state 3 in the main compressor. The air is then cooled to state 4 in the air cooler. The heat rejected in the air cooler is absorbed by the ram air at state 2. The air from the air cooler is further compressed from state 4 to state 5 in the secondary compressor. It is then cooled to state 6 in the after cooler, expanded to cabin pressure in the cooling turbine and is supplied to the cabin at a low temperature T<sub>7</sub>. Since the system does not consist of a separate fan for driving the air through the heat exchangers, it is not suitable for ground cooling. However, in general ground cooling is normally done by an external air conditioning system as it is not efficient to run the aircraft engine just to provide cooling when it is grounded.

Other modifications over the simple system are: regenerative system and reduced ambient system. In a regenerative system, a part of the cold air from the cooling turbine is used for precooling the air entering the turbine. As a result much lower temperatures are obtained at the exit of the cooling turbine, however, this is at the expense of additional weight and design complexity. The cooling turbine drives a fan similar to the simple system. The regenerative system is good for both ground cooling as well as high speed aircrafts. The reduced ambient system is well-suited for supersonic aircrafts and rockets.

<figure class="fig" id="fig-09-09">
<img src="content/class-hvac/general/rac-iitkgp/ch-09/fig-09-09.png" alt="Figure" loading="lazy">
</figure>

<figure class="fig" id="fig-09-10">
<img src="content/class-hvac/general/rac-iitkgp/ch-09/fig-09-10.png" alt="Fig. 9.6. Schematic of a bootstrap system" loading="lazy">
<figcaption>Fig. 9.6. Schematic of a bootstrap system</figcaption>
</figure>

Dry Air Rated Temperature (DART):

The concept of Dry Air Rated Temperature is used to compare different aircraft refrigeration cycles. Dry Air Rated Temperature is defined as the temperature of the air at the exit of the cooling turbine in the absence of moisture condensation. For condensation not to occur during expansion in turbine, the dew point temperature and hence moisture content of the air should be very low, i.e., the air should be very dry. The aircraft refrigeration systems are rated based on the mass flow rate of air at the design DART. The cooling capacity is then given by:

<figure class="fig eq" id="eq-09-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-13-01.png" alt="Equation (9.27), as printed in the lesson" loading="lazy"></figure>

where m<sup>.</sup> is the mass flow rate of air, T<sub>DART</sub> and T<sub>i</sub> are the dry air rated temperature and cabin temperature, respectively.

A comparison between different aircraft refrigeration systems based on DART at different Mach numbers shows that:

i. DART increases monotonically with Mach number for all the systems except the reduced ambient system

ii. The simple system is adequate at low Mach numbers

iii. At high Mach numbers either bootstrap system or regenerative system should be used

iv. Reduced ambient temperature system is best suited for very high Mach number, supersonic aircrafts

## Questions and answers

1. A refrigerator working on Bell-Coleman cycle (Reverse brayton cycle) operates between 1 bar and 10 bar. Air is drawn from cold chamber at -10 °C. Air coming out of compressor is cooled to 50 °C before entering the expansion cylinder. Polytropic law P.V<sup>1.3</sup> = constant is followed during expansion and compression. Find theoretical C.O.P of the origin. Take γ=1.4 and C<sub>p</sub> = 1.00 kJ/kg <sup>0</sup>C for air. (Solution)

2. An air refrigerator working on the principle of Bell-Coleman cycle. The air into the compressor is at 1 atm at -10 °C. It is compressed to 10 atm and cooled to 40 °C at the same pressure. It is then expanded to 1 atm and discharged to take cooling load. The air circulation is 1 kg/s.

<figure class="fig eq" id="eq-09-14-01"><img src="content/class-hvac/general/rac-iitkgp/ch-09/eq-09-14-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Find the following:

i) Refrigeration capacity of the system

ii) C.O.P of the system

Take γ = 1.4, C<sub>p</sub> = 1.00 kJ/kg ºC (Solution)

3. A Carnot refrigerator extracts 150 kJ of heat per minute from a space which is maintained at -20 °C and is discharged to atmosphere at 45 °C. Find the work required to run the unit. (Solution)

4. A cold storage plant is required to store 50 tons of fish.

The temperature at which fish was supplied = 35 °C Storage temperature of fish = -10 °C C<sub>p</sub> of fish above freezing point = 2.94kJ/kg°C C<sub>p</sub> of fish below freezing point = 1.26 kJ/kg°C Freezing point of fish = -5 °C Latent heat of fish = 250 kJ/kg

If the cooling is achieved within half of a day, find:

a) Capacity of the refrigerating plant

b) Carnot COP Carnot COP

c) If actual COP = find the power required to run the plant. 2.5 (Solution)

5. A boot strap cooling system of 10 tons is used in an aeroplane. The temperature and pressure conditions of atmosphere are 20 °C and 0.9 atm. The pressure of air is increased from 0.9 atm to 1.1 atm due to ramming. The pressures of air leaving the main and auxiliary compressor are 3 atm and 4 atm respectively. Isentropic efficiency of compressors and turbine are 0.85 and 0.8 respectively. 50% of the total heat of air leaving the main compressor is removed in the first heat exchanger and 30% of their total heat of air leaving the auxiliary compressor is removed in the second heat exchanger using removed air. Find:

a) Power required to take cabin load

b) COP of the system

The cabin pressure is 1.02 atm and temperature of air leaving the cabin should be greater than 25 °C. Assume ramming action to be isentropic. (Solution)

6. A simple air cooled system is used for an aeroplane to take a load of 10 tons. Atmospheric temperature and pressure is 25 °C and 0.9 atm respectively. Due to ramming the pressure of air is increased from 0.9 atm, to 1 atm. The pressure of air leaving the main compressor is 3.5 atm and its 50% heat is removed in the air-cooled heat exchanger and then it is passed through a evaporator for future cooling. The temperature of air is reduced by 10 °C in the evaporator. Lastly the air is passed through cooling turbine and is supplied to the cooling cabin where the pressure is 1.03 atm. Assuming isentropic efficiency of the compressor and turbine are 75% and 70%, find

a) Power required to take the load in the cooling cabin

b) COP of the system.

The temperature of air leaving the cabin should not exceed 25 °C. (Solution)

7. True and False

1. COP of a Carnot system depends only on the refrigeration and heat rejection temperatures only. (Answer)

2. As heat transfer from a gas can be done isothermally, Carnot cycle is easy to implement practically. (Answer)

3. For a fixed heat rejection and refrigeration temperature, the COP of a brayton cycle is lower than COP of reverse Carnot cycle. (Answer)

4. Efficiency of dense air systems are low as operating pressures are higher (Answer)

5. DART is the temperature of the air at the exit of the cooling turbine. (Answer)

6. A Simple system is adequate to handle high Mach numbers. (Answer)

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 9. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://archive.nptel.ac.in/courses/112/105/112105129).*
