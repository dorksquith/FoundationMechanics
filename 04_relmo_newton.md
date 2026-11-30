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

Week 4 — Foundation Mechanics (F3207)

## Revision Notes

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

I am on a train moving north at $\mathsf{10\,m\,s^{-1}\,\hat{n}}$. My daughter throws popcorn toward me at $\mathsf{0.80\,m\,s^{-1}\,(-\hat{n})}$ relative to the train.

The velocity of the popcorn relative to an observer outside the train:

$$
\mathsf{\vec{v}_{P,O} = \vec{v}_{P,T} + \vec{v}_{T,O} = -0.80\,\hat{n} + 10\,\hat{n} = 9.2\,m\,s^{-1}\,\hat{n}}
$$

The popcorn moves north at $\mathsf{9.2\,m\,s^{-1}}$ as seen from the platform.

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

::::{card} Worked example: braking train

A train (mass $\mathsf{m_T = 5.0 \times 10^4\,kg}$) brakes uniformly to a stop from $\mathsf{10\,m\,s^{-1}}$ in $\mathsf{34\,s}$.

A passenger (mass $\mathsf{50\,kg}$) sits on the train.

**Acceleration of the train:**

Taking $\mathsf{\hat{n}}$ as northward, $\mathsf{\vec{u} = 10\,m\,s^{-1}\,\hat{n}}$ and $\mathsf{\vec{v} = \vec{0}}$. From $\mathsf{\vec{v} = \vec{u} + \vec{a}t}$:

$$
\mathsf{\vec{a} = \dfrac{\vec{v} - \vec{u}}{t} = \dfrac{\vec{0} - 10\,\hat{n}}{34} = -0.29\,m\,s^{-2}\,\hat{n}}
$$

**Force on the passenger (N2):**

$$
\mathsf{\vec{F}_D = m_D\vec{a} = 50 \times (-0.29)\,\hat{n} = -14\,N\,\hat{n}}
$$

The force is southward (opposing the train's north motion) — the seat pushes the passenger backward.

::::

::::{admonition} Try it yourself: relative velocity on a river
:class: try-it
:icon: false

A swimmer can swim at $\mathsf{1.50\,m\,s^{-1}}$ relative to still water. They swim directly across a river that flows east at $\mathsf{0.80\,m\,s^{-1}}$.

a) What is the swimmer's speed relative to the river bank?

b) If the river is $\mathsf{30.0\,m}$ wide, how long does it take to cross?

:::{admonition} Answer
:class: dropdown

a) Using the relative velocity rule: $\mathsf{\vec{v}_{S,bank} = \vec{v}_{S,water} + \vec{v}_{water,bank}}$. The swimmer's velocity relative to the water points north ($\mathsf{1.50\,m\,s^{-1}\,\hat{\jmath}}$) and the current points east ($\mathsf{0.80\,m\,s^{-1}\,\hat{\imath}}$). These are perpendicular, so the speed relative to the bank is:

$$
\mathsf{|\vec{v}_{S,bank}| = \sqrt{1.50^2 + 0.80^2} = \sqrt{2.25 + 0.64} = 1.70\,m\,s^{-1}}
$$

b) The crossing time depends only on the northward component (the river width is crossed at $\mathsf{1.50\,m\,s^{-1}}$):

$$
\mathsf{t = \dfrac{30.0}{1.50} = 20.0\,s}
$$

:::

::::

::::{admonition} Try it yourself: applying Newton's laws
:class: try-it
:icon: false

A hockey puck of mass $\mathsf{0.17\,kg}$ is struck and slides on ice. A frictional force of $\mathsf{0.050\,N}$ opposes the motion.

a) Write down Newton's second law for the puck in the direction of motion.

b) What is the magnitude of the puck's deceleration?

:::{admonition} Answer
:class: dropdown

a) Taking the direction of motion as positive, the friction force is $\mathsf{-0.050\,N}$. Newton's second law along that direction: $\mathsf{\sum F = ma \;\Rightarrow\; -0.050 = 0.17\,a}$

b) $\mathsf{a = \dfrac{-0.050}{0.17} = -0.29\,m\,s^{-2}}$; magnitude $\mathsf{0.29\,m\,s^{-2}}$

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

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
