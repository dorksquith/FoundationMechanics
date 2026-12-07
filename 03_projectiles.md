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

Foundation Mechanics (F3207)

## Revision Notes

This chapter's 🔑 topic cards. The full set is on the [Battle Cards](battle_cards.md) page.

:::{embed} #card-projectiles
:::

:::{card} The key idea: treat x and y independently

A projectile moves in 2D. The secret is to split the motion into two **independent** 1D problems.

We take $\mathsf{\hat{\jmath}}$ as upward throughout, so $\mathsf{\vec{a} = -g\,\hat{\jmath}}$ and the y-component of acceleration is $\mathsf{a_y = -9.81\,m\,s^{-2}}$.

- **Horizontal (x):** no air resistance, so $\mathsf{a_x = 0}$ — the x-velocity is constant.
- **Vertical (y):** gravity acts downward, so $\mathsf{a_y = -9.81\,m\,s^{-2}}$.

Both directions share the same time $\mathsf{t}$.


```{figure} figures/hand/web/3_projectile.png
:alt: A dotted parabola for a projectile launched from the left at angle theta. At several points along the path, blue arrows show the horizontal velocity component v_x, the same length everywhere, and the vertical component v_y, which shrinks to zero at the top (labelled v_y = 0) and grows downward afterwards. The path ends below the launch height, where v_y is longest. At the top, a free-body sketch shows a red arrow F_g and a green double arrow ma, both pointing down.
:width: 706px

Along the path, $\mathsf{v_x}$ never changes, while $\mathsf{v_y}$ falls to zero at the top and then grows downward. The only force is gravity, so the acceleration always points down.
```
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

A diver leaves a board $\mathsf{3.0\,m}$ above a pool, hitting the water at $\mathsf{8.4\,m\,s^{-1}}$ at $\mathsf{80^\circ}$ below the horizontal. **Find the initial speed and launch angle.**

**Strategy:** since $\mathsf{a_x = 0}$, the x-velocity is constant, so $\mathsf{u_x = v_x}$. For y, use $\mathsf{v_y^2 - u_y^2 = 2a_y s_y}$ with the known final state.

The final velocity components, taking upward as positive (the diver moves down and to the right):

$$
\begin{aligned} \mathsf{v_x} &\mathsf{{}= (8.4\,m\,s^{-1})\,\textsf{cos}\,80^\circ = 1.46\,m\,s^{-1}} \\[1ex] \mathsf{v_y} &\mathsf{{}= -(8.4\,m\,s^{-1})\,\textsf{sin}\,80^\circ = -8.27\,m\,s^{-1}} \end{aligned}
$$

Since $\mathsf{a_x = 0}$: $\mathsf{u_x = v_x = 1.46\,m\,s^{-1}}$.

For y, with $\mathsf{s_y = -3.0\,m}$ (the board is above the pool) and $\mathsf{a_y = -9.81\,m\,s^{-2}}$:

$$
\begin{aligned} \mathsf{u_y} &\mathsf{{}= \sqrt{v_y^2 - 2a_y s_y}} \\[1ex] &\mathsf{{}= \sqrt{(-8.27\,m\,s^{-1})^2 - 2\,(-9.81\,m\,s^{-2})(-3.0\,m)}} \\[1ex] &\mathsf{{}= \sqrt{68.4 - 58.9}\,m\,s^{-1} = 3.09\,m\,s^{-1}} \end{aligned}
$$

Initial speed and launch angle above the horizontal:

$$
\begin{aligned} \mathsf{u} &\mathsf{{}= \sqrt{u_x^2 + u_y^2} = \sqrt{(1.46\,m\,s^{-1})^2 + (3.09\,m\,s^{-1})^2} = 3.42\,m\,s^{-1}} \\[2ex] \mathsf{\theta} &\mathsf{{}= \textsf{tan}^{-1}\!\left(\dfrac{3.09}{1.46}\right) = 64.8^\circ} \end{aligned}
$$

:::

## Practice: Projectile Problems

Pick your cactus (see [How to revise](intro.md)). The diver worked example above shows a full solution.

Each answer lists the battle cards it uses. Working shows values rounded to 3 or 4 significant figures, but the calculation keeps every digit until the final answer.

:::::{admonition} 🌵 Warm-up
:class: dropdown cactus
:icon: false

Each problem uses one or two battle cards, like the first part of an exam question.

::::{admonition} Try it yourself: launch components
:class: try-it
:icon: false

A ball is launched at $\mathsf{15.0\,m\,s^{-1}}$ at $\mathsf{40.0^\circ}$ above the horizontal. Find the horizontal and vertical components of its initial velocity.

:::{admonition} Answer
:class: dropdown

Cards used: [⚡ resolving into components](#card-components), [⚡ SOH-CAH-TOA](#card-sohcahtoa).

$$
\begin{aligned} \mathsf{u_x} &\mathsf{{}= u\,\textsf{cos}\,\theta = (15.0\,m\,s^{-1})\,\textsf{cos}\,40.0^\circ = 11.5\,m\,s^{-1}} \\[1ex] \mathsf{u_y} &\mathsf{{}= u\,\textsf{sin}\,\theta = (15.0\,m\,s^{-1})\,\textsf{sin}\,40.0^\circ = 9.64\,m\,s^{-1}} \end{aligned}
$$

:::

::::

::::{admonition} Try it yourself: horizontal launch
:class: try-it
:icon: false

A ball is kicked horizontally from a table $\mathsf{1.20\,m}$ high with speed $\mathsf{5.00\,m\,s^{-1}}$.

a) How long does it take to reach the floor?

b) How far from the table does it land?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 projectiles](#card-projectiles), [⚡ suvat](#card-suvat).

```{figure} figures/hand/web/3_fbd_projectile.png
:alt: Left: the dotted path of a ball in flight. Right: its free-body diagram, a dot with a single red arrow F_g pointing down, and a green double arrow ma also pointing down. There is no forward force.
:width: 580px

In flight, the only force is gravity. There is no forward force keeping the ball moving sideways.
```

Taking downward as positive for y: $\mathsf{u_y = 0}$ and $\mathsf{a_y = 9.81\,m\,s^{-2}}$.

a)
$$
\begin{aligned} \mathsf{s_y} &\mathsf{{}= \dfrac{1}{2}a_y t^2} \\[2ex] \mathsf{t} &\mathsf{{}= \sqrt{\dfrac{2s_y}{a_y}} = \sqrt{\dfrac{2\,(1.20\,m)}{9.81\,m\,s^{-2}}} = 0.495\,s} \end{aligned}
$$

b) $\mathsf{s_x = u_x t = (5.00\,m\,s^{-1})(0.495\,s) = 2.47\,m}$

:::

::::

:::::

:::::{admonition} 🌵🌵 Exam style
:class: dropdown cactus
:icon: false

Each problem has several steps and needs more than one battle card, like a whole exam question.

::::{admonition} Try it yourself: angled launch
:class: try-it
:icon: false

A ball is launched at $\mathsf{20.0\,m\,s^{-1}}$ at $\mathsf{35^\circ}$ above the horizontal from level ground.

a) Write down $\mathsf{u_x}$ and $\mathsf{u_y}$.

b) How long is the ball in the air?

c) What is the horizontal range?

:::{admonition} Answer
:class: dropdown

Cards used: [⚡ resolving into components](#card-components), [🔑 projectiles](#card-projectiles), [⚡ suvat](#card-suvat).

a) $\mathsf{u_x = (20.0\,m\,s^{-1})\,\textsf{cos}\,35^\circ = 16.4\,m\,s^{-1}}$ and $\mathsf{u_y = (20.0\,m\,s^{-1})\,\textsf{sin}\,35^\circ = 11.5\,m\,s^{-1}}$

b) Taking upward as positive, $\mathsf{a_y = -9.81\,m\,s^{-2}}$. At landing $\mathsf{s_y = 0}$:

$$
\begin{aligned} \mathsf{0} &\mathsf{{}= u_y t + \dfrac{1}{2}a_y t^2 = t\left(u_y + \dfrac{1}{2}a_y t\right)} \\[2ex] \mathsf{t} &\mathsf{{}= -\dfrac{2u_y}{a_y} = -\dfrac{2\,(11.5\,m\,s^{-1})}{-9.81\,m\,s^{-2}} = 2.34\,s} \end{aligned}
$$

The other solution, $\mathsf{t = 0}$, is the launch.

c) $\mathsf{s_x = u_x t = (16.4\,m\,s^{-1})(2.34\,s) = 38.4\,m}$

:::

::::

::::{admonition} Try it yourself: stone off a cliff
:class: try-it
:icon: false

A stone is thrown horizontally at $\mathsf{12.0\,m\,s^{-1}}$ from the top of a cliff $\mathsf{20.0\,m}$ high.

a) How long does it take to reach the ground?

b) How far from the foot of the cliff does it land?

c) What are its speed and direction just before it lands?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 projectiles](#card-projectiles), [⚡ suvat](#card-suvat), [🔑 vector magnitude](#card-magnitude), [🔑 direction of a vector](#card-direction).

Taking downward as positive for y: $\mathsf{u_y = 0}$, $\mathsf{a_y = 9.81\,m\,s^{-2}}$, $\mathsf{s_y = 20.0\,m}$.

a) $\mathsf{t = \sqrt{\dfrac{2s_y}{a_y}} = \sqrt{\dfrac{2\,(20.0\,m)}{9.81\,m\,s^{-2}}} = 2.02\,s}$

b) $\mathsf{s_x = u_x t = (12.0\,m\,s^{-1})(2.02\,s) = 24.2\,m}$

c) The horizontal velocity is still $\mathsf{12.0\,m\,s^{-1}}$. The vertical velocity:

$$
\begin{aligned} \mathsf{v_y} &\mathsf{{}= \sqrt{2a_y s_y} = \sqrt{2\,(9.81\,m\,s^{-2})(20.0\,m)} = 19.8\,m\,s^{-1}} \\[1ex] \mathsf{v} &\mathsf{{}= \sqrt{(12.0\,m\,s^{-1})^2 + (19.8\,m\,s^{-1})^2} = 23.2\,m\,s^{-1}} \\[2ex] \mathsf{\theta} &\mathsf{{}= \textsf{tan}^{-1}\!\left(\dfrac{19.8}{12.0}\right) = 58.8^\circ \textsf{ below the horizontal}} \end{aligned}
$$

:::

::::

:::::

:::::{admonition} 🌵🌵🌵 Going further
:class: dropdown cactus
:icon: false

Not examined: something extra for the curious.

::::{admonition} Going further: why is 45° the best angle?
:class: try-it
:icon: false

A ball is launched from level ground at speed $\mathsf{u}$ and angle $\mathsf{\theta}$. Ignore air resistance.

a) Show that the range is $\mathsf{R = \dfrac{u^2\,\textsf{sin}\,2\theta}{g}}$. (You may use $\mathsf{2\,\textsf{sin}\,\theta\,\textsf{cos}\,\theta = \textsf{sin}\,2\theta}$.)

b) Which angle gives the longest range? Find that range for $\mathsf{u = 20.0\,m\,s^{-1}}$.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 projectiles](#card-projectiles), [⚡ resolving into components](#card-components).

a) The time of flight is $\mathsf{t = \dfrac{2u\,\textsf{sin}\,\theta}{g}}$ (as in the angled launch problem). Then:

$$
\mathsf{R = u_x t = u\,\textsf{cos}\,\theta \cdot \dfrac{2u\,\textsf{sin}\,\theta}{g} = \dfrac{u^2\,\textsf{sin}\,2\theta}{g}}
$$

b) $\mathsf{\textsf{sin}\,2\theta}$ is largest (equal to 1) when $\mathsf{2\theta = 90^\circ}$, so $\mathsf{\theta = 45^\circ}$:

$$
\mathsf{R_{\textsf{max}} = \dfrac{(20.0\,m\,s^{-1})^2}{9.81\,m\,s^{-2}} = 40.8\,m}
$$

Compare 38.4 m at 35° in the angled launch problem. Real balls go less far, and their best angle is lower, because of air resistance.

:::

::::

:::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

[Open this chapter's Python examples in Google Colab](https://colab.research.google.com/github/dorksquith/FoundationMechanics/blob/main/notebooks/03_projectiles.ipynb) (runs in your browser, nothing to install). See [](optional-python.md) for how it works.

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
