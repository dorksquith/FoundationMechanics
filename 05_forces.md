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

# Forces

Week 5 — Foundation Mechanics (F3207)

## Revision Notes

:::{card} The four fundamental forces

There are only four fundamental forces in nature: gravity, electromagnetism, the weak nuclear force, and the strong nuclear force. All the everyday forces you encounter — friction, tension, normal force — are **electromagnetic** at the microscopic level.

:::

::::{card} Gravity: universal law

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{F_G = \dfrac{G\,m_1\,m_2}{r_{12}^2}}
$$

:::

$\mathsf{G}$ is Newton's gravitational constant, $\mathsf{m_1}$ and $\mathsf{m_2}$ are the two masses, and $\mathsf{r_{12}}$ is the distance between their centres. $\mathsf{F_G}$ is the **magnitude** of the gravitational force; it acts along the line joining the two masses and is always attractive.

:::{tip} ✅ Provided on the Table of Physical Constants
:icon: false

$$
\mathsf{G = 6.673 \times 10^{-11}\,N\,m^2\,kg^{-2}}
$$

:::

::::

::::{card} Gravity near Earth's surface

For objects near the Earth's surface we use the simpler form:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{F_g = mg}
$$

:::

where $\mathsf{m}$ is the object's mass and $\mathsf{g = 9.81\,m\,s^{-2}}$ is the magnitude of the local gravitational field strength. The force acts downward, so as a vector: $\mathsf{\vec{F}_g = -mg\,\hat{\jmath}}$ (taking $\mathsf{\hat{\jmath}}$ as upward).

:::{tip} ✅ Provided on the Table of Physical Constants
:icon: false

$$
\mathsf{g = 9.807\,m\,s^{-2}}
$$

(The exam front page uses $\mathsf{g = 9.81\,m\,s^{-2}}$.)

:::

::::

:::{card} The normal force

The **normal force** $\mathsf{\vec{F}_N}$ is the contact force a surface exerts on an object. It always acts **perpendicular** (normal) to the surface, pushing the object away from the surface.

In the equations below, $\mathsf{F_N}$ denotes the **magnitude** of $\mathsf{\vec{F}_N}$.

For an object resting on a horizontal surface with no vertical acceleration:

$$
\mathsf{F_N = F_g = mg}
$$

If the surface is inclined at angle $\mathsf{\theta}$:

$$
\mathsf{F_N = mg\,\textsf{cos}\,\theta}
$$

:::

::::{card} Friction

**Static friction** prevents an object from starting to move:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{F_s \leq \mu_s F_N}
$$

:::

**Kinetic friction** acts while an object is sliding:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{F_k = \mu_k F_N}
$$

:::

$\mathsf{\mu_s}$ and $\mathsf{\mu_k}$ are dimensionless coefficients (always $\mathsf{\mu_k < \mu_s}$).

**Key point:** friction always acts **opposing** the direction of motion (or tendency of motion).

::::

:::{card} Tension

**Tension** is the pulling force transmitted through a rope, cable or string. At any point in an ideal (massless) rope, the tension is the same throughout.

If a mass $\mathsf{m}$ hangs from a rope and is accelerating upward at $\mathsf{a}$, taking upward as positive:

$$
\mathsf{T - mg = ma \;\Rightarrow\; T = m(g + a)}
$$

:::

:::{card} Free body diagrams

A **free body diagram (FBD)** shows a single object with all forces acting on it drawn as arrows from the object's centre. Steps:

1. Isolate the object (draw it alone).
2. Draw every force with an arrow labelled: magnitude and direction.
3. Choose a coordinate system (often aligned with the surface or the motion).
4. Apply $\mathsf{\sum \vec{F} = m\vec{a}}$ in each component direction.

:::

:::{card} Worked example: sliding penguin

A penguin slides at constant speed $\mathsf{5.5\,m\,s^{-1}}$ down an icy slope at $\mathsf{\theta = 11^\circ}$.

**Constant speed $\mathsf{\Rightarrow}$ zero net force** (N1). Taking down the slope as positive, the gravity component drives the penguin forward and friction opposes motion:

$$
\mathsf{\sum F_\parallel = F_g\,\textsf{sin}\,\theta - F_k = 0}
$$

$$
\mathsf{mg\,\textsf{sin}\,\theta = \mu_k F_N = \mu_k\,mg\,\textsf{cos}\,\theta}
$$

$$
\mathsf{\mu_k = \textsf{tan}\,\theta = \textsf{tan}(11^\circ) \approx 0.194}
$$

:::

## Practice: Forces Problems

::::{admonition} Try it yourself: hanging mass
:class: try-it
:icon: false

A $\mathsf{2.0\,kg}$ mass hangs from a rope attached to the ceiling.

a) Draw the free body diagram.

b) What is the tension in the rope?

:::{admonition} Answer
:class: dropdown

a) Two forces: tension $\mathsf{T}$ upward, weight $\mathsf{mg}$ downward.

b) Since $\mathsf{a = 0}$: $\mathsf{T = mg = 2.0 \times 9.81 = 19.6\,N}$

:::

::::

::::{admonition} Try it yourself: sports car on a bend
:class: try-it
:icon: false

A sports car (mass $\mathsf{850\,kg}$) drives around an unbanked circular bend of radius $\mathsf{200\,m}$ at $\mathsf{61.0\,m\,s^{-1}}$. A downforce of $\mathsf{10.0 \times 10^3\,N}$ pushes the car onto the road.

a) Find the total normal force on the car (weight plus downforce).

b) Find the centripetal force needed. (The formula $\mathsf{F_c = mv^2/r}$ is introduced in Week 6.)

c) Hence find the coefficient of static friction $\mathsf{\mu_s}$.

:::{admonition} Answer
:class: dropdown

a) $\mathsf{F_N = mg + F_D = 850 \times 9.81 + 10000 = 18{,}340\,N}$

b) $\mathsf{F_c = \dfrac{mv^2}{r} = \dfrac{850 \times 61.0^2}{200} = 15{,}810\,N}$

c) $\mathsf{F_s = \mu_s F_N \;\Rightarrow\; \mu_s = \dfrac{15{,}810}{18{,}340} \approx 0.86}$

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

**Worked example: sliding penguin**

A penguin slides at constant speed down a slope at $\mathsf{11^\circ}$. Find $\mathsf{\mu_k}$.

Python first used in this example:

| Python syntax | Explanation |
| --- | --- |
| `np.tan(x)` | tangent of `x` (in radians) |
| `np.radians(x)` | convert degrees to radians |

```{code-cell} python
import numpy as np

theta_deg = 11.0                    # slope angle in degrees
theta     = np.radians(theta_deg)

# At constant velocity: mu_k = tan(theta)
mu_k = np.tan(theta)
print(f"Coefficient of kinetic friction: mu_k = {mu_k:.3f}")
```

**Try it yourself: sports car**

A $\mathsf{850\,kg}$ car drives around a $\mathsf{200\,m}$ radius bend at $\mathsf{61.0\,m\,s^{-1}}$ with a $\mathsf{10{,}000\,N}$ downforce. Find $\mathsf{\mu_s}$.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
m  = 850.0     # mass (kg)
v  = 61.0      # speed (m/s)
r  = 200.0     # radius (m)
g  = 9.81      # (m/s²)
F_D = 10000.0  # downforce (N)

F_N = m * g + F_D             # total normal force
F_c = m * v**2 / r            # centripetal force needed
mu_s = F_c / F_N

print(f"Normal force: {F_N:.0f} N")
print(f"Centripetal force needed: {F_c:.0f} N")
print(f"Coefficient of static friction: mu_s = {mu_s:.3f}")
```

:::

::::
