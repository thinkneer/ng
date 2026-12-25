# Ch 2 · Electrostatic Potential and Capacitance — formulas

## Potential

:::formula Potential and potential difference
$V=\dfrac{W_{\infty\to P}}{q}$ (V = J C⁻¹);   $V_B-V_A=-\displaystyle\int_A^B\vec E\cdot d\vec l$;   $E=-\dfrac{dV}{dr}$<br>
Point charge $V=\dfrac{kq}{r}$;   dipole $V=\dfrac{kp\cos\theta}{r^2}$ (0 on the equatorial line)
:::

- Charged shell or conductor of radius $R$: $V=kq/r$ outside, $V=kq/R$ (constant) inside.
- Zero-potential points on the line of $+q_1$ and $-q_2$, a distance $d$ apart ($q_1>q_2$): $\dfrac{q_1d}{q_1+q_2}$ and $\dfrac{q_1d}{q_1-q_2}$ from $q_1$.
- $E$ from a V–x graph = −slope.
- Equipotentials ⊥ field lines; no work along them; never intersect. $E$ points from high to low $V$.

## Potential energy

:::formula Potential energy
Two charges $U=\dfrac{kq_1q_2}{r_{12}}$; system: $U=\sum_\text{pairs}\dfrac{kq_iq_j}{r_{ij}}$<br>
Charge in an external field $U=qV$; two charges: $U=q_1V_1+q_2V_2+\dfrac{kq_1q_2}{r_{12}}$<br>
One electron volt: 1 eV $=1.6\times10^{-19}$ J<br>
Dipole in a uniform field $U=-\vec p\cdot\vec E=-pE\cos\theta$<br>
Work to rotate a dipole $\theta_1\to\theta_2$: $W=pE(\cos\theta_1-\cos\theta_2)$
:::

## Conductors and dielectrics

- Inside a conductor: $E=0$, $V$ constant, no net charge; excess charge on the surface; $E=\sigma/\varepsilon_0$ just outside, normal to the surface.
- Polar (H₂O, HCl) vs non-polar (O₂, H₂) molecules. $\vec P=\chi_e\varepsilon_0\vec E$, $K=1+\chi_e$, field inside a dielectric $E=E_0/K$, bound charge $\sigma_p=\sigma\left(1-\frac1K\right)$.
- Dielectric strength of air ≈ $3\times10^6$ V m⁻¹; largest charge on a sphere of radius $R$ in air: $Q=E_\text{max}R^2/k$.

## Capacitors

:::formula Capacitance
$C=\dfrac QV$ (farad);   parallel plate $C_0=\dfrac{\varepsilon_0A}{d}$, dielectric-filled $C=KC_0$<br>
Slab of thickness $t$: $C=\dfrac{\varepsilon_0A}{d-t\left(1-\frac1K\right)}$;   metal slab: $C=\dfrac{\varepsilon_0A}{d-t}$
:::

:::formula Combinations and energy
Series $\dfrac1C=\sum\dfrac1{C_i}$ (same $Q$);   parallel $C=\sum C_i$ (same $V$)<br>
Joined, like plates together: $V=\dfrac{C_1V_1+C_2V_2}{C_1+C_2}$, loss $\dfrac{C_1C_2}{2(C_1+C_2)}(V_1-V_2)^2$<br>
$U=\dfrac{Q^2}{2C}=\dfrac12CV^2=\dfrac12QV$;   $u=\dfrac12\varepsilon_0E^2$
:::

**Dielectric slab filling the gap:**
- **Battery connected ($V$ fixed):** $C$, $Q$, $U$ all × K; $V$, $E$ unchanged.
- **Battery removed ($Q$ fixed):** $C$ × K; $V$, $E$, $U$ all ÷ K; $Q$ unchanged.
