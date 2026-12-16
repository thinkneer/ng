# Lesson 27 · Psychrometry

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 34 · Psychrometry
youtube: https://www.youtube.com/watch?v=qAOJzp7ckGo
channel: nptelhrd
note: Lecture 34 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions.
```

## 27.1 Introduction

Atmospheric air makes up the environment in almost every type of air conditioning system. Hence a thorough understanding of the properties of atmospheric air and the ability to analyze various processes involving air is fundamental to air conditioning design.

Psychrometry is the study of the properties of mixtures of air and water vapour.

Atmospheric air is a mixture of many gases plus water vapour and a number of pollutants (Fig.27.1). The amount of water vapour and pollutants vary from place to place. The concentration of water vapour and pollutants decrease with altitude, and above an altitude of about 10 km, atmospheric air consists of only dry air. The pollutants have to be filtered out before processing the air. Hence, what we process is essentially a mixture of various gases that constitute air and water vapour. This mixture is known as moist air.

The moist air can be thought of as a mixture of dry air and moisture. For all practical purposes, the composition of dry air can be considered as constant. In 1949, a standard composition of dry air was fixed by the International Joint Committee on Psychrometric data. It is given in Table 27.1.

| Constituent | Molecular weight | Mol fraction |
|---|---|---|
| Oxygen | 32.000 | 0.2095 |
| Nitrogen | 28.016 | 0.7809 |
| Argon | 39.944 | 0.0093 |
| Carbon dioxide | 44.010 | 0.0003 |

*Table 27.1: Composition of standard air*

Based on the above composition the molecular weight of dry air is found to be 28.966 and the gas constant R is 287.035 J/kg.K.

As mentioned before the air to be processed in air conditioning systems is a mixture of dry air and water vapour. While the composition of dry air is constant, the amount of water vapour present in the air may vary from zero to a maximum depending upon the temperature and pressure of the mixture (dry air + water vapour).

At a given temperature and pressure the dry air can only hold a certain maximum amount of moisture. When the moisture content is maximum, then the air is known as saturated air, which is established by a neutral equilibrium between the moist air and the liquid or solid phases of water.

For calculation purposes, the molecular weight of water vapour is taken as 18.015 and its gas constant is 461.52 J/kg.K.

<figure class="fig" id="fig-27-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-27/fig-27-01.png" alt="Fig.27.1: Atmospheric air" loading="lazy">
<figcaption>Fig.27.1: Atmospheric air</figcaption>
</figure>

## 27.2 Methods for estimating properties of moist air

In order to perform air conditioning calculations, it is essential first to estimate various properties of air. It is difficult to estimate the exact property values of moist air as it is a mixture of several permanent gases and water vapour. However, moist air upto 3 atm. pressure is found to obey perfect gas law with accuracy sufficient for engineering calculations. For higher accuracy Goff and Gratch tables can be used for estimating moist air properties. These tables are obtained using mixture models based on fundamental principles of statistical mechanics that take into account the real gas behaviour of dry air and water vapour. However, these tables are valid for a barometric pressure of 1 atm. only. Even though the calculation procedure is quite complex, using the mixture models it is possible to estimate moist air properties at other pressures also. However, since in most cases the pressures involved are low, one can apply the perfect gas model to estimate psychrometric properties.

### 27.2.1 Basic gas laws for moist air

According to the Gibbs-Dalton law for a mixture of perfect gases, the total pressure exerted by the mixture is equal to the sum of partial pressures of the constituent gases. According to this law, for a homogeneous perfect gas mixture occupying a volume V and at temperature T, each constituent gas behaves as though the other gases are not present (i.e., there is no interaction between the gases). Each gas obeys perfect gas equation. Hence, the partial pressures exerted by each gas, p<sub>1</sub>,p<sub>2</sub>,p<sub>3</sub> … and the total pressure p<sub>t</sub> are given by:

<figure class="fig eq" id="eq-27-05-01"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-05-01.png" alt="Equation: p1 = n1RVuT; p2 = n2RVuT; p3 = n3RVuT ...... (27.1) pt = p1 +p2 +p3 +......" loading="lazy"></figure>

where n<sub>1</sub>,n<sub>2</sub>,n<sub>3</sub>,… are the number of moles of gases 1,2,3,…

Applying this equation to moist air.

<figure class="fig eq" id="eq-27-05-02"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-05-02.png" alt="Equation: p =pt =pa +pv (27.2)" loading="lazy"></figure>

where p = p<sub>t</sub> = total barometric pressure

<figure class="fig eq" id="eq-27-05-03"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-05-03.png" alt="Equation: pa = partial pressure of dry air pv = partial pressure of water vapour" loading="lazy"></figure>

### 27.2.2 Important psychrometric properties

Dry bulb temperature (DBT) is the temperature of the moist air as measured by a standard thermometer or other temperature measuring instruments.

<aside class="side-note"><b>ASHRAE Handbook companion:</b> Moist-air property relations is in Fundamentals Ch 1, <a href="#/hvac/ashrae-companion/ch-01">Psychrometrics</a>: our own notes in the Handbook's order, with your Handbook PDF's pages for it beside them.</aside>

Saturated vapour pressure (p<sub>sat</sub>) is the saturated partial pressure of water vapour at the dry bulb temperature. This is readily available in thermodynamic tables and charts. ASHRAE suggests the following regression equation for saturated vapour pressure of water, which is valid for 0 to 100 °C.

<figure class="fig eq" id="eq-27-05-04"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-05-04.png" alt="Equation: ln(psat) = c1 +c2 +c3T +c4T2 +c5T3 +c6ln(T) (27.3) T" loading="lazy"></figure>

where p<sub>sat</sub> = saturated vapor pressure of water in kiloPascals T = temperature in K The regression coefficients c<sub>1</sub> to c<sub>6</sub> are given by:

c<sub>1</sub> = -5.80022006E+03, c<sub>2</sub> = -5.516256E+00, c<sub>3</sub> = -4.8640239E-02 c<sub>4</sub> = 4.1764768E-05, c<sub>5</sub> = -1.4452093E-08, c<sub>6</sub> = 6.5459673E+00

Relative humidity (Φ) is defined as the ratio of the mole fraction of water vapour in moist air to mole fraction of water vapour in saturated air at the same temperature and pressure. Using perfect gas equation we can show that:

φ = partial pressure of water vapour = pv saturation pressure ofpure water vapour at same temperature psat

<figure class="fig eq" id="eq-27-06-01"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-06-01.png" alt="Equation: (27.4)" loading="lazy"></figure>

Relative humidity is normally expressed as a percentage. When Φ is 100 percent, the air is saturated.

Humidity ratio (W): The humidity ratio (or specific humidity) W is the mass of water associated with each kilogram of dry air<sup>1</sup>. Assuming both water vapour and dry air to be perfect gases<sup>2</sup>, the humidity ratio is given by:

<figure class="fig eq" id="eq-27-06-02"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-06-02.png" alt="Equation: W = kg of water vapour = pvV/RvT = pv /Rv (27.5) kg of dry air paV/RaT (pt −pv)/Ra" loading="lazy"></figure>

Substituting the values of gas constants of water vapour and air R<sub>v</sub> and R<sub>a</sub> in the above equation; the humidity ratio is given by:

<figure class="fig eq" id="eq-27-06-03"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-06-03.png" alt="Equation: W = 0.622 pv (27.6) pt −pv" loading="lazy"></figure>

For a given barometric pressure p<sub>t</sub>, given the DBT, we can find the saturated vapour pressure p<sub>sat</sub> from the thermodynamic property tables on steam. Then using the above equation, we can find the humidity ratio at saturated conditions, W<sub>sat</sub>.

It is to be noted that, W is a function of both total barometric pressure and vapor pressure of water.

Dew-point temperature: If unsaturated moist air is cooled at constant pressure, then the temperature at which the moisture in the air begins to condense is known as dew-point temperature (DPT) of air. An approximate equation for dew-point temperature is given by:

<figure class="fig eq" id="eq-27-06-04"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-06-04.png" alt="Equation: 4030(DBT +235) DPT = − 235 (27.7) 4030 −(DBT +235)lnφ" loading="lazy"></figure>

where Φ is the relative humidity (in fraction). DBT & DPT are in °C. Of course, since from its definition, the dew point temperature is the saturation temperature corresponding to the vapour pressure of water vapour, it can be obtained from steam tables or using Eqn.(27.3).

<sup>1</sup> Properties such as humidity ratio, enthalpy and specific volume are based on 1 kg of dry air. This is useful as the total mass of moist air in a process varies by the addition/removal of water vapour, but the mass of dry air remains constant. <sup>2</sup> Dry air is assumed to be a perfect gas as its temperature is high relative to its saturation temperature, and water vapour is assumed to be a perfect gas because its pressure is low relative to its saturation pressure. These assumptions result in accuracies, that are, sufficient for engineering calculations (less than 0.7 percent as shown by Threlkeld). However, more accurate results can be obtained by using the data developed by Goff and Gratch in 1945.

Degree of saturation μ: The degree of saturation is the ratio of the humidity ratio W to the humidity ratio of a saturated mixture W<sub>s</sub> at the same temperature and pressure, i.e.,

<figure class="fig eq" id="eq-27-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-07-01.png" alt="Equation: W μ= (27.8) Ws t,P" loading="lazy"></figure>

Enthalpy: The enthalpy of moist air is the sum of the enthalpy of the dry air and the enthalpy of the water vapour. Enthalpy values are always based on some reference value. For moist air, the enthalpy of dry air is given a zero value at 0 °C, and for water vapour the enthalpy of saturated water is taken as zero at 0 °C. The enthalpy of moist air is given by:

<figure class="fig eq" id="eq-27-07-02"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-07-02.png" alt="Equation: h=ha + Whg =cpt+W(hfg +cpwt) (27.9)" loading="lazy"></figure>

where c<sub>p</sub> = specific heat of dry air at constant pressure, kJ/kg.K c<sub>pw</sub> = specific heat of water vapor, kJ/kg.K t = Dry-bulb temperature of air-vapor mixture, °C W = Humidity ratio, kg of water vapor/kg of dry air h<sub>a</sub> = enthalpy of dry air at temperature t, kJ/kg h<sub>g</sub> = enthalpy of water vapor<sup>3</sup> at temperature t, kJ/kg h<sub>fg</sub> = latent heat of vaporization at 0 °C, kJ/kg

The unit of h is kJ/kg of dry air. Substituting the approximate values of c<sub>p</sub> and h<sub>g</sub>, we obtain:

<figure class="fig eq" id="eq-27-07-03"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-07-03.png" alt="Equation: h=1.005t+W(2501+1.88t) (27.10)" loading="lazy"></figure>

Humid specific heat: From the equation for enthalpy of moist air, the humid specific heat of moist air can be written as:

<figure class="fig eq" id="eq-27-07-04"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-07-04.png" alt="Equation: cpm = cp + W.cpw (27.11)" loading="lazy"></figure>

where c<sub>pm</sub> = humid specific heat, kJ/kg.K c<sub>p</sub> = specific heat of dry air, kJ/kg.K c<sub>pw</sub> = specific heat of water vapor, kJ/kg W = humidity ratio, kg of water vapor/kg of dry air

Since the second term in the above equation (w.c<sub>pw</sub>) is very small compared to the first term, for all practical purposes, the humid specific heat of moist air, c<sub>pm</sub> can be taken as 1.0216 kJ/kg dry air.K

Specific volume: The specific volume is defined as the number of cubic meters of moist air per kilogram of dry air. From perfect gas equation since the volumes occupied by the individual substances are the same, the specific volume is also equal to the number of cubic meters of dry air per kilogram of dry air, i.e.,

<sup>3</sup> Though the water vapor in moist air is likely to be superheated, no appreciable error results if we assume it to be saturated. This is because of the fact that the constant temperature lines in the superheated region on a Mollier chart (h vs s) are almost horizontal.

<figure class="fig eq" id="eq-27-08-01"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-08-01.png" alt="Equation: v =RaT = RaT m3 /kg dry air (27.12) pa pt −pv" loading="lazy"></figure>

### 27.2.3 Psychrometric chart

A Psychrometric chart graphically represents the thermodynamic properties of moist air. Standard psychrometric charts are bounded by the dry-bulb temperature line (abscissa) and the vapour pressure or humidity ratio (ordinate). The Left Hand Side of the psychrometric chart is bounded by the saturation line. Figure 27.2 shows the schematic of a psychrometric chart. Psychrometric charts are readily available for standard barometric pressure of 101.325 kPa at sea level and for normal temperatures (0-50 °C). ASHRAE has also developed psychrometric charts for other temperatures and barometric pressures (for low temperatures: -40 to 10 °C, high temperatures 10 to 120 °C and very high temperatures 100 to 120 °C)

<figure class="fig" id="fig-27-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-27/fig-27-02.png" alt="Fig.27.2: Schematic of a psychrometric chart for a given barometric pressure" loading="lazy">
<figcaption>Fig.27.2: Schematic of a psychrometric chart for a given barometric pressure</figcaption>
</figure>

## 27.3 Measurement of psychrometric properties

Based on Gibbs’ phase rule, the thermodynamic state of moist air is uniquely fixed if the barometric pressure and two other independent properties are known. This means that at a given barometric pressure, the state of moist air can be determined by measuring any two independent properties. One of them could be the dry-bulb temperature (DBT), as the measurement of this temperature is fairly simple and accurate. The accurate measurement of other independent parameters such as humidity ratio is very difficult in practice. Since measurement of temperatures is easier, it would be convenient if the other independent parameter is also a temperature. Of course, this could be the dew-point temperature (DPT), but it is observed that accurate measurement of dew-point temperature is difficult. In this context, a new independent temperature parameter called the wet-bulb temperature (WBT) is defined. Compared to DPT, it is easier to measure the wet-bulb temperature of moist air. Thus knowing the dry-bulb and wet-bulb temperatures from measurements, it is possible to find the other properties of moist air.

To understand the concept of wet-bulb temperature, it is essential to understand the process of combined heat and mass transfer.

### 27.3.1 Combined heat and mass transfer; the straight line law

The straight line law states that “when air is transferring heat and mass (water) to or from a wetted surface, the condition of air shown on a psychrometric chart drives towards the saturation line at the temperature of the wetted surface”.

For example, as shown in Fig.27.3, when warm air passes over a wetted surface its temperature drops from 1 to 2. Also, since the vapor pressure of air at 1 is greater than the saturated vapor pressure at t<sub>w</sub>, there will be moisture transfer from air to water, i.e., the warm air in contact with cold wetted surface cools and dehumidifies. According to the straight line law, the final condition of air (i.e., 2) lies on a straight line joining 1 with t<sub>w</sub> on the saturation line. This is due to the value of unity of the Lewis number, that was discussed in an earlier chapter on analogy between heat and mass transfer.

<figure class="fig" id="fig-27-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-27/fig-27-03.png" alt="Fig.27.3: Principle of straight-line law for air-water mixtures" loading="lazy">
<figcaption>Fig.27.3: Principle of straight-line law for air-water mixtures</figcaption>
</figure>

### 27.3.2 Adiabatic saturation and thermodynamic wet bulb temperature

Adiabatic saturation temperature is defined as that temperature at which water, by evaporating into air, can bring the air to saturation at the same temperature adiabatically. An adiabatic saturator is a device using which one can measure theoretically the adiabatic saturation temperature of air.

As shown in Fig.27.4, an adiabatic saturator is a device in which air flows through an infinitely long duct containing water. As the air comes in contact with water in the duct, there will be heat and mass transfer between water and air. If the duct is infinitely long, then at the exit, there would exist perfect equilibrium between air and water at steady state. Air at the exit would be fully saturated and its temperature is equal to that of water temperature. The device is adiabatic as the walls of the chamber are thermally insulated. In order to continue the process, make-up water has to be provided to compensate for the amount of water evaporated into the air. The temperature of the make-up water is controlled so that it is the same as that in the duct.

After the adiabatic saturator has achieved a steady-state condition, the temperature indicated by the thermometer immersed in the water is the thermodynamic wet-bulb temperature. The thermodynamic wet bulb temperature will be less than the entering air DBT but greater than the dew point temperature.

Certain combinations of air conditions will result in a given sump temperature, and this can be defined by writing the energy balance equation for the adiabatic saturator. Based on a unit mass flow rate of dry air, this is given by:

<figure class="fig eq" id="eq-27-10-01"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-10-01.png" alt="Equation: h1=h2 − (W2 − W1)hf (27.13)" loading="lazy"></figure>

where h<sub>f</sub> is the enthalpy of saturated liquid at the sump or thermodynamic wet-bulb temperature, h<sub>1</sub> and h<sub>2</sub> are the enthalpies of air at the inlet and exit of the adiabatic saturator, and W<sub>1</sub> and W<sub>2</sub> are the humidity ratio of air at the inlet and exit of the adiabatic saturator, respectively.

It is to be observed that the thermodynamic wet-bulb temperature is a thermodynamic property, and is independent of the path taken by air. Assuming the humid specific heat to be constant, from the enthalpy balance, the thermodynamic wet-bulb temperature can be written as:

<figure class="fig eq" id="eq-27-10-02"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-10-02.png" alt="Equation: hfg,2 t2 = t1− (w2 − w1) (27.14) cpm" loading="lazy"></figure>

where h<sub>fg,2</sub> is the latent heat of vaporization at the saturated condition 2. Thus measuring the dry bulb (t<sub>1</sub>) and wet bulb temperature (t<sub>2</sub>) one can find the inlet humidity ratio (W<sub>1</sub>) from the above expression as the outlet saturated humidity ratio (W<sub>2</sub>) and latent heat heat of vaporizations are functions of t<sub>2</sub> alone (at fixed barometric pressure).

On the psychrometric chart as shown in Fig.27.4, point 1 lies below the line of constant enthalpy that passes through the saturation point 2. t<sub>2</sub> = f(t<sub>1</sub>,W<sub>1</sub>) is not a unique function, in the sense that there can be several combinations of t<sub>1</sub> and W<sub>1</sub> which can result in the same sump temperature in the adiabatic saturator. A line passing through all these points is a constant wet bulb temperature line. Thus all inlet conditions that result in the same sump temperature, for example point 1’ have the same wet bulb temperature. The line is a straight line according to the straight-line law. The straight-line joining 1 and 2 represents the path of the air as it passes through the adiabatic saturator.

Normally lines of constant wet bulb temperature are shown on the psychrometric chart. The difference between actual enthalpy and the enthalpy obtained by following constant wet-bulb temperature is equal to (w<sub>2</sub>-w<sub>1</sub>)h<sub>f</sub>.

<figure class="fig" id="fig-27-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-27/fig-27-04.png" alt="Fig.27.4: The process of adiabatic saturation of air" loading="lazy">
<figcaption>Fig.27.4: The process of adiabatic saturation of air</figcaption>
</figure>

Moist air Moist air


<figure class="fig" id="fig-27-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-27/fig-27-05.png" alt="Fig.27.5: Adiabatic saturation process 1-2 on psychrometric chart" loading="lazy">
<figcaption>Fig.27.5: Adiabatic saturation process 1-2 on psychrometric chart</figcaption>
</figure>

### 27.3.3 Wet-Bulb Thermometer

In practice, it is not convenient to measure the wet-bulb temperature using an adiabatic saturator. In stead, a thermometer with a wetted wick is used to measure the wet bulb temperature as shown in Fig.27.6. It can be observed that since the area of the wet bulb is finite, the state of air at the exit of the wet bulb will not be saturated, in stead it will be point 2 on the straight line joining 1 and i, provided the temperature of water on the wet bulb is i. It has been shown by Carrier, that this is a valid assumption for air-water mixtures. Hence for air-water mixtures, one can assume that the temperature measured by the wet-bulb thermometer is equal to the thermodynamic wet-bulb temperature<sup>4</sup>. For other gas-vapor mixtures, there can be

<figure class="fig" id="fig-27-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-27/fig-27-06.png" alt="Fig.27.6: Schematic of a wet-bulb thermometer and the process on psychrometric chart" loading="lazy">
<figcaption>Fig.27.6: Schematic of a wet-bulb thermometer and the process on psychrometric chart</figcaption>
</figure>

<sup>4</sup> By performing energy balance across the wet-bulb, it can be shown that, the temperature measured by the wet-bulb thermometer is: t2 = t1 − (kw /hc)hfg(wi − w); where kw is the mass transfer coefficient for air-water mixtures, the ratio (h<sub>c</sub>/k<sub>w</sub>c<sub>pm</sub>) = Lewis number is ≈1, hence, the wick temperature is approximately equal to the thermodynamic wet-bulb temperature. It should be noted that, unlike thermodynamic WBT, the WBT of wet bulb thermometer is not a thermodynamic property as it depends upon the rates of heat and mass transfer between the wick and air.

## 27.4 Calculation of psychrometric properties from p, DBT and WBT

As mentioned before, to fix the thermodynamic state of moist air, we need to know three independent properties. The properties that are relatively easier to measure, are: the barometric pressure, dry-bulb temperature and wet-bulb temperature. For a given barometric pressure, knowing the dry bulb and wet bulb temperatures, all other properties can be easily calculated from the psychrometric equations. The following are the empirical relations for the vapor pressure of water in moist air:

i) Modified Apjohn equation:

<figure class="fig eq" id="eq-27-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-13-01.png" alt="Equation: , 1.8p(t − t,) pv =pv − (27.15) 2700" loading="lazy"></figure>

ii) Modified Ferrel equation:

<figure class="fig eq" id="eq-27-13-02"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-13-02.png" alt="Equation: pv = p,v − 0.00066p(t − t,)⎡⎢⎣1+ 115.87t1⎤⎥⎦ (27.16)" loading="lazy"></figure>

iii) Carrier equation:

<figure class="fig eq" id="eq-27-13-03"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-13-03.png" alt="Equation: pv = p,v − 1.8(p −p,v)(t − t,) (27.17) 2800 −1.3(1.8t + 32)" loading="lazy"></figure>

where t = dry bulb temperature, °C t<sup>’</sup> = wet bulb temperature, °C p = barometric pressure p<sub>v</sub> = vapor pressure p<sub>v</sub>’ = saturation vapor pressure at wet-bulb temperature

The units of all the pressures in the above equations should be consistent.

Once the vapor pressure is calculated, then all other properties such as relative humidity, humidity ratio, enthalpy, humid volume etc. can be calculated from the psychrometric equations presented earlier.

## 27.5 Psychrometer

Any instrument capable of measuring the psychrometric state of air is called a psychrometer. As mentioned before, in order to measure the psychrometric state of air, it is required to measure three independent parameters. Generally two of these are the barometric pressure and air dry-bulb temperature as they can be measured easily and with good accuracy.

Two types of psychrometers are commonly used. Each comprises of two thermometers with the bulb of one covered by a moist wick. The two sensing bulbs are separated and shaded from each other so that the radiation heat transfer between them becomes negligible. Radiation shields may have to be used over the bulbs if the surrounding temperatures are considerably different from the air temperature.

The sling psychrometer is widely used for measurements involving room air or other applications where the air velocity inside the room is small. The sling psychrometer consists of two thermometers mounted side by side and fitted in a frame with a handle for whirling the device through air. The required air circulation (≈ 3 to 5 m/s) over the sensing bulbs is obtained by whirling the psychrometer (≈ 300 RPM). Readings are taken when both the thermometers show steady-state readings.

In the aspirated psychrometer, the thermometers remain stationary, and a small fan, blower or syringe moves the air across the thermometer bulbs.

The function of the wick on the wet-bulb thermometer is to provide a thin film of water on the sensing bulb. To prevent errors, there should be a continuous film of water on the wick. The wicks made of cotton or cloth should be replaced frequently, and only distilled water should be used for wetting it. The wick should extend beyond the bulb by 1 or 2 cms to minimize the heat conduction effects along the stem.

Other types of psychrometric instruments:

1. Dunmore Electric Hygrometer

2. DPT meter

3. Hygrometer (Using horse’s or human hair)

## Questions and answers

1. Which of the following statements are TRUE?

a) The maximum amount of moisture air can hold depends upon its temperature and barometric pressure

b) Perfect gas model can be applied to air-water mixtures when the total pressure is high

c) The minimum number of independent properties to be specified for fixing the state of moist air is two

d) The minimum number of independent properties to be specified for fixing the state of moist air is three

**Ans.** : a) and d)

2. Which of the following statements are TRUE?

a) Straight-line law is applicable to any fluid-air mixtures

b) Straight-line law is applicable to any water-air mixtures only

c) Straight-line holds good as long as the Prandtl number is close to unity

d) Straight-line holds good as long as the Lewis number is close to unity

**Ans.** : b) and d)

3. Which of the following statements are TRUE?

a) When the dry bulb temperature is equal to dew point temperature, the relative humidity of air-water mixture is 1.0

b) All specific psychrometric properties of moist air are based on unit mass of water vapour

c) All specific psychrometric properties of moist air are based on unit mass of dry air

d) All specific psychrometric properties of moist air are based on unit mass of moist air

**Ans.** : a) and d)

4. Which of the following statements are TRUE?

a) Thermodynamic WBT is a property of moist air, while WBT as measured by wet bulb thermometer is not a property

b) Both the thermodynamic WBT and WBT as measured by wet bulb thermometer are properties of moist air

c) Under no circumstances, dry bulb and wet bulb temperatures are equal

d) Wet bulb temperature is always lower than dry bulb temperature, but higher than dew point temperature

**Ans.** : a)

5. On a particular day the weather forecast states that the dry bulb temperature is 37 °C, while the relative humidity is 50% and the barometric pressure is 101.325 kPa. Find the humidity ratio, dew point temperature and enthalpy of moist air on this day.

**Ans.** :

At 37 °C the saturation pressure (p<sub>s</sub>) of water vapour is obtained from steam tables as 6.2795 kPa.

Since the relative humidity is 50%, the vapour pressure of water in air (p<sub>v</sub>) is:

<figure class="fig eq" id="eq-27-15-01"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-15-01.png" alt="Equation: pv = 0.5 x ps = 0.5 x 6.2795 = 3.13975 kPa" loading="lazy"></figure>

the humidity ratio W is given by:

W = 0.622 x p<sub>v</sub>/(p<sub>t</sub>−p<sub>v</sub>) = 0.622 x 3.13975/(101.325−3.13975) = 0.01989 kgw/kgda

(Ans.) The enthalpy of air (h) is given by the equation:

h = 1.005t+W(2501+1.88t) = 1.005 x 37+0.01989(2501+1.88 x 37) = 88.31 kJ/kgda

(Ans.)

6. Will the moisture in the above air condense when it comes in contact with a cold surface whose surface temperature is 24 °C?

**Ans.** : Moisture in condense when it is cooled below its dew point temperature.

The dew point temperature of the air at 37 °C and 50 % relative humidity is equal to the saturation temperature of water at a vapour pressure of 3.13975 kPa.

From steam tables, the saturation temperature of water at 3.13975 Kpa is 24.8 °C, hence moisture in air will condense when it comes in contact with the cold surface whose temperature is lower than the dew point temperature. (Ans.)

7. Moist air at 1 atm. pressure has a dry bulb temperature of 32 °C and a wet bulb temperature of 26 °C. Calculate a) the partial pressure of water vapour, b) humidity ratio, c) relative humidity, d) dew point temperature, e) density of dry air in the mixture, f) density of water vapour in the mixture and g) enthalpy of moist air using perfect gas law model and psychrometric equations.

**Ans.** :

a) Using modified Apjohn equation and the values of DBT, WBT and barometric pressure, the vapour pressure is found to be:

p<sub>v</sub> = 2.956 kPa (Ans.)

b) The humidity ratio W is given by:

W = 0.622 x 2.956/(101.325-2.956) = 0.0187 kgw/kgda (Ans.)

c) Relative humidity RH is given by:

RH = (p<sub>v</sub>/p<sub>s</sub>) x 100 = (p<sub>v</sub>/saturation pressure at 32 °C) x 100

From steam tables, the saturation pressure of water at 32 °C is 4.7552 kPa, hence,

RH = (2.956/4.7552) x 100 = 62.16% (Ans.)

d) Dew point temperature is the saturation temperature of steam at 2.956 kPa. Hence using steam tables we find that:

DPT = T<sub>sat</sub>(2.956 kPa) = 23.8 °C (Ans.)

e) Density of dry air and water vapour

Applying perfect gas law to dry air:

Density of dry air ρ<sub>a</sub> =(p<sub>a</sub>/R<sub>a</sub>T)=(p<sub>t</sub>−p<sub>v</sub>)/R<sub>a</sub>T = (101.325−2.956)/(287.035 x 305)x10<sup>3</sup>

<figure class="fig eq" id="eq-27-16-01"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-16-01.png" alt="Equation: = 1.1236 kg/m3 of dry air (Ans.)" loading="lazy"></figure>

f) Similarly the density of water vapour in air is obtained using perfect gas law as:

Density of water vapour ρv = (p<sub>v</sub>/R<sub>v</sub>T) = 2.956 x 10<sup>3</sup>/(461.52 x 305) = 0.021 kg/m<sup>3</sup>

(Ans.)

g) Enthalpy of moist air is found from the equation:

h = 1.005 x t+W(2501+1.88 x t) = 1.005 x 32 + 0.0187(2501+1.88 X 32)

<figure class="fig eq" id="eq-27-16-02"><img src="content/class-hvac/general/rac-iitkgp/ch-27/eq-27-16-02.png" alt="Equation: h= 80.05 kJ/kg of dry air (Ans.)" loading="lazy"></figure>

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 27. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://nptel.ac.in/courses/112105129?tab=lessons).*
