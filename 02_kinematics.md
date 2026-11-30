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

# Kinematics

Week 2 — Foundation Mechanics (F3207)

## Revision Notes

:::{card} The suvat variables

We describe **1D motion** using five variables:

| Symbol | Quantity | SI unit |
|--------|----------|---------|
| $\mathsf{s}$ | displacement | m |
| $\mathsf{u}$ | initial velocity | m s⁻¹ |
| $\mathsf{v}$ | final velocity | m s⁻¹ |
| $\mathsf{a}$ | acceleration | m s⁻² |
| $\mathsf{t}$ | time | s |

All five variables are signed scalar components: their sign is determined by your choice of positive direction.

:::

::::{card} The suvat equations

For **constant acceleration** only, three equations link all five variables:

:::{tip} ✅ Provided on the front page of the exam
:icon: false

$$
\mathsf{s = ut + \dfrac{1}{2}at^2}
$$

$$
\mathsf{v = u + at}
$$

$$
\mathsf{v^2 - u^2 = 2as}
$$

:::

**Trick:** each equation contains four of the five variables — choose the one that includes your three knowns and your unknown. The fifth variable simply does not appear.

::::

::::{card} Average vs instantaneous velocity

**Average velocity** over a time interval $\mathsf{\Delta t}$:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\langle\vec{v}\rangle = \dfrac{\Delta \vec{s}}{\Delta t}}
$$

:::

The angle brackets $\mathsf{\langle\;\rangle}$ mean "the average of". We use them for the average of a vector because putting a bar over the vector arrow, $\mathsf{\bar{\vec{v}}}$, is confusing.

**Instantaneous velocity** is the limit as $\mathsf{\Delta t \to 0}$ (the derivative $\mathsf{\dfrac{d\vec{s}}{dt}}$). No calculus is needed in this module — the suvat equations assume constant acceleration, so in 1D the instantaneous velocity component at any time is just $\mathsf{v = u + at}$.

::::

:::{tip} ✅ Provided on the front page of the exam
:icon: false

Near Earth's surface:

$$
\mathsf{g = 9.81\,m\,s^{-2}}
$$

:::

For free-fall: $\mathsf{\vec{a} = -g\,\hat{\jmath}}$ (taking $\mathsf{\hat{\jmath}}$ as upward).

:::{card} Displacement–time and velocity–time graphs

| Graph | Gradient | Area under curve |
|-------|----------|-----------------|
| Displacement–time | velocity | — |
| Velocity–time | acceleration | displacement |

A straight velocity–time graph means constant acceleration (suvat applies). A curved graph means changing acceleration.

:::

:::{card} Worked example: runway take-off

An aeroplane starts from rest and accelerates uniformly. In the first second it travels $\mathsf{2.20\,m}$.

**Find the acceleration:**

Known: $\mathsf{s = 2.20\,m}$, $\mathsf{u = 0}$, $\mathsf{t = 1.00\,s}$. Use $\mathsf{s = ut + \dfrac{1}{2}at^2}$:

$$
\mathsf{2.20 = 0 + \dfrac{1}{2}\,a\,(1.00)^2 \;\Rightarrow\; a = 4.40\,m\,s^{-2}}
$$

**Find the speed after 4.00 s:**

$$
\mathsf{v = u + at = 0 + 4.40 \times 4.00 = 17.6\,m\,s^{-1}}
$$

:::

## Practice: Kinematics Problems

::::{card} Worked example: stone thrown upward

An astronaut on a distant planet throws a stone straight upward with initial velocity $\mathsf{\vec{u} = 17.0\,m\,s^{-1}\,\hat{\jmath}}$ and catches it again after $\mathsf{20.0\,s}$.

Taking $\mathsf{\hat{\jmath}}$ as upward, the y-components are $\mathsf{u_y = 17.0\,m\,s^{-1}}$ and $\mathsf{v_y = 0}$ at maximum height. The stone returns to the astronaut's hand at the same height with the same speed, so the upward and downward halves take equal time: maximum height occurs at $\mathsf{t = 20.0/2 = 10.0\,s}$.

Using $\mathsf{v_y = u_y + a_y t}$:

$$
\mathsf{a_y = \dfrac{v_y - u_y}{t} = \dfrac{0 - 17.0}{10.0} = -1.70\,m\,s^{-2}}
$$

So $\mathsf{\vec{a} = -1.70\,m\,s^{-2}\,\hat{\jmath}}$ — the gravitational acceleration on this planet has magnitude $\mathsf{1.70\,m\,s^{-2}}$, weaker than Earth's $\mathsf{9.81\,m\,s^{-2}}$.

::::

::::{admonition} Try it yourself: braking car
:class: try-it
:icon: false

A car travelling at $\mathsf{30.0\,m\,s^{-1}}$ applies its brakes uniformly and comes to rest. The braking takes $\mathsf{6.00\,s}$.

a) What is the acceleration of the car?

b) How far does it travel while braking?

:::{admonition} Answer
:class: dropdown

Taking the direction of travel as the positive $\mathsf{x}$-direction, and noting that the car comes to rest so $\mathsf{v_x = 0}$:

a) $\mathsf{v_x = u_x + a_x t \;\Rightarrow\; 0 = 30.0 + a_x \times 6.00 \;\Rightarrow\; a_x = -5.00\,m\,s^{-2}}$

b) $\mathsf{s_x = u_x t + \dfrac{1}{2}a_x t^2 = 30.0 \times 6.00 + \dfrac{1}{2}(-5.00)(6.00)^2 = 180 - 90 = 90.0\,m}$

:::

::::

::::{admonition} Try it yourself: falling object
:class: try-it
:icon: false

A ball is dropped from rest at the top of a cliff and hits the ground after $\mathsf{3.50\,s}$. Use $\mathsf{g = 9.81\,m\,s^{-2}}$.

a) How high is the cliff?

b) What is the speed of the ball just before it hits the ground?

:::{admonition} Answer
:class: dropdown

Taking downward as the positive $\mathsf{y}$-direction, $\mathsf{u_y = 0}$ and $\mathsf{a_y = 9.81\,m\,s^{-2}}$:

a) $\mathsf{s_y = u_y t + \dfrac{1}{2}a_y t^2 = 0 + \dfrac{1}{2}(9.81)(3.50)^2 = 60.1\,m}$

b) $\mathsf{v_y = u_y + a_y t = 0 + 9.81 \times 3.50 = 34.3\,m\,s^{-1}}$, so the speed is $\mathsf{34.3\,m\,s^{-1}}$.

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

**Worked example: runway take-off**

An aeroplane starts from rest; in the first second it travels 2.20 m. Find the acceleration and speed after 4.00 s.

```{code-cell} python
# Known quantities
s = 2.20   # displacement in first second (m)
u = 0      # starts from rest (m/s)
t1 = 1.00  # time for first displacement (s)

# Find acceleration using s = u*t + 0.5*a*t^2
a = 2 * (s - u * t1) / t1**2
print(f"Acceleration: a = {a:.2f} m/s²")

# Find speed after 4.00 s
t2 = 4.00
v = u + a * t2
print(f"Speed after {t2} s: v = {v:.1f} m/s")
```

**Try it yourself: braking car**

A car travelling at $\mathsf{30.0\,m\,s^{-1}}$ applies its brakes uniformly for $\mathsf{6.00\,s}$. Find the acceleration and stopping distance.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
u = 30.0   # initial speed (m/s)
v = 0.0    # final speed (m/s)
t = 6.00   # time to stop (s)

a = (v - u) / t
print(f"Acceleration: {a:.2f} m/s²")

s = u * t + 0.5 * a * t**2
print(f"Stopping distance: {s:.1f} m")
```

:::

::::
