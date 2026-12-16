# Lesson 22 · Condensers and Evaporators

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 26 · Refrigeration System Components: Condensers
youtube: https://www.youtube.com/watch?v=UPsH2fF7Igs
channel: nptelhrd
note: Lecture 26 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions. The video course teaches condensers and evaporators over Lectures 26–29 ([Lecture 26](https://www.youtube.com/watch?v=UPsH2fF7Igs), [Lecture 27](https://www.youtube.com/watch?v=AbA81fLXT4E), [Lecture 28](https://www.youtube.com/watch?v=dUOgKRUUc3Q), [Lecture 29](https://www.youtube.com/watch?v=ZbeRFEC6DHc)), and its split of topics is not the same as these lessons, so use the neighbouring lectures too.
```

## 22.1 Introduction

Condensers and evaporators are basically heat exchangers in which the refrigerant undergoes a phase change. Next to compressors, proper design and selection of condensers and evaporators is very important for satisfactory performance of any refrigeration system. Since both condensers and evaporators are essentially heat exchangers, they have many things in common as far as the design of these components is concerned. However, differences exists as far as the heat transfer phenomena is concerned. In condensers the refrigerant vapour condenses by rejecting heat to an external fluid, which acts as a heat sink. Normally, the external fluid does not undergo any phase change, except in some special cases such as in cascade condensers, where the external fluid (another refrigerant) evaporates. In evaporators, the liquid refrigerant evaporates by extracting heat from an external fluid (low temperature heat source). The external fluid may not undergo phase change, for example if the system is used for sensibly cooling water, air or some other fluid. There are many refrigeration and air conditioning applications, where the external fluid also undergoes phase change. For example, in a typical summer air conditioning system, the moist air is dehumidified by condensing water vapour and then, removing the condensed liquid water. In many low temperature refrigeration applications freezing or frosting of evaporators takes place. These aspects have to be considered while designing condensers and evaporators.

## 22.2 Condensers

As already mentioned, condenser is an important component of any refrigeration system. In a typical refrigerant condenser, the refrigerant enters the condenser in a superheated state. It is first de-superheated and then condensed by rejecting heat to an external medium. The refrigerant may leave the condenser as a saturated or a sub-cooled liquid, depending upon the temperature of the external medium and design of the condenser. Figure 22.1 shows the variation of refrigeration cycle on T-s diagram. In the figure, the heat rejection process is represented by 2-3’-3-4. The temperature profile of the external fluid, which is assumed to undergo only sensible heat transfer, is shown by dashed line. It can be seen that process 2-3’ is a de-superheating process, during which the refrigerant is cooled sensibly from a temperature T<sub>2</sub> to the saturation temperature corresponding condensing pressure, T<sub>3’</sub>. Process 3’-3 is the condensation process, during which the temperature of the refrigerant remains constant as it undergoes a phase change process. In actual refrigeration systems with a finite pressure drop in the condenser or in a system using a zeotropic refrigerant mixture, the temperature of the refrigerant changes during the condensation process also. However, at present for simplicity, it is assumed that the refrigerant used is a pure refrigerant (or an azeotropic mixture) and the condenser pressure remains constant during the condensation process. Process 3-4 is a sensible, sub cooling process, during which the refrigerant temperature drops from T<sub>3</sub> to T<sub>4</sub>.

<figure class="fig" id="fig-22-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-01.png" alt="Fig.22.1: Refrigeration cycle on T-s diagram" loading="lazy">
<figcaption>Fig.22.1: Refrigeration cycle on T-s diagram</figcaption>
</figure>

## 22.3 Classification of condensers

Based on the external fluid, condensers can be classified as:

a) Air cooled condensers

b) Water cooled condensers, and

c) Evaporative condensers

### 22.3.1 Air-cooled condensers

As the name implies, in air-cooled condensers air is the external fluid, i.e., the refrigerant rejects heat to air flowing over the condenser. Air-cooled condensers can be further classified into natural convection type or forced convection type.

Natural convection type:

In natural convection type, heat transfer from the condenser is by buoyancy induced natural convection and radiation. Since the flow rate of air is small and the radiation heat transfer is also not very high, the combined heat transfer coefficient in these condensers is small. As a result a relatively large condensing surface is required to reject a given amount of heat. Hence these condensers are used for small capacity refrigeration systems like household refrigerators and freezers. The natural convection type condensers are either plate surface type or finned tube type. In plate surface type condensers used in small refrigerators and freezers, the refrigerant carrying tubes are attached to the outer walls of the refrigerator. The whole body of the refrigerator (except the door) acts like a fin. Insulation is provided between the outer cover that acts like fin and the inner plastic cover of the refrigerator. It is for this reason that outer body of the refrigerator is always warm. Since the surface is warm, the problem of moisture condensation on the walls of the refrigerator does not arise in these systems. These condensers are sometimes called as flat back condensers.

The finned type condensers are mounted either below the refrigerator at an angle or on the backside of the refrigerator. In case, it is mounted below, then the warm air rises up and to assist it an air envelope is formed by providing a jacket on backside of the refrigerator. The fin spacing is kept large to minimize the effect of fouling by dust and to allow air to flow freely with little resistance.

In the older designs, the condenser tube (in serpentine form) was attached to a plate and the plate was mounted on the backside of the refrigerator. The plate acted like a fin and warm air rose up along it. In another common design, thin wires are welded to the serpentine tube coil. The wires act like fins for increased heat transfer area. Figure 22.2 shows the schematic of a wire-and-tube type condenser commonly used in domestic refrigerators. Regardless of the type, refrigerators employing natural convection condenser should be located in such a way that air can flow freely over the condenser surface.

<figure class="fig" id="fig-22-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-02.png" alt="Fig.22.2: Schematic of a wire-and-tube type condenser used in small refrigeration systems" loading="lazy">
<figcaption>Fig.22.2: Schematic of a wire-and-tube type condenser used in small refrigeration systems</figcaption>
</figure>

Forced convection type:

In forced convection type condensers, the circulation of air over the condenser surface is maintained by using a fan or a blower. These condensers normally use fins on air-side for good heat transfer. The fins can be either plate type or annular type. Figure 22.3 shows the schematic of a plate-fin type condenser. Forced convection type condensers are commonly used in window air conditioners, water coolers and packaged air conditioning plants. These are either chassis mounted or remote mounted. In chassis mounted type, the compressor, induction motor, condenser with condenser fan, accumulator, HP/LP cut-out switch and pressure gauges are mounted on a single chassis. It is called condensing unit of rated capacity. The components are matched to condense the required mass flow rate of refrigerant to meet the rated cooling capacity. The remote mounted type, is either vertical or roof mounted horizontal type. Typically the air velocity varies between 2 m/s to 3.5 m/s for economic design with airflow rates of 12 to 20 cmm per ton of refrigeration (TR). The air specific heat is 1.005 kJ/kg-K and density is 1.2 kg/m<sup>3</sup>. Therefore for 1 TR the temperature rise Δt<sub>a</sub> = 3.5167/(1.2x1.005 x 16/60) = 10.9 °C for average air flow rate of 16 cmm. Hence, the air temperature rises by 10 to 15 °C as compared to 3 to 6 °C for water in water cooled condensers.

<figure class="fig" id="fig-22-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-03.png" alt="Fig.22.3: Forced convection, plate fin-and-tube type condenser" loading="lazy">
<figcaption>Fig.22.3: Forced convection, plate fin-and-tube type condenser</figcaption>
</figure>

The area of the condenser seen from outside in the airflow direction is called face area. The velocity at the face is called face velocity. This is given by the volume flow rate divided by the face area. The face velocity is usually around 2m/s to 3.5 m/s to limit the pressure drop due to frictional resistance. The coils of the tube in the flow direction are called rows. A condenser may have two to eight rows of the tubes carrying the refrigerant. The moist air flows over the fins while the refrigerant flows inside the tubes. The fins are usually of aluminum and tubes are made of copper. Holes of diameter slightly less than the tube diameter are punched in the plates and plates are slid over the tube bank. Then the copper tubes are pressurized which expands the tubes and makes a good thermal contact between the tube and fins. This process is also known as bulleting. For ammonia condensers mild steel tubes with mild steel fins are used. In this case the fins are either welded or galvanizing is done to make a good thermal contact between fin and tube. In case of ammonia, annular crimpled spiral fins are also used over individual tubes instead of flat-plate fins. In finned tube heat exchangers the fin spacing may vary from 3 to 7 fins per cm. The secondary surface area is 10 to 30 times the bare pipe area hence; the finned coils are very compact and have smaller weight.

### 22.3.2 Water Cooled Condensers

In water cooled condensers water is the external fluid. Depending upon the construction, water cooled condensers can be further classified into:

1. Double pipe or tube-in-tube type

2. Shell-and-coil type

3. Shell-and-tube type

Double Pipe or tube-in-tube type:

Double pipe condensers are normally used up to 10 TR capacity. Figure 22.4 shows the schematic of a double pipe type condenser. As shown in the figure, in these condensers the cold water flows through the inner tube, while the refrigerant flows through the annulus in counter flow. Headers are used at both the ends to make the length of the condenser small and reduce pressure drop. The refrigerant in the annulus rejects a part of its heat to the surroundings by free convection and radiation. The heat transfer coefficient is usually low because of poor liquid refrigerant drainage if the tubes are long.

Shell-and-coil type:

These condensers are used in systems up to 50 TR capacity. The water flows through multiple coils, which may have fins to increase the heat transfer coefficient. The refrigerant flows through the shell. In smaller capacity condensers, refrigerant flows through coils while water flows through the shell. Figure 22.5 shows a shell-and-coil type condenser. When water flows through the coils, cleaning is done by circulating suitable chemicals through the coils.

Refrigerant in

<figure class="fig" id="fig-22-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-04.png" alt="Fig.22.4: Double pipe (tube-in-tube) type condenser" loading="lazy">
<figcaption>Fig.22.4: Double pipe (tube-in-tube) type condenser</figcaption>
</figure>

<figure class="fig" id="fig-22-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-05.png" alt="Fig.22.5: Shell-and-coil type condenser" loading="lazy">
<figcaption>Fig.22.5: Shell-and-coil type condenser</figcaption>
</figure>

Shell-and-tube type:

This is the most common type of condenser used in systems from 2 TR upto thousands of TR capacity. In these condensers the refrigerant flows through the shell while water flows through the tubes in single to four passes. The condensed refrigerant collects at the bottom of the shell. The coldest water contacts the liquid refrigerant so that some subcooling can also be obtained. The liquid refrigerant is drained from the bottom to the receiver. There might be a vent connecting the receiver to the condenser for smooth drainage of liquid refrigerant. The shell also acts as a receiver. Further the refrigerant also rejects heat to the surroundings from the shell. The most common type is horizontal shell type. A schematic diagram of horizontal shell-and-tube type condenser is shown in Fig. 22.6.

Vertical shell-and-tube type condensers are usually used with ammonia in large capacity systems so that cleaning of the tubes is possible from top while the plant is running.

<figure class="fig" id="fig-22-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-06.png" alt="Fig.22.6: A two-pass, shell-and-tube type condenser" loading="lazy">
<figcaption>Fig.22.6: A two-pass, shell-and-tube type condenser</figcaption>
</figure>

### 22.3.3 Evaporative condensers

In evaporative condensers, both air and water are used to extract heat from the condensing refrigerant. Figure 22.7 shows the schematic of an evaporative condenser. Evaporative condensers combine the features of a cooling tower and water-cooled condenser in a single unit. In these condensers, the water is sprayed from top part on a bank of tubes carrying the refrigerant and air is induced upwards. There is a thin water film around the condenser tubes from which evaporative cooling takes place. The heat transfer coefficient for evaporative cooling is very large. Hence, the refrigeration system can be operated at low condensing temperatures (about 11 to 13 K above the wet bulb temperature of air). The water spray countercurrent to the airflow acts as cooling tower. The role of air is primarily to increase the rate of evaporation of water. The required air flow rates are in the range of 350 to 500 m<sup>3</sup>/h per TR of refrigeration capacity.

<figure class="fig" id="fig-22-07">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-07.png" alt="Fig.22.7: Schematic of an evaporative condenser" loading="lazy">
<figcaption>Fig.22.7: Schematic of an evaporative condenser</figcaption>
</figure>

Evaporative condensers are used in medium to large capacity systems. These are normally cheaper compared to water cooled condensers, which require a separate cooling tower. Evaporative condensers are used in places where water is scarce. Since water is used in a closed loop, only a small part of the water evaporates. Make-up water is supplied to take care of the evaporative loss. The water consumption is typically very low, about 5 percent of an equivalent water cooled condenser with a cooling tower. However, since condenser has to be kept outside, this type of condenser requires a longer length of refrigerant tubing, which calls for larger refrigerant inventory and higher pressure drops. Since the condenser is kept outside, to prevent the water from freezing, when outside temperatures are very low, a heater is placed in the water tank. When outside temperatures are very low it is possible to switch-off the water pump and run only the blowers, so that the condenser acts as an air cooled condenser.

Another simple form of condenser used normally in older type cold storages is called as atmospheric condenser. The principle of the atmospheric condenser is similar to evaporative condenser, with a difference that the air flow over the condenser takes place by natural means as no fans or blowers are used. A spray system sprays water over condenser tubes. Heat transfer outside the tubes takes by both sensible cooling and evaporation, as a result the external heat transfer coefficient is relatively large. The condenser pipes are normally large, and they can be either horizontal or vertical. Though these condensers are effective and economical they are being replaced with other types of condensers due to the problems such as algae formation on condenser tubes, uncertainity due to external air circulation etc.

### 22.3.4 Air cooled vs water cooled condensers

The Salient features of air cooled and water cooled condensers are shown below in Table 22.1. The advantages and disadvantages of each type are discussed below.

| Parameter | Air<sub>o</sub> cooled | Wat<sub>o</sub>er cooled |
|---|---|---|
| Temperature difference, T<sub>C</sub> – T<sub>coolant</sub> | 6 to 22 °C <sub>3</sub> | 6 to 12 °C <sub>3</sub> |
| Volume flow rate of coolan<sup>C</sup>t per<sup>c</sup> T<sup>oo</sup>R<sup>lan</sup> <sup>t</sup> | 12 to 20 m<sup>3</sup><sub>2</sub>/min | 0.007 to 0.02<sub>2</sub> m<sup>3</sup>/min |
| Heat transfer area per TR | 10 to 15 m<sup>2</sup> | 0.5 to 1.0 m<sup>2</sup> |
| Face Velocity | 2.5 to 6 m/s | 2 to 3 m/s |
| Fan or pump power per TR | 75 to 100 W | negligible |

*Table 22.1: Comparison between air cooled and water cooled condensers*

Advantages and disadvantages:

Air-cooled condensers are simple in construction since no pipes are required for air. Further, the disposal of warm air is not a problem and it is available in plenty. The fouling of condenser is small and maintenance cost is low. However, since the specific heat of air is one fourth of that of water and density is one thousandth of that of water, volume flow rates required are very large. The thermal conductivity is small; hence heat transfer coefficient is also very small. Also, air is available at dry-bulb temperature while water is available at a lower temperature, which is 2 to 3 °C above the wet-bulb temperature. The temperature rise of air is much larger than that of water, therefore the condenser temperature becomes large and COP reduces. Its use is normally restricted to 10 TR although blower power goes up beyond 5 TR. In systems up to 3 TR with open compressors it is mounted on the same chassis as the compressor and the compressor motor drives the condenser fan also. In middle-east countries where is shortage of fresh water these are used up to 100 TR or more.

The air-cooled condensers cost two to three times more than water-cooled condensers. The water-cooled condenser requires cooling tower since water is scarce in municipality areas and has to be recycled. Water from lakes and rivers cannot be thrown back in warm state since it affects the marine life adversely. Increased first cost and maintenance cost of cooling tower offsets the cost advantage of water-cooled condenser. Fouling of heat exchange surface is a big problem in use of water.

## 22.4 Analysis of condensers

From Fig.22.1, the total heat rejected in the condenser, Q<sub>c</sub> is given by:

<figure class="fig eq" id="eq-22-12-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-12-01.png" alt="Equation: . . Qc =m(h2 −h4)=mext Cp,ext(Text,o −Text,i) (22.1)" loading="lazy"></figure>

where m<sup>.</sup> is the mass flow rate of refrigerant h<sub>2</sub>,h<sub>4</sub> are the inlet and exit enthalpies of refrigerant m<sup>.</sup> <sub>ext</sub> is the mass flow rate of the external fluid C<sub>p,ext</sub> is an average specific heat of the external fluid, and T<sub>ext,i</sub> and T<sub>ext,o</sub> are the inlet and exit temperatures of the external fluid

The required condenser area is then given by the equation:

<figure class="fig eq" id="eq-22-12-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-12-02.png" alt="Equation: Qc =U.A.ΔTm (22.2)" loading="lazy"></figure>

where U is the overall heat transfer coefficient A is the heat transfer area of the condenser, and ΔT<sub>m</sub> is mean temperature difference between refrigerant and external fluid In a typical design problem, the final objective is to find the heat transfer area A required from given input. From the above equation it can be seen that to find heat transfer area, one should know the amount of heat transfer rate across the condenser (Q<sub>c</sub>), the overall heat transfer coefficient (U) and the mean temperature difference. The heat transfer rate in the condenser depends on the refrigeration capacity of the system and system COP. The overall heat transfer coefficient depends on the type and design of condenser. The mean temperature difference depends on the operating temperature of the refrigeration system, type of the condenser and the external fluid. In a typical rating problem, the objective is to find the rate of heat transfer when other parameters are fixed.

### 22.4.1 Condenser Heat Rejection Ratio (HRR)

The heat rejection ratio (HRR) is the ratio of heat rejected to the heat absorbed (refrigeration capacity), that is,

<figure class="fig eq" id="eq-22-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-13-01.png" alt="Equation: HRR = Qc = Qe + Wc =1 + 1 (22.3) Qe Qe COP" loading="lazy"></figure>

For a fixed condenser temperature, as the evaporator temperature decreases the COP decreases and heat rejection ratio increases. For fixed evaporator temperature as the condenser temperature increases the COP decreases hence the heat rejection ratio increases. At a given evaporator and condenser temperatures, the HRR of refrigeration systems using hermetic compressors is higher than that of open compressor systems. As discussed in earlier chapters, this is due to the additional heat rejected by motor and compressor in hermetic systems. These characteristics are shown in Fig.22.8. Such curves can be drawn for all refrigerants so that the condenser heat rejection can be determined for given T<sub>e</sub>, T<sub>c</sub> and TR.

<figure class="fig" id="fig-22-08">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-08.png" alt="Fig.22.8: Variation of heat rejection ratio (HRR) with evaporator and condenser temperatures" loading="lazy">
<figcaption>Fig.22.8: Variation of heat rejection ratio (HRR) with evaporator and condenser temperatures</figcaption>
</figure>

### 22.4.2 Mean temperature difference

In a refrigerant condenser, the mean temperature difference ΔT<sub>m</sub>, between the refrigerant and the external fluid varies continuously along the length as shown in Fig.22.9. However, the heat transfer coefficient on the refrigerant side, h<sub>r</sub> is small during de-superheating (2-3) in vapour phase but temperature difference between refrigerant and coolant ΔT is large, while during condensation (3-3’) the heat transfer coefficient on refrigerant side is large and the temperature difference is small. As a result, the product h<sub>r</sub>ΔT is approximately same in both the regions; hence as an approximation one may design the condenser by assuming that condensation occurs throughout the condenser. This implies that the refrigerant temperature is assumed to remain constant at condensing temperature throughout the length of the condenser. As mentioned, this is an approximation, and is considered to be adequate for rough estimation of condenser area. However, for accurate design of condenser, one has to consider the de-superheating, condensation and subcooling regions separately and evaluate the area required for each region, and finally find the total area.

<figure class="fig" id="fig-22-09">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-09.png" alt="Fig.22.9: Variation of refrigerant and external fluid temperature in a condenser" loading="lazy">
<figcaption>Fig.22.9: Variation of refrigerant and external fluid temperature in a condenser</figcaption>
</figure>

If we assume condensation throughout the length of the condenser and also assume the pressure drop to be negligible, then the mean temperature difference is given by the Log Mean Temperature Difference (LMTD):

<figure class="fig eq" id="eq-22-15-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-15-01.png" alt="Equation: (Text,o −Text,i) LMTD= (22.4) ln⎛⎜ Tc − Text,i ⎞⎟ ⎜⎝Tc − Text,o ⎟⎠" loading="lazy"></figure>

In the above equation, T<sub>ext,i</sub> and T<sub>ext,o</sub> are the inlet and outlet temperatures of the external fluid, and T<sub>c</sub> is the condensing temperature.

### 22.4.3 Overall heat transfer coefficient

Evaluation of overall heat transfer coefficient, U is an important step in the design of a condenser. The overall heat transfer coefficient can be based on either internal area (A<sub>i</sub>) or external area (A<sub>o</sub>) of the condenser. In general we can write:

<figure class="fig eq" id="eq-22-15-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-15-02.png" alt="Equation: 1 UA=UiAi =UoAo = n (22.5) ∑Ri i=1" loading="lazy"></figure>

where R<sub>i</sub> is the heat transfer resistance of i<sup>th</sup> component

A general expression for overall heat transfer coefficient is given by:

1 1 1 Δx 1 R"f,o R"f,i

<figure class="fig eq" id="eq-22-15-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-15-03.png" alt="Equation: = = + + + +" loading="lazy"></figure>

UiAi UoAo [h(Afηf + Ab)]o kwAm [h(Afηf + Ab)]i Ao Ai

<figure class="fig eq" id="eq-22-15-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-15-04.png" alt="Equation: (22.6)" loading="lazy"></figure>

In the above expression, h is the convective heat transfer coefficient, A<sub>f</sub> and A<sub>b</sub> are the finned and bare tube areas of the heat exchanger, respectively, η<sub>f</sub> is the fin efficiency. Subscripts “i” and “o” stand for inner and outer sides, Δx is the thickness of the wall separating the refrigerant from external fluid, k<sub>w</sub> and A<sub>m</sub> are the thermal conductivity and mean area of the wall. R”<sub>f</sub> is the resistance due to fouling.

The fouling due to deposition of scale on the fin side of an air cooled condenser usually has little effect since 1/h<sub>co</sub> is rather large. In some cases an allowance may be made for imperfect contact between the fins and the tubes, however it is difficult to evaluate. It is negligible for good construction. The fouling resistance for the inside of the tube is not negligible and must be included. For an externally finned tube condenser, the overall heat transfer coefficient based on the external area, U<sub>o</sub> is given by:

<figure class="fig eq" id="eq-22-16-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-16-01.png" alt="Equation: 1 Uo = Ao +Rf,i Ao + Ao riln(ro /ri) + Ao (22.7) hi Ai Ai Ai kw [ho(Afηf + Ab)]o" loading="lazy"></figure>

In the above expression A<sub>o</sub> is the total external area (A<sub>f</sub>+A<sub>b</sub>), h<sub>i</sub> and h<sub>o</sub> are the inner and outer convective heat transfer coefficients, respectively and r<sub>i</sub>, r<sub>o</sub> are the inner and outer radii of the tube, respectively.

For water-cooled condensers without fins, the expression for overall heat transfer coefficient simplifies to:

<figure class="fig eq" id="eq-22-16-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-16-02.png" alt="Equation: 1 Uo = Ao + Rf,i Ao + Ao ri ln(do /di) + 1 (22.8) hi Ai Ai Ai kw ho" loading="lazy"></figure>

The condensation heat transfer coefficient is of the order of 7000 W/m<sup>2</sup>-K for ammonia. However it is of the order of 1700 W/m<sup>2</sup>-K for synthetic refrigerants such as R 12 and R 22, whereas the waterside heat transfer coefficient is high in both the cases for turbulent flow. Hence it is advisable to add fins on the side where the heat transfer coefficient is low. In case of R 12 and R 22 condensers the tubes have integral external fins to augment the heat transfer rate. This is easily seen if the overall heat transfer coefficient is written in terms of inside area as follows.

<figure class="fig eq" id="eq-22-16-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-16-03.png" alt="Equation: 1 = 1 + riln(do /di) + 1 Ai +Rf,i (22.9) Ui hi kw ho Ao" loading="lazy"></figure>

It can be observed that by increasing the area ratio A<sub>o</sub>/A<sub>i</sub> ,that is the outside surface area the overall heat transfer coefficient can be increased.

Fin efficiency:

In finned tube condensers, the fin efficiency depends on the type and material of the fin and on fluid flow characteristics. Expressions for fin efficiency can be derived analytically for simple geometries, however, for complex geometries, the fin efficiency has to be obtained from actual measurements and manufacturers’ catalogs. The most commonly used fin configuration is the plate-fin type as shown in Fig. 22.3. The plate-fin is often approximated with an equivalent annular fin as shown in Fig.22.10. This is done as analytical expressions and charts for the efficiency of annular fin have been obtained. Figure 22.11 shows a typical efficiency chart for annular fins. In the figure, r<sub>o</sub> and r<sub>i</sub> are the outer and inner radii of the annular fin, h<sub>o</sub> is the external heat transfer coefficient, k is the thermal conductivity of fin material and t is the thickness of the fin.

<figure class="fig" id="fig-22-10">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-10.png" alt="Fig.22.10: Approximating a plate-fin with an equivalent annular fin" loading="lazy">
<figcaption>Fig.22.10: Approximating a plate-fin with an equivalent annular fin</figcaption>
</figure>

<figure class="fig" id="fig-22-11">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-11.png" alt="Fig.22.11: Fin efficiency curves for an annular fin" loading="lazy">
<figcaption>Fig.22.11: Fin efficiency curves for an annular fin</figcaption>
</figure>

As shown in Fig.22.3, if the spacing between the tubes is B units within a row and C units between rows. Then the area of the fin is given by (B x C - πr<sub>1</sub><sup>2</sup>). Now the outer radius (r<sub>2</sub>) of an equivalent annular fin is obtained by equating the fin areas, i.e.,

<figure class="fig eq" id="eq-22-17-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-17-01.png" alt="Equation: B x C - πr12 = π( r22 - r12) ∴ r2 = √( B x C/π) (22.10)" loading="lazy"></figure>

Then the efficiency of the rectangular plate-fin is obtained from the efficiency of an equivalent annular fin having an inner radius of r<sub>1</sub> and outer radius of r<sub>2</sub> ( = √( B x C/π)).

### 22.4.4 Heat transfer areas in finned tube condensers

Figures 22.3 shows the schematic diagram of a condenser or a cooling coil with tubes and fins. The air flows through the passages formed by the fins. Figure 22.12 shows a section of the plate fin-and-tube condenser and its side

<figure class="fig" id="fig-22-12">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-12.png" alt="Fig.22.12: A portion of a plate fin-and-tube type condenser and its side view" loading="lazy">
<figcaption>Fig.22.12: A portion of a plate fin-and-tube type condenser and its side view</figcaption>
</figure>

The heat transfer takes place from the fins and the exposed part of the tube. Hence heat transfer occurs from following areas

<sub>1..</sub> Bare tube area between the consecutive fins, A<sub>b</sub>

b) Area of the fins,A<sub>f</sub>

These areas are expressed in terms per m<sup>2</sup> of face area and per row. Face area A<sub>face</sub> is the area of condenser seen from outside, the actual flow area is less than the face area since fins have finite thickness. Further, as air flows through it, it has to pass between the narrow passage between the tubes. The flow area is minimum at these locations. This will be denoted by A<sub>c</sub>. To find these areas we consider condenser of 1.0 m height and 1.0 m width as shown in Fig.22.12, so that the face area is 1 m<sup>2</sup>. All the dimensions are in mm. Following nomenclature is used.

B: Vertical spacing between the tubes in a row, mm C: Spacing between the tube in different rows, mm t: Thickness of the fins, mm D: Centre-to center spacing between the fins, mm d<sub>o</sub>: Outer diameter of the tubes, mm d<sub>i</sub> : Inner diameter of the tubes, mm

No. of tubes per m height = (1000/B) (tubes per m<sup>2</sup> face area per row) No. of fin passages per m width = (1000/D) (no. of passages per m<sup>2</sup> face area) No. of fins per m<sup>2</sup> face area = 1 + 1000/D ≈ 1000/D Width of each passage = (D – t) /1000 (in meters)

Then the various areas are as follows:

Bare tube area, A<sub>b</sub> = (tube perimeter) x (number of fin passages) x (number of tubes) x (width of each passage) = (π d<sub>o</sub>/1000) (1000/D) (1000/B) (D –t)/1000

<figure class="fig eq" id="eq-22-19-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-19-01.png" alt="Equation: D− t Ab = πdo m2 per m2 face area per row (22.11) DB" loading="lazy"></figure>

Fin Area, A<sub>f</sub> = (number of fins) (two sides of fins){width of fin per row – number of tubes x area of cross section of each tube)} = (1000/D)(2){1 x C/1000 – (1000/B) π(d<sub>o</sub>/1000)<sup>2</sup>/4]

<figure class="fig eq" id="eq-22-19-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-19-02.png" alt="Equation: Af = 2 ⎡⎢C− πd2o ⎤⎥ m2 per m2 face area per row (22.12) D ⎢⎣ 4B ⎥⎦" loading="lazy"></figure>

Minimum flow area, A<sub>c</sub> = (number of fin passages) x (width of each passage) x (height – number of tubes per row x diameter of tube) = (1000/D){(D – t)/1000}{1 – (1000/B)(d<sub>o</sub>/1000)}

<figure class="fig eq" id="eq-22-19-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-19-03.png" alt="Equation: Ac = DD− t ⎡⎢⎣1− dBo ⎤⎥⎦ m2 per m2 face area per row (22.13)" loading="lazy"></figure>

Total heat transfer area A<sub>o</sub> = Bare tube area + Fin area

<figure class="fig eq" id="eq-22-19-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-19-04.png" alt="Equation: Ao = Ab+ Af m2 per m2 face area per row (22.14)" loading="lazy"></figure>

Wetted Perimeter, P = total heat transfer area/length in flow direction

<figure class="fig eq" id="eq-22-19-05"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-19-05.png" alt="Equation: P = Ao/(C/1000) (22.15)" loading="lazy"></figure>

Hydraulic diameter, D<sub>h</sub> = 4 A<sub>c</sub>/wetted perimeter

<figure class="fig eq" id="eq-22-20-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-20-01.png" alt="Equation: Dh = 4CAc (22.16) 1000 Ao" loading="lazy"></figure>

The Reynolds number and the Nusselt numbers are based upon hydraulic diameter.

Inside heat transfer area, A<sub>i</sub> = (πd<sub>i</sub>/1000) x (Number of tubes) = πd<sub>i</sub>/B

<figure class="fig eq" id="eq-22-20-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-20-02.png" alt="Equation: Ai = πdi/B (22.17)" loading="lazy"></figure>

### 22.4.5 Estimation of heat transfer coefficients

1.. Air side heat transfer coefficients in air cooled condensers:

1.. Flow over finned surfaces:

As discussed before, in these condensers, the refrigerant flows through the tubes, while air flows over the finned tubes. The forced convection heat transfer coefficient for the air-side depends upon, the type of fins, fin spacing, fin thickness tube diameters etc. It can be evaluated experimentally for particular fin and tube arrangement. Kays and London (1955) have carried out extensive measurements on different types of fin and tube arrangements. They have presented the data in the forms of plot of Colburn j-factor (St.Pr<sup>2/3</sup>) vs. Reynolds number (Re) for various geometries. On the average, following correlation is a good fit to their data for various geometries.

<figure class="fig eq" id="eq-22-20-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-20-03.png" alt="Equation: Nu = 0.117Re0.65 Pr1/3 (22.17)" loading="lazy"></figure>

The Nusselt number and Reynolds numbers are based upon hydraulic diameter defined earlier in Eqn.(22.16).

Another simple expression has been proposed Air conditioning and Refrigeration Institute, Arlington Va.(1972) , which is as follows

<figure class="fig eq" id="eq-22-20-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-20-04.png" alt="Equation: ho = 38 Vf 0.5 (22.18)" loading="lazy"></figure>

Where, V<sub>f</sub> is the face velocity in m/s and h<sub>o</sub> is in W/m<sup>2</sup>.K

b) Correlations for Pressure drop

Rich (1974) has carried out extensive measurements over the fin-tube heat exchangers and has given pressure drop plots. A correlation fitted to his data is given in Table 22.2 for various fin spacing for pressure drop in Pa per row. The velocity is the face velocity in m/s

| Number of fins/m | 315 | 394 | 472 | 531 |
|---|---|---|---|---|
| Δp (Pa per row) | 7.15 V<sup>1.56</sup> | 8.5V<sup>1.56</sup> | 9.63 V<sup>1.56</sup> | 11 V1.56 |

*Table 22.2: Pressure drop correlations for various fin spacings (Rich,1974)*

ii. Flow over tube banks:

a) Heat transfer

Grimson has given correlations for average heat transfer coefficient for forced convection from tube banks in cross flow for staggered as well as in-line arrangement of tubes as shown in Fig. 22.13. As mentioned earlier, face area A<sub>f</sub> of the heat exchanger is the area seen from the flow direction and Q<sub>f</sub> is the volume flow rate of flow then face velocity V<sub>f</sub> is given by:

<figure class="fig" id="fig-22-13">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-13.png" alt="Fig.22.13: Schematic diagram of plate find-and-tube condenser with Tubes-in-line and tubes staggered" loading="lazy">
<figcaption>Fig.22.13: Schematic diagram of plate find-and-tube condenser with Tubes-in-line and tubes staggered</figcaption>
</figure>

The maximum velocity occurs between the tubes since the tubes block a part of the flow passage. If B is the spacing between tubes in the face and C is the tube spacing between rows, and d<sub>o</sub> is the tube diameter then maximum velocity is given by

<figure class="fig eq" id="eq-22-22-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-22-01.png" alt="Equation: Vmax = Vf B/(B – do) (22.20)" loading="lazy"></figure>

The Reynolds and Nusselt number are defined as follows for this case:

<figure class="fig eq" id="eq-22-22-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-22-02.png" alt="Equation: Re = ρVmax do and Nu= hdo (22.21) μ k" loading="lazy"></figure>

The Grimson’s correlation is as follows

<figure class="fig eq" id="eq-22-22-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-22-03.png" alt="Equation: Nu = C Ren Pr1/3 (22.22)" loading="lazy"></figure>

Where the constants C and n are dependent upon Reynolds number and are given in Table 22.3.

| Reynolds number, Re | Constant C | Constant n |
|---|---|---|
| 0.4 to 4 | 0.989 | 0.33 |
| 4 to 40 | 0.911 | 0.385 |
| 40 to 4000 | 0.683 | 0.466 |
| 4000 to 40000 | 0.193 | 0.618 |
| 40000 to 400000 | 0.0266 | 0.805 |

*Table 22.3: Values of constants C and ‘n’ used in Eqn.(22.22)*

b) Pressure drop

O.L. Pierson and E.C. Huge have given the correlation for pressure drop for flow over tube banks as follows:

<figure class="fig eq" id="eq-22-22-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-22-04.png" alt="Equation: Δp = fNV 2/2 (22.23)" loading="lazy"></figure>

Where, f is the friction factor and N is the number of rows. The friction factor is given by <sub>−0.15</sub> ⎡ 0.32b ⎤ f = Re ⎢⎣0.176+(a−1)<sup>0.43</sup> +1.13/b⎥⎦ fortubes in−line

<figure class="fig eq" id="eq-22-22-05"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-22-05.png" alt="Equation: −0.16 ⎡ 0,47 ⎤ f = Re ⎢1.0+ 1.08 ⎥ forstaggered tubes (22.24) ⎣ (a−1) ⎦" loading="lazy"></figure>

where, a=B/d<sub>o</sub> and b = C/d<sub>o</sub>

iii. Free convection over hot, vertical flat plates and cylinders:

Constant wall temperature:

<figure class="fig eq" id="eq-22-22-06"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-22-06.png" alt="Equation: AverageNusselt number,N_uL = ⎛⎜⎜h_cL⎞⎟⎟=c(GrLPr)n = cRaLn (22.25) ⎜ kf ⎟ ⎝ ⎠" loading="lazy"></figure>

where c and n are 0.59 and ¼ for laminar flow (10<sup>4</sup> < Gr<sup>L</sup>.Pr < 10<sup>9</sup>) and 0.10 and ⅓ for turbulent flow (10<sup>9</sup> < Gr<sup>L</sup>.Pr < 10<sup>13</sup>)

In the above equation, Gr<sub>L</sub> is the average Grashoff number given by:

<figure class="fig eq" id="eq-22-23-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-23-01.png" alt="Equation: gβ (T -T ) L 3 Average Grashoff Number GrL = w ∞ (22.26) υ2" loading="lazy"></figure>

where g is the acceleration due to gravity, β is volumetric coefficient of thermal expansion, T<sub>w</sub> and T<sub>∞</sub> are the plate and the free stream fluid temperatures, respectively and ν is the kinematic viscosity. Correlations for other conditions are presented in Chapter 7.

b) Water side heat transfer coefficients in water cooled condensers:

In water cooled condensers, the water flows through the tubes. The water flow is normally turbulent, hence one can use Dittus-Boelter equation given by:

<figure class="fig eq" id="eq-22-23-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-23-02.png" alt="Equation: Nud = 0.023 Red0.8 Pr0.4 (22.27)" loading="lazy"></figure>

If the viscosity variation is considerable, then one can use Seider-Tate equation given by:

<figure class="fig eq" id="eq-22-23-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-23-03.png" alt="Equation: Nud = 0.036 Red0.8 Pr1/3 (μ/μw)0.14 (22.28)" loading="lazy"></figure>

If the Reynolds number on water side is less than 2300, then the flow will be laminar, hence one has to use the correlations for laminar flow. For example, if the flow is laminar and not fully developed, then one can use Hausen’s correlation given by:

<figure class="fig eq" id="eq-22-23-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-23-04.png" alt="Equation: Nud =3.66+ 0.0668(Di /L)Pe (22.29) 2 1+0.04[(Di /L)Pe] 3" loading="lazy"></figure>

where Pe is the Peclet number = Re<sub>d</sub>.Pr

1.. Condensation heat transfer coefficient:

When refrigerant vapour comes in contact with the surface whose temperature is lower than the saturation temperature of refrigerant at condenser pressure, the refrigerant condenses. Depending upon the type of the surface, condensation can be filmwise or dropwise. Even though dropwise condensation yields higher heat transfer coefficients compared to filmwise condensation, normally design calculations are based on filmwise condensation. This is due to the reason that it is difficult to maintain dropwise condensation continuously as the surface characteristics may undergo change with time. In filmwise condensation, the condensed refrigerant liquid forms a film over the condensing surface. This liquid film resists heat transfer, hence, for high condensation heat transfer rates, the thickness of the liquid film should be kept as small as possible. This requires continuous draining of condensed liquid so that the vapour has better contact with the heat transfer surface of the condenser. Since the rate at which condensed liquid is drained depends among other factors on the orientation of the surface, the condensation heat transfer coefficients vary widely with orientation.

Outside Horizontal Tubes

A typical correlation known as Nusselt’s correlation for film-wise condensation outside a bank of horizontal tubes is as follows:

<figure class="fig eq" id="eq-22-24-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-24-01.png" alt="Equation: h0 =0.725⎡⎢k3f ρf(ρf −ρg)ghfg ⎤⎥0.25(22.30) ⎢⎣ ND0μfΔt ⎥⎦" loading="lazy"></figure>

The density of liquid is much more than that of vapour hence this may be approximated by

<figure class="fig eq" id="eq-22-24-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-24-02.png" alt="Equation: ho =0.725⎡⎢k3f ρ2f ghfg⎤⎥1/4 (22.31) ⎢⎣ NDoμfΔt ⎥⎦" loading="lazy"></figure>

This expression is exactly valid for still vapour. In this expression subscript f refers to the properties of saturated liquid, which are evaluated at mean film temperature of (t<sub>wo</sub> + t<sub>r</sub> )/2. D<sub>0</sub> is the outer diameter of the tube and N is the average number of tubes per column.

Some of the features of this correlation are as follows:

i. As thermal conductivity k<sub>f</sub> increases, the heat transfer coefficient increases since conduction thermal resistance of the condensate film decreases.

ii. Similarly a decrease in viscosity or increase in density will offer less frictional resistance and cause rapid draining of the condensate, thereby causing an increase in heat transfer coefficient.

iii. A high value of latent heat h<sub>fg</sub> means that for each kW of heat transfer there will be smaller condensate thickness and higher heat transfer coefficient.

iv. An increase in diameter means larger condensate thickness at the bottom and hence a smaller heat transfer coefficient.

v. A large value of temperature difference will lead to more condensation and larger condensate thickness and will lead to a smaller heat transfer coefficient

vi. An increase in number of tubes will lead to larger condensate thickness in the lower tubes leading to smaller heat transfer coefficient In actual practice the vapour will not be still but it will move with some velocity and the condensate will splash and ripples will be caused which may lead to larger value of heat transfer coefficient. Hence the above equation gives a very conservative estimate of condensation heat transfer coefficient.

Outside Vertical Tube :

For laminar flow the average heat transfer coefficient by Nusselt’s Correlation for condensation over a vertical tube is as follows

<figure class="fig eq" id="eq-22-25-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-25-01.png" alt="Equation: h0 =1.13⎢k3f ρf(ρf −ρg)ghfg ⎤⎥0.25 where L is the tube length (22.32) ⎡ ⎢⎣ LμfΔt ⎥⎦" loading="lazy"></figure>

This may be used in laminar flow up to Re<sub>f</sub> = 1800, where Re<sub>f</sub> = 4m /(πμ<sub>f</sub> D) Kirkbride has rearranged this in terms of condensation number Co, which is defined as follows:

<figure class="fig eq" id="eq-22-25-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-25-02.png" alt="Equation: 1 Co=h0 ⎡⎢⎢⎣k3fμρ2f2fg⎤⎥⎥⎦ 3 = 1.514Ref−1/3= 1.514 Ref – 1 / 3 (22.33)" loading="lazy"></figure>

For turbulent flow : Re<sub>f</sub> > 1800 , the Kirkbride Correlation is as follows:

<figure class="fig eq" id="eq-22-25-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-25-03.png" alt="Equation: 1 Co= h0 ⎡⎢⎢⎣k3fμρ2f2fg⎤⎥⎥⎦ 3 = 0.0077Re0f.4 (22.34)" loading="lazy"></figure>

Condensation Inside Tubes

Condensation heat transfer inside tube causes a reduction in the area of condensation due to liquid collecting in the bottom of the tubes. The draining of the condensate may retard or accelerate the vapour flow depending upon whether it flows in same direction as the vapour or in opposite direction. Here flow rate of vapour considerable influences the heat transfer coefficient.

1.. Chaddock and Chato‘s Correlation

Chaddock and Chato suggested that condensation heat transfer coefficient inside tubes is 0.77 times that of Nusselt’s heat transfer coefficient outside the tubes particularly if the vapour Reynolds number Re<sub>g</sub> = 4m /(πμ<sub>g</sub> D<sub>i</sub>) < 35000. This gives the average value of heat transfer coefficient over the length of the tube.

<figure class="fig eq" id="eq-22-25-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-25-04.png" alt="Equation: HTP = 0.77 h0 (22.35) 0.25 hTP =0.555⎡⎢k3fρf(ρf −ρg)gh′fg⎤⎥ ⎢⎣ DiμfΔt ⎥⎦ (22.36)" loading="lazy"></figure>

Where the modified enthalpy of evaporation is defined as h′<sub>fg</sub> = h<sub>fg</sub> + 3 C<sub>pf</sub> Δt/8, Δt is the difference between the temperature of condensing refrigerant and temperature of the surface.

(b) Cavallini Zecchin Correlation

This correlation represents the condensation heat transfer coefficient in a manner similar to Dittus-Boelter equation for turbulent flow heat transfer inside tubes. The constant is different from that equation and an equivalent Reynolds number is used to take care of two-phase flow and incomplete condensation. The local values of heat transfer coefficient can also be found if the quality distribution is known.

<figure class="fig eq" id="eq-22-26-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-26-01.png" alt="Equation: hTP =0.05Re0e.q8Prf0.33kf /Di 0.5 Reeq =Ref (1− x)+x⎛⎜⎜⎝μμgf ⎞⎟⎟⎠⎛⎜⎜⎝ρρgf ⎞⎟⎟⎠ Reg 4m(cid:5) 4m(cid:5) (22.37) Where, Reg = and Ref = πDiμg πDiμf" loading="lazy"></figure>

© Traviss et al. Correlation

This correlation uses Lockhart-Martinelli parameter, which takes into account incomplete condensation. This can also be used for evaluation of local heat transfer coefficient if the quality of mixture is known. The correlation covers a wide range of Reynolds numbers defined as Re<sub>l</sub> = (1-x) Re<sub>f</sub>, where Re<sub>f</sub> is the Reynolds number if all the refrigerant flows in liquid phase.

<figure class="fig eq" id="eq-22-26-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-26-02.png" alt="Equation: Nu=⎡⎢Prf Rel0.9 ⎤⎥Ftt :for 0.15 Ftt 15 (22.38) ⎢⎣ F2 ⎥⎦" loading="lazy"></figure>

Ftt =0.15 [X−tt1+2.85X−tt0.467] and F2 =0.707Prf Rel for Rel <50 where, Rel =(1− x)Ref F2 =5Prf +5ln [1+Prf(0.09636Rel0.585−1)] : 50 <Rel <1125 F2 =5Prf +5ln[1+ 5Prf ]+2.5ln[0.00313Rel0.812] :Rel >1125 Xtt =[(1− x)/x]0.9 (ρg /ρf)0.5 (μf /μg)0.1 = Lockhart-Martinelli parameter

1.. Shah’s Correlation

This correlation takes into account the pressure of the refrigerant also in addition to the quality of the mixture. This can also be used to find the local condensation heat transfer coefficient. The heat transfer coefficient is a product of heat transfer coefficient given by Dittus-Boelter equation and an additional term.

hTP = hL ⎡⎢⎢⎣(1− x)0.8 + 3.8x0.7p6r0(.138− x)0.04 ⎤⎥⎥⎦ where,pr =p/pcritical =reduced pressure

<figure class="fig eq" id="eq-22-27-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-27-01.png" alt="Equation: hL = 0.023Re0f.8 Prf0.4 kf /Di (22.40)" loading="lazy"></figure>

hTP =hTP[0.55 +2.09/pr0.38] : avg valueofh.t.coeff.atx =0.5

1.. Akers, Dean and Crosser Correlation

Akers, Dean and Crosser have proposed following correlation when the rate of condensation or the length is very large. This is very similar to Dittus-Boelter correlation for turbulent heat transfer in tubes, except the constant is different.

<figure class="fig eq" id="eq-22-27-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-27-02.png" alt="Equation: hkDfi = 5.03Rem13Prf13 :Reg 5x104 1 = 0.0265Rem0.8Prf 3 :Reg 5x104 where Rem =Ref [1+ (ρf /ρg)0.5] (22.41)" loading="lazy"></figure>

In this correlation the heat transfer coefficient is independent of temperature difference and it increases with the increase in liquid Reynolds number, Re<sub>f</sub>. Sometimes, it overestimates the heat transfer coefficient.

Fouling Factor

The condenser tubes are clean when it is assembled with new tubes. However with usage some scale formation takes place in all the tubes and the value of overall heat transfer coefficient decreases. It is a standard practice to control the hardness of water used in the condenser. Even then it is good maintenance practice to de-scale the condenser once a year with 2% HCl or muric acid solution. Stoecker suggests the following values of deposit coefficients.

<figure class="fig eq" id="eq-22-27-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-27-03.png" alt="Equation: R’’f. = 0.00009 m2.K/W for R12 and R-22 with copper tubes R’’f. = 0.000178 m2.K/W for steel tubes with ammonia" loading="lazy"></figure>

## 22.5 Effect of air and non-condensables

This is usually a problem with high boiling point refrigerants such as R 11, R 113 and R718 (water), which operate under vacuum leading to air leakage into the system. In addition, some air may be left behind before the system is evacuated and charged with refrigerant. If some non-condensable gases or air enters the system, it will collect in the condenser where they affect performance in two ways:

1. Condensation takes place at saturation pressure corresponding to condenser pressure, which will be the partial pressure of refrigerant in mixture of refrigerant and air in this case. The air will have its partial pressure proportional to its amount in the condenser. The total pressure will be the sum of these two partial pressures, which will be high and the compressor has to work against this pressure ratio hence the work requirement will increase.

2. Non-condensable gases do not diffuse throughout the condenser as the refrigerant condenses. They cling to the tubes and reduce the precious heat transfer area. The reduction in heat transfer area causes the temperature difference between cold water and refrigerant to increase.

This raises the condenser temperature and the corresponding pressure thereby reducing the COP.

## 22.6 Optimum condenser pressure for lowest running cost

The total running cost of a refrigeration system is the sum of costs of compressor power and the cost of water. The cost of water can be the cost of municipal water or the cost of running a cooling tower. The compressor power increases as the condenser temperature or the pressure increases for fixed evaporator temperature. The water from a cooling tower is usually available at a fixed temperature equal to wet-bulb temperature of air plus the approach of the cooling tower. As the condenser temperature increases the overall log mean temperature difference increases, as a result lower mass flow rate of cooling water is required. This reduces the cost of water at higher condenser temperatures. Figure 22.14 shows the general trend of the total running cost of a refrigeration system. It is observed that there is a condenser pressure at which the running cost is minimum and it is recommended that the system should be run at this pressure. A complete analysis of the cost should actually be carried out which should include the first cost of the whole system, the interest on capital, the depreciation, the maintenance cost the operator cost etc. The final selection of the system and operating conditions should be such that the cost is the least over the running life of the system.

<figure class="fig" id="fig-22-14">
<img src="content/class-hvac/general/rac-iitkgp/ch-22/fig-22-14.png" alt="Fig.22.14: Variation of total running cost of a refrigeration system with condensing pressure" loading="lazy">
<figcaption>Fig.22.14: Variation of total running cost of a refrigeration system with condensing pressure</figcaption>
</figure>

## Questions and answers

1. Which of the following statements are TRUE?

a) Natural convective type condensers are used in small capacity systems as the overall heat transfer coefficient obtained is small

b) Compared to natural convection type, forced convection type condensers have smaller weight per unit capacity

c) Evaporative condensers are normally used in small capacity systems

d) Compared to water-cooled condensers, the water consumption is high in evaporative condensers

**Ans.** : a) and b)

2. Which of the following statements are TRUE?

a) Compared to water cooled condensers, the maintenance cost is low in air cooled condensers

b) Normally, systems with water cooled condensers operate at lower condensing temperature as compared to systems with air cooled condensers

c) The initial cost of water cooled condenser is high compared to air cooled condenser

d) All of the above

**Ans.** : d)

3. Which of the following statements are TRUE?

a) Heat Rejection Ratio increases as evaporator temperature increases and condenser temperature decreases

b) Heat Rejection Ratio increases as evaporator temperature decreases and condenser temperature increases

c) For the same evaporator and condenser temperatures, Heat Rejection Ratio of open type compressors is small compared to hermetic compressors

d) The required size of condenser increases as Heat Rejection Ratio decreases

**Ans.** : b) and c)

4. The approximation of constant temperature in a condenser generally holds good as:

a) The heat transfer coefficient in de-superheating zone is larger than that in condensing zone

b) The heat transfer coefficient in de-superheating zone is smaller than that in condensing zone

c) The temperature difference between refrigerant and external fluid in de-superheating zone is large compared to condensing zone

d) The temperature difference between refrigerant and external fluid in de-superheating zone is small compared to condensing zone

**Ans.** : b) and c)

5. Which of the following statements is TRUE?

a) In water-cooled condensers using ammonia, fins are used on refrigerant side due to low condensing heat transfer coefficient

b) In water-cooled condensers using synthetic refrigerants, fins are used on refrigerant side due to low condensing heat transfer coefficient

c) Fouling resistance on external fluid side is negligible in water-cooled condensers

d) Fouling resistance on external fluid side is negligible in air-cooled condensers

**Ans.** : b) and d)

6. Presence of non-condensible gases in a condenser:

a) Increases the condenser pressure

b) Decreases condenser pressure

c) Increases resistance to heat transfer

d) Decreases COP

**Ans.** : a), b) and d)

7. The average condensing heat transfer coefficient for a refrigerant condensing on a single horizontal tube is found to be 4000 W/m<sup>2</sup>.K. Now another tube is added directly below the first tube. Assuming everything else to remain constant, what will be the new average condensing heat transfer coefficient?

**Ans.** : From Nusselt’s correlation for condensation heat transfer coefficient on the outside of a horizontal tube, we find that when everything else remains constant:

⎡1⎤1/4 ho ∝ ⎢⎣N⎥⎦ where N is the number of tubes in a vertical row.

From the above equation, the ratio of condensing heat transfer coefficient with 1 tube and 2 tubes is given by:

<figure class="fig eq" id="eq-22-31-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-31-01.png" alt="Equation: ho,2 ⎡1⎤1/4 ho,1 = ⎢⎣2⎥⎦ = 0.8409 ⇒ ho,2 = ho,1 x 0.8409 = 3363.6 W/m2.K (Ans.)" loading="lazy"></figure>

8. A refrigeration system of 55 kW cooling capacity that uses a water-cooled condenser has a COP of 5.0. The overall heat transfer coefficient of the condenser is 450 W/m<sup>2</sup>.K and a heat transfer area of 18 m<sup>2</sup>. If cooling water at a flow rate of 3.2 kg/s enters the condenser at a temperature of 30 °C, what is the condensing temperature? Take the specific heat of water as 4.18kJ/kg.K.

**Ans.** :

The Heat Rejection Ratio of the system is equal to:

<figure class="fig eq" id="eq-22-31-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-31-02.png" alt="Equation: HRR = 1 + 1/COP = 1.2" loading="lazy"></figure>

Hence condenser heat rejection rate, Q<sub>c</sub>

<figure class="fig eq" id="eq-22-31-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-31-03.png" alt="Equation: Qc = Refrigeration capacity x HRR = 66 kW" loading="lazy"></figure>

Hence the LMTD of the condenser is equal to:

<figure class="fig eq" id="eq-22-31-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-31-04.png" alt="Equation: LMTD = Qc/(U.A) = 8.148oC The exit temperature of water, Tw,e = Tw,i + Qc/(mwxcp) = 34.93oC" loading="lazy"></figure>

From the expression for LMTD; LMTD = (Tw,e-Tw,i)/[ln(Tc-Tw,i)/(Tc-Tw,e)]

<figure class="fig eq" id="eq-22-31-05"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-31-05.png" alt="Equation: We find condensing temperature, Tc = 40.86oC (Ans.)" loading="lazy"></figure>

9. Find the length of tubes in a two pass 10 TR Shell-and-Tube R-22 based, water-cooled condenser with 52 tubes arranged in 13 columns. The Heat Rejection Ratio (HRR) is 1.2747. The condensing temperature is 45 °C. Water inlet and outlet temperature are 30 °C and 35 °C respectively. The tube outer and inner diameters are 14.0 and 16.0 mm respectively.

**Ans.** : Average properties of R 22 and water are:

Water R 22 μw = 7.73 x 10-4 kg/m-s μf = 1.8 x 10-4 kg/m-s kw = 0.617 W/m-K kf = 0.0779 W/m-K ρw = 995.0 kg/m3 ρf = 1118.9 kg/m3 Cpw = 4.19 kJ/kg-K hfg = 160.9 kJ/kg Prw = 5.25

The fouling resistance on water side and thermal conductivity of copper are:

R”<sub>f,i</sub> = 0.000176 m2-K/W kcu = 390 W/m-K

•Heat transfer rate in condenser, Qc

<figure class="fig eq" id="eq-22-32-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-32-01.png" alt="Equation: Qc = HRR.Qe = 1.2747 X 10 X 3.5167 = 44.83 kW" loading="lazy"></figure>

•Required mass flow rate of water, mw

<figure class="fig eq" id="eq-22-32-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-32-02.png" alt="Equation: Qc = mwCp,w(Tw,o-Tw,i) mw=Qc/Cp,w(Tw,o-Tw,i) = 44.83/4.19X5 = 2.14 kg/s" loading="lazy"></figure>

Since it is a 2-pass condenser with 52 tubes, water flow through each tube is given by:

<figure class="fig eq" id="eq-22-32-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-32-03.png" alt="Equation: mw,i = mw/26 = 0.0823 kg/s" loading="lazy"></figure>

Reynolds number for water side, Rew

<figure class="fig eq" id="eq-22-32-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-32-04.png" alt="Equation: Rew = 4mw,i/(πdiμw) = 4682.6 (⇒Turbulent flow)" loading="lazy"></figure>

Heat transfer coefficient on water side, hi •From Dittus-Boelter Equation:

<figure class="fig eq" id="eq-22-33-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-33-01.png" alt="Equation: Nuw = (hidi/kw) = 0.023Rew0.8Prw0.4 = 68.96 hi = Nuw X kw/di = 3039 W/m2.K" loading="lazy"></figure>

Condensation heat transfer coefficient, ho

Nusselt’s correlation will be used to estimate h<sub>o</sub>:

<figure class="fig eq" id="eq-22-33-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-33-02.png" alt="Equation: Number of tubes per row, N = 52/13 = 4" loading="lazy"></figure>

Substituting the above and other property values in Nusselt’s correlation, we obtain:

<figure class="fig eq" id="eq-22-33-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-33-03.png" alt="Equation: ho = 2175/ΔT0.25" loading="lazy"></figure>

ΔT = Tref-Ts is not known a priori, hence, a trial-and-error method has to be used

For water-cooled condensers without fins; the overall heat transfer coefficient is given by:

<figure class="fig eq" id="eq-22-33-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-33-04.png" alt="Equation: 1 Uo = Ao + Rf,i Ao + Ao ri ln(do /di) + 1 hi Ai Ai Ai kw ho" loading="lazy"></figure>

Substituting the values of various parameters, we obtain:

<figure class="fig eq" id="eq-22-33-05"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-33-05.png" alt="Equation: 1 1 =0.0005781+ Uo ho" loading="lazy"></figure>

First trial: Assume ΔT = 5 °C

Then condensation heat transfer coefficient,

<figure class="fig eq" id="eq-22-33-06"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-33-06.png" alt="Equation: ho = 2175/ΔT0.25 = 1454.5 W/m2.K" loading="lazy"></figure>

Then the overall heat transfer coefficient is given by:

<figure class="fig eq" id="eq-22-33-07"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-33-07.png" alt="Equation: (1/Uo) = 0.0005781+(1/ho) = 0.0012656 m2K/W Hence, Uo = 790.2 W/m2.K" loading="lazy"></figure>

<figure class="fig eq" id="eq-22-34-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-34-01.png" alt="Equation: Qc = UoAoLMTD = 44.83 kW LMTD = (Tw,o-Tw,i)/[ln(Tc-Tw,i)/(Tc-Tw,o)] = 12.33 K Therefore, Ao = 4.6 m2" loading="lazy"></figure>

Now we have cross-check for the initially assumed value of ΔT = 5 °C:

<figure class="fig eq" id="eq-22-34-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-34-02.png" alt="Equation: ΔT = Qc/(ho.Ao)" loading="lazy"></figure>

<figure class="fig eq" id="eq-22-34-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-34-03.png" alt="Equation: •Substituting the value; ΔTcalc = 6.7 K" loading="lazy"></figure>

Since the calculated value is not equal to the assumed value, we have to repeat the calculation with ΔT = 7 K (Second trial)

Repeating the above calculations with ΔT of 7K, we obtain ΔTcalc = 6.96 K

Since, this value is sufficiently close to the 2nd guess value of 7K, it is not necessary to repeat the calculations.

For 7 K temperature difference, we obtain the value of Uo to be 754 W/m2.K From the values of Uo, LMTD and Qc, we obtain;

<figure class="fig eq" id="eq-22-34-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-34-04.png" alt="Equation: Ao = 4.82 m2" loading="lazy"></figure>

<figure class="fig eq" id="eq-22-34-05"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-34-05.png" alt="Equation: Now, Ao = 56πdoL Hence, length of each tube, L = 1.713 m (Ans.)" loading="lazy"></figure>

10. Determine the required face area of an R 12 condenser for 5 TR refrigeration plant. The condensing temperature is 40 °C, the system COP is 4.9 and refrigeration effect is 110.8 kJ/kg. Air at an inlet temperature of 27 °C flows through the condenser with a face velocity of 2.5 m/s. The inside and outside diameters of the tubes are 11.26 and 12.68 mm, respectively. Fin efficiency is

0.73. Other dimensions with reference to Fig. 22.12 are:

<figure class="fig eq" id="eq-22-34-06"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-34-06.png" alt="Equation: B = 43 mm; C = 38 mm, D = 3.175 mm, t = 0.254 mm" loading="lazy"></figure>

**Ans.** : Various heat transfer areas are:

1.Bare area, Ab: (m2 per row per m2 face area)

<figure class="fig eq" id="eq-22-35-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-35-01.png" alt="Equation: D − t 3.175 − 0.254 Ab = πdo = 3.14159(12.68) = 0.8523 BD 43x3.175" loading="lazy"></figure>

2. Fin area, Af: (m2 per row per m2 face area)

<figure class="fig eq" id="eq-22-35-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-35-02.png" alt="Equation: Af = 2 ⎡⎢C− πd2o ⎤⎥=22.087 D ⎢⎣ 4B ⎥⎦" loading="lazy"></figure>

3. Min.flow area, Ac:(m2 /row per m2 face area)

<figure class="fig eq" id="eq-22-35-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-35-03.png" alt="Equation: Ac = DD− t ⎡⎢⎣1− dBo ⎤⎥⎦ =0.6487" loading="lazy"></figure>

Total area, Ao: (m2/row/m2 face area)

<figure class="fig eq" id="eq-22-35-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-35-04.png" alt="Equation: Ao = Ab+Af = 22.94" loading="lazy"></figure>

Internal area, Ai: (m2/row/m2 face area)

<figure class="fig eq" id="eq-22-35-05"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-35-05.png" alt="Equation: Ai = πdi/B = 0.82266" loading="lazy"></figure>

•Hydraulic diameter, Dh: (m)

<figure class="fig eq" id="eq-22-35-06"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-35-06.png" alt="Equation: Dh = 4CAc = 4(38)0.6487 =4.2984X10−3 m 1000Ao 1000(22.9393)" loading="lazy"></figure>

Area ratios:

<figure class="fig eq" id="eq-22-35-07"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-35-07.png" alt="Equation: Ao / Ai =27.885" loading="lazy"></figure>

<figure class="fig eq" id="eq-22-35-08"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-35-08.png" alt="Equation: Ab /Af =0.03859" loading="lazy"></figure>

Condenser heat rejection rate, Qc:

<figure class="fig eq" id="eq-22-35-09"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-35-09.png" alt="Equation: Qc = HRR.Qe = (1+1/COP).Qe = 21.17 kW" loading="lazy"></figure>

Mass flow rate of refrigerant, m<sub>r</sub>:

<figure class="fig eq" id="eq-22-35-10"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-35-10.png" alt="Equation: mr = Qe/refrigeration effect = 0.15869 kg/s" loading="lazy"></figure>

Condensation Heat Transfer Coefficient:

From the properties of R12 at 40 °C:

We find:

<figure class="fig eq" id="eq-22-36-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-36-01.png" alt="Equation: Prandtl number, Prf = 3.264 Reynolds number of vapour, Reg = 1385X103 Reynolds number of liquid, Ref = 74.8X103" loading="lazy"></figure>

To find condensation heat transfer coefficient inside tubes, we use Dean, Ackers and Crosser’s correlation, which assumes complete condensation and uses a modified Reynolds number Rem

Substituting various property values and Re<sub>f</sub>, We obtain:

<figure class="fig eq" id="eq-22-36-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-36-02.png" alt="Equation: Reynolds number, Rem = 431383" loading="lazy"></figure>

The Nusselt number is found to be, Nu = 1265.9

Then the Condensation heat transfer coefficient, hi is

<figure class="fig eq" id="eq-22-36-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-36-03.png" alt="Equation: hi = 8206.7 W/m2.K" loading="lazy"></figure>

Air side heat transfer coefficient, ho:

<figure class="fig eq" id="eq-22-36-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-36-04.png" alt="Equation: umax = 2.5/Ac = 3.854 m/s" loading="lazy"></figure>

<figure class="fig eq" id="eq-22-36-05"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-36-05.png" alt="Equation: Reynolds number, Re = UmaxDh/ν = 983.6 Nu = ho Dh/k = 0.117 Re0.65 Pr1/3 = 7.835 Heat transfer coefficient, ho = 51.77 W/m2-K" loading="lazy"></figure>

Overall heat transfer coefficient, Uo:

<figure class="fig eq" id="eq-22-36-06"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-36-06.png" alt="Equation: 1 Uo = Ao +Rf,i Ao + Ao riln(ro /ri) + Ao hi Ai Ai Ai kw [ho(Afηf + Ab)]o" loading="lazy"></figure>

Substituting the values; Uo = 31.229 W/m2-K •Since outlet temperature of air is not given, assume this value to be 35 °C; then

<figure class="fig eq" id="eq-22-37-01"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-37-01.png" alt="Equation: LMTD= (Text,o − Text,i) = (35 −27) =8.3725oC ln⎛⎜ Tc − Text,i ⎞⎟ ln⎛⎜40 −27⎞⎟ ⎜⎝Tc − Text,o ⎟⎠ ⎝40 −35⎠" loading="lazy"></figure>

Hence, total heat transfer area, Aot is

<figure class="fig eq" id="eq-22-37-02"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-37-02.png" alt="Equation: Aot = Qc/(Uo.LMTD) = 21.17 X 1000/(31.229 X 8.3725) = 80.967 m2" loading="lazy"></figure>

Taking the number of rows to be 4;

<figure class="fig eq" id="eq-22-37-03"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-37-03.png" alt="Equation: Aot = Aface x number of rows x Ao Aface = 80.967/(22.94 x 4) = 0.882 m2" loading="lazy"></figure>

•Mass flow rate of air is given by:

<figure class="fig eq" id="eq-22-37-04"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-37-04.png" alt="Equation: mair = ρAface.V = 1.1774 x 0.8824 x 2.5 = 2.5973 kg/s" loading="lazy"></figure>

Check for guess value of air outlet temperature (35 °C):

<figure class="fig eq" id="eq-22-37-05"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-37-05.png" alt="Equation: Qc = mairCp ΔT ⇒ ΔT = 21.17/(2.5973x1.005) = 8.11 °C" loading="lazy"></figure>

<figure class="fig eq" id="eq-22-37-06"><img src="content/class-hvac/general/rac-iitkgp/ch-22/eq-22-37-06.png" alt="Equation: ⇒ Tair,out = 35.11oC" loading="lazy"></figure>

Since the guess value (35 °C) is close to the calculated value (35.11 °C), we may stop here. For better accuracy, calculations may be repeated with 2nd guess value of 5.1 °C (say). The values obtained will be slightly different if other correlations are used for hi.

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 22. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://nptel.ac.in/courses/112105129?tab=lessons).*
