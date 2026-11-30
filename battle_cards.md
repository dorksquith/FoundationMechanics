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

Each card tells you whether it is ★ Need to know or ✅ provided in the exam, when to use it, what to watch out for, and where it shows up.

## 🔧 Toolbox

:::{admonition} 🔧 Toolbox: units and prefixes
:class: battle battle-toolbox
:icon: false
:label: card-units

$$
\mathsf{1\,\textsf{cm} = 10^{-2}\,\textsf{m} \qquad 1\,\textsf{cm}^3 = (10^{-2})^3\,\textsf{m}^3 = 10^{-6}\,\textsf{m}^3}
$$

✅ The prefixes are provided on the Table of Physical Constants.

**Use it when:** a quantity has a prefix (km, cm, µm) or a non-SI unit (hours, grams). Convert to SI base units (kg, m, s) before you calculate.

**Watch out:** a prefix on a squared or cubed unit is squared or cubed too: $\mathsf{1\,\textsf{cm}^3 = 10^{-6}\,\textsf{m}^3}$, not $\mathsf{10^{-2}\,\textsf{m}^3}$.

**Shows up in:** every week.
:::

:::{admonition} 🔧 Toolbox: scientific notation
:class: battle battle-toolbox
:icon: false
:label: card-scinot

$$
\mathsf{N = m \times 10^n \qquad 1 \leq m < 10}
$$

**Use it when:** a number is very large or very small, such as $\mathsf{G = 6.673 \times 10^{-11}\,N\,m^2\,kg^{-2}}$. In Python, this is written `6.673e-11`.

**Watch out:** when you multiply, multiply the numbers and add the powers: $\mathsf{(2 \times 10^3)(3 \times 10^4) = 6 \times 10^7}$.

**Shows up in:** every week.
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

**Shows up in:** Weeks 4, 5, 6 and 10.
:::

:::{admonition} 🔧 Toolbox: unit-vector notation
:class: battle battle-toolbox
:icon: false
:label: card-unitvec

$$
\mathsf{\vec{a} = a_x\hat{\imath} + a_y\hat{\jmath}}
$$

**Use it when:** a question asks for a vector "in unit-vector notation", or tells you which directions $\mathsf{\hat{\imath}}$ and $\mathsf{\hat{\jmath}}$ point (for example east and north).

**Watch out:** a vector answer needs its direction as well as its size: write $\mathsf{\vec{a} = -1.70\,m\,s^{-2}\,\hat{\jmath}}$, not just $\mathsf{1.70\,m\,s^{-2}}$.

**Shows up in:** Weeks 1, 2, 4 and 8.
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

**Shows up in:** Weeks 1, 2, 3, 5 and 7.
:::

:::{admonition} ⚡ Everywhere: weight
:class: battle battle-everywhere
:icon: false
:label: card-weight

$$
\mathsf{F_g = mg}
$$

★ Need to know

**Use it when:** an object has mass near Earth's surface. Weight appears on almost every free-body diagram.

**Watch out:** weight is a force, in newtons; mass is in kilograms. If a question gives you a weight (say 985 N), it has already been multiplied by $\mathsf{g}$.

**Shows up in:** Weeks 5, 7 and 10.
:::

:::{admonition} ⚡ Everywhere: suvat
:class: battle battle-everywhere
:icon: false
:label: card-suvat

$$
\mathsf{s = ut + \dfrac{1}{2}at^2 \qquad v = u + at \qquad v^2 - u^2 = 2as}
$$

✅ Provided on the front page of the exam.

**Use it when:** the acceleration is constant. Each equation leaves out one of $\mathsf{s, u, v, a, t}$: choose the one that leaves out the quantity you neither know nor need.

**Watch out:** decide which direction is positive before you start, and use that choice for every quantity.

**Shows up in:** Weeks 2, 3 and 4 (and in angular form in Weeks 6, 9 and 10).
:::

:::{admonition} ⚡ Everywhere: Newton's second law
:class: battle battle-everywhere
:icon: false
:label: card-n2

$$
\mathsf{\sum\vec{F} = m\vec{a}}
$$

★ Need to know

**Use it when:** you know the forces and want the acceleration, or you know the acceleration and want a force.

**Watch out:** add the forces as vectors, component by component, before you use them. If the velocity is constant, $\mathsf{\vec{a} = \vec{0}}$, so the forces must balance (Newton's first law).

**Shows up in:** Weeks 1, 4, 5, 6 and 8.
:::

:::{admonition} ⚡ Everywhere: SOH-CAH-TOA
:class: battle battle-everywhere
:icon: false
:label: card-sohcahtoa

$$
\mathsf{\textsf{sin}\,\theta = \dfrac{\textsf{opp}}{\textsf{hyp}} \qquad \textsf{cos}\,\theta = \dfrac{\textsf{adj}}{\textsf{hyp}} \qquad \textsf{tan}\,\theta = \dfrac{\textsf{opp}}{\textsf{adj}}}
$$

★ Need to know

**Use it when:** there is an angle and you need a side, for example a component of a velocity or a force.

**Watch out:** set your calculator to degrees or radians to match the angle you are given.

**Shows up in:** Weeks 1, 3, 5, 7 and 10.
:::

:::{admonition} ⚡ Everywhere: arc length, speed and acceleration on a circle
:class: battle battle-everywhere
:icon: false
:label: card-rtheta

$$
\mathsf{s = r\theta \qquad v = r\omega \qquad a_T = r\alpha}
$$

★ Need to know

**Use it when:** you need to switch between how far or how fast a point on a rotating object moves, and how far or how fast the object turns.

**Watch out:** $\mathsf{\theta}$, $\mathsf{\omega}$ and $\mathsf{\alpha}$ must be in radians (rad, rad s⁻¹, rad s⁻²), not degrees or revolutions.

**Shows up in:** Weeks 6, 9 and 10.
:::

:::{admonition} ⚡ Everywhere: resolving into components
:class: battle battle-everywhere
:icon: false
:label: card-components

$$
\mathsf{u_x = u\,\textsf{cos}\,\theta \qquad u_y = u\,\textsf{sin}\,\theta}
$$

★ Need to know (with $\mathsf{\theta}$ measured from the x-axis)

**Use it when:** a vector points at an angle: a launch velocity, a force on a slope, a pull on a rope.

**Watch out:** these forms only work when $\mathsf{\theta}$ is measured from the x-axis. If it is measured from the y-axis or from a slope, sin and cos swap places: draw the triangle and use SOH-CAH-TOA.

**Shows up in:** Weeks 3, 5, 7 and 10.
:::

:::{admonition} ⚡ Everywhere: normal force
:class: battle battle-everywhere
:icon: false
:label: card-normal

$$
\mathsf{F_N = mg \;\; \textsf{(level surface)} \qquad F_N = mg\,\textsf{cos}\,\theta \;\; \textsf{(slope at angle}\;\theta\textsf{)}}
$$

No separate formula to learn: it comes from SOH-CAH-TOA and Newton's laws applied perpendicular to the surface.

**Use it when:** something rests or slides on a surface, especially when friction is involved ($\mathsf{F = \mu F_N}$).

**Watch out:** $\mathsf{F_N = mg}$ only on a level surface with no other vertical forces. On a slope, in an accelerating lift, or with an extra push or downforce, it changes.

**Shows up in:** Week 5.
:::

:::{admonition} ⚡ Everywhere: friction
:class: battle battle-everywhere
:icon: false
:label: card-friction

$$
\mathsf{F_s \leq \mu_s F_N \qquad F_k = \mu_k F_N}
$$

★ Need to know

**Use it when:** something slides, or is on the point of sliding: slopes, braking, cars on bends.

**Watch out:** static friction is only as big as it needs to be, up to $\mathsf{\mu_s F_N}$. Use the maximum only when the object is just about to slip.

**Shows up in:** Weeks 5 and 7.
:::

:::{admonition} ⚡ Everywhere: centripetal acceleration and force
:class: battle battle-everywhere
:icon: false
:label: card-centripetal

$$
\mathsf{a_c = \dfrac{v^2}{r} = r\omega^2 \qquad F_c = \dfrac{mv^2}{r}}
$$

★ Need to know

**Use it when:** anything moves in a circle: bends, orbits, Ferris wheels, tumble dryers.

**Watch out:** centripetal force is not a new force. It is whichever real force (friction, tension, gravity, the normal force) points towards the centre.

**Shows up in:** Weeks 5, 6 and 9.
:::

:::{admonition} ⚡ Everywhere: Newton's first law
:class: battle battle-everywhere
:icon: false
:label: card-n1

$$
\mathsf{\sum\vec{F} = \vec{0} \;\Leftrightarrow\; \vec{v} = \textsf{constant}}
$$

★ Need to know

**Use it when:** a question says "at rest", "constant velocity" or "constant speed in a straight line": the forces balance.

**Watch out:** constant speed in a circle is not constant velocity, because the direction changes. There is a net force, so Newton's first law does not apply.

**Shows up in:** Weeks 4, 5 and 10.
:::

## 🔑 Topic cards

### Week 1: Numbers, Units & Directions

:::{admonition} 🔑 Week 1: vector magnitude
:class: battle battle-topic
:icon: false
:label: card-magnitude

$$
\mathsf{|\vec{a}| = \sqrt{a_x^2 + a_y^2}}
$$

★ Need to know

**Use it when:** you have the components of a vector and need its size.

**Watch out:** square the components before you add them. A magnitude is never negative.

**Shows up in:** Weeks 1, 3 and 4.
:::

:::{admonition} 🔑 Week 1: direction of a vector
:class: battle battle-topic
:icon: false
:label: card-direction

$$
\mathsf{\theta = \textsf{tan}^{-1}\!\left(\dfrac{a_y}{a_x}\right)}
$$

★ Need to know

**Use it when:** you have the components of a vector and need its angle from the positive x-axis.

**Watch out:** $\mathsf{\textsf{tan}^{-1}}$ only gives angles between $\mathsf{-90^\circ}$ and $\mathsf{+90^\circ}$. Sketch the vector first: if $\mathsf{a_x}$ is negative, add $\mathsf{180^\circ}$ to the calculator answer.

**Shows up in:** Weeks 1 and 3.
:::

:::{admonition} 🔑 Week 1: adding vectors
:class: battle battle-topic
:icon: false
:label: card-addvec

$$
\mathsf{\vec{a} + \vec{b} = (a_x + b_x)\hat{\imath} + (a_y + b_y)\hat{\jmath}}
$$

★ Need to know

**Use it when:** you combine forces, displacements or velocities.

**Watch out:** add the components separately. You can only add the magnitudes if the vectors point the same way.

**Shows up in:** Weeks 1 and 4.
:::

### Week 2: Kinematics

:::{admonition} 🔑 Week 2: average velocity
:class: battle battle-topic
:icon: false
:label: card-avgvel

$$
\mathsf{\langle\vec{v}\rangle = \dfrac{\Delta\vec{s}}{\Delta t}}
$$

★ Need to know

**Use it when:** you know a displacement and a time, or one of them and the average velocity.

**Watch out:** average velocity uses displacement; average speed uses distance. A round trip has zero average velocity, but not zero average speed.

**Shows up in:** Weeks 1, 2 and 4.
:::

### Week 3: Projectiles

:::{admonition} 🔑 Week 3: projectiles
:class: battle battle-topic
:icon: false
:label: card-projectiles

$$
\mathsf{a_x = 0 \qquad a_y = -9.81\,m\,s^{-2} \;\; \textsf{(taking}\;\hat{\jmath}\;\textsf{upward)}}
$$

★ Need to know

**Use it when:** something is thrown or launched and then moves under gravity alone. Treat x and y as two separate suvat problems.

**Watch out:** the only thing x and y share is the time $\mathsf{t}$. Find $\mathsf{t}$ from one direction, then use it in the other.

**Shows up in:** Week 3.
:::

### Week 4: Relative Motion & Newton's Laws

:::{admonition} 🔑 Week 4: relative velocity
:class: battle battle-topic
:icon: false
:label: card-relvel

$$
\mathsf{\vec{v}_{AB} = \vec{v}_{AC} + \vec{v}_{CB} \qquad \vec{v}_{AB} = -\vec{v}_{BA}}
$$

★ Need to know

**Use it when:** something moves inside something else that is moving: boats in currents, planes in wind, popcorn on a train.

**Watch out:** check that the inner subscripts match: $\mathsf{\vec{v}_{A\textsf{\textbf{C}}} + \vec{v}_{\textsf{\textbf{C}}B}}$.

**Shows up in:** Week 4.
:::

:::{admonition} 🔑 Week 4: Newton's third law
:class: battle battle-topic
:icon: false
:label: card-n3

If A exerts a force $\mathsf{\vec{F}}$ on B, then B exerts a force $\mathsf{-\vec{F}}$ on A.

★ Need to know

**Use it when:** two objects push or pull on each other: a person pulling on a rope, two skaters pushing apart, a rocket and its exhaust.

**Watch out:** the two forces act on different objects, so they never cancel each other out on a single free-body diagram.

**Shows up in:** Week 4.
:::

### Week 5: Forces

:::{admonition} 🔑 Week 5: universal gravitation
:class: battle battle-topic
:icon: false
:label: card-gravitation

$$
\mathsf{F_G = \dfrac{G\,m_1 m_2}{r_{12}^2}}
$$

★ Need to know. ✅ $\mathsf{G}$ is provided on the Table of Physical Constants.

**Use it when:** gravity acts between planets, moons, stars or satellites, or you need $\mathsf{g}$ on another planet: $\mathsf{g = \dfrac{Gm}{r^2}}$.

**Watch out:** $\mathsf{r_{12}}$ is measured between the centres. For an orbit, add the planet's radius to the height above its surface.

**Shows up in:** Weeks 1 and 5.
:::

:::{admonition} 🔑 Week 5: tension
:class: battle battle-topic
:icon: false
:label: card-tension

$$
\mathsf{T - mg = ma \;\; \textsf{(mass hanging from a rope, taking upward as positive)}}
$$

No separate formula to learn: tension comes from Newton's second law along the rope.

**Use it when:** ropes, strings, cables or pulleys appear.

**Watch out:** the tension in a light rope is the same all the way along it, and a rope can only pull, never push.

**Shows up in:** Week 5.
:::

### Week 6: Uniform Circular Motion

:::{admonition} 🔑 Week 6: period
:class: battle battle-topic
:icon: false
:label: card-period

$$
\mathsf{T = \dfrac{2\pi}{\omega} \qquad v = \dfrac{2\pi r}{T}}
$$

★ Need to know

**Use it when:** a question says "one revolution every …" or asks how long one turn takes.

**Watch out:** one revolution is $\mathsf{2\pi}$ rad. Convert revolutions per minute or per second to rad s⁻¹ before you use $\mathsf{\omega}$.

**Shows up in:** Week 6.
:::

:::{admonition} 🔑 Week 6: angular velocity
:class: battle battle-topic
:icon: false
:label: card-omega

$$
\mathsf{\omega = \dfrac{\Delta\theta}{\Delta t}}
$$

★ Need to know

**Use it when:** you know the angle turned in a given time, or want it.

**Watch out:** the angle must be in radians, so $\mathsf{\omega}$ comes out in rad s⁻¹.

**Shows up in:** Weeks 6 and 9.
:::

### Week 7: Energy

:::{admonition} 🔑 Week 7: work
:class: battle battle-topic
:icon: false
:label: card-work

$$
\mathsf{W = F\,\textsf{cos}\,\theta\;\Delta s}
$$

★ Need to know

**Use it when:** a force acts while something moves.

**Watch out:** $\mathsf{\theta}$ is the angle between the force and the displacement. A force at right angles to the motion, like the normal force on a level floor, does no work.

**Shows up in:** Week 7.
:::

:::{admonition} 🔑 Week 7: work–energy theorem
:class: battle battle-topic
:icon: false
:label: card-workenergy

$$
\mathsf{W = \Delta KE = \dfrac{1}{2}m(v^2 - u^2)}
$$

★ Need to know

**Use it when:** you know the forces and a distance and want a change in speed, or the reverse.

**Watch out:** $\mathsf{W}$ is the net work done by all the forces together.

**Shows up in:** Week 7.
:::

:::{admonition} 🔑 Week 7: kinetic energy
:class: battle battle-topic
:icon: false
:label: card-ke

$$
\mathsf{KE = \dfrac{1}{2}mv^2}
$$

★ Need to know

**Use it when:** something is moving: energy questions, braking distances, collisions.

**Watch out:** the speed is squared, so doubling the speed makes the kinetic energy four times bigger.

**Shows up in:** Weeks 7 and 10.
:::

:::{admonition} 🔑 Week 7: gravitational potential energy
:class: battle battle-topic
:icon: false
:label: card-pe

$$
\mathsf{PE = mgh}
$$

★ Need to know

**Use it when:** something changes height near Earth's surface.

**Watch out:** only changes in height matter, so you can choose $\mathsf{h = 0}$ wherever is most convenient.

**Shows up in:** Week 7.
:::

:::{admonition} 🔑 Week 7: conservation of energy
:class: battle battle-topic
:icon: false
:label: card-econ

$$
\mathsf{\dfrac{1}{2}mv_i^2 + mgh_i = \dfrac{1}{2}mv_f^2 + mgh_f}
$$

★ Need to know

**Use it when:** something falls, swings, rolls or slides with no friction: compare the start and the end without worrying about the path in between.

**Watch out:** if friction or air resistance acts, mechanical energy is not conserved: some of it becomes heat.

**Shows up in:** Week 7.
:::

:::{admonition} 🔑 Week 7: power
:class: battle battle-topic
:icon: false
:label: card-power

$$
\mathsf{P = \dfrac{W}{t} = Fv}
$$

★ Need to know

**Use it when:** a question mentions light bulbs, engines or motors: power is energy per second.

**Watch out:** $\mathsf{1\,W = 1\,J\,s^{-1}}$, so convert minutes or hours to seconds.

**Shows up in:** Week 7.
:::

### Week 8: Momentum

:::{admonition} 🔑 Week 8: momentum
:class: battle battle-topic
:icon: false
:label: card-momentum

$$
\mathsf{\vec{p} = m\vec{v}}
$$

★ Need to know

**Use it when:** objects collide, explode apart, or need to be brought to a stop.

**Watch out:** momentum is a vector: two equal momenta in opposite directions add up to zero.

**Shows up in:** Weeks 8 and 10.
:::

:::{admonition} 🔑 Week 8: impulse
:class: battle battle-topic
:icon: false
:label: card-impulse

$$
\mathsf{\vec{J} = \langle\vec{F}\rangle\,\Delta t = \Delta\vec{p}}
$$

★ Need to know

**Use it when:** a force acts for a short time (a collision, a kick, a landing) and you want the change in momentum or the average force.

**Watch out:** $\mathsf{\Delta\vec{p} = m(\vec{v}_f - \vec{v}_i)}$ is a vector subtraction, so a ball that bounces back has a bigger change in momentum than one that just stops.

**Shows up in:** Week 8.
:::

:::{admonition} 🔑 Week 8: conservation of momentum
:class: battle battle-topic
:icon: false
:label: card-pcon

$$
\mathsf{\sum\vec{p}_i = \sum\vec{p}_f}
$$

★ Need to know

**Use it when:** objects collide or explode apart and no external force acts.

**Watch out:** in two dimensions, conserve the x and y components separately.

**Shows up in:** Week 8.
:::

### Week 9: Angular Variables

:::{admonition} 🔑 Week 9: angular acceleration
:class: battle battle-topic
:icon: false
:label: card-alpha

$$
\mathsf{\alpha = \dfrac{\Delta\omega}{\Delta t}}
$$

★ Need to know

**Use it when:** something spins faster or slower.

**Watch out:** if the rotation is slowing down, $\mathsf{\alpha}$ points the opposite way to $\mathsf{\omega}$.

**Shows up in:** Weeks 6, 9 and 10.
:::

:::{admonition} 🔑 Week 9: angular suvat
:class: battle battle-topic
:icon: false
:label: card-angsuvat

$$
\mathsf{\theta = \omega_0 t + \dfrac{1}{2}\alpha t^2 \qquad \omega = \omega_0 + \alpha t \qquad \omega^2 - \omega_0^2 = 2\alpha\theta}
$$

✅ The linear versions are on the front page of the exam: replace $\mathsf{s \to \theta}$, $\mathsf{u \to \omega_0}$, $\mathsf{v \to \omega}$, $\mathsf{a \to \alpha}$.

**Use it when:** something rotates with constant angular acceleration.

**Watch out:** work in radians: one revolution is $\mathsf{2\pi}$ rad.

**Shows up in:** Weeks 6, 9 and 10.
:::

### Week 10: Rotational Dynamics

:::{admonition} 🔑 Week 10: torque
:class: battle battle-topic
:icon: false
:label: card-torque

$$
\mathsf{\tau = rF\,\textsf{sin}\,\theta_{rF}}
$$

★ Need to know

**Use it when:** a force tends to turn something about a pivot: a see-saw, a door, a leaning ladder or book.

**Watch out:** $\mathsf{\theta_{rF}}$ is the angle between the lever arm $\mathsf{r}$ and the force $\mathsf{F}$, not the angle to the horizontal.

**Shows up in:** Week 10.
:::

:::{admonition} 🔑 Week 10: rotational equilibrium
:class: battle battle-topic
:icon: false
:label: card-roteq

$$
\mathsf{\sum\tau = 0}
$$

★ Need to know

**Use it when:** something is not rotating: see-saws, bridges, ladders, shelves.

**Watch out:** take torques about the point where an unknown force acts. Its torque there is zero, which removes it from the equation.

**Shows up in:** Week 10.
:::

:::{admonition} 🔑 Week 10: Newton's second law for rotation
:class: battle battle-topic
:icon: false
:label: card-n2rot

$$
\mathsf{\sum\vec{\tau} = \mathcal{I}\vec{\alpha}}
$$

★ Need to know

**Use it when:** a net torque makes something spin faster or slower.

**Watch out:** the moment of inertia $\mathsf{\mathcal{I}}$ depends on how the mass is spread around the axis, not just on the total mass.

**Shows up in:** Week 10. It is the rotational version of Newton's second law, so the rest of the week builds on it.
:::

:::{admonition} 🔑 Week 10: moment of inertia
:class: battle battle-topic
:icon: false
:label: card-inertia

$$
\mathsf{\mathcal{I} = mr^2 \;\; \textsf{(point mass)}}
$$

★ Need to know

**Use it when:** a question gives masses at distances from an axis, or asks how hard something is to spin.

**Watch out:** this is for a single point mass. Solid objects have their own formulas, for example $\mathsf{\mathcal{I} = \dfrac{2}{5}mr^2}$ for a solid sphere.

**Shows up in:** Week 10.
:::

:::{admonition} 🔑 Week 10: angular momentum
:class: battle battle-topic
:icon: false
:label: card-angmom

$$
\mathsf{\vec{L} = \mathcal{I}\vec{\omega}}
$$

★ Need to know

**Use it when:** a spinning object changes shape or joins another: a skater pulling in their arms, a collapsing star, two discs locking together. With no external torque, $\mathsf{\vec{L}}$ is conserved.

**Watch out:** if $\mathsf{\mathcal{I}}$ gets smaller, $\mathsf{\omega}$ gets bigger.

**Shows up in:** Week 10.
:::

:::{admonition} 🔑 Week 10: rotational kinetic energy
:class: battle battle-topic
:icon: false
:label: card-rotke

$$
\mathsf{KE_\theta = \dfrac{1}{2}\mathcal{I}\omega^2}
$$

★ Need to know

**Use it when:** something spins or rolls. A rolling object has both kinds: $\mathsf{KE_{tot} = \dfrac{1}{2}mv^2 + \dfrac{1}{2}\mathcal{I}\omega^2}$, with $\mathsf{v = r\omega}$.

**Watch out:** a rolling ball reaches the bottom of a slope more slowly than a sliding block, because some of its energy goes into spinning.

**Shows up in:** Week 10.
:::
