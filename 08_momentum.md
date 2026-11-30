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

# Momentum & Impulse

Week 8 — Foundation Mechanics (F3207)

## Revision Notes

::::{card} Momentum

**Linear momentum** is the product of mass and velocity. Unlike energy, it is a **vector**.

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\vec{p} = m\vec{v}}
$$

:::

SI units: $\mathsf{kg\,m\,s^{-1}}$. Momentum has the same direction as the velocity.

::::

::::{card} Impulse

When a force $\mathsf{\vec{F}}$ acts for a time $\mathsf{\Delta t}$, it delivers an **impulse** $\mathsf{\vec{J}}$:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\vec{J} = \langle\vec{F}\rangle\,\Delta t = \Delta\vec{p}}
$$

:::

Impulse equals the **change in momentum**. The angle brackets $\mathsf{\langle\rangle}$ denote the average force over the time interval — the force need not be constant.

The connection to Newton's second law:

$$
\mathsf{\vec{J} = \langle\vec{F}\rangle\,\Delta t = m\langle\vec{a}\rangle\,\Delta t = m\Delta\vec{v} = \Delta\vec{p}}
$$

::::

:::{card} Why use momentum instead of velocity?

The impulse–momentum equation is useful when:
- The force is not constant (e.g. a bat hitting a ball)
- Objects break apart or stick together
- We want to track the total momentum of a system

Momentum keeps track of **how much stuff is moving and how fast**, even when masses change.

:::

::::{card} Conservation of momentum

In a **closed, isolated system** (no external net force), the total momentum is conserved:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\sum\vec{p}_i = \sum\vec{p}_f}
$$

$$
\mathsf{\sum\vec{p} = \textsf{constant}}
$$

:::

Each component is conserved independently:

$$
\mathsf{\sum p_x = \textsf{constant}, \qquad \sum p_y = \textsf{constant}}
$$

"Closed, isolated" means no mass enters or leaves and no external force acts.

::::

:::{card} Worked example: calculating impulse

A $\mathsf{1.2\,kg}$ ball drops onto a floor at $\mathsf{25\,m\,s^{-1}}$ downward ($\mathsf{-\hat{\jmath}}$) and rebounds at $\mathsf{10\,m\,s^{-1}}$ upward ($\mathsf{+\hat{\jmath}}$).

**Impulse:**

$$
\mathsf{\vec{J} = \Delta\vec{p} = m\Delta\vec{v} = 1.2\,(10\,\hat{\jmath} - (-25\,\hat{\jmath})) = 1.2 \times 35\,\hat{\jmath} = 42\,kg\,m\,s^{-1}\,\hat{\jmath}}
$$

If the contact time is $\mathsf{\Delta t = 0.020\,s}$, the **average force on the ball**:

$$
\mathsf{\langle\vec{F}\rangle = \dfrac{\vec{J}}{\Delta t} = \dfrac{42\,\hat{\jmath}}{0.020} = 2100\,N\,\hat{\jmath}}
$$

:::

:::{card} Worked example: rocket motor

A rocket at rest in space fires a motor that provides total impulse $\mathsf{29.0\,N\,s}$. The rocket's mass is $\mathsf{0.175\,kg}$.

The rocket moves along $\mathsf{\hat{\imath}}$; taking magnitudes: $\mathsf{J = m\Delta v}$, so:

$$
\mathsf{\Delta v = \dfrac{J}{m} = \dfrac{29.0}{0.175} = 166\,m\,s^{-1}}
$$

Thus $\mathsf{\vec{v} = 166\,m\,s^{-1}\,\hat{\imath}}$ after firing.

:::

:::{card} Worked example: rocket explosion

A rocket is stationary in deep space and then explodes into two pieces. Piece 1 has momentum $\mathsf{\vec{p}_1 = 12\,kg\,m\,s^{-1}\,\hat{\imath}}$ and mass $\mathsf{m_1 = 2m_2}$.

The rocket starts at rest, so the total initial momentum is $\mathsf{\sum\vec{p}_i = \vec{0}}$. By conservation of momentum:

$$
\mathsf{\vec{p}_1 + \vec{p}_2 = \vec{0} \;\Rightarrow\; \vec{p}_2 = -\vec{p}_1 = -12\,kg\,m\,s^{-1}\,\hat{\imath}}
$$

:::

## Practice: Momentum Problems

::::{admonition} Try it yourself: man shoves stone
:class: try-it
:icon: false

A $\mathsf{91\,kg}$ man lying on a frictionless surface shoves a $\mathsf{68\,g}$ stone, giving it a speed of $\mathsf{4.0\,m\,s^{-1}}$. Both start at rest.

a) What is the total initial momentum of the system?

b) Using conservation of momentum, find the man's recoil speed.

:::{admonition} Answer
:class: dropdown

a) Both start at rest so $\mathsf{\sum\vec{p}_i = 0}$.

b) $\mathsf{\sum\vec{p}_f = 0}$:

Taking the stone's direction as $\mathsf{+\hat{\imath}}$, the momentum equation becomes a scalar equation along that axis:

$$
\mathsf{m_1 v_{1x} + m_2 v_{2x} = 0 \;\Rightarrow\; v_{1x} = -\dfrac{m_2 v_{2x}}{m_1} = -\dfrac{68 \times 10^{-3} \times 4.0}{91} \approx -3.0 \times 10^{-3}\,m\,s^{-1}}
$$

The man recoils at speed $\mathsf{3.0\,mm\,s^{-1}}$ in the $\mathsf{-\hat{\imath}}$ direction.

:::

::::

::::{admonition} Try it yourself: collisions
:class: try-it
:icon: false

Two ice skaters push off from each other from rest. Skater A has mass $\mathsf{60\,kg}$ and Skater B has mass $\mathsf{80\,kg}$. After pushing off, Skater A moves east at $\mathsf{3.0\,m\,s^{-1}}$.

a) What is the velocity of Skater B?

:::{admonition} Answer
:class: dropdown

Taking east as the positive $\mathsf{x}$-direction, $\mathsf{\sum\vec{p}_i = 0}$, so the x-component equation gives:

$$
\mathsf{m_A v_{Ax} + m_B v_{Bx} = 0 \;\Rightarrow\; v_{Bx} = -\dfrac{m_A v_{Ax}}{m_B} = -\dfrac{60 \times 3.0}{80} = -2.25\,m\,s^{-1}}
$$

Skater B moves at $\mathsf{2.25\,m\,s^{-1}}$ westward.

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

**Worked example: ball bouncing**

A $\mathsf{1.2\,kg}$ ball hits the floor at $\mathsf{25\,m\,s^{-1}}$ downward and rebounds at $\mathsf{10\,m\,s^{-1}}$ upward, in contact for $\mathsf{0.020\,s}$. Find the impulse and average force.

```{code-cell} python
m       = 1.2    # mass (kg)
v_i     = -25.0  # initial velocity (m/s, downward = negative)
v_f     = 10.0   # final velocity (m/s, upward = positive)
delta_t = 0.020  # contact time (s)

delta_v = v_f - v_i
J = m * delta_v
F_avg = J / delta_t

print(f"Change in velocity: {delta_v:.1f} m/s")
print(f"Impulse: J = {J:.1f} kg m/s  (upward)")
print(f"Average force: {F_avg:.0f} N  (upward)")
```

**Try it yourself: man shoves stone**

A $\mathsf{91\,kg}$ man shoves a $\mathsf{68\,g}$ stone at $\mathsf{4.0\,m\,s^{-1}}$ from rest. Find the man's recoil speed.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
m_man   = 91.0        # mass of man (kg)
m_stone = 68e-3       # mass of stone (kg)
v_stone = 4.0         # stone speed (m/s)

# Conservation of momentum: total p = 0
v_man = -(m_stone * v_stone) / m_man
print(f"Man's recoil speed: {abs(v_man)*1000:.2f} mm/s  (opposite direction)")
```

:::

::::
