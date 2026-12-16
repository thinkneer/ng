# Lesson 7 · Review of Fundamentals: Heat and Mass Transfer

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 7 · Fundamentals of Heat Transfer
youtube: https://www.youtube.com/watch?v=pXQjDvEg8Bw
channel: nptelhrd
note: Lecture 7 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions.
```

## 7.1 Introduction

Heat transfer is defined as energy-in-transit due to temperature difference. Heat transfer takes place whenever there is a temperature gradient within a system or whenever two systems at different temperatures are brought into thermal contact. Heat, which is energy-in-transit cannot be measured or observed directly, but the effects produced by it can be observed and measured. Since heat transfer involves transfer and/or conversion of energy, all heat transfer processes must obey the first and second laws of thermodynamics. However unlike thermodynamics, heat transfer deals with systems not in thermal equilibrium and using the heat transfer laws it is possible to find the rate at which energy is transferred due to heat transfer. From the engineer’s point of view, estimating the rate of heat transfer is a key requirement. Refrigeration and air conditioning involves heat transfer, hence a good understanding of the fundamentals of heat transfer is a must for a student of refrigeration and air conditioning. This section deals with a brief review of heat transfer relevant to refrigeration and air conditioning.

Generally heat transfer takes place in three different modes: conduction, convection and radiation. In most of the engineering problems heat transfer takes place by more than one mode simultaneously, i.e., these heat transfer problems are of multi-mode type.

## 7.2 Heat transfer

### 7.2.1 Conduction heat transfer

Conduction heat transfer takes place whenever a temperature gradient exists in a stationary medium. Conduction is one of the basic modes of heat transfer. On a microscopic level, conduction heat transfer is due to the elastic impact of molecules in fluids, due to molecular vibration and rotation about their lattice positions and due to free electron migration in solids.

The fundamental law that governs conduction heat transfer is called Fourier’s law of heat conduction, it is an empirical statement based on experimental observations and is given by:

<figure class="fig eq" id="eq-07-03-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-03-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

In the above equation, Q<sub>x</sub> is the rate of heat transfer by conduction in x-direction, (dT/dx) is the temperature gradient in x-direction, A is the cross-sectional area normal to the x-direction and k is a proportionality constant and is a property of the conduction medium, called thermal conductivity. The ‘-‘ sign in the above equation is a consequence of 2<sup>nd</sup> law of thermodynamics, which states that in spontaneous process heat must always flow from a high temperature to a low temperature (i.e., dT/dx must be negative).

The thermal conductivity is an important property of the medium as it is equal to the conduction heat transfer per unit cross-sectional area per unit temperature gradient. Thermal conductivity of materials varies significantly. Generally it is very high for pure metals and low for non-metals. Thermal conductivity of solids is generally greater than that of fluids. Table 7.1 shows typical thermal conductivity values at 300 K. Thermal conductivity of solids and liquids vary mainly with temperature, while thermal conductivity of gases depend on both temperature and pressure. For isotropic materials the value of thermal conductivity is same in all directions, while for anisotropic materials such as wood and graphite the value of thermal conductivity is different in different directions. In refrigeration and air conditioning high thermal conductivity materials are used in the construction of heat exchangers, while low thermal conductivity materials are required for insulating refrigerant pipelines, refrigerated cabinets, building walls etc.

*Table 7.1. Thermal conductivity values for various materials at 300 K*

| Material | Thermal conductivity (W/m K) |
|---|---|
| Copper (pure) | 399 |
| Gold (pure) | 317 |
| Aluminum (pure) | 237 |
| Iron (pure) | 80.2 |
| Carbon steel (1 %) | 43 |
| Stainless Steel (18/8) | 15.1 |
| Glass | 0.81 |
| Plastics | 0.2 – 0.3 |
| Wood (shredded/cemented) | 0.087 |
| Cork | 0.039 |
| Water (liquid) | 0.6 |
| Ethylene glycol (liquid) | 0.26 |
| Hydrogen (gas) | 0.18 |
| Benzene (liquid) | 0.159 |
| Air | 0.026 |

General heat conduction equation:

Fourier’s law of heat conduction shows that to estimate the heat transfer through a given medium of known thermal conductivity and cross-sectional area, one needs the spatial variation of temperature. In addition the temperature at any point in the medium may vary with time also. The spatial and temporal variations are obtained by solving the heat conduction equation. The heat conduction equation is obtained by applying first law of thermodynamics and Fourier’s law to an elemental control volume of the conducting medium. In rectangular coordinates, the general heat conduction equation for a conducting media with constant thermo-physical properties is given by:

<figure class="fig eq" id="eq-07-04-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-04-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

k In the above equation, α = is a property of the media and is called as thermal ρc<sub>p</sub> diffusivity, q<sub>g</sub> is the rate of heat generation per unit volume inside the control volume and τ is the time.

The general heat conduction equation given above can be written in a compact form using the Laplacian operator, ∇<sup>2</sup> as:

<figure class="fig eq" id="eq-07-05-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-05-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

If there is no heat generation inside the control volume, then the conduction equation becomes:

<figure class="fig eq" id="eq-07-05-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-05-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

If the heat transfer is steady and temperature does not vary with time, then the equation becomes:

<figure class="fig eq" id="eq-07-05-03"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-05-03.png" alt="Equation (7.5), as printed in the lesson" loading="lazy"></figure>

The above equation is known as Laplace equation.

The solution of heat conduction equation along with suitable initial and boundary conditions gives temperature as a function of space and time, from which the temperature gradient and heat transfer rate can be obtained. For example for a simple case of one-dimensional, steady heat conduction with no heat generation (Fig. 7.1), the governing equation is given by:

<figure class="fig" id="fig-07-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-07/fig-07-01.png" alt="Fig. 7.1. Steady 1-D heat conduction" loading="lazy">
<figcaption>Fig. 7.1. Steady 1-D heat conduction</figcaption>
</figure>

<figure class="fig eq" id="eq-07-05-04"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-05-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The solution to the above equation with the specified boundary conditions is given by:

<figure class="fig eq" id="eq-07-05-05"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-05-05.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

and the heat transfer rate, Q<sub>x</sub> is given by:

<figure class="fig eq" id="eq-07-05-06"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-05-06.png" alt="Equation (7.8), as printed in the lesson" loading="lazy"></figure>

where ΔT = T<sub>1</sub>-T<sub>2</sub> and resistance to conduction heat transfer, R<sub>cond</sub> = (L/kA)

Similarly for one-dimensional, steady heat conduction heat transfer through a cylindrical wall the temperature profile and heat transfer rate are given by:

<figure class="fig eq" id="eq-07-06-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-06-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

<figure class="fig eq" id="eq-07-06-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-06-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where r<sub>1</sub>, r<sub>2</sub> and L are the inner and outer radii and length of the cylinder and ln(r /r ) R<sub>cyl</sub> = <sup>2</sup> <sup>1</sup> is the heat transfer resistance for the cylindrical wall.

2πLK

From the above discussion it is clear that the steady heat transfer rate by conduction can be expressed in terms of a potential for heat transfer (ΔT) and a resistance for heat transfer R, analogous to Ohm’s law for an electrical circuit. This analogy with electrical circuits is useful in dealing with heat transfer problems involving multiplayer heat conduction and multimode heat transfer.

Temperature distribution and heat transfer rates by conduction for complicated, multi-dimensional and transient cases can be obtained by solving the relevant heat conduction equation either by analytical methods or numerical methods.

### 7.2.2 Radiation heat transfer

Radiation is another fundamental mode of heat transfer. Unlike conduction and convection, radiation heat transfer does not require a medium for transmission as energy transfer occurs due to the propagation of electromagnetic waves. A body due to its temperature emits electromagnetic radiation, and it is emitted at all temperatures. It is propagated with the speed of light (3 x 10<sup>8</sup> m/s) in a straight line in vacuum. Its speed decreases in a medium but it travels in a straight line in homogenous medium. The speed of light, c is equal to the product of wavelength λ and frequency ν, that is,

<figure class="fig eq" id="eq-07-06-03"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-06-03.png" alt="Equation (7.11), as printed in the lesson" loading="lazy"></figure>

The wave length is expressed in Angstrom (1 A° = 10<sup>-10</sup> m) or micron (1 μm = 10<sup>-6</sup>m). Thermal radiation lies in the range of 0.1 to 100 μm, while visible light lies in the range of 0.35 to 0.75 μm. Propagation of thermal radiation takes place in the form of discrete quanta, each quantum having energy of

<figure class="fig eq" id="eq-07-06-04"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-06-04.png" alt="Equation (7.12), as printed in the lesson" loading="lazy"></figure>

Where, h is Plank’s constant, h = 6.625 x 10<sup>-34</sup> Js. The radiation energy is converted into heat when it strikes a body.

The radiation energy emitted by a surface is obtained by integrating Planck’s equation over all the wavelengths. For a real surface the radiation energy given by Stefan- Boltzmann’s law is:

<figure class="fig eq" id="eq-07-06-05"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-06-05.png" alt="Equation (7.13), as printed in the lesson" loading="lazy"></figure>

where Q<sub>r</sub> = Rate of thermal energy emission, W

<figure class="fig eq" id="eq-07-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-07-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The emissivity is a property of the radiating surface and is defined as the emissive power (energy radiated by the body per unit area per unit time over all the wavelengths) of the surface to that of an ideal radiating surface. The ideal radiator is called as a “black body”, whose emissivity is 1. A black body is a hypothetical body that absorbs all the incident (all wave lengths) radiation. The term ‘black’ has nothing to do with black colour. A white coloured body can also absorb infrared radiation as much as a black coloured surface. A hollow enclosure with a small hole is an approximation to black body. Any radiation that enters through the hole is absorbed by multiple reflections within the cavity. The hole being small very small quantity of it escapes through the hole.

The radiation heat exchange between any two surfaces 1 and 2 at different temperatures T<sub>1</sub> and T<sub>2</sub> is given by:

<figure class="fig eq" id="eq-07-07-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-07-02.png" alt="Equation (7.14), as printed in the lesson" loading="lazy"></figure>

where Q<sub>1-2</sub> = Radiation heat transfer between 1 and 2, W

<figure class="fig eq" id="eq-07-07-03"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-07-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Calculation of radiation heat transfer with known surface temperatures involves evaluation of factors F<sub>ε</sub> and F<sub>A</sub>.

Analogous to Ohm’s law for conduction, one can introduce the concept of thermal resistance in radiation heat transfer problem by linearizing the above equation:

<figure class="fig eq" id="eq-07-07-04"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-07-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where the radiative heat transfer resistance R<sub>rad</sub> is given by:

<figure class="fig eq" id="eq-07-07-05"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-07-05.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

### 7.2.3 Convection Heat Transfer

Convection heat transfer takes place between a surface and a moving fluid, when they are at different temperatures. In a strict sense, convection is not a basic mode of heat transfer as the heat transfer from the surface to the fluid consists of two mechanisms operating simultaneously. The first one is energy transfer due to molecular motion (conduction) through a fluid layer adjacent to the surface, which remains stationary with respect to the solid surface due to no-slip condition. Superimposed upon this conductive mode is energy transfer by the macroscopic motion of fluid particles by virtue of an external force, which could be generated by a pump or fan (forced convection) or generated due to buoyancy, caused by density gradients.

When fluid flows over a surface, its velocity and temperature adjacent to the surface are same as that of the surface due to the no-slip condition. The velocity and temperature far away from the surface may remain unaffected. The region in which the velocity and temperature vary from that of the surface to that of the free stream are called as hydrodynamic and thermal boundary layers, respectively. Figure 7.2 show that fluid with free stream velocity U<sub>∞</sub> flows over a flat plate. In the vicinity of the surface as shown in Figure 7.2, the velocity tends to vary from zero (when the surface is stationary) to its free stream value U<sub>∞.</sub> This happens in a narrow region whose thickness is of the order of Re<sub>L</sub><sup>-0.5</sup> (Re<sub>L</sub> = U<sub>∞</sub>L/ν) where there is a sharp velocity gradient. This narrow region is called hydrodynamic boundary layer. In the hydrodynamic boundary layer region the inertial terms are of same order magnitude as the viscous terms. Similarly to the velocity gradient, there is a sharp temperature gradient in this vicinity of the surface if the temperature of the surface of the plate is different from that of the flow stream. This region is called thermal boundary layer, δ<sub>t</sub> whose thickness is of the order of (Re<sub>L</sub>Pr)<sup>-0.5</sup>, where Pr is the Prandtl number, given by:

<figure class="fig eq" id="eq-07-08-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-08-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

In the expression for Prandtl number, all the properties refer to the flowing fluid.

<figure class="fig" id="fig-07-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-07/fig-07-02.png" alt="Fig. 7.2. Velocity distribution of flow over a flat plate" loading="lazy">
<figcaption>Fig. 7.2. Velocity distribution of flow over a flat plate</figcaption>
</figure>

In the thermal boundary layer region, the conduction terms are of same order of magnitude as the convection terms.

The momentum transfer is related to kinematic viscosity ν while the diffusion of heat is related to thermal diffusivity α hence the ratio of thermal boundary layer to viscous boundary layer is related to the ratio ν/α, Prandtl number. From the expressions for boundary layer thickness it can be seen that the ratio of thermal boundary layer thickness to the viscous boundary layer thickness depends upon Prandtl number. For large Prandtl numbers δ<sub>t</sub> < δ and for small Prandtl numbers, δ<sub>t</sub> > δ. It can also be seen that as the Reynolds number increases, the boundary layers become narrow, the temperature gradient becomes large and the heat transfer rate increases.

Since the heat transfer from the surface is by molecular conduction, it depends upon the temperature gradient in the fluid in the immediate vicinity of the surface, i.e.

<figure class="fig eq" id="eq-07-09-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-09-01.png" alt="Equation (7.18), as printed in the lesson" loading="lazy"></figure>

Since temperature difference has been recognized as the potential for heat transfer it is convenient to express convective heat transfer rate as proportional to it, i.e.

<figure class="fig eq" id="eq-07-09-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-09-02.png" alt="Equation (7.19), as printed in the lesson" loading="lazy"></figure>

The above equation defines the convective heat transfer coefficient h<sub>c</sub>. This equation Q = h<sub>c</sub>A(T<sub>w</sub> −T<sub>∞</sub>)is also referred to as Newton’s law of cooling. From the above equation it can be seen that the convective heat transfer coefficient h<sub>c</sub> is given by:

<figure class="fig eq" id="eq-07-09-03"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-09-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The above equation suggests that the convective heat transfer coefficient (hence heat ⎛dT⎞ transfer by convection) depends on the temperature gradient ⎜⎜⎝ dy ⎟⎟⎠<sub>y=0</sub>near the surface in addition to the thermal conductivity of the fluid and the temperature difference. The temperature gradient near the wall depends on the rate at which the fluid near the wall can transport energy into the mainstream. Thus the temperature gradient depends on the flow field, with higher velocities able to pressure sharper temperature gradients and hence higher heat transfer rates. Thus determination of convection heat transfer requires the application of laws of fluid mechanics in addition to the laws of heat transfer.

*Table 7.2 Typical order-of magnitude values of convective heat transfer coefficients*

| Type of fluid and flow | Convective heat transfer coefficient h<sub>c</sub>, (W/m<sup>2</sup> K) |
|---|---|
| Air, free convection | <sup>c</sup>, 6 – 30 |
| Water, free convection | 20 – 100 |
| Air or superheated steam, forced convection | 30 – 300 |
| Oil, forced convection | 60 – 1800 |
| Water, forced convection | 300 – 18000 |
| Synthetic refrigerants, boiling | 500 - 3000 |
| Water, boiling | 3000 – 60000 |
| Synthetic refrigerants, condensing | 1500 - 5000 |
| Steam, condensing | 6000 – 120000 |

Traditionally, from the manner in which the convection heat transfer rate is defined, evaluating the convective heat transfer coefficient has become the main objective of the problem. The convective heat transfer coefficient can vary widely depending upon the type of fluid and flow field and temperature difference. Table 7.2 shows typical order-of-magnitude values of convective heat transfer coefficients for different conditions.

Convective heat transfer resistance:

Similar to conduction and radiation, convective heat transfer rate can be written in terms of a potential and resistance, i.e.,

<figure class="fig eq" id="eq-07-10-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-10-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where the convective heat transfer resistance, R<sub>conv</sub> = 1/(h<sub>c</sub>A)

Determination of convective heat transfer coefficient:

Evaluation of convective heat transfer coefficient is difficult as the physical phenomenon is quite complex. Analytically, it can be determined by solving the mass, momentum and energy equations. However, analytical solutions are available only for very simple situations, hence most of the convection heat transfer data is obtained through careful experiments, and the equations suggested for convective heat transfer coefficients are mostly empirical. Since the equations are of empirical nature, each equation is applicable to specific cases. Generalization has been made possible to some extent by using several non-dimensional numbers such as Reynolds number, Prandtl number, Nusselt number, Grashoff number, Rayleigh number etc. Some of the most important and commonly used correlations are given below:

Heat transfer coefficient inside tubes, ducts etc.:

When a fluid flows through a conduit such as a tube, the fluid flow and heat transfer characteristics at the entrance region will be different from the rest of the tube. Flow in the entrance region is called as developing flow as the boundary layers form and develop in this region. The length of the entrance region depends upon the type of flow, type of surface, type of fluid etc. The region beyond this entrance region is known as fully developed region as the boundary layers fill the entire conduit and the velocity and temperature profiles remains essentially unchanged. In general, the entrance effects are important only in short tubes and ducts. Correlations are available in literature for both entrance as well as fully developed regions. In most of the practical applications the flow will be generally fully developed as the lengths used are large. The following are some important correlations applicable to fully developed flows:

a) Fully developed laminar flow inside tubes (internal diameter D):

Constant wall temperature condition:

<figure class="fig eq" id="eq-07-10-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-10-02.png" alt="Equation (7.22), as printed in the lesson" loading="lazy"></figure>

Constant wall heat flux condition:

<figure class="fig eq" id="eq-07-11-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-11-01.png" alt="Equation (7.23), as printed in the lesson" loading="lazy"></figure>

b) Fully developed turbulent flow inside tubes (internal diameter D):

Dittus-Boelter Equation:

<figure class="fig eq" id="eq-07-11-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-11-02.png" alt="Equation (7.24), as printed in the lesson" loading="lazy"></figure>

where n = 0.4 for heating (T<sub>w</sub> > T<sub>f</sub>) and n = 0.3 for cooling (T<sub>w</sub> < T<sub>f</sub>).

The Dittus-Boelter equation is valid for smooth tubes of length L, with 0.7 < Pr < 160, Re<sub>D</sub> > 10000 and (L/D) > 60.

Petukhov equation: This equation is more accurate than Dittus-Boelter and is applicable to rough tubes also. It is given by:

<figure class="fig eq" id="eq-07-11-03"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-11-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where n = 0.11 for heating with uniform wall temperature

<figure class="fig eq" id="eq-07-11-04"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-11-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

‘f’ in Petukhov equation is the friction factor, which needs to be obtained using suitable correlations for smooth or rough tubes. μ<sub>b</sub> and μ<sub>w</sub> are the dynamic viscosities of the fluid evaluated at bulk fluid temperature and wall temperatures respectively. Petukhov equation is valid for the following conditions:

10<sup>4</sup> < Re<sub>D</sub> < 5 X 10<sup>6</sup>

0.5 < Pr < 200 with 5 percent error

0.5 < Pr < 2000 with 10 percent error

0.08 < (μ<sub>b</sub>/μ<sub>w</sub>) < 40

c) Laminar flow over a horizontal, flat plate (Re<sub>x</sub> < 5 X 10<sup>5</sup>):

Constant wall temperature:

<figure class="fig eq" id="eq-07-11-05"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-11-05.png" alt="Equation (7.26), as printed in the lesson" loading="lazy"></figure>

Constant wall heat flux:

<figure class="fig eq" id="eq-07-12-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-12-01.png" alt="Equation (7.27), as printed in the lesson" loading="lazy"></figure>

The average Nusselt number is obtained by integrating local Nusselt number from 0 to L and dividing by L

d) Turbulent flow over horizontal, flat plate (Re<sub>x</sub> > 5 X 10<sup>5</sup>):

Constant wall temperature:

<figure class="fig eq" id="eq-07-12-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-12-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

e) Free convection over hot, vertical flat plates and cylinders:

Constant wall temperature:

<figure class="fig eq" id="eq-07-12-03"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-12-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where c and n are 0.59 and ¼ for laminar flow (10<sup>4</sup> < Gr<sup>L</sup>.Pr < 10<sup>9</sup>) and 0.10 and ⅓ for turbulent flow (10<sup>9</sup> < Gr<sup>L</sup>.Pr < 10<sup>13</sup>)

In the above equation, Gr<sub>L</sub> is the average Grashoff number given by:

<figure class="fig eq" id="eq-07-12-04"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-12-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where g is the acceleration due to gravity, β is volumetric coefficient of thermal expansion, T<sub>w</sub> and T<sub>∞</sub> are the plate and the free stream fluid temperatures, respectively and ν is the kinematic viscosity.

Constant wall heat flux, q<sub>W</sub>:

<figure class="fig eq" id="eq-07-12-05"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-12-05.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The above equation is valid for 10<sup>5</sup> < Gr<sub>x</sub><sup>*</sup>.Pr < 10<sup>11</sup>

f) Free convection over horizontal flat plates:

<figure class="fig eq" id="eq-07-12-06"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-12-06.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The values of c and n are given in Table 7.3 for different orientations and flow regimes.

*Table 7.3 Values of c and n*

| Orientation of plate | R<sub>5</sub>ange of G<sub>7</sub>r<sub>L</sub>Pr | c | n | Flow regime |
|---|---|---|---|---|
| Hot surface facing up or cold surface facing down, constant T<sub>w</sub> | 10<sup>5</sup> to 2 X 10<sup>7</sup> <sup>L</sup> <sub>10</sub> <sup>7</sup> | 0.54 | 1/4 | Laminar |
|   | 2 X 10<sup>7</sup><sub>5</sub> to 3 X 10<sup>1</sup><sub>1</sub><sup>0</sup><sub>0</sub> | 0.14 | 1/3 | Turbulent |
| Hot surface facing down or cold surface facing up, constant T<sub>w</sub> | 3 X 10<sup>5</sup> to 3 X 10<sup>10</sup> 8 | 0.27 | 1/4 | Laminar |
| Hot surface facing up, cons<sup>w</sup>tant q<sub>w</sub> | < 2 X 1<sub>8</sub>0<sup>8</sup> <sub>11</sub> | 0.13 | 1/3 |   |
|   | 5 X<sub>6</sub> 10<sup>8</sup> to<sub>11</sub> 10<sup>11</sup> | 0.16 | 1/3 |   |
| Hot surface facing down, constant q<sub>w</sub> | 10<sup>6</sup> to 10<sup>11</sup> | 0.58 | 1/5 |   |

In the above free convection equations, the fluid properties have to be evaluated at a mean temperature defined as T<sub>m</sub> = T<sub>w</sub>−0.25(T<sub>w</sub>-T<sub>∞</sub>).

g) Convection heat transfer with phase change:

Filmwise condensation over horizontal tubes of outer diameter D<sub>o</sub>:

The heat transfer coefficient for film-wise condensation is given by Nusselt’s theory that assumes the vapour to be still and at saturation temperature. The mean condensation heat transfer coefficient, h<sub>m</sub> is given by:

<figure class="fig eq" id="eq-07-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-13-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where, subscript f refers to saturated liquid state, N refers to number of tubes above each other in a column and ΔT = T<sub>r</sub> – T<sub>wo</sub> , T<sub>r</sub> and T<sub>wo</sub> being refrigerant and outside wall temperatures respectively.

Filmwise condensation over a vertical plate of length L:

The mean condensation heat transfer coefficient, h<sub>m</sub> is given by,

<figure class="fig eq" id="eq-07-13-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-13-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Nucleate pool boiling of refrigerants inside a shell:

<figure class="fig eq" id="eq-07-13-03"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-13-03.png" alt="Equation (7.35), as printed in the lesson" loading="lazy"></figure>

where ΔT is the temperature difference between surface and boiling fluid and C is a constant that depends on the nature of refrigerant etc.

The correlations for convective heat transfer coefficients given above are only few examples of some of the common situations. A large number of correlations are available for almost all commonly encountered convection problems. The reader should refer to standard text books on heat transfer for further details.

## 7.3 Fundamentals of Mass transfer

When a system contains two or more components whose concentration vary from point to point, there is a natural tendency for mass to be transferred, minimizing the concentration differences within the system. The transport of one constituent from a region of higher concentration to that of lower concentration is called mass transfer. A common example of mass transfer is drying of a wet surface exposed to unsaturated air. Refrigeration and air conditioning deal with processes that involve mass transfer. Some basic laws of mass transfer relevant to refrigeration and air conditioning are discussed below.

### 7.3.1 Fick’s Law of Diffusion

This law deals with transfer of mass within a medium due to difference in concentration between various parts of it. This is very similar to Fourier’s law of heat conduction as the mass transport is also by molecular diffusion processes. According to this law, rate of diffusion of component A m <sub>A</sub>(kg/s) is proportional to the concentration gradient and the area of mass transfer, i.e.

<figure class="fig eq" id="eq-07-14-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-14-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where, D<sub>AB</sub> is called diffusion coefficient for component A through component B, and it has the units of m<sup>2</sup>/s just like those of thermal diffusivity α and the kinematic viscosity of fluid ν for momentum transfer.

### 7.3.2 Convective mass transfer

Mass transfer due to convection involves transfer of mass between a moving fluid and a surface or between two relatively immiscible moving fluids. Similar to convective heat transfer, this mode of mass transfer depends on the transport properties as well as the dynamic characteristics of the flow field. Similar to Newton’s law for convective heat transfer, he convective mass transfer equation can be written as:

<figure class="fig eq" id="eq-07-14-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-14-02.png" alt="Equation (7.37), as printed in the lesson" loading="lazy"></figure>

where h<sub>m</sub> is the convective mass transfer coefficient and Δc<sub>A</sub> is the difference between the boundary surface concentration and the average concentration of fluid stream of the diffusing species A.

Similar to convective heat transfer, convective mass transfer coefficient depends on the type of flow, i.e., laminar or turbulent and forced or free. In general the mass transfer coefficient is a function of the system geometry, fluid and flow properties and the concentration difference. Similar to momentum and heat transfers, concentration boundary layers develop whenever mass transfer takes place between a surface and a fluid. This suggests analogies between mass, momentum and energy transfers. In convective mass transfer the non-dimensional numbers corresponding to Prandtl and Nusselt numbers of convective heat transfer are called as Schmidt and Sherwood numbers. These are defined as:

<figure class="fig eq" id="eq-07-15-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-15-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where h<sub>m</sub> is the convective mass transfer coefficient, D is the diffusivity and ν is the kinematic viscosity.

The general convective mass transfer correlations relate the Sherwood number to Reynolds and Schmidt number.

## 7.4 Analogy between heat, mass and momentum transfer

### 7.4.1 Reynolds and Colburn Analogies

The boundary layer equations for momentum for a flat plate are exactly same as those for energy equation if Prandtl number, Pr = 1, pressure gradient is zero and viscous dissipation is negligible, there are no heat sources and for similar boundary conditions. Hence, the solution for non-dimensional velocity and temperature are also same. It can be shown that for such a case,

<figure class="fig eq" id="eq-07-15-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-15-02.png" alt="Equation (7.40), as printed in the lesson" loading="lazy"></figure>

where f is the friction factor and St is Stanton Number. The above equation, which relates heat and momentum transfers is known as Reynolds analogy.

To account for the variation in Prandtl number in the range of 0.6 to 50, the Reynolds analogy is modified resulting in Colburn analogy, which is stated as follows.

<figure class="fig eq" id="eq-07-15-03"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-15-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

### 7.4.2 Analogy between heat, mass and momentum transfer

The role that thermal diffusivity plays in the energy equation is played by diffusivity D in the mass transfer equation. Therefore, the analogy between momentum and mass transfer for a flat plate will yield:

<figure class="fig eq" id="eq-07-15-04"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-15-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

To account for values of Schmidt number different from one, following correlation is introduced,

<figure class="fig eq" id="eq-07-16-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-16-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Comparing the equations relating heat and momentum transfer with heat and mass transfer, it can be shown that,

<figure class="fig eq" id="eq-07-16-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-16-02.png" alt="Equation (7.44), as printed in the lesson" loading="lazy"></figure>

This analogy is followed in most of the chemical engineering literature and α/D is referred to as Lewis number. In air-conditioning calculations, for convenience Lewis number is defined as:

<figure class="fig eq" id="eq-07-16-03"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-16-03.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

The above analogies are very useful as by applying them it is possible to find heat transfer coefficient if friction factor is known and mass transfer coefficient can be calculated from the knowledge of heat transfer coefficient.

## 7.5 Multimode heat transfer

In most of the practical heat transfer problems heat transfer occurs due to more than one mechanism. Using the concept of thermal resistance developed earlier, it is possible to analyze steady state, multimode heat transfer problems in a simple manner, similar to electrical networks. An example of this is transfer of heat from outside to the interiors of an air conditioned space. Normally, the walls of the air conditioned rooms are made up of different layers having different heat transfer properties. Once again the concept of thermal resistance is useful in analyzing the heat transfer through multilayered walls. The example given below illustrates these principles.

Multimode heat transfer through a building wall: The schematic of a multimode heat transfer building wall is shown in Fig. 7.3. From the figure it can be seen that:

<figure class="fig eq" id="eq-07-16-04"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-16-04.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

<figure class="fig eq" id="eq-07-16-05"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-16-05.png" alt="Equation (7.46c), as printed in the lesson" loading="lazy"></figure>

<figure class="fig eq" id="eq-07-16-06"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-16-06.png" alt="Equation (7.46d), as printed in the lesson" loading="lazy"></figure>

<figure class="fig" id="fig-07-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-07/fig-07-03.png" alt="Fig. 7.3. Schematic of a multimode heat transfer building wall" loading="lazy">
<figcaption>Fig. 7.3. Schematic of a multimode heat transfer building wall</figcaption>
</figure>

Composite cylinders:

The concept of resistance networks is also useful in solving problems involving composite cylinders. A common example of this is steady state heat transfer through an insulated pipe with a fluid flowing inside. Since it is not possible to perfectly insulate the pipe, heat transfer takes place between the surroundings and the inner fluid when they are at different temperatures. For such cases the heat transfer rate is given by:

<figure class="fig eq" id="eq-07-17-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-17-01.png" alt="Equation (7.47), as printed in the lesson" loading="lazy"></figure>

where A<sub>o</sub> is the outer surface area of the composite cylinder and U<sub>o</sub> is the overall heat transfer coefficient with respect to the outer area given by:

<figure class="fig eq" id="eq-07-18-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-18-01.png" alt="Equation (7.48), as printed in the lesson" loading="lazy"></figure>

UoAo hiAi 2πLkm 2πLkin hoAo

In the above equation, h<sub>i</sub> and h<sub>o</sub> are the inner and outer convective heat transfer coefficients, A<sub>i</sub> and A<sub>o</sub> are the inner and outer surface areas of the composite cylinder, k<sub>m</sub> and k<sub>in</sub> are the thermal conductivity of tube wall and insulation, L is the length of the cylinder, r<sub>1</sub>, r<sub>2</sub> and r<sub>3</sub> are the inner and outer radii of the tube and outer radius of the insulation respectively. Additional heat transfer resistance has to be added if there is any scale formation on the tube wall surface due to fouling.

<figure class="fig" id="fig-07-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-07/fig-07-04.png" alt="Fig. 7.4. Composite cylindrical tube" loading="lazy">
<figcaption>Fig. 7.4. Composite cylindrical tube</figcaption>
</figure>

## 7.6 Heat exchangers

A heat exchanger is a device in which heat is transferred from one fluid stream to another across a solid surface. Thus a typical heat exchanger involves both conduction and convection heat transfers. A wide variety of heat exchangers are extensively used in refrigeration and air conditioning. In most of the cases the heat exchangers operate in a steady state, hence the concept of thermal resistance and overall heat transfer coefficients can be used very conveniently. In general, the temperatures of the fluid streams may vary along the length of the heat exchanger. To take care of the temperature variation, the concept of Log Mean Temperature Difference (LMTD) is introduced in the design of heat exchangers. It is defined as:

<figure class="fig eq" id="eq-07-18-02"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-18-02.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

where ΔT<sub>1</sub> and ΔT<sub>2</sub> are the temperature difference between the hot and cold fluid streams at two inlet and outlet of the heat exchangers.

If we assume that the overall heat transfer coefficient does not vary along the length, and specific heats of the fluids remain constant, then the heat transfer rate is given by:

<figure class="fig eq" id="eq-07-19-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-19-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

the above equation is valid for both parallel flow (both the fluids flow in the same direction) or counterflow (fluids flow in opposite directions) type heat exchangers. For other types such as cross-flow, the equation is modified by including a multiplying factor. The design aspects of heat exchangers used in refrigeration and air conditioning will be discussed in later chapters.

## Questions and answers

1. Obtain an analytical expression for temperature distribution for a plane wall having uniform surface temperatures of T<sub>1</sub> and T<sub>2</sub> at x<sub>1</sub> and x<sub>2</sub> respectively. It may be mentioned that the thermal conductivity k = k<sub>0</sub> (1+bT), where b is a constant. (Solution)

2. A cold storage room has walls made of 0.3 m of brick on outside followed by 0.1 m of plastic foam and a final layer of 5 cm of wood. The thermal conductivities of brick, foam and wood are 1, 0.02 and 0.2 W/mK respectively. The internal and external heat transfer coefficients are 40 and 20 W/m<sup>2</sup>K. The outside and inside temperatures are 40<sup>0</sup>C and -10<sup>0</sup>C. Determine the rate of cooling required to maintain the temperature of the room at -10<sup>0</sup>C and the temperature of the inside surface of the brick given that the total wall area is 100 m<sup>2</sup>. (Solution)

3. A steel pipe of negligible thickness and having a diameter of 20 cm has hot air at 100<sup>0</sup>C flowing through it. The pipe is covered with two layers of insulating materials each having a thickness of 10 cm and having thermal conductivities of 0.2 W/mK and 0.4 W/mK. The inside and outside heat transfer coefficients are 100 and 50 W/m<sup>2</sup>K respectively. The atmosphere is at 35<sup>0</sup>C. Calculate the rate of heat loss from a 100 m long pipe. (Solution)

4. Water flows inside a pipe having a diameter of 10 cm with a velocity of 1 m/s. the pipe is 5 m long. Calculate the heat transfer coefficient if the mean water temperature is at 40<sup>0</sup>C and the wall is isothermal at 80<sup>0</sup>C. (Solution)

5. A long rod having a diameter of 30 mm is to be heated from 400<sup>0</sup>C to 600<sup>0</sup>C. The material of the rod has a density of 8000 kg/m<sup>3</sup> and specific heat of 400 J/kgK. It is placed concentrically inside a long cylindrical furnace having an internal diameter of 150 mm. The inner side of the furnace is at a temperature of 1100<sup>0</sup>C and has an emissivity of 0.7. If the surface of the rod has an emissivity of 0.5, find the time required to heat the rod. (Solution)

6. Air flows over a flat plate of length 0.3 m at a constant temperature. The velocity of air at a distance far off from the surface of the plate is 50 m/s. Calculate the average heat transfer coefficient from the surface considering separate laminar and turbulent sections and compare it with the result obtained by assuming fully turbulent flow. (Solution)

Note: The local Nusselt number for laminar and turbulent flows is given by:

<figure class="fig eq" id="eq-07-20-01"><img src="content/class-hvac/general/rac-iitkgp/ch-07/eq-07-20-01.png" alt="Equation, as printed in the lesson" loading="lazy"></figure>

Transition occurs atRe<sub>x.trans</sub>= 2 X 10<sup>5</sup>. The forced convection boundary layer flow begins as laminar and then becomes turbulent. Take the properties of air to beρ = 1.1 kg/m<sup>3</sup>, μ = 1.7 X 10<sup>-5</sup> kg/m s, k = 0.03 W/mK and Pr = 0.7.

7. A vertical tube having a diameter of 80 mm and 1.5 m in length has a surface temperature of 80<sup>0</sup>C. Water flows inside the tube while saturated steam at 2 bar condenses outside. Calculate the heat transfer coefficient. (Solution)

Note: Properties of saturated steam at 2 bar: T<sub>sat</sub> = 120.2<sup>0</sup>C, h<sub>fg</sub> = 2202 kJ/kgK, ρ = 1.129 kg/m<sup>3</sup>; For liquid phase at 100<sup>0</sup>C: ρ<sub>L</sub> = 958 kg/m<sup>3</sup>, c<sub>p</sub> = 4129 J/kgK , μ<sub>L</sub> = 0.279X10<sup>-3</sup> kg/m s and Pr = 1.73.

8. Air at 300 K and at atmospheric pressure flows at a mean velocity of 50 m/s over a flat plate 1 m long. Assuming the concentration of vapour in air to be negligible, calculate the mass transfer coefficient of water vapour from the plate into the air. The diffusion of water vapour into air is 0.5 X 10<sup>-4</sup> m<sup>2</sup>/s. The Colburn j-factor for heat transfer coefficient is given by j<sub>H</sub>=0.0296 Re <sup>-0.2</sup>. (Solution)

9. An oil cooler has to cool oil flowing at 20 kg/min from 100<sup>0</sup>C to 50<sup>0</sup>C. The specific heat of the oil is 2000 J/kg K. Water with similar flow rate at an ambient temperature of 35<sup>0</sup>C is used to cool the oil. Should we use a parallel flow or a counter flow heat exchanger? Calculate the surface area of the heat exchanger if the external heat transfer coefficient is 100 W/m<sup>2</sup>K. (Solution)

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 7. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://archive.nptel.ac.in/courses/112/105/112105129).*
