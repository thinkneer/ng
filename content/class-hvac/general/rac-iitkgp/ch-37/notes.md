# Lesson 37 · Transmission of Air in Air Conditioning Ducts

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 44 · Transmission and Distribution of Air
youtube: https://www.youtube.com/watch?v=o6S6I2Xqq08
channel: nptelhrd
note: Lecture 44 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions. The video course teaches air transmission and duct design over Lectures 44–45 ([Lecture 44](https://www.youtube.com/watch?v=o6S6I2Xqq08), [Lecture 45](https://www.youtube.com/watch?v=g5qh832Pfb4)), and its split of topics is not the same as these lessons, so use the neighbouring lectures too.
```

## 37.1 Introduction

In air conditioning systems that use air as the fluid in the thermal distribution system, it is essential to design the Air Handling Unit (AHU) properly. The primary function of an AHU is to transmit processed air from the air conditioning plant to the conditioned space and distribute it properly within the conditioned space. A typical AHU consists of:

1. A duct system that includes a supply air duct, return air duct, cooling and/or heating coils, humidifiers/dehumidifiers, air filters and dampers

2. An air distribution system comprising various types of outlets for supply air and inlets for return air

3. Supply and return air fans which provide the necessary energy to move the air throughout the system

## 37.2 Transmission of air

In an AHU, air is transmitted through various ducts and other components with the help of fans. Since the fan motor consumes a large amount of power, and the duct system occupies considerable building space, the design of air transmission system is an important step in the complete design of air conditioning systems. In the end the success of any air conditioning system depends on the design of individual components as well as a good matching between them under all conditions. In order to design the system for transmission of air, it is important to understand the fundamentals of fluid (air) flow through ducts. These aspects have been dealt with to some extent in Chapter 6 on Fundamentals of Fluid Flow.

## 37.3 Flow of air through ducts

As mentioned in Chapter 6, the fundamental equation to be used in the analysis of air conditioning ducts is the Bernoulli’s equation. Bernoulli’s equation is valid between any two points in the flow field when the flow is steady, irrotational, inviscid and incompressible. The equation is valid along a streamline for rotational, steady and incompressible flows. Between any two points 1 and 2 in the flow field for irrotational flows, the Bernoulli’s equation is written as:

p V<sup>2</sup> p V<sup>2</sup> p

<figure class="fig eq" id="eq-37-03-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-03-01.png" alt="Equation: 1 + 1 + z1 = 2 + 2 + z2 = T =total head (37.1)" loading="lazy"></figure>

ρg 2g ρg 2g ρg

p V<sup>2</sup> where is the pressure head, is the velocity head and Z is the static head, ρg 2g respectively. Each of the heads has units of length as explained before. The above equation can be written in terms of static, velocity, datum and total pressures as:

<figure class="fig eq" id="eq-37-03-02"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-03-02.png" alt="Equation: ρV2 ρV2 p1 + 1 + ρgz1 =p2 + 2 + ρgz2 =pT =total pressure (37.2) 2 2" loading="lazy"></figure>

The above equation implies that for frictionless flow through a duct, the total pressure remains constant along the duct. Since all real fluids have finite viscosity, i.e. in all actual fluid flows, some energy will be lost in overcoming friction. This is referred to as head loss, i.e. if the fluid were to rise in a vertical pipe it will rise to a lower height than predicted by Bernoulli’s equation. The head loss will cause the total pressure to decrease in the flow direction. If the head loss is denoted by H<sub>l</sub>, then Bernoulli’s equation can be modified to:

<figure class="fig eq" id="eq-37-03-03"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-03-03.png" alt="Equation: p V2 p V2 1 + 1 + z1= 2 + 2 + z2 +Hl (37.3) ρg 2g ρg 2g" loading="lazy"></figure>

To overcome the fluid friction and the resulting head, a fan is required in air conditioning systems. When a fan is introduced into the duct through which air is flowing, then the static and total pressures at the section where the fan is located rise. This rise is called as Fan Total Pressure (FTP). Then the required power input to the fan is given by:

<figure class="fig eq" id="eq-37-04-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-04-01.png" alt="Equation: Q. air .FTP Wfan = (37.4) ηfan" loading="lazy"></figure>

The FTP should be such that it overcomes the pressure drop of air as it flows through the duct and the air finally enters the conditioned space with sufficient momentum so that a good air distribution can be obtained in the conditioned space. Evaluation of FTP is important in the selection of a suitable fan for a given application. It can be easily shown that when applied between any two sections 1 and 2 of the duct, in which the fan is located, the FTP is given by:

<figure class="fig eq" id="eq-37-04-02"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-04-02.png" alt="Equation: ρ(V 2 − V 2) FTP=(p2 −p1)+ 2 1 + ρg(z2 − z1)+ ρgHl (37.5) 2g" loading="lazy"></figure>

Thus to evaluate FTP, one needs to know the static pressures at sections 1 and 2 (p<sub>1</sub>, p<sub>2</sub>), air velocities at 1 and 2 (V<sub>1</sub>, V<sub>2</sub>), datum at 1 and 2 (Z<sub>1</sub>, Z<sub>2</sub>) and the head loss H<sub>l</sub>. Normally, compared to the other terms, the pressure change due to datum ρg(z<sub>2</sub> −z<sub>1</sub>) is negligible. If the static pressures at the inlet and exit are equal, say, to atmospheric pressure (p<sub>1</sub>= p<sub>2</sub> = p<sub>atm</sub>) and the duct has a uniform cross section (v<sub>1</sub>=v<sub>2</sub>), then FTP is equal to the pressure loss due to friction. Thus to find FTP, one has to estimate the total pressure loss as air flows through the duct from one section to other.

## 37.4 Estimation of pressure loss in ducts

As air flows through a duct its total pressure drops in the direction of flow. The pressure drop is due to:

1. Fluid friction

2. Momentum change due to change of direction and/or velocity

The pressure drop due to friction is known as frictional pressure drop or friction loss, Δp<sub>f</sub>. The pressure drop due to momentum change is known as momentum pressure drop or dynamic loss, Δp<sub>d</sub>. Thus the total pressure drop Δp<sub>t</sub> is given by:

<figure class="fig eq" id="eq-37-04-03"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-04-03.png" alt="Equation: Δpt =Δpf + Δpd (37.6)" loading="lazy"></figure>

### 37.4.1 Evaluation of frictional pressure drop in ducts

The Darcy-Weisbach equation is one of the most commonly used equations for estimating frictional pressure drops in internal flows. This equation is given by:

<figure class="fig eq" id="eq-37-04-04"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-04-04.png" alt="Equation: L ⎛ρV2 ⎞ Δpf =f D⎜⎜⎝ 2 ⎟⎟⎠ (37.7)" loading="lazy"></figure>

where f is the dimensionless friction factor, L is the length of the duct and D is the diameter in case of a circular duct and hydraulic diameter in case of a non-circular ⎛ρVD⎞ duct. The friction factor is a function of Reynolds number, Re<sup>D</sup> = ⎜⎜⎝ μ ⎟⎟⎠ and the relative surface roughness of the pipe or duct surface in contact with the fluid.

For turbulent flow, the friction factor can be evaluated using the empirical correlation suggested by Colebrook and White is used, the correlation is given by:

<figure class="fig eq" id="eq-37-05-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-05-01.png" alt="Equation: 1 ⎡ k 2.51 ⎤ =−2log10⎢ s + ⎥ (37.8) f ⎣3.7D (ReD) f ⎦" loading="lazy"></figure>

where k<sub>s</sub> is the average surface roughness of inner duct expressed in same units as the diameter D. Evaluation of f from the above equation requires iteration since f occurs on both the sides of it.

In general in air conditioning ducts, the fluid flow is turbulent. It is seen from the above equation that when the flow is turbulent, the friction factor is a function of Reynolds number, hydraulic diameter and inner surface roughness of the duct material. Table 37.1 shows absolute roughness values of some of the materials commonly used in air conditioning:

| Material | Absolute roughness , ε (m) |
|---|---|
| Galvanized Iron (GI) sheet | 0.00015 |
| Concrete | 0.0003 to 0.003 |
| Riveted steel | 0.0009 to 0.009 |
| Cast Iron (CI) | 0.00026 |
| Commercial steel | 0.00046 |

*Table 37.1: Average surface roughness of commonly used duct materials*

Of the different materials, the GI sheet material is very widely used for air conditioning ducts. Taking GI as the reference material and properties of air at 20 °C and 1 atm. pressure, the frictional pressure drop in a circular duct is given by:

<figure class="fig eq" id="eq-37-05-02"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-05-02.png" alt="Equation: . Δpf = 0.02224D34Q.97a3ir1.852 L in N/m2 (37.9)" loading="lazy"></figure>

. where Qair is the volumetric flow rate of air in m<sup>3</sup>/s, L is the length and D is the inner diameter of the duct in meters, respectively.

Using the above equation, friction charts have been created for estimation of frictional pressure drop of standard air through circular ducts made of GI sheets. Figure 37.1 shows the standard chart for estimating frictional pressure drop in circular ducts made of GI sheets at standard air conditions.

<figure class="fig" id="fig-37-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-37/fig-37-01.png" alt="Fig.37.1. Chart for estimating frictional pressure drop in circular GI ducts" loading="lazy">
<figcaption>Fig.37.1. Chart for estimating frictional pressure drop in circular GI ducts</figcaption>
</figure>

It can be seen from the chart that one can estimate frictional pressure drop . per unit length if any two parameters out of the three parameters, i.e., flow rate Qair , diameter D and velocity V are known. Correction factors have to be applied to the pressure drop values for ducts made of other materials and/or for air at other conditions. For small changes in air density (ρ) and temperature (T in K), one can use the following relation to obtain frictional pressure drop from the standard chart.

<figure class="fig eq" id="eq-37-06-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-06-01.png" alt="Equation: ⎛⎜⎜⎝ΔΔppff,,21 ⎞⎟⎟⎠ = ⎛⎜⎜⎝ρρ21 ⎞⎟⎟⎠ and ⎛⎜⎜⎝ΔΔppff,,21 ⎞⎟⎟⎠ =⎛⎜⎜⎝TT21 ⎞⎟⎟⎠0.857 (37.10)" loading="lazy"></figure>

The chart shown above is valid only for circular ducts. For other shapes, an equivalent diameter has to be used to estimate the frictional pressure drop.

### 37.4.2 Rectangular ducts

Even though circular ducts require the least material for a given flow rate and allowable pressure drop, rectangular ducts are generally preferred in practice as they fit easily into the building construction thus occupying less space, and they are also easy to fabricate. The ratio of the two sides ‘a’ and ‘b’ of the rectangle (a/b) is called as aspect ratio of the duct. Since square ducts with aspect ratio 1.0 come close in performance to a circular duct, it is preferable to use an aspect ratio as close to unity as possible for best performance.

One can use equation (37.9) and friction chart for circular ducts for estimating pressure drop through a rectangular duct by using an equivalent diameter. A rectangular duct is said to be equivalent to a circular duct, if the volumetric . flow rate Qair and frictional pressure drop per unit length (ΔP<sub>f</sub>/L) are same for both. Equating these two parameters for a rectangular duct and an equivalent circular duct, it can be shown that the equivalent diameter is given by:

<figure class="fig eq" id="eq-37-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-07-01.png" alt="Equation: (ab)0.625 Deq =1.3(a +b)0.25 (37.11)" loading="lazy"></figure>

The above equation is found to be valid for aspect ratio less than or equal to 1:8. Thus from the known values of the two sides of the duct ‘a’ and ‘b’, one can find the equivalent diameter D<sub>eq</sub>. From the equivalent diameter and the air flow rate, one can estimate the frictional pressure drop per unit length by using either Eq.(37.9) or the friction chart Fig. 37.1. However, when using equivalent diameter and flow rate to find the frictional pressure drop from the chart, the velocity values shown on the chart are not the actual velocities. The actual velocities have to be obtained from the flow rate and the actual cross-sectional area of the rectangular duct. If a rectangular duct has to be designed for a given flow rate and a given frictional pressure drop, then one can first find the equivalent diameter from the friction chart or from Eq.(37.9) and then find the required dimensions of the duct either by fixing the aspect ratio or one of the sides.

## 37.5 Dynamic losses in ducts

Dynamic pressure loss takes place whenever there is a change in either the velocity or direction of airflow due to the use of a variety of bends and fittings in air conditioning ducts. Some of the commonly used fittings are: enlargements, contractions, elbows, branches, dampers etc. Since in general these fittings and bends are rather short in length (< 1 m), the major pressure drop as air flows through these fittings is not because of viscous drag (friction) but due to momentum change. Pressure drop in bends and fittings could be considerable, and hence should be evaluated properly. However, exact analytical evaluation of dynamic pressure drop through actual bends and fittings is quite complex. Hence for almost all the cases, the dynamic losses are determined from experimental data. In turbulent flows, the dynamic loss is proportional to square of velocity. Hence these are expressed as:

<figure class="fig eq" id="eq-37-08-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-08-01.png" alt="Equation: ρV2 Δpd = K (37.12) 2" loading="lazy"></figure>

where K is the dynamic loss coefficient, which is normally obtained from experiments.

Sometimes, an equivalent length L<sub>eq</sub> is defined to estimate the dynamic pressure loss through bends and fittings. The dynamic pressure loss is obtained from the equivalent length and the frictional pressure drop equation or chart, i.e.,

<figure class="fig eq" id="eq-37-08-02"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-08-02.png" alt="Equation: Δpd = K⎛⎜⎜⎝ρV22 ⎞⎟⎟⎠=⎛⎜⎜⎝fD.Leeqq ⎞⎟⎟⎠⎛⎜⎜⎝ρV22 ⎞⎟⎟⎠ (37.13)" loading="lazy"></figure>

where f is the friction factor and L<sub>eq</sub> is the equivalent length.

### 37.5.1 Evaluation of dynamic pressure loss through various fittings

a) Turns, bends or elbows: The most common type of bends used in air conditioning ducts are 90° turns shown in Fig. 37.2(a).

<figure class="fig" id="fig-37-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-37/fig-37-02.png" alt="Figure" loading="lazy">
</figure>

(a) Fig.37.2: Airflow through a 90° bend (elbow) (b)

The cross-section of the elbow could be circular or rectangular. Weisbach proposed that the dynamic pressure loss in an elbow is due to the sudden expansion from the vena contracta region (1’) to full cross-section 2 as shown in Fig.37.2(a). The dynamic pressure drop due to the elbow or 90° turn is found to be a function of the aspect ratio (W/H), inner and outer radii of the turn (R<sub>1</sub> and R<sub>2</sub>) and the velocity pressure ρV<sup>2</sup>/2, i.e.,

<figure class="fig eq" id="eq-37-08-03"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-08-03.png" alt="Equation: Δpd,b = Cb⎛⎜⎜⎝ρV22 ⎞⎟⎟⎠=f((W /H),R1,R2)⎛⎜⎜⎝ρV22 ⎞⎟⎟⎠ (37.14)" loading="lazy"></figure>

The value of dynamic loss coefficient C<sub>b</sub> as a function of aspect ratio (W/H), inner and outer radii of the turn (R<sub>1</sub> and R<sub>2</sub>) is available in the form of tables and graphs (Fig.37.2(b)). It can be seen from Fig. 37.2(b) that the pressure loss increases as (R<sub>1</sub>/R<sub>2</sub>) decreases and/or the aspect ratio W/H decreases. As a result, installing turning vanes in the bends reduces the dynamic pressure drop as it is equivalent to increasing W/H, as shown in Fig. 37.2(c).

<figure class="fig" id="fig-37-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-37/fig-37-03.png" alt="Fig.37.2(c): Use of turning vanes in a 90° bend (elbow)" loading="lazy">
<figcaption>Fig.37.2(c): Use of turning vanes in a 90° bend (elbow)</figcaption>
</figure>

The equivalent lengths are available as function of geometry for other types of turns and bends.

b) Branch take-offs: Branch take-offs (Fig. 37.3) are commonly used in air conditioning ducts for splitting the airflow into a branch and a downstream duct. The dynamic pressure drop from the upstream (u) to downstream (d), Δp<sub>u-d</sub> is given by:

<figure class="fig eq" id="eq-37-09-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-09-01.png" alt="Equation: Δpu-d = 0.4⎛⎜⎜⎝ρV2d2 ⎞⎟⎟⎠⎛⎜⎜⎝1− VVud ⎞⎟⎟⎠2 (37.15)" loading="lazy"></figure>

where V<sub>d</sub> and V<sub>u</sub> are the air velocities in the downstream and upstream ducts, respectively.

The dynamic pressure drop from the upstream (u) to branch (b), Δp<sub>u-b</sub> is given by:

<figure class="fig eq" id="eq-37-09-02"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-09-02.png" alt="Equation: Δpu-b = Cu-b⎛⎜⎜ρV2d2 ⎞⎟⎟ (37.16) ⎝ ⎠" loading="lazy"></figure>

<figure class="fig" id="fig-37-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-37/fig-37-04.png" alt="Fig.37.3: A branch take-off" loading="lazy">
<figcaption>Fig.37.3: A branch take-off</figcaption>
</figure>

The value of dynamic loss coefficient C<sub>u-b</sub> is available in the form of tables and graphs as a function of the angle β and the ratio of branch-to-upstream velocity, V<sub>b</sub>/V<sub>u</sub>. C<sub>u-b</sub> is found to increase as β and V<sub>b</sub>/V<sub>u</sub> increase.

c) Branch entries: Branch entries (Fig. 37.4) are commonly used in return air ducts. Similar to branch take-offs, the values of dynamic pressure loss coefficients from upstream-to-downstream (C<sub>u-d</sub>) and from branch-to-downstream (C<sub>u-d</sub>) are available in the form of tables and graphs as functions of upstream, branch and downstream velocities and the angle β.

<figure class="fig" id="fig-37-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-37/fig-37-05.png" alt="Fig.37.4: A branch entry" loading="lazy">
<figcaption>Fig.37.4: A branch entry</figcaption>
</figure>

d) Sudden enlargement: The pressure loss due to sudden enlargement, shown in Fig. 37.5(a), ΔP<sub>d,enl</sub> is given by Borda-Carnot equation as:

<figure class="fig eq" id="eq-37-10-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-10-01.png" alt="Equation: Δpd,enl = ⎛⎜⎜⎝ρV212 ⎞⎟⎟⎠⎛⎜⎜⎝1− AA21 ⎞⎟⎟⎠2 (37.17)" loading="lazy"></figure>

where V<sub>1</sub> is the velocity before enlargement, and A<sub>1</sub> and A<sub>2</sub> are the areas before and after enlargement, respectively. The above expression, which is obtained analytically using modified Bernouille’s equation and momentum balance equation is found to over-predict the pressure loss when the air flow rates are high and under-predict when the flow rate is low. Correction factors are available in the form of tables for different enlargements.

<figure class="fig" id="fig-37-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-37/fig-37-06.png" alt="Fig.37.5(a): Sudden enlargement Fig.37.5(b): Sudden contraction" loading="lazy">
<figcaption>Fig.37.5(a): Sudden enlargement Fig.37.5(b): Sudden contraction</figcaption>
</figure>

e) Sudden contraction: A sudden contraction is shown in Fig. 37.5(b). Similar to sudden enlargement, the dynamic pressure loss due to sudden contraction ΔP<sub>d,con</sub> can be obtained analytically. This expression is also known as Borda-Carnot equation. It is given by:

<figure class="fig eq" id="eq-37-11-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-11-01.png" alt="Equation: Δpd,con = ⎛⎜⎜⎝ρV222 ⎟⎟⎞⎠⎛⎜⎜⎝ AA12' −1⎞⎟⎟⎠2 =⎛⎜⎜⎝ρV222 ⎞⎟⎟⎠⎛⎜⎜⎝C1c −1⎞⎟⎟⎠ (37.18)" loading="lazy"></figure>

where V<sub>2</sub> is the velocity in the downstream, and A<sub>1’</sub> and A<sub>2</sub> are the areas at vena contracta and after contraction, respectively. The coefficient C<sub>c</sub> is known as contraction coefficient and is seen to be equal to area ratio A<sub>1’</sub>/A<sub>2</sub>. The contraction coefficient C<sub>c</sub> is found to be a function of the area ratio A<sub>2</sub>/A<sub>1</sub>, and the values of C<sub>c</sub> as obtained by Weisbach are shown in Table 37.3.

| A<sub>2</sub>/A<sub>1</sub> | C<sub>c</sub> |
|---|---|
| 0<sup>2</sup>.1 <sup>1</sup> | 0.62<sup>c</sup>4 |
| 0.5 | 0.681 |
| 0.8 | 0.813 |
| 1.0 | 1.000 |

*Table 37.3: Values of contraction coefficient C<sub>c</sub> for different area ratios*

Comparing the expressions of pressure loss for sudden enlargement and sudden contraction, it can be seen that for the same flow rates and area ratios, the pressure drop due to sudden enlargement is higher than that due to sudden contraction.

f) Miscellaneous fittings, openings etc.: The dynamic pressure loss coefficients for other types of fittings, such as suction and discharge openings are also available in the form of tables. These values depend on the design of the fitting/opening. For abrupt suction opening the dynamic loss coefficient (K) is found to be about 0.85, while it is about 0.03 for a formed entrance. For discharge openings where the downstream pressure is atmospheric, all the kinetic energy of the air stream is dissipated at the exit, hence, the dynamic loss coefficient is equal to 1.0 in this case.

Filters, cooling and heating coils, dampers etc.: The pressure drop across air handling unit equipment, such as, air filters, dampers, cooling and heating coils depend on several factors. Hence, normally these values have to be obtained from the manufacturer’s data.

## 37.6 Static regain

Whenever there is an enlargement in the cross-sectional area of the duct, the velocity of air decreases, and the velocity pressure is converted into static pressure. The increase in static pressure due to a decrease in velocity pressure is known as static regain. In an ideal case, when there are no pressure losses, the increase in static pressure (Δp<sub>s</sub>) is exactly equal to the decrease in velocity pressure (Δp<sub>v</sub>) and the total pressure (p<sub>t</sub>) remains constant as shown in Fig.37.6(a). Thus for the ideal case:

<figure class="fig eq" id="eq-37-12-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-12-01.png" alt="Equation: Δpv = pv,1 -pv,2 =Δps =ps,2 -ps,1 (37.19) pt,1 =pt,2" loading="lazy"></figure>

However, for sudden enlargements or for other non-ideal enlargements, the decrease in velocity pressure will be greater than the increase in static pressure, and the total pressure decreases in the direction flow due to pressure losses as shown in Fig. 37.6(b). The pressure loss is due to separation of the boundary layer and the formation of eddies as shown in Fig.37.6(b). Thus, for sudden or non-ideal enlargement:

<figure class="fig eq" id="eq-37-12-02"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-12-02.png" alt="Equation: Δpv = pv,1 -pv,2 Δps =ps,2 -ps,1 (37.20) pt,1 =pt,2 + Δploss" loading="lazy"></figure>

The pressure loss due to enlargement Δp<sub>loss</sub> is expressed in terms of a Static Regain Factor, R as:

<figure class="fig eq" id="eq-37-12-03"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-12-03.png" alt="Equation: Δploss = (1−R) Δpv =(1−R)(pv,1 −pv,2) (37.21)" loading="lazy"></figure>

where the static regain factor R is given by:

<figure class="fig eq" id="eq-37-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-13-01.png" alt="Equation: R = Δps = (ps,2 −ps,1) (37.21) Δpv (pv,1 −pv,2)" loading="lazy"></figure>

Thus for ideal enlargement the Static Regain Factor R is equal to 1.0, whereas it is less than 1.0 for non-ideal enlargement.

<figure class="fig" id="fig-37-07">
<img src="content/class-hvac/general/rac-iitkgp/ch-37/fig-37-07.png" alt="Fig.37.6(a): Ideal enlargement" loading="lazy">
<figcaption>Fig.37.6(a): Ideal enlargement</figcaption>
</figure>

<figure class="fig" id="fig-37-08">
<img src="content/class-hvac/general/rac-iitkgp/ch-37/fig-37-08.png" alt="Fig.37.6(b): Sudden enlargement" loading="lazy">
<figcaption>Fig.37.6(b): Sudden enlargement</figcaption>
</figure>

## Questions and answers

1. State which of the following statements are TRUE?

a) An air handling unit conveys air between the conditioned space and the plant

b) An air handling unit consists of supply and return air fans

c) The fan used in an air conditioning system consumes large amount of power

d) All of the above

**Ans.** : d)

2. State which of the following statements are TRUE?

a) Under ideal conditions, the static pressure through an air conditioning duct remains constant

b) Under ideal conditions, the total pressure through an air conditioning duct remains constant

c) A fan is required in an air conditioning duct to overcome static pressure loss

d) A fan is required in an air conditioning duct to overcome total pressure loss

**Ans.** : b) and d)

3. State which of the following statements are TRUE?

a) In a duct of uniform cross section, the static pressure remains constant

b) In a duct of uniform cross section, the static pressure decreases along length

c) In a duct of uniform cross section, the total pressure decreases along length

d) In a duct of uniform cross section, the dynamic pressure remains constant

**Ans.** : b), c) and d)

4. State which of the following statements are TRUE?

a) The pressure drop in an air conditioning duct is due to frictional effects

b) The pressure drop in an air conditioning duct is due to friction as well as momentum change

c) Frictional pressure drop increases with duct length

d) Momentum pressure drop takes place over relatively short lengths

**Ans.** : b), c) and d)

5. Rectangular ducts are generally preferred over circular ducts in buildings as:

a) For a given flow rate, the pressure drop is less compared to a circular duct

b) For a given pressure drop, it requires less material compared to a circular duct

c) Rectangular ducts are easier to fabricate

d) Rectangular ducts match better with building profile

**Ans.** : c) and d)

6. State which of the following statements are TRUE?

a) Dynamic pressure drop in an elbow of rectangular cross-section reduces as the aspect ratio increases

b) Use of turning vanes increase the aspect ratio

c) Compared to sudden enlargement, the dynamic pressure drop in sudden contraction is less

d) Compared to sudden enlargement, the dynamic pressure drop in sudden contraction is more

**Ans.** : a), b) and c)

7. State which of the following statements are TRUE?

a) The static regain factor always lies between 0 and 1

b) The static regain factor is 0 for an ideal enlargement

c) The static regain factor is 1 for an ideal enlargement

d) In an actual enlargement, reduction in dynamic pressure is always greater than increase in static pressure

**Ans.** : a), c) and d)

8. 1 m<sup>3</sup>/s of air is conveyed through a straight, horizontal duct of uniform cross-section and a length of 40 m. If the velocity of air through the duct is 5 m/s, find the required fan power input when a) A circular duct is used, and b) A rectangular duct of aspect ratio 1:4 is used. Take the efficiency of the fan to be 0.7. If a GI sheet of 0.5 mm thick with a density of 8000 kg/m3 is used to construct the duct, how many kilograms of sheet metal is required for circular and rectangular cross sections? Assume standard conditions and the static pressure at the inlet and exit of the duct to be same.

**Ans.** : From continuity equation; the required cross-sectional area of the duct is given by:

<figure class="fig eq" id="eq-37-15-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-15-01.png" alt="Equation: Acs = (Flow rate, Q/Velocity, V) = (1.0/5.0) = 0.2 m2" loading="lazy"></figure>

a) Circular duct:

<figure class="fig eq" id="eq-37-15-02"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-15-02.png" alt="Equation: The required diameter of the duct, D = (4Acs/π)(cid:0) = 0.50463 m" loading="lazy"></figure>

Then using the equation for frictional pressure drop;

.

Δpf = 0.02224D34Q.97a3ir1.852 L = 0.02(02.254034(613.0)4)1.9.8753240 = 26.7 N/m2

Since the duct is straight, the dynamic pressure drop is zero in the absence of any fittings, hence:

<figure class="fig eq" id="eq-37-16-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-16-01.png" alt="Equation: Fan Total Pressure, FTP = ΔPf = 26.7 N/m2" loading="lazy"></figure>

Hence the required fan power input, W<sub>fan</sub> is:

<figure class="fig eq" id="eq-37-16-02"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-16-02.png" alt="Equation: . Wfan = Qair .FTP =1.0x26.7 =38.14 W (Ans.) ηfan 0.7" loading="lazy"></figure>

The required mass of the duct is given by:

<figure class="fig eq" id="eq-37-16-03"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-16-03.png" alt="Equation: mcircular = (πD)x(thickness)x(density) = 6.34 kg (Ans.)" loading="lazy"></figure>

b) Rectangular duct: of aspect ratio (a:b) = (1:4)

As before, cross sectional area, A<sub>cs</sub> = 0.2 m<sup>2</sup> = a x b = a x 4a

<figure class="fig eq" id="eq-37-16-04"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-16-04.png" alt="Equation: ⇒ a = 0.22361 m and b = 4a = 0.89440 m" loading="lazy"></figure>

The equivalent diameter, Deq is given by:

<figure class="fig eq" id="eq-37-16-05"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-16-05.png" alt="Equation: (ab)0.625 (0.2)0.625 Deq =1.3(a +b)0.25 =1.3(0.22361+ 0.8944)0.25 =0.46236m" loading="lazy"></figure>

Using the friction equation, the frictional pressure drop is:

.

Δpf = 0.02224D34Q.97a3ir1.852 L = 0.02(02.244632(316.0)4)1.9.8753240 = 41.24 N/m2

Hence, the required fan power is:

<figure class="fig eq" id="eq-37-16-06"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-16-06.png" alt="Equation: . Wfan = Qair .FTP =1.0x41.24 =58.91 W (Ans.) ηfan 0.7" loading="lazy"></figure>

The required mass of the rectangular duct is given by:

m<sub>rectangular</sub> = 2(a+b)x(thickness)x(density) = 8.94 kg (Ans.)

Thus for the same flow rate and velocity, a rectangular duct consumes 54.5% higher fan power and weighs 41% compared to a circular duct.

9. Air at a flow rate of 1.2 kg/s flows through a fitting with sudden enlargement. The area before and after the enlargements are 0.1 m<sup>2</sup> and 1 m<sup>2</sup>, respectively. Find the pressure drop due to sudden enlargement using Borda-Carnot Equation. What is the pressure drop if the same amount of air flows through a sudden contraction with area changing from 0.1 m<sup>2</sup> and 1 m<sup>2</sup>.

**Ans.** : Assuming standard air conditions, the density of air is approximately equal to 1.2 kg/m<sup>3</sup>. Hence the volumetric flow rate of air, Q is given by:

<figure class="fig eq" id="eq-37-17-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-17-01.png" alt="Equation: Q = (mass flow rate/density) = (1.2/1.2) = 1.0 m3/s" loading="lazy"></figure>

Sudden enlargement:

From Borda-Carnot Equation; pressure drop due to sudden enlargement is given by:

<figure class="fig eq" id="eq-37-17-02"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-17-02.png" alt="Equation: Δpd,enl = ⎛⎜⎜⎝ρV212 ⎞⎟⎟⎠⎛⎜⎜⎝1− AA21 ⎞⎟⎟⎠2" loading="lazy"></figure>

<figure class="fig eq" id="eq-37-17-03"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-17-03.png" alt="Equation: Velocity V1 = Q/A1 = 1.0/0.1 = 10 m/s and A1/A2 = 0.1/1.0 = 0.1" loading="lazy"></figure>

Substituting the above values in the equation, we get:

Δpd,enl = ⎛⎝⎜⎜ρV212 ⎞⎠⎟⎟⎝⎛⎜⎜1− AA21 ⎠⎞⎟⎟ 2 =⎛⎝⎜⎜1.2x2102 ⎞⎠⎟⎟(1−0.1)2 = 48.6 N/m2 (Ans.)

Sudden contraction:

Pressure drop due to sudden contraction is given by Borda-Carnot equation:

<figure class="fig eq" id="eq-37-17-04"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-17-04.png" alt="Equation: Δpd,con = ⎛⎜⎜⎝ρV222 ⎞⎟⎟⎠⎛⎜⎜⎝ AA12' −1⎞⎟⎟⎠2 =⎛⎜⎜⎝ρV222 ⎞⎟⎟⎠⎛⎜⎜⎝C1c −1⎞⎟⎟⎠" loading="lazy"></figure>

From Table 37.3, for an area ratio (A<sub>2</sub>/A<sub>1</sub>) of 0.1, the contraction coefficient C<sub>c</sub> is

0.624. The velocity after contraction (V<sub>2</sub>) is 10 m/s. Hence substituting these values in the above equation:

Δpd,con = ⎜⎝⎛⎜ρV222 ⎟⎠⎞⎟⎝⎛⎜⎜C1c −1⎠⎞⎟⎟ = ⎜⎝⎛⎜1.2x2102 ⎟⎠⎞⎟⎝⎛⎜01.6.024 −1⎠⎞⎟ = 36.15 N/m2 (Ans.)

It can be seen from the example that for the same area ratio and flow rate, the pressure drop due to sudden enlargement is larger than that due to sudden contraction by about 34.4%.

10. Air at a flow rate of 1 m<sup>3</sup>/s flows through a fitting whose cross-sectional area increases gradually from 0.08 m<sup>2</sup> to 0.12 m<sup>2</sup>. If the static regain factor (R) of the fitting is 0.8, what is the rise in static pressure (static regain) and total pressure loss as air flows through the fitting?

**Ans.** : The velocity of air at the inlet and exit of the fitting are:

V<sub>in</sub> = 1/A<sub>in</sub> = 1/0.08 = 12.5 m/s and V<sub>out</sub> = 1/A<sub>out</sub> = 1/0.12 = 8.33 m/s

Taking a value of 1.2 kg/m<sup>3</sup> for the density of air, the velocity pressure at the inlet and exit are given by:

<figure class="fig eq" id="eq-37-18-01"><img src="content/class-hvac/general/rac-iitkgp/ch-37/eq-37-18-01.png" alt="Equation: Pv,in = (ρVin2)/2 = (1.2 x 12.52)/2 = 93.75 N/m2 Pv,out = (ρVout2)/2 = (1.2 x 8.332)/2 = 41.63 N/m2" loading="lazy"></figure>

Static pressure rise through the fitting (static regain) is given by:

(P<sub>s,out</sub> − P<sub>s,in</sub>) = R(P<sub>v,in</sub> − P<sub>v,out</sub>) = 0.7 x (93.75 − 41.63) = 36.484 N/m<sup>2</sup> (Ans.)

The loss in total pressure is given by:

ΔP<sub>t,loss</sub> = (1−R) (P<sub>v,in</sub> − P<sub>v,out</sub>) = 0.3 x (93.75 − 41.63) = 15.636 N/m<sup>2</sup> (Ans.)

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 37. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://nptel.ac.in/courses/112105129?tab=lessons).*
