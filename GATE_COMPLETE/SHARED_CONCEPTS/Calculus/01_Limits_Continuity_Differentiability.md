# Limits, Continuity, and Differentiability

- **Syllabus IDs**: `CS-EM-CA-001`, `DA-CO-001`
- **Paper(s)**: Shared (`CS` + `DA`)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`CS-EM-CA-001`)**: *"1. Engineering Mathematics - Calculus: Limits, continuity and differentiability, Maxima and minima, Mean value theorem, Integration."*
- **GATE DA (`DA-CO-001`)**: *"3. Calculus and Optimization: Functions of a single variable, limit, continuity and differentiability, Taylor series, maxima and minima, optimization involving a single variable."*

### Unique Syllabus IDs
- `CS-EM-CA-001` — Limits, Continuity & Differentiability
- `DA-CO-001` — Limits, Continuity & Differentiability (Single Variable)

### Prerequisites
- **Pre-calculus**: Real numbers ($\mathbb{R}$), intervals (open $(a,b)$, closed $[a,b]$), inequalities, absolute value $|x|$, algebraic factorization, trigonometric identities, exponential ($e^x$) and logarithmic ($\ln x$) functions.

### Related CS vs DA Topics (Depth & Style Distinction)
| Aspect | GATE CS Emphasis (`CS-EM-CA-001`) | GATE DA Emphasis (`DA-CO-001`) |
|---|---|---|
| **Core Focus** | Evaluating indeterminate limits ($0/0$, $\infty/\infty$, $1^\infty$), L'Hôpital's rule, piecewise continuity/differentiability, asymptotic growth comparisons ($x \to \infty$). | Smoothness of single-variable functions ($C^0, C^1$), differentiability of activation/loss functions (e.g., ReLU $\max(0,x)$, $|x|$), foundations for Taylor series and gradient-based optimization. |
| **Typical Question Style** | Finding constants $(a, b)$ for continuity/differentiability at a junction; tricky limits using series or L'Hôpital's rule; counting points of non-differentiability. | Identifying where a loss or activation function fails to be differentiable; verifying continuity vs differentiability conditions; rate of change / local linear approximation. |
| **Downstream Links** | `CS-EM-CA-002` (MVT), `CS-EM-CA-003` (Maxima/Minima), Asymptotic Complexity (`CS-AL-001`). | `DA-CO-002` (Taylor Series), `DA-CO-003` (Single-Variable Optimization), Gradient Descent & Convexity. |

---

## B. Fundamentals

### 1. Why Do Limits Exist?
Suppose you want to know the behavior of a function $f(x) = \frac{x^2 - 1}{x - 1}$ right at $x = 1$.
If you plug in $x = 1$, you get $\frac{0}{0}$, which is **undefined**—arithmetic breaks down because division by zero is meaningless. Yet, if you plug in $x = 0.99, 0.999, 1.001, 1.01$, you get $1.99, 1.999, 2.001, 2.01$. Clearly, as $x$ gets arbitrarily close to $1$, $f(x)$ gets arbitrarily close to $2$.

**Limits** formalize "what value a function approaches as the input approaches a target," *without* requiring the function to actually be defined at the target point. Without limits, we could never define instantaneous velocity (slope at a single point), derivatives, or integrals.

### 2. Intuitive & Formal Definition of a Limit
- **Informal (Intuitive)**: $\lim_{x \to c} f(x) = L$ means we can make $f(x)$ as close to $L$ as we want by taking $x$ sufficiently close to $c$ (with $x \neq c$).
- **Formal ($\varepsilon$–$\delta$ Definition)**: $\lim_{x \to c} f(x) = L$ if and only if for every $\varepsilon > 0$ (target tolerance around $L$), there exists a $\delta > 0$ (window around $c$) such that:
  $$0 < |x - c| < \delta \implies |f(x) - L| < \varepsilon$$
  Notice the strict inequality $0 < |x - c|$: what happens *at* $x = c$ is completely ignored!

- **One-Sided Limits**:
  - **Left-Hand Limit (LHL)**: $\lim_{x \to c^-} f(x) = L_1$ (approaching $c$ from values $x < c$).
  - **Right-Hand Limit (RHL)**: $\lim_{x \to c^+} f(x) = L_2$ (approaching $c$ from values $x > c$).
  - **Existence Criterion**: $\lim_{x \to c} f(x) = L$ exists if and only if **both** LHL and RHL exist, are finite, and $L_1 = L_2 = L$.

```
  f(x) ^
       |        o  <-- hole at x = c (f(c) may be undefined or elsewhere)
     L +-------/
       |      /
       |     /
       +----+--------> x
            c
  LHL = RHL = L  ==>  lim_{x->c} f(x) = L
```

### 3. Continuity: No Jumps, Holes, or Breaks
Intuitively, a function is **continuous** on an interval if you can draw its graph without lifting your pen from the paper.

- **Definition at a point $x = c$**: A function $f$ is continuous at $c$ if and only if ALL three conditions hold:
  1. $f(c)$ is defined (finite).
  2. $\lim_{x \to c} f(x)$ exists (i.e., $\text{LHL} = \text{RHL}$ finite).
  3. $\lim_{x \to c} f(x) = f(c)$.

- **Types of Discontinuities**:
  1. **Removable Discontinuity**: $\lim_{x \to c} f(x)$ exists, but $\neq f(c)$ (or $f(c)$ is undefined). Example: $f(x) = \frac{x^2-1}{x-1}$ at $x = 1$.
  2. **Jump Discontinuity**: LHL and RHL both exist and are finite, but $\text{LHL} \neq \text{RHL}$. Example: Step function $\lfloor x \rfloor$ at integers.
  3. **Infinite / Essential Discontinuity**: At least one of LHL or RHL is $\pm\infty$ (e.g., $1/x$ at $0$) or oscillates without settling (e.g., $\sin(1/x)$ at $0$).

### 4. Differentiability: Smoothness and Instantaneous Rate of Change
If continuity means "no breaks," **differentiability** means "no sharp corners, cusps, or vertical tangents."

- **Why it exists**: In physics, CS, and ML, we need to know *how fast* $f(x)$ changes when $x$ changes by a tiny amount $h$. The average rate of change over $[c, c+h]$ is the **secant slope**:
  $$\frac{f(c+h) - f(c)}{h}$$
  Taking the limit as $h \to 0$ gives the **tangent slope** (the **derivative**):
  $$f'(c) = \lim_{h \to 0} \frac{f(c+h) - f(c)}{h}$$

- **One-Sided Derivatives**:
  - **Left-Hand Derivative (LHD)**: $f'_-(c) = \lim_{h \to 0^-} \frac{f(c+h) - f(c)}{h} = \lim_{h \to 0^+} \frac{f(c) - f(c-h)}{h}$
  - **Right-Hand Derivative (RHD)**: $f'_+(c) = \lim_{h \to 0^+} \frac{f(c+h) - f(c)}{h}$
  - $f$ is **differentiable at $c$** if and only if LHD and RHD both exist, are finite, and $\text{LHD} = \text{RHD}$.

```
  Sharp corner (NOT differentiable at 0)      Smooth curve (differentiable at 0)
        \     /                                         _.-._
         \   /   f(x) = |x|                           .'     '.   f(x) = x^2
          \ /    LHD = -1, RHD = +1                  /         \  LHD = RHD = 0
  ---------+---------                        -------+-----------
           0                                        0
```

---

## C. Complete Conceptual Coverage

### 1. Algebra of Limits (Limit Laws)
Suppose $\lim_{x \to c} f(x) = L$ and $\lim_{x \to c} g(x) = M$ (both finite):
1. **Sum/Difference**: $\lim_{x \to c} [f(x) \pm g(x)] = L \pm M$
2. **Constant Multiple**: $\lim_{x \to c} [k \cdot f(x)] = kL$
3. **Product**: $\lim_{x \to c} [f(x) g(x)] = LM$
4. **Quotient**: $\lim_{x \to c} \frac{f(x)}{g(x)} = \frac{L}{M}$, **provided $M \neq 0$**.
5. **Composition**: If $g$ is continuous at $L$, then $\lim_{x \to c} g(f(x)) = g(\lim_{x \to c} f(x)) = g(L)$.

> **Critical Warning**: Limit laws fail if individual limits do not exist! For example, $\lim_{x \to 0} \left(\frac{1}{x} - \frac{1}{x}\right) = \lim_{x \to 0} 0 = 0$, even though $\lim_{x \to 0} \frac{1}{x}$ does not exist. Never split $\infty - \infty$ into $\lim f - \lim g$.

### 2. The Seven Indeterminate Forms
When direct substitution yields one of these 7 forms, the limit is **not** yet determined—it could be $0$, finite nonzero, $\pm\infty$, or DNE:
$$\frac{0}{0}, \quad \frac{\infty}{\infty}, \quad 0 \times \infty, \quad \infty - \infty, \quad 1^\infty, \quad 0^0, \quad \infty^0$$
*(Note: $\frac{1}{0}$ is NOT indeterminate—it diverges to $\pm\infty$ or DNE. Similarly, $0^\infty = 0$ and $\infty^\infty = \infty$ are determinate.)*

### 3. Squeeze (Sandwich) Theorem
If $g(x) \le f(x) \le h(x)$ for all $x$ in an open interval around $c$ (except possibly at $c$), and $\lim_{x \to c} g(x) = \lim_{x \to c} h(x) = L$, then:
$$\lim_{x \to c} f(x) = L$$
**Classic use**: $\lim_{x \to 0} x^2 \sin(1/x) = 0$ because $-x^2 \le x^2 \sin(1/x) \le x^2$.

### 4. Standard Limits (Must-Know Toolkit)
1. $\lim_{x \to 0} \frac{\sin x}{x} = 1$, $\quad \lim_{x \to 0} \frac{\tan x}{x} = 1$, $\quad \lim_{x \to 0} \frac{\arcsin x}{x} = 1$, $\quad \lim_{x \to 0} \frac{\arctan x}{x} = 1$
2. $\lim_{x \to 0} \frac{1 - \cos x}{x^2} = \frac{1}{2}$
3. $\lim_{x \to 0} \frac{e^x - 1}{x} = 1$, $\quad \lim_{x \to 0} \frac{a^x - 1}{x} = \ln a \quad (a > 0)$
4. $\lim_{x \to 0} \frac{\ln(1 + x)}{x} = 1$
5. $\lim_{x \to a} \frac{x^n - a^n}{x - a} = n a^{n-1}$
6. $\lim_{x \to 0} (1 + x)^{1/x} = e$, $\quad \lim_{x \to \infty} \left(1 + \frac{a}{x}\right)^x = e^a$

### 5. L'Hôpital's Rule (and Its Trap)
If $\lim_{x \to c} \frac{f(x)}{g(x)}$ gives $\frac{0}{0}$ or $\frac{\infty}{\infty}$, and $f, g$ are differentiable near $c$ with $g'(x) \neq 0$, then:
$$\lim_{x \to c} \frac{f(x)}{g(x)} = \lim_{x \to c} \frac{f'(x)}{g'(x)}$$
**provided the right-hand limit exists (or is $\pm\infty$)**.

**Edge Cases / Traps**:
- **Never** apply L'Hôpital's rule unless the form is strictly $\frac{0}{0}$ or $\frac{\infty}{\infty}$! Applying it to $\frac{1}{0}$ or $\frac{0}{1}$ gives garbage.
- **Converse Trap**: If $\lim \frac{f'(x)}{g'(x)}$ oscillates (DNE), $\lim \frac{f(x)}{g(x)}$ might still exist! Example: $\lim_{x \to \infty} \frac{x + \sin x}{x} = 1$, whereas $\lim_{x \to \infty} \frac{1 + \cos x}{1}$ oscillates (DNE).

### 6. Continuity Theorems
- **Intermediate Value Theorem (IVT)**: If $f$ is continuous on a **closed** interval $[a, b]$ and $k$ is any number between $f(a)$ and $f(b)$, then there exists at least one $c \in [a, b]$ such that $f(c) = k$.
  - *Root-finding corollary*: If $f(a) \cdot f(b) < 0$ and $f$ is continuous on $[a,b]$, $f$ has at least one root in $(a, b)$.
- **Extreme Value Theorem (EVT)**: If $f$ is continuous on a closed, bounded interval $[a, b]$, then $f$ attains both an absolute maximum and an absolute minimum on $[a, b]$.

### 7. Relationship Between Continuity and Differentiability
$$\text{Differentiable at } c \implies \text{Continuous at } c$$
$$\text{Not Continuous at } c \implies \text{Not Differentiable at } c$$
**The converse is FALSE!** Continuous at $c$ does **NOT** imply differentiable at $c$.
- **Classic counterexamples**:
  1. $f(x) = |x|$ at $x = 0$: Continuous everywhere, but LHD $= -1 \neq +1 =$ RHD.
  2. **ML/DA Connection — ReLU**: $\text{ReLU}(x) = \max(0, x)$ is continuous everywhere, differentiable for $x \neq 0$, and non-differentiable at $x = 0$ (LHD $= 0$, RHD $= 1$). In deep learning, we use a **subgradient** (typically $0$ or $1$) at $x = 0$.
  3. **Weierstrass function**: Continuous everywhere, differentiable *nowhere*.

### 8. Differentiation Rules & Special Techniques
- **Product Rule**: $(uv)' = u'v + uv'$
- **Quotient Rule**: $(u/v)' = \frac{u'v - uv'}{v^2}$ ($v \neq 0$)
- **Chain Rule**: $\frac{d}{dx}[f(g(x))] = f'(g(x)) \cdot g'(x)$
- **Logarithmic Differentiation**: For $y = [f(x)]^{g(x)}$, take $\ln y = g(x)\ln f(x)$ and differentiate:
  $$\frac{y'}{y} = g'(x)\ln f(x) + g(x)\frac{f'(x)}{f(x)}$$
- **Implicit Differentiation**: For $F(x, y) = 0$, differentiate w.r.t. $x$ treating $y = y(x)$ via chain rule, then solve for $\frac{dy}{dx}$.

---

## D. Mathematical Treatment

### 1. Proof: Differentiability Implies Continuity
**Theorem**: If $f$ is differentiable at $x = c$, then $f$ is continuous at $x = c$.

**Proof**:
We are given that $f'(c) = \lim_{x \to c} \frac{f(x) - f(c)}{x - c}$ exists and is finite.
To show $f$ is continuous at $c$, we must show $\lim_{x \to c} f(x) = f(c)$, which is equivalent to $\lim_{x \to c} [f(x) - f(c)] = 0$.
For $x \neq c$:
$$f(x) - f(c) = \frac{f(x) - f(c)}{x - c} \cdot (x - c)$$
Taking the limit as $x \to c$ and using the Product Law (valid because both limits exist and are finite):
$$\lim_{x \to c} [f(x) - f(c)] = \left(\lim_{x \to c} \frac{f(x) - f(c)}{x - c}\right) \cdot \left(\lim_{x \to c} (x - c)\right) = f'(c) \cdot 0 = 0$$
Thus $\lim_{x \to c} f(x) = f(c)$, so $f$ is continuous at $c$. $\blacksquare$

### 2. Derivation of the $1^\infty$ Exponential Limit Formula
Suppose $\lim_{x \to c} f(x) = 1$ and $\lim_{x \to c} g(x) = \infty$. We want $L = \lim_{x \to c} [f(x)]^{g(x)}$.
Take the natural logarithm (using continuity of $\ln$ for $f(x) > 0$):
$$\ln L = \lim_{x \to c} \ln\left([f(x)]^{g(x)}\right) = \lim_{x \to c} g(x) \ln f(x)$$
Write $f(x) = 1 + (f(x) - 1)$. Since $f(x) - 1 \to 0$, we use the standard limit $\lim_{u \to 0} \frac{\ln(1+u)}{u} = 1$:
$$\ln L = \lim_{x \to c} g(x) \cdot (f(x) - 1) \cdot \frac{\ln(1 + (f(x) - 1))}{f(x) - 1} = \lim_{x \to c} g(x)[f(x) - 1] \cdot 1$$
Therefore:
$$\lim_{x \to c} [f(x)]^{g(x)} = \exp\left(\lim_{x \to c} g(x)[f(x) - 1]\right)$$
**Condition**: Valid whenever $\lim_{x \to c} f(x) = 1$ and $\lim_{x \to c} g(x) = \pm\infty$, and $\lim_{x \to c} g(x)[f(x) - 1]$ exists.

### 3. Derivative of $x^x$ (Why Power Rule Fails!)
**Common Mistake**: Writing $\frac{d}{dx}(x^x) = x \cdot x^{x-1} = x^x$ (treating exponent as constant) or $x^x \ln x$ (treating base as constant). Both are **wrong** because both base and exponent vary!
**Correct Derivation** (for $x > 0$):
Let $y = x^x = e^{x \ln x}$. Differentiating using the chain and product rules:
$$\frac{dy}{dx} = e^{x \ln x} \cdot \frac{d}{dx}(x \ln x) = x^x \left(1 \cdot \ln x + x \cdot \frac{1}{x}\right) = x^x (\ln x + 1)$$

### 4. Subtlety: Differentiable Everywhere, Yet $f'$ Is NOT Continuous!
Consider:
$$f(x) = \begin{cases} x^2 \sin\left(\frac{1}{x}\right), & x \neq 0 \\ 0, & x = 0 \end{cases}$$
- **At $x = 0$**: $f'(0) = \lim_{h \to 0} \frac{h^2 \sin(1/h) - 0}{h} = \lim_{h \to 0} h \sin(1/h) = 0$ (by Squeeze Theorem). So $f'(0) = 0$ exists!
- **For $x \neq 0$**: $f'(x) = 2x \sin(1/x) - \cos(1/x)$.
- **As $x \to 0$**: $\lim_{x \to 0} f'(x)$ **does not exist** because $\cos(1/x)$ oscillates between $-1$ and $1$.
Thus $f$ is differentiable everywhere on $\mathbb{R}$, but $f'$ is discontinuous at $0$!

---

## E. Worked Examples

### Example 1 (Beginner): Algebraic Limit & Indeterminate $0/0$
Evaluate $\lim_{x \to 0} \frac{1 - \cos(2x)}{x \sin(3x)}$.

**Solution**:
Direct substitution gives $\frac{1 - 1}{0 \cdot 0} = \frac{0}{0}$.
Using standard limits $\frac{1 - \cos u}{u^2} \to \frac{1}{2}$ and $\frac{\sin v}{v} \to 1$:
$$\frac{1 - \cos(2x)}{x \sin(3x)} = \frac{\frac{1 - \cos(2x)}{(2x)^2} \cdot 4x^2}{x \cdot \frac{\sin(3x)}{3x} \cdot 3x} = \frac{4}{3} \cdot \frac{\frac{1 - \cos(2x)}{(2x)^2}}{\frac{\sin(3x)}{3x}}$$
Taking the limit as $x \to 0$:
$$L = \frac{4}{3} \cdot \frac{1/2}{1} = \frac{2}{3}$$

### Example 2 (Intermediate): $1^\infty$ Form
Evaluate $\lim_{x \to \infty} \left(\frac{x + 3}{x - 1}\right)^{2x}$.

**Solution**:
As $x \to \infty$, $\frac{x+3}{x-1} \to 1$ and $2x \to \infty$, so this is a $1^\infty$ form.
Using the $1^\infty$ formula $\exp\left(\lim_{x \to \infty} g(x)[f(x) - 1]\right)$:
$$g(x)[f(x) - 1] = 2x \left(\frac{x + 3}{x - 1} - 1\right) = 2x \left(\frac{4}{x - 1}\right) = \frac{8x}{x - 1}$$
Taking the limit as $x \to \infty$: $\lim_{x \to \infty} \frac{8x}{x - 1} = 8$.
Hence, the limit is $e^8$.

### Example 3 (GATE-Level): Piecewise Continuity and Differentiability
Find the values of $a$ and $b$ such that the function
$$f(x) = \begin{cases} a x^2 + b, & x \le 1 \\ 2x + 3, & x > 1 \end{cases}$$
is differentiable at $x = 1$.

**Solution**:
1. **Continuity at $x = 1$** (necessary for differentiability):
   - $\text{LHL} = \lim_{x \to 1^-} (ax^2 + b) = a + b$, and $f(1) = a + b$.
   - $\text{RHL} = \lim_{x \to 1^+} (2x + 3) = 5$.
   - Setting $\text{LHL} = \text{RHL}$ gives: $a + b = 5$.
2. **Differentiability at $x = 1$**:
   - $\text{LHD} = f'_-(1) = \left.\frac{d}{dx}(ax^2 + b)\right|_{x=1} = 2a(1) = 2a$.
   - $\text{RHD} = f'_+(1) = \left.\frac{d}{dx}(2x + 3)\right|_{x=1} = 2$.
   *(Why can we differentiate the pieces directly? Because both pieces are polynomials on $(-\infty, 1]$ and $[1, \infty)$ and $f$ is already continuous at $1$, so by MVT the one-sided difference quotients equal the one-sided limits of the derivatives.)*
   - Setting $\text{LHD} = \text{RHD}$ gives: $2a = 2 \implies a = 1$.
3. Substituting $a = 1$ into $a + b = 5$ gives $b = 4$.
**Answer**: $a = 1, b = 4$.

### Example 4 (Tricky): Differentiability of $(x - 1)|x - 1|$ vs $|x^2 - 4|$
Determine whether $f(x) = (x - 1)|x - 1|$ is differentiable at $x = 1$.

**Solution**:
At $x = 1$, $f(1) = 0$. Using the definition of the derivative:
$$f'(1) = \lim_{h \to 0} \frac{f(1+h) - f(1)}{h} = \lim_{h \to 0} \frac{h|h| - 0}{h} = \lim_{h \to 0} |h| = 0$$
Both $\text{LHD} = 0$ and $\text{RHD} = 0$! So $f(x) = (x - 1)|x - 1|$ **IS differentiable** at $x = 1$, with $f'(1) = 0$.
*(Contrast with $g(x) = |x^2 - 4| = |x-2||x+2|$ at $x = 2$: $\frac{g(2+h)-0}{h} = \frac{|h||4+h|}{h}$, which gives $-4$ as $h \to 0^-$ and $+4$ as $h \to 0^+$, so $g$ is NOT differentiable at $x = 2$.)*

### Example 5 (GATE-Level): Limit via Series / Multiple L'Hôpital
Evaluate $\lim_{x \to 0} \frac{\sin(3x) - 3x}{x^3}$.

**Solution**:
- **Approach 1 (L'Hôpital's Rule)**:
  - Form $\frac{0}{0}$: Differentiate numerator and denominator: $\lim_{x \to 0} \frac{3\cos(3x) - 3}{3x^2} = \lim_{x \to 0} \frac{\cos(3x) - 1}{x^2}$ (still $\frac{0}{0}$).
  - Apply again: $\lim_{x \to 0} \frac{-3\sin(3x)}{2x} = -\frac{9}{2} \lim_{x \to 0} \frac{\sin(3x)}{3x} = -\frac{9}{2}$.
- **Approach 2 (Taylor Series — faster!)**:
  - $\sin(3x) = 3x - \frac{(3x)^3}{3!} + O(x^5) = 3x - \frac{27}{6}x^3 + O(x^5) = 3x - \frac{9}{2}x^3 + O(x^5)$.
  - $\frac{\sin(3x) - 3x}{x^3} = -\frac{9}{2} + O(x^2) \to -\frac{9}{2}$.

---

## F. GATE Problem-Solving

### How Questions Are Framed
- **CS**: Mostly 1-mark or 2-mark NAT/MCQ questions on evaluating limits ($\frac{0}{0}$, $1^\infty$, $\infty - \infty$), finding unknown constants for continuity/differentiability of piecewise functions, or counting points of non-differentiability of functions involving $|g(x)|$, $\max(\cdot)$, or $\lfloor x \rfloor$.
- **DA**: Focuses on single-variable function properties—identifying where a function is continuous vs differentiable (e.g., $\text{ReLU}$, Huber loss, $|x|^p$), checking conditions for differentiability, and asymptotic behavior.

### Common Patterns & Fast Shortcuts
1. **The $|g(x)|$ Rule**: If $g(x)$ is differentiable at $c$ and $g(c) = 0$, then $|g(x)|$ is differentiable at $c$ **if and only if $g'(c) = 0$**.
   - Proof: $\text{RHD} = +g'(c)$ and $\text{LHD} = -g'(c)$; they match iff $g'(c) = 0$.
   - Example: $|x^2 - 4|$ has roots $x = \pm 2$ where $(x^2-4)' = \pm 4 \neq 0$, so NOT differentiable at $\pm 2$. Whereas $|x^3|$ at $0$ has $(x^3)'|_{0} = 0$, so $|x^3|$ IS differentiable at $0$!
2. **Rationalization for $\infty - \infty$ with square roots**: Multiply and divide by the conjugate! E.g., $\sqrt{x^2 + 4x} - x = \frac{4x}{\sqrt{x^2 + 4x} + x} \to \frac{4}{1+1} = 2$ as $x \to +\infty$.
3. **Asymptotic Dominance as $x \to \infty$**:
   $$\ln^a x \ll x^b \ll c^x \ll x! \ll x^x \quad (a, b > 0, c > 1)$$

### Common Traps
1. **Forgetting to check continuity before equating derivatives** in piecewise functions! If $\text{LHD}$ formula $= \text{RHD}$ formula, the function might still have a **jump** discontinuity (e.g., $x^2$ for $x \le 0$ and $x^2 + 5$ for $x > 0$ have matching derivative $0$ at $0$, but are discontinuous and hence NOT differentiable at $0$).
2. **Square root of a square**: $\sqrt{x^2} = |x|$, NOT $x$! As $x \to -\infty$, $\frac{\sqrt{x^2}}{x} = \frac{-x}{x} = -1$.
3. **Applying L'Hôpital's rule blindly** when the expression is not $\frac{0}{0}$ or $\frac{\infty}{\infty}$.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Evaluate $\lim_{x \to 0} \frac{\tan x - \sin x}{x^3}$.
- (A) $0$
- (B) $\frac{1}{2}$
- (C) $1$
- (D) $\frac{1}{6}$

**Solution**:
Factor out $\tan x$ or $\sin x$:
$$\frac{\tan x - \sin x}{x^3} = \frac{\sin x (1/\cos x - 1)}{x^3} = \frac{\sin x}{x} \cdot \frac{1 - \cos x}{x^2} \cdot \frac{1}{\cos x}$$
As $x \to 0$, $\frac{\sin x}{x} \to 1$, $\frac{1 - \cos x}{x^2} \to \frac{1}{2}$, and $\frac{1}{\cos x} \to 1$.
Product $= 1 \cdot \frac{1}{2} \cdot 1 = \frac{1}{2}$.
- **Correct Answer**: **(B)**
- *Why distractors are wrong*: (A) $0$ comes from mistakenly replacing $\tan x \approx x$ and $\sin x \approx x$ at first order without keeping $x^3$ terms. (D) $1/6$ comes from forgetting the $\tan x$ Taylor term $+\frac{x^3}{3}$ and only using $-\sin x$'s $+\frac{x^3}{6}$.

### Q2. [ORIGINAL PRACTICE — NAT, 2 Marks]
Evaluate $\lim_{x \to \infty} \left(\sqrt{x^2 + 4x} - x\right)$.

**Solution**:
This is an $\infty - \infty$ indeterminate form. Multiply and divide by the conjugate $\sqrt{x^2 + 4x} + x$:
$$\lim_{x \to \infty} \frac{(x^2 + 4x) - x^2}{\sqrt{x^2 + 4x} + x} = \lim_{x \to \infty} \frac{4x}{x\sqrt{1 + 4/x} + x} = \lim_{x \to \infty} \frac{4}{\sqrt{1 + 4/x} + 1} = \frac{4}{1 + 1} = 2$$
- **Correct Answer**: `2`

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Let $f(x) = |x^2 - 1| + (x - 1)|x - 1|$. Which of the following statements is/are TRUE?
- (A) $f(x)$ is continuous at $x = 1$.
- (B) $f(x)$ is differentiable at $x = 1$.
- (C) $f(x)$ is continuous at $x = -1$.
- (D) $f(x)$ is differentiable at $x = -1$.

**Solution**:
- Both $|x^2 - 1|$ and $(x-1)|x-1|$ are continuous everywhere on $\mathbb{R}$, so their sum $f(x)$ is continuous everywhere. Thus **(A)** and **(C)** are TRUE.
- At $x = 1$: $(x-1)|x-1|$ is differentiable with derivative $0$. However, $|x^2 - 1|$ has $g(x) = x^2 - 1$ with $g(1) = 0$ and $g'(1) = 2 \neq 0$, so $|x^2 - 1|$ is NOT differentiable at $x = 1$. The sum of a differentiable function and a non-differentiable function at $x=1$ is **not differentiable** at $x=1$. Thus (B) is FALSE.
- At $x = -1$: $(x-1)|x-1| = -(x-1)^2$ near $x = -1$, which is differentiable. Meanwhile, $|x^2 - 1|$ has $g(-1) = 0$ and $g'(-1) = -2 \neq 0$, so $|x^2 - 1|$ is NOT differentiable at $x = -1$. Thus $f$ is NOT differentiable at $x = -1$, so (D) is FALSE.
- **Correct Answers**: **(A), (C)**

### Q4. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Evaluate $\lim_{x \to 1} \frac{x^x - 1}{x - 1}$.
- (A) $0$
- (B) $1$
- (C) $e$
- (D) Does not exist

**Solution**:
Direct substitution gives $\frac{1^1 - 1}{1 - 1} = \frac{0}{0}$.
Notice this is the definition of the derivative of $f(x) = x^x$ at $x = 1$!
Since $f'(x) = x^x(\ln x + 1)$, we have $f'(1) = 1^1(\ln 1 + 1) = 1$.
(Alternatively, L'Hôpital's rule gives $\lim_{x \to 1} \frac{x^x(\ln x + 1)}{1} = 1$.)
- **Correct Answer**: **(B)**
- *Why distractors are wrong*: (A) $0$ happens if you differentiate $x^x$ as $x^x \ln x$ (forgetting the $+1$). (C) $e$ confuses $x^x$ with $(1+x)^{1/x}$.

### Q5. [ORIGINAL PRACTICE — NAT, 2 Marks]
Let $f(x) = \begin{cases} c x + d, & x \le 2 \\ x^2 - 1, & x > 2 \end{cases}$ be differentiable at $x = 2$. Find the value of $c + d$.

**Solution**:
- Continuity at $x = 2$: $\text{LHL} = 2c + d$, $\text{RHL} = 2^2 - 1 = 3 \implies 2c + d = 3$.
- Differentiability at $x = 2$: $\text{LHD} = c$, $\text{RHD} = 2x|_{x=2} = 4 \implies c = 4$.
- Then $2(4) + d = 3 \implies d = -5$.
- Therefore, $c + d = 4 + (-5) = -1$.
- **Correct Answer**: `-1`

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q11` | CS 2024 | MCQ (1M) | Differentiability of max{x, x^3} | `D` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q31` | CS 2025 | NAT (1M) | Continuity and Differentiability of Piecewise Function | `-2.1 to -1.9` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q32` | CS 2026 | NAT (1M) | Continuity of Piecewise Exponential-Logarithmic Function | `3 to 3` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q46` | CS 2026 | MSQ (2M) | Local Extrema & Differentiability of Piecewise Quadratic | `A;C;D` | `PYQ_DATABASE/CS/CS_2026.md` |
| `DA-2025-Q24` | DA 2025 | MSQ (1M) | Differentiability of Composite & Product Functions | `A;B;C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q32` | DA 2025 | NAT (1M) | Limit at Infinity with Radicals | `0.5 to 0.5` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q48` | DA 2025 | MSQ (2M) | ReLU Activation Continuity & Differentiability | `A;C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q59` | DA 2025 | NAT (2M) | Holder/Lipschitz Condition Implying Constant Function | `0 to 0` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q27` | DA 2026 | MSQ (1M) | Cubic Function Roots, Maxima & Minima | `B;D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q35` | DA 2026 | NAT (1M) | Infinite Double Geometric Series | `1 to 1` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q45` | DA 2026 | MCQ (2M) | Limit of Poisson Partial Sum via CLT | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Limit Existence**: $\lim_{x \to c} f(x) = L \iff \text{LHL} = \text{RHL} = L$ (finite).
- **Continuity at $c$**: $f(c)$ defined, $\lim_{x \to c} f(x)$ exists, and $\lim_{x \to c} f(x) = f(c)$.
- **Differentiability at $c$**: $\text{LHD} = \text{RHD}$ (finite), where $f'(c) = \lim_{h \to 0} \frac{f(c+h)-f(c)}{h}$.
- **Hierarchy**: Differentiable $\implies$ Continuous $\implies$ Limit exists. (Converses are FALSE.)
- **7 Indeterminate Forms**: $\frac{0}{0}, \frac{\infty}{\infty}, 0 \cdot \infty, \infty - \infty, 1^\infty, 0^0, \infty^0$.
- **$1^\infty$ Formula**: $\lim [f(x)]^{g(x)} = \exp(\lim g(x)[f(x) - 1])$.
- **Standard Limits ($x \to 0$)**: $\frac{\sin x}{x} \to 1$, $\frac{\tan x}{x} \to 1$, $\frac{1-\cos x}{x^2} \to \frac{1}{2}$, $\frac{e^x-1}{x} \to 1$, $\frac{\ln(1+x)}{x} \to 1$.

### Quick Recall Questions
1. *If $f$ is continuous at $c$, must $f$ be differentiable at $c$?* **No** (e.g., $|x|$ at $0$).
2. *For what values of $x$ is $|x^2 - 9|$ non-differentiable?* **$x = 3$ and $x = -3$** (roots where derivative $\neq 0$).
3. *What is $\lim_{x \to -\infty} \frac{\sqrt{x^2}}{x}$?* **$-1$** (since $\sqrt{x^2} = |x| = -x$ for $x < 0$).

---

## J. Mastery Test

**Instructions**: 5 questions | Time: 15 minutes | Total Marks: 8 | Negative marking: $-1/3$ for 1-mark MCQ, $-2/3$ for 2-mark MCQ; no negative marking for NAT/MSQ.

1. **[1 Mark, MCQ]** What is $\lim_{x \to 0} \frac{e^{3x} - e^{-2x}}{x}$?
   - (A) $1$ $\quad$ (B) $3$ $\quad$ (C) $5$ $\quad$ (D) $0$

2. **[1 Mark, MCQ]** At $x = 0$, the function $f(x) = x |x|$ is:
   - (A) Discontinuous
   - (B) Continuous, but not differentiable
   - (C) Differentiable with $f'(0) = 0$
   - (D) Differentiable with $f'(0) = 1$

3. **[2 Marks, NAT]** Evaluate $\lim_{x \to 0} (1 + 2x)^{3/x} = e^k$. Enter the integer value of $k$.

4. **[2 Marks, MSQ]** Which of the following functions is/are continuous at $x = 0$?
   - (A) $f(x) = \begin{cases} x \sin(1/x), & x \neq 0 \\ 0, & x = 0 \end{cases}$
   - (B) $f(x) = \begin{cases} \sin(1/x), & x \neq 0 \\ 0, & x = 0 \end{cases}$
   - (C) $f(x) = \frac{|x|}{x}$ for $x \neq 0$, $f(0) = 0$
   - (D) $f(x) = \max(0, x)$

5. **[2 Marks, NAT]** Let $f(x) = |x - 1| + |x - 2| + |x^2 - 1|$. How many points in $\mathbb{R}$ are points of non-differentiability of $f$?

### Answer Key & Step-by-Step Solutions
1. **(C) $5$**: $\frac{e^{3x} - 1}{x} - \frac{e^{-2x} - 1}{x} \to 3 - (-2) = 5$.
2. **(C)**: $f'(0) = \lim_{h \to 0} \frac{h|h|}{h} = \lim_{h \to 0} |h| = 0$.
3. **`6`**: $1^\infty$ form: $\exp\left(\lim_{x \to 0} \frac{3}{x}(2x)\right) = e^6$, so $k = 6$.
4. **(A), (D)**: (A) $\lim_{x \to 0} x \sin(1/x) = 0 = f(0)$ by Squeeze Theorem. (B) $\sin(1/x)$ oscillates, limit DNE. (C) Jump discontinuity ($\text{LHL} = -1, \text{RHL} = 1$). (D) ReLU is continuous everywhere.
5. **`3`**: The candidate points are $x = 1$ (from $|x-1|$ and $|x^2-1|$), $x = 2$ (from $|x-2|$), and $x = -1$ (from $|x^2-1|$).
   - At $x = -1$: $|x-1| + |x-2|$ is smooth, $|x^2-1|$ is non-diff $\implies$ non-diff.
   - At $x = 2$: $|x-1| + |x^2-1|$ is smooth, $|x-2|$ is non-diff $\implies$ non-diff.
   - At $x = 1$: Near $x = 1$, $f(x) = |x-1| + (2-x) + |x-1||x+1| = (2-x) + |x-1|(1 + |x+1|)$. Since $1 + |x+1| \to 3 \neq 0$, $\text{RHD} - \text{LHD} = 2(3) = 6 \neq 0 \implies$ non-diff!
   Total = $3$ points ($-1, 1, 2$).

**Mastery Criteria**: Score $\ge 6.5 / 8$ ($\ge 80\%$) without notes before advancing to `02_Mean_Value_Theorem_and_Taylor_Series.md`.
