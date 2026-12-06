# Maxima, Minima, and Single-Variable Optimization

- **Syllabus IDs**: `CS-EM-CA-003`, `DA-CO-003`
- **Paper(s)**: Shared (`CS` + `DA`)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`CS-EM-CA-003`)**: *"1. Engineering Mathematics - Calculus: Limits, continuity and differentiability, Maxima and minima, Mean value theorem, Integration."*
- **GATE DA (`DA-CO-003`)**: *"3. Calculus and Optimization: Functions of a single variable, limit, continuity and differentiability, Taylor series, maxima and minima, optimization involving a single variable."*

### Unique Syllabus IDs
- `CS-EM-CA-003` — Maxima and Minima
- `DA-CO-003` — Maxima, Minima & Single-Variable Optimization (Convexity, Gradient Descent Intuition)

### Prerequisites
- [`01_Limits_Continuity_Differentiability.md`](01_Limits_Continuity_Differentiability.md) (`CS-EM-CA-001`, `DA-CO-001`)
- [`02_Mean_Value_Theorem_and_Taylor_Series.md`](02_Mean_Value_Theorem_and_Taylor_Series.md) (`CS-EM-CA-002`, `DA-CO-002`)

### Related CS vs DA Topics (Depth & Style Distinction)
| Aspect | GATE CS Emphasis (`CS-EM-CA-003`) | GATE DA Emphasis (`DA-CO-003`) |
|---|---|---|
| **Core Focus** | Finding local/global maxima and minima of single-variable functions; First & Second Derivative Tests; closed-interval extrema ($[a,b]$); inflection points. | All CS topics **plus**: **convexity** ($f''(x) \ge 0$), Jensen's inequality in 1D, global optimality of convex functions, **Gradient Descent** ($x_{k+1} = x_k - \eta f'(x_k)$) & step-size stability, and **Newton's method** for optimization. |
| **Typical Question Style** | Find the maximum/minimum value of $f(x)$ on $[a,b]$; count local extrema or inflection points; word problems (maximizing area/volume). | Determine if a loss function is convex/strictly convex; trace 1–2 steps of gradient descent or Newton's method; find maximum stable learning rate $\eta$; identify global vs local minima. |
| **Downstream Links** | Algorithm analysis (finding tightest constants), Numerical Methods. | Machine Learning (empirical risk minimization, logistic/hinge/MSE loss optimization, regularization). |

---

## B. Fundamentals

### 1. Why Do Maxima, Minima, and Optimization Exist?
Almost every real-world problem in computer science and data science is an **optimization problem**:
- In **CS**: Minimize latency, minimize memory usage, maximize throughput, find the worst-case input size.
- In **DA / ML**: Minimize training loss $\mathcal{L}(w)$ over model parameters $w$, maximize log-likelihood, maximize margin.

Calculus turns the search for optimal values into an algebraic equation: instead of testing infinitely many points $x \in \mathbb{R}$, we only need to inspect a tiny set of **critical points** and **boundary points**.

### 2. Local vs. Global Extrema
Let $f: D \to \mathbb{R}$ be defined on domain $D \subseteq \mathbb{R}$:
- **Global (Absolute) Maximum** at $x^*$: $f(x^*) \ge f(x)$ for **all** $x \in D$.
- **Global (Absolute) Minimum** at $x^*$: $f(x^*) \le f(x)$ for **all** $x \in D$.
- **Local (Relative) Maximum** at $c$: $\exists \delta > 0$ such that $f(c) \ge f(x)$ for all $x \in D \cap (c - \delta, c + \delta)$ (the highest point in its immediate neighborhood).
- **Local (Relative) Minimum** at $c$: $\exists \delta > 0$ such that $f(c) \le f(x)$ for all $x \in D \cap (c - \delta, c + \delta)$ (the lowest point in its immediate neighborhood).

```
  f(x) ^
       |     Local Max                     Global Max
       |       .---.                         .---.
       |      /     \       Local Min       /     \
       |     /       \        .---.        /       \
       |    /         '------'     '------'         \
       |   * (Global Min at left endpoint a)         * (endpoint b)
       +---+-----------------------------------------+---> x
           a                                         b
```

### 3. Critical Points and Stationary Points
- **Stationary Point**: An interior point $c$ where $f'(c) = 0$ (horizontal tangent).
- **Critical Point**: An interior point $c$ in the domain of $f$ where **either** $f'(c) = 0$ **or** $f'(c)$ does not exist (e.g., a sharp corner like $|x|$ at $0$).
- **Fermat's Theorem (Necessary Condition)**: If $f$ has a local extremum at an *interior* point $c$, then $c$ MUST be a critical point ($f'(c) = 0$ or $f'(c)$ DNE).
  - *Warning*: The converse is FALSE! $f(x) = x^3$ has $f'(0) = 0$, yet $0$ is neither a local max nor a local min (it is a **saddle / inflection point**).

### 4. Convexity (DA Core Concept)
A function $f$ on an interval $I$ is **convex** (bowl-shaped, opening upward) if the line segment connecting any two points on its graph lies **on or above** the graph:
$$f(\lambda x + (1 - \lambda) y) \le \lambda f(x) + (1 - \lambda) f(y), \quad \forall x, y \in I,\; \forall \lambda \in [0, 1]$$
- If the inequality is strict ($<$) for $x \neq y$ and $\lambda \in (0,1)$, $f$ is **strictly convex**.
- $f$ is **concave** if $-f$ is convex (upside-down bowl).
- **Why DA cares**: For a convex function, **every local minimum is a global minimum**! There are no bad local-minimum traps for gradient descent.

---

## C. Complete Conceptual Coverage

### 1. First Derivative Test (Sign Change of $f'$)
Suppose $c$ is a critical point of continuous $f$:
- $f'$ changes from **$+$ to $-$** at $c$ $\implies$ **Local Maximum** at $c$.
- $f'$ changes from **$-$ to $+$** at $c$ $\implies$ **Local Minimum** at $c$.
- $f'$ does **not** change sign at $c$ $\implies$ **Neither** (e.g., $x^3$ at $0$).

### 2. Second Derivative Test (Curvature at Stationary Point)
Suppose $f'(c) = 0$ and $f''$ is continuous near $c$:
- $f''(c) > 0$ (curving upward) $\implies$ **Local Minimum** at $c$.
- $f''(c) < 0$ (curving downward) $\implies$ **Local Maximum** at $c$.
- $f''(c) = 0$ $\implies$ **Inconclusive!** (Could be a min like $x^4$ at $0$, a max like $-x^4$ at $0$, or neither like $x^3$ at $0$.)

### 3. Higher-Order Derivative Test (When $f''(c) = 0$)
Suppose $f'(c) = f''(c) = \cdots = f^{(n-1)}(c) = 0$, and $f^{(n)}(c) \neq 0$ is the **first non-zero derivative** at $c$:
- If **$n$ is even**:
  - $f^{(n)}(c) > 0 \implies$ **Local Minimum** at $c$.
  - $f^{(n)}(c) < 0 \implies$ **Local Maximum** at $c$.
- If **$n$ is odd**:
  - **Inflection point** (neither local max nor local min).

### 4. Absolute Extrema on a Closed Interval $[a, b]$
By the Extreme Value Theorem, a continuous function $f$ on $[a, b]$ attains both global max and global min. To find them:
1. Find all critical points $c \in (a, b)$ (where $f'(c) = 0$ or $f'(c)$ DNE).
2. Evaluate $f$ at all critical points AND at both endpoints $a, b$.
3. The largest value is the **global maximum**; the smallest value is the **global minimum**.

### 5. Inflection Points
A point $(c, f(c))$ is an **inflection point** if the concavity of $f$ changes sign at $c$ (from concave-up $f'' > 0$ to concave-down $f'' < 0$, or vice versa).
- **Necessary condition** (if $f''$ exists): $f''(c) = 0$.
- **Trap**: $f''(c) = 0$ is NOT sufficient! For $f(x) = x^4$, $f''(0) = 0$, but $f''(x) = 12x^2 \ge 0$ on both sides of $0$, so concavity does not change—$0$ is a minimum, NOT an inflection point.

### 6. Convexity Criteria & Jensen's Inequality (DA)
- **Second-Order Characterization** (for twice-differentiable $f$ on open interval $I$):
  - $f$ is **convex** $\iff f''(x) \ge 0$ for all $x \in I$.
  - $f''(x) > 0$ for all $x \in I \implies$ $f$ is **strictly convex** (converse almost holds: $x^4$ is strictly convex even though $f''(0) = 0$).
  - $f''(x) \ge \mu > 0$ for all $x \in I \implies$ $f$ is **$\mu$-strongly convex** (guarantees a unique global minimum and fast linear convergence of gradient descent).
- **First-Order Characterization** (for differentiable $f$):
  $$f \text{ is convex} \iff f(y) \ge f(x) + f'(x)(y - x) \quad \forall x, y \in I$$
  *(The tangent line always lies below the curve!)*
- **Jensen's Inequality** (for convex $f$ and random variable $X$):
  $$f(\mathbb{E}[X]) \le \mathbb{E}[f(X)]$$

### 7. Iterative Single-Variable Optimization (DA)
When $f'(x) = 0$ cannot be solved in closed form, we use iterative algorithms:
1. **Gradient Descent**:
   $$x_{k+1} = x_k - \eta f'(x_k)$$
   where $\eta > 0$ is the **learning rate (step size)**.
   - Why minus? Because $f'(x_k)$ points in the direction of steepest *increase*, so $-f'(x_k)$ points in the direction of steepest *decrease*.
   - **Stability Bound (for $L$-smooth functions where $|f''(x)| \le L$)**: Gradient descent decreases $f$ monotonically if $0 < \eta < \frac{2}{L}$, with optimal step size $\eta^* = \frac{1}{L}$. If $\eta > \frac{2}{L}$, it **diverges** (oscillates with growing amplitude)!
2. **Newton's Method (for Optimization)**:
   $$x_{k+1} = x_k - \frac{f'(x_k)}{f''(x_k)}$$
   - Derived by setting the derivative of the degree-2 Taylor polynomial to zero.
   - Converges **quadratically** near a strict local minimum ($f''(x^*) > 0$), but fails if $f''(x_k) = 0$ and can move toward a *maximum* if $f''(x_k) < 0$.

---

## D. Mathematical Treatment

### 1. Proof of Fermat's Theorem on Interior Extrema
**Theorem**: If $f$ has a local minimum (or maximum) at an interior point $c \in (a, b)$ and $f'(c)$ exists, then $f'(c) = 0$.

**Proof** (for local minimum):
Since $c$ is a local minimum, for small $h$: $f(c + h) \ge f(c)$, so $f(c + h) - f(c) \ge 0$.
- For $h > 0$: $\frac{f(c + h) - f(c)}{h} \ge 0$. Taking $h \to 0^+$ gives $\text{RHD} = f'_+(c) \ge 0$.
- For $h < 0$: $\frac{f(c + h) - f(c)}{h} \le 0$ (dividing non-negative by negative). Taking $h \to 0^-$ gives $\text{LHD} = f'_-(c) \le 0$.
Since $f'(c)$ exists, $\text{LHD} = \text{RHD} = f'(c)$. Thus $0 \le f'(c) \le 0 \implies f'(c) = 0$. $\blacksquare$

### 2. Derivation of the Second & Higher-Order Derivative Tests via Taylor's Theorem
Expand $f(c + h)$ around a stationary point $c$ (where $f'(c) = 0$) using Taylor's theorem:
$$f(c + h) - f(c) = \underbrace{f'(c)}_{=0}h + \frac{f''(c)}{2!}h^2 + \frac{f'''(c)}{3!}h^3 + \cdots + \frac{f^{(n)}(c)}{n!}h^n + O(h^{n+1})$$
- If $f''(c) \neq 0$: For small $h$, the sign of $f(c + h) - f(c)$ is dominated by $\frac{f''(c)}{2}h^2$. Since $h^2 > 0$ for all $h \neq 0$:
  - $f''(c) > 0 \implies f(c+h) > f(c)$ (local minimum).
  - $f''(c) < 0 \implies f(c+h) < f(c)$ (local maximum).
- In general, if $f'(c) = \cdots = f^{(n-1)}(c) = 0$ and $f^{(n)}(c) \neq 0$:
  $$f(c + h) - f(c) \approx \frac{f^{(n)}(c)}{n!} h^n$$
  - If $n$ is **even**, $h^n > 0$ for both $h > 0$ and $h < 0$, so the sign matches $f^{(n)}(c)$ (min if $>0$, max if $<0$).
  - If $n$ is **odd**, $h^n$ changes sign between $h > 0$ and $h < 0$, so $f(c+h) - f(c)$ changes sign $\implies$ **inflection point**.

### 3. Derivation of the Gradient Descent Step-Size Bound ($0 < \eta < \frac{2}{L}$)
Suppose $f$ is $L$-smooth: $|f''(x)| \le L$ everywhere. By Taylor's theorem with Lagrange remainder for step $x_{k+1} = x_k - \eta f'(x_k)$ (so $\Delta x = -\eta f'(x_k)$):
$$f(x_{k+1}) = f(x_k) + f'(x_k)(-\eta f'(x_k)) + \frac{1}{2}f''(c)(-\eta f'(x_k))^2$$
Using $f''(c) \le L$:
$$f(x_{k+1}) \le f(x_k) - \eta [f'(x_k)]^2 + \frac{L \eta^2}{2} [f'(x_k)]^2 = f(x_k) - \eta \left(1 - \frac{L\eta}{2}\right) [f'(x_k)]^2$$
For guaranteed decrease whenever $f'(x_k) \neq 0$, we need $\eta \left(1 - \frac{L\eta}{2}\right) > 0 \iff 0 < \eta < \frac{2}{L}$.
Maximizing $\eta(1 - L\eta/2)$ w.r.t. $\eta$ gives $1 - L\eta = 0 \implies \eta^* = \frac{1}{L}$, yielding $f(x_{k+1}) \le f(x_k) - \frac{1}{2L}[f'(x_k)]^2$.

---

## E. Worked Examples

### Example 1 (Beginner): Absolute Extrema on a Closed Interval
Find the absolute maximum and absolute minimum of $f(x) = 2x^3 - 9x^2 + 12x + 1$ on $[0, 3]$.

**Solution**:
1. Differentiate: $f'(x) = 6x^2 - 18x + 12 = 6(x^2 - 3x + 2) = 6(x - 1)(x - 2)$.
2. Critical points in $(0, 3)$: $x = 1$ and $x = 2$.
3. Evaluate $f$ at critical points and endpoints:
   - $f(0) = 1$
   - $f(1) = 2(1) - 9(1) + 12(1) + 1 = 6$
   - $f(2) = 2(8) - 9(4) + 12(2) + 1 = 16 - 36 + 24 + 1 = 5$
   - $f(3) = 2(27) - 9(9) + 12(3) + 1 = 54 - 81 + 36 + 1 = 10$
4. **Global Minimum** $= 1$ (at $x = 0$); **Global Maximum** $= 10$ (at $x = 3$).
*(Notice that $x=1$ is a local max and $x=2$ is a local min, yet neither is the global extremum on $[0,3]$!)*

### Example 2 (Intermediate): Higher-Order Derivative Test
Classify the stationary point $x = 2$ of $f(x) = (x - 2)^4 + 5$.

**Solution**:
- $f'(x) = 4(x - 2)^3 \implies f'(2) = 0$.
- $f''(x) = 12(x - 2)^2 \implies f''(2) = 0$ (Second Derivative Test is inconclusive!).
- $f'''(x) = 24(x - 2) \implies f'''(2) = 0$.
- $f^{(4)}(x) = 24 > 0 \implies f^{(4)}(2) = 24 > 0$.
Since $n = 4$ is **even** and $f^{(4)}(2) > 0$, $x = 2$ is a **local (and global) minimum**, with minimum value $5$.

### Example 3 (DA-Level): Gradient Descent Trace & Stability Bound
Consider minimizing $f(x) = x^2 - 6x + 10$.
1. Find the maximum stable learning rate $\eta$ for gradient descent, and the optimal one-step $\eta^*$.
2. Trace 3 steps of gradient descent starting from $x_0 = 0$ with $\eta = 0.25$.

**Solution**:
1. $f'(x) = 2x - 6$ and $f''(x) = 2$ (constant everywhere, so $L = 2$).
   - Maximum stable step size: $\eta < \frac{2}{L} = \frac{2}{2} = 1$.
   - Optimal step size: $\eta^* = \frac{1}{L} = \frac{1}{2} = 0.5$ (converges in 1 step from any $x_0$!).
2. Trace with $\eta = 0.25$, $x_0 = 0$:
   - Step 1: $f'(0) = -6 \implies x_1 = 0 - 0.25(-6) = 1.5$, $f(1.5) = 3.25$.
   - Step 2: $f'(1.5) = 2(1.5) - 6 = -3 \implies x_2 = 1.5 - 0.25(-3) = 2.25$, $f(2.25) = 1.5625$.
   - Step 3: $f'(2.25) = 4.5 - 6 = -1.5 \implies x_3 = 2.25 - 0.25(-1.5) = 2.625$, $f(2.625) = 1.140625$.
   *(Approaching the true global minimum $x^* = 3, f(3) = 1$.)*

### Example 4 (DA-Level): Newton's Method for Optimization
Perform one step of Newton's method to minimize $f(x) = x^4 + x^2 - 4x$ starting from $x_0 = 1$.

**Solution**:
- $f'(x) = 4x^3 + 2x - 4 \implies f'(1) = 4 + 2 - 4 = 2$.
- $f''(x) = 12x^2 + 2 \implies f''(1) = 12 + 2 = 14$.
- Update: $x_1 = x_0 - \frac{f'(x_0)}{f''(x_0)} = 1 - \frac{2}{14} = \frac{6}{7} \approx 0.8571$.

### Example 5 (GATE-Level / Tricky): Minimizing $x^x$ for $x > 0$
Find the global minimum value of $f(x) = x^x$ on $(0, \infty)$.

**Solution**:
Write $f(x) = e^{x \ln x}$. Since $e^u$ is strictly increasing, minimizing $x^x$ is equivalent to minimizing $g(x) = x \ln x$:
- $g'(x) = \ln x + 1 = 0 \implies \ln x = -1 \implies x = e^{-1} = \frac{1}{e}$.
- $g''(x) = \frac{1}{x} > 0$ for all $x > 0$, so $g$ is **strictly convex** on $(0, \infty)$!
- Hence $x = \frac{1}{e}$ is the unique **global minimum** of $g$ (and of $f$).
- Minimum value: $f(1/e) = \left(\frac{1}{e}\right)^{1/e} = e^{-1/e}$.

---

## F. GATE Problem-Solving

### How Questions Are Framed
- **CS**: Finding global extrema on $[a,b]$; word problems (e.g., rectangle of max area inscribed in a circle/semicircle); finding local extrema of $f(x) = \int_a^x g(t)\,dt$ using the Fundamental Theorem of Calculus ($f'(x) = g(x)$).
- **DA**: Checking convexity/concavity of functions (especially $x\ln x$, $\ln(1 + e^x)$, $e^{ax}$); tracing Gradient Descent or Newton's method iterations; finding the range of learning rates $\eta$ for convergence of GD on a quadratic.

### Mathematically Valid Shortcuts
1. **AM-GM Inequality for Positive Sums/Products**: To minimize $ax + \frac{b}{x}$ ($a, b, x > 0$), AM-GM gives $ax + \frac{b}{x} \ge 2\sqrt{ab}$, with equality when $ax = \frac{b}{x} \implies x = \sqrt{b/a}$. Faster than differentiating!
2. **Monotone Transformation Trick**: To find the *location* $x^*$ of extrema of $f(x) > 0$, maximize/minimize $\ln f(x)$ instead (turns products/powers into sums, e.g., $x^x$ or maximum likelihood!).

### Common Traps
1. **Forgetting Endpoints on $[a, b]$**: A student finds $f'(c) = 0$ and reports $f(c)$ as the global max/min, forgetting that the global extremum often occurs at $x = a$ or $x = b$!
2. **Non-Differentiable Critical Points**: $f(x) = |x - 3| + 2$ has NO point where $f'(x) = 0$, yet it has a global minimum at $x = 3$ (where $f'$ DNE)!
3. **Confusing Newton's Method for Roots vs. Optimization**:
   - Root-finding ($f(x)=0$): $x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}$.
   - Optimization ($f'(x)=0$): $x_{k+1} = x_k - \frac{f'(x_k)}{f''(x_k)}$.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — NAT, 1 Mark]
What is the minimum value of $f(x) = x + \frac{4}{x}$ for $x > 0$?

**Solution**:
By AM-GM (or setting $f'(x) = 1 - \frac{4}{x^2} = 0 \implies x = 2$ since $x > 0$):
$f(2) = 2 + \frac{4}{2} = 4$. Since $f''(2) = \frac{8}{2^3} = 1 > 0$, this is the global minimum on $(0, \infty)$.
- **Correct Answer**: `4`

### Q2. [ORIGINAL PRACTICE — MCQ, 2 Marks]
Consider the function $f(x) = 3x^4 - 4x^3 - 12x^2 + 5$ on $\mathbb{R}$. Which of the following statements is TRUE?
- (A) $x = 0$ is a local minimum and $x = 2$ is a local maximum.
- (B) $x = 0$ is a local maximum and $x = -1, 2$ are local minima.
- (C) $x = 0$ is an inflection point.
- (D) $f(x)$ has a global maximum on $\mathbb{R}$.

**Solution**:
$f'(x) = 12x^3 - 12x^2 - 24x = 12x(x^2 - x - 2) = 12x(x - 2)(x + 1)$.
Critical points: $x = -1, 0, 2$.
$f''(x) = 36x^2 - 24x - 24 = 12(3x^2 - 2x - 2)$:
- $f''(-1) = 12(3 + 2 - 2) = 36 > 0 \implies$ local minimum.
- $f''(0) = -24 < 0 \implies$ local maximum.
- $f''(2) = 12(12 - 4 - 2) = 72 > 0 \implies$ local minimum.
- **Correct Answer**: **(B)**
- *Why distractors are wrong*: (A) reverses max and min; (C) confuses $f'(0)=0$ with an inflection point; (D) is false because $\lim_{x \to \pm\infty} f(x) = +\infty$.

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following functions are **strictly convex** on $(0, \infty)$?
- (A) $f(x) = x \ln x$
- (B) $f(x) = -\ln x$
- (C) $f(x) = \sqrt{x}$
- (D) $f(x) = e^{2x}$

**Solution**:
Check $f''(x) > 0$ on $(0, \infty)$:
- (A) $f'(x) = \ln x + 1$, $f''(x) = \frac{1}{x} > 0 \implies$ **strictly convex**.
- (B) $f'(x) = -\frac{1}{x}$, $f''(x) = \frac{1}{x^2} > 0 \implies$ **strictly convex**.
- (C) $f'(x) = \frac{1}{2\sqrt{x}}$, $f''(x) = -\frac{1}{4x^{3/2}} < 0 \implies$ strictly *concave*.
- (D) $f'(x) = 2e^{2x}$, $f''(x) = 4e^{2x} > 0 \implies$ **strictly convex**.
- **Correct Answers**: **(A), (B), (D)**

### Q4. [ORIGINAL PRACTICE — NAT, 2 Marks]
Gradient descent is applied to minimize $f(x) = 2x^2 - 8x + 5$ starting at $x_0 = 0$. What is the **largest** value of $\eta$ (strict upper bound) for which gradient descent is guaranteed to converge to the global minimum?

**Solution**:
$f'(x) = 4x - 8$, $f''(x) = 4$, so $L = 4$.
Gradient descent converges for $0 < \eta < \frac{2}{L} = \frac{2}{4} = 0.5$.
- **Correct Answer**: `0.5`

### Q5. [ORIGINAL PRACTICE — MCQ, 1 Mark]
How many inflection points does $f(x) = x^4 - 6x^2 + 4x + 1$ have?
- (A) $0$
- (B) $1$
- (C) $2$
- (D) $3$

**Solution**:
$f'(x) = 4x^3 - 12x + 4$, $f''(x) = 12x^2 - 12 = 12(x - 1)(x + 1)$.
$f''(x) = 0$ at $x = -1$ and $x = 1$. Since these are simple roots of $f''$, $f''(x)$ changes sign at both $x = -1$ ($+$ to $-$) and $x = 1$ ($-$ to $+$).
Thus there are $2$ inflection points.
- **Correct Answer**: **(C)**
- *Why distractors are wrong*: (D) $3$ counts the degree of $f'$ or roots of $f'=0$ instead of $f''=0$.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q55` | CS 2024 | NAT (2M) | Amdahl's Law with Parallelization Overhead | `3 to 3` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2026-Q46` | CS 2026 | MSQ (2M) | Local Extrema & Differentiability of Piecewise Quadratic | `A;C;D` | `PYQ_DATABASE/CS/CS_2026.md` |
| `DA-2025-Q34` | DA 2025 | NAT (1M) | Ordinary Least Squares (1D Linear Regression) | `0.285 to 0.287` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q49` | DA 2025 | MSQ (2M) | Single-Variable Optimization on Closed Interval | `C;D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q51` | DA 2025 | MSQ (2M) | Strict Convexity (f''(x) > 0) & Local/Global Minima | `B;C;D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q27` | DA 2026 | MSQ (1M) | Cubic Function Roots, Maxima & Minima | `B;D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q29` | DA 2026 | NAT (1M) | Stochastic Gradient Descent Parameter Update | `8.90 to 9.10` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Fermat's Theorem**: Interior extremum + differentiable $\implies f'(c) = 0$.
- **Critical Points**: Interior points where $f'(c) = 0$ or $f'(c)$ DNE.
- **Second Derivative Test**: At $f'(c) = 0$: $f''(c) > 0 \implies$ local min; $f''(c) < 0 \implies$ local max; $f''(c) = 0 \implies$ inconclusive (use sign change of $f'$ or higher-order derivatives).
- **Closed Interval $[a, b]$**: Compare $f$ at all critical points in $(a,b)$ AND endpoints $a, b$.
- **Convexity**: $f''(x) \ge 0 \iff$ convex; $f''(x) > 0 \implies$ strictly convex; local min $=$ global min.
- **Gradient Descent**: $x_{k+1} = x_k - \eta f'(x_k)$; converges for $L$-smooth $f$ when $0 < \eta < 2/L$; optimal $\eta^* = 1/L$.
- **Newton's Method (Opt.)**: $x_{k+1} = x_k - \frac{f'(x_k)}{f''(x_k)}$.

### Quick Recall Questions
1. *If $f'(c) = 0$ and $f''(c) = 0$, must $c$ be an inflection point?* **No** (e.g., $x^4$ at $0$ is a local min).
2. *Can a non-constant convex function on $\mathbb{R}$ have two distinct local minima with different function values?* **No** (every local minimum of a convex function is a global minimum).
3. *What happens to gradient descent on $f(x) = \frac{1}{2}Lx^2$ if $\eta = \frac{2}{L}$?* **$x_{k+1} = -x_k$ (oscillates forever without converging).**

---

## J. Mastery Test

**Instructions**: 5 questions | Time: 15 minutes | Total Marks: 8 | Negative marking: $-1/3$ for 1-mark MCQ, $-2/3$ for 2-mark MCQ; no negative marking for NAT/MSQ.

1. **[1 Mark, MCQ]** The absolute maximum value of $f(x) = x^3 - 3x + 2$ on $[0, 2]$ is:
   - (A) $0$ $\quad$ (B) $2$ $\quad$ (C) $4$ $\quad$ (D) $6$

2. **[1 Mark, MCQ]** If $f''(x) > 0$ for all $x \in \mathbb{R}$, then $f$ can have:
   - (A) At most one local minimum and no local maxima
   - (B) One local minimum and one local maximum
   - (C) Two distinct local minima
   - (D) Infinitely many inflection points

3. **[2 Marks, NAT]** Starting at $x_0 = 2$, perform 2 iterations of gradient descent with learning rate $\eta = 0.25$ on $f(x) = x^2 - 2x + 3$. Enter the value of $x_2$.

4. **[2 Marks, NAT]** Let $f(x) = |x^2 - 4x + 3|$. At how many points in $\mathbb{R}$ does $f$ attain a local minimum?

5. **[2 Marks, MSQ]** Which of the following statements are TRUE for $f(x) = (x - 1)^3 + 2$?
   - (A) $f'(1) = 0$
   - (B) $x = 1$ is a local minimum
   - (C) $x = 1$ is an inflection point
   - (D) $f$ is strictly increasing on $\mathbb{R}$

### Answer Key & Step-by-Step Solutions
1. **(C) $4$**: $f'(x) = 3x^2 - 3 = 0 \implies x = 1 \in [0,2]$. Values: $f(0) = 2$, $f(1) = 0$, $f(2) = 8 - 6 + 2 = 4$. Max is $4$.
2. **(A)**: $f''(x) > 0 \implies f$ is strictly convex $\implies f'$ is strictly increasing, so $f'(x) = 0$ has at most one solution (a unique global minimum, no local maxima, no inflection points).
3. **`1.25`**: $f'(x) = 2x - 2$.
   - $x_1 = 2 - 0.25(2(2) - 2) = 2 - 0.5 = 1.5$.
   - $x_2 = 1.5 - 0.25(2(1.5) - 2) = 1.5 - 0.25(1) = 1.25$.
4. **`2`**: $x^2 - 4x + 3 = (x - 1)(x - 3)$. Since $f(x) \ge 0$ everywhere and $f(1) = f(3) = 0$, both $x = 1$ and $x = 3$ are local (and global) minima! (At $x = 2$, $f(2) = 1$ is a local maximum.) Total = $2$.
5. **(A), (C), (D)**: $f'(x) = 3(x-1)^2 \ge 0$ everywhere, and $= 0$ only at $x=1$, so $f$ is strictly increasing on $\mathbb{R}$ (thus no local extrema). $f''(x) = 6(x-1)$ changes sign at $x=1$, so $x=1$ is an inflection point.

**Mastery Criteria**: Score $\ge 6.5 / 8$ ($\ge 80\%$) without notes.
