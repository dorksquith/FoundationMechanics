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

Foundation Mechanics (F3207)

## Revision Notes

This chapter's 🔑 topic cards. The full set is on the [Battle Cards](battle_cards.md) page.

:::{embed} #card-work
:::

:::{embed} #card-workenergy
:::

:::{embed} #card-ke
:::

:::{embed} #card-pe
:::

:::{embed} #card-econ
:::

:::{embed} #card-power
:::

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


```{figure} figures/hand/web/7_work.png
:alt: Two free-body diagrams. Left: a pushing force F_A at angle phi below the horizontal, split into F_A cos phi along the motion and F_A sin phi, labelled wasted; with F_N, F_g, friction F_mu and a green double arrow ma along the motion. Right: on a slope, a force F_A at 90 degrees to the motion, labelled cos phi = 0, all wasted.
:width: 100%

Only the component of the force along the motion does work. At 90° to the motion, a force does no work at all.
```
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


```{figure} figures/hand/web/7_energy_bars.png
:alt: Two rows of four energy barrels for a person dropping from a height. Top row, no friction: the first barrel is all potential energy (yellow), the middle barrels are part kinetic energy (blue) and part potential energy, and the last is all kinetic energy. Bottom row, with friction: the same, except a dark band labelled lost grows in each barrel, so the last barrel is mostly kinetic energy with some lost.
:width: 759px

Energy barrels. Without friction (top), potential energy turns into kinetic energy and the total stays the same. With friction (bottom), some energy is lost as heat at every stage.
```
::::

::::{card} Power

**Power** is the rate of transferring energy, or of doing work:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{P = \dfrac{\Delta E}{t} = Fv}
$$

where $\mathsf{\Delta E}$ is the energy transferred (or the work done) in a time $\mathsf{t}$, $\mathsf{F}$ is the force and $\mathsf{v}$ is the velocity in the direction of the force.

:::

The SI unit is the **watt**: $\mathsf{1\,W = 1\,J\,s^{-1}}$. (This W is the unit, not work.)

::::

:::{card} Worked example: projectile energy

A $\mathsf{3.5\,kg}$ projectile is launched using the energy of a $\mathsf{120\,W}$ lightbulb running for $\mathsf{60\,s}$.

**Maximum height.** All the energy becomes potential energy at the top:

$$
\begin{aligned} \mathsf{E} &\mathsf{{}= Pt = (120\,W)(60\,s) = 7200\,J} \\[2ex] \mathsf{h} &\mathsf{{}= \dfrac{E}{mg} = \dfrac{7200\,J}{(3.5\,kg)(9.81\,m\,s^{-2})} = 210\,m} \end{aligned}
$$

**Kinetic energy halfway back down** ($\mathsf{h = 105\,m}$). Half the energy is still potential energy, so by conservation of energy the other half is kinetic:

$$
\mathsf{KE = E - mgh = 7200\,J - (3.5\,kg)(9.81\,m\,s^{-2})(105\,m) = 3600\,J}
$$

:::

## Practice: Energy Problems

Pick your cactus (see [How to revise](intro.md)). The projectile energy worked example above shows a full solution.

Each answer lists the battle cards it uses. Working shows values rounded to 3 or 4 significant figures, but the calculation keeps every digit until the final answer.

:::::{admonition} 🌵 Warm-up
:class: dropdown cactus
:icon: false

Each problem uses one or two battle cards, like the first part of an exam question.

::::{admonition} Try it yourself: kinetic and potential energy
:class: try-it
:icon: false

A $\mathsf{0.50\,kg}$ ball moves at $\mathsf{12\,m\,s^{-1}}$.

a) What is its kinetic energy?

b) How much gravitational potential energy does it gain if it is lifted $\mathsf{2.0\,m}$?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 kinetic energy](#card-ke), [🔑 gravitational potential energy](#card-pe).

a) $\mathsf{KE = \dfrac{1}{2}mv^2 = \dfrac{1}{2}(0.50\,kg)(12\,m\,s^{-1})^2 = 36\,J}$

b) $\mathsf{\Delta PE = mg\Delta h = (0.50\,kg)(9.81\,m\,s^{-2})(2.0\,m) = 9.8\,J}$

:::

::::

::::{admonition} Try it yourself: the perfect crumpet
:class: try-it
:icon: false

A $\mathsf{1000\,W}$ toaster takes $\mathsf{100\,s}$ to toast a crumpet perfectly.

a) How much energy does the crumpet need?

b) How long would a $\mathsf{1200\,W}$ toaster take?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 power](#card-power).

a) $\mathsf{E = Pt = (1000\,W)(100\,s) = 1.0 \times 10^5\,J}$

b) $\mathsf{t = \dfrac{E}{P} = \dfrac{1.0 \times 10^5\,J}{1200\,W} = 83\,s}$

:::

::::

:::::

:::::{admonition} 🌵🌵 Exam style
:class: dropdown cactus
:icon: false

Each problem has several steps and needs more than one battle card, like a whole exam question.

::::{admonition} Try it yourself: roller-coaster
:class: try-it
:icon: false

A roller-coaster car of mass $\mathsf{500\,kg}$ starts from rest at the top of a $\mathsf{40.0\,m}$ hill. Ignore friction.

a) What is its speed at the bottom?

b) What is its speed halfway down, $\mathsf{20.0\,m}$ above the bottom?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 conservation of energy](#card-econ), [🔑 kinetic energy](#card-ke), [🔑 gravitational potential energy](#card-pe).

a) All the potential energy becomes kinetic energy; the mass cancels:

$$
\begin{aligned} \mathsf{mgh} &\mathsf{{}= \dfrac{1}{2}mv^2} \\[2ex] \mathsf{v} &\mathsf{{}= \sqrt{2gh} = \sqrt{2\,(9.81\,m\,s^{-2})(40.0\,m)} = 28.0\,m\,s^{-1}} \end{aligned}
$$

b) It has fallen $\mathsf{20.0\,m}$:

$$
\mathsf{v = \sqrt{2\,(9.81\,m\,s^{-2})(20.0\,m)} = 19.8\,m\,s^{-1}}
$$

Half the height gives half the kinetic energy, but not half the speed.

:::

::::

::::{admonition} Try it yourself: braking car
:class: try-it
:icon: false

A car of mass $\mathsf{1200\,kg}$ travelling at $\mathsf{25.0\,m\,s^{-1}}$ brakes, and comes to rest after $\mathsf{50.0\,m}$.

a) What is the initial kinetic energy of the car?

b) What is the size of the average braking force?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 kinetic energy](#card-ke), [🔑 work–energy theorem](#card-workenergy), [🔑 work](#card-work).

```{figure} figures/hand/web/7_fbd_braking_car.png
:alt: Left: a car moving to the right, with a navy arrow v. Right: its free-body diagram while braking. A dot has the normal force F_N up, the gravitational force F_g down and friction F_mu to the left. A green double arrow ma points to the left.
:width: 595px

While braking, friction acts backwards, against the motion, so it does negative work.
```

a) $\mathsf{KE = \dfrac{1}{2}mv^2 = \dfrac{1}{2}(1200\,kg)(25.0\,m\,s^{-1})^2 = 3.75 \times 10^5\,J}$

b) The braking force does negative work that removes all the kinetic energy ($\mathsf{\theta = 180^\circ}$, so $\mathsf{\textsf{cos}\,\theta = -1}$):

$$
\begin{aligned} \mathsf{F\,\Delta s} &\mathsf{{}= KE} \\[2ex] \mathsf{F} &\mathsf{{}= \dfrac{3.75 \times 10^5\,J}{50.0\,m} = 7500\,N} \end{aligned}
$$

:::

::::

:::::

:::::{admonition} 🌵🌵🌵 Going further
:class: dropdown cactus
:icon: false

Not examined: something extra for the curious.

::::{admonition} Going further: a supercar and a crumpet
:class: try-it
:icon: false

One of the most powerful electric cars has a mass of $\mathsf{2300\,kg}$ and can go from rest to $\mathsf{27.8\,m\,s^{-1}}$ ($\mathsf{100\,km\,h^{-1}}$) in $\mathsf{1.82\,s}$.

a) Find its kinetic energy at $\mathsf{27.8\,m\,s^{-1}}$, and its average power while accelerating.

b) If all that power went into the crumpet from "The perfect crumpet", how long would toasting take?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 kinetic energy](#card-ke), [🔑 power](#card-power).

a)
$$
\begin{aligned} \mathsf{KE} &\mathsf{{}= \dfrac{1}{2}(2300\,kg)(27.8\,m\,s^{-1})^2 = 8.89 \times 10^5\,J} \\[2ex] \mathsf{P} &\mathsf{{}= \dfrac{KE}{t} = \dfrac{8.89 \times 10^5\,J}{1.82\,s} = 4.88 \times 10^5\,W} \end{aligned}
$$

b) $\mathsf{t = \dfrac{1.0 \times 10^5\,J}{4.88 \times 10^5\,W} = 0.20\,s}$. A toaster upgrade worth considering.

:::

::::

:::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

[Open this chapter's Python examples in Google Colab](https://colab.research.google.com/github/dorksquith/FoundationMechanics/blob/main/notebooks/07_energy.ipynb) (runs in your browser, nothing to install). See [](optional-python.md) for how it works.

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
