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

Week 10 — Foundation Mechanics (F3207)

## Revision Notes

:::{embed} #card-torque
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

For rotational equilibrium ($\mathsf{\alpha = 0}$), the net torque must be zero:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\sum\tau = 0}
$$

:::

For a balanced see-saw with weights only:

$$
\mathsf{r_2 F_{g2} = r_1 F_{g1} \;\Rightarrow\; m_1 r_1 = m_2 r_2}
$$

::::

:::{card} Worked example: hiker on a bridge

A hiker ($\mathsf{985\,N}$) stops one-fifth of the way along a uniform bridge ($\mathsf{3610\,N}$, length $\mathsf{L}$). There is one support at each end — call the near support (closest to the hiker) support 1 and the far support support 2.

Taking torques about support 2 (taking anticlockwise as positive), so the moment arm of $\mathsf{F_1}$ is $\mathsf{L}$, the bridge weight acts at $\mathsf{L/2}$, and the hiker is at $\mathsf{4L/5}$ from support 2:

$$
\mathsf{\sum\tau = F_1 L - F_{g,\textsf{bridge}}\dfrac{L}{2} - F_{g,\textsf{hiker}}\dfrac{4L}{5} = 0}
$$

$$
\mathsf{F_1 = \dfrac{3610 \times L/2 + 985 \times 4L/5}{L} = 1805 + 788 = 2593\,N}
$$

The near support: $\mathsf{F_2 = (3610 + 985) - 2593 = 2002\,N}$.

:::

## Practice: Rotational Dynamics Problems

::::{admonition} Try it yourself: see-saw balance
:class: try-it
:icon: false

Two children sit on a see-saw of length $\mathsf{3.0\,m}$, pivoted at its centre. Child A has mass $\mathsf{30\,kg}$ and sits $\mathsf{1.2\,m}$ from the pivot. Where must child B ($\mathsf{25\,kg}$) sit to balance it?

:::{admonition} Answer
:class: dropdown

Rotational equilibrium: $\mathsf{m_A r_A = m_B r_B}$:

$$
\mathsf{r_B = \dfrac{m_A r_A}{m_B} = \dfrac{30 \times 1.2}{25} = 1.44\,m}
$$

Child B must sit $\mathsf{1.44\,m}$ from the pivot on the opposite side.

:::

::::

::::{admonition} Try it yourself: spinning wheel
:class: try-it
:icon: false

A wheel has $\mathsf{\mathcal{I} = 2.00\,kg\,m^2}$ and starts from rest. A net torque of $\mathsf{4.00\,N\,m}$ is applied for $\mathsf{5.00\,s}$.

a) What is the angular acceleration?

b) What is the angular velocity after $\mathsf{5.00\,s}$?

c) What is the rotational kinetic energy at that point?

:::{admonition} Answer
:class: dropdown

a) $\mathsf{\alpha = \dfrac{\tau}{\mathcal{I}} = \dfrac{4.00}{2.00} = 2.00\,rad\,s^{-2}}$

b) $\mathsf{\omega = \omega_0 + \alpha t = 0 + 2.00 \times 5.00 = 10.0\,rad\,s^{-1}}$

c) $\mathsf{KE_\theta = \dfrac{1}{2}\mathcal{I}\omega^2 = \dfrac{1}{2} \times 2.00 \times 10.0^2 = 100\,J}$

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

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
