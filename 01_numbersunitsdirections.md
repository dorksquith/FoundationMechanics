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

Week 1 — Foundation Mechanics (F3207)

## Revision Notes

:::{card} Scientific notation

We use **scientific notation** to write very large or very small numbers clearly:

$$
\mathsf{N = m \times 10^n}
$$

where $\mathsf{1 \leq m < 10}$ and $\mathsf{n}$ is an integer.

**Example from lecture:**

$$
\mathsf{17{,}339{,}651.44070 \;\approx\; 1.73 \times 10^7 \quad \textsf{(3 significant figures)}}
$$

The full number has **13 significant figures** — we almost never need all of them.
:::

:::{card} Significant figures

The number of **significant figures (SF)** tells us how precisely a quantity is known.

| Written as | Means | SF count |
|-----------|-------|----------|
| $\mathsf{1.0}$ | from 0.95 up to (but not including) 1.05 | 2 SF |
| $\mathsf{1}$ | from 0.5 up to (but not including) 1.5 | 1 SF |
| $\mathsf{0.000041960}$ | $\mathsf{4.1960 \times 10^{-5}}$ | 5 SF |

**Rule:** the question will often tell you what precision to use: use the smallest number of significant figures given in the question. Your answer can only be as precise as your **least** precise input.

**Example from lecture:** a mass of $\mathsf{2.50\,\textsf{kg}}$ (3 SF) is subjected to a force of $\mathsf{10\,\textsf{N}}$ (2 SF). The smallest number of SF given is 2, so:

$$
\mathsf{a = \dfrac{F}{m} = \dfrac{10}{2.50} = 4.0\,\textsf{m s}^{-2} \quad \textsf{(not 4.00)}}
$$

**If the question gives no hint**, think about the context. For example, to calculate the difference in energy between the $\mathsf{n = 1}$ and $\mathsf{n = 3}$ levels in atomic hydrogen, you would use the full precision of the values on the Table of Physical Constants (the handout given in every exam). If you are not doing quantum mechanics and have no other clues, **3 significant figures** is usually a safe bet.

:::

:::{tip} ✅ Provided on the Table of Physical Constants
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

:::{card} Dimensions and base SI units

The **dimensions** we are interested in are mass $\mathsf{[M]}$, length $\mathsf{[L]}$ and time $\mathsf{[T]}$. The units we use are the SI (Système International) units:

| Dimension | Unit | Symbol |
|---------|------|--------|
| Mass $\mathsf{[M]}$ | kilogram | kg |
| Length $\mathsf{[L]}$ | metre | m |
| Time $\mathsf{[T]}$ | second | s |

We can build everything we need in Foundation Mechanics from these three dimensions:

| Quantity | Dimensions | SI unit |
|---|---|---|
| Area | $\mathsf{[L] \times [L] = [L]^2}$ | $\mathsf{\textsf{m}^2}$ |
| Speed | $\mathsf{\dfrac{[L]}{[T]} = [L][T]^{-1}}$ | $\mathsf{\textsf{m s}^{-1}}$ |
| Force | $\mathsf{\dfrac{[M] \times [L]}{[T]^2} = [M][L][T]^{-2}}$ | $\mathsf{\textsf{kg m s}^{-2}}$ |

**Watch out:** we use $\mathsf{[M]}$ for the **dimension** mass, but $\mathsf{m}$ for the **unit** metres. They are easy to mix up.

:::

:::{card} Derived units

We build derived units from the base units using the defining equation of a quantity.

**Force (Newton):**

$$
\mathsf{F = ma \;\Rightarrow\; [F] = \textsf{kg} \cdot \textsf{m s}^{-2} = \textsf{N}}
$$

**Energy (Joule):**

$$
\mathsf{E = mc^2 \;\Rightarrow\; [E] = \textsf{kg} \cdot (\textsf{m s}^{-1})^2 = \textsf{kg m}^2\,\textsf{s}^{-2} = \textsf{J}}
$$

**Always use SI units (base or derived) unless the question tells you otherwise**, for example "give your answer in km/h".

:::

:::{card} Worked example: dog speed

A dog runs for 3 hours down a 22 km road. What is its average speed in SI units?

$$
\mathsf{t = 3 \times 60 \times 60 = 10{,}800\,\textsf{s} = 1.08 \times 10^4\,\textsf{s}}
$$

$$
\mathsf{d = 22\,\textsf{km} = 22{,}000\,\textsf{m} = 2.2 \times 10^4\,\textsf{m}}
$$

$$
\mathsf{v = \dfrac{d}{t} = \dfrac{2.2 \times 10^4}{1.08 \times 10^4} = 2.037\ldots \approx 2\,\textsf{m s}^{-1}}
$$

The time (3 hours) is given to only 1 SF, so the answer is quoted to 1 SF: $\mathsf{2\,\textsf{m s}^{-1}}$.

:::

:::{card} Angles and triangles

Any triangle has three sides $\mathsf{[x, y, r]}$ and three angles $\mathsf{[\alpha, \beta, \gamma]}$ (alpha, beta, gamma).

$$
\mathsf{\alpha + \beta + \gamma = 180^\circ \equiv \pi\,\textsf{rad}}
$$

**Important:** the radian is **not a unit** — it is a dimensionless ratio $\mathsf{\theta = \dfrac{s}{r}}$ (arc length over radius).

A useful anchor: $\mathsf{2\pi\,\textsf{rad} = 360^\circ}$, so $\mathsf{1\,\textsf{rad} \approx 60^\circ}$.

:::

::::{card} Right triangles and SOH-CAH-TOA

When one angle is $\mathsf{90^\circ = \dfrac{\pi}{2}\,\textsf{rad}}$, the triangle is a **right triangle** and Pythagoras applies:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{r^2 = x^2 + y^2}
$$

:::

:::{figure}
:width: 50%
![](figures/triangle.png)
:::

The three trig functions relate the angle $\mathsf{\theta}$ (at the base) to the sides:

:::{tip} ★ Need to know
:icon: false

$$
\begin{aligned}
\textsf{\textbf{SOH}}\;\; \mathsf{\textsf{sin}\,\theta} &= \mathsf{\dfrac{\textsf{opposite}}{\textsf{hypotenuse}}} = \mathsf{\dfrac{y}{r}}  \\[6pt]
\textsf{\textbf{CAH}}\;\; \mathsf{\textsf{cos}\,\theta} &= \mathsf{\dfrac{\textsf{adjacent}}{\textsf{hypotenuse}}} = \mathsf{\dfrac{x}{r}} \\[6pt]
\textsf{\textbf{TOA}}\;\; \mathsf{\textsf{tan}\,\theta} &= \mathsf{\dfrac{\textsf{opposite}}{\textsf{adjacent}}} = \mathsf{\dfrac{y}{x}}   \\
\end{aligned}
$$

The **inverses** recover the angle:

$$
\mathsf{\theta = \textsf{sin}^{-1}\!\left(\dfrac{y}{r}\right), \quad \theta = \textsf{cos}^{-1}\!\left(\dfrac{x}{r}\right), \quad \theta = \textsf{tan}^{-1}\!\left(\dfrac{y}{x}\right)}
$$

:::

::::

:::{card} Trig examples

**Example 1:** If $\mathsf{\textsf{cos}\,\theta = 1}$, what is $\mathsf{\theta}$?

$$
\mathsf{\textsf{cos}\,\theta = \dfrac{x}{r} = 1 \;\Rightarrow\; x = r \;\Rightarrow\; \theta = 0}
$$

**Example 2:** If $\mathsf{[x, y] = [1, 2]}$, what angle does the vector make with the x-axis?

Using TOA:

$$
\mathsf{\textsf{tan}\,\theta = \dfrac{y}{x} = \dfrac{2}{1} = 2 \;\Rightarrow\; \theta = \textsf{tan}^{-1}(2) \approx 1.1\,\textsf{rad}}
$$

:::

:::{card} Vectors

Scalars (like speed, energy, temperature) are just numbers with units. **Vectors** carry both a **magnitude** and a **direction** — they are essential whenever direction matters.

You will meet vectors throughout all of physics: forces, velocities, momenta, electric and magnetic fields (Maxwell's equations — pictured in the lecture — are entirely written in vectors).
:::

:::{card} What is a vector?

A **2D vector** is defined by two numbers $\mathsf{[x, y]}$ measured from the origin $\mathsf{[0, 0]}$. Think of it as an arrow from the origin to the point $\mathsf{(x, y)}$.

Two equivalent notations:

| Component form | Unit-vector form |
|---|---|
| $\mathsf{\vec{a} = [4, 3]}$ | $\mathsf{\vec{a} = 4\hat{\imath} + 3\hat{\jmath}}$ |

$\mathsf{\hat{\imath}}$ is the unit vector along $\mathsf{x}$; $\mathsf{\hat{\jmath}}$ is the unit vector along $\mathsf{y}$.

:::

::::{card} Magnitude of a vector

The **magnitude** $\mathsf{|\vec{a}|}$ (also written $\mathsf{a}$) is a positive scalar — the length of the arrow:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{|\vec{a}| = a = \sqrt{a_x^2 + a_y^2}}
$$

:::

We can also write $\mathsf{\vec{a} = a\hat{a}}$ where $\mathsf{\hat{a}}$ is the **unit vector** (direction only, length 1).

::::

::::{card} Direction of a vector

The angle $\mathsf{\theta}$ a vector makes with the positive $\mathsf{\hat{\imath}}$ (x) direction:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\textsf{tan}\,\theta = \dfrac{a_y}{a_x} \;\Rightarrow\; \theta = \textsf{tan}^{-1}\!\left(\dfrac{a_y}{a_x}\right)}
$$

:::

**Note the sign convention:** angles are measured anticlockwise from the positive $\mathsf{\hat{\imath}}$ direction. For $\mathsf{\vec{a} = [1, -1]}$:

$$
\mathsf{\theta = \textsf{tan}^{-1}\!\left(\dfrac{-1}{1}\right) = \textsf{tan}^{-1}(-1) = -45^\circ = -\dfrac{\pi}{4}\,\textsf{rad}}
$$

The minus sign means the angle is measured clockwise: the vector points below the x-axis (fourth quadrant).

**Watch out:** $\mathsf{\textsf{tan}^{-1}}$ only ever gives an angle between $\mathsf{-90^\circ}$ and $\mathsf{+90^\circ}$. For $\mathsf{\vec{b} = [-1, 1]}$ it also gives $\mathsf{-45^\circ}$, but this vector actually points up and to the left, at $\mathsf{135^\circ}$. Always sketch the vector first: if $\mathsf{a_x}$ is negative, add $\mathsf{180^\circ}$ to the calculator answer.

::::

::::{card} Adding and subtracting vectors

Add and subtract **component by component**:

:::{tip} ★ Need to know
:icon: false

$$
\mathsf{\vec{a} + \vec{b} = (a_x + b_x)\hat{\imath} + (a_y + b_y)\hat{\jmath}}
$$

$$
\mathsf{\vec{a} - \vec{b} = (a_x - b_x)\hat{\imath} + (a_y - b_y)\hat{\jmath}}
$$

:::

::::

:::{card} Worked example: vectors

Two force vectors are given:

$$
\mathsf{\vec{a} = 3\,\textsf{N}\,\hat{\imath} + 4\,\textsf{N}\,\hat{\jmath}, \qquad \vec{b} = 6\,\textsf{N}\,\hat{\imath} - 5\,\textsf{N}\,\hat{\jmath}}
$$

**Sum:**
$$
\mathsf{\vec{a} + \vec{b} = (3+6)\,\textsf{N}\,\hat{\imath} + (4-5)\,\textsf{N}\,\hat{\jmath} = 9\,\textsf{N}\,\hat{\imath} - 1\,\textsf{N}\,\hat{\jmath} = \vec{c}}
$$

**Difference:**
$$
\mathsf{\vec{a} - \vec{b} = (3-6)\,\textsf{N}\,\hat{\imath} + (4+5)\,\textsf{N}\,\hat{\jmath} = -3\,\textsf{N}\,\hat{\imath} + 9\,\textsf{N}\,\hat{\jmath}}
$$

**Magnitude of $\mathsf{\vec{c}}$:**
$$
\mathsf{c = \sqrt{9^2 + (-1)^2}\,\textsf{N} = \sqrt{82}\,\textsf{N} \approx 9.1\,\textsf{N}}
$$

**Angle of $\mathsf{\vec{a}}$ with the positive $\mathsf{\hat{\imath}}$ direction** (using TOA):
$$
\mathsf{\textsf{tan}\,\theta = \dfrac{4}{3} \;\Rightarrow\; \theta = \textsf{tan}^{-1}\!\!\left(\dfrac{4}{3}\right) \approx 0.93\,\textsf{rad} \approx 53^\circ}
$$

:::

:::{card} Recap

| Topic | Key point |
|-------|-----------|
| Scientific notation | $\mathsf{N = m \times 10^n}$ |
| Significant figures | use the smallest number of SF given in the question; with no other clues, 3 SF is usually a safe bet |
| SI base units | $\mathsf{\textsf{kg, m, s}}$ |
| Derived units | e.g. $\mathsf{\textsf{N} = \textsf{kg}\,\textsf{m}\,\textsf{s}^{-2}}$, $\mathsf{\textsf{J} = \textsf{kg}\,\textsf{m}^2\,\textsf{s}^{-2}}$ |
| Radians | not a unit; $\mathsf{2\pi\,\textsf{rad} = 360^\circ}$ |
| SOH-CAH-TOA | $\mathsf{\textsf{sin}\,\theta=\dfrac{\textsf{opp}}{\textsf{hyp}}}$, $\mathsf{\textsf{cos}\,\theta=\dfrac{\textsf{adj}}{\textsf{hyp}}}$, $\mathsf{\textsf{tan}\,\theta=\dfrac{\textsf{opp}}{\textsf{adj}}}$ |
| Vectors | magnitude $\mathsf{\mid\vec{a}\mid=\sqrt{a_x^2+a_y^2}}$ |
| Vectors | direction $\mathsf{\theta = \textsf{tan}^{-1}\!\dfrac{a_y}{a_x}}$ |

:::

## Practice: Volume and Unit Conversion

:::{card} Worked example: slicing ice

A block of ice has a volume of $\mathsf{2.50\,\textsf{cm}^3}$. It is pressed into a flat sheet of thickness $\mathsf{0.500\,\textsf{mm}}$.

**Step 1 — convert the volume to m³.**

A centimetre is $\mathsf{10^{-2}\,\textsf{m}}$, so a cubic centimetre is:

$$
\mathsf{1\,\textsf{cm}^3 = (10^{-2})^3\,\textsf{m}^3 = 10^{-6}\,\textsf{m}^3}
$$

$$
\mathsf{V = 2.50\,\textsf{cm}^3 = 2.50 \times 10^{-6}\,\textsf{m}^3}
$$

**Step 2 — convert the thickness to m.**

$$
\mathsf{t = 0.500\,\textsf{mm} = 0.500 \times 10^{-3}\,\textsf{m} = 5.00 \times 10^{-4}\,\textsf{m}}
$$

**Step 3 — find the area.**

The sheet is a rectangular slab: $\mathsf{V = A \times t}$, so:

$$
\mathsf{A = \dfrac{V}{t} = \dfrac{2.50 \times 10^{-6}}{5.00 \times 10^{-4}} = 5.00 \times 10^{-3}\,\textsf{m}^2}
$$

:::

::::{admonition} Try it yourself: pressing wax
:class: try-it
:icon: false

A lump of wax has a volume of $\mathsf{4.00\,\textsf{cm}^3}$. It is pressed into a flat sheet of thickness $\mathsf{2.00\,\textsf{mm}}$.

a) Convert the volume to m³.

b) Convert the thickness to m.

c) What is the area of the sheet in m²?

:::{admonition} Answer
:class: dropdown

a) $\mathsf{V = 4.00 \times 10^{-6}\,\textsf{m}^3}$

b) $\mathsf{t = 2.00 \times 10^{-3}\,\textsf{m}}$

c) $\mathsf{A = \dfrac{V}{t} = \dfrac{4.00 \times 10^{-6}}{2.00 \times 10^{-3}} = 2.00 \times 10^{-3}\,\textsf{m}^2}$

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

**Worked example: slicing ice**

A block of ice has a volume of $\mathsf{2.50\,\textsf{cm}^3}$, pressed into a sheet of thickness $\mathsf{0.500\,\textsf{mm}}$.

Python first used in this example:

| Python syntax | Explanation |
| --- | --- |
| `#` | indicates a comment (a "note to self"): not part of the code |
| `*` | $\mathsf{\times}$ : multiplication |
| `/` | $\mathsf{\div}$ : division |
| `1e-6` | scientific notation: `1e-6` means $\mathsf{1 \times 10^{-6}}$ |
| `V_cm3 = 2.50` | set the variable `V_cm3` to 2.50 |
|`print(f"{V_cm3}")`| print the value of `V_cm3`|
|`print(f"{V_cm3:.2e}")`| print the value of `V_cm3` formatted in scientific notation with 2 decimal places|

```{code-cell} python
# Volume in cm³, converted to m³
# 1 cm = 1e-2 m, so 1 cm³ = 1e-6 m³
V_cm3 = 2.50
V_m3  = V_cm3 * 1e-6
print(f"Volume: {V_cm3} cm³ = {V_m3:.2e} m³")

# Thickness in mm, converted to m
t_mm = 0.500
t_m  = t_mm * 1e-3
print(f"Thickness: {t_mm} mm = {t_m:.2e} m")

# Area = Volume / thickness
A = V_m3 / t_m
print(f"Area: {A:.2e} m²")
```

**Try it yourself: pressing wax**

A lump of wax has a volume of $\mathsf{4.00\,\textsf{cm}^3}$. It is pressed into a flat sheet of thickness $\mathsf{2.00\,\textsf{mm}}$. Adapt the code above to find the area.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
V_cm3 = 4.00
V_m3  = V_cm3 * 1e-6

t_mm  = 2.00
t_m   = t_mm * 1e-3

A = V_m3 / t_m
print(f"Area: {A:.2e} m²")
```

:::

::::

## Practice: Scientific Notation and Surface Gravity

::::{card} Worked example: surface gravity of Earth

:::{tip} ✅ Provided on the Table of Physical Constants
:icon: false

- Gravitational constant: $\mathsf{G = 6.673 \times 10^{-11}\,N\,m^2\,kg^{-2}}$
- Mass of Earth: $\mathsf{m_E = 5.9742 \times 10^{24}\,kg}$
- Radius of Earth: $\mathsf{r_E = 6.3781 \times 10^6\,m}$

:::

Surface gravity is defined by:

$$
\mathsf{g = \dfrac{G\,m_E}{r_E^2}}
$$

**Step 1 — substitute the values:**

$$
\mathsf{g = \dfrac{(6.673 \times 10^{-11}) \times (5.9742 \times 10^{24})}{(6.3781 \times 10^6)^2}}
$$

**Step 2 — handle the powers of ten separately:**

$$
\mathsf{\dfrac{10^{-11} \times 10^{24}}{(10^6)^2} = \dfrac{10^{13}}{10^{12}} = 10^{1}}
$$

**Step 3 — handle the numbers separately:**

$$
\mathsf{\dfrac{6.673 \times 5.9742}{6.3781^2} = \dfrac{39.87}{40.68} = 0.980}
$$

**Step 4 — combine:**

$$
\mathsf{g = 0.980 \times 10^{1} = 9.80\,\textsf{m s}^{-2} \quad \textsf{(3 SF)}}
$$

**Why 9.80 and not 9.81?** Throughout this course we use $\mathsf{g = 9.81\,m\,s^{-2}}$, the standard value rounded to 3 SF. Our calculation gives slightly less because it treats the Earth as a perfect, non-rotating sphere, and the radius on the Table of Physical Constants is the **equatorial** radius, the largest one. In reality $\mathsf{g}$ varies from about $\mathsf{9.78\,m\,s^{-2}}$ at the equator to about $\mathsf{9.83\,m\,s^{-2}}$ at the poles, because the Earth bulges at the equator and rotates.

::::

::::{admonition} Try it yourself: surface gravity of the Moon
:class: try-it
:icon: false

The Moon has mass $\mathsf{m_M = 7.34 \times 10^{22}\,\textsf{kg}}$ and radius $\mathsf{r_M = 1.74 \times 10^6\,\textsf{m}}$.

a) Write down the formula for the Moon's surface gravity $\mathsf{g_M}$.

b) Calculate $\mathsf{g_M}$ in m s⁻².

c) How many times smaller is $\mathsf{g_M}$ than Earth's $\mathsf{g = 9.81\,\textsf{m s}^{-2}}$?

:::{admonition} Answer
:class: dropdown

a) $\mathsf{g_M = \dfrac{G\,m_M}{r_M^2}}$

b)
$$
\mathsf{g_M = \dfrac{(6.673 \times 10^{-11})(7.34 \times 10^{22})}{(1.74 \times 10^6)^2} = \dfrac{4.90 \times 10^{12}}{3.03 \times 10^{12}} \approx 1.62\,\textsf{m s}^{-2}}
$$

c) $\mathsf{\dfrac{9.81}{1.62} \approx 6.1}$ — Earth's gravity is about 6 times stronger.

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

**Worked example: surface gravity of Earth**

The gravitational constant $\mathsf{G}$, mass $\mathsf{m_E}$, and radius $\mathsf{r_E}$ are all on the Table of Physical Constants.

Python first used in this example:

| Python syntax | Explanation |
| --- | --- |
| `**` | exponent, e.g. `r_E**2` means $\mathsf{r_E^2}$ |
| `:.2f` | format a number to 2 decimal places |

```{code-cell} python
# Set values from the Table of Physical Constants
G   = 6.673e-11  # N m² kg⁻²
m_E = 5.9742e24  # kg
r_E = 6.3781e6   # m

# Calculate surface gravity
g = G * m_E / r_E**2

print(f"g = {g:.2f} m/s²")
```

**Try it yourself: surface gravity of the Moon**

The Moon has mass $\mathsf{m_M = 7.34 \times 10^{22}\,\textsf{kg}}$ and radius $\mathsf{r_M = 1.74 \times 10^6\,\textsf{m}}$. Adapt the code above to find $\mathsf{g_M}$, and calculate how many times smaller it is than Earth's $\mathsf{g}$.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
G   = 6.673e-11
m_M = 7.34e22    # kg
r_M = 1.74e6     # m

g_Moon = G * m_M / r_M**2
print(f"g_Moon = {g_Moon:.2f} m/s²")

g_Earth = 9.81
ratio = g_Earth / g_Moon
print(f"Earth g is {ratio:.1f}× larger than Moon g")
```

:::

::::

## Practice: Unit Conversions with Prefixes

:::{card} Worked example: converting micrometres and picometres

A human hair is about $\mathsf{70\,\mu\textsf{m}}$ (micrometres) wide. Convert this to metres.

$$
\mathsf{1\,\mu\textsf{m} = 10^{-6}\,\textsf{m}}
$$

$$
\mathsf{70\,\mu\textsf{m} = 70 \times 10^{-6}\,\textsf{m} = 7.0 \times 10^{-5}\,\textsf{m}}
$$

A hydrogen atom has a radius of about $\mathsf{53\,\textsf{pm}}$ (picometres). Convert this to metres.

$$
\mathsf{1\,\textsf{pm} = 10^{-12}\,\textsf{m}}
$$

$$
\mathsf{53\,\textsf{pm} = 53 \times 10^{-12}\,\textsf{m} = 5.3 \times 10^{-11}\,\textsf{m}}
$$

:::

::::{admonition} Try it yourself: prefix conversions
:class: try-it
:icon: false

a) A bacterium is $\mathsf{2.5\,\mu\textsf{m}}$ long. Convert to metres.

b) A virus is $\mathsf{120\,\textsf{nm}}$ across. Convert to metres.

c) A gamma-ray photon has a wavelength of $\mathsf{0.80\,\textsf{pm}}$. Convert to metres.

:::{admonition} Answer
:class: dropdown

a) $\mathsf{2.5\,\mu\textsf{m} = 2.5 \times 10^{-6}\,\textsf{m}}$

b) $\mathsf{120\,\textsf{nm} = 120 \times 10^{-9}\,\textsf{m} = 1.20 \times 10^{-7}\,\textsf{m}}$

c) $\mathsf{0.80\,\textsf{pm} = 0.80 \times 10^{-12}\,\textsf{m} = 8.0 \times 10^{-13}\,\textsf{m}}$

:::

::::

::::{admonition} 🐍 **Optional** Python example
:class: warning dropdown
:icon: false

**Worked example: converting micrometres and picometres**

A human hair is about 70 µm wide; a hydrogen atom has a radius of about 53 pm.

```{code-cell} python
# Convert hair width from micrometres to metres
hair_um = 70
hair_m  = hair_um * 1e-6
print(f"Hair width: {hair_um} µm = {hair_m:.2e} m")

# Convert hydrogen atom radius from picometres to metres
H_pm = 53
H_m  = H_pm * 1e-12
print(f"H atom radius: {H_pm} pm = {H_m:.2e} m")
```

**Try it yourself: prefix conversions**

A bacterium is $\mathsf{2.5\,\mu\textsf{m}}$ long; a virus is $\mathsf{120\,\textsf{nm}}$ across; a gamma-ray photon has wavelength $\mathsf{0.80\,\textsf{pm}}$. Convert each to metres.

:::{admonition} Answer
:class: dropdown

```{code-cell} python
bacterium_um = 2.5
bacterium_m  = bacterium_um * 1e-6
print(f"Bacterium: {bacterium_um} µm = {bacterium_m:.2e} m")

virus_nm = 120
virus_m  = virus_nm * 1e-9
print(f"Virus: {virus_nm} nm = {virus_m:.2e} m")

photon_pm = 0.80
photon_m  = photon_pm * 1e-12
print(f"Photon wavelength: {photon_pm} pm = {photon_m:.2e} m")
```

:::

::::
