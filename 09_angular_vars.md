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

# Angular Variables

Week 9 — Foundation Mechanics (F3207)

## Revision Notes

:::{card} From UCM to general rotation

In uniform circular motion (Week 6) the angular speed $\mathsf{\omega}$ was constant. Now we allow $\mathsf{\omega}$ to change — introducing angular acceleration $\mathsf{\alpha}$.

The angular variables $\mathsf{(\theta, \omega, \alpha)}$ describe the **whole rotating body** at once, regardless of its size. The corresponding tangential (linear) variables $\mathsf{(s, v, a)}$ depend on the radial distance $\mathsf{r}$ from the axis.

:::

::::{card} The angular variables

:::{tip} ★ Need to know
:icon: false

| Angular variable | Definition | SI unit |
|---|---|---|
| Angle | $\mathsf{\theta}$ | rad |
| Angular velocity | $\mathsf{\omega = \dfrac{\Delta\theta}{\Delta t}}$ | rad s⁻¹ |
| Angular acceleration | $\mathsf{\alpha = \dfrac{\Delta\omega}{\Delta t}}$ | rad s⁻² |

:::

$\mathsf{\omega}$ and $\mathsf{\alpha}$ are **pseudovectors** — unlike ordinary vectors, they reverse sign under a reflection. In practice this means their direction tells you which way the rotation axis points: out of the page for anticlockwise rotation, into the page for clockwise. We use the **right-hand rule**: if the fingers of the right hand curl in the direction of rotation, the thumb points in the direction of $\mathsf{\vec{\omega}}$.

::::

::::{card} Tangential ↔ Angular relationships

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{s = r\theta, \quad v = r\omega, \quad a_T = r\alpha}
$$

:::

These all follow from $\mathsf{s = r\theta}$ by analogy, but all three are needed in their own right. Note that $\mathsf{a_T}$ is the **tangential** acceleration (along the direction of motion) — it is distinct from the centripetal acceleration $\mathsf{a_c = r\omega^2}$ which points radially inward.

The centripetal (radial inward) acceleration from Week 6 is still present:

$$
\mathsf{a_c = \dfrac{v^2}{r} = r\omega^2}
$$

::::

::::{card} Angular SUVAT equations

For **constant angular acceleration** $\mathsf{\alpha}$, the suvat equations have exact angular analogues. The substitution is simply $\mathsf{s \to \theta}$, $\mathsf{u \to \omega_0}$, $\mathsf{v \to \omega}$, $\mathsf{a \to \alpha}$:

:::{tip} ✅ The linear suvat (exam front page) and their angular equivalents
:icon: false

| Linear suvat | Angular suvat |
|---|---|
| $\mathsf{s = ut + \dfrac{1}{2}at^2}$ | $\mathsf{\theta = \omega_0 t + \dfrac{1}{2}\alpha t^2}$ |
| $\mathsf{v = u + at}$ | $\mathsf{\omega = \omega_0 + \alpha t}$ |
| $\mathsf{v^2 - u^2 = 2as}$ | $\mathsf{\omega^2 - \omega_0^2 = 2\alpha\theta}$ |

:::

For **uniform circular motion** (Week 6), $\mathsf{\alpha = 0}$ and these reduce to $\mathsf{\theta = \omega t}$ etc.

::::

:::{card} Units: radians and revolutions

Angles can be in radians or revolutions, but **be consistent** within a problem.

$$
\mathsf{1\,\textsf{rev} = 2\pi\,\textsf{rad}}
$$

| Revolutions | Radians |
|---|---|
| $\mathsf{\omega = 1\,\textsf{rev\,s}^{-1}}$ | $\mathsf{= 2\pi\,\textsf{rad\,s}^{-1}}$ |
| $\mathsf{\alpha = 6\,\textsf{rev\,s}^{-2}}$ | $\mathsf{= 12\pi\,\textsf{rad\,s}^{-2}}$ |

:::

:::{card} Worked example: ceiling fan

The blades of a ceiling fan start from rest and, after two revolutions, have an angular speed of $\mathsf{0.50\,rev\,s^{-1}}$.

Convert to radians: $\mathsf{\omega_0 = 0}$, $\mathsf{\omega = 0.50 \times 2\pi = \pi\,rad\,s^{-1}}$, $\mathsf{\theta = 2 \times 2\pi = 4\pi\,rad}$.

Using $\mathsf{\omega^2 - \omega_0^2 = 2\alpha\theta}$:

$$
\mathsf{\alpha = \dfrac{\omega^2}{2\theta} = \dfrac{\pi^2}{8\pi} = \dfrac{\pi}{8} \approx 0.39\,rad\,s^{-2}}
$$

What is the angular speed after **eight revolutions** ($\mathsf{\theta = 16\pi\,rad}$)?

$$
\mathsf{\omega^2 = 0 + 2\alpha\theta = 2 \times \dfrac{\pi}{8} \times 16\pi = 4\pi^2 \;\Rightarrow\; \omega = 2\pi \approx 6.28\,rad\,s^{-1}}
$$

:::

## Practice: Angular Variable Problems

::::{admonition} Try it yourself: electric clock
:class: try-it
:icon: false

The second hand of an electric clock rotates clockwise at constant angular speed, then decelerates uniformly to a stop.

a) What is the sign of the angular velocity $\mathsf{\omega}$ while the hand rotates?

b) What is the sign of the angular acceleration $\mathsf{\alpha}$ as it slows to stop?

:::{admonition} Answer
:class: dropdown

a) Clockwise rotation is **negative** (anticlockwise is positive by convention).

b) The hand is slowing down from a negative $\mathsf{\omega}$ toward zero, so $\mathsf{\alpha}$ must be **positive** (opposite to $\mathsf{\omega}$).

:::

::::

::::{admonition} Try it yourself: Ferris wheel stopping
:class: try-it
:icon: false

A Ferris wheel ($\mathsf{r = 38\,m}$) is rotating at $\mathsf{\omega_0 = 0.0524\,rad\,s^{-1}}$. It decelerates uniformly to rest in $\mathsf{60\,s}$.

a) Find $\mathsf{\alpha}$.

b) How many radians does it rotate while stopping?

c) What is the tangential speed at $\mathsf{t = 30\,s}$?

:::{admonition} Answer
:class: dropdown

a) $\mathsf{\alpha = \dfrac{0 - 0.0524}{60} = -8.73 \times 10^{-4}\,rad\,s^{-2}}$

b) $\mathsf{\theta = \omega_0 t + \dfrac{1}{2}\alpha t^2 = 0.0524 \times 60 + \dfrac{1}{2}(-8.73 \times 10^{-4})(60)^2 = 3.14 - 1.57 = 1.57\,rad}$

c) $\mathsf{\omega_{30} = 0.0524 + (-8.73 \times 10^{-4})(30) = 0.0262\,rad\,s^{-1}}$; $\mathsf{v = r\omega = 38 \times 0.0262 = 1.00\,m\,s^{-1}}$

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

**Worked example: ceiling fan**

Blades start from rest and reach $\mathsf{0.50\,rev\,s^{-1}}$ after $\mathsf{2\,rev}$. Find $\mathsf{\alpha}$ and speed after $\mathsf{8\,rev}$.

```{code-cell} python
import numpy as np

# Starting conditions
omega_0_rev = 0.0           # rev/s
omega_f_rev = 0.50          # rev/s after 2 rev
theta_rev   = 2.0           # revolutions

# Convert to radians
omega_0 = omega_0_rev * 2 * np.pi
omega_f = omega_f_rev * 2 * np.pi
theta   = theta_rev   * 2 * np.pi

# Angular acceleration: omega^2 - omega0^2 = 2*alpha*theta
alpha = (omega_f**2 - omega_0**2) / (2 * theta)
print(f"Angular acceleration: alpha = {alpha:.3f} rad/s²")

# Speed after 8 revolutions
theta_8 = 8 * 2 * np.pi
omega_8 = np.sqrt(omega_0**2 + 2 * alpha * theta_8)
print(f"Angular speed after 8 rev: {omega_8:.3f} rad/s  ({omega_8/(2*np.pi):.3f} rev/s)")
```

**Try it yourself: Ferris wheel**

$\mathsf{\omega_0 = 0.0524\,rad\,s^{-1}}$, decelerates to rest in $\mathsf{60\,s}$, $\mathsf{r = 38\,m}$. Find $\mathsf{\alpha}$, total angle, and tangential speed at $\mathsf{t = 30\,s}$.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
import numpy as np

omega_0 = 0.0524    # initial angular speed (rad/s)
omega_f = 0.0       # final angular speed (rad/s)
t_stop  = 60.0      # time to stop (s)
r       = 38.0      # radius (m)

alpha   = (omega_f - omega_0) / t_stop
print(f"alpha = {alpha:.5f} rad/s²")

theta   = omega_0 * t_stop + 0.5 * alpha * t_stop**2
print(f"Total angle: {theta:.2f} rad  ({theta/(2*np.pi):.3f} rev)")

t = 30.0
omega_30 = omega_0 + alpha * t
v_30     = r * omega_30
print(f"omega at 30 s: {omega_30:.4f} rad/s")
print(f"Tangential speed at 30 s: {v_30:.2f} m/s")
```

:::

::::
