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

Foundation Mechanics (F3207)

## Revision Notes

This chapter's 🔑 topic cards. The full set is on the [Battle Cards](battle_cards.md) page.

:::{embed} #card-avgvel
:::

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


```{figure} figures/hand/web/2_graphs.png
:alt: Three rows of graphs, labelled constant velocity, slowing down and speeding up. Each row has a position-time graph beside the matching velocity-time graph, with two cases: a navy dashed line and a black dotted line. Constant velocity: position is a straight line and velocity is horizontal. Slowing down: position curves and levels off and velocity is a straight line heading to zero. Speeding up: position curves ever more steeply and velocity is a straight line moving away from zero.
:width: 613px

Position–time graphs (left) and the matching velocity–time graphs (right): constant velocity, slowing down to rest, and speeding up. The gradient of each position–time graph is the velocity.
```
:::

:::{card} Worked example: runway take-off

An aeroplane starts from rest and accelerates uniformly. In the first second it travels $\mathsf{2.20\,m}$.

**Find the acceleration.** Known: $\mathsf{s = 2.20\,m}$, $\mathsf{u = 0}$, $\mathsf{t = 1.00\,s}$. Use $\mathsf{s = ut + \dfrac{1}{2}at^2}$:

$$
\begin{aligned} \mathsf{2.20\,m} &\mathsf{{}= 0 + \dfrac{1}{2}\,a\,(1.00\,s)^2} \\[2ex] \mathsf{a} &\mathsf{{}= 4.40\,m\,s^{-2}} \end{aligned}
$$

**Find the speed after 4.00 s:**

$$
\mathsf{v = u + at = 0 + (4.40\,m\,s^{-2})(4.00\,s) = 17.6\,m\,s^{-1}}
$$

:::

## Practice: Kinematics Problems

Pick your cactus (see [How to revise](intro.md)). The worked examples above and below show full solutions.

::::{card} Worked example: stone thrown upward

An astronaut on a distant planet throws a stone straight upward with initial velocity $\mathsf{\vec{u} = 17.0\,m\,s^{-1}\,\hat{\jmath}}$ and catches it again after $\mathsf{20.0\,s}$.

Taking $\mathsf{\hat{\jmath}}$ as upward, $\mathsf{u_y = 17.0\,m\,s^{-1}}$ and $\mathsf{v_y = 0}$ at maximum height. The stone returns to the same height with the same speed, so the way up and the way down take equal times: the top is at $\mathsf{t = 10.0\,s}$.

Using $\mathsf{v_y = u_y + a_y t}$:

$$
\mathsf{a_y = \dfrac{v_y - u_y}{t} = \dfrac{0 - 17.0\,m\,s^{-1}}{10.0\,s} = -1.70\,m\,s^{-2}}
$$

So $\mathsf{\vec{a} = -1.70\,m\,s^{-2}\,\hat{\jmath}}$: the gravitational acceleration on this planet has magnitude $\mathsf{1.70\,m\,s^{-2}}$, weaker than Earth's $\mathsf{9.81\,m\,s^{-2}}$.

::::

Each answer lists the battle cards it uses. Working shows values rounded to 3 or 4 significant figures, but the calculation keeps every digit until the final answer.

:::::{admonition} 🌵 Warm-up
:class: dropdown cactus
:icon: false

Each problem uses one or two battle cards, like the first part of an exam question.

::::{admonition} Try it yourself: braking car
:class: try-it
:icon: false

A car travelling at $\mathsf{30.0\,m\,s^{-1}}$ applies its brakes uniformly and comes to rest. The braking takes $\mathsf{6.00\,s}$.

a) What is the acceleration of the car?

b) How far does it travel while braking?

:::{admonition} Answer
:class: dropdown

Cards used: [⚡ suvat](#card-suvat).

Taking the direction of travel as positive, and noting that the car comes to rest so $\mathsf{v = 0}$:

a)
$$
\begin{aligned} \mathsf{v} &\mathsf{{}= u + at} \\[1ex] \mathsf{0} &\mathsf{{}= 30.0\,m\,s^{-1} + a\,(6.00\,s)} \\[1ex] \mathsf{a} &\mathsf{{}= -5.00\,m\,s^{-2}} \end{aligned}
$$

b)
$$
\begin{aligned} \mathsf{s} &\mathsf{{}= ut + \dfrac{1}{2}at^2} \\[2ex] &\mathsf{{}= (30.0\,m\,s^{-1})(6.00\,s) + \dfrac{1}{2}(-5.00\,m\,s^{-2})(6.00\,s)^2} \\[2ex] &\mathsf{{}= 180\,m - 90\,m = 90.0\,m} \end{aligned}
$$

:::

::::

::::{admonition} Try it yourself: falling object
:class: try-it
:icon: false

A ball is dropped from rest at the top of a cliff and hits the ground after $\mathsf{3.50\,s}$.

a) How high is the cliff?

b) What is the speed of the ball just before it hits the ground?

:::{admonition} Answer
:class: dropdown

Cards used: [⚡ suvat](#card-suvat), [⚡ g](#card-g).

Taking downward as positive, $\mathsf{u = 0}$ and $\mathsf{a = 9.81\,m\,s^{-2}}$:

a)
$$
\mathsf{s = ut + \dfrac{1}{2}at^2 = 0 + \dfrac{1}{2}(9.81\,m\,s^{-2})(3.50\,s)^2 = 60.1\,m}
$$

b)
$$
\mathsf{v = u + at = 0 + (9.81\,m\,s^{-2})(3.50\,s) = 34.3\,m\,s^{-1}}
$$

:::

::::

:::::

:::::{admonition} 🌵🌵 Exam style
:class: dropdown cactus
:icon: false

Each problem has several steps and needs more than one battle card, like a whole exam question.

::::{admonition} Try it yourself: out of petrol
:class: try-it
:icon: false

You drive along a straight road for $\mathsf{8.4\,km}$ at $\mathsf{70\,km\,h^{-1}}$, when your car runs out of petrol. Over the next $\mathsf{30\,min}$ you walk another $\mathsf{2.0\,km}$ along the road to a petrol station.

a) What is your total displacement?

b) What is the total time taken?

c) What is your average velocity, from the start of your drive to your arrival at the station?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 average velocity](#card-avgvel), [🔧 units and prefixes](#card-units).

a) Both parts are in the same direction: $\mathsf{\Delta s = 8.4\,km + 2.0\,km = 10.4\,km}$.

b) Driving time, then add the walk:

$$
\begin{aligned} \mathsf{t_1} &\mathsf{{}= \dfrac{8.4\,km}{70\,km\,h^{-1}} = 0.12\,h} \\[2ex] \mathsf{\Delta t} &\mathsf{{}= 0.12\,h + 0.50\,h = 0.62\,h} \end{aligned}
$$

c)
$$
\mathsf{\langle v \rangle = \dfrac{\Delta s}{\Delta t} = \dfrac{10.4\,km}{0.62\,h} = 17\,km\,h^{-1}}
$$

The walk drags the average far below the driving speed.

:::

::::

::::{admonition} Try it yourself: a cat jumps
:class: try-it
:icon: false

A cat jumps straight up and reaches a height of $\mathsf{3.00\,m}$. How much time does it spend in the top $\mathsf{1.00\,m}$ of its jump, going up and coming down?

:::{admonition} Answer
:class: dropdown

Cards used: [⚡ suvat](#card-suvat), [⚡ g](#card-g).

Divide and conquer: the time up through the top metre equals the time down through it, by symmetry. So work out the time to fall $\mathsf{1.00\,m}$ from rest at the top, then double it.

Taking downward as positive, $\mathsf{u = 0}$, $\mathsf{a = 9.81\,m\,s^{-2}}$, $\mathsf{s = 1.00\,m}$:

$$
\begin{aligned} \mathsf{s} &\mathsf{{}= \dfrac{1}{2}at^2} \\[2ex] \mathsf{t} &\mathsf{{}= \sqrt{\dfrac{2s}{a}} = \sqrt{\dfrac{2\,(1.00\,m)}{9.81\,m\,s^{-2}}} = 0.452\,s} \\[2ex] \mathsf{t_{\textsf{total}}} &\mathsf{{}= 2 \times 0.452\,s = 0.903\,s} \end{aligned}
$$

:::

::::

:::::

:::::{admonition} 🌵🌵🌵 Going further
:class: dropdown cactus
:icon: false

Not examined: something extra for the curious.

::::{admonition} Going further: where do the suvat equations come from?
:class: try-it
:icon: false

Acceleration is the rate of change of velocity, $\mathsf{a = \dfrac{dv}{dt}}$, and velocity is the rate of change of displacement, $\mathsf{v = \dfrac{ds}{dt}}$. Use integration to show that, for constant $\mathsf{a}$:

a) $\mathsf{v = u + at}$

b) $\mathsf{s = ut + \dfrac{1}{2}at^2}$

:::{admonition} Answer
:class: dropdown

Cards used: [⚡ suvat](#card-suvat).

a) Integrate $\mathsf{a = \dfrac{dv}{dt}}$ from time 0 (velocity $\mathsf{u}$) to time $\mathsf{t}$ (velocity $\mathsf{v}$). Since $\mathsf{a}$ is constant:

$$
\begin{aligned} \mathsf{\int_0^t a\,dt} &\mathsf{{}= \int_u^v dv} \\[1ex] \mathsf{at} &\mathsf{{}= v - u} \end{aligned}
$$

b) Now integrate $\mathsf{v = \dfrac{ds}{dt} = u + at}$ from 0 to $\mathsf{t}$, with displacement starting at 0:

$$
\begin{aligned} \mathsf{\int_0^t (u + at)\,dt} &\mathsf{{}= \int_0^s ds} \\[2ex] \mathsf{ut + \dfrac{1}{2}at^2} &\mathsf{{}= s} \end{aligned}
$$

Your lecture slides show the same steps.

:::

::::

:::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

[Open this chapter's Python examples in Google Colab](https://colab.research.google.com/github/dorksquith/FoundationMechanics/blob/main/notebooks/02_kinematics.ipynb) (runs in your browser, nothing to install). See [](optional-python.md) for how it works.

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
