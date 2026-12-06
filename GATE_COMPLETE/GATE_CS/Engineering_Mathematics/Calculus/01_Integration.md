# Definite & Indefinite Integration

## Metadata
- **Syllabus IDs**: `CS-EM-CA-004`
- **Paper(s)**: CS
- **Sources**: `SRC-001`, `SRC-018`

---

## A. Syllabus Mapping

### Official Syllabus Wording
> "Limits, continuity and differentiability, Maxima and minima, Mean value theorem, Integration." (`SRC-001`)

### Unique Syllabus ID
- `CS-EM-CA-004`: Definite & Indefinite Integration

### Prerequisites
- `CS-EM-CA-001`: Limits, Continuity & Differentiability (derivatives, chain rule, product rule, L'Hôpital's rule, standard limits)
- Basic trigonometry, logarithms, exponentials, and partial fraction decomposition

### Related CS/DA Topics
- **CS — Probability & Statistics (`CS-EM-PS`)**: Continuous random variables, PDFs, CDFs, expectation $\int_{-\infty}^{\infty} x f(x) dx$, and improper integrals over infinite domains.
- **DA — Probability & Statistics (`DA-PS`) & Calculus (`DA-CA`)**: DA Calculus focuses primarily on single-variable differentiation, optimization, and Taylor series; integration appears in DA mainly through continuous probability distributions (normal, exponential, uniform). In **CS**, definite integration properties (King's property, symmetry, Leibniz rule, improper integrals) are directly tested.

---

## B. Fundamentals

### 1. Why Integration Exists (Two Sides of One Coin)
Integration solves two seemingly different problems that turn out to be exact inverses of each other:
1. **The Inverse Derivative Problem (Indefinite Integration)**: Given a rate of change $f(x)$ (e.g., velocity), recover the accumulated quantity $F(x)$ (e.g., position) such that $F'(x) = f(x)$.
   $$\int f(x) \, dx = F(x) + C$$
   Why $+ C$? Because the derivative of any constant is $0$. If $F_1'(x) = F_2'(x) = f(x)$ on an interval, then $(F_1 - F_2)' = 0$, so by the Mean Value Theorem, $F_1(x) - F_2(x) = C$ (a constant). Geometrically, an indefinite integral is a **family of vertically shifted curves**.
2. **The Accumulation / Area Problem (Definite Integration)**: Given a function $f(x)$ on $[a, b]$, find the **net signed area** between the curve $y = f(x)$ and the $x$-axis from $x = a$ to $x = b$.

### 2. Riemann Sums and the Definite Integral
Partition $[a, b]$ into $n$ subintervals $[x_{i-1}, x_i]$ of width $\Delta x_i = x_i - x_{i-1}$ (for a uniform partition, $\Delta x = \frac{b-a}{n}$ and $x_i = a + i \Delta x$). Pick any sample point $x_i^* \in [x_{i-1}, x_i]$ and sum the rectangle areas:
$$S_n = \sum_{i=1}^{n} f(x_i^*) \, \Delta x_i$$
If the limit as $\max \Delta x_i \to 0$ exists and is independent of the choice of sample points, $f$ is **Riemann integrable** on $[a, b]$, and:
$$\int_{a}^{b} f(x) \, dx = \lim_{n \to \infty} \sum_{i=1}^{n} f\!\left(a + i \frac{b - a}{n}\right) \frac{b - a}{n}$$
- **Signed Area**: Regions above the $x$-axis ($f(x) > 0$) contribute positively; regions below ($f(x) < 0$) contribute negatively.
- **Integrability**: Every continuous function on $[a, b]$ is integrable. Every bounded function with finitely many (or countably many / measure-zero) discontinuities on $[a, b]$ is also integrable.

### 3. The Fundamental Theorem of Calculus (FTC)
- **FTC Part 1 (Derivative of an Accumulation Function)**: If $f$ is continuous on $[a, b]$ and $A(x) = \int_{a}^{x} f(t) \, dt$, then $A(x)$ is differentiable on $(a, b)$ and:
  $$A'(x) = \frac{d}{dx} \int_{a}^{x} f(t) \, dt = f(x)$$
  *Intuition*: Increasing $x$ by a tiny $h$ adds a thin rectangle of width $h$ and height $\approx f(x)$, so $\frac{A(x+h) - A(x)}{h} \approx \frac{f(x)\cdot h}{h} = f(x)$.
- **FTC Part 2 (Evaluation Theorem)**: If $f$ is continuous on $[a, b]$ and $F$ is *any* antiderivative of $f$ ($F' = f$), then:
  $$\int_{a}^{b} f(x) \, dx = F(b) - F(a) = \Big[F(x)\Big]_{a}^{b}$$

---

## C. Complete Conceptual Coverage

### 1. Standard Indefinite Integrals
| $f(x)$ | $\int f(x) \, dx$ | Domain / Condition |
| :--- | :--- | :--- |
| $x^n$ | $\frac{x^{n+1}}{n+1} + C$ | $n \neq -1$ |
| $\frac{1}{x}$ | $\ln |x| + C$ | $x \neq 0$ |
| $e^{ax}$ | $\frac{e^{ax}}{a} + C$ | $a \neq 0$ |
| $a^x$ | $\frac{a^x}{\ln a} + C$ | $a > 0, a \neq 1$ |
| $\sin(ax), \cos(ax)$ | $-\frac{\cos(ax)}{a} + C, \;\; \frac{\sin(ax)}{a} + C$ | $a \neq 0$ |
| $\sec^2 x, \csc^2 x$ | $\tan x + C, \;\; -\cot x + C$ | — |
| $\frac{1}{a^2 + x^2}$ | $\frac{1}{a} \tan^{-1}\!\left(\frac{x}{a}\right) + C$ | $a \neq 0$ |
| $\frac{1}{\sqrt{a^2 - x^2}}$ | $\sin^{-1}\!\left(\frac{x}{a}\right) + C$ | $|x| < a, a > 0$ |
| $\frac{1}{x^2 - a^2}$ | $\frac{1}{2a} \ln\left|\frac{x - a}{x + a}\right| + C$ | $|x| \neq a$ |

### 2. Core Integration Techniques
1. **Substitution ($u$-Substitution)**: Reverse of the Chain Rule. If $u = g(x)$, then $du = g'(x) dx$:
   $$\int f(g(x)) g'(x) \, dx = \int f(u) \, du$$
   *In definite integrals*: Always update the limits from $x \in [a, b]$ to $u \in [g(a), g(b)]$!
2. **Integration by Parts (IBP)**:
   $$\int u \, dv = uv - \int v \, du$$
   Choose $u$ using the **LIATE** priority order (Logarithmic, Inverse trig, Algebraic, Trigonometric, Exponential) so $du$ simplifies.
   - **Tabular / Bernoulli Shortcut** for $\int P(x) e^{ax} dx$ or $\int P(x) \sin(ax) dx$:
     $$\int u \, v \, dx = u v_1 - u' v_2 + u'' v_3 - u''' v_4 + \dots$$
     where $v_1 = \int v \, dx$, $v_2 = \int v_1 \, dx$, etc., terminating when the polynomial derivative $u^{(k)}$ hits $0$.
   - **Standard IBP Result**: $\int e^x [f(x) + f'(x)] \, dx = e^x f(x) + C$.
3. **Partial Fractions**: For rational functions $\frac{P(x)}{Q(x)}$ with $\deg(P) < \deg(Q)$ (if $\deg(P) \ge \deg(Q)$, perform polynomial long division first!):
   - Linear factor $(x - a)$: $\frac{A}{x - a}$
   - Repeated linear factor $(x - a)^k$: $\frac{A_1}{x - a} + \frac{A_2}{(x - a)^2} + \dots + \frac{A_k}{(x - a)^k}$
   - Irreducible quadratic $(ax^2 + bx + c)$: $\frac{Ax + B}{ax^2 + bx + c}$

### 3. Key Properties of Definite Integrals
1. **Reversal**: $\int_a^b f(x) \, dx = -\int_b^a f(x) \, dx$, and $\int_a^a f(x) \, dx = 0$.
2. **Additivity**: $\int_a^b f(x) \, dx = \int_a^c f(x) \, dx + \int_c^b f(x) \, dx$ (useful for splitting piecewise or $|g(x)|$ functions at sign-change points).
3. **Even & Odd Symmetry on $[-a, a]$**:
   - If $f$ is **even** ($f(-x) = f(x)$): $\int_{-a}^{a} f(x) \, dx = 2 \int_{0}^{a} f(x) \, dx$.
   - If $f$ is **odd** ($f(-x) = -f(x)$): $\int_{-a}^{a} f(x) \, dx = 0$.
4. **King's Property**:
   $$\int_{a}^{b} f(x) \, dx = \int_{a}^{b} f(a + b - x) \, dx$$
5. **Queen's Property**:
   $$\int_{0}^{2a} f(x) \, dx = \int_{0}^{a} \big[f(x) + f(2a - x)\big] \, dx = \begin{cases} 2 \int_{0}^{a} f(x) \, dx & \text{if } f(2a - x) = f(x) \\ 0 & \text{if } f(2a - x) = -f(x) \end{cases}$$
6. **Periodicity**: If $f(x + T) = f(x)$ for all $x$, then $\int_{a}^{a + T} f(x) \, dx = \int_{0}^{T} f(x) \, dx$, and $\int_{0}^{nT} f(x) \, dx = n \int_{0}^{T} f(x) \, dx$ for $n \in \mathbb{Z}$.

### 4. Improper Integrals
An integral $\int_a^b f(x) \, dx$ is **improper** if:
- **Type I (Infinite Interval)**: $a = -\infty$, $b = +\infty$, or both. Defined via limits:
  $$\int_{a}^{\infty} f(x) \, dx = \lim_{t \to \infty} \int_{a}^{t} f(x) \, dx, \qquad \int_{-\infty}^{\infty} f(x) \, dx = \int_{-\infty}^{c} f(x) \, dx + \int_{c}^{\infty} f(x) \, dx$$
  *(Both pieces must converge independently! Do NOT use $\lim_{t \to \infty} \int_{-t}^t$ unless the integral is already known to converge, as $\lim_{t \to \infty} \int_{-t}^t x \, dx = 0$ is only the Cauchy Principal Value, whereas $\int_{-\infty}^\infty x \, dx$ diverges.)*
- **Type II (Unbounded Integrand)**: $f(x)$ has a vertical asymptote at an endpoint or interior point $c \in [a, b]$. Split at $c$ and take one-sided limits:
  $$\int_{a}^{b} f(x) \, dx = \lim_{\epsilon \to 0^+} \int_{a}^{c - \epsilon} f(x) \, dx + \lim_{\delta \to 0^+} \int_{c + \delta}^{b} f(x) \, dx$$

### 5. Limit of a Sum (Riemann Sum Formula)
To evaluate $\lim_{n \to \infty} \frac{1}{n} \sum_{r = \alpha n}^{\beta n} f\!\left(\frac{r}{n}\right)$:
Replace $\frac{r}{n} \to x$, $\frac{1}{n} \to dx$, lower limit $\lim_{n \to \infty} \frac{\alpha n}{n} = \alpha$, upper limit $\lim_{n \to \infty} \frac{\beta n}{n} = \beta$:
$$\lim_{n \to \infty} \frac{1}{n} \sum_{r = \alpha n}^{\beta n} f\!\left(\frac{r}{n}\right) = \int_{\alpha}^{\beta} f(x) \, dx$$

---

## D. Mathematical Treatment

### 1. Derivation of Integration by Parts
Start from the product rule for differentiable functions $u(x)$ and $v(x)$:
$$\frac{d}{dx}\big[u(x) v(x)\big] = u'(x) v(x) + u(x) v'(x)$$
Integrate both sides with respect to $x$:
$$u(x) v(x) = \int u'(x) v(x) \, dx + \int u(x) v'(x) \, dx$$
Rearranging gives:
$$\int u \, dv = uv - \int v \, du \qquad \text{(where } dv = v' dx, \; du = u' dx\text{)} \quad \blacksquare$$

---

### 2. Derivation of King's Property & Queen's Property
**King's Property**: $\int_a^b f(x) \, dx = \int_a^b f(a + b - x) \, dx$.

**Derivation**:
Let $I = \int_a^b f(x) \, dx$. Make the substitution $t = a + b - x$.
- Differential: $dt = -dx \implies dx = -dt$.
- Limits: When $x = a$, $t = a + b - a = b$. When $x = b$, $t = a + b - b = a$.
Substitute into $I$:
$$I = \int_{b}^{a} f(a + b - t) \, (-dt) = \int_{a}^{b} f(a + b - t) \, dt$$
Since $t$ is a dummy integration variable, rename $t \to x$:
$$\int_{a}^{b} f(x) \, dx = \int_{a}^{b} f(a + b - x) \, dx \quad \blacksquare$$
**Special Case ($a = 0, b = L$)**: $\int_0^L f(x) \, dx = \int_0^L f(L - x) \, dx$.

**Queen's Property**:
Split $\int_0^{2a} f(x) \, dx = \int_0^a f(x) \, dx + \int_a^{2a} f(x) \, dx$.
In the second integral, substitute $t = 2a - x$ ($dx = -dt$; $x = a \to t = a$; $x = 2a \to t = 0$):
$$\int_{a}^{2a} f(x) \, dx = \int_{a}^{0} f(2a - t)(-dt) = \int_{0}^{a} f(2a - t) \, dt$$
Combining both pieces:
$$\int_{0}^{2a} f(x) \, dx = \int_{0}^{a} \big[f(x) + f(2a - x)\big] \, dx \quad \blacksquare$$

---

### 3. Derivation of Leibniz Integral Rule (Differentiation Under the Integral Sign)
**Theorem (Leibniz Rule — 1D Variable Limits)**:
Let $f$ be continuous, and let $g(x), h(x)$ be differentiable functions. Then:
$$\frac{d}{dx} \int_{g(x)}^{h(x)} f(t) \, dt = f(h(x)) \, h'(x) - f(g(x)) \, g'(x)$$

**Derivation from First Principles**:
Let $F(u) = \int_{c}^{u} f(t) \, dt$ for some fixed constant $c$ in the domain of $f$. By FTC Part 1, $F'(u) = f(u)$.
By additivity of definite integrals:
$$\Phi(x) = \int_{g(x)}^{h(x)} f(t) \, dt = \int_{c}^{h(x)} f(t) \, dt - \int_{c}^{g(x)} f(t) \, dt = F(h(x)) - F(g(x))$$
Differentiate $\Phi(x)$ with respect to $x$ using the Chain Rule:
$$\Phi'(x) = F'(h(x)) \cdot h'(x) - F'(g(x)) \cdot g'(x) = f(h(x)) \, h'(x) - f(g(x)) \, g'(x) \quad \blacksquare$$

**Generalized Leibniz Rule (when integrand also depends on $x$)**:
If $f(x, t)$ and $\frac{\partial f}{\partial x}(x, t)$ are continuous:
$$\frac{d}{dx} \int_{g(x)}^{h(x)} f(x, t) \, dt = \int_{g(x)}^{h(x)} \frac{\partial f}{\partial x}(x, t) \, dt + f(x, h(x)) \, h'(x) - f(x, g(x)) \, g'(x)$$
*Condition*: Be careful! If $f$ is not continuous at the boundary or $\partial f / \partial x$ is not continuous, differentiating under the integral sign can fail.

---

### 4. Derivation of Improper Integral $p$-Tests
1. **Type I on $[1, \infty)$**: Evaluate $\int_1^{\infty} \frac{1}{x^p} \, dx = \lim_{t \to \infty} \int_1^t x^{-p} \, dx$.
   - If $p = 1$: $\lim_{t \to \infty} [\ln x]_1^t = \lim_{t \to \infty} \ln t = +\infty$ (diverges).
   - If $p \neq 1$: $\lim_{t \to \infty} \left[\frac{x^{1-p}}{1-p}\right]_1^t = \lim_{t \to \infty} \frac{t^{1-p} - 1}{1 - p}$.
     - If $p > 1$, $1 - p < 0$, so $t^{1-p} \to 0$, and the integral **converges** to $\frac{1}{p - 1}$.
     - If $p < 1$, $1 - p > 0$, so $t^{1-p} \to \infty$ (**diverges**).
   **Conclusion**: $\int_1^{\infty} \frac{dx}{x^p}$ converges $\iff \mathbf{p > 1}$.

2. **Type II on $(0, 1]$**: Evaluate $\int_0^1 \frac{1}{x^p} \, dx = \lim_{\epsilon \to 0^+} \int_{\epsilon}^1 x^{-p} \, dx$.
   - If $p = 1$: $\lim_{\epsilon \to 0^+} (-\ln \epsilon) = +\infty$ (diverges).
   - If $p \neq 1$: $\lim_{\epsilon \to 0^+} \frac{1 - \epsilon^{1-p}}{1 - p}$.
     - If $p < 1$, $1 - p > 0$, so $\epsilon^{1-p} \to 0$, and the integral **converges** to $\frac{1}{1 - p}$.
     - If $p > 1$, $1 - p < 0$, so $\epsilon^{1-p} \to \infty$ (**diverges**).
   **Conclusion**: $\int_0^1 \frac{dx}{x^p}$ converges $\iff \mathbf{p < 1}$.

*(Notice the exact flip: $\int_1^{\infty}$ needs $p > 1$; $\int_0^1$ needs $p < 1$; therefore $\int_0^{\infty} \frac{dx}{x^p}$ **diverges for ALL $p$**!)*

---

### 5. Walli's Formula (Reduction Formula Derivation)
Let $I_n = \int_0^{\pi/2} \sin^n x \, dx$ ($n \ge 2$). Write $\sin^n x = \sin^{n-1} x \cdot \sin x$ and integrate by parts with $u = \sin^{n-1} x$, $dv = \sin x \, dx$ ($v = -\cos x$):
$$I_n = \Big[-\sin^{n-1} x \cos x\Big]_0^{\pi/2} + (n - 1) \int_0^{\pi/2} \sin^{n-2} x \cos^2 x \, dx$$
The boundary term is $0$ at both $0$ and $\pi/2$. Replace $\cos^2 x = 1 - \sin^2 x$:
$$I_n = (n - 1)(I_{n-2} - I_n) \implies n I_n = (n - 1) I_{n-2} \implies I_n = \frac{n - 1}{n} I_{n-2}$$
Unrolling with $I_0 = \frac{\pi}{2}$ and $I_1 = 1$:
$$\int_0^{\pi/2} \sin^n x \, dx = \int_0^{\pi/2} \cos^n x \, dx = \begin{cases} \frac{(n-1)(n-3)\cdots 1}{n(n-2)\cdots 2} \cdot \frac{\pi}{2} & \text{if } n \text{ is even} \\ \frac{(n-1)(n-3)\cdots 2}{n(n-2)\cdots 3} \cdot 1 & \text{if } n \text{ is odd} \end{cases}$$
More generally, for $m, n \ge 0$ integers:
$$\int_0^{\pi/2} \sin^m x \cos^n x \, dx = \frac{[(m-1)(m-3)\cdots] \cdot [(n-1)(n-3)\cdots]}{(m+n)(m+n-2)\cdots} \cdot K$$
where $K = \frac{\pi}{2}$ if **both** $m$ and $n$ are even, and $K = 1$ otherwise.

---

## E. Worked Examples

### Example 1 (Beginner): Symmetry on $[-a, a]$
**Problem**: Evaluate $I = \int_{-1}^{1} \left(x^5 + x^3 \cos x + 3\right) dx$.
**Solution**:
- $f_1(x) = x^5$ is odd ($f_1(-x) = -x^5$).
- $f_2(x) = x^3 \cos x$ is odd ($\text{odd} \times \text{even} = \text{odd}$).
- $f_3(x) = 3$ is even.
Therefore, $\int_{-1}^{1} (x^5 + x^3 \cos x) \, dx = 0$, and:
$$I = 2 \int_{0}^{1} 3 \, dx = 2 \cdot 3(1 - 0) = 6$$

### Example 2 (Intermediate): King's Property Classic
**Problem**: Evaluate $I = \int_{1}^{4} \frac{\sqrt{x}}{\sqrt{x} + \sqrt{5 - x}} \, dx$.
**Solution**:
Apply King's property $\int_a^b f(x) dx = \int_a^b f(a + b - x) dx$ with $a + b = 1 + 4 = 5$:
$$I = \int_{1}^{4} \frac{\sqrt{5 - x}}{\sqrt{5 - x} + \sqrt{5 - (5 - x)}} \, dx = \int_{1}^{4} \frac{\sqrt{5 - x}}{\sqrt{5 - x} + \sqrt{x}} \, dx$$
Add the original $I$ and the transformed $I$:
$$2I = \int_{1}^{4} \frac{\sqrt{x} + \sqrt{5 - x}}{\sqrt{x} + \sqrt{5 - x}} \, dx = \int_{1}^{4} 1 \, dx = 4 - 1 = 3 \implies I = \frac{3}{2} = 1.5$$

### Example 3 (GATE-Level): King's Property to Eliminate $x$
**Problem**: Evaluate $I = \int_{0}^{\pi} \frac{x \sin x}{1 + \cos^2 x} \, dx$.
**Solution**:
1. Apply King's property with $x \to \pi - x$:
   $$I = \int_{0}^{\pi} \frac{(\pi - x) \sin(\pi - x)}{1 + \cos^2(\pi - x)} \, dx = \int_{0}^{\pi} \frac{(\pi - x) \sin x}{1 + \cos^2 x} \, dx$$
2. Add the two expressions for $I$:
   $$2I = \pi \int_{0}^{\pi} \frac{\sin x}{1 + \cos^2 x} \, dx \implies I = \frac{\pi}{2} \int_{0}^{\pi} \frac{\sin x}{1 + \cos^2 x} \, dx$$
3. Substitute $u = \cos x \implies du = -\sin x \, dx$. Limits: $x = 0 \to u = 1$; $x = \pi \to u = -1$:
   $$I = \frac{\pi}{2} \int_{1}^{-1} \frac{-du}{1 + u^2} = \frac{\pi}{2} \int_{-1}^{1} \frac{du}{1 + u^2} = \frac{\pi}{2} \Big[\tan^{-1} u\Big]_{-1}^{1} = \frac{\pi}{2} \left(\frac{\pi}{4} - \left(-\frac{\pi}{4}\right)\right) = \frac{\pi^2}{4}$$

### Example 4 (Tricky): Leibniz Rule + L'Hôpital's Rule
**Problem**: Evaluate $\lim_{x \to 0} \frac{\int_{0}^{x^2} \cos(\sqrt{t}) \, dt}{x^2}$.
**Solution**:
As $x \to 0$, the numerator $\int_0^0 \cos(\sqrt{t}) \, dt = 0$ and denominator $x^2 \to 0$, giving a $\frac{0}{0}$ indeterminate form.
Apply L'Hôpital's rule using Leibniz rule on the numerator:
$$\frac{d}{dx} \int_{0}^{x^2} \cos(\sqrt{t}) \, dt = \cos(\sqrt{x^2}) \cdot \frac{d}{dx}(x^2) - 0 = \cos(|x|) \cdot 2x$$
Denominator derivative: $\frac{d}{dx}(x^2) = 2x$.
Thus:
$$\lim_{x \to 0} \frac{2x \cos(|x|)}{2x} = \lim_{x \to 0} \cos(|x|) = \cos(0) = 1$$

---

## F. GATE Problem-Solving

### Common Question Patterns in GATE CS
1. **King's Property / Symmetry Tricks**: Integrals of the form $\int_a^b \frac{f(x)}{f(x) + f(a+b-x)} dx = \frac{b-a}{2}$ (instant answer!) or $\int_{-a}^a (\text{odd} + \text{even}) dx$.
2. **Leibniz Rule**: Finding $g'(x)$ when $g(x) = \int_{a(x)}^{b(x)} f(t) dt$, or inside a $\frac{0}{0}$ limit with L'Hôpital's rule.
3. **Improper Integrals**: Checking convergence/divergence via $p$-test or evaluating $\int_0^\infty e^{-ax} dx$, $\int_0^\infty x e^{-x} dx$.
4. **Limit of a Sum**: Evaluating $\lim_{n \to \infty} \sum_{r=1}^n \frac{1}{n + r} = \lim_{n \to \infty} \frac{1}{n} \sum_{r=1}^n \frac{1}{1 + r/n} = \int_0^1 \frac{1}{1 + x} dx = \ln 2$.
5. **Piecewise / Absolute Value Integrals**: Splitting $\int_a^b |x - c| dx$ at $x = c$ (geometrically, sum of two triangles!).

### Common Traps & Time-Saving Shortcuts
- **Trap 1 (Improper Integrals in Disguise)**: Always check if the integrand blows up **inside** $[a, b]$! For example, $\int_{-1}^{1} \frac{1}{x^2} dx \neq \left[-\frac{1}{x}\right]_{-1}^{1} = -2$! Because $1/x^2 \to +\infty$ at $x = 0$, this integral **diverges** (and a positive function cannot have a negative integral!).
- **Trap 2 (Odd Function Check on Asymmetric Limits)**: Odd-function cancellation $\int_{-a}^a f(x) dx = 0$ ONLY works when the limits are **symmetric** ($-a$ to $+a$) and the integral converges.
- **Shortcut (King's Instant Formula)**:
  $$\int_{a}^{b} \frac{f(x)}{f(x) + f(a + b - x)} \, dx = \frac{b - a}{2}$$
  Whenever you see matching symmetric terms in the denominator, check if $f(a + b - x)$ gives the other term.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — NAT]
Evaluate the definite integral:
$$I = \int_{0}^{\pi/2} \frac{\sin^3 x}{\sin^3 x + \cos^3 x} \, dx$$
Round your answer to $2$ decimal places.

<details>
<summary><b>Solution</b></summary>

- **Answer**: `0.79` (exact value: $\frac{\pi}{4} \approx 0.7854$)
- **Derivation**:
  Here $a = 0, b = \frac{\pi}{2}$, and $f(x) = \sin^3 x$. Then $f\left(\frac{\pi}{2} - x\right) = \sin^3\left(\frac{\pi}{2} - x\right) = \cos^3 x$.
  By King's property, $2I = \int_0^{\pi/2} 1 \, dx = \frac{\pi}{2} \implies I = \frac{\pi}{4} \approx 0.7854 \approx 0.79$.
</details>

### Q2. [ORIGINAL PRACTICE — MCQ]
Let $F(x) = \int_{x}^{x^2} \frac{1}{1 + t^2} \, dt$ for $x > 0$. What is $F'(1)$?
- (A) $\frac{1}{2}$
- (B) $1$
- (C) $0$
- (D) $\frac{3}{2}$

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

- **Correct Answer**: **(A)**
- **Derivation**: By Leibniz rule:
  $$F'(x) = \frac{1}{1 + (x^2)^2} \cdot (2x) - \frac{1}{1 + x^2} \cdot (1) = \frac{2x}{1 + x^4} - \frac{1}{1 + x^2}$$
  At $x = 1$:
  $$F'(1) = \frac{2}{1 + 1} - \frac{1}{1 + 1} = 1 - \frac{1}{2} = \frac{1}{2}$$
- **Why distractors are wrong**:
  - (B) Forgets to subtract the lower limit contribution $f(x) \cdot 1$.
  - (C) Forgets to multiply by the derivative of the upper limit $2x$, computing $\frac{1}{2} - \frac{1}{2} = 0$.
  - (D) Adds the two terms instead of subtracting.
</details>

### Q3. [ORIGINAL PRACTICE — MSQ]
Which of the following improper integrals **CONVERGE**?
- (A) $\int_{1}^{\infty} \frac{1}{x^{3/2}} \, dx$
- (B) $\int_{0}^{1} \frac{1}{\sqrt{x}} \, dx$
- (C) $\int_{-1}^{1} \frac{1}{x^2} \, dx$
- (D) $\int_{0}^{\infty} e^{-2x} \, dx$

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

- **Correct Answers**: **(A), (B), (D)**
- **Analysis**:
  - **(A) Converges**: Type I $p$-test with $p = 3/2 > 1$. Value $= 2$.
  - **(B) Converges**: Type II $p$-test on $(0, 1]$ with $p = 1/2 < 1$. Value $= 2$.
  - **(C) Diverges**: Type II with singularity at $x = 0$; $p = 2 \ge 1$ on $(0, 1]$ diverges.
  - **(D) Converges**: $\lim_{t \to \infty} \left[-\frac{1}{2} e^{-2x}\right]_0^t = \frac{1}{2}$.
</details>

### Q4. [ORIGINAL PRACTICE — NAT]
Evaluate $\int_{0}^{\pi/2} \sin^4 x \cos^2 x \, dx$. Give the answer as a decimal rounded to $3$ decimal places.

<details>
<summary><b>Solution</b></summary>

- **Answer**: `0.098` (exact value: $\frac{\pi}{32} \approx 0.09817$)
- **Derivation**: Using Walli's formula with $m = 4$ (even), $n = 2$ (even), so $K = \frac{\pi}{2}$:
  $$\int_{0}^{\pi/2} \sin^4 x \cos^2 x \, dx = \frac{(3 \cdot 1) \cdot (1)}{6 \cdot 4 \cdot 2} \cdot \frac{\pi}{2} = \frac{3}{48} \cdot \frac{\pi}{2} = \frac{\pi}{32} \approx 0.0982$$
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2025-Q58` | CS 2025 | NAT (2M) | Continuous Random Variable PDF Normalization & Probability | `0.300 to 0.302` | `PYQ_DATABASE/CS/CS_2025.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **FTC**: $\frac{d}{dx}\int_a^x f(t) dt = f(x)$; $\int_a^b f(x) dx = F(b) - F(a)$.
- **IBP**: $\int u \, dv = uv - \int v \, du$ (LIATE). Also $\int e^x[f(x) + f'(x)] dx = e^x f(x) + C$.
- **Symmetry**: On $[-a, a]$, odd $\to 0$, even $\to 2\int_0^a$.
- **King's Property**: $\int_a^b f(x) dx = \int_a^b f(a + b - x) dx$.
- **Leibniz Rule**: $\frac{d}{dx} \int_{g(x)}^{h(x)} f(t) dt = f(h(x)) h'(x) - f(g(x)) g'(x)$.
- **Improper $p$-Test**: $\int_1^\infty x^{-p} dx$ converges iff $p > 1$; $\int_0^1 x^{-p} dx$ converges iff $p < 1$.
- **Limit of a Sum**: $\lim_{n \to \infty} \frac{1}{n} \sum_{r=1}^n f(r/n) = \int_0^1 f(x) dx$.

### Quick Recall Questions
1. *Why can't we apply FTC directly to $\int_{-1}^1 x^{-2} dx$?* Because $x^{-2}$ is discontinuous (unbounded) at $x = 0 \in [-1, 1]$.
2. *What is $\int_0^{2\pi} \sin^3 x \, dx$?* $0$ (by Queen's property or periodicity + odd symmetry around $\pi$).
3. *What is $\int_0^1 x e^{x^2} dx$?* Let $u = x^2 \implies \frac{1}{2}\int_0^1 e^u du = \frac{e - 1}{2}$.

---

## J. Mastery Test
**Instructions**: 5 questions | 15 minutes | +2 marks each (MCQ wrong: $-2/3$; NAT/MSQ: $0$ negative).

1. **[NAT, 2 marks]** Evaluate $\int_{-2}^{2} |x| \, dx$.
2. **[MCQ, 2 marks]** Evaluate $\lim_{n \to \infty} \sum_{r=1}^{n} \frac{1}{n + r}$.
   - (A) $1$ &nbsp; (B) $\ln 2$ &nbsp; (C) $\frac{1}{2}$ &nbsp; (D) $\ln 3$
3. **[NAT, 2 marks]** If $g(x) = \int_{0}^{x^3} \sin(t^2) \, dt$, find $g'(x)$ at $x = 0$.
4. **[MCQ, 2 marks]** For what values of $p$ does $\int_{2}^{\infty} \frac{1}{x (\ln x)^p} \, dx$ converge?
   - (A) $p > 0$ &nbsp; (B) $p > 1$ &nbsp; (C) $p < 1$ &nbsp; (D) All real $p$
5. **[NAT, 2 marks]** Evaluate $\int_{0}^{1} x e^{x^2} \, dx$ rounded to $2$ decimal places.

<details>
<summary><b>Mastery Test Answer Key & Solutions</b></summary>

1. **`4`**: $|x|$ is even, so $\int_{-2}^2 |x| dx = 2 \int_0^2 x dx = 2 \cdot \left[\frac{x^2}{2}\right]_0^2 = 4$.
2. **(B) $\ln 2$**: Rewrite as $\lim_{n \to \infty} \frac{1}{n} \sum_{r=1}^n \frac{1}{1 + r/n} = \int_0^1 \frac{1}{1 + x} dx = [\ln(1 + x)]_0^1 = \ln 2$.
3. **`0`**: By Leibniz rule, $g'(x) = \sin(x^6) \cdot 3x^2$. At $x = 0$, $g'(0) = 0$.
4. **(B) $p > 1$**: Substitute $u = \ln x \implies du = \frac{dx}{x}$. Limits: $x = 2 \to u = \ln 2$; $x = \infty \to u = \infty$. Integral becomes $\int_{\ln 2}^\infty u^{-p} du$, which converges iff $p > 1$.
5. **`0.86`**: Exact value $\frac{e - 1}{2} \approx \frac{2.71828 - 1}{2} = 0.85914 \approx 0.86$.
</details>

**Mastery Criteria**: Score $\ge 8/10$ ($80\%$) without notes before advancing.
