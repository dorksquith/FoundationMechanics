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

Foundation Mechanics (F3207)

## Revision Notes

This chapter's 🔑 topic cards. The full set is on the [Battle Cards](battle_cards.md) page.

:::{embed} #card-alpha
:::

:::{embed} #card-angsuvat
:::

:::{card} From UCM to general rotation

In uniform circular motion ([](06_ucm.md)) the angular speed $\mathsf{\omega}$ was constant. Now we allow $\mathsf{\omega}$ to change — introducing angular acceleration $\mathsf{\alpha}$.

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

The centripetal (radial inward) acceleration from [](06_ucm.md) is still present:

$$
\mathsf{a_c = \dfrac{v^2}{r} = r\omega^2}
$$


```{figure} figures/hand/web/9_arclength.png
:alt: Two dotted concentric circles. An angle theta at the centre is marked between two radii. On the inner circle, radius r_1 and the arc s_1 it cuts off are drawn in navy; on the outer circle, radius r_2 and the longer arc s_2 are drawn in black.
:width: 354px

The same angle $\mathsf{\theta}$ cuts off a longer arc on a bigger circle: $\mathsf{s = r\theta}$, so $\mathsf{s_2 / s_1 = r_2 / r_1}$.
```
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

For **uniform circular motion** ([](06_ucm.md)), $\mathsf{\alpha = 0}$ and these reduce to $\mathsf{\theta = \omega t}$ etc.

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

Convert to radians: $\mathsf{\omega_0 = 0}$, $\mathsf{\omega = 0.50 \times 2\pi = \pi\,rad\,s^{-1}}$, $\mathsf{\theta = 2 \times 2\pi = 4\pi\,rad}$. Using $\mathsf{\omega^2 - \omega_0^2 = 2\alpha\theta}$:

$$
\mathsf{\alpha = \dfrac{\omega^2}{2\theta} = \dfrac{(\pi\,rad\,s^{-1})^2}{2\,(4\pi\,rad)} = \dfrac{\pi}{8}\,rad\,s^{-2} = 0.39\,rad\,s^{-2}}
$$

**What is the angular speed after eight revolutions** ($\mathsf{\theta = 16\pi\,rad}$)?

$$
\begin{aligned} \mathsf{\omega^2} &\mathsf{{}= 0 + 2\alpha\theta = 2 \left(\dfrac{\pi}{8}\,rad\,s^{-2}\right)(16\pi\,rad) = 4\pi^2\,rad^2\,s^{-2}} \\[2ex] \mathsf{\omega} &\mathsf{{}= 2\pi\,rad\,s^{-1} = 6.28\,rad\,s^{-1}} \end{aligned}
$$

:::

## Practice: Angular Variable Problems

Pick your cactus (see [How to revise](intro.md)). The ceiling fan worked example above shows a full solution.

Each answer lists the battle cards it uses. Working shows values rounded to 3 or 4 significant figures, but the calculation keeps every digit until the final answer.

:::::{admonition} 🌵 Warm-up
:class: dropdown cactus
:icon: false

Each problem uses one or two battle cards, like the first part of an exam question.

::::{admonition} Try it yourself: your finger at arm's length
:class: try-it
:icon: false

Hold your index finger out at arm's length, about $\mathsf{0.60\,m}$ from your eye. Your finger is about $\mathsf{1.0\,cm}$ wide. What angle does it cover, in radians and in degrees?

:::{admonition} Answer
:class: dropdown

Cards used: [⚡ arc length, speed and acceleration on a circle](#card-rtheta), [🔧 units and prefixes](#card-units).

The finger is a short arc of a circle centred on your eye:

$$
\mathsf{\theta = \dfrac{s}{r} = \dfrac{0.010\,m}{0.60\,m} = 0.017\,rad \approx 1^\circ}
$$

A handy way to measure small angles in the sky.

:::

::::

::::{admonition} Try it yourself: electric clock
:class: try-it
:icon: false

The second hand of an electric clock turns clockwise at constant angular speed. Then the battery dies and the hand slows uniformly to a stop.

a) What is the sign of the angular velocity $\mathsf{\omega}$ while the hand turns?

b) What is the sign of the angular acceleration $\mathsf{\alpha}$ as it slows down?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 angular velocity](#card-omega), [🔑 angular acceleration](#card-alpha).

a) Clockwise is negative (anticlockwise is positive), so $\mathsf{\omega}$ is negative.

b) The hand slows from a negative $\mathsf{\omega}$ towards zero, so $\mathsf{\alpha}$ points the other way: it is positive.

:::

::::

:::::

:::::{admonition} 🌵🌵 Exam style
:class: dropdown cactus
:icon: false

Each problem has several steps and needs more than one battle card, like a whole exam question.

::::{admonition} Try it yourself: Ferris wheel stopping
:class: try-it
:icon: false

A Ferris wheel of radius $\mathsf{38\,m}$ turns at $\mathsf{\omega_0 = 0.0524\,rad\,s^{-1}}$. It slows uniformly to rest in $\mathsf{60\,s}$.

a) Find $\mathsf{\alpha}$.

b) Through what angle does it turn while stopping?

c) What is the tangential speed of a seat at $\mathsf{t = 30\,s}$?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 angular acceleration](#card-alpha), [🔑 angular suvat](#card-angsuvat), [⚡ arc length, speed and acceleration on a circle](#card-rtheta).

a) $\mathsf{\alpha = \dfrac{0 - 0.0524\,rad\,s^{-1}}{60\,s} = -8.73 \times 10^{-4}\,rad\,s^{-2}}$

b)
$$
\begin{aligned} \mathsf{\theta} &\mathsf{{}= \omega_0 t + \dfrac{1}{2}\alpha t^2} \\[2ex] &\mathsf{{}= (0.0524\,rad\,s^{-1})(60\,s) + \dfrac{1}{2}(-8.73 \times 10^{-4}\,rad\,s^{-2})(60\,s)^2} \\[2ex] &\mathsf{{}= 3.14\,rad - 1.57\,rad = 1.57\,rad} \end{aligned}
$$

c)
$$
\begin{aligned} \mathsf{\omega_{30}} &\mathsf{{}= 0.0524\,rad\,s^{-1} + (-8.73 \times 10^{-4}\,rad\,s^{-2})(30\,s) = 0.0262\,rad\,s^{-1}} \\[1ex] \mathsf{v} &\mathsf{{}= r\omega = (38\,m)(0.0262\,rad\,s^{-1}) = 1.00\,m\,s^{-1}} \end{aligned}
$$

:::

::::

::::{admonition} Try it yourself: lawn mower blade
:class: try-it
:icon: false

The blade of a lawn mower turns at $\mathsf{17\,rev\,s^{-1}}$. The tip of the blade moves at $\mathsf{32\,m\,s^{-1}}$.

a) Find the radius of the blade.

b) Find the centripetal acceleration of the tip.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 period](#card-period), [⚡ arc length, speed and acceleration on a circle](#card-rtheta), [⚡ centripetal acceleration and force](#card-centripetal).

a) Convert to radians first: $\mathsf{\omega = 17 \times 2\pi\,rad\,s^{-1} = 107\,rad\,s^{-1}}$.

$$
\mathsf{r = \dfrac{v}{\omega} = \dfrac{32\,m\,s^{-1}}{107\,rad\,s^{-1}} = 0.30\,m}
$$

b)
$$
\mathsf{a_c = \dfrac{v^2}{r} = \dfrac{(32\,m\,s^{-1})^2}{0.30\,m} = 3.4 \times 10^3\,m\,s^{-2}}
$$

That is about 350 times $\mathsf{g}$.

:::

::::

:::::

:::::{admonition} 🌵🌵🌵 Going further
:class: dropdown cactus
:icon: false

Not examined: something extra for the curious.

::::{admonition} Going further: how long does the Sun take to move its own width?
:class: try-it
:icon: false

The Sun's disc covers an angle of $\mathsf{9.28 \times 10^{-3}\,rad}$ in the sky. The Earth turns once every 24 hours. How long does the Sun take to move across the sky by its own width?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 angular velocity](#card-omega), [🔑 period](#card-period).

$$
\begin{aligned} \mathsf{\omega} &\mathsf{{}= \dfrac{2\pi\,rad}{86\,400\,s} = 7.27 \times 10^{-5}\,rad\,s^{-1}} \\[2ex] \mathsf{t} &\mathsf{{}= \dfrac{\Delta\theta}{\omega} = \dfrac{9.28 \times 10^{-3}\,rad}{7.27 \times 10^{-5}\,rad\,s^{-1}} = 128\,s} \end{aligned}
$$

About two minutes: watch a sunset and you can see it.

:::

::::

:::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

[Open this chapter's Python examples in Google Colab](https://colab.research.google.com/github/dorksquith/FoundationMechanics/blob/main/notebooks/09_angular_vars.ipynb) (runs in your browser, nothing to install). See [](optional-python.md) for how it works.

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
