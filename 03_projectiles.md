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

# Projectiles

Week 3 — Foundation Mechanics (F3207)

## Revision Notes

:::{card} The key idea: treat x and y independently

A projectile moves in 2D. The secret is to split the motion into two **independent** 1D problems.

We take $\mathsf{\hat{\jmath}}$ as upward throughout, so $\mathsf{\vec{a} = -g\,\hat{\jmath}}$ and the y-component of acceleration is $\mathsf{a_y = -9.81\,m\,s^{-2}}$.

- **Horizontal (x):** no air resistance, so $\mathsf{a_x = 0}$ — the x-velocity is constant.
- **Vertical (y):** gravity acts downward, so $\mathsf{a_y = -9.81\,m\,s^{-2}}$.

Both directions share the same time $\mathsf{t}$.

:::

::::{card} Setting up a suvat table

For each direction, write out your five variables (all signed scalar components):

:::{tip} ★ Need to know
:icon: false

| | $\mathsf{x}$ direction | $\mathsf{y}$ direction |
|--|--|--|
| $\mathsf{s}$ | $\mathsf{s_x}$ | $\mathsf{s_y}$ |
| $\mathsf{u}$ | $\mathsf{u_x = u\,\textsf{cos}\,\theta}$ | $\mathsf{u_y = u\,\textsf{sin}\,\theta}$ |
| $\mathsf{v}$ | $\mathsf{v_x}$ | $\mathsf{v_y}$ |
| $\mathsf{a}$ | $\mathsf{a_x = 0}$ | $\mathsf{a_y = -9.81\,m\,s^{-2}}$ |
| $\mathsf{t}$ | $\mathsf{t}$ | $\mathsf{t}$ |

:::

::::

::::{card} Decomposing initial velocity

If the projectile is launched at speed $\mathsf{u}$ at angle $\mathsf{\theta}$ above the horizontal:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{u_x = u\,\textsf{cos}\,\theta, \qquad u_y = u\,\textsf{sin}\,\theta}
$$

:::

This comes directly from SOH-CAH-TOA. The horizontal component uses cosine (adjacent/hypotenuse) and the vertical uses sine (opposite/hypotenuse).

::::

:::{tip} ✅ Provided on the front page of the exam
:icon: false

The suvat equations apply in each direction separately:

$$
\mathsf{s = ut + \dfrac{1}{2}at^2}, \quad \mathsf{v = u + at}, \quad \mathsf{v^2 - u^2 = 2as}
$$

:::

:::{tip} ✅ Provided on the front page of the exam
:icon: false

$$
\mathsf{g = 9.81\,m\,s^{-2}}
$$

:::

:::{card} Worked example: diver

A diver leaves a board $\mathsf{3.0\,m}$ above a pool, hitting the water at $\mathsf{8.4\,m\,s^{-1}}$ at $\mathsf{80^\circ}$ below the horizontal.

**Find the initial speed and launch angle.**

**Strategy:** since $\mathsf{a_x = 0}$, the x-velocity is constant throughout, so $\mathsf{u_x = v_x}$. For y, we use $\mathsf{v_y^2 = u_y^2 + 2a_y s_y}$ with the known final state.

The final velocity components (upward positive, diver moving down and to the right at $\mathsf{80^\circ}$ below horizontal):

$$
\mathsf{v_x = 8.4\,\textsf{cos}(80^\circ) = 1.46\,m\,s^{-1}, \qquad v_y = -8.4\,\textsf{sin}(80^\circ) = -8.27\,m\,s^{-1}}
$$

Since $\mathsf{a_x = 0}$: $\mathsf{u_x = v_x = 1.46\,m\,s^{-1}}$.

For $\mathsf{y}$, with $\mathsf{s_y = -3.0\,m}$ (board is above pool) and $\mathsf{a_y = -9.81\,m\,s^{-2}}$:

$$
\mathsf{u_y = \sqrt{v_y^2 - 2a_y s_y} = \sqrt{(-8.272)^2 - 2(-9.81)(-3.0)} = \sqrt{68.43 - 58.86} = \sqrt{9.57} = 3.09\,m\,s^{-1}}
$$

Initial speed:

$$
\mathsf{u = \sqrt{u_x^2 + u_y^2} = \sqrt{1.459^2 + 3.094^2} = \sqrt{2.128 + 9.573} = 3.42\,m\,s^{-1}}
$$

Launch angle above horizontal:

$$
\mathsf{\theta = \textsf{tan}^{-1}\!\left(\dfrac{u_y}{u_x}\right) = \textsf{tan}^{-1}\!\left(\dfrac{3.094}{1.459}\right) \approx 64.8^\circ}
$$

:::

## Practice: Projectile Problems

::::{admonition} Try it yourself: horizontal launch
:class: try-it
:icon: false

A ball is kicked horizontally from a table $\mathsf{1.20\,m}$ high with speed $\mathsf{5.00\,m\,s^{-1}}$.

a) How long does it take to reach the floor?

b) How far from the table does it land?

:::{admonition} Answer
:class: dropdown

Taking downward as the positive $\mathsf{y}$-direction, $\mathsf{u_y = 0}$ and $\mathsf{a_y = 9.81\,m\,s^{-2}}$:

a) $\mathsf{s_y = u_y t + \dfrac{1}{2}a_y t^2 = \dfrac{1}{2}(9.81)t^2}$, so:

$$
\mathsf{t = \sqrt{\dfrac{2s_y}{a_y}} = \sqrt{\dfrac{2 \times 1.20}{9.81}} = 0.495\,s}
$$

b) $\mathsf{s_x = u_x t = 5.00 \times 0.495 = 2.47\,m}$

:::

::::

::::{admonition} Try it yourself: angled launch
:class: try-it
:icon: false

A ball is launched at $\mathsf{20.0\,m\,s^{-1}}$ at $\mathsf{35^\circ}$ above the horizontal from level ground.

a) Write down $\mathsf{u_x}$ and $\mathsf{u_y}$.

b) How long is the ball in the air?

c) What is the horizontal range?

:::{admonition} Answer
:class: dropdown

a) $\mathsf{u_x = 20.0\,\textsf{cos}(35^\circ) = 16.4\,m\,s^{-1}}$, $\mathsf{u_y = 20.0\,\textsf{sin}(35^\circ) = 11.5\,m\,s^{-1}}$

b) Taking upward as positive, $\mathsf{a_y = -9.81\,m\,s^{-2}}$. At landing $\mathsf{s_y = 0}$:

$$
\mathsf{s_y = u_y t + \dfrac{1}{2}a_y t^2 = t\!\left(u_y + \dfrac{1}{2}a_y t\right) = 0}
$$

This factors into $\mathsf{t = 0}$ (the launch) and $\mathsf{t = -\dfrac{2u_y}{a_y}}$ (the landing). Taking the landing solution:

$$
\mathsf{t = -\dfrac{2u_y}{a_y} = -\dfrac{2 \times 11.5}{-9.81} = 2.34\,s}
$$

c) $\mathsf{s_x = u_x t = 16.4 \times 2.34 = 38.4\,m}$

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

**Worked example: horizontal launch**

A ball is kicked horizontally at $\mathsf{5.00\,m\,s^{-1}}$ from a table $\mathsf{1.20\,m}$ high. Find the time of flight and horizontal range.

Python first used in this example:

| Python syntax | Explanation |
| --- | --- |
| `import numpy as np` | load the numpy library so we can use `np.sqrt`, `np.sin`, `np.cos` etc. |
| `np.sqrt(x)` | $\mathsf{\sqrt{x}}$ |

```{code-cell} python
import numpy as np

# Horizontal launch from height h
u_x = 5.00    # horizontal speed (m/s)
h   = 1.20    # height of table (m)
g   = 9.81    # gravitational acceleration (m/s²)

# Time to fall: h = 0.5*g*t^2
t = np.sqrt(2 * h / g)
print(f"Time of flight: {t:.3f} s")

# Horizontal range
s_x = u_x * t
print(f"Horizontal range: {s_x:.2f} m")
```

**Try it yourself: angled launch**

A ball is launched at $\mathsf{20.0\,m\,s^{-1}}$ at $\mathsf{35^\circ}$ above horizontal from level ground. Find the time of flight and range.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
import numpy as np

u    = 20.0                        # launch speed (m/s)
deg  = 35.0                        # launch angle (degrees)
g    = 9.81                        # (m/s²)

theta = np.radians(deg)
u_x   = u * np.cos(theta)
u_y   = u * np.sin(theta)

# Time of flight: s_y = u_y*t + 0.5*a_y*t^2 = 0, a_y = -g  =>  t = 2*u_y/g
t = 2 * u_y / g
print(f"Time of flight: {t:.2f} s")

s_x = u_x * t
print(f"Horizontal range: {s_x:.1f} m")
```

:::

::::
