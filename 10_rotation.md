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

# Rotational Dynamics

Foundation Mechanics (F3207)

## Revision Notes

This chapter's 🔑 topic cards. The full set is on the [Battle Cards](battle_cards.md) page.

:::{embed} #card-torque
:::

:::{embed} #card-roteq
:::

:::{embed} #card-n2rot
:::

:::{embed} #card-inertia
:::

:::{embed} #card-angmom
:::

:::{embed} #card-rotke
:::

:::{card} Kinematics analogy: transverse ↔ angular

| Transverse | Angular | Relationship |
|--------|-----------|--------------|
| $\mathsf{s}$ | $\mathsf{\theta}$ | $\mathsf{s = r\theta}$ |
| $\mathsf{u}$ | $\mathsf{\omega_0}$ | $\mathsf{u = r\omega_0}$ |
| $\mathsf{v}$ | $\mathsf{\omega}$ | $\mathsf{v = r\omega}$ |
| $\mathsf{a}$ | $\mathsf{\alpha}$ | $\mathsf{a = r\alpha}$ |
| $\mathsf{t}$ | $\mathsf{t}$ | $\mathsf{t = t}$ |

:::

:::{card} Dynamics analogy: transverse ↔ angular

| Transverse | Angular | Relationship |
|--------|-----------|--------------|
| $\mathsf{\vec{F} = m\vec{a}}$ | $\mathsf{\vec{\tau} = \mathcal{I}\vec{\alpha}}$ | $\mathsf{\tau = rF\,\textsf{sin}\,\theta_{rF}}$ |
| $\mathsf{m}$ | $\mathsf{\mathcal{I}}$ | $\mathsf{\mathcal{I} = mr^2}$ |
| $\mathsf{\vec{p} = m\vec{v}}$ | $\mathsf{\vec{L} = \mathcal{I}\vec{\omega}}$ | $\mathsf{L = rp\,\textsf{sin}\,\theta_{rp}}$ |
| $\mathsf{KE = \dfrac{1}{2}mv^2}$ | $\mathsf{KE_\theta = \dfrac{1}{2}\mathcal{I}\omega^2}$ | $\mathsf{KE_{tot} = \dfrac{1}{2}mv^2 + \dfrac{1}{2}\mathcal{I}\omega^2}$ |

:::

::::{card} Torque

**Torque** $\mathsf{\vec{\tau}}$ is the rotational equivalent of force — it is what causes angular acceleration.

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\tau = rF\,\textsf{sin}\,\theta_{rF}}
$$

:::

Where $\mathsf{r}$ is the distance from the axis to the point where the force $\mathsf{F}$ is applied, and $\mathsf{\theta_{rF}}$ is the angle between the position vector and the force vector.

**Key ideas:**
- Maximum torque when $\mathsf{\theta_{rF} = 90^\circ}$ (force perpendicular to lever arm).
- Zero torque when $\mathsf{\theta_{rF} = 0^\circ}$ or $\mathsf{180^\circ}$ (force along the lever arm).
- Units: N m (not joules — torque is a vector, work is a scalar).


```{figure} figures/hand/web/10_rxF.png
:alt: Two sketches side by side, each with a lever arm r drawn as a black arrow from a pivot dot and a red force F at its tip. In each, a dotted copy of F is redrawn starting at the pivot, and the angle theta is marked from the direction of r round to the dotted copy. Left: F points up and to the left, and theta is a little more than 90 degrees. Right: F points back towards the pivot, and theta is close to 180 degrees.
:width: 531px

To find $\mathsf{\theta_{rF}}$, slide a copy of $\mathsf{\vec{F}}$ back to start where $\mathsf{\vec{r}}$ starts, then measure the angle from $\mathsf{\vec{r}}$ round to $\mathsf{\vec{F}}$. Left: $\mathsf{\theta}$ just over 90°, a large torque. Right: $\mathsf{\theta}$ near 180°, a small torque.
```
::::

::::{card} Newton's Second Law for rotation

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\sum\vec{\tau} = \mathcal{I}\vec{\alpha}}
$$

:::

This is the exact rotational analogue of $\mathsf{\sum\vec{F} = m\vec{a}}$.

::::

::::{card} Moment of inertia

The **moment of inertia** $\mathsf{\mathcal{I}}$ is the rotational analogue of mass. For a point mass at radius $\mathsf{r}$:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\mathcal{I} = mr^2}
$$

:::

For a collection of point masses: $\mathsf{\mathcal{I} = \sum_i m_i r_i^2}$. Extended objects need integration (not examined in this module), but for common symmetric shapes the result takes the form $\mathsf{\mathcal{I} = k\,mr^2}$ where $\mathsf{0 < k \leq 1}$ and $\mathsf{k}$ depends on how the mass is distributed (e.g. $\mathsf{k = 1/2}$ for a solid cylinder, $\mathsf{k = 2/5}$ for a solid sphere).

::::

::::{card} Angular momentum

**Angular momentum** is the rotational analogue of linear momentum:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\vec{L} = \mathcal{I}\vec{\omega}}
$$

:::

In a closed system with no external torque, angular momentum is conserved: $\mathsf{\sum\vec{L} = \textsf{constant}}$.


```{figure} figures/hand/web/10_skater.png
:alt: Two stick figures spinning about a vertical axis, with an angular velocity arrow omega above each. Left: arms stretched out, labelled large r gives large I and small omega. Right: arms pulled in, labelled small r gives small I and large omega.
:width: 772px

A spinning skater pulls in her arms: $\mathsf{\mathcal{I}}$ gets smaller, so $\mathsf{\omega}$ gets bigger, and $\mathsf{\vec{L} = \mathcal{I}\vec{\omega}}$ stays the same.
```
::::

::::{card} Rotational kinetic energy

A rotating object has kinetic energy:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{KE_\theta = \dfrac{1}{2}\mathcal{I}\omega^2}
$$

:::

An object that both translates and rotates (e.g. a rolling wheel) has total kinetic energy:

$$
\mathsf{KE_{tot} = \dfrac{1}{2}mv^2 + \dfrac{1}{2}\mathcal{I}\omega^2}
$$

::::

::::{card} Rotational equilibrium

For rotational equilibrium ($\mathsf{\vec{\alpha} = \vec{0}}$), the net torque must be zero:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\sum\vec{\tau} = \vec{0}}
$$

:::

For a balanced see-saw with weights only:

$$
\mathsf{r_2 F_{g2} = r_1 F_{g1} \;\Rightarrow\; m_1 r_1 = m_2 r_2}
$$

::::

:::{card} Worked example: hiker on a bridge

A hiker ($\mathsf{985\,N}$) stops one-fifth of the way along a uniform bridge ($\mathsf{3610\,N}$, length $\mathsf{L}$). There is one support at each end: support 1 is nearer the hiker, support 2 is further away.

```{figure} figures/hand/web/10_fbd_bridge.png
:alt: Left: a hiker on a bridge with a support at each end, one fifth of the way along. Dashed lines mark distances L/5 to the hiker and L/2 to the bridge's centre. Right: the bridge's free-body diagram drawn where each force acts: F_1 up at the near support, the hiker's gravitational force m_H g down at L/5, the bridge's m_B g down at L/2, and F_2 up at the far support.
:width: 640px

Forces on the bridge, each drawn where it acts.
```

Take torques about support 2, so its unknown force drops out, with anticlockwise positive. Measured from support 2, the moment arm of $\mathsf{F_1}$ is $\mathsf{L}$, the bridge's weight acts at $\mathsf{L/2}$ and the hiker is at $\mathsf{4L/5}$:

$$
\begin{aligned} \mathsf{{\textstyle\sum}\tau} &\mathsf{{}= F_1 L - (3610\,N)\dfrac{L}{2} - (985\,N)\dfrac{4L}{5} = 0} \\[2ex] \mathsf{F_1} &\mathsf{{}= 1805\,N + 788\,N = 2593\,N} \end{aligned}
$$

The forces must also balance vertically, which gives the other support:

$$
\mathsf{F_2 = (3610\,N + 985\,N) - 2593\,N = 2002\,N}
$$

:::

## Practice: Rotational Dynamics Problems

Pick your cactus (see [How to revise](intro.md)). The hiker on a bridge worked example above shows a full solution.

Each answer lists the battle cards it uses. Working shows values rounded to 3 or 4 significant figures, but the calculation keeps every digit until the final answer.

:::::{admonition} 🌵 Warm-up
:class: dropdown cactus
:icon: false

Each problem uses one or two battle cards, like the first part of an exam question.

::::{admonition} Try it yourself: tightening a nut
:class: try-it
:icon: false

You push on the end of a $\mathsf{0.30\,m}$ spanner with a force of $\mathsf{50\,N}$.

a) What torque do you produce if you push at $\mathsf{90^\circ}$ to the spanner?

b) What if you push at $\mathsf{30^\circ}$ to the spanner?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 torque](#card-torque).

a) $\mathsf{\tau = rF\,\textsf{sin}\,\theta_{rF} = (0.30\,m)(50\,N)\,\textsf{sin}\,90^\circ = 15\,N\,m}$

b) $\mathsf{\tau = (0.30\,m)(50\,N)\,\textsf{sin}\,30^\circ = 7.5\,N\,m}$. Pushing at right angles to the spanner gives the biggest torque.

:::

::::

::::{admonition} Try it yourself: moment of inertia of a dumbbell
:class: try-it
:icon: false

Two $\mathsf{0.50\,kg}$ masses are fixed to the ends of a light rod. Each mass is $\mathsf{0.40\,m}$ from the axis of rotation, at the centre of the rod. Find the moment of inertia.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 moment of inertia](#card-inertia).

Add $\mathsf{mr^2}$ for each mass:

$$
\mathsf{\mathcal{I} = {\textstyle\sum} mr^2 = 2\,(0.50\,kg)(0.40\,m)^2 = 0.16\,kg\,m^2}
$$

:::

::::

:::::

:::::{admonition} 🌵🌵 Exam style
:class: dropdown cactus
:icon: false

Each problem has several steps and needs more than one battle card, like a whole exam question.

::::{admonition} Try it yourself: see-saw balance
:class: try-it
:icon: false

Two guinea pigs, Nina ($\mathsf{1.0\,kg}$) and Rosie ($\mathsf{2.0\,kg}$), sit on a see-saw pivoted at its centre. Nina sits $\mathsf{0.60\,m}$ from the pivot.

a) Where must Rosie sit for the see-saw to balance?

b) How big is the upward force from the pivot?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 rotational equilibrium](#card-roteq), [🔑 torque](#card-torque), [⚡ gravitational force](#card-weight).

```{figure} figures/hand/web/10_seesaw.png
:alt: A see-saw on a central pivot with a guinea pig at each end: Nina on the left, further from the pivot, and Rosie on the right, nearer to it. Red arrows show their gravitational forces F_g = m_N g and F_g = m_R g pointing down, and the pivot pushes up with F_N. Black arrows mark their distances x_N and x_R from the pivot.
:width: 462px

Nina and Rosie balanced on a see-saw. The heavier guinea pig sits nearer the pivot, and the pivot pushes up with the total of their gravitational forces.
```

a) For balance, the torques about the pivot cancel. Both weights act at right angles to the see-saw, and $\mathsf{g}$ cancels:

$$
\begin{aligned} \mathsf{m_N g\,r_N} &\mathsf{{}= m_R g\,r_R} \\[2ex] \mathsf{r_R} &\mathsf{{}= \dfrac{m_N r_N}{m_R} = \dfrac{(1.0\,kg)(0.60\,m)}{2.0\,kg} = 0.30\,m} \end{aligned}
$$

Rosie sits $\mathsf{0.30\,m}$ from the pivot, on the other side.

b) The forces balance too, so the pivot holds up both guinea pigs (the see-saw is light):

$$
\mathsf{F = (1.0\,kg + 2.0\,kg)(9.81\,m\,s^{-2}) = 29\,N}
$$

:::

::::

::::{admonition} Try it yourself: spinning wheel
:class: try-it
:icon: false

A wheel has $\mathsf{\mathcal{I} = 2.00\,kg\,m^2}$ and starts from rest. A net torque of $\mathsf{4.00\,N\,m}$ acts for $\mathsf{5.00\,s}$.

a) What is the angular acceleration?

b) What is the angular velocity after $\mathsf{5.00\,s}$?

c) What is the rotational kinetic energy then?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 Newton's second law for rotation](#card-n2rot), [🔑 angular suvat](#card-angsuvat), [🔑 rotational kinetic energy](#card-rotke).

a) $\mathsf{\alpha = \dfrac{\tau}{\mathcal{I}} = \dfrac{4.00\,N\,m}{2.00\,kg\,m^2} = 2.00\,rad\,s^{-2}}$

b) $\mathsf{\omega = \omega_0 + \alpha t = 0 + (2.00\,rad\,s^{-2})(5.00\,s) = 10.0\,rad\,s^{-1}}$

c) $\mathsf{KE_\theta = \dfrac{1}{2}\mathcal{I}\omega^2 = \dfrac{1}{2}(2.00\,kg\,m^2)(10.0\,rad\,s^{-1})^2 = 100\,J}$

:::

::::

:::::

:::::{admonition} 🌵🌵🌵 Going further
:class: dropdown cactus
:icon: false

Not examined: something extra for the curious.

::::{admonition} Going further: the rolling race
:class: try-it
:icon: false

A solid ball rolls without slipping down a slope from a height of $\mathsf{2.0\,m}$. For a solid sphere, $\mathsf{\mathcal{I} = \dfrac{2}{5}mr^2}$.

a) Show that its speed at the bottom is $\mathsf{v = \sqrt{\dfrac{10}{7}gh}}$, whatever its mass and radius.

b) Compare its speed with a block sliding down without friction from the same height.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 conservation of energy](#card-econ), [🔑 rotational kinetic energy](#card-rotke), [⚡ arc length, speed and acceleration on a circle](#card-rtheta).

a) The potential energy becomes kinetic energy of moving and of spinning, with $\mathsf{\omega = v/r}$:

$$
\begin{aligned} \mathsf{mgh} &\mathsf{{}= \dfrac{1}{2}mv^2 + \dfrac{1}{2}\left(\dfrac{2}{5}mr^2\right)\left(\dfrac{v}{r}\right)^2 = \dfrac{7}{10}mv^2} \\[2ex] \mathsf{v} &\mathsf{{}= \sqrt{\dfrac{10}{7}gh} = \sqrt{\dfrac{10}{7}(9.81\,m\,s^{-2})(2.0\,m)} = 5.3\,m\,s^{-1}} \end{aligned}
$$

$\mathsf{m}$ and $\mathsf{r}$ both cancel.

b) The sliding block has $\mathsf{v = \sqrt{2gh} = 6.3\,m\,s^{-1}}$. The ball is slower, because some of its energy goes into spinning.

:::

::::

:::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

[Open this chapter's Python examples in Google Colab](https://colab.research.google.com/github/dorksquith/FoundationMechanics/blob/main/notebooks/10_rotation.ipynb) (runs in your browser, nothing to install). See [](optional-python.md) for how it works.

**Worked example: spinning wheel**

A wheel with $\mathsf{\mathcal{I} = 2.00\,kg\,m^2}$ starts from rest; a torque of $\mathsf{4.00\,N\,m}$ acts for $\mathsf{5.00\,s}$.

```{code-cell} python
I     = 2.00    # moment of inertia (kg m²)
tau   = 4.00    # torque (N m)
t     = 5.00    # time (s)

# Angular acceleration: tau = I * alpha
alpha = tau / I
print(f"Angular acceleration: {alpha:.2f} rad/s²")

# Angular velocity after t seconds (starting from rest)
omega_0 = 0.0
omega   = omega_0 + alpha * t
print(f"Angular velocity after {t} s: {omega:.1f} rad/s")

# Rotational kinetic energy
KE_rot = 0.5 * I * omega**2
print(f"Rotational KE: {KE_rot:.1f} J")
```

**Try it yourself: see-saw**

Child A ($\mathsf{30\,kg}$) sits $\mathsf{1.2\,m}$ from the pivot. Find where child B ($\mathsf{25\,kg}$) must sit for balance.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
m_A = 30.0    # mass of child A (kg)
r_A = 1.2     # distance of A from pivot (m)
m_B = 25.0    # mass of child B (kg)

# Rotational equilibrium: m_A * r_A = m_B * r_B
r_B = m_A * r_A / m_B
print(f"Child B must sit {r_B:.2f} m from the pivot")
```

:::

::::
