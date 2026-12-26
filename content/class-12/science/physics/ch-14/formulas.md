# Ch 14 · Semiconductor Electronics — formulas and key facts

## Bands and carriers

- Conductor: bands overlap. Insulator: $E_g>3$ eV (diamond 5.4 eV). Semiconductor: $E_g<3$ eV (Si 1.1 eV, Ge 0.7 eV).
- Same crystal, smaller gap down the group: C 5.4, Si 1.1, Ge 0.7, Sn 0 eV. Heating: metal $R$ rises, semiconductor $R$ falls.
- n-type: pentavalent donor (P, As, Sb), electrons majority. p-type: trivalent acceptor (B, Al, Ga, In), holes majority. Both electrically **neutral**.

:::formula Carriers
Intrinsic: $n_e=n_h=n_i$;   extrinsic: $n_en_h=n_i^2$;   $I=I_e+I_h$
:::

- Dopant atoms per m³ = atoms per m³ ÷ (1 in how many). Pentavalent: this is $n_e$. Trivalent: this is $n_h$.
- Donor level just below the conduction band; acceptor level just above the valence band.

## p-n junction and diode

- Diffusion → depletion layer (immobile ions) → barrier potential (Si ≈ 0.7 V, Ge ≈ 0.3 V); drift balances diffusion at equilibrium.
- Forward bias: barrier and depletion width decrease; current in mA (majority carriers). Reverse bias: both increase; µA current (minority carriers); breakdown at high $V$.

:::formula Barrier
No battery $V_0$;   forward $V_0-V$;   reverse $V_0+V$

Field in the depletion region $E=\dfrac{V_0}{d}$, from n to p
:::

- Threshold: Si 0.7 V, Ge 0.2 V. Ideal diode: a wire in forward bias, a break in reverse. Silicon diode in a circuit: subtract 0.7 V.

:::formula Diode and rectifiers
Dynamic resistance $r_d=\dfrac{\Delta V}{\Delta I}$<br>
Half-wave: output frequency $=f$ (50 Hz);   full-wave (centre-tap): output $2f$ (100 Hz)
:::

- Centre-tap rectifier: output peak = peak of **half** the secondary (minus 0.7 V for silicon).
- Capacitor filter smooths the ripple; it works when $R_LC$ is much longer than the time between peaks. $T$↑ → semiconductor conductivity ↑. Electrons are faster than holes ($\mu_e>\mu_h$).
- Not in boards: Zener diode, LED, photodiode, solar cell, transistors, logic gates.
