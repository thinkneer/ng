# Ch 3 · Fluid Flow — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Find the flow regime and friction loss of a pipe or tube from its fluid, size and speed.
2. Judge when roughness and pipe ageing matter, using Colebrook and the sublayer.
3. Work out a local loss from first principles and turn $K$ into $K_v$ or an equivalent length.
4. Read flow from a valve, Venturi, orifice or balancing valve.
5. Balance parallel branches and size a balancing valve.
6. Size a water-hammer surge and the safe closure time.
7. Check NPSH available against a pump's NPSH3.

## Must-know lines and definitions

- **No-slip condition:** fluid touching a wall moves with the wall.
- **Newtonian fluid:** shear stress proportional to the speed gradient.
- **Kinematic viscosity:** dynamic viscosity divided by density, m²/s.
- **Liquid viscosity with temperature:** falls; water at 35 °C is half as viscous as at 7 °C.
- **Gas viscosity with temperature:** rises.
- **Laminar pipe flow limit:** Reynolds number below about 2300.
- **Laminar friction factor:** 64 divided by Reynolds number; roughness plays no part.
- **Laminar centre-line speed:** twice the mean speed.
- **Colebrook equation:** fitted turbulent friction law joining smooth and fully rough pipe.
- **Viscous sublayer:** thin wall film where viscosity still rules in turbulent flow.
- **Hydraulically smooth pipe:** roughness buried inside the viscous sublayer.
- **Fully rough flow:** friction factor constant, so loss grows with speed squared.
- **New commercial steel roughness:** about 0.045 mm.
- **Sudden expansion loss:** kinetic energy of the speed difference, $\rho(V_1 - V_2)^2/2$.
- **Pipe exit into a tank:** loss coefficient 1, the whole velocity pressure.
- **Vena contracta:** narrowest neck of a jet just past a sharp edge.
- **Valve flow coefficient Kv:** water flow in m³/h at 1 bar drop.
- **Parallel branches:** share one pressure drop; flow splits as one over root R.
- **Reverse return:** first branch supplied is last returned, so paths are equal.
- **Water hammer wave speed:** speed of sound in the pipe, lower in soft pipe.
- **Critical closure time:** round trip 2L/a; faster closure gives the full surge.
- **Pump NPSH3 rating:** suction head above vapour pressure at which pump head falls 3 %.

## Key formulas

:::formula Laminar friction factor
$f = \dfrac{64}{Re}$
:::

:::formula Swamee–Jain
$f = \dfrac{0.25}{\left[\log_{10}\!\left(\dfrac{\varepsilon/D}{3.7} + \dfrac{5.74}{Re^{0.9}}\right)\right]^2}$
:::

:::formula Sudden-expansion loss
$\Delta p = \dfrac{\rho(V_1 - V_2)^2}{2}$
:::

:::formula Valve flow coefficient
$Q = K_v\sqrt{\Delta p/1\ \text{bar}}$
:::

:::formula Joukowsky rise
$\Delta p = \rho a \Delta V$
:::

:::formula NPSH available
$NPSH_a = \dfrac{p_s - p_v}{\rho g} + z_s - h_{f,s}$
:::

## Answer skeletons

:::skeleton Friction loss in any pipe
1. Properties at the real temperature: $\rho$, $\mu$ or $\nu$.
2. $V = Q/A$; $Re = VD/\nu$.
3. Laminar: $f = 64/Re$. Turbulent: Colebrook or Swamee–Jain with $\varepsilon/D$.
4. $\Delta p/L = (f/D)\rho V^2/2$; add $\sum K\rho V^2/2$.
5. Check: $Re$ regime, units, a typical 100–400 Pa/m for water mains.
:::

:::skeleton Water-hammer check
1. Wave speed $a$ from $K$, $\rho$, $D$, $E$, $e$.
2. Round trip $2L/a$; compare with closure time.
3. Fast: $\rho a \Delta V$. Slow: about $2\rho L V/t$.
4. Add to working pressure; compare with pipe rating.
:::

## Quick 1-mark facts (MCQ, A–R)

- DN200 water main, 1000 kW at 5.5 K: 1.34 m/s, $Re$ 1.9 × 10⁵.
- That main, new steel: 77 Pa/m; old corroded: 114 Pa/m.
- 40 % propylene glycol at −5 °C in a 15 mm tube at 0.8 m/s: $Re$ 780, laminar.
- Steel DN200 wave speed: about 1315 m/s; HDPE SDR 11: about 280 m/s.
- Instant stop from 1.34 m/s in steel: about 18 bar.
- Air at 50 °C: 9 % less dense than at 20 °C.

## Mark-losing traps

:::tip Dynamic or kinematic viscosity
$Re = \rho V D/\mu = VD/\nu$; never $\rho VD/\nu$.
:::

:::tip Roughness units
$\varepsilon$ in mm, $D$ in m: convert before $\varepsilon/D$.
:::

:::tip Which velocity for K
A sudden-expansion $K$ is on the upstream speed $V_1$.
:::

:::tip Kv pressure in bar
$Q = K_v\sqrt{\Delta p}$ takes $\Delta p$ in bar, not kPa.
:::

:::tip Gauge pressure in NPSH
NPSH uses absolute pressure on the surface.
:::
