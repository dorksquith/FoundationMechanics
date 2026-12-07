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

# Forces

Foundation Mechanics (F3207)

## Revision Notes

This chapter's 🔑 topic cards. The full set is on the [Battle Cards](battle_cards.md) page.

:::{embed} #card-gravitation
:::

:::{embed} #card-tension
:::

:::{card} The four fundamental forces

There are only four fundamental forces in nature: gravity, electromagnetism, the weak nuclear force, and the strong nuclear force. All the everyday forces you encounter — friction, tension, normal force — are **electromagnetic** at the microscopic level.

:::

::::{card} Gravity: universal law

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{F_G = \dfrac{G\,m_1\,m_2}{r_{12}^2}}
$$

:::

$\mathsf{G}$ is Newton's gravitational constant, $\mathsf{m_1}$ and $\mathsf{m_2}$ are the two masses, and $\mathsf{r_{12}}$ is the distance between their centres. $\mathsf{F_G}$ is the **magnitude** of the gravitational force; it acts along the line joining the two masses and is always attractive.

:::{tip} ✅ Provided on the [Table of Physical Constants](constants.md)
:icon: false

$$
\mathsf{G = 6.673 \times 10^{-11}\,N\,m^2\,kg^{-2}}
$$

:::

::::

::::{card} Gravity near Earth's surface

For objects near the Earth's surface we use the simpler form:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{F_g = mg}
$$

:::

where $\mathsf{m}$ is the object's mass and $\mathsf{g = 9.81\,m\,s^{-2}}$ is the magnitude of the local gravitational field strength. The force acts downward, so as a vector: $\mathsf{\vec{F}_g = -mg\,\hat{\jmath}}$ (taking $\mathsf{\hat{\jmath}}$ as upward).

:::{tip} ✅ Provided on the Table of Physical Constants
:icon: false

$$
\mathsf{g = 9.807\,m\,s^{-2}}
$$

(The exam front page uses $\mathsf{g = 9.81\,m\,s^{-2}}$.)

:::

::::

:::{card} The normal force

The **normal force** $\mathsf{\vec{F}_N}$ is the contact force a surface exerts on an object. It always acts **perpendicular** (normal) to the surface, pushing the object away from the surface.

In the equations below, $\mathsf{F_N}$ denotes the **magnitude** of $\mathsf{\vec{F}_N}$.

For an object resting on a horizontal surface with no vertical acceleration:

$$
\mathsf{F_N = F_g = mg}
$$

If the surface is inclined at angle $\mathsf{\theta}$:

$$
\mathsf{F_N = mg\,\textsf{cos}\,\theta}
$$

:::

:::{card} Weight

**Weight** is the total force from everything holding you up: the normal force, plus any friction or tension. When you are not accelerating, it balances gravity, so it equals $\mathsf{mg}$.

In a lift accelerating upward, the floor pushes harder than $\mathsf{mg}$ and you feel heavier. In free fall nothing holds you up, so your weight is zero.

```{figure} figures/hand/web/5_rocket.png
:alt: Left: a stick figure of Lily standing inside a rocket, with a green double arrow labelled a above it pointing up. Right: her free-body diagram. A dot labelled m has a long normal force arrow F_N pointing up and a shorter gravitational force arrow F_g = mg pointing down. Beside it, a green double arrow labelled ma points up.
:width: 419px

Lily in a rocket accelerating upward. The floor must push harder than $\mathsf{mg}$, so $\mathsf{F_N > F_g}$ and her weight is more than $\mathsf{mg}$.
```

**Watch out:** on a slope the normal force alone is only $\mathsf{mg\,\textsf{cos}\,\theta}$; friction holds up the rest. A bathroom scale on a slope measures only the normal force, so it reads less than $\mathsf{mg}$.

**Watch out:** Cutnell & Johnson and the engineering modules use "weight" to mean $\mathsf{mg}$. If a question gives a weight as a number (say 985 N), it usually means $\mathsf{mg}$.

:::

::::{card} Friction

We write the friction force as $\mathsf{F_\mu}$.

**Static friction** acts when the object is not sliding. It is only as big as it needs to be, up to a maximum:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{F_\mu \leq \mu_s F_N \quad \textsf{(not sliding)}}
$$

:::

**Kinetic friction** acts while the object is sliding:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{F_\mu = \mu_k F_N \quad \textsf{(sliding)}}
$$

:::

$\mathsf{\mu_s}$ and $\mathsf{\mu_k}$ are dimensionless coefficients (always $\mathsf{\mu_k < \mu_s}$).

**Key point:** friction always acts **opposing** the direction of motion (or tendency of motion).

::::

:::{card} Tension

**Tension** $\mathsf{F_T}$ is the pulling force transmitted through a rope, cable or string. At any point in an ideal (massless) rope, the tension is the same throughout.

If a mass $\mathsf{m}$ hangs from a rope and is accelerating upward at $\mathsf{a}$, taking upward as positive:

$$
\begin{aligned} \mathsf{F_T - mg} &\mathsf{{}= ma} \\[1ex] \mathsf{F_T} &\mathsf{{}= m(g + a)} \end{aligned}
$$

:::

:::{card} Free body diagrams

A **free body diagram (FBD)** shows a single object with all forces acting on it drawn as arrows from the object's centre. Steps:

1. Isolate the object (draw it alone).
2. Draw every force with an arrow labelled: magnitude and direction.
3. Choose a coordinate system (often aligned with the surface or the motion).
4. Apply $\mathsf{\sum \vec{F} = m\vec{a}}$ in each component direction.

```{figure} figures/hand/web/5_skateboard.png
:alt: Left: a stick figure of Lily on a skateboard, with a navy arrow labelled v showing she moves to the right. Right: her free-body diagram. A dot labelled m has the normal force F_N pointing up and the gravitational force F_g = mg pointing down, the two arrows equal in length.
:width: 469px

Lily skating at constant velocity $\mathsf{\vec{v}}$. She is not accelerating, so the two forces are equal and opposite.
```

```{figure} figures/hand/web/5_hat.png
:alt: Left: a stick figure of Lily wearing a tall top hat with a flower. Right: the free-body diagram of Lily and her hat together. A dot labelled m + m_H has the normal force F_N pointing up and the gravitational force F_g = (m + m_H) g pointing down.
:width: 446px

Choosing the system: Lily and her hat together, so the mass is $\mathsf{m + m_H}$.
```

:::

:::{card} Worked example: sliding penguin

```{figure} figures/hand/web/5_slope.png
:alt: Left: a crate on a slope that rises to the right at angle theta. The gravitational force F_g points straight down from a dot at the crate's centre. A second dot marks where the crate touches the slope: from it, the normal force F_N points away from the slope, perpendicular to it, and friction F_mu points up the slope. Dotted arrows split F_g into F_g cos theta, into the slope, and F_g sin theta, down the slope. The angle theta is marked at the bottom of the slope and again between F_g and the line perpendicular to the slope. Right: the same forces as a free-body diagram with two dots, the centre and the contact point, joined by a short line.
:width: 658px

The penguin feels the same three forces as a crate on a slope.
```

A penguin slides at constant speed $\mathsf{5.5\,m\,s^{-1}}$ down an icy slope at $\mathsf{\theta = 11^\circ}$.

**Constant speed $\mathsf{\Rightarrow}$ zero net force** (N1). Split the forces into components parallel ($\mathsf{\para}$) and perpendicular ($\mathsf{\perp}$) to the slope, taking down the slope as positive. Along the slope, the component of the gravitational force pulls the penguin forward and friction opposes the motion. Perpendicular to the slope, $\mathsf{F_N = mg\,\textsf{cos}\,\theta}$:

$$
\begin{aligned} \mathsf{{\textstyle\sum} F_{\para}} &\mathsf{{}= mg\,\textsf{sin}\,\theta - F_\mu = 0} \\[1ex] \mathsf{mg\,\textsf{sin}\,\theta} &\mathsf{{}= \mu_k F_N = \mu_k\,mg\,\textsf{cos}\,\theta} \\[1ex] \mathsf{\mu_k} &\mathsf{{}= \textsf{tan}\,\theta = \textsf{tan}(11^\circ) \approx 0.194} \end{aligned}
$$

:::

## Practice: Forces Problems

Pick your cactus (see [How to revise](intro.md)). The sliding penguin worked example above shows a full solution.

Each answer lists the battle cards it uses. Working shows values rounded to 3 or 4 significant figures, but the calculation keeps every digit until the final answer.

:::::{admonition} 🌵 Warm-up
:class: dropdown cactus
:icon: false

Each problem uses one or two battle cards, like the first part of an exam question.

::::{admonition} Try it yourself: hanging mass
:class: try-it
:icon: false

A $\mathsf{2.0\,kg}$ mass hangs at rest from a rope attached to the ceiling.

a) Draw the free body diagram.

b) What is the tension in the rope?

:::{admonition} Answer
:class: dropdown

Cards used: [🔧 free-body diagrams](#card-fbd), [🔑 tension](#card-tension), [⚡ gravitational force](#card-weight).

```{figure} figures/hand/web/5_fbd_hanging.png
:alt: Left: a circus performer hanging from a rope. Right: her free-body diagram, a dot with tension F_T pointing up and the gravitational force F_g pointing down, equal in length.
:width: 299px

Hanging at rest: the tension balances the gravitational force.
```

a) Two forces act on the mass: the tension $\mathsf{F_T}$ upward and the gravitational force $\mathsf{mg}$ downward.

b) The mass is at rest, so $\mathsf{a = 0}$. Taking upward as positive:

$$
\begin{aligned} \mathsf{F_T - mg} &\mathsf{{}= 0} \\[1ex] \mathsf{F_T} &\mathsf{{}= mg = (2.0\,kg)(9.81\,m\,s^{-2}) = 20\,N} \end{aligned}
$$

(19.6 N before rounding to 2 significant figures.)

:::

::::

::::{admonition} Try it yourself: will the box move?
:class: try-it
:icon: false

A $\mathsf{5.0\,kg}$ box rests on a level floor. The coefficient of static friction is $\mathsf{\mu_s = 0.40}$.

a) What is the normal force on the box?

b) What is the largest static friction force the floor can provide?

c) You push the box sideways with $\mathsf{15\,N}$. Does it move? How big is the friction force?

:::{admonition} Answer
:class: dropdown

Cards used: [⚡ normal force](#card-normal), [⚡ friction](#card-friction), [🔧 free-body diagrams](#card-fbd).

```{figure} figures/hand/web/5_fbd_box.png
:alt: Left: a box on a level floor with an arrow labelled PUSH. Right: its free-body diagram. A dot has the normal force F_N up, the gravitational force F_g down, the applied push F_A to the right and friction F_mu to the left. A green double arrow ma points right, for when the push is bigger than friction.
:width: 685px

Forces on a box being pushed along a floor. If it does not move, friction balances the push.
```

a) Level floor, no other vertical forces:

$$
\mathsf{F_N = mg = (5.0\,kg)(9.81\,m\,s^{-2}) = 49\,N}
$$

b) $\mathsf{F_{\mu,max} = \mu_s F_N = (0.40)(49.05\,N) = 20\,N}$ (19.6 N before rounding)

c) $\mathsf{15\,N < 19.6\,N}$, so the box does not move. Static friction is only as big as it needs to be: here $\mathsf{F_\mu = 15\,N}$, balancing your push.

:::

::::

::::{admonition} Try it yourself: your own weight from Newton's law of gravitation
:class: try-it
:icon: false

A person of mass $\mathsf{70.0\,kg}$ stands on Earth's surface. Use the {term}`gravitational constant G`, the {term}`mass of the Earth` and the {term}`radius of the Earth` from the [Table of Physical Constants](constants.md).

a) Calculate the gravitational force between the person and the Earth.

b) Compare your answer with $\mathsf{mg}$, using $\mathsf{g = 9.81\,m\,s^{-2}}$.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 universal gravitation](#card-gravitation), [⚡ gravitational force](#card-weight).

a)
$$
\mathsf{F_G = \dfrac{G\,m_E\,m}{r_E^2} = \dfrac{(6.673 \times 10^{-11}\,N\,m^2\,kg^{-2})(5.9742 \times 10^{24}\,kg)(70.0\,kg)}{(6.3781 \times 10^6\,m)^2} = 686\,N}
$$

b) $\mathsf{mg = (70.0\,kg)(9.81\,m\,s^{-2}) = 687\,N}$. The two agree to within 0.1%: $\mathsf{F_g = mg}$ is the universal law with the Earth's mass and radius folded into $\mathsf{g}$.

**Watch out:** the small difference comes from rounding $\mathsf{g}$ to 9.81 and from the Earth not being a perfect sphere. In your own working, keep every digit in your calculator and round only the final answer. Rounding $\mathsf{F_G}$ to 690 N before comparing would hide the agreement.

:::

::::

:::::

:::::{admonition} 🌵🌵 Exam style
:class: dropdown cactus
:icon: false

Each problem has several steps and needs more than one battle card, like a whole exam question.

::::{admonition} Try it yourself: crate on a slope
:class: try-it
:icon: false

A $\mathsf{12.0\,kg}$ crate sits on a ramp whose angle $\mathsf{\theta}$ above the horizontal can be raised slowly. The coefficients of friction are $\mathsf{\mu_s = 0.40}$ and $\mathsf{\mu_k = 0.30}$.

a) Draw the free body diagram of the crate. Split the forces into components parallel ($\mathsf{\para}$) and perpendicular ($\mathsf{\perp}$) to the slope.

b) Show that the crate starts to slide when $\mathsf{\textsf{tan}\,\theta = \mu_s}$, and find this angle.

c) The ramp is raised to $\mathsf{30.0^\circ}$ and the crate slides. Find the normal force.

d) Find the crate's acceleration down the slope.

:::{admonition} Answer
:class: dropdown

Cards used: [🔧 free-body diagrams](#card-fbd), [⚡ resolving into components](#card-components), [⚡ normal force](#card-normal), [⚡ friction](#card-friction), [⚡ Newton's second law](#card-n2).

```{figure} figures/hand/web/5_slope.png
:alt: Left: a crate on a slope that rises to the right at angle theta. The gravitational force F_g points straight down from a dot at the crate's centre. A second dot marks where the crate touches the slope: from it, the normal force F_N points away from the slope, perpendicular to it, and friction F_mu points up the slope. Dotted arrows split F_g into F_g cos theta, into the slope, and F_g sin theta, down the slope. The angle theta is marked at the bottom of the slope and again between F_g and the line perpendicular to the slope. Right: the same forces as a free-body diagram with two dots, the centre and the contact point, joined by a short line.
:width: 658px

Forces on a crate on a slope, drawn where they act. The slope angle $\mathsf{\theta}$ reappears between $\mathsf{F_g}$ and the line perpendicular to the slope.
```

a) Three forces: the gravitational force $\mathsf{mg}$ straight down, the normal force $\mathsf{F_N}$ perpendicular to the slope, and friction $\mathsf{F_\mu}$ up the slope. It splits into $\mathsf{mg\,\textsf{sin}\,\theta}$ down the slope and $\mathsf{mg\,\textsf{cos}\,\theta}$ into the slope.

b) There is no acceleration perpendicular to the slope, so $\mathsf{F_N = mg\,\textsf{cos}\,\theta}$. Just before slipping, friction is at its maximum and balances the pull down the slope:

$$
\begin{aligned} \mathsf{mg\,\textsf{sin}\,\theta} &\mathsf{{}= \mu_s\,mg\,\textsf{cos}\,\theta} \\[1ex] \mathsf{\textsf{tan}\,\theta} &\mathsf{{}= \mu_s} \\[1ex] \mathsf{\theta} &\mathsf{{}= \textsf{tan}^{-1}(0.40) = 21.8^\circ} \end{aligned}
$$

c)
$$
\mathsf{F_N = mg\,\textsf{cos}\,\theta = (12.0\,kg)(9.81\,m\,s^{-2})\,\textsf{cos}\,30.0^\circ = 102\,N}
$$

d) Along the slope, taking down the slope as positive:

$$
\begin{aligned} \mathsf{ma} &\mathsf{{}= mg\,\textsf{sin}\,\theta - \mu_k\,mg\,\textsf{cos}\,\theta} \\[1ex] \mathsf{a} &\mathsf{{}= g\,(\textsf{sin}\,\theta - \mu_k\,\textsf{cos}\,\theta)} \\[1ex] &\mathsf{{}= (9.81\,m\,s^{-2})(0.500 - 0.30 \times 0.866) = 2.36\,m\,s^{-2}} \end{aligned}
$$

The mass cancels, so any crate on this ramp has the same acceleration.

**Watch out:** the diagram draws each force where it acts. Gravity acts at the crate's centre, but the normal force and friction act where the crate touches the slope, below the centre. A simple free-body diagram puts every force at the centre, and that gives the right answers for sliding. But because the contact forces act below the centre, they can also make the crate turn. That turning effect is a torque (see [](10_rotation.md) and [🔑 torque](#card-torque)). For a crate that slides without tipping over, the turning effects cancel.

:::

::::

::::{admonition} Try it yourself: sports car on a bend
:class: try-it
:icon: false

A sports car (mass $\mathsf{850\,kg}$) drives around an unbanked circular bend of radius $\mathsf{200\,m}$ at $\mathsf{61.0\,m\,s^{-1}}$. A downforce of $\mathsf{10.0 \times 10^3\,N}$ pushes the car onto the road.

a) Find the total normal force on the car (balancing gravity plus the downforce).

b) Find the centripetal force needed. (The formula $\mathsf{F_c = mv^2/r}$ is introduced in [](06_ucm.md).)

c) Hence find the coefficient of static friction $\mathsf{\mu_s}$, assuming the car is just on the point of sliding.

:::{admonition} Answer
:class: dropdown

```{figure} figures/hand/web/5_fbd_car_downforce.png
:alt: A free-body diagram of a racing car on a bend, seen from behind: the normal force F_N up, the downforce F_D and the gravitational force F_g down, friction F_mu sideways towards the centre of the bend, and a green double arrow m a_c in the same direction.
:width: 182px

A sports car on a bend, seen from behind. The downforce presses it onto the road, so the normal force is bigger than $\mathsf{mg}$.
```

Cards used: [⚡ normal force](#card-normal), [⚡ centripetal acceleration and force](#card-centripetal), [⚡ friction](#card-friction).

a)
$$
\mathsf{F_N = mg + F_D = (850\,kg)(9.81\,m\,s^{-2}) + 10\,000\,N = 18\,340\,N}
$$

b)
$$
\mathsf{F_c = \dfrac{mv^2}{r} = \dfrac{(850\,kg)(61.0\,m\,s^{-1})^2}{200\,m} = 15\,810\,N}
$$

c) Friction provides the centripetal force, and is at its maximum:

$$
\begin{aligned} \mathsf{\mu_s F_N} &\mathsf{{}= F_c} \\[2ex] \mathsf{\mu_s} &\mathsf{{}= \dfrac{15\,810\,N}{18\,340\,N} = 0.86} \end{aligned}
$$

:::

::::

::::{admonition} Try it yourself: surface gravity of the Moon
:class: try-it
:icon: false

The Moon has mass $\mathsf{m_M = 7.34 \times 10^{22}\,kg}$ and radius $\mathsf{r_M = 1.74 \times 10^6\,m}$. The {term}`gravitational constant G` is on the [Table of Physical Constants](constants.md).

a) An object of mass $\mathsf{m}$ sits on the Moon's surface. By setting $\mathsf{mg_M}$ equal to the universal law of gravitation, show that $\mathsf{g_M = \dfrac{G\,m_M}{r_M^2}}$.

b) Calculate $\mathsf{g_M}$.

c) How many times smaller is $\mathsf{g_M}$ than Earth's $\mathsf{g = 9.81\,m\,s^{-2}}$?

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 universal gravitation](#card-gravitation), [⚡ gravitational force](#card-weight).

a) The mass $\mathsf{m}$ cancels:

$$
\begin{aligned} \mathsf{mg_M} &\mathsf{{}= \dfrac{G\,m_M\,m}{r_M^2}} \\[2ex] \mathsf{g_M} &\mathsf{{}= \dfrac{G\,m_M}{r_M^2}} \end{aligned}
$$

The distance is $\mathsf{r_M}$ because $\mathsf{r_{12}}$ is measured from the Moon's centre.

b)
$$
\mathsf{g_M = \dfrac{(6.673 \times 10^{-11}\,N\,m^2\,kg^{-2})(7.34 \times 10^{22}\,kg)}{(1.74 \times 10^6\,m)^2} = 1.62\,m\,s^{-2}}
$$

c) $\mathsf{\dfrac{9.81}{1.62} = 6.1}$: gravity on the Moon is about 6 times weaker than on Earth.

:::

::::

:::::

:::::{admonition} 🌵🌵🌵 Going further
:class: dropdown cactus
:icon: false

Not examined: something extra for the curious.

::::{admonition} Going further: why do astronauts float?
:class: try-it
:icon: false

The International Space Station orbits about $\mathsf{400\,km}$ above Earth's surface. Use the {term}`gravitational constant G`, the {term}`mass of the Earth` and the {term}`radius of the Earth`.

a) Use $\mathsf{g = \dfrac{G\,m_E}{r^2}}$ to find $\mathsf{g}$ at the height of the space station. What fraction of the surface value is it?

b) Gravity is still strong up there. So why do astronauts float?

:::{admonition} Answer
:class: dropdown

```{figure} figures/hand/web/5_fbd_astronaut.png
:alt: Left: an astronaut orbiting the Earth on a dashed circle. Right: the astronaut's free-body diagram, a dot with a single red arrow F_g pointing down, towards the Earth's centre, and a green double arrow ma in the same direction.
:width: 554px

In orbit, gravity is the only force. Nothing pushes back, so the normal force is zero.
```

Cards used: [🔑 universal gravitation](#card-gravitation), [⚡ normal force](#card-normal).

a) The distance is measured from the Earth's centre:

$$
\begin{aligned} \mathsf{r} &\mathsf{{}= r_E + h = 6.3781 \times 10^6\,m + 4.0 \times 10^5\,m = 6.78 \times 10^6\,m} \\[2ex] \mathsf{g} &\mathsf{{}= \dfrac{(6.673 \times 10^{-11}\,N\,m^2\,kg^{-2})(5.9742 \times 10^{24}\,kg)}{(6.78 \times 10^6\,m)^2} = 8.7\,m\,s^{-2}} \end{aligned}
$$

That is about 89% of the value at the surface.

b) The station and everyone in it are falling towards the Earth all the time. They move sideways so fast that they keep missing it: this is an orbit (see [](06_ucm.md)). Because everything falls together, the floor never pushes back on the astronauts. The normal force is zero, so they feel weightless.

:::

::::

:::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

[Open this chapter's Python examples in Google Colab](https://colab.research.google.com/github/dorksquith/FoundationMechanics/blob/main/notebooks/05_forces.ipynb) (runs in your browser, nothing to install). See [](optional-python.md) for how it works.

**Worked example: sliding penguin**

A penguin slides at constant speed down a slope at $\mathsf{11^\circ}$. Find $\mathsf{\mu_k}$.

Python first used in this example:

| Python syntax | Explanation |
| --- | --- |
| `np.tan(x)` | tangent of `x` (in radians) |
| `np.radians(x)` | convert degrees to radians |

```{code-cell} python
import numpy as np

theta_deg = 11.0                    # slope angle in degrees
theta     = np.radians(theta_deg)

# At constant velocity: mu_k = tan(theta)
mu_k = np.tan(theta)
print(f"Coefficient of kinetic friction: mu_k = {mu_k:.3f}")
```

**Try it yourself: sports car**

A $\mathsf{850\,kg}$ car drives around a $\mathsf{200\,m}$ radius bend at $\mathsf{61.0\,m\,s^{-1}}$ with a $\mathsf{10{,}000\,N}$ downforce. Find $\mathsf{\mu_s}$.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
m  = 850.0     # mass (kg)
v  = 61.0      # speed (m/s)
r  = 200.0     # radius (m)
g  = 9.81      # (m/s²)
F_D = 10000.0  # downforce (N)

F_N = m * g + F_D             # total normal force
F_c = m * v**2 / r            # centripetal force needed
mu_s = F_c / F_N

print(f"Normal force: {F_N:.0f} N")
print(f"Centripetal force needed: {F_c:.0f} N")
print(f"Coefficient of static friction: mu_s = {mu_s:.3f}")
```

:::

::::
