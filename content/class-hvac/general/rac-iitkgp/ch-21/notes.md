# Lesson 21 · Centrifugal Compressors

## Watch the lecture

```ng-video
id: lecture-video
title: Lecture 25 · Compressor (contd.)
youtube: https://www.youtube.com/watch?v=o5yk9fgOfT4
channel: nptelhrd
note: Lecture 25 of the NPTEL video course by Prof. M. Ramgopal, IIT Kharagpur (about an hour). Read the lesson once first, then watch: pause at each derivation and diagram, write it out on paper, and only then answer the lesson's questions. The video course teaches compressors over Lectures 20–25 ([Lecture 20](https://www.youtube.com/watch?v=NakOoD-G0IY), [Lecture 21](https://www.youtube.com/watch?v=Aqy26kszMc0), [Lecture 22](https://www.youtube.com/watch?v=49Ck_WZQbnA), [Lecture 23](https://www.youtube.com/watch?v=8HG6ma-CmBo), [Lecture 24](https://www.youtube.com/watch?v=VhTrcHW_6VY), [Lecture 25](https://www.youtube.com/watch?v=o5yk9fgOfT4)), and its split of topics is not the same as these lessons, so use the neighbouring lectures too.
```

## 21.1 Introduction

Centrifugal compressors; also known as turbo-compressors belong to the roto-dynamic type of compressors. In these compressors the required pressure rise takes place due to the continuous conversion of angular momentum imparted to the refrigerant vapour by a high-speed impeller into static pressure. Unlike reciprocating compressors, centrifugal compressors are steady-flow devices hence they are subjected to less vibration and noise.

Figure 21.1 shows the working principle of a centrifugal compressor. As shown in the figure, low-pressure refrigerant enters the compressor through the eye of the impeller (1). The impeller (2) consists of a number of blades, which form flow passages (3) for refrigerant. From the eye, the refrigerant enters the flow passages formed by the impeller blades, which rotate at very high speed. As the refrigerant flows through the blade passages towards the tip of the impeller, it gains momentum and its static pressure also increases. From the tip of the impeller, the refrigerant flows into a stationary diffuser (4). In the diffuser, the refrigerant is decelerated and as a result the dynamic pressure drop is converted into static pressure rise, thus increasing the static pressure further. The vapour from the diffuser enters the volute casing (5) where further conversion of velocity into static pressure takes place due to the divergent shape of the volute. Finally, the pressurized refrigerant leaves the compressor from the volute casing (6).

The gain in momentum is due to the transfer of momentum from the high-speed impeller blades to the refrigerant confined between the blade passages. The increase in static pressure is due to the self-compression caused by the centrifugal action. This is analogous to the gravitational effect, which causes the fluid at a higher level to press the fluid below it due to gravity (or its weight). The static pressure produced in the impeller is equal to the static head, which would be produced by an equivalent gravitational column. If we assume the impeller blades to be radial and the inlet diameter of the impeller to be small, then the static head, h developed in the impeller passage for a single stage is given by:

<figure class="fig eq" id="eq-21-03-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-03-01.png" alt="Equation: V2 h= (21.1) g" loading="lazy"></figure>

where h = static head developed, m

<figure class="fig eq" id="eq-21-03-02"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-03-02.png" alt="Equation: V = peripheral velocity of the impeller wheel or tip speed, m/s g = acceleration due to gravity, m/s2" loading="lazy"></figure>

Hence increase in total pressure, ΔP as the refrigerant flows through the passage is given by:

<figure class="fig eq" id="eq-21-03-03"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-03-03.png" alt="Equation: ΔP=ρgh=ρV2 (21.2)" loading="lazy"></figure>

<figure class="fig" id="fig-21-01">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-01.png" alt="Figure" loading="lazy">
</figure>

1: Refrigerant inlet (eye); 2: Impeller; 3: Refrigerant passages 4: Vaneless diffuser; 5: Volute casing; 6: Refrigerant discharge

Thus it can be seen that for a given refrigerant with a fixed density, the pressure rise depends only on the peripheral velocity or tip speed of the blade. The tip speed of the blade is proportional to the rotational speed (RPM) of the impeller and the impeller diameter. The maximum permissible tip speed is limited by the strength of the structural materials of the blade (usually made of high speed chrome-nickel steel) and the sonic velocity of the refrigerant. Under these limitations, the maximum achievable pressure rise (hence maximum achievable temperature lift) of single stage centrifugal compressor is limited for a given refrigerant. Hence, multistage centrifugal compressors are used for large temperature lift applications. In multistage centrifugal compressors, the discharge of the lower stage compressor is fed to the inlet of the next stage compressor and so on. In multistage centrifugal compressors, the impeller diameter of all stages remains same, but the width of the impeller becomes progressively narrower in the direction of flow as refrigerant density increases progressively.

The blades of the compressor or either forward curved or backward curved or radial. Backward curved blades were used in the older compressors, whereas the modern centrifugal compressors use mostly radial blades.

The stationary diffuser can be vaned or vaneless. As the name implies, in vaned diffuser vanes are used in the diffuser to form flow passages. The vanes can be fixed or adjustable. Vaned diffusers are compact compared to the vaneless diffusers and are commonly used for high discharge pressure applications. However, the presence of vanes in the diffusers can give rise to shocks, as the refrigerant velocities at the tip of the impeller blade could reach sonic velocities in large, high-speed centrifugal compressors. In vaneless diffusers the velocity of refrigerant in the diffuser decreases and static pressure increases as the radius increases. As a result, for a required pressure rise, the required size of the vaneless diffuser could be large compared to vaned diffuser. However, the problem of shock due to supersonic velocities at the tip does not arise with vaneless diffusers as the velocity can be diffused smoothly.

Generally adjustable guide vanes or pre-rotation vanes are added at the inlet (eye) of the impeller for capacity control.

## 21.2 Analysis of centrifugal compressors

Applying energy balance to the compressor (Fig.24.2), we obtain from steady flow energy equation:

<figure class="fig eq" id="eq-21-05-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-05-01.png" alt="Equation: −Q +m(hi + Vi2 +gZi)=− Wc +m(he + Ve2 +gZe) (21.3) 2 2" loading="lazy"></figure>

where Q = heat transfer rate from the compressor

<figure class="fig eq" id="eq-21-05-02"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-05-02.png" alt="Equation: W = work transfer rate to the compressor m = mass flow rate of the refrigerant Vi,Ve = Inlet and outlet velocities of the refrigerant" loading="lazy"></figure>

Z<sub>i</sub>,Z<sub>e</sub> = Height above a datum in gravitational force field at inlet and outlet

Neglecting changes in kinetic and potential energy, the above equation becomes:

<figure class="fig eq" id="eq-21-05-03"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-05-03.png" alt="Equation: −Q +mhi =− Wc +mhe (21.4)" loading="lazy"></figure>

In a centrifugal compressor, the heat transfer rate Q is normally negligible (as the area available for heat transfer is small) compared to the other energy terms, hence the rate of compressor work input for adiabatic compression is given by:

<figure class="fig eq" id="eq-21-05-04"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-05-04.png" alt="Equation: Wc =m(he −hi) (21.5)" loading="lazy"></figure>

The above equation is valid for both reversible as well as irreversible adiabatic compression, provided the actual enthalpy is used at the exit in case of irreversible compression. In case of reversible, adiabatic compression, the power input to the compressor is given by:

<figure class="fig eq" id="eq-21-05-05"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-05-05.png" alt="Equation: Wc,isen =m(he −hi)isen (21.6)" loading="lazy"></figure>

then using the thermodynamic relation, Tds=dh–vdp; the isentropic work of compression is given by:

<figure class="fig eq" id="eq-21-06-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-06-01.png" alt="Equation: Pe wc,isen =(he −hi)isen = ∫vdp isen (21.7) Pi" loading="lazy"></figure>

Thus the expression for reversible, isentropic work of compression is same for both reciprocating as well as centrifugal compressors. However, the basic difference between actual reciprocating compressors and actual centrifugal compressors lies in the source of irreversibility.

<figure class="fig" id="fig-21-02">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-02.png" alt="Fig.21.2. Energy balance across a compressor" loading="lazy">
<figcaption>Fig.21.2. Energy balance across a compressor</figcaption>
</figure>

In case of reciprocating compressors, the irreversibility is mainly due to heat transfer and pressure drops across valves and connecting pipelines. However, in case of centrifugal compressors, since the refrigerant has to flow at very high velocities through the impeller blade passages for a finite pressure rise, the major source of irreversibility is due to the viscous shear stresses at the interface between the refrigerant and the impeller blade surface.

In reciprocating compressors, the work is required to overcome the normal forces acting against the piston, while in centrifugal compressors, work is required to overcome both normal pressure forces as well as viscous shear forces. The specific work is higher than the area of P-v diagram in case of centrifugal compressors due to irreversibilities and also due to the continuous increase of specific volume of refrigerant due to fluid friction.

To account for the irreversibilities in centrifugal compressors, a polytropic efficiency η<sub>pol</sub> is defined. It is given by:

<figure class="fig eq" id="eq-21-07-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-07-01.png" alt="Equation: Pe ηpol = wpol = P∫ivdp (21.8) wact (he −hi)" loading="lazy"></figure>

where w<sub>pol</sub> and w<sub>act</sub> are the polytropic and actual works of compression, respectively.

The polytropic work of compression is usually obtained by the expression:

<figure class="fig eq" id="eq-21-07-02"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-07-02.png" alt="Equation: ⎡ n−1 ⎤ Pe ⎛ n ⎞ ⎢⎛Pe⎞ n ⎥ wpol = P∫ivdP=f⎜⎝n−1⎟⎠Pivi⎢⎢⎣⎜⎝ Pi ⎟⎠ −1⎥⎥⎦ (21.9)" loading="lazy"></figure>

where n is the index of compression, f is a correction factor which takes into account the variation of n during compression. Normally the value of f is close to 1 (from 1.00 to 1.02), hence it may be neglected in calculations, without significant errors.

If the refrigerant vapour is assumed to behave as an ideal gas, then it can be shown that the polytropic efficiency is equal to:

<figure class="fig eq" id="eq-21-07-03"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-07-03.png" alt="Equation: ⎛ n ⎞⎛ γ −1⎞ ηpol =⎜⎝n−1⎟⎠⎜⎜⎝ γ ⎟⎟⎠ (21.10)" loading="lazy"></figure>

where γ = specific heat ratio, cp/cv (assumed to be constant).

Though refrigerant vapours do not strictly behave as ideal gases, the above simple equation is often used to obtain the polytropic efficiency of the centrifugal compressors by replacing γ by isentropic index of compression, k, i.e., for actual refrigerants the polytropic efficiency is estimated from the equation:

<figure class="fig eq" id="eq-21-07-04"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-07-04.png" alt="Equation: ⎛ n ⎞⎛k −1⎞ ηpol =⎜ ⎟⎜ ⎟ (21.11) ⎝n−1⎠⎝ k ⎠" loading="lazy"></figure>

For actual centrifugal compressors, the polytropic efficiency is found to lie in the range of 0.7 to 0.85. The index of compression n is obtained from actual measurements of pressures and specific volumes at the inlet and exit of the compressor and then using the equation Pv<sup>n</sup> = constant. This procedure usually gives fairly accurate results for refrigerants made of simple molecules such as water, ammonia. The deviation between actual efficiency and polytropic efficiency evaluated using the above equations can be significant in case of heavier molecules such as R 22, R 134a.

When the refrigerant velocities are high, then the change in kinetic energy across the compressor can be considerable. In such cases, these terms have to be included in the steady flow energy equation. If the heat transfer rate is negligible and change in kinetic energy is considerable, then the rate of work input to the compressor is given by:

<figure class="fig eq" id="eq-21-08-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-08-01.png" alt="Equation: Wc =m(ht,e −ht,i) (21.12)" loading="lazy"></figure>

where h<sub>t,e</sub> and h<sub>t,i</sub> are the total or stagnation enthalpies at the exit and inlet to the compressor, respectively. The stagnation enthalpy of the refrigerant h<sub>t</sub> is given by:

<figure class="fig eq" id="eq-21-08-02"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-08-02.png" alt="Equation: V2 ht =h+ (21.13) 2" loading="lazy"></figure>

where h is the specific enthalpy of the refrigerant and V is its velocity. Similar to stagnation enthalpy, one can also define stagnation temperature and stagnation pressure. The stagnation pressure P<sub>t</sub> is defined as the pressure developed as the refrigerant is decelerated reversibly and adiabatically from velocity V to rest. Then from energy balance,

<figure class="fig eq" id="eq-21-08-03"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-08-03.png" alt="Equation: Pt V2 ∫vdp isen =ht −h= (21.14) P 2" loading="lazy"></figure>

Stagnation pressure and temperature of moving fluids can be measured by pressure and temperature sensors moving with the fluid at the same velocity.

For an ideal gas:

<figure class="fig eq" id="eq-21-08-04"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-08-04.png" alt="Equation: V2 (ht −h)= =Cp(Tt −T) (21.15) 2" loading="lazy"></figure>

where T<sub>t</sub> is the total or stagnation temperature given by:

<figure class="fig eq" id="eq-21-08-05"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-08-05.png" alt="Equation: V2 Tt = T + (21.16) 2Cp" loading="lazy"></figure>

where T is the static temperature and Cp is the specific heat at constant pressure.

For an incompressible fluid (density ≈ constant):

<figure class="fig eq" id="eq-21-09-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-09-01.png" alt="Equation: Pt V2 ∫vdp isen = ≈v(Pt −P) (21.17) P 2" loading="lazy"></figure>

hence the stagnation pressure of an incompressible fluid is given by:

<figure class="fig eq" id="eq-21-09-02"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-09-02.png" alt="Equation: 1 V2 Pt =P+ (21.18) 2 v" loading="lazy"></figure>

## 21.3 Selection of impeller speed and impeller diameter

As the refrigerant vapour flows from the suction flange to the inlet to the impeller, its stagnation enthalpy remains constant as no work is done during this section. However, the velocity of the refrigerant may increase due to reduction in flow area. Depending upon the presence or absence of inlet guide vanes in the eye of the impeller, the refrigerant enters the impeller with a pre-rotation or axially. Then the direction of the refrigerant changes by 90° as it enters the flow passages between the impeller blades from the inlet. As the refrigerant flows through the blade passages its stagnation enthalpy rises as work of compression is supplied to the refrigerant through the impeller blades. Simultaneously its velocity and static pressure rise due to the momentum transfer and self-compression. However, the relative velocity between refrigerant and impeller blades usually reduces as the refrigerant flows towards the tip. From the tip of the impeller the refrigerant enters the diffuser, where its static pressure increases further due to deceleration, however, its total enthalpy remains constant as no energy transfer takes place to the refrigerant. From the diffuser the refrigerant enters the volute casing where further pressure rise takes place due to conversion of velocity into static pressure, while the total enthalpy remains constant as no energy is added to the refrigerant in the volute casing. Thus the total enthalpy of the refrigerant remains constant everywhere except across the impeller. To establish a relation between the power input and the impeller speed and diameter, it is essential to find the torque required to rotate the impeller. This calls for application of conservation of angular momentum equation to the refrigerant across the impeller.

Figure 21.3 shows the velocity diagram at the outlet of the impeller. The torque required to rotate the impeller is equal to the rate of change of the angular momentum of the refrigerant. Assuming the refrigerant to enter the impeller blade passage radially with no tangential component at inlet, the torque τ is given by:

<figure class="fig eq" id="eq-21-09-03"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-09-03.png" alt="Equation: τ=mr2Vt,2 (21.19)" loading="lazy"></figure>

where m is the mass flow rate of the refrigerant, r<sub>2</sub> is the outer radius of the impeller blade and V<sub>t,2</sub> is the tangential component of the absolute refrigerant velocity V<sub>2</sub> at impeller exit. The power input to the impeller W is given by:

<figure class="fig eq" id="eq-21-10-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-10-01.png" alt="Equation: P=τ.ω=mr2ωVt,2 =mu2Vt,2 (21.20)" loading="lazy"></figure>

where u<sub>2</sub> is the tip speed of the impeller blade = ω.r<sub>2</sub>. ω is the rotational speed in radians/s and r<sub>2</sub> is the impeller blade radius.

<figure class="fig" id="fig-21-03">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-03.png" alt="Fig.21.3: Velocity diagram at the outlet of the impeller of a centrifugal compressor" loading="lazy">
<figcaption>Fig.21.3: Velocity diagram at the outlet of the impeller of a centrifugal compressor</figcaption>
</figure>

<figure class="fig" id="fig-21-04">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-04.png" alt="Figure" loading="lazy">
</figure>

<figure class="fig eq" id="eq-21-10-02"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-10-02.png" alt="Equation: Vr,2 = Relative velocity of fluid w.r.t to the impeller Vt,2 = Tangential component of V2 Vn,2 = Normal component of V2" loading="lazy"></figure>

## 21.3 Velocity diagram at the outlet of the impeller of a centrifugal compressor The velocity diagram also shows the normal component of refrigerant velocity, V<sub>n,2</sub> at the impeller outlet. The volume flow rate from the impeller is proportional to the normal component of velocity. From the velocity diagram the tangential component V<sub>t,2</sub> can be written in terms of the tip speed u<sub>2</sub>, normal component V<sub>n,2</sub> and the outlet blade angle β as

<figure class="fig eq" id="eq-21-11-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-11-01.png" alt="Equation: ⎛ Vn,2 cotβ⎞ Vt,2 = u2 − Vn,2 cotβ=u2⎜⎜⎝1− u2 ⎟⎟⎠ (21.21)" loading="lazy"></figure>

Hence the power input to the impeller, W is given by:

<figure class="fig eq" id="eq-21-11-02"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-11-02.png" alt="Equation: W=mu2Vt,2 =mu22⎛⎜⎜⎝1− Vn,2uc2otβ⎞⎟⎟⎠ (21.22)" loading="lazy"></figure>

Thus the power input to the compressor depends on the blade angle β. The blade angle will be less than 90° for backward curved blade, equal to 90° for radial blades and greater than 90° for forward curved blade. Thus for a given impeller tip speed, the power input increases with the blade angle β.

If the blades are radial, then the power input is given by:

<figure class="fig eq" id="eq-21-11-03"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-11-03.png" alt="Equation: W= mu22⎛⎜⎜⎝1− Vn,2uc2otβ⎞⎟⎟⎠=mu22; for β=90o (21.23)" loading="lazy"></figure>

If the compression process is reversible and adiabatic, then power input can also be written as:

<figure class="fig eq" id="eq-21-11-04"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-11-04.png" alt="Equation: Pe Wc,isen = m(he −hi)isen =m ∫vdp isen (21.24) Pi" loading="lazy"></figure>

Comparing the above two equations:

<figure class="fig eq" id="eq-21-11-05"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-11-05.png" alt="Equation: Pe (he −hi)isen = ∫vdP isen = u22 =(ωr2)2 (21.25) Pi" loading="lazy"></figure>

The above equation can also be written as:

<figure class="fig eq" id="eq-21-11-06"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-11-06.png" alt="Equation: ⎡ k−1 ⎤ PP∫eivdP isen = ⎛⎜⎝kk−1⎞⎟⎠Pivi⎢⎢⎢⎣⎛⎜⎝PPei ⎞⎟⎠ k −1⎥⎥⎥⎦ = (ωr2)2 (21.26)" loading="lazy"></figure>

Thus from the above equation, the pressure ratio, r<sub>p</sub> = (Pe/Pi) can be written as:

<figure class="fig eq" id="eq-21-11-07"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-11-07.png" alt="Equation: k rp =⎛⎜⎝PPei ⎞⎟⎠ = ⎡⎢⎣1+⎛⎜⎝kk−1⎞⎟⎠⎛⎜⎝P1ivi⎞⎟⎠(ωr2)2⎤⎥⎦k−1 (21.27)" loading="lazy"></figure>

Thus it can be seen from the above expression that for a given refrigerant at a given suction conditions (i.e., fixed k, Pi and vi), pressure ratio is proportional to the rotational speed of the compressor and the impeller blade diameter. Hence, larger the required temperature lift (i.e., larger pressure ratio) larger should be the rotational speed and/or impeller diameter.

Generally from material strength considerations the tip speed, u<sub>2</sub> (=ωr<sub>2</sub>) is limited to about 300 m/s. This puts an upper limit on the temperature lift with a single stage centrifugal compressor. Hence, for larger temperature lifts require multi-stage compression. For a given impeller rotational speed and impeller diameter, the pressure rise also depends on the type of the refrigerant used.

For example, for a single stage saturated cycle operating between an evaporator temperature of 0 °C and a condensing temperature of 32 °C, the required tip speed [V<sub>t,2</sub> = (he-hi)<sub>isen</sub><sup>1/2</sup>) will be 145.6 m/s in case of R134a and 386 m/s in case of ammonia. If the impeller rotates at 50 rps, then the required impeller radius would be 0.4635m in case of R 134a and 1.229m in case of ammonia. In general smaller tip speeds and impeller size could be obtained with higher normal boiling point refrigerants. This is the reason behind the wide spread use of R 11 (NBP = 23.7 °C) in centrifugal compressors prior to its ban.

Similar type of analyses can be carried out for other types of blades (i.e., forward or backward) and also with a pre-rotation at impeller inlet (i.e., V<sub>t,1</sub> ≠ 0). However, the actual analyses can be quite complicated if one includes the pre-rotation guide vanes, slip between the refrigerant and impeller blades etc.

In actual compressors, the angle at which fluid leaves the impeller β’ will be different from the blade angle β. This is attributed to the internal circulation of refrigerant in the flow passages between the impeller blades. As the refrigerant flows outwards along a rotating radius, a pressure gradient is developed across the flow passage due to the Coriolis component of acceleration. Due to this pressure difference, eddies form in the flow channels as shown in Fig.21.4. As shown, these eddies rotate in a direction opposite to that of the impeller, as a result the actual angle β’ at which the refrigerant leaves the impeller will be less than the blade angle β. Due to this, the tangential component of velocity V<sub>t,2</sub> reduces, which in turn reduces the pressure rise and also the volumetric flow rate of refrigerant. The ratio of actual tangential velocity component (V<sub>t,act</sub>) to the tangential component without eddy formation (V<sub>t,2</sub>) is known as slip factor. The slip factor can be increased by increasing the number of blades (i.e., by decreasing the area of individual flow passages), however, after a certain number of blades, the efficiency drops due increased frictional losses. Hence, the number of blades are normally optimized considering the slip factor and frictional losses.

<figure class="fig" id="fig-21-05">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-05.png" alt="Fig.21.4: Formation of eddies in a backward curved centrifugal compressor" loading="lazy">
<figcaption>Fig.21.4: Formation of eddies in a backward curved centrifugal compressor</figcaption>
</figure>

## 21.4 Refrigerant capacity of centrifugal compressors

The refrigerant capacity of a centrifugal compressor depends primarily on the tip speed and width of the impeller. For a given set of condenser and evaporator temperatures the required pressure rise across the compressor remains same for all capacities, large and small. Since the pressure rise depends on the impeller diameter, number of impellers and rotational speed of the impeller, these parameters must remain same for all compressors of all capacities operating between the same condenser and evaporator temperatures.

The mass flow rate through a centrifugal compressor can be written as:

<figure class="fig eq" id="eq-21-13-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-13-01.png" alt="Equation: Vn,2Af,p m= (21.28) v2" loading="lazy"></figure>

where V<sub>n,2</sub> = Normal component of velocity at the exit

<figure class="fig eq" id="eq-21-13-02"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-13-02.png" alt="Equation: Af,p = Flow area at the periphery v2 = Specific volume of the refrigerant at the periphery" loading="lazy"></figure>

For a given blade diameter, the flow area at the periphery depends on the number of blades and the width of the blade. If the number of blades is fixed, then the flow area depends only on the width of the impeller.

Hence, one way to design the compressors for different refrigerant capacities is by controlling the width of the impeller (Fig.21.5). To design the compressor for smaller refrigerant capacity, one has to reduce the width of the impeller. However, as the width of the impeller is reduced frictional losses between the refrigerant and impeller blades increase leading to lower efficiency. Of course another alternative is to reduce both diameter and width of the impeller simultaneously, thereby the frictional losses can be reduced. However, since this reduces the pressure rise across a single impeller, one has to increase the number of stages, which leads to higher manufacturing costs. This puts a lower limit on the refrigerant capacity of centrifugal compressors. In practice, the lower volumetric flow rate is limited to about 0.7 m<sup>3</sup>/s and the minimum refrigeration capacities are around 300 kW for air conditioning applications. Since the compressor works more efficiently at higher volumetric flow rates, refrigerants having lower densities (i.e., higher normal boiling points) such as R 11, water are ideal refrigerants for centrifugal compressors. However, centrifugal compressors in larger capacities are available for a wide range of refrigerants, both synthetic

<figure class="fig" id="fig-21-06">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-06.png" alt="Fig.21.5: Impeller of a centrifugal compressor with width w" loading="lazy">
<figcaption>Fig.21.5: Impeller of a centrifugal compressor with width w</figcaption>
</figure>

## 21.5 Capacity control

The capacity of a centrifugal compressor is normally controlled by adjusting inlet guide vanes (pre-rotation vanes). Adjusting the inlet guide vanes provide a swirl at the impeller inlet and thereby introduces a tangential velocity at the inlet to the impeller, which gives rise to different refrigerant flow rates. Figure 21.6 shows the performance of the compressor at different settings of the inlet guide vanes. Use of inlet guide vanes for capacity control is an efficient method as long as the angle of rotation is high, i.e., the vanes are near the fully open condition. When the angle is reduced very much, then this method becomes inefficient as the inlet guide vanes then act as throttling devices.

<figure class="fig" id="fig-21-07">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-07.png" alt="Fig.21.6: Effect of angle of pre-rotation vanes on capacity of a centrifugal compressor" loading="lazy">
<figcaption>Fig.21.6: Effect of angle of pre-rotation vanes on capacity of a centrifugal compressor</figcaption>
</figure>

In addition to the inlet guide vanes, the capacity control is also possible by adjusting the width of a vaneless diffuser or by adjusting the guide vanes of vaned diffusers. Using a combination of the inlet guide vanes and diffuser, the capacities can be varied from 10 percent to 100 percent of full load capacity.

Capacity can also be controlled by varying the compressor speed using gear drives. For the same pressure rise, operating at lower speeds reduces the flow rate, thereby reducing the refrigeration capacity.

## 21.6 Performance aspects of centrifugal compressor

Figure 21.7 shows the pressure-volume characteristics of a centrifugal compressor running at certain speed. As shown in the figure, the relation between pressure and volume is a straight line in the absence of any losses. However, in actual compressors losses occur due to eddy formation in the flow passages, frictional losses and shock losses at the inlet to the impeller. As a result the net head developed reduces as shown in the figure. The entry losses are due to change of direction of refrigerant at the inlet and also due to pre-rotation. These losses can be controlled to some extent using the inlet guide vanes. Due to these losses the net performance curve falls below the ideal characteristic curve without losses, and it also shows an optimum point. The optimum point at which the losses are minimum is selected as the design point for the compressor.

<figure class="fig" id="fig-21-08">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-08.png" alt="Fig.21.7: Pressure-volume characteristics of a centrifugal compressor running at certain speed" loading="lazy">
<figcaption>Fig.21.7: Pressure-volume characteristics of a centrifugal compressor running at certain speed</figcaption>
</figure>

Surging:

A centrifugal compressor is designed to operate between a given evaporator and condenser pressures. Due to variations either in the heat sink or refrigerated space, the actual evaporator and condenser pressures can be different from their design values. For example, the condenser pressure may increase if the heat sink temperature increases or the cooling water flow rate reduces. If the resulting pressure difference exceeds the design pressure difference of the compressor, then refrigerant flow reduces and finally stops. Further increase in condenser pressure causes a reverse flow of refrigerant from condenser to evaporator through the compressor. As a result the evaporator pressure increases, the pressure difference reduces and the compressor once again starts pumping the refrigerant in the normal direction. Once the refrigerant starts flowing in the normal direction, the pressure difference increases and again the reversal of flow takes place, as the pressure at the exit of compressor is less than the condenser pressure. This oscillation of refrigerant flow and the resulting rapid variation in pressure difference gives rise to the phenomenon called “surging”. Surging produces noise and imposes severe stresses on the bearings of the compressor and motor, ultimately leading to their damage. Hence, continuous surging is highly undesirable, even though it may be tolerated if it occurs occasionally. Surging is most likely to occur when the refrigeration load is low (i.e. evaporator pressure is low) and/or the condensing temperature is high. In some centrifugal compressors, surging is taken care of by bypassing a part of the refrigerant from the discharge side to the evaporator, thereby increasing the load artificially. Thus a centrifugal compressor cannot pump the refrigerant when the condensing pressure exceeds a certain value and/or when the evaporator pressure falls below a certain point. This is unlike reciprocating compressors, which continue to pump refrigerant, albeit at lower flow rates when the condenser temperature increases and/or the evaporator pressure falls.

Figures 21.8(a) and (b) show the effect of condensing and evaporating temperatures on the performance of centrifugal compressors and reciprocating compressors. It can be seen from these figures that beyond a certain condenser pressure and below a certain evaporator pressure, the refrigerant capacity of centrifugal compressor decreases rapidly unlike reciprocating compressors where the capacity drop under these conditions is more gradual. However, one advantage with centrifugal compressor is that when operated away from the surge point, the reduction in evaporator temperature with refrigeration load is smaller compared to the reciprocating compressor. This implies that the evaporator temperature of the refrigeration system using a centrifugal compressor remains almost constant over wide variation of refrigeration loads.

Figure 21.9 shows the effect of condensing temperature on power input for both reciprocating as well as centrifugal compressors at a particular evaporator temperature and compressor speed. It can be seen that while the power input increases with condensing temperature for a reciprocating compressor, it decreases with condensing temperature for a centrifugal compressor. This is due to the rapid drop in refrigerant mass flow rate of centrifugal compressor with condensing temperature. This characteristic implies that the problem of compressor overloading at high condensing temperatures does not exist in case of centrifugal compressors.

<figure class="fig" id="fig-21-09">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-09.png" alt="Fig.21.8(a) and (b): Effects of condensing and evaporator temperatures on the performance of reciprocating and centrifugal compressors" loading="lazy">
<figcaption>Fig.21.8(a) and (b): Effects of condensing and evaporator temperatures on the performance of reciprocating and centrifugal compressors</figcaption>
</figure>

Load


<figure class="fig" id="fig-21-10">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-10.png" alt="Fig.21.9: Effect of condensing temperature on power input for both reciprocating as well as centrifugal compressorVse arst iao np a1r tMicEu,la IrIT e vKahpaoraragtpour r 18 temperature and compressor speed" loading="lazy">
<figcaption>Fig.21.9: Effect of condensing temperature on power input for both reciprocating as well as centrifugal compressorVse arst iao np a1r tMicEu,la IrIT e vKahpaoraragtpour r 18 temperature and compressor speed</figcaption>
</figure>

Figure 21.10 shows the effect of compressor speed on the performance of reciprocating and centrifugal compressors. It can be seen from the figure that the performance of centrifugal compressor is more sensitive to compressor speed compared to reciprocating compressors.

<figure class="fig" id="fig-21-11">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-11.png" alt="Fig. 21.10: Effect of compressor speed on the performance of reciprocating and centrifugal compressors at a given condensing and evaporator temperatures" loading="lazy">
<figcaption>Fig. 21.10: Effect of compressor speed on the performance of reciprocating and centrifugal compressors at a given condensing and evaporator temperatures</figcaption>
</figure>

% Q<sub>e</sub>


Figure 21.11 shows the performance characteristics of a centrifugal compressor with backward curved blades. The figure shows the performance at various iso-efficiency values and at different speeds. Such figures are very useful as by using these one can find out, for example the efficiency, flow rate at a given pressure ratio and compressor speed or vice versa. Figure 21.12 shows the sectional view of an actual centrifugal compressor.

<figure class="fig" id="fig-21-12">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-12.png" alt="Fig. 21.11: Performance characteristics of a centrifugal compressor with backward" loading="lazy">
<figcaption>Fig. 21.11: Performance characteristics of a centrifugal compressor with backward</figcaption>
</figure>

<figure class="fig" id="fig-21-13">
<img src="content/class-hvac/general/rac-iitkgp/ch-21/fig-21-13.png" alt="Fig.21.12: Sectional view of a commercial, single-stage centrifugal compressor" loading="lazy">
<figcaption>Fig.21.12: Sectional view of a commercial, single-stage centrifugal compressor</figcaption>
</figure>

## 21.7 Commercial refrigeration systems with centrifugal compressors

Commercially centrifugal compressors are available for a wide variety of refrigeration and air conditioning applications with a wide variety of refrigerants. These machines are available for the following ranges:

Evaporator temperatures : -100 °C to +10 °C Evaporator pressures : 14 kPa to 700 kPa Discharge pressure : upto 2000 kPa Rotational speeds : 1800 to 90,000 RPM Refrigeration capacity : 300 kW to 30000 kW

As mentioned before, on the lower side the capacity is limited by the impeller width and tip speeds and on the higher side the capacity is limited by the physical size (currently the maximum impeller diameter is around 2 m).

Since the performance of centrifugal compressor is more sensitive to evaporator and condensing temperatures compared to a reciprocating compressor, it is essential to reduce the pressure drops when a centrifugal compressor is used in commercial systems. Commercial refrigeration systems using centrifugal compressors normally incorporate flash intercoolers to improve the system performance. Since the compressor is normally multi-staged, use of flash intercooler is relatively easy in case of centrifugal compressors.

Centrifugal compressors are normally lubricated using an oil pump (force feed) which can be driven either directly by the compressor rotor or by an external motor. The lubrication system consists of the oil pump, oil reservoir and an oil cooler. The components requiring lubrication are the main bearings, a thrust bearing (for the balancing disc) and the shaft seals. Compared to reciprocating compressors, the lubrication for centrifugal compressors is simplified as very little lubricating oil comes in direct contact with the refrigerant. Normally labyrinth type oil seals are used on the rotor shaft to minimize the leakage of lubricating oil to the refrigerant side. Sometimes oil heaters may be required to avoid excessive dilution of lubricating oil during the plant shutdown.

Commercially both hermetic as well as open type centrifugal compressors are available. Open type compressors are driven by electric motors, internal combustion engines (using a wide variety of fuels) or even steam turbines.

## Questions and answers

1. Which of the following statements concerning centrifugal compressors are true?

a) Centrifugal compressors are subjected to less vibration and noise as they rotate at very high speeds

b) Pressure rise in centrifugal compressor is due to the continuous conversion of angular momentum into static pressure

c) The stagnation enthalpy of refrigerant vapour remains constant everywhere, except across the impeller blades

d) Conversion of dynamic pressure into static pressure takes place in the volute casing due to its convergent shape

**Ans.** : b) and c)

2. Which of the following statements concerning centrifugal compressors are true?

a) Centrifugal compressors with vaneless diffusers are compact compared to vaned diffusers

b) In multi-stage centrifugal compressors, the width of the blades reduces progressively in the direction of flow

c) In multi-stage centrifugal compressors, the width of the blades increases progressively in the direction of flow

d) Multi-staging in centrifugal compressors is commonly used for high refrigerant capacity applications

**Ans.** : b)

3. The polytropic efficiency of a centrifugal compressor is found to be 0.85. The isentropic index of compression of the refrigerant, which behaves as an ideal gas, is 1.17. The polytropic index of compression, n is then equal to:

a) 1.206

b) 0.829

c) 0.854

d) 1.141

**Ans.** : a)

4. Which of the following statements are true:

a) In reciprocating compressors, the irreversibility is mainly due to heat transfer and viscous shear stresses

b) In reciprocating compressors, the irreversibility is mainly due to heat transfer and pressure drops across valves and connecting pipelines

c) In centrifugal compressors, the irreversibility is mainly due to heat transfer and viscous shear stresses

d) In centrifugal compressors, the irreversibility is mainly due to viscous shear stresses

**Ans.** : b) and d)

5. Which of the following statements are true:

a) Due to slip, the actual pressure rise and volumetric flow rate of a centrifugal compressor is less than that of an ideal compressor

b) For a given impeller diameter, the slip factor decreases as the number of blades increases

c) For a given impeller diameter, the slip factor decreases as the number of blades decreases

d) For a given flow rate, the frictional losses decrease as the number of blades increase

**Ans.** : a) and c)

6. Which of the following statements are true:

a) The capacity of a centrifugal compressor can be controlled by using inlet guide vanes and by changing the width of the diffuser

b) Surging in centrifugal compressors takes place as evaporator and condenser pressures increase

c) Surging in centrifugal compressors takes place as evaporator pressure increases and condenser pressure decreases

d) Surging in centrifugal compressors takes place as evaporator pressure decreases and condenser pressure increases

**Ans.** : a) and d)

7. Which of the following statements are true:

a) When operated away from the surge point, the reduction in evaporator temperature with refrigeration load is smaller for centrifugal compressors compared to the reciprocating compressors

b) When operated away from the surge point, the reduction in evaporator temperature with refrigeration load is much larger compared to the reciprocating compressor

c) The problem of compressor motor overloading due to high condenser temperature does not take place in a centrifugal compressor

d) Compared to reciprocating compressor, the performance of centrifugal compressor is less sensitive to speed

**Ans.** : a) and c)

8. Saturated R134a vapour is compressed isentropically from –18 °C (P<sub>sat</sub>=144.6 kPa) to a pressure of 433.8 kPa in a single stage centrifugal compressor. Calculate the speed of the compressor at the tip of the impeller assuming that the vapour enters the impeller radially.

**Ans.** :

From the refrigerant property data, the enthalpy and entropy of ammonia vapour at the inlet to the impeller are 387.8 kJ/kg and 1.740 kJ/kg.K, respectively.

At an exit pressure of 433.8 kPa and an entropy of 1.740 kJ/kg.K (isentropic compression), the exit enthalpy of the vapour is found to be 410.4 kJ/kg.

For radial entry, the velocity of ammonia vapour at the tip of the impeller (u<sub>2</sub>) is given by:

<figure class="fig eq" id="eq-21-24-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-24-01.png" alt="Equation: u22 = (hexit-hinlet) = 410.4-387.8 = 22.6 kJ/kg = 22600 J/kg ⇒ u2 = 150.3 m/s (Ans.)" loading="lazy"></figure>

9. A 2-stage centrifugal compressor operating at 3000 RPM is to compress refrigerant R 134a from an evaporator temperature of 0 °C to a condensing temperature of 32 °C. If the impeller diameters of both stages have to be same, what is the diameter of the impeller? Assume the suction condition to be dry saturated, compression process to be isentropic, the impeller blades to be radial and refrigerant enters the impeller axially.

Given:

<figure class="fig eq" id="eq-21-25-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-25-01.png" alt="Equation: Refrigerant = R 134a Evaporator temperature = 0oC Condensing temperature = 32oC Inlet condition = Dry saturated Compression process = Isentropic (reversible, adiabatic) Number of stages = 2 Rotational" loading="lazy"></figure>

**Ans.** :

From refrigerant property data:

<figure class="fig eq" id="eq-21-25-02"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-25-02.png" alt="Equation: Enthalpy of refrigerant at compressor inlet, hi = 398.6 kJ/kg Enthalpy of refrigerant at compressor exit, he = 419.8 kJ/kg" loading="lazy"></figure>

Since the blades are radial with no tangential velocity component at inlet, the enthalpy rise across each stage,

<figure class="fig eq" id="eq-21-25-03"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-25-03.png" alt="Equation: Δh1 = Δh2 = u22 = Δhstage" loading="lazy"></figure>

⇒ enthalpy rise across the compressor, (h<sub>e</sub>-h<sub>i</sub>) = Δh<sub>1</sub>+Δh<sub>2</sub> = 2Δh<sub>stage</sub>

<figure class="fig eq" id="eq-21-25-04"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-25-04.png" alt="Equation: ⇒ Δhstage = (he-hi)/2 = (419.8-398.6)/2 = 10.6 kJ/kg ∴u2 = (Δhstage)1/2 = (10.6 X 1000)1/2 = 103 m/s u2 = ω.r2 ω = 2π X 3000/60 = 100π rad/s" loading="lazy"></figure>

∴r<sub>2</sub> = ∴u<sub>2</sub>/ω = 0.3279 m ⇒ impeller diameter = 2r<sub>2</sub> = 0.6558 m (Ans.)

10. A backward curved centrifugal compressor is to compress refrigerant R134a. The diameter of the impeller is 0.6 m and the blade angle is 60o. The peripheral area is 0.002 m2 and the flow coefficient (ratio of normal component of velocity to tip speed) is 0.5. If the pressure and temperature of refrigerant at the exit of the impeller are found to be 7.702 bar and 40 °C, find the specific work and power input to the compressor. The impeller rotates at 9000 RPM. The tangential component of velocity at the inlet to the impeller may be assumed to be negligible.

**Ans.** : Given:

<figure class="fig eq" id="eq-21-26-01"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-26-01.png" alt="Equation: Refrigerant : R134a Diameter of impeller = 0.6 m Blade angle, β = 60o Peripheral flow area,Af,p = 0.002 m2 Flow coefficient (Vn,2/u2) = 0.5 Impeller speed = 9000 RPM Exit pressure = 7.702 bar Exit tem" loading="lazy"></figure>

To find: Specific work input (w) and power input (W)

When the tangential component of velocity at the impeller inlet is negligible and the slip factor is unity, then the power input to the compressor is given by:

<figure class="fig eq" id="eq-21-26-02"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-26-02.png" alt="Equation: W=mu2Vt,2 =mu22⎛⎜⎜⎝1− Vn,2uc2otβ⎞⎟⎟⎠" loading="lazy"></figure>

The tip speed, u<sub>2</sub> is obtained from the RPM (N) and the impeller diameter (d) as:

<figure class="fig eq" id="eq-21-26-03"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-26-03.png" alt="Equation: u2 =2π(N/60)(d/2)=2π(9000/60)(0.6/2)=282.74m/s" loading="lazy"></figure>

Since the flow coefficient is given as 0.5, the normal component of velocity at the exit of the impeller, V<sub>n,2</sub> is given by:

<figure class="fig eq" id="eq-21-26-04"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-26-04.png" alt="Equation: Vn,2 =0.5u2 =141.37m/s" loading="lazy"></figure>

The mass flow rate of refrigerant is obtained from the normal component at the tip (V<sub>n,2</sub>), peripheral area (A<sub>f,p</sub>) and the specific volume of refrigerant at the exit (v<sub>2</sub>; obtained from exit pressure and temperature) as:

<figure class="fig eq" id="eq-21-26-05"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-26-05.png" alt="Equation: Vn,2Af,p 141.37X0.002 m= = =1.532kg/s v2 0.1846" loading="lazy"></figure>

Substituting the values of mass flow rate, tip velocity, normal component of velocity at the impeller exit and the blade angle in the expression for power input, we obtain:

<figure class="fig eq" id="eq-21-26-06"><img src="content/class-hvac/general/rac-iitkgp/ch-21/eq-21-26-06.png" alt="Equation: Power input to the compressor, W = 87117 W = 87.117 kW (Ans.) Specific work = W/m = 56.865 kJ/kg" loading="lazy"></figure>

---

*Source: NPTEL web course **Refrigeration and Air Conditioning**, IIT Kharagpur (Version 1 ME; course coordinators Prof. M. Ramgopal and Prof. R.C. Arora), Lesson 21. Licensed under [Creative Commons Attribution-ShareAlike](https://creativecommons.org/licenses/by-sa/4.0/); copyright held jointly by the Ministry of Education, Government of India and the IITs/IISc. Reproduced as published, with text reflowed for phones, figures and equations cropped from the lesson pages and tables retyped. [Course page](https://nptel.ac.in/courses/112105129?tab=lessons).*
