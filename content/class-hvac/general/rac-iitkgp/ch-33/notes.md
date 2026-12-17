# Lesson 33 · Cooling and Heating Load Calculations – Solar Radiation through Fenestration

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 40 · Cooling and Heating Load Calculations
youtube: https://www.youtube.com/watch?v=-qklYqy0mQA
channel: nptelhrd
note: Lecture 40 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions. The video course teaches cooling and heating loads over Lectures 39–42 ([Lecture 39](https://www.youtube.com/watch?v=Dj8ATzgrxyA), [Lecture 40](https://www.youtube.com/watch?v=-qklYqy0mQA), [Lecture 41](https://www.youtube.com/watch?v=rdlAbd5_8aA), [Lecture 42](https://www.youtube.com/watch?v=2Z3Q32CG9xQ)), and its split of topics is not the same as these lessons, so use the neighbouring lectures too.
```

## 33.1 Solar radiation through fenestration

Fenestration refers to any glazed (transparent) apertures in a building, such as glass doors, windows, skylights etc. Fenestration is required in a building as it provides:

a) Daylight, heat and outside air

b) Visual communication to the outside world

c) Aesthetics, and

d) Escape route in case of fires in low-rise buildings Because of their transparency, fenestrations transmit solar radiation into the building. Heat transfer through transparent surfaces is distinctly different from heat transfer through opaque surfaces. When solar radiation is incident on an opaque building wall, a part of it is absorbed while the remaining part is reflected back. As will be shown later, only a fraction of the radiation absorbed by the opaque surface is transferred to the interiors of the building. However, in case of transparent surfaces, a major portion of the solar radiation is transmitted directly to the interiors of the building, while the remaining small fraction is absorbed and/or reflected back. Thus the fenestration or glazed surfaces contribute a major part of cooling load of a building. The energy transfer due to fenestration depends on the characteristics of the surface and its orientation, weather and solar radiation conditions. A careful design of fenestration can reduce the building energy consumption considerably.

## 33.2 Estimation of solar radiation through fenestration

Figure 33.1 shows an unshaded window made of clear plastic glass. As shown in the figure, the properties of this glass for solar radiation are: transmittivity (τ) = 0.80, reflectivity (ρ) = 0.08 and absorptivity (α) = 0.12. Thus out of 100% of solar radiation incident on the glass, 80% is directly transmitted to the indoors, 12% is absorbed by the glass (which increases the temperature of the glass) and the remaining 8% is reflected back. Of the 12% absorbed by the glass which leads to increase in its temperature, about 4% is transferred to the indoors by convection heat transfer and the remaining 8% is lost to the outdoors by convection and radiation. Thus out of 100% radiation, 84% is transmitted to the interiors of the building. Of course, these figures are for a clear plate glass only. For other types of glass, the values will be different.

Assuming the transmittivity and absorptivity of the surface same for direct, diffuse and reflected components of solar radiation, the amount of solar radiation passing through a transparent surface can be written as:

<figure class="fig eq" id="eq-33-03-01"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-03-01.png" alt="Equation: Qsg =A(τ.It +N.α.It) (33.1)" loading="lazy"></figure>

where:

A = Area of the surface exposed to radiation I<sub>t</sub> = Total radiation incident on the surface τ = Transmittivity of glass for direct, diffuse and reflected radiations α = Absorptivity of glass for direct, diffuse and reflected radiations N = Fraction of absorbed radiation transferred to the indoors by conduction

<figure class="fig" id="fig-33-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-33/fig-33-01.png" alt="Fig.33.1: Radiation properties of clear plate glass" loading="lazy">
<figcaption>Fig.33.1: Radiation properties of clear plate glass</figcaption>
</figure>

In the above equation, the total incident radiation consists of direct, diffuse and reflected radiation, and it is assumed that the values of transmittivity and absorptivity are same for all the three types of radiation. Under steady state conditions it can be shown that the fraction of absorbed radiation transferred to the indoors, i.e., N is equal to:

<figure class="fig eq" id="eq-33-04-01"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-04-01.png" alt="Equation: U N= (33.2) ho" loading="lazy"></figure>

where U is the overall heat transfer coefficient, which takes into account the external heat transfer coefficient, the conduction resistance offered by the glass and the internal heat transfer coefficient, and h<sub>o</sub> is the external heat transfer coefficient. From the above two equations, we can write:

<figure class="fig eq" id="eq-33-04-02"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-04-02.png" alt="Equation: ⎡ ⎛ αU⎞⎤ Qsg =A⎢⎢⎣It⎜⎜⎝τ+ ho ⎟⎟⎠⎥⎥⎦ (33.3)" loading="lazy"></figure>

The term in square brackets for a single sheet, clear window glass (reference) is called as Solar Heat Gain Factor (SHGF), i.e.,

<figure class="fig eq" id="eq-33-05-01"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-05-01.png" alt="Equation: ⎡ ⎛ αU⎞⎤ SHGF=⎢⎢⎣It⎜⎜⎝τ+ ho ⎟⎟⎠⎥⎥⎦ss (33.4)" loading="lazy"></figure>

<aside class="side-note"><b>ASHRAE Handbook companion:</b> Solar gain through glass and shading is in Fundamentals Ch 15, <a href="#/hvac/ashrae-companion/ch-15">Fenestration</a>: our own notes in the Handbook's order, with your Handbook PDF's pages for it beside them.</aside>

Thus SHGF is the heat flux due to solar radiation through the reference glass (SS). The maximum SHGF values for different latitudes, months and orientations have been obtained and are available in the form of Tables in ASHRAE handbooks. For example, Table 33.1 taken from ASHRAE Fundamentals shows the maximum SHGF values in W/m<sup>2</sup> for 32° N latitude for different months and orientations (direction a glass is facing).

| Month | Orientation of the surface |   |   |   |   |   |
|---|---|---|---|---|---|---|
|   | N/shade | NE/NW | E/W | SE/SW | S | Horizontal |
| December | 69 | 69 | 510 | 775 | 795 | 500 |
| Jan, Nov | 75 | 90 | 550 | 785 | 775 | 555 |
| Feb, Oct | 85 | 205 | 645 | 780 | 700 | 685 |
| Mar, Sept | 100 | 330 | 695 | 700 | 545 | 780 |
| April, Aug | 115 | 450 | 700 | 580 | 355 | 845 |
| May, July | 120 | 530 | 685 | 480 | 230 | 865 |
| June | 140 | 555 | 675 | 440 | 190 | 870 |

*Table 33.1: Maximum SHGF factor for sunlit glass located at 32°N (W/m<sup>2</sup>)*

*Our own notes on this topic: [Fundamentals Ch 15, Fenestration](#/hvac/ashrae-companion/ch-15).*

The first column in the table gives the maximum SHGF values of a north facing glass or a glass shaded from solar radiation and oriented in any direction. Again it can be observed that, a glass facing south is desirable from cooling and heating loads points of view as it allows maximum heat transfer in winter (reduces required heating capacity) and minimum heat transfer in summer (reduces required cooling capacity). Similar tables are available for other latitudes also in ASHRAE Handbooks.

For fenestrations other than the reference SS glass, a Shading Coefficient (SC) is defined such that the heat transfer due to solar radiation is given by:

<figure class="fig eq" id="eq-33-05-02"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-05-02.png" alt="Equation: Qsg =A.(SHGFmax).(SC) (33.5)" loading="lazy"></figure>

The shading coefficient depends upon the type of the glass and the type of internal shading devices. Typical values of SC for different types of glass with different types of internal shading devices have been measured and are tabulated in ASHRAE Handbooks. Table 33.2 taken from ASHRAE Fundamentals shows typical values of shading coefficients.

|   | Shading Coefficient, SC |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Type of glass | Thickness mm | No internal shading | Venetian blinds |   | Roller shades |   |
|   |   |   | Medium | Light | Dark | Light |
| Single glass Regular | 3 | 1.00 | 0.64 | 0.55 | 0.59 | 0.25 |
| Single glass Plate | 6-12 | 0.95 | 0.64 | 0.55 | 0.59 | 0.25 |
| Single glass Heat absorbing | 6 | 0.70 | 0.57 | 0.53 | 0.40 | 0.30 |
| Double glass Regular | 3 | 0.90 | 0.57 | 0.51 | 0.60 | 0.25 |
| Double glass Plate | 6 | 0.83 | 0.57 | 0.51 | 0.60 | 0.25 |
| Double glass Reflective | 6 | 0.2-0.4 | 0.2-0.33 | - | - | - |

*Table 33.2: Shading coefficients for different types of glass and internal shading*

*Our own notes on this topic: [Fundamentals Ch 15, Fenestration](#/hvac/ashrae-companion/ch-15).*

It can be inferred from the above table that the heat transferred through the glass due to solar radiation can be reduced considerably using suitable internal shadings, however, this will also reduce the amount of sunlight entering into the interior space. Values of SC for different types of curtains have also been evaluated and are available in ASHRAE handbooks. Thus from the type of the sunlit glass, its location and orientation and the type of internal shading one can calculate the maximum heat transfer rate due to solar radiation.

## 33.3 Effect of external shading

The solar radiation incident on a glazed window can be reduced considerably by using external shadings. The external shading reduces the area of the window exposed to solar radiation, and thereby reduces the heat transmission into the building. A very common method of providing external shading is to use overhangs. The principle of overhangs for solar heat gain control is known for thousands of years. Fixed overhangs are among the simplest, yet an effective method to control the solar heat gain into a building. By proper design of the overhangs it is possible to block the solar radiation during summer and allow it into the building during winter.

Figure 33.2 shows an inset window of height H, width W and depth of the inset d. Without overhang, the area exposed to solar radiation is H X W, however, with overhang the area exposed is only x X y. The hatched portion in the figure shows the area that is under shade, and hence is not experiencing any direct solar radiation. Thus the solar radiation transmitted into the building with overhang is given by:

<figure class="fig eq" id="eq-33-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-07-01.png" alt="Equation: Qsg =Aunshaded.(SHGFmax).(SC)=(x.y).(SHGFmax).SC (33.6)" loading="lazy"></figure>

Using solar geometry the area of the window that is not shaded at any location at a particular instant can be calculated. It can be shown that x and y are given by:

<figure class="fig eq" id="eq-33-07-02"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-07-02.png" alt="Equation: x=W −d(tan α) (33.7) ⎛ tan β ⎞ y=H− d⎜⎜⎝cos α⎟⎟⎠ (33.8)" loading="lazy"></figure>

where β is the altitude angle and α is the wall solar azimuth angle.

<figure class="fig" id="fig-33-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-33/fig-33-02.png" alt="Fig.33.2: Shadow cast by an inset window" loading="lazy">
<figcaption>Fig.33.2: Shadow cast by an inset window</figcaption>
</figure>

It should be noted that the overhang provides shade against direct solar radiation only and cannot prevent diffuse and reflected radiation. Thus for the shaded portion, the SHGF<sub>max</sub> values corresponding to the north facing window in Table 33.1 should be selected.

Using a separation between the top of the window and the overhang, it is possible to completely shade the window in summer and completely unshade it in winter. Complete shading of the window can be provided by selecting infinite combinations of overhang width (W<sub>o</sub>) and separation dimensions (S), as shown in Fig.33.3. It should however be noticed that for complete shading as the separation distance S increases, the width of the overhang W<sub>o</sub> should also increase and vice versa. ASHRAE defines a Shade Line Factor (SLF) which is the ratio of the distance a shadow falls below the edge of an overhang to the width of the overhang. Thus from the knowledge of the SLF and the dimensions of the window with overhang, one can calculate the unshaded area. The average SLF values for 5 hours of maximum on August 21<sup>st</sup> for different latitudes and orientations of the window are presented in tabular form by ASHRAE.

<figure class="fig" id="fig-33-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-33/fig-33-03.png" alt="Fig.33.3: Variation of overhang width with separation for complete shading" loading="lazy">
<figcaption>Fig.33.3: Variation of overhang width with separation for complete shading</figcaption>
</figure>

Though overhangs, if properly designed can lead to significant reduction in solar heat gain during summer, they do have certain limitations. These are:

a) An external overhang provides protection against direct solar radiation only. It cannot reduce diffuse and reflection radiations. In fact, sometimes, the external overhang may actually reflect the ground radiation onto the window.

b) The reflectivity of the glazed surfaces increases and transmittivity reduces with angle of incidence. Thus in summer when the angle of incidence on a vertical surface is large, most of the solar radiation incident on the glazed surface is reflected back and only about 40% of the incident radiation is transmitted into the building. In such cases, the provision of overhang can take care at the most only 40% of the incident radiation.

c) For practical purposes, overhangs are truly effective for windows facing 30–45° of south. During mornings and evenings when the sun is striking the east and west walls and is so low in the sky that overhangs can provide only minimum protection.

In spite of the above limitations, a fixed overhang is frequently used as in addition to reducing the direct solar radiation, it also provides protection against rain. The dimensions of the overhang have to be selected depending upon whether passive solar heating in winter is more important or shading in summer. It is also possible to use adjustable overhangs in place of fixed overhangs. However, though the adjustable overhangs are more flexible, and hence can provide greater benefit both in summer and winter, these are not so frequently used due to the operational difficulties and design complexities.

## 33.4 Ventilation for Indoor Air Quality (IAQ)

The quality of air inside the conditioned space should be such that it provides a healthy and comfortable indoor environment. Air inside the conditioned space is polluted by both internal as well as external sources. The pollutants consist of odours, various gases, volatile organic compounds (VOCs) and particulate matter. The internal sources of pollution include the occupants (who consume oxygen and release carbon dioxide and also emit odors), furniture, appliances etc, while the external sources are due to impure outdoor air. Indoor Air Quality (IAQ) can be controlled by the removal of the contaminants in the air or by diluting the air. The purpose of ventilation is to dilute the air inside the conditioned space. Ventilation may be defined as the “supply of fresh air to the conditioned space either by natural or by mechanical means for the purpose of maintaining acceptable indoor air quality”. Generally ventilation air consists of fresh outdoor air plus any re-circulated air that has been treated. If the outdoor air itself is not pure, then it also has to be treated before supplying it to the conditioned space.

Though the minimum amount of air required for breathing purposes is small (about 0.2 litres per second per person), the actual ventilation air required is much larger as in addition to supplying oxygen to the occupants, the ventilation air must:

a) Dilute the odours inside the occupied space to a socially acceptable level

b) Maintain carbon dioxide concentration at a satisfactory level

c) Pressurizing the escape routes in the event of fire

### 33.4.1 Estimation of minimum outdoor air required for ventilation

<aside class="side-note"><b>ASHRAE Handbook companion:</b> Ventilation and infiltration is in Fundamentals Ch 16, <a href="#/hvac/ashrae-companion/ch-16">Ventilation and Infiltration</a>: our own notes in the Handbook's order, with your Handbook PDF's pages for it beside them.</aside>

Ventilation is one of the major contributors to total cooling and heating load on the system. From energy conservation point of view, it is important select the ventilation requirements suitably. The amount of air required for ventilation purposes depends on several factors such as: application, activity level, extent of cigarette smoking, presence of combustion sources etc. After several studies stretched over several years, standards for minimum ventilation requirements have been formulated. For example, ASHRAE standard 62-1989 provides a guideline for minimum ventilation requirements. Table 33.3 provides typical outdoor (OD) air requirement for the purpose of ventilation:

| Function | Occupancy per 100 m<sup>2</sup> floor area | OD air requirement per person (L/s) |   |
|---|---|---|---|
|   |   | Smoking | Non-smoking |
| Offices | 7 | 10 | 2.5 |
| Operation theatres | 20 | - | 15 |
| Lobbies | 30 | 7.5 | 2.5 |
| Class rooms | 50 | - | 8.0 |
| Meeting places | 60 | 17.5 | 3.5 |

*Table 33.3: Typical outdoor air requirements for ventilation*

*Our own notes on this topic: [Fundamentals Ch 16, Ventilation and Infiltration](#/hvac/ashrae-companion/ch-16).*

It can be observed from the above table that the ventilation requirement increases with the occupancy. It can also be seen that the required amount of OD air increases significantly if smoking is permitted in the conditioned space.

## 33.5 Infiltration

Infiltration may be defined as the uncontrolled entry of untreated, outdoor air directly into the conditioned space. Infiltration of outdoor air into the indoors takes place due to wind and stack effects. The wind effect refers to the entry of outdoor air due to the pressure difference developed across the building due to winds blowing outside the building. The stack effect refers to the entry of outdoor air due to buoyancy effects caused by temperature difference between the indoor and outdoors. Though infiltration brings in outdoor air into the building similar to ventilation, in many commercial buildings efforts are made to minimize it, as it is uncontrolled and uncertain. Some of the means employed to control infiltration include use of vestibules or revolving doors, use of air curtains, building pressurization and sealing of windows and doors. It is very difficult to estimate the exact amount of infiltration as it depends on several factors such as the type and age of the building, indoor and outdoor conditions (wind velocity and direction, outdoor temperature and humidity etc.). However, several methods have been proposed to estimate the amount of infiltration air. Sometimes, based on type of construction, buildings are classified into loose, average or tight, and infiltration is specified in terms of number of air changes per hour (ACH). One ACH is equal to the airflow rate equal to the internal volume of the occupied space per hour. The ACH values are related to the outside wind velocity and the temperature difference between the indoor and outdoors. Infiltration rates are also obtained for different types of doors and windows and are available in the form of tables in air conditioning handbooks.

## 33.6 Heating and cooling loads due to ventilation and infiltration

Due to ventilation and infiltration, buildings gain energy in summer and loose energy in winter. The energy gained or lost consists of both sensible and latent parts, as in general the temperature and moisture content of indoor and outdoors are different both in winter and winter.

The sensible heat transfer rate due to ventilation and infiltration, Q<sub>s,vi</sub> is given by:

<figure class="fig eq" id="eq-33-11-01"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-11-01.png" alt="Equation: Qs,vi =m. o cp,m(To − Ti)=V. o ρocp,m(To − Ti) (33.9)" loading="lazy"></figure>

The latent heat transfer rate due to ventilation and infiltration, Q<sub>l,vi</sub> is given by:

<figure class="fig eq" id="eq-33-11-02"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-11-02.png" alt="Equation: Ql,vi =m. o hfg(Wo − Wi)=V. o ρohfg(Wo − Wi) (33.10)" loading="lazy"></figure>

In the above equations:

m<sup>.</sup> <sub>o</sub>and V<sup>.</sup> <sub>o</sub>are the mass flow rate and volumetric flow rates of outdoor air due to ventilation and infiltration, c<sub>p,m</sub> is the average specific heat of moist air, h<sub>fg</sub> is the latent heat of vaporization of water, T<sub>o</sub> and T<sub>i</sub> are the outdoor and indoor dry bulb temperatures and W<sub>o</sub> and W<sub>i</sub> are the outdoor and indoor humidity ratios. Thus from known indoor and outdoor conditions and computed or selected values of ventilation and infiltration rates, one can calculate the cooling and heating loads on the building. The sensible and latent heat transfer rates as given by the equations above will be positive during summer (heat gains) and negative during winter (heat losses).

Though the expressions for heat transfer rates are same for both ventilation and infiltration, there is a difference as far as the location of these loads are considered. While heat loss or gain due to infiltration adds directly to the building cooling or heating load, heat loss or gain due to ventilation adds to the equipment load. These aspects will be discussed in a later Chapter.

## Questions and answers

1. Which of the following statements are TRUE?

a) Fenestration is important in buildings as it provides visual communication to the outside world

b) Heat transfer through fenestration generally forms a small part of the total building load

c) Heat transfer due to fenestration depends only on the properties of the transparent material

d) Fenestration is undesirable and hence should be minimized

**Ans.** : a)

2. Which of the following statements are TRUE?

a) External shading of windows is taken care of by using a shading coefficient

b) Internal shading of windows is taken care of by using a shading coefficient

c) The shading coefficient for the reference SS glass is 0.0

d) The shading coefficient for the reference SS glass is 1.0

**Ans.** : b) and d)

3. Which of the following statements are TRUE for northern hemisphere?

a) Providing fenestration on northern side of the building is beneficial from summer cooling and winter heating points of view

b) Providing fenestration on southern side of the building is beneficial from summer cooling and winter heating points of view

c) On an average, the heat transfer due to fenestration is maximum for east and west facing windows

d) On an average, the heat transfer rate due to fenestration is minimum for north facing windows

**Ans.** : b), c) and d)

4. Which of the following statements are TRUE?

a) Compared to external shadings, internal shadings are beneficial as they do not allow the radiation into the buildings

b) Compared to internal shadings, external shadings are beneficial as they block the radiation outside the window itself

c) The effectiveness of external shading at a particular varies from day to day and from time to time

d) External shadings are effective for east and west facing windows

**Ans.** : b) and c)

5. Which of the following statements are TRUE?

a) Ventilation is required for supply of oxygen for breathing only

b) Ventilation is uncontrolled, while infiltration is controlled

c) Ventilation requirement depends on occupancy and also on activity level

d) All of the above

**Ans.** : c)

6. Calculate the maximum heat transfer rate through a 1.5 m<sup>2</sup> area, unshaded, regular double glass facing south during the months of June and December without internal shading and with internal shading consisting of light venetian blinds. Location 32°N

**Ans.** : For the month of June the SHGF<sub>max</sub> from Table 33.1 is 190 W/m<sup>2</sup>. Using the values of shading coefficients from Table 33.2, the heat transfer rate is:

Without internal shading (SC = 0.9):

<figure class="fig eq" id="eq-33-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-13-01.png" alt="Equation: Qsg =A.(SHGFmax).(SC)=1.5X190X0.9=256.5 W (Ans.)" loading="lazy"></figure>

With internal shading (SC = 0.51):

<figure class="fig eq" id="eq-33-13-02"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-13-02.png" alt="Equation: Qsg =A.(SHGFmax).(SC)=1.5X190X0.51=145.35 W (Ans.)" loading="lazy"></figure>

These values for the month of December (SHGFmax = 795 W/m<sup>2</sup>) are:

Without internal shading: Q<sub>sg</sub> = 1073.25 W (Ans.)

With internal shading: Q<sub>sg</sub> = 608.175 W (Ans.)

7. Calculate energy transmitted into a building at 3 P.M on July 21<sup>st</sup> due to solar radiation through a south facing window made of regular single glass. The dimensions of the window are height 2 m, width 1.5 m and the depth of inset 0.3 m. Find the energy transmitted if there is no overhang.

**Ans.** : From the above data the altitude angle β and wall solar azimuth angle α are found to be:

<figure class="fig eq" id="eq-33-13-03"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-13-03.png" alt="Equation: β = 48.23o, α = 39.87o" loading="lazy"></figure>

Therefore area of the unshaded portion = x X y, where x and y are given by:

<figure class="fig eq" id="eq-33-13-04"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-13-04.png" alt="Equation: x=W − d(tan α) =1.5−0.3(tan39.87)=1.249m" loading="lazy"></figure>

<figure class="fig eq" id="eq-33-14-01"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-14-01.png" alt="Equation: ⎛ tan β ⎞ ⎛ tan48.23 ⎞ y=H− d⎜⎜⎝cos α⎟⎟⎠ =2.0−0.3⎜⎜⎝cos39.87⎟⎟⎠=1.562m" loading="lazy"></figure>

∴The heat transmission rate into the building through the unshaded portion Q<sub>us</sub> is given by:

<figure class="fig eq" id="eq-33-14-02"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-14-02.png" alt="Equation: Qus = (x.y).(SHGFmax).SC=(1.249X1.562)X230X1.0=448.7W" loading="lazy"></figure>

The heat transmission rate into the building through the unshaded portion Q<sub>ss</sub> is given by:

Qss = (W.H− x.y).(SHGFmax,N ).SC=(1.049)X120X1.0=125.9W

Hence the total amount of radiation transmitted into the building, Q<sub>sg</sub> is given by:

<figure class="fig eq" id="eq-33-14-03"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-14-03.png" alt="Equation: Qsg = Qus + Qss = 574.6 W (Ans.)" loading="lazy"></figure>

Without overhang the heat transmission rate is:

<figure class="fig eq" id="eq-33-14-04"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-14-04.png" alt="Equation: Qsg = (W X H)SHGFmax = 690 W (Ans.)" loading="lazy"></figure>

Thus there is a reduction of 115.4 W (16.7%) due to external shading. Of course, these values will be different for different periods.

8. A large air conditioned building with a total internal volume of 1,00,000 m<sup>3</sup> is maintained at 25 °C (DBT) and 50% RH, while the outside conditions are 35 °C and 45% RH. It has a design occupancy of 10,000 people, all non-smoking. The infiltration rate through the building is equal to 1.0 ACH. Estimate the heat transfer rate due to ventilation and infiltration. Assume the barometric pressure to be 1 atm.

**Ans.** : From psychrometric chart:

For inside conditions: 24 °C (DBT) and 50% RH:

<figure class="fig eq" id="eq-33-14-05"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-14-05.png" alt="Equation: Wi = 0.0093 kgw/kgda, hi = 47.656 kJ/kgda" loading="lazy"></figure>

For outside conditions: 35 °C (DBT) and 45% RH:

W<sub>o</sub> = 0.01594 kgw/kgda, h<sub>o</sub> = 75.875 kJ/kgda and v<sub>a</sub> = 0.89519 m<sup>3</sup>/kg

Heat transfer due to ventilation:

From Table 33.3, assume a ventilation requirement of 3.5 l/s/person. Hence the total OD air required is:

<figure class="fig eq" id="eq-33-15-01"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-15-01.png" alt="Equation: Vo,v = 3.5 x 10,000 = 35000 l/s = 35 m3/s" loading="lazy"></figure>

Hence the mass flow rate of ventilated air is:

<figure class="fig eq" id="eq-33-15-02"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-15-02.png" alt="Equation: mo,v = 35 /0.89519 = 39.1 kg/s" loading="lazy"></figure>

Sensible heat transfer rate due to ventilation is given by:

<figure class="fig eq" id="eq-33-15-03"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-15-03.png" alt="Equation: Qs,v = mo,vcpm(to – ti) = 39.1 x 1.0216 x (35 – 25) = 399.5 kW" loading="lazy"></figure>

Latent heat transfer rate due to ventilation is given by:

Q<sub>l,v</sub> = m<sub>o,v</sub>h<sub>fg</sub>(W<sub>o</sub> – W<sub>i</sub>) = 39.1 x 2501 x (0.01594 – 0.0093) = 649.3 kW

Hence total heat transfer rate due to ventilation is:

<figure class="fig eq" id="eq-33-15-04"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-15-04.png" alt="Equation: Qt,v = Qs,v + Ql,v = 1048.8 kW (Ans.)" loading="lazy"></figure>

Heat transfer rate due to infiltration:

Infiltration rate, V<sub>inf</sub> = 1 ACH = 1,00,000/3600 = 27.78 m<sup>3</sup>/s

Hence mass flow rate of infiltrated air is:

<figure class="fig eq" id="eq-33-15-05"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-15-05.png" alt="Equation: minf = Vinf/va = 27.78/0.89519 = 31 kg/s" loading="lazy"></figure>

Hence using expressions similar to ventilation, the sensible, latent and total heat transfer rates due to infiltration are found to be:

<figure class="fig eq" id="eq-33-15-06"><img src="content/class-hvac/general/rac-iitkgp/ch-33/eq-33-15-06.png" alt="Equation: Qs,inf = 316.7 kW (Ans.) Ql,inf = 514.8 kW (Ans.) Qt,inf = 831.5 kW (Ans.)" loading="lazy"></figure>

It can be seen from the above example that the total load on the air conditioning system is very high ( = 1880.3 kW = 534.6 TR).

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 33. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://nptel.ac.in/courses/112105129?tab=lessons).*
