---
numbering:
  title: false
  headings: false
  equation: false
---

# Battle Cards

Battle cards collect the mechanics tools you will reach for again and again. There are three kinds:

- **🔧 Toolbox cards** are skills you use in almost every question.
- **⚡ Everywhere cards** are formulas that turn up across many topics, so you will need them in questions about other things too.
- **🔑 Topic cards** are the key to one topic. Every exam has a question on each topic, so each topic card wins you marks every year.

Each card tells you whether it is ★ Need to know or ✅ provided in the exam (a few say "No separate formula to learn", because they follow from other cards), when to use it, what to watch out for, and where it shows up.

## 🔧 Toolbox

:::{admonition} 🔧 Toolbox: units and prefixes
:class: battle battle-toolbox
:icon: false
:label: card-units

$$
\mathsf{1\,\textsf{cm} = 10^{-2}\,\textsf{m} \qquad 1\,\textsf{cm}^3 = (10^{-2})^3\,\textsf{m}^3 = 10^{-6}\,\textsf{m}^3}
$$

✅ The prefixes are provided on the Table of Physical Constants. I have reproduced some of the [useful values in the table](constants.md) for convenience during revision.

**Use it when:** a quantity has a prefix (km, cm, µm) or a non-SI unit (hours, grams). Convert to SI base units (kg, m, s) before you calculate.

**Watch out:** a prefix on a squared or cubed unit is squared or cubed too: $\mathsf{1\,\textsf{cm}^3 = 10^{-6}\,\textsf{m}^3}$, not $\mathsf{10^{-2}\,\textsf{m}^3}$.

**Shows up in:** every chapter.
:::

:::{admonition} 🔧 Toolbox: lengths, areas and volumes
:class: battle battle-toolbox
:icon: false
:label: card-geometry

$$
\mathsf{\textsf{circumference} = 2\pi r \qquad \textsf{area of a circle} = \pi r^2 \qquad \textsf{volume} = \textsf{area} \times \textsf{length}}
$$

where $\mathsf{r}$ is the radius and $\mathsf{d}$ is the diameter.

★ Need to know

**Use it when:** a question involves wheels, discs, wires, pipes or flat sheets. One turn of a wheel moves it forward $\mathsf{2\pi r}$. A sheet, slab or cylinder has volume = area × thickness (or height), so you can go from a volume to an area or a length and back.

**Watch out:** check whether you are given the radius or the diameter: $\mathsf{r = d/2}$. Use dimensions to check which formula you need: an area has units of m², so $\mathsf{\pi r^2}$ is an area and $\mathsf{2\pi r}$ is a length.

**Shows up in:** [](01_numbersunitsdirections.md), [](06_ucm.md) and [](09_angular_vars.md).
:::

:::{admonition} 🔧 Toolbox: scientific notation
:class: battle battle-toolbox
:icon: false
:label: card-scinot

$$
\mathsf{N = m \times 10^n \qquad 1 \leq m < 10}
$$

where $\mathsf{m}$ is a number from 1 to just under 10 and $\mathsf{n}$ is a whole number (the power of ten).

**Use it when:** a number is very large or very small, such as $\mathsf{G = 6.673 \times 10^{-11}\,N\,m^2\,kg^{-2}}$. In Python, this is written `6.673e-11`.

**Watch out:** when you multiply, multiply the numbers and add the powers: $\mathsf{(2 \times 10^3)(3 \times 10^4) = 6 \times 10^7}$.

**Shows up in:** every chapter.
:::

:::{admonition} 🔧 Toolbox: significant figures
:class: battle battle-toolbox
:icon: false
:label: card-sigfigs

Use the smallest number of significant figures given in the question. With no other clues, 3 significant figures is usually a safe bet.

**Use it when:** you write down any final answer.

**Watch out:** keep extra digits in the middle of a calculation and round only at the end. Rounding too early can change your final answer.

**Shows up in:** every answer you give.
:::

:::{admonition} 🔧 Toolbox: free-body diagrams
:class: battle battle-toolbox
:icon: false
:label: card-fbd

1. Draw the object on its own.
2. Draw an arrow for every force acting on it, and label each one.
3. Choose your axes, for example along and perpendicular to a slope.
4. Apply $\mathsf{\sum\vec{F} = m\vec{a}}$ along each axis.

**Use it when:** a question involves forces. Questions often ask you to draw the diagram itself.

**Watch out:** only draw forces acting **on** the object, not forces it exerts on other things.

**Shows up in:** [](04_relmo_newton.md), [](05_forces.md), [](06_ucm.md) and [](10_rotation.md).
:::

:::{admonition} 🔧 Toolbox: unit-vector notation
:class: battle battle-toolbox
:icon: false
:label: card-unitvec

$$
\mathsf{\vec{a} = a_x\hat{\imath} + a_y\hat{\jmath}}
$$

where $\mathsf{a_x}$ and $\mathsf{a_y}$ are the x and y components of $\mathsf{\vec{a}}$, and $\mathsf{\hat{\imath}}$ and $\mathsf{\hat{\jmath}}$ are unit vectors (length 1) along the x and y axes.

**Use it when:** a question asks for a vector "in unit-vector notation", or tells you which directions $\mathsf{\hat{\imath}}$ and $\mathsf{\hat{\jmath}}$ point (for example east and north).

**Watch out:** a vector answer needs its direction as well as its size: write $\mathsf{\vec{a} = -1.70\,m\,s^{-2}\,\hat{\jmath}}$, not just $\mathsf{1.70\,m\,s^{-2}}$.

**Shows up in:** [](01_numbersunitsdirections.md), [](02_kinematics.md), [](04_relmo_newton.md) and [](08_momentum.md).
:::

:::{admonition} 🔧 Toolbox: sin and cos graphs
:class: battle battle-toolbox
:icon: false
:label: card-sincos

```{figure} figures/hand/web/3_sincos.png
:width: 600px
:alt: Two hand-drawn graphs from 0 to 360 degrees. The sin theta curve starts at 0, peaks at 1 at 90 degrees, crosses 0 at 180 degrees, dips to minus 1 at 270 degrees and returns to 0 at 360 degrees. The cos theta curve starts at 1, crosses 0 at 90 degrees, dips to minus 1 at 180 degrees, crosses 0 at 270 degrees and returns to 1 at 360 degrees.

Sketch these from memory: sin starts at 0, cos starts at 1.
```

$$
\begin{aligned}
\mathsf{\textsf{sin}\,\theta = 0} &\mathsf{{}\ \textsf{at}\ 0^\circ,\ 180^\circ,\ 360^\circ} &&\mathsf{\textsf{sin}\,90^\circ = 1,\ \ \textsf{sin}\,270^\circ = -1}\\[1ex]
\mathsf{\textsf{cos}\,\theta = 0} &\mathsf{{}\ \textsf{at}\ 90^\circ,\ 270^\circ} &&\mathsf{\textsf{cos}\,0^\circ = 1,\ \ \textsf{cos}\,180^\circ = -1}
\end{aligned}
$$

**Use it when:** you need to spot quickly when a quantity is zero, biggest, or negative.
- **Torque:** $\mathsf{\tau = rF\,\textsf{sin}\,\theta_{rF}}$ is zero when the force points along the lever arm (0° or 180°), and biggest when it is at 90°. See [🔑 torque](#card-torque).
- **Work:** $\mathsf{W = F\,\textsf{cos}\,\theta\;\Delta s}$ is zero when the force is at 90° to the motion (for example the normal force, or the centripetal force), biggest at 0°, and negative at 180° (for example friction). See [🔑 work](#card-work).

**Watch out:** check which angle $\mathsf{\theta}$ is. It is the angle **between** the two vectors, not the angle to the horizontal.

**Shows up in:** [](03_projectiles.md), [](07_energy.md) and [](10_rotation.md).
:::

## ⚡ Everywhere cards

:::{admonition} ⚡ Everywhere: g, gravity near Earth's surface
:class: battle battle-everywhere
:icon: false
:label: card-g

$$
\mathsf{g = 9.81\,m\,s^{-2}}
$$

✅ Provided on the front page of the exam. (The Table of Physical Constants gives $\mathsf{9.807\,m\,s^{-2}}$.)

**Use it when:** anything falls, is thrown, has weight, or slides on a slope near Earth's surface.

**Watch out:** $\mathsf{g}$ is the size of the acceleration, so it is always positive. The direction comes in when you write the vector: $\mathsf{\vec{a} = -g\,\hat{\jmath}}$, taking $\mathsf{\hat{\jmath}}$ as upward.

**Shows up in:** [](01_numbersunitsdirections.md), [](02_kinematics.md), [](03_projectiles.md), [](05_forces.md), [](07_energy.md) and [](10_rotation.md).
:::

:::{admonition} ⚡ Everywhere: gravitational force near Earth's surface
:class: battle battle-everywhere
:icon: false
:label: card-weight

$$
\mathsf{F_g = mg}
$$

where $\mathsf{F_g}$ is the gravitational force, $\mathsf{m}$ is the object's mass and $\mathsf{g = 9.81\,m\,s^{-2}}$.

★ Need to know

**Use it when:** an object has mass near Earth's surface. The gravitational force appears on almost every free-body diagram.

**Watch out:** $\mathsf{F_g}$ is a force, in newtons; mass is in kilograms. In these notes, as in the lectures, your **weight** is the total force from everything holding you up (normal force, friction, tension). It equals $\mathsf{mg}$ when you are not accelerating. Cutnell & Johnson and the engineering modules use "weight" to mean $\mathsf{mg}$, so if a question gives a weight as a number (say 985 N), it usually means $\mathsf{mg}$.

**Shows up in:** [](05_forces.md), [](07_energy.md) and [](10_rotation.md).
:::

:::{admonition} ⚡ Everywhere: suvat
:class: battle battle-everywhere
:icon: false
:label: card-suvat

$$
\mathsf{s = ut + \dfrac{1}{2}at^2 \qquad v = u + at \qquad v^2 - u^2 = 2as}
$$

where $\mathsf{s}$ is the displacement, $\mathsf{u}$ the initial velocity, $\mathsf{v}$ the final velocity, $\mathsf{a}$ the acceleration and $\mathsf{t}$ the time taken.

✅ Provided on the front page of the exam.

**Use it when:** the acceleration is constant. Each equation leaves out one of $\mathsf{s, u, v, a, t}$: choose the one that leaves out the quantity you neither know nor need.

**Watch out:** decide which direction is positive before you start, and use that choice for every quantity.

**Shows up in:** [](02_kinematics.md), [](03_projectiles.md) and [](04_relmo_newton.md) (and in angular form in [](06_ucm.md), [](09_angular_vars.md) and [](10_rotation.md)).
:::

:::{admonition} ⚡ Everywhere: Newton's second law
:class: battle battle-everywhere
:icon: false
:label: card-n2

$$
\mathsf{\sum\vec{F} = m\vec{a}}
$$

where $\mathsf{\sum\vec{F}}$ is the net force (the vector sum of every force on the object), $\mathsf{m}$ is its mass and $\mathsf{\vec{a}}$ its acceleration.

★ Need to know

**Use it when:** you know the forces and want the acceleration, or you know the acceleration and want a force.

**Watch out:** add the forces as vectors, component by component, before you use them. If the velocity is constant, $\mathsf{\vec{a} = \vec{0}}$, so the forces must balance (Newton's first law).

**Shows up in:** [](04_relmo_newton.md), [](05_forces.md), [](06_ucm.md) and [](08_momentum.md).
:::

:::{admonition} ⚡ Everywhere: SOH-CAH-TOA
:class: battle battle-everywhere
:icon: false
:label: card-sohcahtoa

$$
\mathsf{\textsf{sin}\,\theta = \dfrac{\textsf{opp}}{\textsf{hyp}} \qquad \textsf{cos}\,\theta = \dfrac{\textsf{adj}}{\textsf{hyp}} \qquad \textsf{tan}\,\theta = \dfrac{\textsf{opp}}{\textsf{adj}}}
$$

where opp is the side opposite the angle $\mathsf{\theta}$, adj is the side next to it, and hyp is the hypotenuse (the longest side, opposite the right angle).

★ Need to know

**Use it when:** there is an angle and you need a side, for example a component of a velocity or a force.

**Watch out:** set your calculator to degrees or radians to match the angle you are given.

**Shows up in:** [](01_numbersunitsdirections.md), [](03_projectiles.md), [](05_forces.md), [](07_energy.md) and [](10_rotation.md).
:::

:::{admonition} ⚡ Everywhere: arc length, speed and acceleration on a circle
:class: battle battle-everywhere
:icon: false
:label: card-rtheta

$$
\mathsf{s = r\theta \qquad v = r\omega \qquad a_T = r\alpha}
$$

where $\mathsf{r}$ is the distance from the axis, $\mathsf{s}$ is the distance moved along the circle, $\mathsf{v}$ is the speed, $\mathsf{a_T}$ is the tangential acceleration (along the circle), and $\mathsf{\theta}$, $\mathsf{\omega}$ and $\mathsf{\alpha}$ are the angle turned, the angular velocity and the angular acceleration.

★ Need to know

**Use it when:** you need to switch between how far or how fast a point on a rotating object moves, and how far or how fast the object turns.

**Watch out:** $\mathsf{\theta}$, $\mathsf{\omega}$ and $\mathsf{\alpha}$ must be in radians (rad, rad s⁻¹, rad s⁻²), not degrees or revolutions.

**Shows up in:** [](06_ucm.md), [](09_angular_vars.md) and [](10_rotation.md).
:::

:::{admonition} ⚡ Everywhere: resolving into components
:class: battle battle-everywhere
:icon: false
:label: card-components

$$
\mathsf{u_x = u\,\textsf{cos}\,\theta \qquad u_y = u\,\textsf{sin}\,\theta}
$$

where $\mathsf{u}$ is the size of the vector, $\mathsf{\theta}$ is its angle from the x-axis, and $\mathsf{u_x}$ and $\mathsf{u_y}$ are its x and y components.

★ Need to know (with $\mathsf{\theta}$ measured from the x-axis)

**Use it when:** a vector points at an angle: a launch velocity, a force on a slope, a pull on a rope.

**Watch out:** these forms only work when $\mathsf{\theta}$ is measured from the x-axis. If it is measured from the y-axis or from a slope, sin and cos swap places: draw the triangle and use SOH-CAH-TOA.

**Shows up in:** [](03_projectiles.md), [](05_forces.md), [](07_energy.md) and [](10_rotation.md).
:::

:::{admonition} ⚡ Everywhere: normal force
:class: battle battle-everywhere
:icon: false
:label: card-normal

$$
\mathsf{F_N = mg \;\; \textsf{(level surface)} \qquad F_N = mg\,\textsf{cos}\,\theta \;\; \textsf{(slope at angle}\;\theta\textsf{)}}
$$

where $\mathsf{F_N}$ is the normal force (the push from the surface, at right angles to it), $\mathsf{m}$ is the mass and $\mathsf{\theta}$ is the angle of the slope to the horizontal.

No separate formula to learn: it comes from SOH-CAH-TOA and Newton's laws applied perpendicular to the surface.

**Use it when:** something rests or slides on a surface, especially when friction is involved ($\mathsf{F_\mu = \mu_k F_N}$).

**Watch out:** $\mathsf{F_N = mg}$ only on a level surface with no other vertical forces. On a slope, in an accelerating lift, or with an extra push or downforce, it changes.

**Shows up in:** [](05_forces.md).
:::

:::{admonition} ⚡ Everywhere: friction
:class: battle battle-everywhere
:icon: false
:label: card-friction

$$
\mathsf{F_\mu \leq \mu_s F_N \;\; \textsf{(not sliding)} \qquad F_\mu = \mu_k F_N \;\; \textsf{(sliding)}}
$$

where $\mathsf{F_\mu}$ is the friction force, $\mathsf{F_N}$ is the normal force, and $\mathsf{\mu_s}$ and $\mathsf{\mu_k}$ are the coefficients of static and kinetic friction (numbers with no units).

★ Need to know

**Use it when:** something slides, or is on the point of sliding: slopes, braking, cars on bends.

**Watch out:** static friction is only as big as it needs to be, up to $\mathsf{\mu_s F_N}$. Use the maximum only when the object is just about to slip.

**Shows up in:** [](05_forces.md) and [](07_energy.md).
:::

:::{admonition} ⚡ Everywhere: centripetal acceleration and force
:class: battle battle-everywhere
:icon: false
:label: card-centripetal

$$
\mathsf{a_c = \dfrac{v^2}{r} = r\omega^2 \qquad F_c = \dfrac{mv^2}{r}}
$$

where $\mathsf{a_c}$ and $\mathsf{F_c}$ are the centripetal acceleration and force (towards the centre), $\mathsf{m}$ is the mass, $\mathsf{v}$ is the speed, $\mathsf{r}$ is the radius of the circle and $\mathsf{\omega}$ is the angular velocity.

★ Need to know

**Use it when:** anything moves in a circle: bends, orbits, Ferris wheels, tumble dryers.

**Watch out:** centripetal force is not a new force. It is whichever real force (friction, tension, gravity, the normal force) points towards the centre.

**Shows up in:** [](05_forces.md), [](06_ucm.md) and [](09_angular_vars.md).
:::

:::{admonition} ⚡ Everywhere: Newton's first law
:class: battle battle-everywhere
:icon: false
:label: card-n1

$$
\mathsf{\sum\vec{F} = \vec{0} \;\Leftrightarrow\; \vec{v} = \textsf{constant}}
$$

where $\mathsf{\sum\vec{F}}$ is the net force on the object and $\mathsf{\vec{v}}$ is its velocity.

★ Need to know

**Use it when:** a question says "at rest", "constant velocity" or "constant speed in a straight line": the forces balance.

**Watch out:** constant speed in a circle is not constant velocity, because the direction changes. There is a net force, so Newton's first law does not apply.

**Shows up in:** [](04_relmo_newton.md), [](05_forces.md) and [](10_rotation.md).
:::

## 🔑 Topic cards

### Numbers, Units & Directions

:::{admonition} 🔑 Topic: vector magnitude
:class: battle battle-topic
:icon: false
:label: card-magnitude

$$
\mathsf{|\vec{a}| = \sqrt{a_x^2 + a_y^2}}
$$

where $\mathsf{|\vec{a}|}$ is the size (magnitude) of $\mathsf{\vec{a}}$, and $\mathsf{a_x}$ and $\mathsf{a_y}$ are its x and y components.

★ Need to know

**Use it when:** you have the components of a vector and need its size.

**Watch out:** square the components before you add them. A magnitude is never negative.

**Shows up in:** [](01_numbersunitsdirections.md), [](03_projectiles.md) and [](04_relmo_newton.md).
:::

:::{admonition} 🔑 Topic: direction of a vector
:class: battle battle-topic
:icon: false
:label: card-direction

$$
\mathsf{\theta = \textsf{tan}^{-1}\!\left(\dfrac{a_y}{a_x}\right)}
$$

where $\mathsf{\theta}$ is the angle from the positive x-axis, and $\mathsf{a_x}$ and $\mathsf{a_y}$ are the x and y components of $\mathsf{\vec{a}}$.

★ Need to know

**Use it when:** you have the components of a vector and need its angle from the positive x-axis.

**Watch out:** $\mathsf{\textsf{tan}^{-1}}$ only gives angles between $\mathsf{-90^\circ}$ and $\mathsf{+90^\circ}$. Sketch the vector first: if $\mathsf{a_x}$ is negative, add $\mathsf{180^\circ}$ to the calculator answer.

**Shows up in:** [](01_numbersunitsdirections.md) and [](03_projectiles.md).
:::

:::{admonition} 🔑 Topic: adding vectors
:class: battle battle-topic
:icon: false
:label: card-addvec

$$
\mathsf{\vec{a} + \vec{b} = (a_x + b_x)\hat{\imath} + (a_y + b_y)\hat{\jmath}}
$$

where $\mathsf{a_x}$, $\mathsf{a_y}$ and $\mathsf{b_x}$, $\mathsf{b_y}$ are the x and y components of $\mathsf{\vec{a}}$ and $\mathsf{\vec{b}}$.

★ Need to know

**Use it when:** you combine forces, displacements or velocities.

**Watch out:** add the components separately. You can only add the magnitudes if the vectors point the same way.

**Shows up in:** [](01_numbersunitsdirections.md) and [](04_relmo_newton.md).
:::

### Kinematics

:::{admonition} 🔑 Topic: average velocity
:class: battle battle-topic
:icon: false
:label: card-avgvel

$$
\mathsf{\langle\vec{v}\rangle = \dfrac{\Delta\vec{s}}{\Delta t}}
$$

where the angle brackets $\mathsf{\langle\;\rangle}$ mean "average", $\mathsf{\Delta\vec{s}}$ is the displacement and $\mathsf{\Delta t}$ is the time taken.

★ Need to know

**Use it when:** you know a displacement and a time, or one of them and the average velocity.

**Watch out:** average velocity uses displacement; average speed uses distance. A round trip has zero average velocity, but not zero average speed.

**Shows up in:** [](01_numbersunitsdirections.md), [](02_kinematics.md) and [](04_relmo_newton.md).
:::

### Projectiles

:::{admonition} 🔑 Topic: projectiles
:class: battle battle-topic
:icon: false
:label: card-projectiles

$$
\mathsf{a_x = 0 \qquad a_y = -9.81\,m\,s^{-2} \;\; \textsf{(taking}\;\hat{\jmath}\;\textsf{upward)}}
$$

where $\mathsf{a_x}$ and $\mathsf{a_y}$ are the horizontal and vertical accelerations.

★ Need to know

**Use it when:** something is thrown or launched and then moves under gravity alone. Treat x and y as two separate suvat problems.

**Watch out:** the only thing x and y share is the time $\mathsf{t}$. Find $\mathsf{t}$ from one direction, then use it in the other.

**Shows up in:** [](03_projectiles.md).
:::

### Relative Motion & Newton's Laws

:::{admonition} 🔑 Topic: relative velocity
:class: battle battle-topic
:icon: false
:label: card-relvel

$$
\mathsf{\vec{v}_{AB} = \vec{v}_{AC} + \vec{v}_{CB} \qquad \vec{v}_{AB} = -\vec{v}_{BA}}
$$

where $\mathsf{\vec{v}_{AB}}$ is the velocity of A relative to B (how A moves as seen from B). For a boat on a river: A is the boat, C the water and B the bank.

★ Need to know

**Use it when:** something moves inside something else that is moving: boats in currents, planes in wind, popcorn on a train.

**Watch out:** check that the inner subscripts match: $\mathsf{\vec{v}_{A\textsf{\textbf{C}}} + \vec{v}_{\textsf{\textbf{C}}B}}$.

**Shows up in:** [](04_relmo_newton.md).
:::

:::{admonition} 🔑 Topic: Newton's third law
:class: battle battle-topic
:icon: false
:label: card-n3

If A exerts a force $\mathsf{\vec{F}}$ on B, then B exerts a force $\mathsf{-\vec{F}}$ on A.

★ Need to know

**Use it when:** two objects push or pull on each other: a person pulling on a rope, two skaters pushing apart, a rocket and its exhaust.

**Watch out:** the two forces act on different objects, so they never cancel each other out on a single free-body diagram.

**Shows up in:** [](04_relmo_newton.md).
:::

### Forces

:::{admonition} 🔑 Topic: universal gravitation
:class: battle battle-topic
:icon: false
:label: card-gravitation

$$
\mathsf{F_G = \dfrac{G\,m_1 m_2}{r_{12}^2}}
$$

where $\mathsf{F_G}$ is the gravitational force between two masses $\mathsf{m_1}$ and $\mathsf{m_2}$, $\mathsf{r_{12}}$ is the distance between their centres, and $\mathsf{G}$ is the {term}`gravitational constant G`.

★ Need to know. ✅ $\mathsf{G}$ is provided on the Table of Physical Constants.

**Use it when:** gravity acts between planets, moons, stars or satellites, or you need $\mathsf{g}$ on another planet: $\mathsf{g = \dfrac{Gm}{r^2}}$.

**Watch out:** $\mathsf{r_{12}}$ is measured between the centres. For an orbit, add the planet's radius to the height above its surface.

**Shows up in:** [](01_numbersunitsdirections.md) and [](05_forces.md).
:::

:::{admonition} 🔑 Topic: tension
:class: battle battle-topic
:icon: false
:label: card-tension

$$
\mathsf{F_T - mg = ma \;\; \textsf{(mass hanging from a rope, taking upward as positive)}}
$$

where $\mathsf{F_T}$ is the tension in the rope, $\mathsf{m}$ is the hanging mass and $\mathsf{a}$ is its acceleration.

No separate formula to learn: tension comes from Newton's second law along the rope.

**Use it when:** ropes, strings, cables or pulleys appear.

**Watch out:** the tension in a light rope is the same all the way along it, including over a light, frictionless pulley. A rope can only pull, never push.

**Shows up in:** [](05_forces.md).
:::

### Uniform Circular Motion

:::{admonition} 🔑 Topic: period
:class: battle battle-topic
:icon: false
:label: card-period

$$
\mathsf{T = \dfrac{2\pi}{\omega} \qquad v = \dfrac{2\pi r}{T}}
$$

where $\mathsf{T}$ is the period (the time for one revolution), $\mathsf{\omega}$ is the angular velocity, $\mathsf{v}$ is the speed and $\mathsf{r}$ is the radius of the circle.

★ Need to know

**Use it when:** a question says "one revolution every …" or asks how long one turn takes.

**Watch out:** one revolution is $\mathsf{2\pi}$ rad. Convert revolutions per minute or per second to rad s⁻¹ before you use $\mathsf{\omega}$.

**Shows up in:** [](06_ucm.md).
:::

:::{admonition} 🔑 Topic: angular velocity
:class: battle battle-topic
:icon: false
:label: card-omega

$$
\mathsf{\omega = \dfrac{\Delta\theta}{\Delta t}}
$$

where $\mathsf{\omega}$ is the angular velocity, $\mathsf{\Delta\theta}$ is the angle turned (in radians) and $\mathsf{\Delta t}$ is the time taken.

★ Need to know

**Use it when:** you know the angle turned in a given time, or want it.

**Watch out:** the angle must be in radians, so $\mathsf{\omega}$ comes out in rad s⁻¹.

**Shows up in:** [](06_ucm.md) and [](09_angular_vars.md).
:::

### Energy

:::{admonition} 🔑 Topic: work
:class: battle battle-topic
:icon: false
:label: card-work

$$
\mathsf{W = F\,\textsf{cos}\,\theta\;\Delta s}
$$

where $\mathsf{W}$ is the work done by the force, $\mathsf{F}$ is the size of the force, $\mathsf{\Delta s}$ is the distance moved and $\mathsf{\theta}$ is the angle between the force and the displacement.

★ Need to know

**Use it when:** a force acts while something moves.

**Watch out:** $\mathsf{\theta}$ is the angle between the force and the displacement. A force at right angles to the motion, like the normal force on a level floor, does no work.

**Shows up in:** [](07_energy.md).
:::

:::{admonition} 🔑 Topic: work–energy theorem
:class: battle battle-topic
:icon: false
:label: card-workenergy

$$
\mathsf{W = \Delta KE = \dfrac{1}{2}m(v^2 - u^2)}
$$

where $\mathsf{W}$ is the net work done on the object, $\mathsf{\Delta KE}$ is its change in kinetic energy, $\mathsf{m}$ is its mass, and $\mathsf{u}$ and $\mathsf{v}$ are its initial and final speeds.

★ Need to know

**Use it when:** you know the forces and a distance and want a change in speed, or the reverse.

**Watch out:** $\mathsf{W}$ is the net work done by all the forces together.

**Shows up in:** [](07_energy.md).
:::

:::{admonition} 🔑 Topic: kinetic energy
:class: battle battle-topic
:icon: false
:label: card-ke

$$
\mathsf{KE = \dfrac{1}{2}mv^2}
$$

where $\mathsf{KE}$ is the kinetic energy, $\mathsf{m}$ is the mass and $\mathsf{v}$ is the speed.

★ Need to know

**Use it when:** something is moving: energy questions, braking distances, collisions.

**Watch out:** the speed is squared, so doubling the speed makes the kinetic energy four times bigger.

**Shows up in:** [](07_energy.md) and [](10_rotation.md).
:::

:::{admonition} 🔑 Topic: gravitational potential energy
:class: battle battle-topic
:icon: false
:label: card-pe

$$
\mathsf{PE = mgh}
$$

where $\mathsf{PE}$ is the gravitational potential energy, $\mathsf{m}$ is the mass, $\mathsf{g = 9.81\,m\,s^{-2}}$ and $\mathsf{h}$ is the height above a level you choose as zero.

★ Need to know

**Use it when:** something changes height near Earth's surface.

**Watch out:** only changes in height matter, so you can choose $\mathsf{h = 0}$ wherever is most convenient.

**Shows up in:** [](07_energy.md).
:::

:::{admonition} 🔑 Topic: conservation of energy
:class: battle battle-topic
:icon: false
:label: card-econ

$$
\mathsf{\dfrac{1}{2}mv_i^2 + mgh_i = \dfrac{1}{2}mv_f^2 + mgh_f}
$$

where $\mathsf{m}$ is the mass, $\mathsf{v}$ is the speed, $\mathsf{h}$ is the height, and the subscripts $\mathsf{i}$ and $\mathsf{f}$ mean initial (start) and final (end).

★ Need to know

**Use it when:** something falls, swings, rolls or slides with no friction: compare the start and the end without worrying about the path in between.

**Watch out:** if friction or air resistance acts, mechanical energy is not conserved: some of it becomes heat.

**Shows up in:** [](07_energy.md).
:::

:::{admonition} 🔑 Topic: power
:class: battle battle-topic
:icon: false
:label: card-power

$$
\mathsf{P = \dfrac{\Delta E}{t} = Fv}
$$

where $\mathsf{P}$ is the power, $\mathsf{\Delta E}$ is the energy transferred (or the work done) in a time $\mathsf{t}$, $\mathsf{F}$ is the force and $\mathsf{v}$ is the velocity in the direction of the force.

★ Need to know

**Use it when:** a question mentions light bulbs, engines or motors: power is energy per second.

**Watch out:** power is measured in watts, $\mathsf{1\,W = 1\,J\,s^{-1}}$ (this W is the unit, not work), so convert minutes or hours to seconds. $\mathsf{P = Fv}$ only works when the force points along the velocity.

**Shows up in:** [](07_energy.md).
:::

### Momentum

:::{admonition} 🔑 Topic: momentum
:class: battle battle-topic
:icon: false
:label: card-momentum

$$
\mathsf{\vec{p} = m\vec{v}}
$$

where $\mathsf{\vec{p}}$ is the momentum, $\mathsf{m}$ is the mass and $\mathsf{\vec{v}}$ is the velocity.

★ Need to know

**Use it when:** objects collide, explode apart, or need to be brought to a stop.

**Watch out:** momentum is a vector: two equal momenta in opposite directions add up to zero.

**Shows up in:** [](08_momentum.md) and [](10_rotation.md).
:::

:::{admonition} 🔑 Topic: impulse
:class: battle battle-topic
:icon: false
:label: card-impulse

$$
\mathsf{\vec{J} = \langle\vec{F}\rangle\,\Delta t = \Delta\vec{p}}
$$

where $\mathsf{\vec{J}}$ is the impulse, $\mathsf{\langle\vec{F}\rangle}$ is the average force, $\mathsf{\Delta t}$ is the time it acts for and $\mathsf{\Delta\vec{p}}$ is the change in momentum.

★ Need to know

**Use it when:** a force acts for a short time (a collision, a kick, a landing) and you want the change in momentum or the average force.

**Watch out:** $\mathsf{\Delta\vec{p} = m(\vec{v}_f - \vec{v}_i)}$ is a vector subtraction, so a ball that bounces back has a bigger change in momentum than one that just stops.

**Shows up in:** [](08_momentum.md).
:::

:::{admonition} 🔑 Topic: conservation of momentum
:class: battle battle-topic
:icon: false
:label: card-pcon

$$
\mathsf{\sum\vec{p}_i = \sum\vec{p}_f}
$$

where $\mathsf{\sum\vec{p}_i}$ is the total momentum of all the objects before (initial) and $\mathsf{\sum\vec{p}_f}$ is the total after (final).

★ Need to know

**Use it when:** objects collide or explode apart and no external force acts.

**Watch out:** in two dimensions, conserve the x and y components separately.

**Shows up in:** [](08_momentum.md).
:::

### Angular Variables

:::{admonition} 🔑 Topic: angular acceleration
:class: battle battle-topic
:icon: false
:label: card-alpha

$$
\mathsf{\alpha = \dfrac{\Delta\omega}{\Delta t}}
$$

where $\mathsf{\alpha}$ is the angular acceleration, $\mathsf{\Delta\omega}$ is the change in angular velocity and $\mathsf{\Delta t}$ is the time taken.

★ Need to know

**Use it when:** something spins faster or slower.

**Watch out:** if the rotation is slowing down, $\mathsf{\alpha}$ points the opposite way to $\mathsf{\omega}$.

**Shows up in:** [](06_ucm.md), [](09_angular_vars.md) and [](10_rotation.md).
:::

:::{admonition} 🔑 Topic: angular suvat
:class: battle battle-topic
:icon: false
:label: card-angsuvat

$$
\mathsf{\theta = \omega_0 t + \dfrac{1}{2}\alpha t^2 \qquad \omega = \omega_0 + \alpha t \qquad \omega^2 - \omega_0^2 = 2\alpha\theta}
$$

where $\mathsf{\theta}$ is the angle turned, $\mathsf{\omega_0}$ the initial angular velocity, $\mathsf{\omega}$ the final angular velocity, $\mathsf{\alpha}$ the angular acceleration and $\mathsf{t}$ the time taken.

✅ The linear versions are on the front page of the exam: replace $\mathsf{s \to \theta}$, $\mathsf{u \to \omega_0}$, $\mathsf{v \to \omega}$, $\mathsf{a \to \alpha}$.

**Use it when:** something rotates with constant angular acceleration.

**Watch out:** work in radians: one revolution is $\mathsf{2\pi}$ rad.

**Shows up in:** [](06_ucm.md), [](09_angular_vars.md) and [](10_rotation.md).
:::

### Rotational Dynamics

:::{admonition} 🔑 Topic: torque
:class: battle battle-topic
:icon: false
:label: card-torque

$$
\mathsf{\tau = rF\,\textsf{sin}\,\theta_{rF}}
$$

where $\mathsf{\tau}$ is the torque, $\mathsf{r}$ is the length of the lever arm (from the pivot to where the force acts), $\mathsf{F}$ is the size of the force and $\mathsf{\theta_{rF}}$ is the angle between them.

★ Need to know

**Use it when:** a force tends to turn something about a pivot: a see-saw, a door, a leaning ladder or book.

**Watch out:** $\mathsf{\theta_{rF}}$ is the angle between the lever arm $\mathsf{r}$ and the force $\mathsf{F}$, not the angle to the horizontal.

**Shows up in:** [](10_rotation.md).
:::

:::{admonition} 🔑 Topic: rotational equilibrium
:class: battle battle-topic
:icon: false
:label: card-roteq

$$
\mathsf{\sum\vec{\tau} = \vec{0}}
$$

where $\mathsf{\sum\vec{\tau}}$ is the vector sum of all the torques about a chosen point. When everything turns in one plane, give each torque a sign: anticlockwise positive, clockwise negative.

★ Need to know

**Use it when:** something is not rotating: see-saws, bridges, ladders, shelves.

**Watch out:** take torques about the point where an unknown force acts. Its torque there is zero, which removes it from the equation.

**Shows up in:** [](10_rotation.md).
:::

:::{admonition} 🔑 Topic: Newton's second law for rotation
:class: battle battle-topic
:icon: false
:label: card-n2rot

$$
\mathsf{\sum\vec{\tau} = \mathcal{I}\vec{\alpha}}
$$

where $\mathsf{\sum\vec{\tau}}$ is the net torque, $\mathsf{\mathcal{I}}$ is the moment of inertia and $\mathsf{\vec{\alpha}}$ is the angular acceleration.

★ Need to know

**Use it when:** a net torque makes something spin faster or slower.

**Watch out:** the moment of inertia $\mathsf{\mathcal{I}}$ depends on how the mass is spread around the axis, not just on the total mass.

**Shows up in:** [](10_rotation.md). It is the rotational version of Newton's second law, so the rest of that chapter builds on it.
:::

:::{admonition} 🔑 Topic: moment of inertia
:class: battle battle-topic
:icon: false
:label: card-inertia

$$
\mathsf{\mathcal{I} = mr^2 \;\; \textsf{(point mass)} \qquad \mathcal{I} = \sum mr^2 \;\; \textsf{(several point masses)}}
$$

where $\mathsf{\mathcal{I}}$ is the moment of inertia, $\mathsf{m}$ is a mass and $\mathsf{r}$ is its distance from the axis of rotation.

★ Need to know

**Use it when:** a question gives masses at distances from an axis, or asks how hard something is to spin.

**Watch out:** these are for point masses: add up $\mathsf{mr^2}$ for each one, with each $\mathsf{r}$ measured from the axis. Solid objects have their own formulas, for example $\mathsf{\mathcal{I} = \dfrac{2}{5}mr^2}$ for a solid sphere.

**Shows up in:** [](10_rotation.md).
:::

:::{admonition} 🔑 Topic: angular momentum
:class: battle battle-topic
:icon: false
:label: card-angmom

$$
\mathsf{\vec{L} = \mathcal{I}\vec{\omega} \qquad L = rp\,\textsf{sin}\,\theta_{rp} \;\; \textsf{(point mass)}}
$$

where $\mathsf{\vec{L}}$ is the angular momentum, $\mathsf{\mathcal{I}}$ is the moment of inertia, $\mathsf{\vec{\omega}}$ is the angular velocity, $\mathsf{r}$ is the distance from the axis, $\mathsf{p}$ is the momentum and $\mathsf{\theta_{rp}}$ is the angle between $\mathsf{\vec{r}}$ and $\mathsf{\vec{p}}$.

★ Need to know

**Use it when:** a spinning object changes shape or joins another: a skater pulling in their arms, a collapsing star, two discs locking together. With no external torque, $\mathsf{\vec{L}}$ is conserved.

**Watch out:** if $\mathsf{\mathcal{I}}$ gets smaller, $\mathsf{\omega}$ gets bigger. In $\mathsf{L = rp\,\textsf{sin}\,\theta_{rp}}$, $\mathsf{\theta_{rp}}$ is the angle between $\mathsf{\vec{r}}$ and $\mathsf{\vec{p}}$.

**Shows up in:** [](10_rotation.md).
:::

:::{admonition} 🔑 Topic: rotational kinetic energy
:class: battle battle-topic
:icon: false
:label: card-rotke

$$
\mathsf{KE_\theta = \dfrac{1}{2}\mathcal{I}\omega^2}
$$

where $\mathsf{KE_\theta}$ is the rotational kinetic energy, $\mathsf{\mathcal{I}}$ is the moment of inertia and $\mathsf{\omega}$ is the angular velocity.

★ Need to know

**Use it when:** something spins or rolls. A rolling object has both kinds: $\mathsf{KE_{tot} = \dfrac{1}{2}mv^2 + \dfrac{1}{2}\mathcal{I}\omega^2}$, with $\mathsf{v = r\omega}$.

**Watch out:** a rolling ball reaches the bottom of a slope more slowly than a block sliding without friction, because some of its energy goes into spinning.

**Shows up in:** [](10_rotation.md).
:::
