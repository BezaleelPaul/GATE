# Mean Value Theorems and Taylor Series

- **Syllabus IDs**: `CS-EM-CA-002`, `DA-CO-002`
- **Paper(s)**: Shared (`CS` + `DA`)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`CS-EM-CA-002`)**: *"1. Engineering Mathematics - Calculus: Limits, continuity and differentiability, Maxima and minima, Mean value theorem, Integration."*
- **GATE DA (`DA-CO-002`)**: *"3. Calculus and Optimization: Functions of a single variable, limit, continuity and differentiability, Taylor series, maxima and minima, optimization involving a single variable."*

### Unique Syllabus IDs
- `CS-EM-CA-002` — Mean Value Theorems & Taylor Series
- `DA-CO-002` — Taylor Series & Approximations

### Prerequisites
- [`01_Limits_Continuity_Differentiability.md`](01_Limits_Continuity_Differentiability.md) (`CS-EM-CA-001`, `DA-CO-001`): Continuity on $[a,b]$, differentiability on $(a,b)$, Extreme Value Theorem (EVT), higher-order derivatives.

### Related CS vs DA Topics (Depth & Style Distinction)
| Aspect | GATE CS Emphasis (`CS-EM-CA-002`) | GATE DA Emphasis (`DA-CO-002`) |
|---|---|---|
| **Core Focus** | Rolle's Theorem, Lagrange's Mean Value Theorem (LMVT), Cauchy's Mean Value Theorem (CMVT); using Taylor/Maclaurin expansions as a fast tool for limits. | Taylor & Maclaurin series as local polynomial approximations ($P_n(x)$), Lagrange remainder / error bounds, quadratic approximation in Newton's method, and descent lemma in gradient descent. |
| **Typical Question Style** | Finding $c \in (a,b)$ satisfying Rolle's/LMVT; checking which hypothesis fails; bounding $f(b) - f(a)$ given bounds on $f'(x)$; proving root existence. | Computing specific Taylor coefficients $a_k = \frac{f^{(k)}(x_0)}{k!}$; approximating $f(x_0 + h)$; bounding truncation error $\|R_n(x)\|$; deriving quadratic models of loss functions. |
| **Downstream Links** | `CS-EM-CA-003` (Maxima/Minima), Numerical Methods (error analysis). | `DA-CO-003` (Single-Variable Optimization), Convexity & $L$-smoothness, Newton-Raphson & Gradient Descent. |

---

## B. Fundamentals

### 1. Why Do Mean Value Theorems Exist?
Suppose you drive 120 km along a highway in 2 hours. Your **average velocity** is $60\text{ km/h}$. Can you claim that at *some* instant during the trip, your speedometer read *exactly* $60\text{ km/h}$?
Yes—assuming your position $s(t)$ is continuous (no teleportation) and differentiable (no instantaneous infinite acceleration).

**Mean Value Theorems (MVTs)** bridge **global average change** over an interval $[a, b]$ with **local instantaneous change** at some interior point $c \in (a, b)$. They are the theoretical backbone of calculus: they prove why $f'(x) > 0 \implies f$ is increasing, why $f'(x) = 0 \implies f$ is constant, and why Taylor's remainder formula works.

### 2. Rolle's Theorem: The Flat-Top Intuition
If you start at height $f(a)$ and end at the *exact same height* $f(b) = f(a)$ without any jumps or sharp corners, then somewhere in between you must either stay flat or turn around—at which point your tangent slope is **zero**.

- **Formal Statement**: Let $f: [a, b] \to \mathbb{R}$ satisfy:
  1. $f$ is **continuous** on the closed interval $[a, b]$,
  2. $f$ is **differentiable** on the open interval $(a, b)$,
  3. $f(a) = f(b)$.
  Then there exists at least one $c \in (a, b)$ such that $f'(c) = 0$.

```
  f(x) ^
       |       .---.   <-- tangent slope f'(c) = 0
  f(a) +------/-----\------ f(b) = f(a)
       |     a   c   b
       +---------------------> x
```

### 3. Lagrange's Mean Value Theorem (LMVT): The Tilted Rolle's Theorem
What if $f(a) \neq f(b)$? Simply tilt the picture! The straight line connecting $(a, f(a))$ and $(b, f(b))$ has **secant slope** $\frac{f(b) - f(a)}{b - a}$. LMVT guarantees at least one interior point $c \in (a, b)$ where the tangent line is **parallel** to this secant line:
$$f'(c) = \frac{f(b) - f(a)}{b - a}$$

```
  f(x) ^              *(b, f(b))
       |            .´/
       |         c * /  <-- tangent parallel to secant
       |          / /
       |  *(a,f(a))/
       +---------------------> x
```

### 4. Why Do Taylor Series Exist?
Computers and optimization algorithms cannot easily manipulate $\sin x$, $e^x$, or a complex neural-network loss $\mathcal{L}(w)$ globally. However, near a point $x_0$, smooth functions look like **polynomials**:
- **Degree 0** (constant): $f(x) \approx f(x_0)$
- **Degree 1** (tangent line): $f(x) \approx f(x_0) + f'(x_0)(x - x_0)$ — *used by Gradient Descent!*
- **Degree 2** (best-fitting parabola): $f(x) \approx f(x_0) + f'(x_0)(x - x_0) + \frac{f''(x_0)}{2!}(x - x_0)^2$ — *used by Newton's Method!*

A **Taylor series** extends this idea to infinite degree, matching *all* derivatives of $f$ at $x_0$. When $x_0 = 0$, it is called a **Maclaurin series**.

---

## C. Complete Conceptual Coverage

### 1. The Three Mean Value Theorems Compared
| Theorem | Hypotheses on $[a, b]$ | Conclusion: $\exists c \in (a, b)$ such that |
|---|---|---|
| **Rolle's Theorem** | Continuous on $[a,b]$, differentiable on $(a,b)$, $f(a) = f(b)$ | $f'(c) = 0$ |
| **Lagrange's MVT (LMVT)** | Continuous on $[a,b]$, differentiable on $(a,b)$ | $f'(c) = \frac{f(b) - f(a)}{b - a}$ |
| **Cauchy's MVT (CMVT)** | $f, g$ continuous on $[a,b]$, differentiable on $(a,b)$, $g'(x) \neq 0$ on $(a,b)$ | $\frac{f'(c)}{g'(c)} = \frac{f(b) - f(a)}{g(b) - g(a)}$ |

- **Note on Hierarchy**: Rolle's $\implies$ LMVT $\implies$ CMVT, and conversely CMVT with $g(x) = x$ gives LMVT, and LMVT with $f(a) = f(b)$ gives Rolle's.
- **Why ALL hypotheses matter**:
  - Failure of continuity at an endpoint: $f(x) = x$ for $x \in [0, 1)$, $f(1) = 0$. Here $f(0) = f(1) = 0$, $f$ is differentiable on $(0,1)$, yet $f'(c) = 1 \neq 0$ everywhere!
  - Failure of differentiability at a single interior point: $f(x) = |x|$ on $[-1, 1]$. Continuous on $[-1,1]$, $f(-1) = f(1) = 1$, yet $f'(x) = \pm 1 \neq 0$ everywhere except $0$ where $f'(0)$ does not exist!

### 2. Key Corollaries of LMVT
1. **Zero Derivative $\implies$ Constant**: If $f'(x) = 0$ for all $x \in (a,b)$ (and $f$ continuous on $[a,b]$), then $f$ is constant on $[a,b]$.
2. **Monotonicity**:
   - $f'(x) > 0$ on $(a,b) \implies f$ is strictly increasing on $[a,b]$.
   - $f'(x) < 0$ on $(a,b) \implies f$ is strictly decreasing on $[a,b]$.
3. **Lipschitz Bound**: If $|f'(x)| \le M$ for all $x \in (a,b)$, then $|f(b) - f(a)| \le M |b - a|$.
   - *Classic example*: $|\sin b - \sin a| \le |b - a|$ because $|\cos c| \le 1$.

### 3. Taylor's Theorem with Remainder
If $f$ is $n+1$ times differentiable on an interval containing $x_0$ and $x$, then:
$$f(x) = \underbrace{\sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!}(x - x_0)^k}_{P_n(x)\text{ (Taylor Polynomial)}} + R_n(x)$$
where the **Lagrange form of the remainder** is:
$$R_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}(x - x_0)^{n+1} \quad \text{for some } c \text{ strictly between } x_0 \text{ and } x$$
- **Error Bound**: If $|f^{(n+1)}(t)| \le M$ for all $t$ between $x_0$ and $x$, then:
  $$|R_n(x)| \le \frac{M}{(n+1)!} |x - x_0|^{n+1}$$

### 4. Essential Maclaurin Series ($x_0 = 0$)
1. $e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots = \sum_{n=0}^\infty \frac{x^n}{n!}, \quad \forall x \in \mathbb{R}$
2. $\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots = \sum_{n=0}^\infty (-1)^n \frac{x^{2n+1}}{(2n+1)!}, \quad \forall x \in \mathbb{R}$
3. $\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots = \sum_{n=0}^\infty (-1)^n \frac{x^{2n}}{(2n)!}, \quad \forall x \in \mathbb{R}$
4. $\frac{1}{1 - x} = 1 + x + x^2 + x^3 + \cdots = \sum_{n=0}^\infty x^n, \quad |x| < 1$
5. $\ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \cdots = \sum_{n=1}^\infty (-1)^{n-1}\frac{x^n}{n}, \quad -1 < x \le 1$
6. $(1 + x)^\alpha = 1 + \alpha x + \frac{\alpha(\alpha - 1)}{2!}x^2 + \frac{\alpha(\alpha - 1)(\alpha - 2)}{3!}x^3 + \cdots, \quad |x| < 1$

### 5. Edge Case: Smooth ($C^\infty$) Does Not Imply Analytic!
Even if all derivatives $f^{(n)}(x_0)$ exist, the Taylor series might converge to something **different** from $f(x)$!
- **Classic example**: $f(x) = e^{-1/x^2}$ for $x \neq 0$, and $f(0) = 0$. One can show $f^{(n)}(0) = 0$ for *every* $n \ge 0$. Thus its Maclaurin series is $0 + 0x + 0x^2 + \cdots = 0$, which equals $f(x)$ **only** at $x = 0$!

---

## D. Mathematical Treatment

### 1. Proof of Lagrange's MVT from Rolle's Theorem
We want to prove $\exists c \in (a,b)$ with $f'(c) = \frac{f(b)-f(a)}{b-a}$.
Define an auxiliary function $h(x)$ equal to the vertical gap between $f(x)$ and the secant line connecting $(a, f(a))$ and $(b, f(b))$:
$$h(x) = f(x) - f(a) - \left(\frac{f(b) - f(a)}{b - a}\right)(x - a)$$
Check the three hypotheses of Rolle's Theorem for $h(x)$ on $[a, b]$:
1. $h$ is continuous on $[a, b]$ (sum of continuous functions).
2. $h$ is differentiable on $(a, b)$ (sum of differentiable functions).
3. $h(a) = f(a) - f(a) - 0 = 0$, and $h(b) = f(b) - f(a) - (f(b) - f(a)) = 0$. So $h(a) = h(b) = 0$.

By Rolle's Theorem, $\exists c \in (a, b)$ such that $h'(c) = 0$. Differentiating $h(x)$:
$$h'(c) = f'(c) - \frac{f(b) - f(a)}{b - a} = 0 \implies f'(c) = \frac{f(b) - f(a)}{b - a} \quad \blacksquare$$

### 2. Derivation of the Taylor Polynomial Coefficients
Suppose $f(x)$ can be written as a power series around $x_0$:
$$f(x) = a_0 + a_1(x - x_0) + a_2(x - x_0)^2 + a_3(x - x_0)^3 + \cdots + a_k(x - x_0)^k + \cdots$$
- Plug in $x = x_0$: all $(x - x_0)^k$ ($k \ge 1$) vanish, leaving $f(x_0) = a_0$.
- Differentiate once and plug in $x = x_0$:
  $$f'(x) = a_1 + 2a_2(x - x_0) + 3a_3(x - x_0)^2 + \cdots \implies f'(x_0) = a_1$$
- Differentiate $k$ times: the $k$-th derivative of $(x - x_0)^k$ is $k!$, lower powers vanish, and higher powers still contain $(x - x_0)$ factors that vanish at $x = x_0$:
  $$f^{(k)}(x_0) = k! \, a_k \implies a_k = \frac{f^{(k)}(x_0)}{k!}$$

### 3. DA Connection: Second-Order Taylor Expansion & Optimization
For a twice-differentiable loss function $f: \mathbb{R} \to \mathbb{R}$, Taylor's theorem around current iterate $x_k$ with step $x = x_k + \Delta x$ gives:
$$f(x_k + \Delta x) = f(x_k) + f'(x_k)\Delta x + \frac{1}{2}f''(c)(\Delta x)^2$$
- **Gradient Descent**: Ignore the quadratic curvature term (or bound $f''(c) \le L$, called $L$-smoothness) and minimize the linear-plus-regularization upper bound:
  $$f(x_k + \Delta x) \le f(x_k) + f'(x_k)\Delta x + \frac{L}{2}(\Delta x)^2$$
  Setting the derivative w.r.t. $\Delta x$ to $0$ gives $\Delta x = -\frac{1}{L}f'(x_k)$ (step size $\eta = 1/L$)!
- **Newton's Method**: Approximate $f''(c) \approx f''(x_k)$ and minimize the quadratic model $f(x_k) + f'(x_k)\Delta x + \frac{1}{2}f''(x_k)(\Delta x)^2$:
  $$f'(x_k) + f''(x_k)\Delta x = 0 \implies \Delta x = -\frac{f'(x_k)}{f''(x_k)}$$

### 4. Common Mistakes
1. **Using $c = \frac{a+b}{2}$ in LMVT**: $c$ is only *guaranteed to exist* in $(a,b)$; it is the midpoint only for quadratic polynomials!
2. **Applying Cauchy's MVT as $\frac{f'(c_1)}{g'(c_2)}$**: It MUST be the **same** point $c$ in both numerator and denominator!
3. **Forgetting $k!$ in Taylor coefficients**: The coefficient of $(x-x_0)^k$ is $\frac{f^{(k)}(x_0)}{k!}$, not $f^{(k)}(x_0)$.

---

## E. Worked Examples

### Example 1 (Beginner): Rolle's Theorem Verification
Verify Rolle's Theorem for $f(x) = x^3 - 3x$ on $[0, \sqrt{3}]$, and find $c$.

**Solution**:
1. $f$ is a polynomial, so it is continuous on $[0, \sqrt{3}]$ and differentiable on $(0, \sqrt{3})$.
2. $f(0) = 0$ and $f(\sqrt{3}) = (\sqrt{3})^3 - 3\sqrt{3} = 3\sqrt{3} - 3\sqrt{3} = 0$. So $f(0) = f(\sqrt{3})$.
3. By Rolle's Theorem, $\exists c \in (0, \sqrt{3})$ with $f'(c) = 0$.
   $$f'(x) = 3x^2 - 3 = 0 \implies x^2 = 1 \implies x = \pm 1$$
   Only $c = 1$ lies in $(0, \sqrt{3}) \approx (0, 1.732)$. Thus $c = 1$.

### Example 2 (Intermediate): Cauchy's MVT
Find $c \in (1, 2)$ satisfying Cauchy's Mean Value Theorem for $f(x) = x^2$ and $g(x) = x^3$ on $[1, 2]$.

**Solution**:
Both $f, g$ are continuous on $[1,2]$, differentiable on $(1,2)$, and $g'(x) = 3x^2 \neq 0$ on $(1,2)$.
By CMVT:
$$\frac{f'(c)}{g'(c)} = \frac{f(2) - f(1)}{g(2) - g(1)} \implies \frac{2c}{3c^2} = \frac{4 - 1}{8 - 1} = \frac{3}{7}$$
Simplifying $\frac{2}{3c} = \frac{3}{7} \implies 9c = 14 \implies c = \frac{14}{9} \approx 1.556 \in (1, 2)$.

### Example 3 (GATE-Level): Taylor Series of a Product & Limit Evaluation
Find the Maclaurin series of $f(x) = e^x \cos x$ up to the $x^4$ term, and use Taylor series to evaluate $\lim_{x \to 0} \frac{e^x - 1 - x - x^2/2}{x - \sin x}$.

**Solution**:
1. **Series of $e^x \cos x$**: Multiply the known Maclaurin series up to $x^4$:
   $$e^x = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24} + \cdots, \qquad \cos x = 1 - \frac{x^2}{2} + \frac{x^4}{24} - \cdots$$
   Collecting terms by degree:
   - $x^0$: $1 \cdot 1 = 1$
   - $x^1$: $x \cdot 1 = x$
   - $x^2$: $\left(\frac{1}{2} - \frac{1}{2}\right)x^2 = 0$
   - $x^3$: $\left(\frac{1}{6} - \frac{1}{2}\right)x^3 = -\frac{1}{3}x^3$
   - $x^4$: $\left(\frac{1}{24} - \frac{1}{4} + \frac{1}{24}\right)x^4 = -\frac{1}{6}x^4$
   So $e^x \cos x = 1 + x - \frac{x^3}{3} - \frac{x^4}{6} + O(x^5)$.

2. **Limit Evaluation**:
   - Numerator: $e^x - 1 - x - \frac{x^2}{2} = \frac{x^3}{6} + O(x^4)$.
   - Denominator: $x - \sin x = x - \left(x - \frac{x^3}{6} + O(x^5)\right) = \frac{x^3}{6} + O(x^5)$.
   - Ratio: $\lim_{x \to 0} \frac{x^3/6 + O(x^4)}{x^3/6 + O(x^5)} = 1$.

### Example 4 (DA-Level): Taylor Approximation & Lagrange Remainder Bound
Approximate $e^{0.1}$ using the degree-2 Maclaurin polynomial $P_2(x)$ of $e^x$, and find an upper bound on the error $|e^{0.1} - P_2(0.1)|$ (using $e^{0.1} < 1.11$).

**Solution**:
- $P_2(x) = 1 + x + \frac{x^2}{2}$, so $P_2(0.1) = 1 + 0.1 + \frac{0.01}{2} = 1.105$.
- By Taylor's Remainder Theorem, $R_2(0.1) = \frac{f'''(c)}{3!}(0.1)^3 = \frac{e^c}{6}(0.001)$ for some $c \in (0, 0.1)$.
- Since $e^x$ is increasing, $e^c < e^{0.1} < 1.11$.
- Error bound: $|R_2(0.1)| < \frac{1.11 \times 0.001}{6} = 0.000185 = 1.85 \times 10^{-4}$.
*(Exact value $e^{0.1} \approx 1.105171$, actual error $\approx 1.709 \times 10^{-4} < 1.85 \times 10^{-4}$.)*

### Example 5 (Tricky): Proving Inequalities with LMVT
Suppose $f$ is differentiable on $\mathbb{R}$ with $f(0) = 2$ and $1 \le f'(x) \le 4$ for all $x$. What is the range of possible values for $f(3)$?

**Solution**:
By LMVT on $[0, 3]$, $\exists c \in (0, 3)$ such that:
$$\frac{f(3) - f(0)}{3 - 0} = f'(c) \implies f(3) = f(0) + 3 f'(c) = 2 + 3 f'(c)$$
Since $1 \le f'(c) \le 4$, we get $2 + 3(1) \le f(3) \le 2 + 3(4)$, i.e., $5 \le f(3) \le 14$.

---

## F. GATE Problem-Solving

### How Questions Are Framed
- **CS**: Testing whether Rolle's/LMVT applies to a given function (watch out for $|x|$, $x^{2/3}$, or $1/x$ on intervals containing $0$!); finding $c$; using LMVT to bound $f(b)$ from $f(a)$ and $f'(x)$; proving a polynomial has at most $k$ roots (if $f$ has $m$ roots, Rolle's implies $f'$ has at least $m-1$ roots).
- **DA**: Computing Taylor series of composite functions (like $\ln(1+x^2)$ or $\frac{1}{(1-x)^2}$) by substituting or differentiating known series; finding truncation error bounds; quadratic approximation of a function at a point.

### Mathematically Valid Shortcuts
1. **Differentiating/Integrating Known Series**: Instead of computing $n$ derivatives of $\frac{1}{(1-x)^2}$, just differentiate $\frac{1}{1-x} = \sum_{n=0}^\infty x^n$ term-by-term:
   $$\frac{1}{(1-x)^2} = \sum_{n=1}^\infty n x^{n-1} = 1 + 2x + 3x^2 + 4x^3 + \cdots$$
2. **Root Counting via Rolle's Theorem**: If $f'(x) = 0$ has $k$ real roots, then $f(x) = 0$ can have **at most $k + 1$** real roots.

### Common Traps
1. **Interval Endpoint Trap**: For $f(x) = \sqrt{x}$ on $[0, 1]$, $f$ is continuous on $[0,1]$ and differentiable on $(0,1)$ (even though $f'(0)$ does not exist!). LMVT **still applies** because differentiability is only required on the *open* interval $(a, b)$.
2. **Radius of Convergence Trap**: $\frac{1}{1-x} = \sum x^n$ is valid **only** for $|x| < 1$. Plugging in $x = 2$ gives $1 + 2 + 4 + \cdots = -1$, which is nonsense.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
For $f(x) = x^2 - 4x + 5$ on $[1, 4]$, the value of $c \in (1, 4)$ guaranteed by Lagrange's Mean Value Theorem is:
- (A) $2.0$
- (B) $2.5$
- (C) $3.0$
- (D) $1.5$

**Solution**:
$f(1) = 1 - 4 + 5 = 2$, $f(4) = 16 - 16 + 5 = 5$.
Secant slope $= \frac{5 - 2}{4 - 1} = 1$.
$f'(c) = 2c - 4 = 1 \implies 2c = 5 \implies c = 2.5$.
- **Correct Answer**: **(B)**
- *Why distractors are wrong*: (A) $2.0$ is where $f'(x) = 0$ (the vertex), not where $f'(x) = 1$. (C) and (D) arise from arithmetic errors in $f(4) - f(1)$.

### Q2. [ORIGINAL PRACTICE — NAT, 2 Marks]
In the Maclaurin series expansion of $f(x) = \sqrt{1 + x}$, what is the coefficient of $x^2$? (Enter as a decimal, e.g., `-0.125`.)

**Solution**:
Using the binomial series $(1 + x)^\alpha = 1 + \alpha x + \frac{\alpha(\alpha - 1)}{2!} x^2 + \cdots$ with $\alpha = \frac{1}{2}$:
$$\text{Coefficient of } x^2 = \frac{\frac{1}{2}\left(\frac{1}{2} - 1\right)}{2} = \frac{\frac{1}{2}\left(-\frac{1}{2}\right)}{2} = -\frac{1}{8} = -0.125$$
- **Correct Answer**: `-0.125`

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following functions satisfy ALL hypotheses of Rolle's Theorem on the given interval?
- (A) $f(x) = |x - 2|$ on $[0, 4]$
- (B) $f(x) = x(x - 2)^2$ on $[0, 2]$
- (C) $f(x) = \sin x$ on $[0, \pi]$
- (D) $f(x) = \frac{1}{x^2 - 1}$ on $[-2, 2]$

**Solution**:
- (A) $f(0) = 2 = f(4)$, continuous on $[0,4]$, but **not differentiable** at $x = 2 \in (0,4)$. Fails.
- (B) Polynomial $\implies$ continuous on $[0,2]$, differentiable on $(0,2)$, and $f(0) = 0 = f(2)$. Satisfies all hypotheses!
- (C) $\sin x$ is continuous and differentiable everywhere, and $\sin 0 = 0 = \sin \pi$. Satisfies all hypotheses!
- (D) Discontinuous at $x = \pm 1 \in (-2, 2)$. Fails.
- **Correct Answers**: **(B), (C)**

### Q4. [ORIGINAL PRACTICE — NAT, 2 Marks]
Let $f$ be differentiable on $\mathbb{R}$ with $f(1) = 3$ and $f'(x) \le 5$ for all $x \in \mathbb{R}$. What is the maximum possible value of $f(4)$?

**Solution**:
By LMVT on $[1, 4]$, $\exists c \in (1, 4)$ such that $f(4) - f(1) = f'(c)(4 - 1) = 3 f'(c)$.
Since $f'(c) \le 5$, $f(4) \le 3 + 3(5) = 18$.
- **Correct Answer**: `18`

### Q5. [ORIGINAL PRACTICE — MCQ, 1 Mark]
What is the coefficient of $x^3$ in the Maclaurin series of $\ln(1 + x)$?
- (A) $-\frac{1}{3}$
- (B) $\frac{1}{3}$
- (C) $-\frac{1}{6}$
- (D) $\frac{1}{6}$

**Solution**:
$\ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \cdots$, so the coefficient of $x^3$ is $+\frac{1}{3}$.
- **Correct Answer**: **(B)**
- *Why distractors are wrong*: (D) $1/6$ confuses $\frac{x^3}{3}$ with $\frac{x^3}{3!}$ (Taylor coefficient has $3!$ in the denominator, but $f'''(0) = 2!$, so $\frac{2!}{3!} = \frac{1}{3}$). (A) $-1/3$ has the wrong sign.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q14` | DA 2025 | MCQ (1M) | Taylor Series & Higher-Order Derivatives | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Rolle's Theorem**: Continuous $[a,b]$, diff $(a,b)$, $f(a)=f(b) \implies \exists c \in (a,b): f'(c)=0$.
- **LMVT**: Continuous $[a,b]$, diff $(a,b) \implies \exists c \in (a,b): f'(c) = \frac{f(b)-f(a)}{b-a}$.
- **CMVT**: $f, g$ cont $[a,b]$, diff $(a,b)$, $g'(x) \neq 0 \implies \frac{f'(c)}{g'(c)} = \frac{f(b)-f(a)}{g(b)-g(a)}$.
- **Taylor Series**: $f(x) = \sum_{k=0}^n \frac{f^{(k)}(x_0)}{k!}(x - x_0)^k + \frac{f^{(n+1)}(c)}{(n+1)!}(x - x_0)^{n+1}$.
- **Key Maclaurin Series**:
  - $e^x = \sum_{n=0}^\infty \frac{x^n}{n!}$
  - $\sin x = x - \frac{x^3}{6} + \frac{x^5}{120} - \cdots$
  - $\cos x = 1 - \frac{x^2}{2} + \frac{x^4}{24} - \cdots$
  - $\ln(1+x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots$ ($-1 < x \le 1$)
  - $(1+x)^\alpha = 1 + \alpha x + \frac{\alpha(\alpha-1)}{2!}x^2 + \cdots$ ($|x| < 1$)

### Quick Recall Questions
1. *Does Rolle's theorem apply to $f(x) = |x|$ on $[-1, 1]$?* **No** (not differentiable at $0$).
2. *What is the degree-2 Taylor approximation of $\cos x$ around $x = 0$?* **$1 - \frac{x^2}{2}$**.
3. *Why is $f'(c) = 0$ guaranteed in Rolle's theorem?* **By EVT on $[a,b]$ + Fermat's theorem at an interior extremum.**

---

## J. Mastery Test

**Instructions**: 5 questions | Time: 15 minutes | Total Marks: 8 | Negative marking: $-1/3$ for 1-mark MCQ, $-2/3$ for 2-mark MCQ; no negative marking for NAT/MSQ.

1. **[1 Mark, MCQ]** Which of the following is the coefficient of $(x - 1)^2$ in the Taylor series of $f(x) = \ln x$ around $x_0 = 1$?
   - (A) $-\frac{1}{2}$ $\quad$ (B) $\frac{1}{2}$ $\quad$ (C) $-1$ $\quad$ (D) $-\frac{1}{4}$

2. **[1 Mark, MCQ]** If $f(x) = x^3 - 6x^2 + 11x - 6$ on $[1, 3]$, how many values of $c \in (1, 3)$ satisfy Rolle's Theorem?
   - (A) $0$ $\quad$ (B) $1$ $\quad$ (C) $2$ $\quad$ (D) $3$

3. **[2 Marks, NAT]** Using the degree-1 Taylor approximation of $f(x) = \sqrt{x}$ around $x_0 = 4$, approximate $\sqrt{4.2}$. (Round to 3 decimal places.)

4. **[2 Marks, NAT]** Evaluate $\lim_{x \to 0} \frac{\cos x - 1 + x^2/2}{x^4}$. (Enter as a decimal rounded to 4 decimal places.)

5. **[2 Marks, MSQ]** Let $f: [0, 2] \to \mathbb{R}$ be continuous on $[0, 2]$ and differentiable on $(0, 2)$, with $f(0) = 1$ and $f(2) = 5$. Which of the following MUST be true?
   - (A) There exists $c \in (0, 2)$ such that $f'(c) = 2$.
   - (B) There exists $c \in (0, 2)$ such that $f(c) = 3$.
   - (C) $f'(x) > 0$ for all $x \in (0, 2)$.
   - (D) $f(1) = 3$.

### Answer Key & Step-by-Step Solutions
1. **(A) $-\frac{1}{2}$**: $f'(x) = 1/x \implies f'(1) = 1$; $f''(x) = -1/x^2 \implies f''(1) = -1$. Coefficient of $(x-1)^2$ is $\frac{f''(1)}{2!} = -\frac{1}{2}$.
2. **(C) $2$**: $f(1) = 0 = f(3)$. $f'(x) = 3x^2 - 12x + 11 = 0 \implies x = \frac{12 \pm \sqrt{144 - 132}}{6} = 2 \pm \frac{1}{\sqrt{3}} \approx 1.423, 2.577$. Both lie in $(1, 3)$!
3. **`2.05`**: $f(4) = 2$, $f'(x) = \frac{1}{2\sqrt{x}} \implies f'(4) = \frac{1}{4} = 0.25$. $P_1(4.2) = 2 + 0.25(0.2) = 2.05$.
4. **`0.0417`**: $\cos x = 1 - \frac{x^2}{2} + \frac{x^4}{24} - \cdots \implies \frac{\cos x - 1 + x^2/2}{x^4} \to \frac{1}{24} \approx 0.041666\dots \to 0.0417$.
5. **(A), (B)**: (A) holds by LMVT ($\frac{5-1}{2-0} = 2$). (B) holds by IVT (since $1 < 3 < 5$). (C) and (D) need not hold (e.g., $f$ can dip down before rising to $5$).

**Mastery Criteria**: Score $\ge 6.5 / 8$ ($\ge 80\%$) without notes before advancing to `03_Maxima_Minima_and_Optimization.md`.
