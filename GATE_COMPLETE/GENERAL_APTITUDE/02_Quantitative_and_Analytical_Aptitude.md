# 02. Quantitative and Analytical Aptitude

- **Syllabus IDs**: `GA-QA-001`, `GA-QA-002`, `GA-AA-001`
- **Paper(s)**: GA (Common to GATE CS & GATE DA)
- **Sources**: `SRC-003` (GATE 2027 GA Official Syllabus)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
- **`GA-QA-001`**: *"Data interpretation: data graphs (bar graphs, pie charts, and other graphs representing data), 2-and 3-dimensional plots, maps, and tables."*
- **`GA-QA-002`**: *"Numerical computation and estimation: ratios, percentages, powers, exponents and logarithms, permutations and combinations, and series. Mensuration and geometry, Elementary statistics and probability."*
- **`GA-AA-001`**: *"Logic: deduction and induction, Analogy, Numerical relations and reasoning."*

### Unique Syllabus IDs
| ID | Sub-Topic | Core Focus |
|---|---|---|
| `GA-QA-001` | Data Interpretation & Graph Reading | Tables, bar/line/pie charts, 2D/3D plots, weighted vs unweighted averages, percentage change |
| `GA-QA-002` | Numerical Computation, Ratios, Logs, Mensuration & Elementary Probability | Percentages, ratios, exponents/logs, P&C, AP/GP series, 2D/3D geometry, mean/median/mode/SD, probability |
| `GA-AA-001` | Deduction, Induction, Analogy & Numerical Reasoning | Syllogisms, conditional logic, analogies, number/letter series, clocks/calendars/arrangements |

### Prerequisites
- Basic arithmetic (fractions, decimals, linear/quadratic equations).
- For deeper Probability & Statistics (DA/CS core): see [Probability and Statistics](../SHARED_CONCEPTS/).

### Related CS/DA Topics
- **CS vs DA Depth**: In **GATE GA**, Quantitative & Analytical Aptitude tests **fast, accurate estimation and reasoning** (typically 7–9 marks out of 15). Technical sections in CS (Discrete Math, Engineering Math) and DA (Probability, Linear Algebra, Calculus) go much deeper into formal proofs and distributions, whereas GA focuses on **multi-step word problems, DI reading traps, elementary counting, mensuration, and deductive puzzles**.

---

## B. Fundamentals

### 1. Percentages & Ratios: The Multiplicative Mindset
A **percentage** is simply a fraction with denominator $100$:
$$p\% = \frac{p}{100}$$
Why does this matter? Because thinking in **multiplication factors** eliminates 90% of percentage errors:
- Increasing a quantity $X$ by $r\%$:
  $$X_{\text{new}} = X \left(1 + \frac{r}{100}\right)$$
- Decreasing a quantity $X$ by $r\%$:
  $$X_{\text{new}} = X \left(1 - \frac{r}{100}\right)$$
- **Golden Rule of Base**: Percentage change is *always* measured relative to the **initial (original) value**, never the final value:
  $$\%\text{ Change} = \frac{\text{New} - \text{Old}}{\text{Old}} \times 100\%$$

### 2. Ratios & Proportions
A **ratio** $a : b$ compares two quantities of the **same unit** ($a/b$).
- If $a : b = 3 : 4$, we **cannot** say $a = 3$ and $b = 4$; rather, $a = 3k$ and $b = 4k$ for some positive scale factor $k > 0$.
- **Combining ratios**: Given $A : B = 2 : 3$ and $B : C = 4 : 5$, scale $B$ to $\text{lcm}(3, 4) = 12$:
  $$A : B = 8 : 12, \quad B : C = 12 : 15 \implies A : B : C = 8 : 12 : 15$$

### 3. Data Interpretation (DI) Intuition
Data graphs encode numbers visually:
- **Bar / Line charts**: Height or slope represents magnitude/rate of change. Watch the **y-axis origin** (a truncated axis exaggerates small differences!).
- **Pie charts**: A full circle is $360^\circ = 100\%$. Thus $1\% \equiv 3.6^\circ$. Pie charts show **proportions**, NOT absolute values unless the total is given.
- **2D/3D Plots & Maps**: Read axis labels, units (thousands vs millions), and legends before computing anything.

### 4. Logic: Deduction vs Induction
- **Deduction**: Deriving a **guaranteed** conclusion from given premises (e.g., *All $A$ are $B$; $x$ is $A$ $\implies x$ is $B$*). If premises are true, the conclusion *must* be true.
- **Induction**: Inferring a **general rule** from observed instances (e.g., spotting the pattern in $2, 6, 12, 20, 30, \dots$).

---

## C. Complete Conceptual Coverage

### 1. Exponents and Logarithms (`GA-QA-002`)
For $a > 0, a \neq 1$, and $x > 0$:
$$\log_a(x) = y \iff a^y = x$$
**Key Laws** (valid for $x, y > 0$):
1. $\log_a(xy) = \log_a x + \log_a y$
2. $\log_a(x/y) = \log_a x - \log_a y$
3. $\log_a(x^k) = k \log_a x$
4. **Change of Base**: $\log_b(x) = \dfrac{\log_a(x)}{\log_a(b)}$ (hence $\log_b(a) = \dfrac{1}{\log_a(b)}$)
5. **Domain Trap**: Inside any real logarithm $\log_a(f(x))$, we **must** enforce $f(x) > 0$ (and base $a > 0, a \neq 1$). Always check candidate roots against the domain!

### 2. Permutations, Combinations, and Elementary Probability
- **Fundamental Counting Principle**: If task 1 has $m$ ways and task 2 has $n$ independent ways, together they have $m \times n$ ways.
- **Permutations (Order matters)**:
  $$^nP_r = \frac{n!}{(n-r)!}$$
  - *With identical items*: $n$ objects where $p$ are identical of one kind, $q$ of another: $\dfrac{n!}{p!\,q!}$.
  - *Circular permutations* of $n$ distinct items: $(n-1)!$ (and $\frac{(n-1)!}{2}$ if clockwise/anticlockwise are identical, e.g., a necklace).
- **Combinations (Order does NOT matter)**:
  $$^nC_r = \binom{n}{r} = \frac{n!}{r!(n-r)!}$$
- **Elementary Probability**:
  - For equally likely outcomes: $P(E) = \dfrac{|E|}{|S|}$, where $0 \le P(E) \le 1$.
  - **Addition Rule**: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
  - **Complement Rule**: $P(A') = 1 - P(A)$ (essential for *"at least one"* problems!).
  - **Conditional Probability**: $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$ (for $P(B) > 0$).
  - **Independence**: $A, B$ are independent iff $P(A \cap B) = P(A)P(B)$.

### 3. Series (AP, GP, Special Sums)
- **Arithmetic Progression (AP)**: $a, a+d, a+2d, \dots$
  - $n$-th term: $T_n = a + (n-1)d$
  - Sum of $n$ terms: $S_n = \dfrac{n}{2}[2a + (n-1)d] = \dfrac{n}{2}(a + l)$
- **Geometric Progression (GP)**: $a, ar, ar^2, \dots$
  - $n$-th term: $T_n = a r^{n-1}$
  - Sum of $n$ terms ($r \neq 1$): $S_n = a \dfrac{r^n - 1}{r - 1}$
  - Infinite GP ($|r| < 1$): $S_\infty = \dfrac{a}{1 - r}$
- **Standard Sums**:
  $$\sum_{k=1}^n k = \frac{n(n+1)}{2}, \qquad \sum_{k=1}^n k^2 = \frac{n(n+1)(2n+1)}{6}, \qquad \sum_{k=1}^n k^3 = \left[\frac{n(n+1)}{2}\right]^2$$

### 4. Mensuration and Geometry
- **2D Shapes**:
  - **Triangle**: Area $= \frac{1}{2}bh = \sqrt{s(s-a)(s-b)(s-c)}$ where $s = \frac{a+b+c}{2}$. Equilateral triangle of side $a$: Area $= \frac{\sqrt{3}}{4}a^2$, Height $= \frac{\sqrt{3}}{2}a$.
  - **Triangle Inequality**: Sum of any two sides $>$ third side ($a + b > c$).
  - **Circle**: Area $= \pi r^2$, Circumference $= 2\pi r$. Sector of angle $\theta$ (in degrees): Area $= \frac{\theta}{360}\pi r^2$, Arc length $= \frac{\theta}{360}(2\pi r)$.
  - **Rhombus** (diagonals $d_1, d_2$ bisect at $90^\circ$): Area $= \frac{1}{2}d_1 d_2$, Side $= \sqrt{(d_1/2)^2 + (d_2/2)^2}$.
- **3D Solids** (volume is conserved when melting/recasting!):

| Solid | Volume | Curved / Lateral Surface Area | Total Surface Area |
|---|---|---|---|
| **Cuboid** ($l,b,h$) | $lbh$ | $2h(l+b)$ | $2(lb+bh+hl)$ |
| **Cylinder** ($r,h$) | $\pi r^2 h$ | $2\pi r h$ | $2\pi r(r + h)$ |
| **Cone** ($r,h, l=\sqrt{r^2+h^2}$) | $\frac{1}{3}\pi r^2 h$ | $\pi r l$ | $\pi r(r + l)$ |
| **Sphere** ($r$) | $\frac{4}{3}\pi r^3$ | $4\pi r^2$ | $4\pi r^2$ |
| **Hemisphere** ($r$) | $\frac{2}{3}\pi r^3$ | $2\pi r^2$ | $3\pi r^2$ |

### 5. Elementary Statistics
- **Mean ($\bar{x}$)**: $\frac{1}{n}\sum_{i=1}^n x_i$. Sensitive to outliers.
- **Median**: Middle value when sorted (average of two middle values if $n$ is even). Robust to outliers.
- **Mode**: Most frequent value.
- **Variance ($\sigma^2$) & Standard Deviation ($\sigma$)**:
  $$\sigma^2 = \frac{1}{n}\sum_{i=1}^n (x_i - \bar{x})^2 = \left(\frac{1}{n}\sum_{i=1}^n x_i^2\right) - \bar{x}^2$$
- **Linear Scaling Property**: If $y_i = a x_i + b$:
  $$\bar{y} = a\bar{x} + b, \qquad \sigma_y = |a|\,\sigma_x$$
  *(Adding a constant $b$ shifts the mean but does **not** change the standard deviation!)*

### 6. Analytical Aptitude (`GA-AA-001`)
- **Syllogisms (Venn Diagrams)**:
  - *All A are B* ($A \subseteq B$) does **NOT** imply *All B are A*. It *does* imply *Some B are A* (assuming $A \neq \emptyset$).
  - *No A is B* ($A \cap B = \emptyset$) $\iff$ *No B is A*.
  - *Some A are B* ($A \cap B \neq \emptyset$) $\iff$ *Some B are A*. Does **NOT** imply *Some A are not B*.
- **Conditional Statements**: *"If $P$, then $Q$"* ($P \implies Q$) is logically equivalent to its **contrapositive** ($\neg Q \implies \neg P$), NOT its converse ($Q \implies P$) or inverse ($\neg P \implies \neg Q$).
- **Analogy & Numerical Reasoning**: Identify the exact relation (cause-effect, part-whole, degree, function) or difference/ratio pattern (first differences, second differences, alternating series, squares/cubes $\pm k$).

---

## D. Mathematical Treatment

### 1. Derivation of Successive Percentage Change
Suppose a quantity $V$ undergoes a $+a\%$ change followed by a $+b\%$ change (where $a, b$ can be negative for decreases).
$$V_1 = V\left(1 + \frac{a}{100}\right)$$
$$V_2 = V_1\left(1 + \frac{b}{100}\right) = V\left(1 + \frac{a}{100}\right)\left(1 + \frac{b}{100}\right)$$
Expanding the product:
$$V_2 = V\left(1 + \frac{a + b}{100} + \frac{ab}{10000}\right) = V\left(1 + \frac{a + b + \frac{ab}{100}}{100}\right)$$
Therefore, the **effective percentage change** is:
$$R_{\text{eff}} = a + b + \frac{ab}{100}$$
- **Special Case ($b = -a$)**: Increasing by $a\%$ and decreasing by $a\%$ gives:
  $$R_{\text{eff}} = a - a - \frac{a^2}{100} = -\frac{a^2}{100}\%$$
  It is **always a net decrease**! (For example, $+20\%$ then $-20\%$ is $-4\%$, never $0\%$.)
- **Constant Product Rule ($P \times Q = \text{const}$)**: If $P$ increases by $\frac{x}{y}$, then $Q$ must decrease by $\frac{x}{x+y}$ to keep $P \times Q$ unchanged.
  - *Proof*: $P' = P\left(1 + \frac{x}{y}\right) = P\left(\frac{x+y}{y}\right) \implies Q' = Q\left(\frac{y}{x+y}\right) = Q\left(1 - \frac{x}{x+y}\right)$.

### 2. Derivation of Mean & Variance under Linear Transformation
Let $y_i = a x_i + b$ for $i = 1, \dots, n$.
1. **Mean**:
   $$\bar{y} = \frac{1}{n}\sum_{i=1}^n (a x_i + b) = a\left(\frac{1}{n}\sum_{i=1}^n x_i\right) + \frac{1}{n}(nb) = a\bar{x} + b$$
2. **Variance & SD**:
   $$\sigma_y^2 = \frac{1}{n}\sum_{i=1}^n (y_i - \bar{y})^2 = \frac{1}{n}\sum_{i=1}^n \big((a x_i + b) - (a\bar{x} + b)\big)^2 = \frac{a^2}{n}\sum_{i=1}^n (x_i - \bar{x})^2 = a^2 \sigma_x^2$$
   Taking the positive square root gives $\sigma_y = |a|\,\sigma_x$.

### 3. Common Mistakes
1. **Averaging percentages directly**: Taking the unweighted average of group percentages when group sizes differ! Always compute $\frac{\sum \text{Part}_i}{\sum \text{Total}_i} \times 100$.
2. **Permutations vs Combinations**: Counting ordered tuples when selection is unordered (or vice versa).
3. **Logarithm extraneous roots**: Solving $\log(x-1) + \log(x-3) = \log 8$ yields $x=5$ and $x=-1$, forgetting that $x=-1$ makes $x-1 < 0$ (undefined).
4. **Assuming "Some A are B" means "Some A are not B"**: In formal logic, *"Some"* means *"at least one"* (which includes *"All"*).

---

## E. Worked Examples

### Example 1 (Beginner — Successive Percentage Change)
**Question**: The price of a laptop is increased by $25\%$ and then discounted by $20\%$ during a sale. What is the net percentage change in its price?

**Solution**:
Using $R_{\text{eff}} = a + b + \frac{ab}{100}$ with $a = +25$ and $b = -20$:
$$R_{\text{eff}} = 25 + (-20) + \frac{25 \times (-20)}{100} = 5 - 5 = 0\%$$
*(Check via factors: $1.25 \times 0.80 = 1.00$, so there is $0\%$ net change.)*

---

### Example 2 (Intermediate — Logarithms with Domain Check)
**Question**: Find all real values of $x$ satisfying $\log_2(x - 1) + \log_2(x - 3) = 3$.

**Solution**:
1. **Domain**: $x - 1 > 0$ and $x - 3 > 0 \implies x > 3$.
2. **Combine logs**:
   $$\log_2\big((x-1)(x-3)\big) = 3 \implies (x-1)(x-3) = 2^3 = 8$$
3. **Solve quadratic**:
   $$x^2 - 4x + 3 = 8 \implies x^2 - 4x - 5 = 0 \implies (x - 5)(x + 1) = 0$$
   So $x = 5$ or $x = -1$.
4. **Check domain**: $x = -1$ violates $x > 3$. Only **$x = 5$** is valid ($\log_2 4 + \log_2 2 = 2 + 1 = 3$).

---

### Example 3 (GATE-Level — Data Interpretation Table)
**Question**: The table below shows a company's Revenue and Cost (in ₹ Crores) from 2022 to 2025:

| Year | Revenue (₹ Cr) | Cost (₹ Cr) |
|---|---|---|
| 2022 | 120 | 90 |
| 2023 | 150 | 100 |
| 2024 | 180 | 135 |
| 2025 | 225 | 150 |

Find the **overall profit margin percentage** across all 4 years combined, defined as $\dfrac{\text{Total Profit}}{\text{Total Cost}} \times 100\%$.

**Solution**:
- Total Revenue $= 120 + 150 + 180 + 225 = 675$ Cr.
- Total Cost $= 90 + 100 + 135 + 150 = 475$ Cr.
- Total Profit $= 675 - 475 = 200$ Cr.
- Overall Profit Margin $= \dfrac{200}{475} \times 100\% = \dfrac{8}{19} \times 100\% = \dfrac{800}{19}\% \approx \mathbf{42.11\%}$.

*(Note why you CANNOT average the yearly margins $[33.33\%, 50\%, 33.33\%, 50\%]$: their unweighted mean is $41.67\%$, which is wrong because the costs in each year are unequal!)*

---

### Example 4 (Tricky — Mensuration: Shaded Area)
**Question**: A quadrant (quarter-circle) of a circle of radius $14\text{ cm}$ is drawn with center $O$ and radii $OA, OB$ perpendicular to each other. Find the area (in $\text{cm}^2$) of the segment bounded by arc $AB$ and chord $AB$. (Use $\pi = 22/7$.)

**Solution**:
- Area of quadrant $OAB = \frac{1}{4}\pi r^2 = \frac{1}{4} \times \frac{22}{7} \times 14 \times 14 = 154\text{ cm}^2$.
- Area of right triangle $\triangle OAB = \frac{1}{2} \times 14 \times 14 = 98\text{ cm}^2$.
- Area of segment $= 154 - 98 = \mathbf{56\text{ cm}^2}$.

---

## F. GATE Problem-Solving Strategies

1. **Test with Clean Numbers (for Ratio/Percentage Variables)**:
   If no absolute value is given, assume a convenient base like $100$ or $\text{lcm}$ of denominators.
2. **Pie Chart Angle-to-Percent**:
   Memorize $10\% = 36^\circ$, $25\% = 90^\circ$, $12.5\% = 45^\circ$. This lets you read pie charts in seconds.
3. **DI Approximation**:
   For MCQ DI questions, round denominators to 2–3 significant digits and check how far apart the options are before doing exact long division. (For NAT, always compute to the requested decimal places!)
4. **Syllogism "Minimum Overlap" Rule**:
   To test if a conclusion *must* follow, draw the **least-committal** Venn diagram (try to make the conclusion false while keeping all premises true). If you can draw even one valid counterexample diagram, the conclusion does NOT follow.

---

## G. Practice (`ORIGINAL PRACTICE`)

> All questions below are **ORIGINAL PRACTICE** problems.

### Q1 (MCQ — 1 Mark — Percentages & Ratios)
$A$'s income is $20\%$ more than $B$'s income, and $B$'s income is $25\%$ less than $C$'s income. Then $A$'s income is:
(A) $5\%$ less than $C$'s income
(B) $10\%$ less than $C$'s income
(C) equal to $C$'s income
(D) $10\%$ more than $C$'s income

### Q2 (MCQ — 1 Mark — Analytical Deduction)
**Premises**:
1. All compilers are translators.
2. Some translators are interpreters.
3. No interpreter is an assembler.

**Conclusions**:
I. Some translators are not assemblers.
II. Some compilers are interpreters.

Which of the following holds?
(A) Only I follows
(B) Only II follows
(C) Both I and II follow
(D) Neither I nor II follows

### Q3 (NAT — 2 Marks — Data Interpretation)
The table below gives the number of students enrolled and pass percentage in four departments of an institute:

| Department | Students Enrolled | Pass Percentage |
|---|---|---|
| CS | 120 | 85% |
| DA | 80 | 90% |
| EC | 100 | 75% |
| ME | 100 | 70% |

Find the **overall pass percentage** of the institute across all four departments (enter up to 2 decimal places).

### Q4 (NAT — 2 Marks — Permutations & Divisibility)
How many $4$-digit numbers can be formed using the digits $\{1, 2, 3, 4, 5\}$ without repetition such that the number is divisible by $4$?

### Q5 (MSQ — 2 Marks — Exponents, Logarithms & Series)
Which of the following statements are **TRUE**?
(A) If $x > 1$, then $\log_2(x) > \log_4(x)$.
(B) The sum of the infinite series $1 + \frac{1}{3} + \frac{1}{9} + \frac{1}{27} + \dots$ is $\frac{3}{2}$.
(C) For any real $a, b$, $(a+b)^2 > a^2 + b^2$.
(D) $\sum_{k=1}^{10} (2k - 1) = 100$.

### Q6 (MCQ — 2 Marks — Mensuration)
A solid metallic cone of base radius $6\text{ cm}$ and height $8\text{ cm}$ is melted and recast into identical solid spheres of radius $2\text{ cm}$. Assuming no wastage, how many spheres are formed?
(A) 6
(B) 8
(C) 9
(D) 12

---

### Detailed Solutions (Section G)

- **Q1 — Answer: (B)**
  - **Explanation**: Let $C = 100$. Then $B = 100 \times 0.75 = 75$. $A = 75 \times 1.20 = 90$. Compared to $C = 100$, $A = 90$ is **$10\%$ less**.
  - **Distractor trap**: (A) comes from adding $+20 - 25 = -5\%$ (invalid because the bases differ).

- **Q2 — Answer: (A)**
  - **Explanation**:
    - By Premise 2, there is at least one translator $x$ who is an interpreter. By Premise 3, no interpreter is an assembler, so $x$ is a translator who is NOT an assembler $\implies$ **I follows**.
    - For II: *Compilers* $\subseteq$ *Translators* and *Translators* $\cap$ *Interpreters* $\neq \emptyset$, but the overlap between *Translators* and *Interpreters* can lie entirely outside *Compilers* $\implies$ **II does not follow**.

- **Q3 — Answer: `79.75`**
  - **Explanation**:
    - Passed students: CS $= 120 \times 0.85 = 102$; DA $= 80 \times 0.90 = 72$; EC $= 100 \times 0.75 = 75$; ME $= 100 \times 0.70 = 70$.
    - Total passed $= 102 + 72 + 75 + 70 = 319$.
    - Total enrolled $= 120 + 80 + 100 + 100 = 400$.
    - Overall pass $\% = \frac{319}{400} \times 100 = \mathbf{79.75\%}$.
  - **Distractor trap**: Unweighted average $(85+90+75+70)/4 = 80\%$ is wrong because department sizes differ.

- **Q4 — Answer: `24`**
  - **Explanation**: A number is divisible by $4$ iff its last two digits form a number divisible by $4$.
    From $\{1, 2, 3, 4, 5\}$ without repetition, valid 2-digit endings are:
    `12, 24, 32, 52` $\rightarrow$ **4 choices** for the last two digits.
    For each choice, the remaining $5 - 2 = 3$ digits can fill the first two positions in $3 \times 2 = 6$ ways.
    Total $= 4 \times 6 = \mathbf{24}$.

- **Q5 — Answer: (A), (B), (D)**
  - **Explanation**:
    - (A) **True**: $\log_4(x) = \frac{1}{2}\log_2(x)$. Since $x > 1 \implies \log_2(x) > 0$, we have $\log_2(x) > \frac{1}{2}\log_2(x)$.
    - (B) **True**: Infinite GP with $a = 1, r = 1/3$: $S_\infty = \frac{1}{1 - 1/3} = \frac{3}{2}$.
    - (C) **False**: Counterexample: $a = 1, b = -1$ gives $(0)^2 = 0 < 2$; also $a=0$ gives equality.
    - (D) **True**: Sum of first $n$ odd numbers is $n^2$. Here $n=10$, so $10^2 = 100$.

- **Q6 — Answer: (C)**
  - **Explanation**:
    - Volume of cone $= \frac{1}{3}\pi r^2 h = \frac{1}{3}\pi (6^2)(8) = 96\pi\text{ cm}^3$.
    - Volume of one sphere $= \frac{4}{3}\pi (2^3) = \frac{32}{3}\pi\text{ cm}^3$.
    - Number of spheres $= \dfrac{96\pi}{\frac{32}{3}\pi} = 96 \times \frac{3}{32} = 3 \times 3 = \mathbf{9}$.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2024-Q01` | DA 2024 | MCQ (1M) | Verbal Analogy | `D` | `PYQ_DATABASE/DA/GATE_DA_2024.md` |
| `DA-2025-Q01` | DA 2025 | MCQ (1M) | Verbal Analogy | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q03` | DA 2025 | MCQ (1M) | Pixel Intensity Grid Counting (Figure) | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q04` | DA 2025 | MCQ (1M) | Diagrammatic Number-Shape Association (Figure) | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q05` | DA 2025 | MCQ (1M) | Percentage Change in Rectangle Geometry | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q07` | DA 2025 | MCQ (2M) | Monotonic Function Interpretation (Figure) | `B` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q08` | DA 2025 | MCQ (2M) | Regular Dodecagon & Square Area Geometry | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q09` | DA 2025 | MCQ (2M) | Exponential Equations | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q10` | DA 2025 | MCQ (2M) | Bar Chart Data Interpretation & Expected Earnings | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q01` | DA 2026 | MCQ (1M) | Verbal Analogy | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q02` | DA 2026 | MCQ (1M) | Digit Product & Sum Number Theory | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q04` | DA 2026 | MCQ (1M) | Logarithmic & Exponential Identity | `C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q07` | DA 2026 | MCQ (2M) | Descriptive Statistics Counting Puzzle | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q08` | DA 2026 | MCQ (2M) | Logical Deduction Puzzle (Chess Games) | `D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q09` | DA 2026 | MCQ (2M) | Two-Digit Number & Digit Arithmetic Puzzle | `C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q10` | DA 2026 | MCQ (2M) | Circle Sector & Triangle Area Geometry (Figure) | `C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Formula & Property Sheet
- **Successive % change**: $a + b + \frac{ab}{100}$; $+a\%$ then $-a\%$ gives $-\frac{a^2}{100}\%$.
- **Logs**: $\log_b a = \frac{\log a}{\log b}$; always check argument $> 0$.
- **AP / GP**: $S_n^{\text{AP}} = \frac{n}{2}[2a+(n-1)d]$; $S_\infty^{\text{GP}} = \frac{a}{1-r}$ ($|r|<1$).
- **Mensuration**: $V_{\text{cone}} = \frac{1}{3}\pi r^2 h$, $V_{\text{sphere}} = \frac{4}{3}\pi r^3$, $A_{\text{rhombus}} = \frac{1}{2}d_1 d_2$.
- **Stats**: If $Y = aX + b$, then $\bar{Y} = a\bar{X} + b$ and $\sigma_Y = |a|\sigma_X$.
- **Logic**: $P \implies Q \equiv \neg Q \implies \neg P$.

### Quick Recall Questions
1. *If a number increases by $50\%$ and then decreases by $50\%$, what is the net change?* $\rightarrow$ **$-25\%$** ($-50^2/100$).
2. *In a pie chart, $15\%$ corresponds to how many degrees?* $\rightarrow$ **$54^\circ$** ($15 \times 3.6^\circ$).
3. *Sum of first $n$ odd positive integers?* $\rightarrow$ **$n^2$**.
4. *If each data point is increased by $10$, what happens to the standard deviation?* $\rightarrow$ **Unchanged**.

---

## J. Mastery Test

**Instructions**: 6 Questions | **Time**: 18 Minutes | **Max Marks**: 10
- **Marking Scheme**: M1–M2 carry **1 mark** ($-1/3$ for wrong MCQ); M3–M6 carry **2 marks** ($-2/3$ for wrong MCQ; $0$ negative marking for NAT).

### Questions

**M1 (MCQ — 1 Mark — Numerical Series)**:
Find the next term in the series: $2, 6, 12, 20, 30, ?$
(A) 38
(B) 40
(C) 42
(D) 44

**M2 (MCQ — 1 Mark — Conditional Probability)**:
Two fair six-sided dice are rolled. Given that at least one die shows $5$, what is the probability that the sum of the two dice is $10$ or more?
(A) $\frac{1}{4}$
(B) $\frac{3}{11}$
(C) $\frac{1}{6}$
(D) $\frac{3}{12}$

**M3 (MCQ — 2 Marks — Analytical Logic)**:
If the statement *"If the cache misses, then latency exceeds 50 ms"* is **true**, which of the following MUST be true?
(A) If latency exceeds 50 ms, then the cache missed.
(B) If latency does not exceed 50 ms, then the cache did not miss.
(C) If the cache does not miss, then latency does not exceed 50 ms.
(D) Latency always exceeds 50 ms.

**M4 (NAT — 2 Marks — Geometry)**:
The diagonals of a rhombus are $16\text{ cm}$ and $12\text{ cm}$. Find its **perimeter** (in cm).

**M5 (NAT — 2 Marks — Exponents)**:
Find the sum of all real roots of the equation $3^{2x} - 10 \cdot 3^x + 9 = 0$.

**M6 (NAT — 2 Marks — Elementary Statistics)**:
The mean and standard deviation of $5$ observations are $20$ and $4$, respectively. If each observation is multiplied by $3$ and then $5$ is added to it, find the sum of the **new mean** and the **new standard deviation**.

---

### Answer Key & Step-by-Step Solutions

| Q | Type | Answer | Marks |
|---|---|---|---|
| M1 | MCQ | **(C)** | 1 |
| M2 | MCQ | **(B)** | 1 |
| M3 | MCQ | **(B)** | 2 |
| M4 | NAT | **`40`** | 2 |
| M5 | NAT | **`2`** | 2 |
| M6 | NAT | **`77`** | 2 |

- **M1**: $T_n = n(n+1)$: $1\times 2, 2\times 3, 3\times 4, 4\times 5, 5\times 6, 6\times 7 = \mathbf{42}$. (Also first differences are $4, 6, 8, 10, 12$.)
- **M2**: Sample space with at least one $5$ has $11$ outcomes: $\{(5,1)\dots(5,6), (1,5)\dots(4,5), (6,5)\}$. Outcomes with sum $\ge 10$: $(5,5), (5,6), (6,5)$ — $3$ outcomes. Probability $= \mathbf{3/11}$. (Trap: $3/12$ double-counts $(5,5)$.)
- **M3**: Let $P = \text{cache misses}$, $Q = \text{latency} > 50\text{ ms}$. Given $P \implies Q$, the contrapositive $\neg Q \implies \neg P$ (**B**) is logically equivalent. (A) is the converse; (C) is the inverse.
- **M4**: Diagonals bisect at $90^\circ$, forming four right triangles with legs $16/2 = 8\text{ cm}$ and $12/2 = 6\text{ cm}$. Side $= \sqrt{8^2 + 6^2} = 10\text{ cm}$. Perimeter $= 4 \times 10 = \mathbf{40\text{ cm}}$.
- **M5**: Let $u = 3^x > 0$. Then $u^2 - 10u + 9 = 0 \implies (u-1)(u-9) = 0 \implies u = 1$ or $u = 9$. Thus $3^x = 1 \implies x = 0$, and $3^x = 9 \implies x = 2$. Sum of roots $= 0 + 2 = \mathbf{2}$.
- **M6**: New mean $= 3(20) + 5 = 65$. New SD $= |3|(4) = 12$. Sum $= 65 + 12 = \mathbf{77}$.

### Mastery Criteria
- **Target**: $\ge 8 / 10$ marks ($\ge 80\%$) within 18 minutes without notes.
