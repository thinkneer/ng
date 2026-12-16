# Lesson 38 · Design of Air Conditioning Ducts

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 45 · Transmission and Distribution of Air (contd.)
youtube: https://www.youtube.com/watch?v=g5qh832Pfb4
channel: nptelhrd
note: Lecture 45 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions. The video course teaches air transmission and duct design over Lectures 44–45 ([Lecture 44](https://www.youtube.com/watch?v=o6S6I2Xqq08), [Lecture 45](https://www.youtube.com/watch?v=g5qh832Pfb4)), and its split of topics is not the same as these lessons, so use the neighbouring lectures too.
```

## 38.1 Introduction

The chief requirements of an air conditioning duct system are:

1. It should convey specified rates of air flow to prescribed locations

2. It should be economical in combined initial cost, fan operating cost and cost of building space

3. It should not transmit or generate objectionable noise

Generally at the time of designing an air conditioning duct system, the required airflow rates are known from load calculations. The location of fans and air outlets are fixed initially. The duct layout is then made taking into account the space available and ease of construction. In principle, required amount of air can be conveyed through the air conditioning ducts by a number of combinations. However, for a given system, only one set results in the optimum design. Hence, it is essential to identify the relevant design parameters and then optimize the design.

## 38.2 General rules for duct design

1. Air should be conveyed as directly as possible to save space, power and material

2. Sudden changes in directions should be avoided. When not possible to avoid sudden changes, turning vanes should be used to reduce pressure loss

3. Diverging sections should be gradual. Angle of divergence ≤ 20°

4. Aspect ratio should be as close to 1.0 as possible. Normally, it should not exceed 4

5. Air velocities should be within permissible limits to reduce noise and vibration

6. Duct material should be as smooth as possible to reduce frictional losses

## 38.3 Classification of duct systems

Ducts are classified based on the load on duct due to air pressure and turbulence. The classification varies from application to application, such as for residences, commercial systems, industrial systems etc. For example, one such classification is given below:

Low pressure systems: Velocity ≤ 10 m/s, static pressure ≤ 5 cm H<sub>2</sub>O (g) Medium pressure systems: Velocity ≤ 10 m/s, static pressure ≤ 15 cm H<sub>2</sub>O (g)

High pressure systems: Velocity > 10 m/s, static pressure 15<p<sub>s</sub> ≤ 25 cm H<sub>2</sub>O (g)

High velocities in the ducts results in:

1. Smaller ducts and hence, lower initial cost and lower space requirement

2. Higher pressure drop and hence larger fan power consumption

3. Increased noise and hence a need for noise attenuation

Recommended air velocities depend mainly on the application and the noise criteria. Typical recommended velocities are:

Residences: 3 m/s to 5 m/s

Theatres: 4 to 6.5 m/s

Restaurants: 7.5 m/s to 10 m/s

If nothing is specified, then a velocity of 5 to 8 m/s is used for main ducts and a velocity of 4 to 6 m/s is used for the branches. The allowable air velocities can be as high as 30 m/s in ships and aircrafts to reduce the space requirement.

## 38.4 Commonly used duct design methods

Figure 38.1 shows the schematic of a typical supply air duct layout. As shown in the figure, supply air from the fan is distributed to five outlets (1 to 5), which are located in five different conditioned zones. The letters A to I denote the portions of the duct to different outlets. Thus A-B is the duct running from the supply air fan to zone 1, A-B-C is the duct running from supply fan to conditioned zone and so on. These are known as duct runs. The run with the highest pressure drop is called as the index run. From load and psychrometric calculations the required supply airflow rates to each conditioned space are known. From the building layout and the location of the supply fan, the length of each duct run is known. The purpose of the duct design is to select suitable dimensions of duct for each run and then to select a fan, which can provide the required supply airflow rate to each conditioned zone.

Due to the several issues involved, the design of an air conditioning duct system in large buildings could be a sophisticated operation requiring the use of Computer Aided Design (CAD) software. However, the following methods are most commonly used for simpler lay-outs such as the one shown in Fig.38.1.

<figure class="fig" id="fig-38-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-38/fig-38-01.png" alt="Fig.38.1: Typical air conditioning duct lay-out" loading="lazy">
<figcaption>Fig.38.1: Typical air conditioning duct lay-out</figcaption>
</figure>

### 38.4.1 Velocity method

The various steps involved in this method are:

i. Select suitable velocities in the main and branch ducts

ii. Find the diameters of main and branch ducts from airflow rates and velocities for circular ducts. For rectangular ducts, find the cross-sectional area from flow rate and velocity, and then by fixing the aspect ratio, find the two sides of the rectangular duct

iii. From the velocities and duct dimensions obtained in the previous step, find the frictional pressure drop for main and branch ducts using friction chart or equation.

iv. From the duct layout, dimensions and airflow rates, find the dynamic pressure losses for all the bends and fittings

v. Select a fan that can provide sufficient FTP for the index run

vi. Balancing dampers have to be installed in each run. The damper in the index run is left completely open, while the other dampers are throttled to reduce the flow rate to the required design values.

The velocity method is one of the simplest ways of designing the duct system for both supply and return air. However, the application of this method requires selection of suitable velocities in different duct runs, which requires experience. Wrong selection of velocities can lead to very large ducts, which, occupy large building space and increases the cost, or very small ducts which lead to large pressure drop and hence necessitates the selection of a large fan leading to higher fan cost and running cost. In addition, the method is not very efficient as it requires partial closing of all the dampers except the one in the index run, so that the total pressure drop in each run will be same.

For example, let the duct run A-C-G-H be the index run and the total pressure drop in the index run is 100 Pa. If the pressure drop in the shortest duct run (say A-B) is 10 Pa, then the damper in this run has to be closed to provide an additional pressure drop of 90 Pa, so that the required airflow rate to the conditioned zone 1 can be maintained. Similarly the dampers in the other duct runs also have to be closed partially, so that the total pressure drop with damper partially closed in each run will be equal to the pressure drop in the index run with its damper left open fully.

### 38.4.2 Equal friction method

In this method the frictional pressure drop per unit length in the main and branch ducts (Δp<sub>f</sub>/L) are kept same, i.e.,

<figure class="fig eq" id="eq-38-06-01"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-06-01.png" alt="Equation: ⎛⎜ Δpf ⎞⎟ =⎛⎜Δpf ⎞⎟ =⎛⎜ Δpf ⎞⎟ =⎛⎜ Δpf ⎞⎟ = ... (38.1) ⎝ L ⎠A ⎝ L ⎠B ⎝ L ⎠C ⎝ L ⎠D" loading="lazy"></figure>

Then the stepwise procedure for designing the duct system is as follows:

i. Select a suitable frictional pressure drop per unit length (Δp<sub>f</sub>/L) so that the combined initial and running costs are minimized.

ii. Then the equivalent diameter of the main duct (A) is obtained from the selected value of (Δp<sub>f</sub>/L) and the airflow rate. As shown in Fig.38.1, airflow rate in . the main duct QA is equal to the sum total of airflow rates to all the conditioned zones, i.e.,

<figure class="fig eq" id="eq-38-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-07-01.png" alt="Equation: . . . . . . N . QA =Q1+Q2 + Q3 + Q4 + Q5 = ∑Qi (38.2) i=1" loading="lazy"></figure>

From the airflow rate and (Δp<sub>f</sub>/L) the equivalent diameter of the main duct (D<sub>eq,A</sub>) can be obtained either from the friction chart or using the frictional pressure drop equation, i.e.,

<figure class="fig eq" id="eq-38-07-02"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-07-02.png" alt="Equation: ⎛ ⎞(14.973) ⎜ . ⎟ ⎜0.022243QA1.852 ⎟ Deq,A =⎜⎜⎜⎝ ⎛⎜⎝ΔLpf ⎞⎟⎠A ⎟⎟⎟⎠ (38.3)" loading="lazy"></figure>

iii. Since the frictional pressure drop per unit length is same for all the duct runs, the equivalent diameters of the other duct runs, B to I are obtained from the equation:

<figure class="fig eq" id="eq-38-07-03"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-07-03.png" alt="Equation: ⎛ . 1.852 ⎞ ⎛ . 1.852 ⎞ ⎛ . 1.852 ⎞ ⎜ Q ⎟ ⎜ Q ⎟ ⎜ Q ⎟ ⎜ ⎟ = ⎜ ⎟ = ⎜ ⎟ = ... (38.4) ⎜⎜Deq4.973 ⎟⎟ ⎜⎜Deq4.973 ⎟⎟ ⎜⎜Deq4.973 ⎟⎟ ⎝ ⎠A ⎝ ⎠B ⎝ ⎠C" loading="lazy"></figure>

iv. If the ducts are rectangular, then the two sides of the rectangular duct of each run are obtained from the equivalent diameter of that run and by fixing aspect ratio as explained earlier. Thus the dimensions of the all the duct runs can be obtained. The velocity of air through each duct is obtained from the volumetric flow rate and the cross-sectional area.

v. Next from the dimensions of the ducts in each run, the total frictional pressure drop of that run is obtained by multiplying the frictional pressure drop per unit length and the length, i.e.,

<figure class="fig eq" id="eq-38-07-04"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-07-04.png" alt="Equation: ΔPf,A =⎛⎜Δpf ⎞⎟ .LA ; ΔPf,B =⎛⎜ Δpf ⎞⎟ .LB ... (38.5) ⎝ L ⎠A ⎝ L ⎠B" loading="lazy"></figure>

vi. Next the dynamic pressure losses in each duct run are obtained based on the type of bends or fittings used in that run.

vii. Next the total pressure drop in each duct run is obtained by summing up the frictional and dynamic losses of that run, i.e.,

<figure class="fig eq" id="eq-38-08-01"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-08-01.png" alt="Equation: ΔPA =Δpf,A + Δpd,A; ΔPB =Δpf,B + Δpd,B ... (38.6)" loading="lazy"></figure>

viii. Next the fan is selected to suit the index run with the highest pressure loss. Dampers are installed in all the duct runs to balance the total pressure loss.

Equal friction method is simple and is most widely used conventional method. This method usually yields a better design than the velocity method as most of the available pressure drop is dissipated as friction in the duct runs, rather than in the balancing dampers. This method is generally suitable when the ducts are not too long, and it can be used for both supply and return ducts. However, similar to velocity method, the equal friction method also requires partial closure of dampers in all but the index run, which may generate noise. If the ducts are too long then the total pressure drop will be high and due to dampering, ducts near the fan get over-pressurized.

### 38.4.3 Static Regain Method

This method is commonly used for high velocity systems with long duct runs, especially in large systems. In this method the static pressure is maintained same before each terminal or branch. The procedure followed is as given below:

i. Velocity in the main duct leaving the fan is selected first.

ii. Velocities in each successive runs are reduced such that the gain in static pressure due to reduction in velocity pressure equals the frictional pressure drop in the next duct section. Thus the static pressure before each terminal or branch is maintained constant. For example, Fig.38.2 shows a part of the duct run with two sections 1 and 2 before two branch take-offs. The velocity at 1 is greater than that at 2, such that the static pressure is same at 1 and 2. Then using the static regain factor, one can write:

<figure class="fig eq" id="eq-38-08-02"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-08-02.png" alt="Equation: Δpf,2 + Δpd,2 =R(pv,1 −pv,2) (38.7)" loading="lazy"></figure>

where Δp<sub>f,2</sub> and Δp<sub>d,2</sub> are the frictional and dynamic losses between 1 and 2, and p<sub>v,1</sub> and p<sub>v,2</sub> are the velocity pressures at 1 and 2 respectively.

<figure class="fig" id="fig-38-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-38/fig-38-02.png" alt="Fig.38.2: Principle of static regain method" loading="lazy">
<figcaption>Fig.38.2: Principle of static regain method</figcaption>
</figure>

iii. If section 1 is the outlet of the fan, then its dimensions are known from the flow rate and velocity (initially selected), however, since both the dimensions and velocity at section 2 are not known, a trial-and-error method has to be followed to solve the above equation, which gives required dimensions of the section at 2.

iv. The procedure is followed in the direction of airflow, and the dimensions of the downstream ducts are obtained.

v. As before, the total pressure drop is obtained from the pressure drop in the longest run and a fan is accordingly selected.

Static Regain method yields a more balanced system and does not call for unnecessary dampering. However, as velocity reduces in the direction of airflow, the duct size may increase in the airflow direction. Also the velocity at the exit of the longer duct runs may become too small for proper air distribution in the conditioned space.

## 38.5 Performance of duct systems

For the duct system with air in turbulent flow, the total pressure loss (Δp<sub>t</sub>) is proportional to the square of flow rate; i.e.,

<figure class="fig eq" id="eq-38-10-01"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-10-01.png" alt="Equation: . total pressure drop,ΔPt ∝(Q)2 (38.8)" loading="lazy"></figure>

<figure class="fig eq" id="eq-38-10-02"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-10-02.png" alt="Equation: . or, total pressure drop,ΔPt =C(Q)2 (38.9)" loading="lazy"></figure>

where C is the resistance offered by the duct system. Once the duct system is designed and installed, the value of C is supposed to remain constant. However, if the air filters installed in the duct become dirty and/or if the damper position is altered, then the value of C changes. Thus variation of total pressure drop with airflow rate is parabolic in nature as shown in Fig. 38.3. In this figure, the curve A refers to the performance of the duct at design conditions, while curve B refers to the performance under the conditions of a dirty filter and/or a higher damper closure and curve C refers to the performance when the damper is opened more.

From the duct characteristic curve for constant resistance, one can write

<figure class="fig eq" id="eq-38-10-03"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-10-03.png" alt="Equation: . Δpt,1 = (Q1)2 (38.10) Δpt,2 (Q.2)2" loading="lazy"></figure>

Thus knowing the total pressure drop and airflow rate at design condition (say 1), one can obtain the total pressure drop at an off-design condition 2, using the above equation.

<figure class="fig" id="fig-38-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-38/fig-38-03.png" alt="Fig.38.3: Variation of total pressure drop with flow rate for a given duct system" loading="lazy">
<figcaption>Fig.38.3: Variation of total pressure drop with flow rate for a given duct system</figcaption>
</figure>

## 38.6 System balancing and optimization

In large buildings, after the Air Handling Unit is installed, it has to be balanced for satisfactory performance. System balancing requires as a first step, measurements of actual airflow rates at all supply air outlets and return air inlets. Then the dampers are adjusted so that the actual measured flow rate corresponds to the specified flow rates. System balancing may also require adjusting the fan speed to get required temperature drop across the cooling or heating coils and required airflow rates in the conditioned zone. Balancing a large air conditioning system can be a very expensive and time consuming method and may require very accurate instruments for measuring air flow rates and temperatures. However, system balancing is always recommended to get the full benefit from the total cost incurred on air conditioning system.

Large air conditioning systems require optimization of the duct design so as to minimize the total cost, which includes the initial cost of the system and the lifetime operating cost. At present very sophisticated commercial computer software are available for optimizing the duct design. One such method is called as T-Method. The reader should refer to advanced textbooks or ASHRAE handbooks for details on duct optimization methods.

## 38.7 Fans

The fan is an essential and one of the most important components of almost all air conditioning systems. Thus a basic understanding of fan performance characteristics is essential in the design of air conditioning systems. The centrifugal fan is most commonly used in air conditioning systems as it can efficiently move large quantities of air over a large range of pressures. The operating principle of a centrifugal fan is similar to that of a centrifugal compressor discussed earlier. The centrifugal fan with forward-curved blades is widely used in low-pressure air conditioning systems. The more efficient backward-curved and airfoil type fans are used in large capacity, high-pressure systems.

### 38.7.1 Fan laws

The fan laws are a group of relations that are used to predict the effect of change of operating parameters of the fan on its performance. The fan laws are valid for fans, which are geometrically and dynamically similar. The fan laws have great practical use, as it is not economically feasible to test fans of all sizes under all possible conditions.

The important operating parameters of a fan of fixed diameter are:

1. Density of air (ρ) which depends on its temperature and pressure

2. Operating speed of the fan (ω in rps), and

3. Size of the fan.

Here the fan laws related to the density of air and the rotative speed of the fan are considered. The effect of the size of the fan is important at the time of designing the fan. For a given air conditioning system with fixed dimensions, fittings etc. it can be easily shown that:

<figure class="fig eq" id="eq-38-12-01"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-12-01.png" alt="Equation: . airflow rate,Q∝ω (38.11) ρV2 static pressure rise, Δps ∝ (38.12) 2 fan power input, W. ∝Q. (Δps)+ Q. ⎛⎜⎜⎝ρV22 ⎞⎟⎟⎠ (38.13)" loading="lazy"></figure>

From the expression for fan power input (Eqn.(38.13)), it can be seen that the 1<sup>st</sup> term on the RHS accounts for power input required for increasing the static pressure of air and the 2<sup>nd</sup> term on RHS accounts for the power input required to impart kinetic energy to air as it flows through the fan. Using the above relations, the following fan laws can be obtained.

Law 1: Density of air ρ remains constant and the speed ω varies:

<figure class="fig eq" id="eq-38-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-13-01.png" alt="Equation: . . Q∝ω; Δps ∝ω2 and W∝ω3 (38.14) ." loading="lazy"></figure>

Law 2: Airflow rate Q remains constant and the density ρ varies:

<figure class="fig eq" id="eq-38-13-02"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-13-02.png" alt="Equation: . . Q=constant; Δps ∝ρ and W∝ρ (38.15)" loading="lazy"></figure>

Law 3: Static pressure rise Δp<sub>s</sub> remains constant and density ρ varies:

<figure class="fig eq" id="eq-38-13-03"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-13-03.png" alt="Equation: . 1 1 . 1 Q∝ ; Δps =constant, ω ∝ and W∝ (38.16) ρ ρ ρ" loading="lazy"></figure>

## 38.8 Interaction between fan and duct system

Figure 38.4 shows the variation of FTP of a centrifugal fan (fan performance curve) and variation of total pressure loss of a duct system (duct performance curve) as functions of the airflow rate. As shown in the figure, the point of intersection of the fan performance curve and the duct performance curve yield the balance point for the combined performance of fan and duct system. Point 1 gives a balance point between the fan and duct system when the rotative speed of fan is ω<sub>1</sub>. At this condition the airflow rate is Q<sub>1</sub> and the total

<figure class="fig" id="fig-38-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-38/fig-38-04.png" alt="Fig.38.4: Fan and duct performance curves and balance points" loading="lazy">
<figcaption>Fig.38.4: Fan and duct performance curves and balance points</figcaption>
</figure>

pressure loss which is equal to the FTP is Δp<sub>t,1</sub>. Now if the flow rate is reduced to Q<sub>2</sub>, then the total pressure loss reduces to Δp<sub>t,2</sub>. To match the reduced flow rate and the reduced pressure loss, the speed of the fan has to be reduced to ω<sub>2</sub> or the position of the inlet guide vanes of the centrifugal fan have to be adjusted to reduce the flow rate. This will give rise to a new balance point at 2. Thus the fan and duct system have to be matched when there is a change in the operating conditions.

## Questions and answers

1. State which of the following statements are TRUE?

a) The air conditioning duct should have high aspect ratio for good performance

b) If the air conditioning duct is diverging, then the angle of divergence should be as small as possible to reduce pressure loss

c) To minimize noise and vibration, air should flow with a low velocity

d) All of the above

**Ans.** : b) and c)

2. State which of the following statements are TRUE?

a) High air velocity in ducts results in lower initial costs but higher operating costs

b) Higher air velocities may result in acoustic problems

c) Air velocities as high as 30 m/s are used in residential systems

d) Low air velocities are recommended for recording studios

**Ans.** : a), b) and d)

3. State which of the following statements are TRUE?

a) In a duct layout, the total pressure drop is maximum in the index run

b) At balanced condition, the total pressure drop is equal for all duct runs

c) Dampers are required for balancing the flow in each duct run

d) All of the above

**Ans.** : d)

4. State which of the following statements are TRUE?

a) If not done properly, the velocity method gives rise to large sized ducts

b) In equal friction method, dampering is not required

c) In static regain method, dampering is required

d) All of the above

**Ans.** : c)

5. State which of the following statements are TRUE?

a) In a given duct system, the total pressure drop varies linearly with flow rate

b) In a given duct system, the total pressure drop varies in a parabolic manner with flow rate

c) For a given flow rate, the total pressure drop of a duct increases as the dampers are opened more

d) For a given flow rate, the total pressure drop of a duct is less when the air filters are new

**Ans.** : b) and d)

6. State which of the following statements are TRUE?

a) Compared to forward curved blades, backward curved blades are more efficient

b) Airfoil type blades are used in small capacity systems

c) Fan laws are applicable to all types of fans

d) Fan laws are applicable to fans that are geometrically and dynamically similar

**Ans.** : a) and d)

7. State which of the following statements are TRUE?

a) For a given fan operating at a constant temperature, the power input to fan increases by 4 times when the fan speed becomes double

b) For a given fan operating at a constant temperature, the power input to fan increases by 8 times when the fan speed becomes double

c) For a given fan operating at a constant flow rate, the power input increases as the air temperature increases

d) For a given fan operating at a constant static pressure rise, the flow rate reduces as the air temperature increases

**Ans.** : b)

8. State which of the following statements are TRUE?

a) For a backward curved blade, the fan total pressure (FTP) increases as flow rate increases

b) For a backward curved blade, the fan total pressure (FTP) reaches a maximum at a particular flow rate

c) When the air filter in the air conditioning duct becomes dirty, the speed has to be increased to maintain the balance between fan and duct systems

d) When the damper installed in the duct is opened more, to maintain the balance, the speed of the fan should be increased

**Ans.** : b) and c)

9. Find the dimensions of a rectangular duct of aspect ratio (1:2) when 0.2 m<sup>3</sup>/s of air flows through it. The allowable frictional pressure drop is 3 Pa/m.

**Ans.** For a flow rate of 0.2 m<sup>3</sup>/s and an allowable frictional pressure drop of 3 Pa/m, the equivalent diameter is found to be 0.2 m from friction chart or friction equation.

Then taking an aspect ratio of 1:2, the dimensions of the rectangular duct are found to be :

<figure class="fig eq" id="eq-38-16-01"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-16-01.png" alt="Equation: a ≈ 0.13 m and b ≈ 0.26 m. (Ans.)" loading="lazy"></figure>

10. The following figure shows a typical duct layout. Design the duct system using a) Velocity method, and b) Equal friction method. Take the velocity of air in

<figure class="fig" id="fig-38-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-38/fig-38-05.png" alt="Figure" loading="lazy">
</figure>

the main duct (A) as 8 m/s for both the methods. Assume a dynamic loss coefficient of 0.3 for upstream to downstream and 0.8 for upstream to branch and for the elbow. The dynamic loss coefficients for the outlets may be taken as 1.0. Find the FTP required for each case and the amount of dampering required.

**Ans.** :

a) Velocity method: Select a velocity of 5 m/s for the downstream and branches. Then the dimensions of various duct runs are obtained as shown below:

Segment A: Flow rate, Q<sub>A</sub> = 4 m<sup>3</sup>/s and velocity, V<sub>A</sub> = 8 m/s

⇒ cross-sectional area A<sub>A</sub> = Q<sub>A</sub>/V<sub>A</sub> = 4/8 = 0.5 m<sup>2</sup> ⇒ D<sub>eq,A</sub> = 0.798 m (Ans.)

Segment B: Flow rate, Q<sub>B</sub> = 1 m<sup>3</sup>/s and velocity, V<sub>B</sub> <sub>B</sub> = 5 m/s ⇒ cross-sectional area A<sub>B</sub> = Q<sub>B</sub>/V<sub>B</sub> = 1/5 = 0.2 m<sup>2</sup> ⇒ D<sub>eq,B</sub> = 0.505 m (Ans.)

Segment C: Flow rate, Q<sub>C</sub> = 3 m<sup>3</sup>/s and velocity, V<sub>C</sub> = 5 m/s

⇒ cross-sectional area A<sub>C</sub> = Q<sub>C</sub>/V<sub>C</sub> = 3/5 = 0.6 m<sup>2</sup> ⇒ D<sub>eq,A</sub> = 0.874 m (Ans.)

Segment D: Flow rate, Q<sub>D</sub> = 2 m<sup>3</sup>/s and velocity, V<sub>D</sub> = 5 m/s

⇒ cross-sectional area A<sub>D</sub> = Q<sub>D</sub>/V<sub>D</sub> = 2/5 = 0.4 m<sup>2</sup> ⇒ D<sub>eq,D</sub> = 0.714 m (Ans.)

Segments E&F: Flow rate, Q<sub>E,F</sub> = 1 m<sup>3</sup>/s and velocity, V<sub>E,F</sub> = 5 m/s

⇒ cross-sectional area A<sub>E,F</sub> = Q<sub>E,F</sub>/V<sub>E,F</sub> = 1/5 = 0.2 m<sup>2</sup> ⇒ D<sub>eq,A</sub> = 0.505 m (Ans.)

Calculation of pressure drop:

Section A-B:

<figure class="fig eq" id="eq-38-17-01"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-17-01.png" alt="Equation: ΔPA-B = ΔPA,f + ΔPb,f + ΔPu-b + ΔPexit" loading="lazy"></figure>

where ΔP<sub>A,f</sub> and ΔP<sub>B,f</sub> stand for frictional pressure drops in sections A and B, respectively, ΔP<sub>u-b</sub> is the dynamic pressure drop from upstream to branch and ΔP<sub>exit</sub> is the dynamic pressure loss at the exit 1.

The frictional pressure drop is calculated using the equation:

<figure class="fig eq" id="eq-38-17-02"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-17-02.png" alt="Equation: . ΔpA,f =0.02224D34.Q97a3ir1.852L = 0.02202.47398x44.19.78352x15 = 13.35 Pa . ΔpB,f =0.02224D34.Q97a3ir1.852L = 0.0202.254035x41.917.8352x6 = 3.99 Pa" loading="lazy"></figure>

The dynamic pressure drop from upstream to branch is given by:

<figure class="fig eq" id="eq-38-17-03"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-17-03.png" alt="Equation: Δpu-b = Cu-b⎛⎜⎜⎝ρV2d2 ⎞⎟⎟⎠=0.8⎛⎜⎜⎝1.22x52 ⎞⎟⎟⎠ = 12 Pa" loading="lazy"></figure>

The dynamic pressure drop at the exit is given by:

<figure class="fig eq" id="eq-38-17-04"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-17-04.png" alt="Equation: Δpexit,1 = Cexit⎛⎜⎜⎝ρV212 ⎞⎟⎟⎠=1.0⎛⎜⎜⎝1.22x52 ⎞⎟⎟⎠ = 15 Pa" loading="lazy"></figure>

Hence total pressure drop from the fan to the exit of 1 is given by:

<figure class="fig eq" id="eq-38-18-01"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-18-01.png" alt="Equation: ΔPA-B = ΔPA,f + ΔPb,f + ΔPu-b + ΔPexit = 13.35+3.99+12+15 = 44.34 Pa" loading="lazy"></figure>

In a similar manner, the pressure drop from fan to 2 is obtained as:

<figure class="fig eq" id="eq-38-18-02"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-18-02.png" alt="Equation: ΔPA-C-D = ΔPA,f + ΔPC,f + ΔPD,f + ΔPu-b + ΔPu-d + ΔPexit ΔPA-C-D = 13.35+3.99+2.57+12+4.5+15 = 51.41 Pa" loading="lazy"></figure>

Pressure drop from fan to exit 3 is obtained as:

<figure class="fig eq" id="eq-38-18-03"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-18-03.png" alt="Equation: ΔPA-C-E-F = ΔPA,f+ΔPC,f+ΔPE,f+ΔPF,f+ΔPu-d,C+ΔPu-d,E+ΔPelbow+ΔPexit ΔPA-C-E-F = 13.35+3.99+11.97+3.99+4.5+4.5+12+15 = 69.3 Pa" loading="lazy"></figure>

Thus the run with maximum pressure drop is A-C-E-F is the index run. Hence the FTP required is:

<figure class="fig eq" id="eq-38-18-04"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-18-04.png" alt="Equation: FTP = ΔPA-C-E-F = 69.3 Pa (Ans.)" loading="lazy"></figure>

Amount of dampering required at 1 = FTP - ΔP<sub>A-B</sub> = 24.96 Pa (Ans.)

Amount of dampering required at 2 = FTP - ΔP<sub>A-C-D</sub> = 17.89 Pa (Ans.)

b) Equal Friction Method:

The frictional pressure drop in segment A is given by:

<figure class="fig eq" id="eq-38-18-05"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-18-05.png" alt="Equation: . Δpf,A = 0.022243Qair1.852 = 0.022243x41.852 = 0.89 (Pa/m) LA D4.973 0.7984.973" loading="lazy"></figure>

The frictional pressure drops of B, C, D, E and F should be same as 0.89 Pa/m for Equal Friction Method. Hence, as discussed before:

<figure class="fig eq" id="eq-38-18-06"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-18-06.png" alt="Equation: ⎛ . 1.852 ⎞ ⎛ . 1.852 ⎞ ⎛ . 1.852 ⎞ ⎜ Q ⎟ ⎜ Q ⎟ ⎜ Q ⎟ ⎜ ⎟ = ⎜ ⎟ = ⎜ ⎟ = ... ⎜⎜Deq4.973 ⎟⎟ ⎜⎜Deq4.973 ⎟⎟ ⎜⎜Deq4.973 ⎟⎟ ⎝ ⎠A ⎝ ⎠B ⎝ ⎠C" loading="lazy"></figure>

From the above equation, we obtain:

<figure class="fig eq" id="eq-38-19-01"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-19-01.png" alt="Equation: ⎛1.852 ⎞ ⎜ ⎟ Deq,B =Deq,A⎛⎜⎜⎝QQBA ⎞⎟⎟⎠⎝ 4.973⎠ = 0.4762m" loading="lazy"></figure>

<figure class="fig eq" id="eq-38-19-02"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-19-02.png" alt="Equation: ⎛1.852⎞ ⎜ ⎟ Deq,C =Deq,A⎛⎜⎜⎝QQCA ⎞⎟⎟⎠⎝ 4.973⎠ = 0.717m ⎛1.852⎞ ⎜ ⎟ Deq,D =Deq,A⎛⎜⎜⎝QQDA ⎞⎟⎟⎠⎝ 4.973⎠ = 0.6164m ⎛1.852⎞ ⎜ ⎟ Deq,E = Deq,F =Deq,A⎛⎜⎜⎝QQEA ⎞⎟⎟⎠⎝ 4.973⎠ = 0.4762m" loading="lazy"></figure>

Calculation of total pressure drop:

From fan to 1:

<figure class="fig eq" id="eq-38-19-03"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-19-03.png" alt="Equation: ΔPA-B = ΔPA,f + ΔPB,f + ΔPu-b + ΔPexit ΔPA-B = 13.35 + 5.34 + 15.1 + 18.9 = 52.69 Pa" loading="lazy"></figure>

From fan to 2:

<figure class="fig eq" id="eq-38-19-04"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-19-04.png" alt="Equation: ΔPA-C-D = ΔPA,f + ΔPC,f + ΔPD,f + ΔPu-d,C + ΔPu-b + ΔPexit ΔPA-C-D = 13.35 + 10.68 + 5.34 + 9.94 + 21.55 + 26.9 = 87.76 Pa" loading="lazy"></figure>

From fan to exit 3:

ΔP<sub>A-C-E-F</sub> = ΔP<sub>A,f</sub>+ΔP<sub>C,f</sub>+ΔP<sub>E,f</sub>+ΔP<sub>F,f</sub>+ΔP<sub>u-d,C</sub>+ΔP<sub>u-d,E</sub>+ΔP<sub>elbow</sub>+ΔP<sub>exit</sub>

ΔP<sub>A-C-E-F</sub> = 13.35 + 10.68 + 16.02 + 5.34 + 9.94 + 5.67 + 15.1 + 18.9 = 95 Pa

As before, the Index run is from fan to exit 3. The required FTP is:

<figure class="fig eq" id="eq-38-19-05"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-19-05.png" alt="Equation: FTP = ΔPA-C-E-F = 95 Pa (Ans.)" loading="lazy"></figure>

Amount of dampering required at 1 = FTP - ΔP<sub>A-B</sub> = 42.31 Pa (Ans.)

Amount of dampering required at 2 = FTP - ΔP<sub>A-C-D</sub> = 7.24 Pa (Ans.) From the example, it is seen that the Velocity method results in larger duct diameters due to the velocities selected in branch and downstream. However, the required FTP is lower in case of velocity method due to larger ducts.

Equal Friction method results in smaller duct diameters, but larger FTP.

Compared to velocity method, the required dampering is more at outlet 1 and less at outlet 2 in case of equal friction method.

11. A fan is designed to operate at a rotative speed of 20 rps. At the design conditions the airflow rate is 20 m<sup>3</sup>/s, the static pressure rise is 30 Pa and the air temperature is 20 °C. At these conditions the fan requires a power input of 1.5 kW. Keeping the speed constant at 20 rps, if the air temperature changes to 10 °C, what will be the airflow rate, static pressure and power input?

**Ans.** At design condition 1,Rotative speed, ω<sub>1</sub> = 20 rps

<figure class="fig eq" id="eq-38-20-01"><img src="content/class-hvac/general/rac-iitkgp/ch-38/eq-38-20-01.png" alt="Equation: Air temperature, T1 = 20oC = 293 K Airflow rate,Q1 = 20 m3/s Static pressure rise, Δps,1 = 30 Pa Power input, W1 = 1.5 kW" loading="lazy"></figure>

At off-design condition 2, the rotative speed is same as 1, but temperature changes to 10 °C (283 K), which changes the density of air. To find the other variables, the fan law 2 has to be applied as density varies; i.e.,

i) Airflow rate Q<sub>1</sub> = Q<sub>2</sub> = 20 m<sup>3</sup>/s

ii) Static pressure rise at 2,

Δp<sub>s,2</sub> = Δp<sub>s,1</sub> (ρ<sub>2</sub>/ρ<sub>1</sub>) = Δp<sub>s,1</sub> (T<sub>1</sub>/T<sub>2</sub>) = 30(293/283) = 31.06 Pa (Ans.)

iii) Power input at 2,

W<sub>2</sub> = W<sub>1</sub>(ρ<sub>2</sub>/ρ<sub>1</sub>) = W<sub>1</sub>(T<sub>1</sub>/T<sub>2</sub>) = 1.5(293/283) = 1.553 kW (Ans.)

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 38. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://nptel.ac.in/courses/112105129?tab=lessons).*
