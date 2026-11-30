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

# Uniform Circular Motion

Week 6 — Foundation Mechanics (F3207)

## Revision Notes

:::{card} What is uniform circular motion?

An object in **uniform circular motion (UCM)** moves in a circle at constant speed. The **speed** (magnitude of velocity) is constant, but the **direction** changes — so the velocity is not constant and there must be a net force.

That force always points **toward the centre** of the circle. This is the **centripetal force**.

:::

::::{card} Angular speed

For an object moving around a circle of radius $\mathsf{r}$, the **angular speed** $\mathsf{\omega}$ is the angle swept per unit time:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\omega = \dfrac{\Delta\theta}{\Delta t}}
$$

:::

Units: radians per second ($\mathsf{rad\,s^{-1}}$). Note: the radian is dimensionless, so the SI unit is strictly just $\mathsf{s^{-1}}$, but we always write $\mathsf{rad\,s^{-1}}$ in practice to make clear it is an angular quantity.

::::

::::{card} Arc length and period

The arc length $\mathsf{s}$ swept by an angle $\mathsf{\theta}$ at radius $\mathsf{r}$:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{s = r\theta}
$$

:::

The circumference of a full circle ($\mathsf{\theta = 2\pi}$) is $\mathsf{2\pi r}$. The **period** $\mathsf{T}$ (time for one full revolution):

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{T = \dfrac{2\pi}{\omega}}
$$

:::

:::{tip} ★ Need to know
:icon: false

The linear (tangential) speed relates to angular speed by:

$$
\mathsf{v = r\omega}
$$

:::

::::

::::{card} Centripetal acceleration

Even at constant speed, the direction change produces an acceleration directed toward the centre:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{a_c = \dfrac{v^2}{r} = r\omega^2}
$$

:::

This acceleration is always directed radially inward ($\mathsf{-\hat{r}}$ direction).

::::

::::{card} Centripetal force

By Newton's second law ($\mathsf{\sum \vec{F} = m\vec{a}}$), the net force needed to maintain circular motion:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{F_c = \dfrac{mv^2}{r} = mr\omega^2}
$$

:::

**Important:** "centripetal force" is not a new type of force — it is whatever real force (tension, normal force, friction, gravity…) provides the inward acceleration.

::::

:::{card} Worked example: Ferris wheel

The original Ferris wheel had radius $\mathsf{r = 38\,m}$ and completed one revolution every $\mathsf{T = 120\,s}$.

**Maximum angular speed:**

$$
\mathsf{\omega_{max} = \dfrac{2\pi}{T} = \dfrac{2\pi}{120} = 0.0524\,rad\,s^{-1}}
$$

**If it decelerates uniformly to a stop in $\mathsf{60\,s}$, find the tangential speed $\mathsf{30\,s}$ after deceleration begins.**

This part uses angular kinematics (covered fully in Week 9): the suvat equations apply to $\mathsf{\omega}$ and $\mathsf{\alpha}$ in exactly the same way as to $\mathsf{v}$ and $\mathsf{a}$.

Angular acceleration:

$$
\mathsf{\alpha = \dfrac{\omega - \omega_0}{t} = \dfrac{0 - 0.0524}{60} = -8.73 \times 10^{-4}\,rad\,s^{-2}}
$$

Angular speed at $\mathsf{t = 30\,s}$:

$$
\mathsf{\omega_{30} = \omega_0 + \alpha t = 0.0524 + (-8.73 \times 10^{-4})(30) = 0.0262\,rad\,s^{-1}}
$$

Tangential speed:

$$
\mathsf{v_{30} = r\omega_{30} = 38 \times 0.0262 = 1.00\,m\,s^{-1}}
$$

:::

## Practice: UCM Problems

::::{admonition} Try it yourself: car on a roundabout
:class: try-it
:icon: false

A car of mass $\mathsf{1200\,kg}$ travels around a roundabout of radius $\mathsf{15.0\,m}$ at a constant speed of $\mathsf{8.00\,m\,s^{-1}}$.

a) What is the centripetal acceleration?

b) What centripetal force is needed?

c) What provides this force?

:::{admonition} Answer
:class: dropdown

a) $\mathsf{a_c = \dfrac{v^2}{r} = \dfrac{8.00^2}{15.0} = 4.27\,m\,s^{-2}}$

b) $\mathsf{F_c = ma_c = 1200 \times 4.27 = 5120\,N}$

c) Static friction between the tyres and the road.

:::

::::

::::{admonition} Try it yourself: satellite orbit
:class: try-it
:icon: false

The International Space Station orbits Earth at radius $\mathsf{r = 6.78 \times 10^6\,m}$ (approximately $\mathsf{400\,km}$ above the surface) with speed $\mathsf{v = 7.66 \times 10^3\,m\,s^{-1}}$.

a) What is the centripetal acceleration of the ISS?

b) What provides the centripetal force?

:::{admonition} Answer
:class: dropdown

a) $\mathsf{a_c = \dfrac{v^2}{r} = \dfrac{(7.66 \times 10^3)^2}{6.78 \times 10^6} = 8.65\,m\,s^{-2}}$

(This is slightly less than $\mathsf{g}$ at the surface, as expected at $\mathsf{400\,km}$ altitude.)

b) Gravity — the gravitational force from Earth is the centripetal force keeping the ISS in orbit.

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

**Worked example: Ferris wheel**

The Ferris wheel has $\mathsf{r = 38\,m}$, $\mathsf{T = 120\,s}$. Find $\mathsf{\omega_{max}}$ and the tangential speed $\mathsf{30\,s}$ into uniform deceleration to rest in $\mathsf{60\,s}$.

Python first used in this example:

| Python syntax | Explanation |
| --- | --- |
| `np.pi` | the value of $\mathsf{\pi \approx 3.14159\ldots}$ |

```{code-cell} python
import numpy as np

r = 38.0      # radius (m)
T = 120.0     # period (s)

# Maximum angular speed
omega_max = 2 * np.pi / T
print(f"omega_max = {omega_max:.4f} rad/s")

# Uniform deceleration to rest in 60 s
t_stop = 60.0
alpha = (0 - omega_max) / t_stop
print(f"Angular acceleration: {alpha:.5f} rad/s²")

# Angular speed at t = 30 s
t = 30.0
omega_30 = omega_max + alpha * t
v_30 = r * omega_30
print(f"omega at 30 s: {omega_30:.4f} rad/s")
print(f"Tangential speed at 30 s: {v_30:.2f} m/s")
```

**Try it yourself: car on a roundabout**

A $\mathsf{1200\,kg}$ car goes around a $\mathsf{15.0\,m}$ roundabout at $\mathsf{8.00\,m\,s^{-1}}$. Find $\mathsf{a_c}$ and $\mathsf{F_c}$.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
m = 1200.0  # mass (kg)
v = 8.00    # speed (m/s)
r = 15.0    # radius (m)

a_c = v**2 / r
F_c = m * a_c
print(f"Centripetal acceleration: {a_c:.2f} m/s²")
print(f"Centripetal force: {F_c:.0f} N")
```

:::

::::
