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

# Relative Motion & Newton's Laws

Foundation Mechanics (F3207)

## Revision Notes

This chapter's 🔑 topic cards. The full set is on the [Battle Cards](battle_cards.md) page.

:::{embed} #card-relvel
:::

:::{embed} #card-n3
:::

:::{card} Reference frames and relative velocity

A **reference frame** is simply the point of view you choose to measure motion from. All positions, velocities and accelerations are relative to that frame.

:::

::::{card} The relative velocity rule

If we know the velocity of A relative to C ($\mathsf{\vec{v}_{AC}}$) and of C relative to B ($\mathsf{\vec{v}_{CB}}$), we can find the velocity of A relative to B by adding them:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\vec{v}_{AB} = \vec{v}_{AC} + \vec{v}_{CB}}
$$

:::

Notice the "inner" subscripts cancel: $\mathsf{\vec{v}_{A\textsf{\textbf{C}}} + \vec{v}_{\textsf{\textbf{C}}B}}$. This is a handy check.

**Also:**

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\vec{v}_{AB} = -\vec{v}_{BA}}
$$

:::

The velocity of A relative to B is equal and opposite to the velocity of B relative to A.

::::

:::{card} Worked example: popcorn on a train

I am on a train moving north at $\mathsf{10\,m\,s^{-1}\,\hat{n}}$. My daughter throws popcorn towards me at $\mathsf{0.80\,m\,s^{-1}\,(-\hat{n})}$ relative to the train.

The velocity of the popcorn (P) relative to an observer (O) outside the train (T):

$$
\begin{aligned} \mathsf{\vec{v}_{P,O}} &\mathsf{{}= \vec{v}_{P,T} + \vec{v}_{T,O}} \\[1ex] &\mathsf{{}= -0.80\,m\,s^{-1}\,\hat{n} + 10\,m\,s^{-1}\,\hat{n} = 9.2\,m\,s^{-1}\,\hat{n}} \end{aligned}
$$

:::

::::{card} Newton's First Law (N1)

:::{tip} ★ Need to know
:icon: false

An object with no net force acting on it remains at **constant velocity** (which includes being at rest).

$$
\mathsf{\sum\vec{F} = \vec{0} \;\Leftrightarrow\; \vec{v} = \textsf{constant}}
$$

:::

This is the law that makes frames of reference meaningful. An **inertial frame** is one where N1 holds.

::::

::::{card} Newton's Second Law (N2)

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\sum\vec{F} = m\vec{a}}
$$

:::

The **net force** (vector sum of all forces) equals mass times acceleration. If you know the forces, you can find the acceleration and hence the motion.


```{figure} figures/hand/web/4_bus.png
:alt: Three sketches of a bus seen from above, moving to the right along a dotted line with a navy velocity arrow v, each with its free-body force beside it. Braking: a green double arrow ma points backwards, and the force F_A on a dot points backwards. Speeding up: ma points forwards, and F_A points forwards. Turning onto a curved dashed path: a green double arrow m a_c points sideways towards the turn, and the force F_c points the same way.
:width: 573px

A bus braking, speeding up and turning. In each case the net force points the same way as the acceleration, not necessarily the way the bus is moving.
```
::::

::::{card} Newton's Third Law (N3)

:::{tip} ★ Need to know
:icon: false

For every force, there is an equal and opposite reaction force acting on a different object.

If A exerts force $\mathsf{\vec{F}}$ on B, then B exerts force $\mathsf{-\vec{F}}$ on A.

:::

The N3 pair of forces always acts on **different** objects — never on the same object.

::::

## Practice: Newton's Laws and Relative Motion

Pick your cactus (see [How to revise](intro.md)). The worked examples above and below show full solutions.

::::{card} Worked example: braking train

A train (mass $\mathsf{5.0 \times 10^4\,kg}$) brakes uniformly to a stop from $\mathsf{10\,m\,s^{-1}}$ in $\mathsf{34\,s}$. A passenger of mass $\mathsf{50\,kg}$ sits on the train.

**Acceleration of the train.** Taking $\mathsf{\hat{n}}$ as north, $\mathsf{\vec{u} = 10\,m\,s^{-1}\,\hat{n}}$ and $\mathsf{\vec{v} = \vec{0}}$. From $\mathsf{\vec{v} = \vec{u} + \vec{a}t}$:

$$
\mathsf{\vec{a} = \dfrac{\vec{v} - \vec{u}}{t} = \dfrac{\vec{0} - 10\,m\,s^{-1}\,\hat{n}}{34\,s} = -0.29\,m\,s^{-2}\,\hat{n}}
$$

**Force on the passenger (Newton's second law).** The passenger slows down with the train:

```{figure} figures/hand/web/4_fbd_passenger.png
:alt: Left: a stick figure sitting on a train seat, with a navy arrow v showing the train moving to the right. Right: the passenger's free-body diagram while braking. A dot has a normal force F_N up from the seat, the gravitational force F_g down, and a second normal force F_N to the left from the seat back. A green double arrow ma points to the left.
:width: 477px

While the train brakes, the seat back pushes the passenger backwards, opposite to the velocity, so the acceleration points backwards too.
```

$$
\mathsf{\vec{F} = m\vec{a} = (50\,kg)(-0.29\,m\,s^{-2}\,\hat{n}) = -15\,N\,\hat{n}}
$$

The force is southward, opposite to the motion: the seat pushes the passenger backwards.

::::

Each answer lists the battle cards it uses. Working shows values rounded to 3 or 4 significant figures, but the calculation keeps every digit until the final answer.

:::::{admonition} 🌵 Warm-up
:class: dropdown cactus
:icon: false

Each problem uses one or two battle cards, like the first part of an exam question.

::::{admonition} Try it yourself: sliding puck
:class: try-it
:icon: false

A hockey puck of mass $\mathsf{0.17\,kg}$ slides on ice. A friction force of $\mathsf{0.050\,N}$ opposes its motion.

a) Write down Newton's second law for the puck in the direction of motion.

b) What is the size of the puck's deceleration?

:::{admonition} Answer
:class: dropdown

Cards used: [⚡ Newton's second law](#card-n2), [🔧 free-body diagrams](#card-fbd).

```{figure} figures/hand/web/4_fbd_puck.png
:alt: Left: a hockey puck sliding to the right on ice, with a navy arrow v. Right: its free-body diagram. A dot has the normal force F_N up, the gravitational force F_g down and friction F_mu to the left. A green double arrow ma points to the left.
:width: 552px

The puck moves forward, but the only sideways force is friction, backwards, so it slows down.
```

a) Taking the direction of motion as positive, friction is $\mathsf{F_\mu = -0.050\,N}$:

$$
\mathsf{{\textstyle\sum} F = ma \quad\Rightarrow\quad -0.050\,N = (0.17\,kg)\,a}
$$

b) $\mathsf{a = \dfrac{-0.050\,N}{0.17\,kg} = -0.29\,m\,s^{-2}}$, so the deceleration is $\mathsf{0.29\,m\,s^{-2}}$.

:::

::::

::::{admonition} Try it yourself: the dog pulls the Earth
:class: try-it
:icon: false

A large, sleepy dog of mass $\mathsf{60\,kg}$ lies on the ground. The Earth pulls the dog down with a force equal to the dog's $\mathsf{mg}$.

a) How big is the force the dog exerts on the Earth?

b) What acceleration does this give the Earth? Use the {term}`mass of the Earth`.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 Newton's third law](#card-n3), [⚡ Newton's second law](#card-n2), [⚡ gravitational force](#card-weight).

a) By Newton's third law, the dog pulls the Earth with a force of the same size:

$$
\mathsf{F = mg = (60\,kg)(9.81\,m\,s^{-2}) = 589\,N}
$$

b)
$$
\mathsf{a_E = \dfrac{F}{m_E} = \dfrac{589\,N}{5.9742 \times 10^{24}\,kg} = 9.9 \times 10^{-23}\,m\,s^{-2}}
$$

Same force, wildly different accelerations: that is why the Earth seems not to move.

:::

::::

:::::

:::::{admonition} 🌵🌵 Exam style
:class: dropdown cactus
:icon: false

Each problem has several steps and needs more than one battle card, like a whole exam question.

::::{admonition} Try it yourself: swimming across a river
:class: try-it
:icon: false

A swimmer can swim at $\mathsf{1.50\,m\,s^{-1}}$ relative to still water. They aim straight across a river $\mathsf{30.0\,m}$ wide that flows east at $\mathsf{0.80\,m\,s^{-1}}$.

a) What is the swimmer's speed relative to the river bank?

b) How long does it take to cross?

c) How far downstream do they land, and at what angle to the straight-across line do they move?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 relative velocity](#card-relvel), [🔑 vector magnitude](#card-magnitude), [🔑 direction of a vector](#card-direction).

```{figure} figures/hand/web/4_river.png
:alt: Three navy velocity triangles for swimmers crossing a river, labelled A, B and C. In each, the river's velocity v_RS points along the bank, the swimmer's velocity relative to the river is a dotted arrow, and the swimmer's velocity relative to the shore is the solid arrow that adds them.
:width: 709px

Three swimmers crossing a river. In each triangle, the velocity relative to the shore is the sum of the swimmer's velocity relative to the river and the river's velocity relative to the shore.
```

a) $\mathsf{\vec{v}_{S,B} = \vec{v}_{S,W} + \vec{v}_{W,B}}$. The swimmer's velocity relative to the water points north and the current points east, so they are perpendicular:

$$
\mathsf{|\vec{v}_{S,B}| = \sqrt{(1.50\,m\,s^{-1})^2 + (0.80\,m\,s^{-1})^2} = 1.70\,m\,s^{-1}}
$$

b) Only the northward part carries the swimmer across:

$$
\mathsf{t = \dfrac{30.0\,m}{1.50\,m\,s^{-1}} = 20.0\,s}
$$

c)
$$
\begin{aligned} \mathsf{\textsf{downstream}} &\mathsf{{}= (0.80\,m\,s^{-1})(20.0\,s) = 16.0\,m} \\[2ex] \mathsf{\theta} &\mathsf{{}= \textsf{tan}^{-1}\!\left(\dfrac{0.80}{1.50}\right) = 28.1^\circ \textsf{ east of straight across}} \end{aligned}
$$

:::

::::

::::{admonition} Try it yourself: plane in a crosswind
:class: try-it
:icon: false

A plane flies at $\mathsf{250\,m\,s^{-1}}$ relative to the air, pointing due north. A wind blows towards the east at $\mathsf{30\,m\,s^{-1}}$.

a) Write the plane's velocity relative to the ground in unit-vector notation, with $\mathsf{\hat{\imath}}$ east and $\mathsf{\hat{\jmath}}$ north.

b) Find its speed and direction relative to the ground.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 relative velocity](#card-relvel), [🔧 unit-vector notation](#card-unitvec), [🔑 vector magnitude](#card-magnitude), [🔑 direction of a vector](#card-direction).

a) $\mathsf{\vec{v}_{P,G} = \vec{v}_{P,A} + \vec{v}_{A,G} = 30\,m\,s^{-1}\,\hat{\imath} + 250\,m\,s^{-1}\,\hat{\jmath}}$

b)
$$
\begin{aligned} \mathsf{v} &\mathsf{{}= \sqrt{(30\,m\,s^{-1})^2 + (250\,m\,s^{-1})^2} = 252\,m\,s^{-1}} \\[2ex] \mathsf{\theta} &\mathsf{{}= \textsf{tan}^{-1}\!\left(\dfrac{30}{250}\right) = 6.8^\circ \textsf{ east of north}} \end{aligned}
$$

:::

::::

:::::

:::::{admonition} 🌵🌵🌵 Going further
:class: dropdown cactus
:icon: false

Not examined: something extra for the curious.

::::{admonition} Going further: why is the flight home quicker?
:class: try-it
:icon: false

A flight from London to Chicago takes about 8 hours, but the return takes about 7 hours. Take the distance as $\mathsf{6400\,km}$ each way, and suppose a steady wind (the jet stream) blows from Chicago towards London.

a) Find the plane's speed relative to the air.

b) Find the speed of the wind.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 relative velocity](#card-relvel), [🔑 average velocity](#card-avgvel).

With the wind, ground speed = $\mathsf{v + w}$; against it, $\mathsf{v - w}$:

$$
\begin{aligned} \mathsf{v + w} &\mathsf{{}= \dfrac{6400\,km}{7.0\,h} = 914\,km\,h^{-1}} \\[2ex] \mathsf{v - w} &\mathsf{{}= \dfrac{6400\,km}{8.0\,h} = 800\,km\,h^{-1}} \end{aligned}
$$

a) Adding: $\mathsf{2v = 1714\,km\,h^{-1}}$, so $\mathsf{v = 857\,km\,h^{-1}}$.

b) Subtracting: $\mathsf{2w = 114\,km\,h^{-1}}$, so $\mathsf{w = 57\,km\,h^{-1}}$.

Real jet-stream winds vary a lot, and planes choose routes to ride them.

:::

::::

:::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

[Open this chapter's Python examples in Google Colab](https://colab.research.google.com/github/dorksquith/FoundationMechanics/blob/main/notebooks/04_relmo_newton.ipynb) (runs in your browser, nothing to install). See [](optional-python.md) for how it works.

**Worked example: braking train**

A train brakes from $\mathsf{10\,m\,s^{-1}}$ to rest in $\mathsf{34\,s}$. Find the acceleration and the force on a $\mathsf{50\,kg}$ passenger.

Python first used in this example:

| Python syntax | Explanation |
| --- | --- |
| `abs(x)` | absolute value of `x` |

```{code-cell} python
# Train braking
u = 10.0    # initial speed (m/s)
v = 0.0     # final speed (m/s)
t = 34.0    # time to stop (s)

a = (v - u) / t
print(f"Train acceleration: {a:.3f} m/s²")

# Force on passenger
m_passenger = 50.0  # kg
F = m_passenger * a
print(f"Force on passenger: {F:.1f} N  (magnitude {abs(F):.1f} N southward)")
```

**Try it yourself: hockey puck**

A $\mathsf{0.17\,kg}$ puck has a friction force of $\mathsf{0.050\,N}$ opposing motion. Find the deceleration.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
m = 0.17    # mass (kg)
F = -0.050  # friction force (N), opposing motion

a = F / m
print(f"Acceleration: {a:.3f} m/s²  (deceleration: {abs(a):.3f} m/s²)")
```

:::

::::
