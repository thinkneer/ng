# Lesson 16 · Vapour Absorption Refrigeration Systems Based on Ammonia–Water Pair

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 16 · Vapour Absorption Refrigeration Systems (contd.)
youtube: https://www.youtube.com/watch?v=It2ZlVcR-_4
channel: nptelhrd
note: Lecture 16 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions. The video course teaches vapour absorption systems over Lectures 14–17 ([Lecture 14](https://www.youtube.com/watch?v=wo2mGZzFBj0), [Lecture 15](https://www.youtube.com/watch?v=Ghp-O1bMMuU), [Lecture 16](https://www.youtube.com/watch?v=It2ZlVcR-_4), [Lecture 17](https://www.youtube.com/watch?v=SLuN4xxkTZE)), and its split of topics is not the same as these lessons, so use the neighbouring lectures too.
```

## 16.1 Introduction

In vapour absorption refrigeration systems based on ammonia-water pair, ammonia is the refrigerant and water is the absorbent. These systems are more versatile than systems based on water-lithium bromide as they can be used for both sub-zero (refrigeration) as well above 0 °C (air conditioning) applications. However, these systems are more complex in design and operation due to the smaller boiling point temperature difference between the refrigerant and absorbent (about 133 °C). Due to the smaller boiling point temperature difference the vapour generated in the generator consists of both ammonia as well as water. If water is allowed to circulate with ammonia in the refrigerant circuit, then:

i. Heat transfer in condenser and evaporator becomes non-isothermal

ii. Evaporator temperature increases

iii. Evaporation will not be complete

iv. Water may get accumulated in the evaporator leading to malfunctioning of the plant

iv. Circulation ratio increases

Since all the above effects are detrimental to the performance of the system, it is necessary to minimize the concentration of water vapour in ammonia at the inlet to the condenser. This requires additional components, namely a rectification column and a dephlegmator between generator and absorber, which increases the design complexity and cost and also reduces the system COP compared to water-lithium bromide system.

## 16.2 Properties of ammonia-water solutions

### 16.2.1 Composition

Similar to water-lithium bromide solutions, the composition of ammonia-water solution is also expressed either in mass fraction (ξ) or mole fraction (x). However, for ammonia-water solutions, the mass and mole fractions are defined in terms of ammonia. For example the mass fraction ξ is defined as the ratio of mass of ammonia to the total mass of solution, i.e.,

<figure class="fig eq" id="eq-16-03-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-03-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where m<sub>A</sub> and m<sub>W</sub> are the mass of ammonia and water in solution, respectively.

Similarly, the mole fraction of ammonia-water solution is defined as:

<figure class="fig eq" id="eq-16-03-02"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-03-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where n<sub>A</sub> and n<sub>W</sub> are the number of moles of ammonia and water in solution, respectively. The number of moles of ammonia and water can easily be obtained from their respective masses in solution and molecular weights, thus;

<figure class="fig eq" id="eq-16-03-03"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-03-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where M<sub>A</sub> (= 17.0 kg/kmol) and M<sub>W</sub> (= 18.0 kg/kmol) are the molecular weights of ammonia and water respectively.

### 16.2.2 Vapour pressure of ammonia-water solutions

Liquid ammonia and water are completely miscible in all proportions, hence can form solutions of all concentrations from 0 to 1, at normal temperatures. The effect of ammonia in water is to lower the vapour pressure of water, similarly the effect of water in ammonia is to lower ammonia’s vapour pressure. Thus the total pressure over ammonia-water solutions is made up of partial pressure of ammonia and partial pressure of water vapour, and is always in between the saturation pressures of pure ammonia and water.

If Raoult’s law is applied to ammonia-water mixtures, then the total pressure at any temperature, P<sub>total</sub> is given by:

<figure class="fig eq" id="eq-16-03-04"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-03-04.png" alt="Equation (16.4), as printed in the lesson" loading="lazy"></figure>

where x is the liquid phase mole fraction of ammonia, P<sub>A</sub> and P<sub>W</sub> are the saturation pressures of pure ammonia and pure water at that temperature.

However, similar to water-lithium bromide solutions, ammonia-water solutions also deviate from ideal solution behaviour predicted by Raoult’s law in a negative manner, i.e., at a given temperature of the solution the actual vapour pressure will be less than that predicted by Raoult’s law (activity coefficient is much smaller than 1.0).

For example, at a mass fraction of 0.4 and temperature of 40 °C, Raoult’s law predicts a vapour pressure of 6.47 bar, whereas the measured vapour pressure is 3.029 bar.

The vapour pressure data of ammonia-water solutions is also available in the form of Dühring and other P-T-ξ plots.

### 16.2.3 Composition of ammonia-water vapour

Since the vapour above ammonia-water liquid consists of both ammonia and water vapour, it is essential to distinguish between the composition in liquid phase and composition in vapour phase. The superscripts L and V will be used to distinguish between liquid and vapour phase compositions. Thus ξ<sup>L</sup> stands for liquid phase mass fraction and ξ<sup>V</sup> stands for vapour phase mass fraction. Though the vapour phase composition, can be obtained by assuming ideal solution behaviour, it is observed that the actual vapour composition deviates from that predicted by ideal mixture equations. Based on experimental measurements, charts have been developed for obtaining composition of ammonia-water mixture in vapour phase in equilibrium with a solution of ammonia and water at different temperatures. Figure 16.1 shows the construction of such a chart using which one can obtain the composition of mixture in vapour phase from known values of liquid phase mass fraction (ξ<sup>L</sup>) and saturated temperature of pure ammonia or pressure.

<figure class="fig" id="fig-16-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-01.png" alt="Fig.16.1. Vapour-liquid equilibrium chart for ammonia-water solution" loading="lazy">
<figcaption>Fig.16.1. Vapour-liquid equilibrium chart for ammonia-water solution</figcaption>
</figure>

### 16.2.4 Bubble point and dew point for ammonia-water mixtures

Figure 16.2 shows a cylinder containing mixture of ammonia and water. The pressure on the mixture is maintained constant with the help of a free-floating piston with fixed weights. Initially (State 1) the cylinder consists of subcooled solution of ammonia-water mixture. Now heat is supplied to the system and the temperature of the solution is increased steadily, the mass fraction of the solution remains constant at ξ<sub>1</sub> initially. At a certain temperature the first vapour bubble appears. The temperature at which the first bubble appears is called as bubble point (=T<sub>bubble</sub>) of the solution at that concentration and pressure. Further heating results in increase in temperature and formation of more vapour as shown in the figure (State 2). If heating is continued further, then the temperature increases continuously, as more liquid is converted into vapour, and finally at a particular temperature the last liquid droplet vaporizes. The temperature at which the last liquid droplet evaporates is called as dew point temperature (T<sub>dew</sub>). When heating is continued further the mixture enters into superheated vapour state (State 3). It should be noted that unlike pure fluids, the temperature of the ammonia-water mixture increases continuously as the liquid undergoes vaporization. This is to say that the phase change process is characterized by a temperature glide, which is the difference between the dew point and bubble point temperatures. If this process is repeated with different initial concentrations starting from 0 (pure water) to 1 (pure ammonia) and at the same pressure, different values of bubble and dew points will be obtained. Of course when the concentration is 0 (pure water) or 1 (pure ammonia) the bubble and dew points coincide. Now if we plot the temperatures (bubble point and dew point) against concentration and join all the bubble points by a curve and all the dew points by another curve, then we would get the equilibrium Temperature vs concentration curve for ammonia-water mixtures at that pressure as shown in Fig.16.3. The loci of all the bubble points is called as bubble point line and the loci of all the dew points is known as the dew point line. The bubble point line is the saturated liquid line and the dew point line is the saturated vapour line for the mixture at that pressure. The region between the bubble and dew point lines is the two-phase region where both liquid and vapour coexist in equilibrium. Different bubble point and dew point lines will be obtained if the experiment is carried out with different pressures. For example, Figure 16.4 shows the bubble and dew point lines for two different pressures, P<sub>1</sub> and P<sub>2</sub>. The same results can also be obtained if one starts the experiment initially with superheated vapour and then start cooling it. In this case, the dew point is the temperature at which the first liquid droplet forms from the vapour and the bubble point is the temperature at which the last vapour bubble condenses.

<figure class="fig" id="fig-16-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-02.png" alt="Fig.16.2: A simple experiment illustrating the principle of bubble and dew points" loading="lazy">
<figcaption>Fig.16.2: A simple experiment illustrating the principle of bubble and dew points</figcaption>
</figure>

<figure class="fig" id="fig-16-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-03.png" alt="Fig.16.3: Equilibrium temperature-concentration curve for NH3-H2O at a constant pressure" loading="lazy">
<figcaption>Fig.16.3: Equilibrium temperature-concentration curve for NH<sub>3</sub>-H<sub>2</sub>O at a constant pressure</figcaption>
</figure>

<figure class="fig" id="fig-16-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-04.png" alt="Fig.16.4: Bubble point and dew point curves at two different pressures" loading="lazy">
<figcaption>Fig.16.4: Bubble point and dew point curves at two different pressures</figcaption>
</figure>

Now since the process is carried out in a closed system, the mass of both ammonia and water will be conserved. The concentration of subcooled liquid will be same as the concentration of superheated vapour. However, in the two-phase region in which the saturated liquid exists in equilibrium with saturated vapour, the concentration of liquid and vapour will be different. For example, at point 2 in Fig.16.3, the temperature of saturated liquid and vapour will be same as they are in equilibrium, hence, the concentration of liquid will be ξ<sub>2</sub><sup>L</sup> (intersection of constant temperature line with bubble point line) and that of vapour will be ξ<sub>2</sub><sup>V</sup> (intersection of constant temperature line with dew point line) as shown in the figure. Obviously the vapour formed initially will be richer in the low boiling point substance (ammonia) and the liquid remaining will be rich in high boiling point substance (water). For example, as shown in Fig.16.3, the concentration of the first vapour bubble will be ξ<sub>1</sub><sup>V</sup> and the concentration of the last liquid droplet will be ξ<sub>1</sub><sup>L</sup>.Since the total mass as well as mass of individual components is always conserved, we can write mass balance for total mass (m<sub>total</sub>) and ammonia (m<sub>A</sub>) mass at state 2 as:

<figure class="fig eq" id="eq-16-08-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-08-01.png" alt="Equation (16.6), as printed in the lesson" loading="lazy"></figure>

where m<sub>2</sub> <sup>L</sup>and m<sub>2</sub> <sup>V</sup>are the mass of liquid and vapour at state 2, respectively.

From the above equations it can be easily shown that:

<figure class="fig eq" id="eq-16-08-02"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-08-02.png" alt="Equation (16.7), as printed in the lesson" loading="lazy"></figure>

m<sub>2</sub><sup>V</sup> ⎜⎝ ξ<sub>1</sub> −ξ<sub>2</sub><sup>L</sup> ⎟⎠

<figure class="fig eq" id="eq-16-08-03"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-08-03.png" alt="Equation (16.8), as printed in the lesson" loading="lazy"></figure>

The above equation is called as the mixing rule or lever rule for the binary mixtures such as ammonia and water. It implies that the fraction of liquid and vapour in the two-phase mixture is inversely proportional to the distance between the mixture condition 2 and the saturated liquid and vapour states 2<sup>L</sup>and 2<sup>V</sup>, respectively.

### 16.2.5 Enthalpy of ammonia-water mixtures

Liquid phase:

The enthalpy of ammonia-water solution in liquid phase, h<sup>L</sup> is calculated in a manner similar to that of water-lithium bromide solutions, i.e., by the equation:

<figure class="fig eq" id="eq-16-08-04"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-08-04.png" alt="Equation (16.9), as printed in the lesson" loading="lazy"></figure>

where ξ<sup>L</sup>is the liquid phase mass fraction of ammonia, h<sub>A</sub><sup>L</sup> and h<sub>W</sub><sup>L</sup>are liquid phase enthalpies of pure ammonia and water respectively. Δh<sub>mix</sub> is the heat of mixing, which is negative (exothermic) similar to water-lithium bromide mixtures.

Using the above equation one can calculate the specific enthalpy of ammonia-water solutions at any concentration and temperature provided the heat of mixing is known from measurements. Thus enthalpy charts for solution are plotted as a field of isotherms against mass fraction by taking suitable reference values for enthalpy of ammonia and water. Since pressure does not have a significant effect on liquid enthalpy (except at critical point), normally pressure lines are not shown on typical solution enthalpy charts. Also enthalpy of subcooled liquid is generally assumed to be equal to the saturated enthalpy at that temperature without loss of much accuracy.

Vapour phase:

Evaluation of enthalpy of a mixture of vapours of ammonia and water is more complicated compared to liquid phase enthalpy. This is due to the dependence of vapour enthalpy on both temperature and pressure. However, to simplify the problem, it is generally assumed that ammonia and water vapour mix without any heat of mixing. Then the enthalpy of the vapour mixture, h<sup>V</sup> is given by:

<figure class="fig eq" id="eq-16-09-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-09-01.png" alt="Equation (16.10), as printed in the lesson" loading="lazy"></figure>

where ξ.<sup>V</sup>is the vapour phase mass fraction of ammonia and h<sub>A</sub><sup>V</sup> and h<sub>W</sub><sup>V</sup>are the specific enthalpies of ammonia vapour and water vapour respectively at the temperature of the mixture. However, since vapour enthalpies depend on temperature as well as pressure, one has to evaluate the vapour enthalpy at suitable pressure, which is not equal to the total pressure. An approximate, but practically useful method is to evaluate the vapour enthalpies of ammonia and water at pressures, P<sub>A</sub> and P<sub>W</sub> given by:

P<sub>A</sub> =yP<sub>total</sub>

<figure class="fig eq" id="eq-16-09-02"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-09-02.png" alt="Equation (16.11), as printed in the lesson" loading="lazy"></figure>

P<sub>W</sub> =(1−y)P<sub>total</sub>

where y is the vapour phase mole fraction of ammonia and P<sub>total</sub> is the total pressure. It should be noted that P<sub>A</sub> and P<sub>W</sub> are equal to the partial pressures of ammonia and water only if they behave as ideal gases. However since ammonia and water vapour may not approach the ideal gas behaviour at all temperatures and pressures, in general P<sub>A</sub> and P<sub>W</sub> are not equal to the partial pressures. Using this method enthalpies of ammonia-water mixtures in vapour phase have been obtained as functions of temperature and mass fraction.

### 16.2.6 The complete enthalpy-composition diagram for ammonia-water mixtures

Normally, charts of enthalpy-temperature-mass fraction are available which give both liquid phase as well as vapour enthalpy of mixtures. Figure 16.5 shows one such chart. Figure 16.6 shows the enthalpy-composition diagram at a constant pressure P. In the figure point a represents the condition of saturated liquid mixture at a temperature T with a liquid phase mass fraction of ξ<sup>L</sup>. The liquid phase enthalpy corresponding to this condition is given by h<sup>L</sup>. The composition and enthalpy of vapour mixture in equilibrium with the liquid mixture at temperature T and pressure P are obtained by drawing a vertical line from a upto the auxiliary line and then drawing a horizontal line to the right from the intersection of the vertical line with the auxiliary line. The intersection of this horizontal line with the dew point line a’ gives the vapour phase mass fraction ξ<sup>V</sup> and the vapour phase enthalpy h<sup>V</sup> as shown in the figure. The isotherm T in the two-phase region is obtained by joining points a and a’ as shown in the figure. Point b in the figure lies in the two-phase region. The specific enthalpy of this point h<sub>b</sub> is given by:

<figure class="fig eq" id="eq-16-10-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-10-01.png" alt="Equation (16.12), as printed in the lesson" loading="lazy"></figure>

where ψ<sub>b</sub> is the quality or dryness fraction of the two-phase mixture at b. Since points a, a’ and b are co-linear, the dryness fraction ψ<sub>b</sub> is given by:

<figure class="fig eq" id="eq-16-10-02"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-10-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

In actual enthalpy-composition diagrams the isotherms are not shown in two-phase region as a different set of them exist for each pressure.

It is important to note that it is not possible to fix the state of the mixture (subcooled, saturated, two-phase or superheated) just from temperature and mass fraction alone, though one can calculate enthalpy of the mixture from temperature and mass fraction. This is due to the reason that at a given mass fraction and temperature, depending upon the pressure the point can be subcooled or saturated or superheated.

For example, a liquid mixture with a mass fraction of 0.4 and temperature of 80 °C has an enthalpy of 210 kJ/kg, and it will be in subcooled condition if the pressure is 4.29 bar and saturated if the pressure is 8.75 bar.

<figure class="fig" id="fig-16-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-05.png" alt="Fig.16.5: h-T-ξ chart for ammonia-water solution" loading="lazy">
<figcaption>Fig.16.5: h-T-ξ chart for ammonia-water solution</figcaption>
</figure>

<figure class="fig" id="fig-16-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-06.png" alt="Fig.16.6: Enthalpy-composition diagram of NH3-H2O at a constant pressure P" loading="lazy">
<figcaption>Fig.16.6: Enthalpy-composition diagram of NH<sub>3</sub>-H<sub>2</sub>O at a constant pressure P</figcaption>
</figure>

Determination of temperature of mixture in two-phase region:

A trial-and-error method has to be used to determine the temperature of a point in two-phase region if its enthalpy, liquid phase mass fraction and pressure are known. The trial-and-error method can be graphical or numerical. Figure 16.7 shows a graphical method for finding the temperature of point x in the two-phase region which is at a known pressure P<sub>x</sub>, liquid phase mass fraction ξ<sub>x</sub> and enthalpy h<sub>x</sub>. To start with, point a’ is obtained as shown in the figure by drawing a vertical line from point x upto the auxiliary line and then drawing a horizontal line from the intersection point a” upto the dew point line, the intersection of which gives a’. Then a straight line a’-x-a is drawn as shown. Next point b’ is obtained by drawing a vertical line upto the auxiliary line and then drawing a horizontal line from b” upto the dew point line to get b’. Then line b’-x-b is drawn passing through x. This procedure is repeated until convergence is obtained.

Numerically the temperature can be obtained from the equation, which needs to be satisfied for each end of the isotherm passing through x, i.e.,

<figure class="fig eq" id="eq-16-12-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-12-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

To start with guess values of h<sup>L</sup> and ξ<sup>L</sup> are assumed by taking some point on the bubble point line. Then saturated vapour properties h<sup>V</sup> and ξ<sup>V</sup> are obtained from the enthalpy-composition charts using the guess values of h<sup>L</sup> and ξ<sup>L</sup>. Then using the above equation, new values of h<sup>L</sup> and ξ<sup>L</sup> are obtained. Then these new values are used to obtain next set of h<sup>V</sup> and ξ<sup>V</sup>. This procedure is repeated till the values converge. Once the converged values of h<sup>L</sup> and ξ<sup>L</sup> are obtained then the temperature is read from the enthalpy-composition chart.

<figure class="fig" id="fig-16-07">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-07.png" alt="Fig.16.7: A graphical method for finding temperature of liquid-vapour mixture" loading="lazy">
<figcaption>Fig.16.7: A graphical method for finding temperature of liquid-vapour mixture</figcaption>
</figure>

## 16.3 Basic steady-flow processes with binary mixtures

a) Adiabatic mixing of two streams: When two streams of ammonia-water solutions are mixed adiabatically as shown in Fig.16.8, one can write mass and energy balance equations as:

<figure class="fig eq" id="eq-16-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-13-01.png" alt="Equation (16.17), as printed in the lesson" loading="lazy"></figure>

From the above equations, the mass fraction and enthalpy of the mixture at 3 are given by:

<figure class="fig" id="fig-16-08">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-08.png" alt="Fig.16.8: Adiabatic mixing of two solution streams" loading="lazy">
<figcaption>Fig.16.8: Adiabatic mixing of two solution streams</figcaption>
</figure>

Figure 16.9 shows the adiabatic mixing process with the mixture state 3 lying in two-phase region on the enthalpy-composition diagram. The mixture state in two-phase region implies that some vaporization has occurred during adiabatic mixing of the two inlet streams 1 and 2. The enthalpy and composition of the two-phase mixture at 3 can be obtained by using the equations given above. However, since this is in two-phase region, the mixture consists of saturated liquid and vapour. The dryness fraction and temperature of the mixture (T<sub>3</sub>) have to be obtained by trial-and-error method by applying mixing rules. The fraction of the vapour in the mixture at 3 is then given by:

<figure class="fig eq" id="eq-16-14-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-14-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

b) Mixing of two streams with heat transfer: The process of mixing of two streams with heat transfer takes place in absorber and generator of absorption refrigeration systems. For example, Fig.16.10 shows the mixing of saturated refrigerant vapour (state 1) with saturated solution of refrigerant-absorbent (state 2) in the absorber. The resulting mixture is a solution that is rich in refrigerant (state 3). Since the process is exothermic, heat (Q) is released during this process. Mass and energy balance equations for this process can be written as:

<figure class="fig" id="fig-16-09">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-09.png" alt="Fig.16.9: Adiabatic mixing of two streams on h-T-ξ diagram" loading="lazy">
<figcaption>Fig.16.9: Adiabatic mixing of two streams on h-T-ξ diagram</figcaption>
</figure>

<figure class="fig eq" id="eq-16-16-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-16-01.png" alt="Equation (16.23), as printed in the lesson" loading="lazy"></figure>

From the above equations, the enthalpy of the mixture at 3 is given by:

<figure class="fig eq" id="eq-16-16-02"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-16-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Thus with heat transfer from the mixing chamber, the exit state lies at a vertical distance of (Q/m<sub>3</sub>) below the state which would result without heat transfer (point 3’). The exit point would lie above the state without heat transfer if heat is transferred to the mixing chamber.

c) Throttling process: Throttling or isenthalpic expansion of ammonia-water solution takes place in the solution expansion valve of the absorption refrigeration system. Figure 16.11 shows the throttling process on enthalpy-composition diagram. Since both mass and energy are conserved during this process, and there is neither work nor heat transfer,

<figure class="fig" id="fig-16-10">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-10.png" alt="Fig.16.10: Mixing of two streams with heat transfer" loading="lazy">
<figcaption>Fig.16.10: Mixing of two streams with heat transfer</figcaption>
</figure>

Hence the inlet and outlet states, points 1 and 2 are identical on enthalpy-composition diagram as shown in the figure. However, as there is possibility of vapour generation due to flashing, the exit condition may be a mixture of saturated liquid and vapour at the outlet pressure P<sub>2</sub> then the exit temperature T<sub>2</sub> will be much lower than the inlet temperature T<sub>1</sub>. Taking point 2 as in the two-phase region corresponding to the outlet pressure P<sub>2</sub>, one can get the vapour fraction and exit temperature T<sub>2</sub> by trial-end-error method as discussed earlier.

<figure class="fig" id="fig-16-11">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-11.png" alt="Fig.16.11: Throttling of ammonia-water solution" loading="lazy">
<figcaption>Fig.16.11: Throttling of ammonia-water solution</figcaption>
</figure>

d) Heating and cooling process – concept of rectification: Figure 16.12 shows an arrangement wherein an initially subcooled solution (state 1) is heated in a heat exchanger A (HX A) in such a way that the exit condition 2 lies in the two-phase region. This two-phase mixture then flows into an adiabatic separator (SEP A) where the saturated liquid (state 3) and saturated vapour (state 4) are separated. The saturated vapour at state 4 is then cooled to state 5 in another heat exchanger B (HX B) by rejecting heat <sub>4</sub>Q<sub>5</sub>. The resulting two-phase mixture is then fed to another adiabatic separator B (SEP B), where again the saturated liquid (state 6) and saturated vapour (state 7) are separated. It is assumed that the entire process takes place at a constant pressure and is a steady-flow process.

<figure class="fig" id="fig-16-12">
<img src="content/class-hvac/general/rac-iitkgp/ch-16/fig-16-12.png" alt="Figure" loading="lazy">
</figure>

4 7 <sub>4</sub>Q<sub>5</sub>/m<sub>4</sub>

Fig.16.12: Heating and cooling of NH<sub>3</sub>-H<sub>2</sub>O solution – concept of rectification

Now mass and energy balances are applied to each of the components as shown below:

Heat exchanger A:

Mass balance:

<figure class="fig eq" id="eq-16-18-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-18-01.png" alt="Equation (16.28), as printed in the lesson" loading="lazy"></figure>

Energy balance:

<figure class="fig eq" id="eq-16-18-02"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-18-02.png" alt="Equation (16.29), as printed in the lesson" loading="lazy"></figure>

Separator A:

Mass balance:

<figure class="fig eq" id="eq-16-18-03"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-18-03.png" alt="Equation (16.30), as printed in the lesson" loading="lazy"></figure>

<figure class="fig eq" id="eq-16-18-04"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-18-04.png" alt="Equation (16.31), as printed in the lesson" loading="lazy"></figure>

Energy balance:

<figure class="fig eq" id="eq-16-19-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-19-01.png" alt="Equation (16.32), as printed in the lesson" loading="lazy"></figure>

from the above equations:

<figure class="fig eq" id="eq-16-19-02"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-19-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

<figure class="fig eq" id="eq-16-19-03"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-19-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Similar equations can be obtained for heat exchanger B and separator B. The entire process is also shown on enthalpy-composition diagram in Fig.16.12.

It may be noted that from the above arrangement consisting of heating, cooling and separation, one finally obtains a vapour at state 7 that is rich in ammonia. That is the combination of heat exchangers with separators is equivalent to the process of rectification. Heat exchanger A plays the role of generator, while heat exchanger B plays the role of dephlegmator. To improve the process of rectification in actual vapour absorption refrigeration systems, a rectifying column is introduced between the generator and dephlegmator. In the rectifying column, the vapour from the separator A comes in contact with the saturated liquid coming from separator B. As a result, there will be heat and mass transfer between the vapour and liquid and finally the vapour comes out at a much higher concentration of ammonia.

The practical ammonia-water based vapour absorption refrigeration system incorporating rectifying column and dephlegmator in addition to the basic components will be discussed in the next lesson.

## Questions and answers

1. Presence of water vapour in the refrigerant circuit of a NH<sub>3</sub>-H<sub>2</sub>O system:

a) Decreases evaporator temperature

b) Increases evaporator temperature

c) Increases circulation ratio

d) Leads to non-isothermal heat transfer in evaporator and condenser

**Ans.** b), c) and d)

2. Compared to H<sub>2</sub>O-LiBr systems, a NH<sub>3</sub>-H<sub>2</sub>O system:

a) Requires additional components due to the requirement of rectification

b) Yields higher COP

c) Yields lower COP

d) Increases design complexity and system cost

**Ans.** a), c) and d)

3. Which of the following statements regarding the definition of concentration are TRUE:

a) A strong solution of H<sub>2</sub>O-LiBr implies a solution rich in refrigerant

b) A strong solution of H<sub>2</sub>O-LiBr implies a solution weak in refrigerant

c) A strong solution of NH<sub>3</sub>-H<sub>2</sub>O implies a solution rich in refrigerant

d) A strong solution of NH<sub>3</sub>-H<sub>2</sub>O implies a solution weak in refrigerant

**Ans.** b) and c)

4. Which of the following statements regarding NH<sub>3</sub>-H<sub>2</sub>O solution are TRUE:

a) The bubble point temperature is always higher than dew point temperature

b) The bubble point temperature is always lower than dew point temperature

c) At a given pressure, the bubble point and dew point temperatures are higher than the saturation temperature of NH<sub>3</sub> but lower than the saturation temperature of H<sub>2</sub>O

d) At a given pressure, the bubble point and dew point temperatures are lower than the saturation temperature of NH<sub>3</sub> but higher than the saturation temperature of H<sub>2</sub>O

**Ans.** : b) and c)

5. For NH<sub>3</sub>-H<sub>2</sub>O solution at equilibrium, which of the following statements are FALSE:

a) The concentration of liquid phase is lower than the concentration of vapour phase

b) The enthalpy of subcooled solution is a function of temperature and pressure

c) The enthalpy of superheated vapour is a function of temperature only

d) The state of the mixture can be uniquely determined by temperature and concentration

**Ans.** : b) and d)

6. When a binary solution of NH<sub>3</sub>-H<sub>2</sub>O is throttled adiabatically:

a) Temperature always remains constant

b) Temperature may decrease

c) Temperature may increase

d) Enthalpy always remains constant

**Ans.** : b) and d)

7. A binary mixture of NH<sub>3</sub> - H<sub>2</sub>O is at a temperature of 40 °C and a liquid phase mole fraction x of 0.5. Find the vapour pressure of the solution, if the activity coefficient of the solution is 0.65. The saturation pressures of ammonia and water at 40 °C are 1557 kPa and 7.375 kPa, respectively.

**Ans.** : From Raoult’s law, the vapour pressure is given by:

<figure class="fig eq" id="eq-16-21-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-21-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Using the definition of activity coefficient, a; the actual vapour pressure P<sub>v</sub> is given by:

<figure class="fig eq" id="eq-16-21-02"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-21-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

8. A binary vapour mixture consisting of ammonia and water is at a mole fraction of 0.9 and 10 °C. If the partial pressures of ammonia and water vapour in the mixture are 616.25 kPa and 1.227 kPa, respectively; and the specific vapour enthalpies of ammonia and water are 1471.57 kJ/kg and 2519.9 kJ/kg, respectively, find a) the vapour pressure of the mixture, and b) the specific enthalpy of the mixture.

**Ans.** :

a) Assume the vapour mixture to behave as a mixture of ideal gases, then the total pressure of the mixture P<sub>v</sub> is given by:

<figure class="fig eq" id="eq-16-21-03"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-21-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

b) The mass fraction of the mixture ξ<sup>V</sup> is given by:

<figure class="fig eq" id="eq-16-21-04"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-21-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Since the mole fraction of the vapour mixture is 0.9 ⇒ n<sub>A</sub> = 9 n<sub>W</sub>

Substituting this in the expression for mass fraction, we find that ξ<sup>V</sup> = 0.895

Again assuming the vapour mixture to behave as a mixture of ideal gases; the enthalpy of the mixture is given by:

<figure class="fig eq" id="eq-16-21-05"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-21-05.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

9. Find the dryness fraction (quality) and specific enthalpy of the two-phase (liquid & vapour) of ammonia-water mixture using the following data:

Liquid phase mass fraction, ξ<sup>L</sup> = 0.30 Vapour phase mass fraction, ξ<sup>V</sup> = 0.87 Mass fraction of 2-phase mixture, ξ = 0.50 Specific enthalpy of saturated liquid, h<sup>L</sup> = 340 kJ/kg Specific enthalpy of saturated vapour, h<sup>V</sup> = 1640 kJ/kg

**Ans.** :

<figure class="fig eq" id="eq-16-22-01"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-22-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Enthalpy of the two-phase mixture is given by:

<figure class="fig eq" id="eq-16-22-02"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-22-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

9. Two solution streams are mixed in a steady flow device. A heat transfer rate of 24 kW takes place from the device. Find the exit concentration and enthalpy using the data given below:

Stream 1: Mass flow rate, m<sub>1</sub> = 0.1 kg/s

<figure class="fig eq" id="eq-16-22-03"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-22-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Stream 2: Mass flow rate, m<sub>2</sub> = 0.3 kg/s

<figure class="fig eq" id="eq-16-22-04"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-22-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

**Ans.** :

From mass balance of solution and ammonia, the exit concentration is given by ξ<sub>3</sub> :

<figure class="fig eq" id="eq-16-22-05"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-22-05.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

From energy balance of solution and ammonia, the exit concentration is given by h<sub>3</sub>:

<figure class="fig eq" id="eq-16-22-06"><img src="content/class-hvac/general/rac-iitkgp/ch-16/eq-16-22-06.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 16. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://archive.nptel.ac.in/courses/112/105/112105129).*
