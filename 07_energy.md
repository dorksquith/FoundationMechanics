---
jupytext:
  formats: md:myst
  text_representation:
    extension: .md
    format_name: myst
kernelspec:
  display_name: Python 3
  language: python
  name: python3
numbering:
  title: true
  headings: true
  equation: false
---

# Energy

Week 7 — Foundation Mechanics (F3207)

## Revision Notes

:::{card} Work

**Work** is done when a force moves an object through a displacement. Work is a **scalar** (not a vector) — a big advantage over working with forces directly.

The unit is the **joule**: $\mathsf{J \equiv N\,m \equiv kg\,m^2\,s^{-2}}$.

:::

::::{card} The work formula

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{W = \vec{F} \cdot \Delta\vec{s} = F\,\textsf{cos}\,\theta\;\Delta s}
$$

:::

$\mathsf{\theta}$ is the angle between the force and the displacement. Only the **component of force in the direction of motion** does work.

- If $\mathsf{\theta = 0^\circ}$: force and displacement are parallel — maximum positive work.
- If $\mathsf{\theta = 90^\circ}$: force perpendicular to displacement — **zero** work.
- If $\mathsf{\theta = 180^\circ}$: force opposes motion — negative work (e.g. friction).

If multiple forces act, the **net work** is $\mathsf{\sum W = F_{net}\,\textsf{cos}\,\theta\;\Delta s}$, where $\mathsf{F_{net}}$ is the magnitude of the net force and $\mathsf{\theta}$ is the angle between $\mathsf{\vec{F}_{net}}$ and $\mathsf{\Delta\vec{s}}$.

::::

::::{card} Kinetic energy

**Kinetic energy** is the energy an object has by virtue of its motion:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{KE = \dfrac{1}{2}mv^2}
$$

:::

The **work–energy theorem**: the net work done on an object equals the change in its kinetic energy:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{W = \Delta KE = KE_f - KE_i = \dfrac{1}{2}m(v^2 - u^2)}
$$

:::

Energy is a scalar and is not a vector — this makes calculations much easier than using forces and components.

::::

::::{card} Gravitational potential energy

**Gravitational potential energy** is stored energy due to position in a gravitational field:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{PE = mgh}
$$

:::

$\mathsf{h}$ is the height above a chosen reference level. Only **changes** in PE matter, so the reference level can be chosen freely.

::::

::::{card} Conservation of energy

For a system with only **conservative forces** (gravity, spring force) — no friction. A force is conservative if the work it does is independent of the path taken; only the start and end positions matter:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{KE + PE = \textsf{constant}}
$$

$$
\mathsf{\dfrac{1}{2}mv_i^2 + mgh_i = \dfrac{1}{2}mv_f^2 + mgh_f}
$$

:::

If non-conservative forces (friction) act, mechanical energy is not conserved — it is converted to heat. The energy removed equals the magnitude of the work done by friction:

$$
\mathsf{|\,W_{friction}\,| = \Delta(KE + PE)_{lost}}
$$

::::

::::{card} Power

**Power** is the rate of doing work:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{P = \dfrac{W}{t} = Fv}
$$

:::

The SI unit is the **watt**: $\mathsf{W \equiv J\,s^{-1}}$.

::::

:::{card} Worked example: projectile energy

A $\mathsf{3.5\,kg}$ projectile is launched using the energy of a $\mathsf{120\,W}$ lightbulb running for $\mathsf{60\,s}$.

**Maximum height** (all energy becomes PE at apex):

$$
\mathsf{E = Pt = 120 \times 60 = 7200\,J}
$$

$$
\mathsf{h = \dfrac{E}{mg} = \dfrac{7200}{3.5 \times 9.81} = 210\,m}
$$

**KE when halfway back down** ($\mathsf{h_{1/2} = 105\,m}$), using energy conservation:

At half the maximum height, $\mathsf{PE = mgh_{1/2} = \dfrac{1}{2}E}$. By conservation of energy, $\mathsf{KE = E - PE = \dfrac{1}{2}E}$:

$$
\mathsf{KE = mgh_{1/2} = 3.5 \times 9.81 \times 105 = 3600\,J}
$$

:::

## Practice: Energy Problems

::::{admonition} Try it yourself: roller-coaster
:class: try-it
:icon: false

A roller-coaster car (mass $\mathsf{500\,kg}$) starts from rest at the top of a $\mathsf{40.0\,m}$ hill. Ignoring friction:

a) What is the speed at the bottom?

b) What is the speed halfway down (at height $\mathsf{20.0\,m}$ above the bottom)?

:::{admonition} Answer
:class: dropdown

a) $\mathsf{mgh = \dfrac{1}{2}mv^2 \;\Rightarrow\; v = \sqrt{2gh} = \sqrt{2 \times 9.81 \times 40.0} = 28.0\,m\,s^{-1}}$

b) $\mathsf{v = \sqrt{2 \times 9.81 \times 20.0} = 19.8\,m\,s^{-1}}$

:::

::::

::::{admonition} Try it yourself: braking car
:class: try-it
:icon: false

A car of mass $\mathsf{1200\,kg}$ travelling at $\mathsf{25.0\,m\,s^{-1}}$ applies its brakes. After travelling $\mathsf{50.0\,m}$ the car has come to rest.

a) What is the initial kinetic energy of the car?

b) What is the magnitude of the average braking force?

:::{admonition} Answer
:class: dropdown

a) $\mathsf{KE = \dfrac{1}{2}mv^2 = \dfrac{1}{2} \times 1200 \times 25.0^2 = 3.75 \times 10^5\,J}$

b) The braking force removes all the kinetic energy, so $\mathsf{W = KE}$. Using $\mathsf{W = F\,\Delta s}$:

$$\mathsf{F = \dfrac{KE}{\Delta s} = \dfrac{3.75 \times 10^5}{50.0} = 7500\,N}$$

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

**Worked example: projectile energy**

A $\mathsf{3.5\,kg}$ projectile uses energy equivalent to a $\mathsf{120\,W}$ lightbulb for $\mathsf{60\,s}$. Find maximum height and KE at half-height.

```{code-cell} python
# Energy available
P = 120.0    # power (W)
t = 60.0     # time (s)
E = P * t
print(f"Energy available: E = {E:.0f} J")

# Maximum height
m = 3.5      # mass (kg)
g = 9.81     # (m/s²)
h_max = E / (m * g)
print(f"Maximum height: h = {h_max:.0f} m")

# KE at half-height (energy conservation)
h_half = h_max / 2
KE_half = m * g * h_half
print(f"KE at half-height: {KE_half:.0f} J")
```

**Try it yourself: roller-coaster**

A $\mathsf{500\,kg}$ car starts from rest at $\mathsf{40.0\,m}$. Find the speed at the bottom and at $\mathsf{20.0\,m}$.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
import numpy as np

m = 500.0    # mass (kg)
g = 9.81     # (m/s²)

h1 = 40.0    # starting height (m)
h2 = 20.0    # intermediate height (m)

v_bottom = np.sqrt(2 * g * h1)
v_half   = np.sqrt(2 * g * h2)

print(f"Speed at bottom: {v_bottom:.1f} m/s")
print(f"Speed at h=20 m: {v_half:.1f} m/s")
```

:::

::::
