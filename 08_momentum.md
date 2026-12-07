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

Foundation Mechanics (F3207)

## Revision Notes

This chapter's 🔑 topic cards. The full set is on the [Battle Cards](battle_cards.md) page.

:::{embed} #card-momentum
:::

:::{embed} #card-impulse
:::

:::{embed} #card-pcon
:::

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


```{figure} figures/hand/web/8_impulse_graph.png
:alt: A graph of force against time. A curved peak shows the force during a collision, from t_0 to t_1, with the area under it labelled the integral of F dt. A shaded rectangle of height average F and width delta t, labelled average F delta t, has the same area.
:width: 413px

The impulse is the area under the force–time graph. A constant average force over the same time gives the same area.
```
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


```{figure} figures/hand/web/8_explosion.png
:alt: A dot labelled sum of initial momenta = 0, an arrow to a BANG, then an arrow to five black momentum arrows p_1 to p_5 pointing outwards in different directions, with the equation: sum of final momenta = p_1 + p_2 + p_3 + p_4 + p_5 = 0.
:width: 719px

An explosion: the total momentum is zero before, so the pieces' momenta add up to zero after.
```
::::

:::{card} Worked example: calculating impulse

A $\mathsf{1.2\,kg}$ ball hits the floor at $\mathsf{25\,m\,s^{-1}}$ downward ($\mathsf{-\hat{\jmath}}$) and rebounds at $\mathsf{10\,m\,s^{-1}}$ upward ($\mathsf{+\hat{\jmath}}$).

**Impulse:**

$$
\begin{aligned} \mathsf{\vec{J} = \Delta\vec{p}} &\mathsf{{}= m(\vec{v}_f - \vec{v}_i)} \\[1ex] &\mathsf{{}= (1.2\,kg)\left(10\,m\,s^{-1}\,\hat{\jmath} - (-25\,m\,s^{-1}\,\hat{\jmath})\right) = 42\,kg\,m\,s^{-1}\,\hat{\jmath}} \end{aligned}
$$

If the contact time is $\mathsf{\Delta t = 0.020\,s}$, the **average force on the ball** is:

$$
\mathsf{\langle\vec{F}\rangle = \dfrac{\vec{J}}{\Delta t} = \dfrac{42\,kg\,m\,s^{-1}\,\hat{\jmath}}{0.020\,s} = 2100\,N\,\hat{\jmath}}
$$

:::

:::{card} Worked example: rocket motor

A rocket of mass $\mathsf{0.175\,kg}$, at rest in space, fires a motor that gives a total impulse of $\mathsf{29.0\,N\,s}$ along $\mathsf{\hat{\imath}}$.

$$
\mathsf{\Delta v = \dfrac{J}{m} = \dfrac{29.0\,N\,s}{0.175\,kg} = 166\,m\,s^{-1}}
$$

So $\mathsf{\vec{v} = 166\,m\,s^{-1}\,\hat{\imath}}$ after firing.

:::

:::{card} Worked example: rocket explosion

A rocket at rest in deep space explodes into two pieces. Piece 1 has momentum $\mathsf{\vec{p}_1 = 12\,kg\,m\,s^{-1}\,\hat{\imath}}$.

The rocket starts at rest, so the total momentum is zero before and after:

$$
\begin{aligned} \mathsf{\vec{p}_1 + \vec{p}_2} &\mathsf{{}= \vec{0}} \\[1ex] \mathsf{\vec{p}_2} &\mathsf{{}= -\vec{p}_1 = -12\,kg\,m\,s^{-1}\,\hat{\imath}} \end{aligned}
$$

:::

## Practice: Momentum Problems

Pick your cactus (see [How to revise](intro.md)). The worked examples above show full solutions.

Each answer lists the battle cards it uses. Working shows values rounded to 3 or 4 significant figures, but the calculation keeps every digit until the final answer.

:::::{admonition} 🌵 Warm-up
:class: dropdown cactus
:icon: false

Each problem uses one or two battle cards, like the first part of an exam question.

::::{admonition} Try it yourself: kicking a football
:class: try-it
:icon: false

A $\mathsf{0.45\,kg}$ football at rest is kicked, and leaves the foot at $\mathsf{20\,m\,s^{-1}}$. The foot is in contact with the ball for $\mathsf{0.010\,s}$.

a) What impulse does the ball receive?

b) What is the average force on the ball?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 impulse](#card-impulse), [🔑 momentum](#card-momentum).

a) $\mathsf{J = \Delta p = m\Delta v = (0.45\,kg)(20\,m\,s^{-1} - 0) = 9.0\,kg\,m\,s^{-1}}$

b) $\mathsf{\langle F \rangle = \dfrac{J}{\Delta t} = \dfrac{9.0\,kg\,m\,s^{-1}}{0.010\,s} = 900\,N}$

:::

::::

::::{admonition} Try it yourself: skaters push apart
:class: try-it
:icon: false

Two ice skaters push off from each other, starting at rest. Skater A has mass $\mathsf{60\,kg}$ and skater B has mass $\mathsf{80\,kg}$. After pushing off, skater A moves east at $\mathsf{3.0\,m\,s^{-1}}$. What is the velocity of skater B?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 conservation of momentum](#card-pcon).

Taking east as positive, the total momentum stays zero:

$$
\begin{aligned} \mathsf{m_A v_A + m_B v_B} &\mathsf{{}= 0} \\[2ex] \mathsf{v_B} &\mathsf{{}= -\dfrac{m_A v_A}{m_B} = -\dfrac{(60\,kg)(3.0\,m\,s^{-1})}{80\,kg} = -2.25\,m\,s^{-1}} \end{aligned}
$$

Skater B moves west at $\mathsf{2.25\,m\,s^{-1}}$.

:::

::::

:::::

:::::{admonition} 🌵🌵 Exam style
:class: dropdown cactus
:icon: false

Each problem has several steps and needs more than one battle card, like a whole exam question.

::::{admonition} Try it yourself: man shoves a stone
:class: try-it
:icon: false

A $\mathsf{91\,kg}$ man lying on a frictionless surface shoves a $\mathsf{68\,g}$ stone, giving it a speed of $\mathsf{4.0\,m\,s^{-1}}$. Both start at rest.

a) What is the total momentum before the shove?

b) Find the man's recoil velocity.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 conservation of momentum](#card-pcon), [🔧 units and prefixes](#card-units).

a) Both start at rest, so $\mathsf{\sum\vec{p}_i = \vec{0}}$.

b) Taking the stone's direction as positive, and converting $\mathsf{68\,g = 0.068\,kg}$:

$$
\begin{aligned} \mathsf{m_1 v_1 + m_2 v_2} &\mathsf{{}= 0} \\[2ex] \mathsf{v_1} &\mathsf{{}= -\dfrac{m_2 v_2}{m_1} = -\dfrac{(0.068\,kg)(4.0\,m\,s^{-1})}{91\,kg} = -3.0 \times 10^{-3}\,m\,s^{-1}} \end{aligned}
$$

The man recoils at $\mathsf{3.0\,mm\,s^{-1}}$ in the opposite direction to the stone.

:::

::::

::::{admonition} Try it yourself: carts that stick together
:class: try-it
:icon: false

A $\mathsf{2.0\,kg}$ cart moving at $\mathsf{3.0\,m\,s^{-1}}$ hits a $\mathsf{1.0\,kg}$ cart at rest, and the two stick together.

a) Find their velocity after the collision.

b) Find the kinetic energy before and after. Was the collision elastic?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 conservation of momentum](#card-pcon), [🔑 kinetic energy](#card-ke).

a) Momentum is conserved:

$$
\begin{aligned} \mathsf{(2.0\,kg)(3.0\,m\,s^{-1}) + 0} &\mathsf{{}= (3.0\,kg)\,v} \\[1ex] \mathsf{v} &\mathsf{{}= 2.0\,m\,s^{-1}} \end{aligned}
$$

b)
$$
\begin{aligned} \mathsf{KE_i} &\mathsf{{}= \dfrac{1}{2}(2.0\,kg)(3.0\,m\,s^{-1})^2 = 9.0\,J} \\[2ex] \mathsf{KE_f} &\mathsf{{}= \dfrac{1}{2}(3.0\,kg)(2.0\,m\,s^{-1})^2 = 6.0\,J} \end{aligned}
$$

$\mathsf{3.0\,J}$ of kinetic energy became heat and sound, so the collision was inelastic. Momentum is conserved; kinetic energy is not.

:::

::::

:::::

:::::{admonition} 🌵🌵🌵 Going further
:class: dropdown cactus
:icon: false

Not examined: something extra for the curious.

::::{admonition} Going further: why a rifle kicks but does not hurt (much)
:class: try-it
:icon: false

A $\mathsf{4.0\,kg}$ rifle fires a $\mathsf{10\,g}$ bullet at $\mathsf{400\,m\,s^{-1}}$.

a) Find the rifle's recoil speed.

b) Compare the kinetic energies of the bullet and the rifle.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 conservation of momentum](#card-pcon), [🔑 kinetic energy](#card-ke).

a) $\mathsf{v_{\textsf{rifle}} = \dfrac{m_b v_b}{m_r} = \dfrac{(0.010\,kg)(400\,m\,s^{-1})}{4.0\,kg} = 1.0\,m\,s^{-1}}$

b)
$$
\begin{aligned} \mathsf{KE_{\textsf{bullet}}} &\mathsf{{}= \dfrac{1}{2}(0.010\,kg)(400\,m\,s^{-1})^2 = 800\,J} \\[2ex] \mathsf{KE_{\textsf{rifle}}} &\mathsf{{}= \dfrac{1}{2}(4.0\,kg)(1.0\,m\,s^{-1})^2 = 2.0\,J} \end{aligned}
$$

Both get the same size of momentum, but the light bullet gets 400 times more kinetic energy. Since $\mathsf{KE = p^2/2m}$, the energy goes mostly to the lighter object.

:::

::::

:::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

[Open this chapter's Python examples in Google Colab](https://colab.research.google.com/github/dorksquith/FoundationMechanics/blob/main/notebooks/08_momentum.ipynb) (runs in your browser, nothing to install). See [](optional-python.md) for how it works.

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
