# Lesson 32 · Cooling and Heating Load Calculations – Estimation of Solar Radiation

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 39 · Cooling and Heating Load Calculation: Solar Radiation
youtube: https://www.youtube.com/watch?v=Dj8ATzgrxyA
channel: nptelhrd
note: Lecture 39 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions. The video course teaches cooling and heating loads over Lectures 39–42 ([Lecture 39](https://www.youtube.com/watch?v=Dj8ATzgrxyA), [Lecture 40](https://www.youtube.com/watch?v=-qklYqy0mQA), [Lecture 41](https://www.youtube.com/watch?v=rdlAbd5_8aA), [Lecture 42](https://www.youtube.com/watch?v=2Z3Q32CG9xQ)), and its split of topics is not the same as these lessons, so use the neighbouring lectures too.
```

## 32.1 Introduction

The primary function of an air conditioning system is to maintain the conditioned space at required temperature, moisture content with due attention towards the air motion, air quality and noise. The required conditions are decided by the end use of the conditioned space, e.g. for providing thermal comfort to the occupants as in comfort air conditioning applications, for providing suitable conditions for a process or for manufacturing a product as in industrial air conditioning applications etc. The reason behind carrying out cooling and heating load calculations is to ensure that the cooling and heating equipment designed or selected serves the intended purpose of maintaining the required conditions in the conditioned space. Design and/or selection of cooling and heating systems involve decisions regarding the required capacity of the equipment selected, type of the equipment etc. By carrying out cooling and heating load calculations one can estimate the capacity that will be required for various air conditioning equipment. For carrying out load calculations it is essential to have knowledge of various energy transfers that take place across the conditioned space, which will influence the required capacity of the air conditioning equipment. Cooling and heating load calculations involve a systematic step-wise procedure by following which one can estimate the various individual energy flows and finally the total energy flow across an air conditioned building.

## 32.2 Solar radiation

In the study of air conditioning systems it is important to understand the various aspects of solar radiation because:

1. A major part of building heat gain is due to solar radiation, hence an estimate of the amount of solar radiation the building is subjected to is essential for estimating the cooling and heating loads on the buildings.

2. By proper design and orientation of the building, selection of suitable materials and landscaping it is possible to harness solar energy beneficially. This can reduce the overall cost (initial and operating) of the air conditioning system considerably by reducing the required capacity of the cooling and heating equipment.

3. It is possible, at least in certain instances to build heating and cooling systems that require only solar energy as the input. Since solar energy is available and is renewable, use of solar energy for applications such as cooling and heating is highly desirable.

For calculation purposes, the sun may be treated as a radiant energy source with surface temperature that is approximately equal to that of a blackbody at 6000 K. The sprectum of wavelength of solar radiation stretches from 0.29 μm to about 4.75 μm, with the peak occurring at about 0.45 μm (the green portion of visible spectrum). Table 32.1 shows spectral distribution of solar radiation with percentage distribution of total energy in various bandwidths.

| Type of radiation | Wavelength band (μm) | % of total radiation |
|---|---|---|
| Invisible ultra-violet (UV) | 0.29 to 0.40 | 7 |
| Visible radiation | 0.40 to 0.70 | 39 |
| Near Infrared (IR) | 0.70 to 3.50 | 52 |
| Far infrared (FIR) | 4.00 to 4.75 | 2 |

*Table 32.1. Spectral distribution of solar radiation*

### 32.2.1 Solar constant

This is the flux of solar radiation on a surface normal to the sun’s rays beyond the earth’s atmosphere at the mean earth-sun distance. The currently accepted value of solar constant is 1370 W/m<sup>2</sup>. Since the earth’s orbit is slightly elliptical, the extra-terrestrial radiant flux varies from a maximum of 1418 W/m<sup>2</sup> on January 3<sup>rd</sup> to a minimum of 1325 W/m<sup>2</sup> on July 4<sup>th</sup>.

### 32.2.2 Depletion of solar radiation due to earth’s atmosphere

In passing through the earth’s atmosphere, which consists of dust particles, various gas molecules and water vapour, the solar radiation gets depleted due to reflection, scattering and absorption. The extent of this depletion at any given time depends on the atmospheric composition and length of travel of sun’s rays through the atmosphere. The length of travel is expressed in terms of ‘air mass, m’ which is defined as the ratio of mass of atmosphere in the actual sun-earth path to that which would exist if the sun were directly overhead at sea level. As shown in Fig. 32.1, the air mass is given by:

<figure class="fig eq" id="eq-32-04-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-04-01.png" alt="Equation: length OP sin 90o 1 air mass, m = = = (32.1) length O'P sin β sin β" loading="lazy"></figure>

where β is called as altitude angle, which depends on the location, time of the day and day of the year. Thus smaller the altitude angle, larger will be the depletion of radiation.

### 32.2.3 Total solar irradiation

In order to calculate the building heat gain due to solar radiation, one has to know the amount of solar radiation incident on various surfaces of the building. The rate at which solar radiation is striking a surface per unit area of the surface is called as the total solar irradiation on the surface. This is given by:

<figure class="fig eq" id="eq-32-04-02"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-04-02.png" alt="Equation: Iiθ =IDN cosθ+Idθ +Irθ (32.2)" loading="lazy"></figure>

where I<sub>iθ</sub> = Total solar irradiation of a surface, W/m<sup>2</sup>

<figure class="fig eq" id="eq-32-05-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-05-01.png" alt="Equation: IDN = Direct radiation from sun, W/m2 Idθ = Diffuse radiation from sky, W/m2" loading="lazy"></figure>

I<sub>rθ</sub> = Short wave radiation reflected from other surfaces, W/m<sup>2</sup>

<figure class="fig eq" id="eq-32-05-02"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-05-02.png" alt="Equation: θ = Angle of incidence, degrees (Figure 32.2)" loading="lazy"></figure>

The first term on the RHS, i.e., I<sub>DN</sub> cos θ, is the contribution of direct normal radiation to total irradiation. On a clear, cloudless day, it constitutes about 85 percent of the total solar radiation incident on a surface. However, on cloudy days the percentage of diffuse and reflected radiation components is higher. The objective of solar radiation calculations is to estimate the direct, diffuse and reflected radiations incident on a given surface. These radiations and the angle of incidence are affected by solar geometry.

<figure class="fig" id="fig-32-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-32/fig-32-01.png" alt="Fig.32.1: Depletion of solar radiation due to earth’s atmosphere" loading="lazy">
<figcaption>Fig.32.1: Depletion of solar radiation due to earth’s atmosphere</figcaption>
</figure>

<figure class="fig" id="fig-32-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-32/fig-32-02.png" alt="Fig.32.2: Definition of angle of incidence" loading="lazy">
<figcaption>Fig.32.2: Definition of angle of incidence</figcaption>
</figure>

### 32.2.4 Solar geometry

The angle of incidence θ depends upon:

i. Location on earth

ii. Time of the day, and

iii. Day of the year

The above three parameters are defined in terms of latitude, hour angle and declination, respectively.

The planet earth makes one rotation about its axis every 24 hours and one revolution about the sun in a period of about 365 days. The earth’s equatorial plane is tilted at an angle of about 23.5° with respect to its orbital plane. The earth’s rotation is responsible for day and night, while its tilt is responsible for change of seasons. Figure 32.3 shows the position of the earth at the start of each season as it revolves in its orbit around the sun. As shown in Fig.32.4, during summer solstice (June 21<sup>st</sup>) the sun’s rays strike the northern hemisphere more directly than they do the southern hemisphere. As a result, the northern hemisphere experiences summer while the southern hemisphere experiences winter during this time. The reverse happens during winter solstice (December 21<sup>st</sup>).

<figure class="fig" id="fig-32-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-32/fig-32-03.png" alt="Fig.32.3: Position of earth with respect to sun for different seasons" loading="lazy">
<figcaption>Fig.32.3: Position of earth with respect to sun for different seasons</figcaption>
</figure>

<figure class="fig" id="fig-32-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-32/fig-32-04.png" alt="Fig.32.4: Direction of sun’s rays during summer and winter solstice" loading="lazy">
<figcaption>Fig.32.4: Direction of sun’s rays during summer and winter solstice</figcaption>
</figure>

Figure 32.5 shows the position of a point P on the northern hemisphere of the earth, whose center is at point O. Since the distance between earth and sun is very large, for all practical purposes it can be considered that the sun’s rays are parallel to each other when they reach the earth.

<figure class="fig" id="fig-32-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-32/fig-32-05.png" alt="Fig.32.5: Definition of latitude (l), declination (d) and hour angles (h)" loading="lazy">
<figcaption>Fig.32.5: Definition of latitude (l), declination (d) and hour angles (h)</figcaption>
</figure>

With reference to Fig.32.5, the various solar angles are defined as follows:

Latitude, l: It is the angle between the lines joining O and P and the projection of OP on the equatorial plane, i.e.,

<figure class="fig eq" id="eq-32-08-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-08-01.png" alt="Equation: latitude,l=angle∠POA" loading="lazy"></figure>

Thus the latitude along with the longitude indicates the position of any point on earth and it varies from 0° at equator to 90° at the poles.

Hour angle, h: It is the angle between the projection of OP on the equatorial plane i.e., the line OA and the projection of the line joining the center of the earth to the center of the sun, i.e., the line OB. Therefore,

<figure class="fig eq" id="eq-32-08-02"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-08-02.png" alt="Equation: hour angle,h=angle∠AOB" loading="lazy"></figure>

The hour angle is a measure of the time of the day with respect to solar noon. Solar noon occurs when the sun is at the highest point in the sky, and hour angles are symmetrical with respect to solar noon. This implies that the hour angles of sunrise and sunset on any given day are identical. The hour angle is 0° at solar noon and varies from 0° to 360° in one rotation. Since it takes 24 clock hours for one rotation, each clock hour of time is equal to 15° of hour angle. For example, at 10 A.M. (solar time) the hour angle is 330°, while at 4 P.M. it is 60°.

Solar time: Solar radiation calculations such as the hour angle are based on local solar time (LST). Since the earth’s orbital velocity varies throughout the year, the local solar time as measured by a sundial varies slightly from the mean time kept by a clock running at uniform rate. A civil day is exactly equal to 24 hours, whereas a solar day is approximately equal to 24 hours. This variation is called as Equation of Time (EOT) and is available as average values for different months of the year. The EOT may be considered as constant for a given day. An approximate equation for calculating EOT given by Spencer (1971) is:

EOT =0.2292(0.075 + 1.868cosN− 32.077sinN− 4.615cos2N− 40.89sin2N)

<figure class="fig eq" id="eq-32-08-03"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-08-03.png" alt="Equation: (32.3) ⎛360⎞" loading="lazy"></figure>

where N =(n−1)⎜ ⎟ ; n is the day of the year(counted from January 1<sup>st</sup>) ⎝365⎠

At any location, the local solar time is given by:

<figure class="fig eq" id="eq-32-08-04"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-08-04.png" alt="Equation: LST =LStT + EOT + 4(LON −LSM) (32.4)" loading="lazy"></figure>

in the above equation LStT is the local standard time, LSM is the local standard time meridien and LON is the local longitude. In the above equation ‘+’ sign is used if LON is to the east of LSM and ‘-‘ sign should be used if LON is to the west of LSM.

Declination, d: The declination is the angle between the line joining the center of the earth and sun and its projection on the equatorial plane, the angle between line OO’ and line OB;

<figure class="fig eq" id="eq-32-09-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-09-01.png" alt="Equation: declination,d=angle∠O'OB" loading="lazy"></figure>

For northern hemisphere, the declination varies from about +23.5° on June 21<sup>st</sup> (summer solstice) to -23.5° on December 21<sup>st</sup> (December 21<sup>st</sup>). At equinoxes, i.e., on March 21<sup>st</sup> and September 21<sup>st</sup> the declination is 0° for northern hemisphere. The declination varies approximately in a sinusoidal form, and on any particular day the declination can be calculated approximately using the following equation:

<figure class="fig eq" id="eq-32-09-02"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-09-02.png" alt="Equation: 360(284+N) declination,d=23.47sin (32.5) 365" loading="lazy"></figure>

where N is the day of the year numbered from January 1<sup>st</sup>. Thus on March 6<sup>th</sup>, N is 65 (65<sup>th</sup> day of the year) and from the above equation, declination on March 6<sup>th</sup> is equal to –6.4°.

### 32.2.5 Derived solar angles

In addition to the three basic solar angles, i.e., the latitude, hour angle and declination, several other angles have been defined (in terms of the basic angles), which are required in the solar radiation calculations. Figure 32.6 shows a schematic of one apparent solar path and defines the altitude angle (β), zenith angle (ψ) and solar azimuth angle (γ). It can be shown by analytical geometry that these angles are given by:

Altitude angle, β: It is the angle between the sun’s rays and the projection of sun’s rays onto a horizontal plane as shown in Fig.32.6. The expression for altitude angle is given by:

<figure class="fig eq" id="eq-32-09-03"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-09-03.png" alt="Equation: Altitude angle,β= sin−1(cos l.cos h.cos d+sin l.sin d) (32.6)" loading="lazy"></figure>

Zenith angle, ψ: It is the angle between sun’s rays and the surface normal to the horizontal plane at the position of the observer. It can be seen from Fig.32.6 that:

<figure class="fig eq" id="eq-32-09-04"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-09-04.png" alt="Equation: π Zenith angle,ψ= −β (32.7) 2" loading="lazy"></figure>

<figure class="fig" id="fig-32-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-32/fig-32-06.png" alt="Fig.32.6: Definition of altitude angle, zenith angle and solar azimuth angle" loading="lazy">
<figcaption>Fig.32.6: Definition of altitude angle, zenith angle and solar azimuth angle</figcaption>
</figure>

The altitude angle β is maximum at solar noon. Since the hour angle,h is 0° at solar noon, the maximum altitude angle β<sub>max</sub> (solar noon) on any particular day for any particular location is given by substituting the value of h = 0° in the expression for β given above (Eqn.(32.6)), thus it can be easily shown that:

<figure class="fig eq" id="eq-32-10-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-10-01.png" alt="Equation: π βmax = − (l−d) (32.8) 2" loading="lazy"></figure>

where (l−d) is the absolute value of (l-d).

The equation for altitude angle can also be used for finding the time of sunrise, sunset and sunshine hours as the altitude angle is 0° at both sunrise and sunset (Fig.32.6). Thus from the equation for β, at sunrise and sunset β = 0, hence the hour angle at sunrise and sunset is given by:

<figure class="fig eq" id="eq-32-10-02"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-10-02.png" alt="Equation: ho =cos−1(−tan l.tan d) (32.9)" loading="lazy"></figure>

From the hour angle one can calculate the sunrise, sunset and total sunshine hours as the sunrise and sunset are symmetrical about the solar noon.

Solar azimuth angle, γ: As shown in Fig.32.6, the solar azimuth angle is the angle in the horizontal plane measured from north to the horizontal projection of the sun’s rays. It can be shown that the solar azimuth angle is given by:

<sub>−1</sub>⎛cos l.sin d−cos d.cos h.sin l⎞ <sub>−1</sub>⎛cos d.sin h⎞ γ=cos ⎜⎜⎝ cos β ⎟⎟⎠=sin ⎜⎜⎝ cos β ⎟⎟⎠

<figure class="fig eq" id="eq-32-11-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-11-01.png" alt="Equation: (32.10)" loading="lazy"></figure>

At solar noon when the hour angle is zero, the solar azimuth angle is equal to 180°, if the latitude, l is greater than declination, d, and it is equal to 0° if l < d. The solar azimuth angle at solar noon is not defined for l = d.

### 32.2.6 Incident angle of sun’s rays, θ

The incident angle of sun’s rays θ, is the angle between sun’s rays and the normal to the surface under consideration. The angle of incidence depends on the solar geometry and also the orientation of the surface.

For horizontal surfaces: For horizontal surfaces (Fig.32.7) the angle of incidence θ<sub>hor</sub> is equal to the zenith angle, ψ, i.e.,

<figure class="fig" id="fig-32-07">
<img src="content/class-hvac/general/rac-iitkgp/ch-32/fig-32-07.png" alt="Fig.32.7: Incident angle for a horizontal surface" loading="lazy">
<figcaption>Fig.32.7: Incident angle for a horizontal surface</figcaption>
</figure>

For vertical surfaces: Figure 32.8 shows an arbitrarily orientated vertical surface (shaded) that is exposed to solar radiation. The angle of incidence of solar radiation on the vertical surface depends upon the orientation of the wall, i.e, east facing, west facing etc. Additional angles have to be defined to find the angle of incidence on the vertical walls.

<figure class="fig" id="fig-32-08">
<img src="content/class-hvac/general/rac-iitkgp/ch-32/fig-32-08.png" alt="Fig.32.8: Calculation of incident solar angle for vertical surfaces" loading="lazy">
<figcaption>Fig.32.8: Calculation of incident solar angle for vertical surfaces</figcaption>
</figure>

Referring to Fig.32.8, the following additional angles are defined:

Wall solar azimuth angle, α: This is the angle between normal to the wall and the projection of sun’s rays on to a horizontal plane.

Surface azimuth angle, ξ: This is the angle between the normal to the wall and south. Thus when the wall is facing south, then the surface azimuth angle is zero and when it faces west, then the surface azimuth angle is 90° and so on. The angle is taken as +ve if the normal to the surface is to the west of south and –ve if it is to the east of south.

From Fig.32.8 it can be seen that the wall solar azimuth angle, is given by:

<figure class="fig eq" id="eq-32-12-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-12-01.png" alt="Equation: α=[π −(γ + ξ)].F (32.12)" loading="lazy"></figure>

The factor F is -1 for forenoon and +1 for afternoon.

Now it can be shown that the angle of incidence on the vertical surface, θ<sub>ver</sub> is given by:

<figure class="fig eq" id="eq-32-12-02"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-12-02.png" alt="Equation: θver = cos−1(cos β.cos α) (32.13)" loading="lazy"></figure>

For an arbitrarily oriented surfaces: For any surface that is tilted at an angle Σ from the horizontal as shown in Fig.32.9, the incident angle θ is given by:

<figure class="fig eq" id="eq-32-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-13-01.png" alt="Equation: θ= cos−1(sin β.cos Σ+cos β.cos α.sin Σ) (32.14)" loading="lazy"></figure>

This equation is a general equation and can be used for any arbitrarily oriented surface. For example, for a horizontal surface, Σ is 0°, hence θ<sub>hor</sub> is equal to (90-β), as shown earlier. Similarly, for a vertical surface, Σ is 90°, hence θ<sub>ver</sub> is equal to cos<sup>-1</sup>(cos β.cos α), as shown before.

<figure class="fig" id="fig-32-09">
<img src="content/class-hvac/general/rac-iitkgp/ch-32/fig-32-09.png" alt="Fig.32.9: An arbitrarily oriented surface with a tilt angle Σ" loading="lazy">
<figcaption>Fig.32.9: An arbitrarily oriented surface with a tilt angle Σ</figcaption>
</figure>

## 32.3 Calculation of direct, diffuse and reflected radiations

### 32.3.1 Direct radiation from sun (I<sub>DN</sub>)

<aside class="side-note"><b>ASHRAE Handbook companion:</b> The clear-sky solar model and design weather data is in Fundamentals Ch 14, <a href="#/hvac/ashrae-companion/ch-14">Climatic Design Information</a>: our own notes in the Handbook's order, with your Handbook PDF's pages for it beside them.</aside>

Several solar radiation models are available for calculation of direct radiation from sun. One of the commonly used models for air conditioning calculations is the one suggested by ASHRAE. According to this model, the direct radiation I<sub>DN</sub> is given by:

<figure class="fig eq" id="eq-32-13-02"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-13-02.png" alt="Equation: ⎛ B ⎞ IDN =A.exp⎜⎜⎝− sin β⎟⎟⎠ (W/m2) (32.15)" loading="lazy"></figure>

where A is the apparent solar irradiation which is taken as 1230 W/m<sup>2</sup> for the months of December and January and 1080 W/m<sup>2</sup> for mid-summer. Constant B is called as atmospheric extinction coefficient, which takes a value of 0.14 in winter and 0.21 in summer. The values of A and B for 21<sup>st</sup> day of each month have been computed are available either in the form of tables or empirical equations.

### 32.3.2 Diffuse radiation from sky, I<sub>d</sub>

According to the ASHRAE model, the diffuse radiation from a cloudless sky is given by:

<figure class="fig eq" id="eq-32-14-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-14-01.png" alt="Equation: Id =C.IDN.FWS (W/m2) (32.16)" loading="lazy"></figure>

The value of C is assumed to be constant for a cloudless sky for an average day of a month. Its average monthly values have been computed and are available in tabular form. The value of C can be taken as 0.135 for mid-summer and as 0.058 for winter. The factor F<sub>WS</sub> is called as view factor or configuration factor and is equal to the fraction of the diffuse radiation that is incident on the surface. For diffuse radiation, F<sub>WS</sub> is a function of the orientation of the surface only. It can be easily shown that this is equal to:

<figure class="fig eq" id="eq-32-14-02"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-14-02.png" alt="Equation: (1+cosΣ) FWS = (32.17) 2" loading="lazy"></figure>

where Σ is the tilt angle. Obviously for horizontal surfaces (Σ = 0°) the factor F<sub>WS</sub> is equal to 1, whereas it is equal to 0.5 for a vertical surface (Σ = 90°). The above model is strictly true for a cloudless sky only as it assumes that the diffuse radiation from the sky falls uniformly on the surface. The diffuse radiation will not be uniform when the sky is cloudy.

### 32.3.3 Reflected, short-wave (solar) radiation, I<sub>r</sub>

The amount of solar radiation reflected from the ground onto a surface is given by:

<figure class="fig eq" id="eq-32-14-03"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-14-03.png" alt="Equation: Ir =(IDN +Id)ρgFWG (32.18)" loading="lazy"></figure>

where ρ<sub>g</sub> is the reflectivity of the ground or a horizontal surface from where the solar radiation is reflected on to a given surface and F<sub>WG</sub> is view factor from ground to the surface. The value of reflectivity obviously depends on the surface property of the ground. The value of the angle factor F<sub>WG</sub> in terms of the tilt angle is given by:

<figure class="fig eq" id="eq-32-14-04"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-14-04.png" alt="Equation: (1−cosΣ) FWG= (32.19) 2" loading="lazy"></figure>

Thus for horizontal surfaces (Σ = 0°) the factor F<sub>WG</sub> is equal to 0, whereas it is equal to 0.5 for a vertical surface (Σ = 90°).

Though the ASHRAE clear sky model is widely used for solar radiation calculations in air conditioning, more accurate, but more involved models have also been proposed for various solar energy applications.

Example: Calculate the total solar radiation incident on a south facing, vertical surface at solar noon on June 21<sup>st</sup> and December 21<sup>st</sup> using the data given

<figure class="fig" id="fig-32-10">
<img src="content/class-hvac/general/rac-iitkgp/ch-32/fig-32-10.png" alt="Figure" loading="lazy">
</figure>

⎛ B ⎞ ⎛ 0.21 ⎞ I<sup>DN</sup> =A.exp⎜⎜⎝− sin β⎟⎟⎠ =1080.exp⎜⎜⎝− sin 89.3⎟⎟⎠ = 875.4 W/m<sup>2</sup>

I<sub>DN</sub> cosθ= 875.4Xcos89.53=7.18W/m<sup>2</sup>

Diffuse radiation, I<sub>d</sub>:

<figure class="fig eq" id="eq-32-15-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-15-01.png" alt="Equation: (1+ cosΣ)" loading="lazy"></figure>

View factor F<sub>WS</sub> = =0.5

Diffuse radiation I<sub>d</sub> =C.I<sub>DN</sub>.F<sub>WS</sub> =0.135X875.4X0.5=59.1 W /m<sup>2</sup>

<figure class="fig" id="fig-32-11">
<img src="content/class-hvac/general/rac-iitkgp/ch-32/fig-32-11.png" alt="Figure" loading="lazy">
</figure>

I<sub>r</sub> =(I<sub>DN</sub> + I<sub>d</sub>)ρ<sub>g</sub>F<sub>WG</sub> =(875.43 + 59.1)X0.6X0.5=280.36W /m<sup>2</sup>

∴total incident radiation I<sub>t</sub> =I<sub>DN</sub> cosθ+I<sub>d</sub> +I<sub>r</sub> =346.64 W/m<sup>2</sup>

Calculations similar to the can be carried out for December 21<sup>st</sup> (declination is – 23.5°) . Table 35.2 shows a comparison between the solar radiation on the south facing wall during summer (June 21<sup>st</sup>) and winter (December 21<sup>st</sup>):

| Parameter | June 21<sup>st</sup> o | December 21<sup>st</sup> o |
|---|---|---|
| Incident angle, θ | 89.53° 2 | 43.53° 2 |
| Direct radiation, I<sub>DN</sub> | 875.4 W/m<sup>2</sup> 2 | 1003.75 W/m<sup>2</sup> 2 |
| Direct radiation incident on the wall, I<sub>DN</sub>cos θ | 7.18 W/m<sup>2</sup> 2 | 727.7 W/m<sup>2</sup> 2 |
| Diffuse radiation, I<sub>d</sub> | 59.1 W/m<sup>2</sup> 2 | 29.1 W/m<sup>2</sup> 2 |
| Reflected radiation, I<sub>r</sub> | 280.36 W/m<sup>2</sup> 2 | 309.9 W/m<sup>2</sup> 2 |
| Total incident radiation, I<sub>t</sub> | 346.64 W/m<sup>2</sup> | 1066.7 W/m<sup>2</sup> |

The above table reveals an interesting fact. It is seen that in northern hemisphere, a wall facing south receives much less radiation in summer compared to winter. This is mainly due to the value of incident angle, which is much larger in summer compared to winter for a south facing wall. This reduces the contribution of the direct radiation significantly in summer compared to winter. In fact if the ground has lower reflectivity than the value used in the example (0.6), then the radiation incident on the vertical wall in summer will be almost negligible, while it will be still very high in winter. This implies that from air conditioning point of view, buildings in northern hemisphere should have windows on the south facing wall so that the cooling load in summer and heating load in winter reduces considerably.

## 32.4 Effect of clouds

It is mentioned earlier that on a clear day, almost 85% of the incident radiation is due to direct radiation and the contribution of diffuse radiation is much smaller. However, when the sky is cloudy, the contribution of diffuse radiation increases significantly. Though it is frequently assumed that the diffuse radiation from the sky reaches the earth uniformly on clear days, studies show that this is far from true. The diffuse radiation is even more non-uniform on cloudy days. Due to the presence of the clouds (which is extremely difficult to predict), the available solar radiation in an actual situation is highly variable. Clouds not only block the short-wave radiation from the sun, but they also block the long-wave radiation from earth. Thus it is very difficult to accurately account for the effect of clouds on solar and terrestrial radiation. Sometimes, in solar energy calculations a clearness index is used to take into account the effect of clouds. Arbitrarily a value of 1.0 is assigned for clearness index for a perfectly clear and cloudless sky. A clearness index value of less than 1.0 indicates the presence of clouds. The calculations are carried out for a clear sky and the resulting direct radiation is multiplied by the clearness index to calculate the contribution of direct radiation in the presence of clouds. Data on the value of the clearness index are available for a few select countries.

## Questions and answers

1. Calculate the local solar time and the corresponding hour angle at 9 A.M (local standard time, L.St.T) on October 21<sup>st</sup>, for the Indian city of Kolkata located at 22°82’N and 88°20’E, the LSM for India is 82°30’. the EOT for Kolkata on October 21<sup>st</sup> is 15 minutes.

**Ans.** : Local solar time, LST is given by the expression,

LST = LStT+15 +4(88.33-82.5) = 9 hours 38.32 minutes A.M. (Ans.)

the corresponding hour angle is 324.6° (Ans.)

2. Find the maximum altitude angle for Kolkata (l = 22°82’N) on June 21<sup>st</sup>.

**Ans.** : On June 21<sup>st</sup>, the declination angle,d is 23.5°.

The maximum altitude angle occurs at solar noon at which the hour angle is zero. Hence, Maximum altitude angle, β<sub>max</sub> is given by:

<figure class="fig eq" id="eq-32-17-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-17-01.png" alt="Equation: βmax = π − (l− d) =90−(22.82−23.5)=89.3o (Ans.) 2" loading="lazy"></figure>

3. Find the sunrise, sunset and total sunshine hours at IIT Kharagpur (≈22°N) on September 9<sup>th</sup>.

**Ans.** : On September 9<sup>th</sup>, N = 252, hence the declination, d is equal to 4.62°.

The hour angle at sunrise and sunset is given by,

<figure class="fig eq" id="eq-32-18-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-18-01.png" alt="Equation: ho =cos−1(−tan 22.tan 4.62)=91.87o" loading="lazy"></figure>

Since each 15° is equal to 1 hour, 91.87° is equal to 6 hours and 8 minutes. Hence,

<figure class="fig eq" id="eq-32-18-02"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-18-02.png" alt="Equation: Sunrise takes place at (12.00 - 6.08) = 5.52 A.M (solar time) (Ans.) Sunset takes place at (12.00+6.08) = 6.08 P.M. (solar time) Total sunshine hours are 2 X 6.08 = 12 hours and 16 minutes" loading="lazy"></figure>

4. What is the angle of incidence at 3 P.M. (solar time) of a north-facing roof that is tilted at an angle of 15° with respect to the horizontal. Location: 22°N, and date September 9<sup>th</sup>.

**Ans.** : Given: Latitude, l = 22° (N)

<figure class="fig eq" id="eq-32-18-03"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-18-03.png" alt="Equation: Solar time = 3 P.M. ⇒ hour angle, h = 45o" loading="lazy"></figure>

Date = September 9<sup>th</sup> ⇒ declination, d = 4.62° (from earlier example)

Altitude angle, β = sin<sup>-1</sup>(cos l. cos d.cos h+sin l.sin d) = 43.13°

Since the roof is north facing, the surface azimuth angle ξ is equal to 180°.

The solar azimuth angle γ is given by:

<sub>−1</sub>⎛cos d.sin h⎞ ⎛cos 4.62sin45⎞ γ= sin ⎜⎝⎜ cos β ⎟⎠⎟=sin−1⎜⎝⎜ cos43.13 ⎟⎠⎟=74.96°

The wall solar azimuth angle α = 180 – (γ+ξ) = 180 – (74.96-180) = 285°

Hence the angle of incidence is

θ= cos<sup>−1</sup>(sin 43.13 cos 15−cos43.13.cos 285.sin 15)=52.3°

5. Find the direct normal radiation at Kolkata on June 21<sup>st</sup> at solar noon?

**Ans.** : From the earlier example, on June 21<sup>st</sup> at solar noon, the altitude angle for Kolkata is 89.3°. Hence the direct solar radiation is given by:

⎛ B ⎞ ⎛ 0.21 ⎞ I<sup>DN</sup> =A.exp⎝⎜⎜− sin β⎠⎟⎟ =1080.exp⎝⎜⎜− sin 89.3⎟⎟⎠ = 875.4 W/m<sup>2</sup>(Ans.)

6. Find the diffuse and total solar radiation incident on a horizontal surface located at Kolkata on June 21<sup>st</sup> at solar noon?

**Ans.** : From the earlier example, on June 21<sup>st</sup> at solar noon, the direct solar radiation is equal to 875.4 W/m<sup>2</sup>. Since the surface is horizontal, the view factor for diffuse radiation, F<sub>WS</sub> is equal to 1, whereas it is 0 for reflected radiation.

Hence, the diffuse solar radiation is given by:

<figure class="fig eq" id="eq-32-19-01"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-19-01.png" alt="Equation: Id =C.IDN.FWS =0.135X875.4=118.18 W/m2 (Ans.)" loading="lazy"></figure>

Since the surface is horizontal, the reflected solar radiation is zero. The angle of incidence, is given by:

<figure class="fig eq" id="eq-32-19-02"><img src="content/class-hvac/general/rac-iitkgp/ch-32/eq-32-19-02.png" alt="Equation: θhor = (90 - βnoon) = 90 – 89.3 = 0.7o" loading="lazy"></figure>

Hence the total incident solar radiation is given by:

I<sub>t</sub> =I<sub>DN</sub>.cos (θ) + I<sub>d</sub> = 875.4 x cos(0.7) + 118.18 = 993.5 W/m<sup>2</sup> (Ans.)

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 32. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://nptel.ac.in/courses/112105129?tab=lessons).*
