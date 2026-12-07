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

# Numbers, Units & Directions

Foundation Mechanics (F3207)

## Revision Notes

This chapter's 🔑 topic cards. The full set is on the [Battle Cards](battle_cards.md) page.

:::{embed} #card-magnitude
:::

:::{embed} #card-direction
:::

:::{embed} #card-addvec
:::

:::{card} Scientific notation

We write very large or very small numbers as:

$$
\mathsf{N = m \times 10^n}
$$

where $\mathsf{1 \leq m < 10}$ and $\mathsf{n}$ is a whole number. For example, $\mathsf{17{,}339{,}651.44 \approx 1.73 \times 10^7}$ (3 significant figures).

To multiply, multiply the numbers and add the powers: $\mathsf{(2 \times 10^3)(3 \times 10^4) = 6 \times 10^7}$.

:::

:::{card} Significant figures

The number of **significant figures (SF)** tells us how precisely a quantity is known: $\mathsf{1.0}$ has 2 SF, and $\mathsf{0.000041960 = 4.1960 \times 10^{-5}}$ has 5 SF.

**Rule:** use the smallest number of SF given in the question. A mass of $\mathsf{2.50\,kg}$ (3 SF) pushed by a force of $\mathsf{10\,N}$ (2 SF) has acceleration $\mathsf{a = 10/2.50 = 4.0\,m\,s^{-2}}$, not $\mathsf{4.00}$. With no other clues, 3 SF is usually a safe bet.

Keep extra digits in the middle of a calculation and round only at the end.

:::

:::{tip} ✅ Provided on the [Table of Physical Constants](constants.md)
:icon: false

| Prefix | Symbol | Factor |
|--------|--------|--------|
| tera | T | $\mathsf{10^{12}}$ |
| giga | G | $\mathsf{10^{9}}$ |
| mega | M | $\mathsf{10^{6}}$ |
| kilo | k | $\mathsf{10^{3}}$ |
| centi | c | $\mathsf{10^{-2}}$ |
| milli | m | $\mathsf{10^{-3}}$ |
| micro | μ | $\mathsf{10^{-6}}$ |
| nano | n | $\mathsf{10^{-9}}$ |
| pico | p | $\mathsf{10^{-12}}$ |
| femto | f | $\mathsf{10^{-15}}$ |

:::

:::{card} SI units and dimensions

Everything in Foundation Mechanics is built from three **dimensions**: mass $\mathsf{[M]}$ in kilograms (kg), length $\mathsf{[L]}$ in metres (m) and time $\mathsf{[T]}$ in seconds (s).

**Derived units** come from the defining equation of a quantity. For example, $\mathsf{F = ma}$ gives $\mathsf{1\,N = 1\,kg\,m\,s^{-2}}$.

**Always convert to SI units before you calculate**, unless the question asks for something else, such as km/h.

**Watch out:** a prefix on a squared or cubed unit is squared or cubed too: $\mathsf{1\,\textsf{cm}^3 = (10^{-2}\,\textsf{m})^3 = 10^{-6}\,\textsf{m}^3}$.

:::

::::{card} Lengths, areas and volumes

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\textsf{circumference} = 2\pi r \qquad \textsf{area of a circle} = \pi r^2 \qquad \textsf{volume} = \textsf{area} \times \textsf{length}}
$$

:::

An area has dimensions $\mathsf{[L]^2}$ (m²) and a volume $\mathsf{[L]^3}$ (m³). Checking the dimensions tells you which formula you need: $\mathsf{\pi r^2}$ is an area, $\mathsf{2\pi r}$ is a length.

**Watch out:** check whether you are given the radius or the diameter: $\mathsf{r = d/2}$.

::::

::::{card} Right triangles and SOH-CAH-TOA

```{figure} figures/hand/web/1_triangle.png
:alt: A right triangle. The horizontal side is labelled x, the vertical side y and the sloping side (the hypotenuse) r. The right angle is at the bottom right. The angle theta is at the bottom left, between x and r; the angle phi is at the top, between r and y.
:width: 412px

A right triangle: $\mathsf{\theta}$ sits between the adjacent side $\mathsf{x}$ and the hypotenuse $\mathsf{r}$; $\mathsf{y}$ is opposite it.
```

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{r^2 = x^2 + y^2}
$$

$$
\mathsf{\textsf{sin}\,\theta = \dfrac{\textsf{opp}}{\textsf{hyp}} = \dfrac{y}{r} \qquad \textsf{cos}\,\theta = \dfrac{\textsf{adj}}{\textsf{hyp}} = \dfrac{x}{r} \qquad \textsf{tan}\,\theta = \dfrac{\textsf{opp}}{\textsf{adj}} = \dfrac{y}{x}}
$$

:::

The inverse functions $\mathsf{\textsf{sin}^{-1}}$, $\mathsf{\textsf{cos}^{-1}}$ and $\mathsf{\textsf{tan}^{-1}}$ give you the angle back from a ratio of sides.

Angles can be in degrees or radians: $\mathsf{2\pi\,\textsf{rad} = 360^\circ}$. The radian is the ratio $\mathsf{\theta = s/r}$ of two lengths, so it has no dimensions. Set your calculator to match the angle you are given.

::::

:::{card} Vectors

**Scalars**, such as speed or energy, have a size only. **Vectors**, such as velocity or force, have a size (magnitude) and a direction.

A 2D vector can be written in two equivalent ways:

| Component form | Unit-vector form |
|---|---|
| $\mathsf{\vec{a} = [4, 3]}$ | $\mathsf{\vec{a} = 4\hat{\imath} + 3\hat{\jmath}}$ |

$\mathsf{\hat{\imath}}$ and $\mathsf{\hat{\jmath}}$ are unit vectors (length 1) along $\mathsf{x}$ and $\mathsf{y}$.

:::

::::{card} Magnitude and direction

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{|\vec{a}| = a = \sqrt{a_x^2 + a_y^2} \qquad \theta = \textsf{tan}^{-1}\!\left(\dfrac{a_y}{a_x}\right)}
$$

:::

$\mathsf{\theta}$ is measured anticlockwise from the positive x-axis. A negative angle means clockwise: $\mathsf{\vec{a} = [1, -1]}$ points at $\mathsf{-45^\circ}$, below the x-axis.

**Watch out:** $\mathsf{\textsf{tan}^{-1}}$ only gives angles between $\mathsf{-90^\circ}$ and $\mathsf{+90^\circ}$. For $\mathsf{\vec{b} = [-1, 1]}$ your calculator also says $\mathsf{-45^\circ}$, but $\mathsf{\vec{b}}$ points up and to the left, at $\mathsf{135^\circ}$. Sketch the vector first: if $\mathsf{a_x}$ is negative, add $\mathsf{180^\circ}$.


```{figure} figures/hand/web/1_vector.png
:alt: Four sketches of a vector a, one in each quadrant of the x-y axes, arranged in a 2 by 2 grid in the same positions as the quadrants (second top left, first top right, third bottom left, fourth bottom right). In each, the angle theta is measured anticlockwise from the positive x-axis, and a right triangle beside it shows the components a_x and a_y and an angle in the triangle. First quadrant: tan theta = a_y / a_x. Second quadrant: tan phi = a_y / (minus a_x). Third quadrant: tan phi = (minus a_y) / (minus a_x). Fourth quadrant: tan phi = (minus a_y) / a_x.
:width: 620px

A vector in each quadrant, each sketch placed where its quadrant is. The angle $\mathsf{\theta}$ is always measured anticlockwise from the positive x-axis; the angle $\mathsf{\phi}$ inside each triangle is what $\mathsf{\textsf{tan}^{-1}}$ of the side lengths gives you.
```
::::

::::{card} Adding and subtracting vectors

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\vec{a} \pm \vec{b} = (a_x \pm b_x)\hat{\imath} + (a_y \pm b_y)\hat{\jmath}}
$$

:::

Add or subtract component by component. You can only add the magnitudes if the vectors point the same way.

::::

:::{card} Worked example: two forces

Two forces act on an object: $\mathsf{\vec{a} = 3\,N\,\hat{\imath} + 4\,N\,\hat{\jmath}}$ and $\mathsf{\vec{b} = 6\,N\,\hat{\imath} - 5\,N\,\hat{\jmath}}$.

**Sum:**

$$
\mathsf{\vec{c} = \vec{a} + \vec{b} = (3 + 6)\,N\,\hat{\imath} + (4 - 5)\,N\,\hat{\jmath} = 9\,N\,\hat{\imath} - 1\,N\,\hat{\jmath}}
$$

**Magnitude:**

$$
\mathsf{c = \sqrt{9^2 + (-1)^2}\,N = \sqrt{82}\,N \approx 9.1\,N}
$$

**Direction:** $\mathsf{c_x}$ is positive, so the calculator answer needs no correction:

$$
\mathsf{\theta = \textsf{tan}^{-1}\!\left(\dfrac{-1}{9}\right) \approx -6.3^\circ}
$$

$\mathsf{\vec{c}}$ points just below the positive x-axis.

:::

## Practice: Units and Vectors Problems

Pick your cactus (see [How to revise](intro.md)). The worked example below shows a full solution.

::::{card} Worked example: surface gravity of Earth

:::{tip} ✅ Provided on the [Table of Physical Constants](constants.md)
:icon: false

$\mathsf{G = 6.673 \times 10^{-11}\,N\,m^2\,kg^{-2}}$, $\quad\mathsf{m_E = 5.9742 \times 10^{24}\,kg}$, $\quad\mathsf{r_E = 6.3781 \times 10^6\,m}$

:::

The surface gravity is $\mathsf{g = \dfrac{G\,m_E}{r_E^2}}$ (you will meet this formula properly in [](05_forces.md)). Handle the powers of ten and the numbers separately:

$$
\begin{aligned} \mathsf{\dfrac{10^{-11} \times 10^{24}}{(10^6)^2}} &\mathsf{{}= \dfrac{10^{13}}{10^{12}} = 10^{1}} \\[2ex] \mathsf{\dfrac{6.673 \times 5.9742}{6.3781^2}} &\mathsf{{}= \dfrac{39.87}{40.68} = 0.980} \\[2ex] \mathsf{g} &\mathsf{{}= 0.980 \times 10^{1}\,m\,s^{-2} = 9.80\,m\,s^{-2}} \end{aligned}
$$

We use $\mathsf{g = 9.81\,m\,s^{-2}}$ in this module. The small difference arises because the Earth is not a perfect sphere and it rotates.

::::

Each answer lists the battle cards it uses. Working shows values rounded to 3 or 4 significant figures, but the calculation keeps every digit until the final answer.

:::::{admonition} 🌵 Warm-up
:class: dropdown cactus
:icon: false

Each problem uses one or two battle cards, like the first part of an exam question.

::::{admonition} Try it yourself: prefix conversions
:class: try-it
:icon: false

Convert each length to metres, in scientific notation.

a) A bacterium is $\mathsf{2.5\,\mu m}$ long.

b) A virus is $\mathsf{120\,nm}$ across.

c) A gamma-ray photon has a wavelength of $\mathsf{0.80\,pm}$.

:::{admonition} Answer
:class: dropdown

Cards used: [🔧 units and prefixes](#card-units), [🔧 scientific notation](#card-scinot).

a) $\mathsf{2.5\,\mu m = 2.5 \times 10^{-6}\,m}$

b) $\mathsf{120\,nm = 120 \times 10^{-9}\,m = 1.20 \times 10^{-7}\,m}$

c) $\mathsf{0.80\,pm = 0.80 \times 10^{-12}\,m = 8.0 \times 10^{-13}\,m}$

:::

::::

::::{admonition} Try it yourself: significant figures
:class: try-it
:icon: false

A runner covers $\mathsf{400\,m}$ in $\mathsf{52.3\,s}$. What is their average speed, given to a sensible number of significant figures?

:::{admonition} Answer
:class: dropdown

Cards used: [🔧 significant figures](#card-sigfigs).

$$
\mathsf{v = \dfrac{400\,m}{52.3\,s} = 7.648\ldots\,m\,s^{-1} = 7.65\,m\,s^{-1}}
$$

The time is given to 3 significant figures, so the answer is too.

:::

::::

:::::

:::::{admonition} 🌵🌵 Exam style
:class: dropdown cactus
:icon: false

Each problem has several steps and needs more than one battle card, like a whole exam question.

::::{admonition} Try it yourself: copper wire
:class: try-it
:icon: false

A piece of copper with a volume of $\mathsf{2.00\,\textsf{cm}^3}$ is drawn into a wire of diameter $\mathsf{0.500\,\textsf{mm}}$.

a) Convert the volume and the diameter to SI units.

b) How long is the wire?

c) The wire is wound onto a spool of diameter $\mathsf{2.00\,\textsf{cm}}$. About how many turns does it make?

:::{admonition} Answer
:class: dropdown

Cards used: [🔧 units and prefixes](#card-units), [🔧 lengths, areas and volumes](#card-geometry), [🔧 scientific notation](#card-scinot).

a) $\mathsf{V = 2.00 \times 10^{-6}\,\textsf{m}^3}$ and $\mathsf{d = 5.00 \times 10^{-4}\,\textsf{m}}$, so the radius is $\mathsf{r = 2.50 \times 10^{-4}\,\textsf{m}}$.

b) The cross-section is a circle, and volume = area × length:

$$
\begin{aligned} \mathsf{A} &\mathsf{{}= \pi r^2 = \pi\,(2.50 \times 10^{-4}\,\textsf{m})^2 = 1.96 \times 10^{-7}\,\textsf{m}^2} \\[2ex] \mathsf{L} &\mathsf{{}= \dfrac{V}{A} = \dfrac{2.00 \times 10^{-6}\,\textsf{m}^3}{1.96 \times 10^{-7}\,\textsf{m}^2} = 10.2\,\textsf{m}} \end{aligned}
$$

c) One turn uses one circumference of the spool (radius $\mathsf{0.0100\,m}$):

$$
\begin{aligned} \mathsf{2\pi r} &\mathsf{{}= 2\pi\,(0.0100\,\textsf{m}) = 0.0628\,\textsf{m}} \\[2ex] \mathsf{\textsf{turns}} &\mathsf{{}= \dfrac{10.2\,\textsf{m}}{0.0628\,\textsf{m}} = 162} \end{aligned}
$$

:::

::::

::::{admonition} Try it yourself: pulling a sledge
:class: try-it
:icon: false

Two people pull a sledge with forces $\mathsf{\vec{F}_1 = 5.0\,N\,\hat{\imath} + 2.0\,N\,\hat{\jmath}}$ and $\mathsf{\vec{F}_2 = -8.0\,N\,\hat{\imath} + 2.0\,N\,\hat{\jmath}}$.

a) Find the total force in unit-vector notation.

b) Find its magnitude.

c) Find its direction, measured anticlockwise from the positive x-axis.

:::{admonition} Answer
:class: dropdown

Cards used: [🔑 adding vectors](#card-addvec), [🔑 vector magnitude](#card-magnitude), [🔑 direction of a vector](#card-direction).

a) $\mathsf{\vec{F} = (5.0 - 8.0)\,N\,\hat{\imath} + (2.0 + 2.0)\,N\,\hat{\jmath} = -3.0\,N\,\hat{\imath} + 4.0\,N\,\hat{\jmath}}$

b) $\mathsf{F = \sqrt{(-3.0\,N)^2 + (4.0\,N)^2} = 5.0\,N}$

c) The calculator gives $\mathsf{\textsf{tan}^{-1}(4.0 / -3.0) = -53^\circ}$. But $\mathsf{F_x}$ is negative, so the force points up and to the left: $\mathsf{\theta = -53^\circ + 180^\circ = 127^\circ}$.

:::

::::

:::::

:::::{admonition} 🌵🌵🌵 Going further
:class: dropdown cactus
:icon: false

Not examined: something extra for the curious.

::::{admonition} Going further: guessing a formula from units
:class: try-it
:icon: false

The time $\mathsf{T}$ for a pendulum to swing back and forth might depend on its length $\mathsf{L}$, the mass $\mathsf{m}$ of the bob and $\mathsf{g}$. Suppose $\mathsf{T = k\,L^a\,m^b\,g^c}$, where $\mathsf{k}$ is a number with no units.

a) Use dimensions to find $\mathsf{a}$, $\mathsf{b}$ and $\mathsf{c}$.

b) The full answer is $\mathsf{k = 2\pi}$. How long does one swing of a $\mathsf{1.00\,m}$ pendulum take?

:::{admonition} Answer
:class: dropdown

Cards used: [🔧 units and prefixes](#card-units).

a) Match the dimensions on each side: $\mathsf{[T] = [L]^a\,[M]^b\,([L][T]^{-2})^c}$.

- Mass: nothing on the left has $\mathsf{[M]}$, so $\mathsf{b = 0}$. The mass does not matter.
- Time: $\mathsf{1 = -2c}$, so $\mathsf{c = -\tfrac{1}{2}}$.
- Length: $\mathsf{0 = a + c}$, so $\mathsf{a = \tfrac{1}{2}}$.

So $\mathsf{T = k\sqrt{L/g}}$.

b)
$$
\mathsf{T = 2\pi\sqrt{\dfrac{1.00\,m}{9.81\,m\,s^{-2}}} = 2.01\,s}
$$

:::

::::

:::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

[Open this chapter's Python examples in Google Colab](https://colab.research.google.com/github/dorksquith/FoundationMechanics/blob/main/notebooks/01_numbersunitsdirections.ipynb) (runs in your browser, nothing to install). See [](optional-python.md) for how it works.

**Worked example: surface gravity of Earth**

Python first used in this example:

| Python syntax | Explanation |
| --- | --- |
| `#` | a comment (a "note to self"): not part of the code |
| `G = 6.673e-11` | set the variable `G` to $\mathsf{6.673 \times 10^{-11}}$ (`e-11` means $\mathsf{\times 10^{-11}}$) |
| `*`, `/` | multiplication and division |
| `**` | power, e.g. `r_E**2` means $\mathsf{r_E^2}$ |
| `print(f"g = {g:.2f}")` | print the value of `g` to 2 decimal places (`:.2e` gives scientific notation instead) |

```{code-cell} python
# Values from the Table of Physical Constants
G   = 6.673e-11  # N m² kg⁻²
m_E = 5.9742e24  # kg
r_E = 6.3781e6   # m

g = G * m_E / r_E**2
print(f"g = {g:.2f} m/s²")
```

**Try it yourself: copper wire**

$\mathsf{2.00\,\textsf{cm}^3}$ of copper is drawn into a wire of diameter $\mathsf{0.500\,\textsf{mm}}$ and wound onto a spool of diameter $\mathsf{2.00\,\textsf{cm}}$. Find the length of the wire and the number of turns.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
pi = 3.14159          # π to 6 significant figures

V = 2.00 * 1e-6       # volume: 1 cm³ = 1e-6 m³
r = 0.500e-3 / 2      # wire radius (m): half the diameter

A = pi * r**2         # cross-sectional area (m²)
L = V / A             # length (m)
print(f"Area: {A:.2e} m²")
print(f"Length: {L:.1f} m")

R_spool = 2.00e-2 / 2           # spool radius (m)
turns = L / (2 * pi * R_spool)  # one turn = one circumference
print(f"Turns: {turns:.0f}")
```

:::

::::
