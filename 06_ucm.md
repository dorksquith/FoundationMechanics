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

Foundation Mechanics (F3207)

## Revision Notes

This chapter's 🔑 topic cards. The full set is on the [Battle Cards](battle_cards.md) page.

:::{embed} #card-period
:::

:::{embed} #card-omega
:::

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


```{figure} figures/hand/web/6_circle.png
:alt: A dotted circle with blue velocity arrows v drawn tangent to it at three points, and green double arrows a_c from each point towards the centre.
:width: 383px

Velocity is always along the circle; acceleration always points towards the centre.
```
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


```{figure} figures/hand/web/6_fbd_car.png
:alt: A free-body diagram of a car on a bend, seen from behind: the normal force F_N up, the gravitational force F_g down, friction F_mu pointing sideways towards the centre of the bend, and a green double arrow m a_c in the same direction as friction.
:width: 173px

A car on a bend, seen from behind. Friction provides the centripetal force.
```

```{figure} figures/hand/web/6_centripetal_examples.png
:alt: Three dotted circles, each with a navy velocity arrow v along the circle at the top and a red force arrow towards the centre. Lily on the Moon: the gravitational force F_G = m M G / r squared is the centripetal force. A bucket on a rope: the tension F_T is the centripetal force. A horror fairground ride: the normal force F_N is the centripetal force. Under each, the force equals m v squared over r, pointing towards the centre.
:width: 770px

Three different real forces, each acting as the centripetal force: gravity, tension and the normal force.
```
::::

:::{card} Worked example: Ferris wheel

The original Ferris wheel had radius $\mathsf{r = 38\,m}$ and completed one revolution every $\mathsf{T = 120\,s}$.

**Maximum angular speed:**

$$
\mathsf{\omega_{max} = \dfrac{2\pi}{T} = \dfrac{2\pi\,rad}{120\,s} = 0.0524\,rad\,s^{-1}}
$$

**It then slows uniformly to a stop in $\mathsf{60\,s}$. Find the tangential speed $\mathsf{30\,s}$ after it starts to slow.** This uses angular kinematics (covered fully in [](09_angular_vars.md)): the suvat equations work for $\mathsf{\omega}$ and $\mathsf{\alpha}$ just as for $\mathsf{v}$ and $\mathsf{a}$.

$$
\begin{aligned} \mathsf{\alpha} &\mathsf{{}= \dfrac{\omega - \omega_0}{t} = \dfrac{0 - 0.0524\,rad\,s^{-1}}{60\,s} = -8.73 \times 10^{-4}\,rad\,s^{-2}} \\[2ex] \mathsf{\omega_{30}} &\mathsf{{}= \omega_0 + \alpha t = 0.0524\,rad\,s^{-1} + (-8.73 \times 10^{-4}\,rad\,s^{-2})(30\,s) = 0.0262\,rad\,s^{-1}} \\[1ex] \mathsf{v_{30}} &\mathsf{{}= r\omega_{30} = (38\,m)(0.0262\,rad\,s^{-1}) = 1.00\,m\,s^{-1}} \end{aligned}
$$

:::

## Practice: UCM Problems

Pick your cactus (see [How to revise](intro.md)). The Ferris wheel worked example above shows a full solution.

Each answer lists the battle cards it uses. Working shows values rounded to 3 or 4 significant figures, but the calculation keeps every digit until the final answer.

:::::{admonition} 🌵 Warm-up
:class: dropdown cactus
:icon: false

Each problem uses one or two battle cards, like the first part of an exam question.

::::{admonition} Try it yourself: tumble dryer
:class: try-it
:icon: false

A tumble dryer drum of radius $\mathsf{0.30\,m}$ spins at $\mathsf{1200}$ revolutions per minute.

a) Find its angular speed in rad s⁻¹.

b) How fast is a sock on the edge of the drum moving?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 period](#card-period), [⚡ arc length, speed and acceleration on a circle](#card-rtheta).

a) One revolution is $\mathsf{2\pi\,rad}$ and one minute is $\mathsf{60\,s}$:

$$
\mathsf{\omega = \dfrac{1200 \times 2\pi\,rad}{60\,s} = 126\,rad\,s^{-1}}
$$

b) $\mathsf{v = r\omega = (0.30\,m)(126\,rad\,s^{-1}) = 37.7\,m\,s^{-1}}$

:::

::::

::::{admonition} Try it yourself: car on a roundabout
:class: try-it
:icon: false

A car of mass $\mathsf{1200\,kg}$ travels around a roundabout of radius $\mathsf{15.0\,m}$ at a constant speed of $\mathsf{8.00\,m\,s^{-1}}$.

a) What is its centripetal acceleration?

b) What centripetal force is needed?

c) What provides this force?

:::{admonition} Answer
:class: dropdown

Cards used: [⚡ centripetal acceleration and force](#card-centripetal), [⚡ friction](#card-friction).

```{figure} figures/hand/web/6_fbd_car.png
:alt: A free-body diagram of a car on a bend, seen from behind: the normal force F_N up, the gravitational force F_g down, friction F_mu pointing sideways towards the centre of the bend, and a green double arrow m a_c in the same direction as friction.
:width: 173px

A car on a bend, seen from behind. Friction provides the centripetal force.
```

a) $\mathsf{a_c = \dfrac{v^2}{r} = \dfrac{(8.00\,m\,s^{-1})^2}{15.0\,m} = 4.27\,m\,s^{-2}}$

b) $\mathsf{F_c = ma_c = (1200\,kg)(4.27\,m\,s^{-2}) = 5120\,N}$

c) Static friction $\mathsf{F_\mu}$ between the tyres and the road, pointing towards the centre of the roundabout.

:::

::::

:::::

:::::{admonition} 🌵🌵 Exam style
:class: dropdown cactus
:icon: false

Each problem has several steps and needs more than one battle card, like a whole exam question.

::::{admonition} Try it yourself: fastest speed round a bend
:class: try-it
:icon: false

A car drives round an unbanked bend of radius $\mathsf{50\,m}$. The coefficient of static friction between the tyres and the road is $\mathsf{\mu_s = 0.80}$.

a) Draw the free-body diagram of the car, seen from behind.

b) Find the fastest speed at which the car can take the bend without sliding.

c) Would a heavier car be able to go faster?

:::{admonition} Answer
:class: dropdown

Cards used: [🔧 free-body diagrams](#card-fbd), [⚡ normal force](#card-normal), [⚡ friction](#card-friction), [⚡ centripetal acceleration and force](#card-centripetal).

```{figure} figures/hand/web/6_fbd_car.png
:alt: A free-body diagram of a car on a bend, seen from behind: the normal force F_N up, the gravitational force F_g down, friction F_mu pointing sideways towards the centre of the bend, and a green double arrow m a_c in the same direction as friction.
:width: 173px

A car on a bend, seen from behind. Friction provides the centripetal force.
```

a) Weight $\mathsf{mg}$ down, normal force $\mathsf{F_N}$ up, and friction $\mathsf{F_\mu}$ towards the centre of the bend.

b) Vertically, $\mathsf{F_N = mg}$. At the fastest speed, friction is at its maximum and provides the centripetal force:

$$
\begin{aligned} \mathsf{\mu_s mg} &\mathsf{{}= \dfrac{mv^2}{r}} \\[2ex] \mathsf{v} &\mathsf{{}= \sqrt{\mu_s g r} = \sqrt{(0.80)(9.81\,m\,s^{-2})(50\,m)} = 19.8\,m\,s^{-1}} \end{aligned}
$$

c) No: the mass cancels, so every car (with the same tyres and road) has the same limit, about $\mathsf{71\,km\,h^{-1}}$.

:::

::::

::::{admonition} Try it yourself: satellite orbit
:class: try-it
:icon: false

The International Space Station orbits Earth at radius $\mathsf{r = 6.78 \times 10^6\,m}$ (about $\mathsf{400\,km}$ above the surface) with speed $\mathsf{v = 7.66 \times 10^3\,m\,s^{-1}}$.

a) What is the centripetal acceleration of the space station?

b) What provides the centripetal force?

c) How long does one orbit take?

:::{admonition} Answer
:class: dropdown

Cards used: [⚡ centripetal acceleration and force](#card-centripetal), [🔑 period](#card-period), [🔑 universal gravitation](#card-gravitation).

```{figure} figures/hand/web/5_fbd_astronaut.png
:alt: Left: an astronaut orbiting the Earth on a dashed circle. Right: the astronaut's free-body diagram, a dot with a single red arrow F_g pointing down, towards the Earth's centre, and a green double arrow ma in the same direction.
:width: 554px

In orbit, gravity is the only force. Nothing pushes back, so the normal force is zero.
```

a)
$$
\mathsf{a_c = \dfrac{v^2}{r} = \dfrac{(7.66 \times 10^3\,m\,s^{-1})^2}{6.78 \times 10^6\,m} = 8.65\,m\,s^{-2}}
$$

This is a little less than $\mathsf{g}$ at the surface, as expected $\mathsf{400\,km}$ up.

b) Gravity: the Earth's gravitational pull on the station points towards the Earth's centre.

c)
$$
\mathsf{T = \dfrac{2\pi r}{v} = \dfrac{2\pi\,(6.78 \times 10^6\,m)}{7.66 \times 10^3\,m\,s^{-1}} = 5560\,s \approx 93\,min}
$$

:::

::::

:::::

:::::{admonition} 🌵🌵🌵 Going further
:class: dropdown cactus
:icon: false

Not examined: something extra for the curious.

::::{admonition} Going further: you weigh slightly less at the equator
:class: try-it
:icon: false

The Earth turns once a day. A person of mass $\mathsf{70.0\,kg}$ stands on the equator, so they move in a circle of radius $\mathsf{r_E}$ (the {term}`radius of the Earth`).

a) Find the Earth's angular speed and the person's centripetal acceleration.

b) Find the normal force on the person, and compare it with $\mathsf{mg}$.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 period](#card-period), [⚡ centripetal acceleration and force](#card-centripetal), [⚡ normal force](#card-normal).

a)
$$
\begin{aligned} \mathsf{\omega} &\mathsf{{}= \dfrac{2\pi}{T} = \dfrac{2\pi\,rad}{86\,400\,s} = 7.27 \times 10^{-5}\,rad\,s^{-1}} \\[2ex] \mathsf{a_c} &\mathsf{{}= r\omega^2 = (6.3781 \times 10^6\,m)(7.27 \times 10^{-5}\,rad\,s^{-1})^2 = 0.0337\,m\,s^{-2}} \end{aligned}
$$

b) Taking towards the Earth's centre as positive, gravity minus the normal force provides the centripetal force:

$$
\begin{aligned} \mathsf{mg - F_N} &\mathsf{{}= ma_c} \\[1ex] \mathsf{F_N} &\mathsf{{}= m(g - a_c) = (70.0\,kg)(9.81 - 0.0337)\,m\,s^{-2} = 684\,N} \end{aligned}
$$

Compare $\mathsf{mg = 687\,N}$: the floor pushes up about 0.3% less. If the Earth stopped spinning, you would feel slightly heavier.

:::

::::

:::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

[Open this chapter's Python examples in Google Colab](https://colab.research.google.com/github/dorksquith/FoundationMechanics/blob/main/notebooks/06_ucm.ipynb) (runs in your browser, nothing to install). See [](optional-python.md) for how it works.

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
