# Module 03: Standard Discrete & Continuous Distributions, Conditional PDF, $t$ & $\chi^2$ Distributions

## Metadata
- **Syllabus IDs**: `CS-EM-PS-003`, `DA-PS-004`, `DA-PS-005`
- **Paper(s)**: Shared (CS + DA)
- **Sources**: `SRC-001` (GATE CS Official Syllabus), `SRC-002` (GATE DA Official Syllabus), `SRC-005` (MIT 6.042J), `SRC-015` (Bishop PRML), `SRC-017` (IIT Madras / NPTEL Probability and Statistics)

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`CS-EM-PS-003`)**:
  > *"Random variables, Uniform, normal, exponential, Poisson and binomial distributions."*
- **GATE DA (`DA-PS-004`)**:
  > *"random variables, discrete random variables and probability mass functions, uniform, Bernoulli, binomial distribution,"*
- **GATE DA (`DA-PS-005`)**:
  > *"Continuous random variables and probability distribution function, uniform, exponential, Poisson, normal, standard normal, t-distribution, chi-squared distributions, cumulative distribution function, Conditional PDF,"*
  *(Note: The official GATE DA syllabus text lists `Poisson` inside the `DA-PS-005` sentence alongside continuous distributions. Mathematically, the **Poisson distribution is strictly a discrete distribution** supported on $\{0, 1, 2, \dots\}$; we treat it accurately as discrete below while noting its close relationship to the continuous Exponential distribution.)*

### Prerequisites
- [Module 01: Probability Axioms & Bayes' Theorem](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/SHARED_CONCEPTS/Probability_and_Statistics/01_Probability_Axioms_and_Bayes.md)
- [Module 02: Random Variables, Expectation & Variance](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/SHARED_CONCEPTS/Probability_and_Statistics/02_Random_Variables_and_Expectation.md)

### Related CS vs. DA Topics & Depth Distinction
| Distribution / Topic | GATE CS Emphasis | GATE DA Emphasis |
| :--- | :--- | :--- |
| **Uniform, Binomial, Poisson, Exponential, Normal** | Core 5 distributions: PMF/PDF, mean, variance, memoryless property (Exp), 68-95-99.7 rule (Normal), Poisson limit. | All of CS plus **Bernoulli** explicitly, **Standard Normal ($\Phi(z)$)** z-tables/symmetry, and **Central Limit Theorem** framing. |
| **Conditional PDF ($f_{Y \mid X}$)** | Rarely tested beyond 1D conditional events $P(X > a \mid X > b)$. | **Explicitly tested (`DA-PS-005`)**: Joint PDF $f_{X,Y}(x,y)$, marginal PDF $f_X(x)$, conditional PDF $f_{Y \mid X}(y \mid x)$, and independence on rectangular vs. non-rectangular supports. |
| **Chi-squared ($\chi^2_\nu$) & Student's $t_\nu$** | **Not in CS syllabus.** | **Explicitly tested (`DA-PS-005`)**: Definitions from $\mathcal{N}(0,1)$, degrees of freedom $\nu$, mean/variance, tail behavior, and role in hypothesis testing & confidence intervals. |

---

## B. Fundamentals

### 1. Why "Standard" Distributions?
In practice, we rarely invent a brand-new PMF or PDF from scratch for every problem. Instead, real-world random phenomena fall into **canonical families** determined by the *physical or algorithmic mechanism* generating the data:
- **Coin flip (single yes/no)** $\implies$ **Bernoulli**
- **Counting successes in $n$ independent coin flips** $\implies$ **Binomial**
- **Counting rare independent events in a fixed time/space window** $\implies$ **Poisson**
- **Waiting time until the next Poisson event** $\implies$ **Exponential**
- **Completely uninformative / equally likely over a range** $\implies$ **Uniform**
- **Sum/average of many small independent effects** $\implies$ **Normal (Gaussian)**
- **Sum of squared standard normals (variance estimation / goodness-of-fit)** $\implies$ **Chi-squared ($\chi^2$)**
- **Normalized sample mean when population variance $\sigma^2$ is unknown** $\implies$ **Student's $t$**

```
Bernoulli(p) ---[sum of n i.i.d.]---> Binomial(n, p)
                                          |
                                 [n -> inf, np = lambda]
                                          v
Exponential(lambda) <--[inter-arrival]-- Poisson(lambda)

N(0, 1) ---[sum of k squares]---> Chi-Squared(k)
   |                                    |
   +----------[Z / sqrt(V/nu)]----------+---> Student's t(nu)
```

---

## C. Complete Conceptual Coverage

### 1. Discrete Distributions

#### (a) Discrete Uniform: $X \sim \text{Uniform}\{a, a+1, \dots, b\}$
Let $n = b - a + 1$ be the number of integers in $[a, b]$.
- **PMF**: $p(x) = \frac{1}{n}$ for $x \in \{a, a+1, \dots, b\}$.
- **Mean**: $E[X] = \frac{a + b}{2}$.
- **Variance**: $\text{Var}(X) = \frac{n^2 - 1}{12}$.

#### (b) Bernoulli: $X \sim \text{Bernoulli}(p)$ ($0 \le p \le 1$)
Models a single trial with outcome $1$ (success, prob $p$) or $0$ (failure, prob $q = 1 - p$).
- **PMF**: $p(1) = p$, $p(0) = 1 - p$ (compactly: $p^x (1-p)^{1-x}$ for $x \in \{0, 1\}$).
- **Mean**: $E[X] = p$.
- **Variance**: $\text{Var}(X) = p(1 - p)$. (Maximum variance is $1/4$ at $p = 0.5$.)

#### (c) Binomial: $X \sim \text{Binomial}(n, p)$
Number of successes in $n$ **independent** $\text{Bernoulli}(p)$ trials.
- **PMF**: $P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}$ for $k \in \{0, 1, \dots, n\}$.
- **Mean**: $E[X] = np$.
- **Variance**: $\text{Var}(X) = np(1 - p)$.
- **Mode**: $\lfloor (n+1)p \rfloor$ (if $(n+1)p$ is an integer, both $(n+1)p$ and $(n+1)p - 1$ are modes).
- **Additive Property**: If $X \sim \text{Bin}(n_1, p)$ and $Y \sim \text{Bin}(n_2, p)$ are independent (same $p$!), then $X + Y \sim \text{Bin}(n_1 + n_2, p)$.

#### (d) Poisson: $X \sim \text{Poisson}(\lambda)$ ($\lambda > 0$)
Number of events occurring in a fixed interval of time/space when events occur independently at a constant average rate $\lambda$.
- **PMF**: $P(X = k) = \frac{e^{-\lambda} \lambda^k}{k!}$ for $k \in \{0, 1, 2, \dots\}$.
- **Mean & Variance**: $E[X] = \lambda$ and $\text{Var}(X) = \lambda$ (equal mean and variance!).
- **Additive Property**: If $X \sim \text{Poisson}(\lambda_1)$ and $Y \sim \text{Poisson}(\lambda_2)$ are independent, then $X + Y \sim \text{Poisson}(\lambda_1 + \lambda_2)$.
- **Poisson Approximation to Binomial**: When $n$ is large ($n \ge 20$) and $p$ is small ($p \le 0.05$) with $\lambda = np$, $\text{Binomial}(n, p) \approx \text{Poisson}(\lambda)$.

---

### 2. Continuous Distributions

#### (a) Continuous Uniform: $X \sim U(a, b)$ ($a < b$)
- **PDF**: $f(x) = \frac{1}{b - a}$ for $x \in [a, b]$ (or $(a, b)$), and $0$ otherwise.
- **CDF**: $F(x) = \begin{cases} 0 & x < a \\ \frac{x - a}{b - a} & a \le x \le b \\ 1 & x > b \end{cases}$
- **Mean**: $E[X] = \frac{a + b}{2}$.
- **Variance**: $\text{Var}(X) = \frac{(b - a)^2}{12}$.

#### (b) Exponential: $X \sim \text{Exp}(\lambda)$ ($\lambda > 0$, rate parameter)
Models the continuous waiting time between consecutive events in a Poisson process of rate $\lambda$.
- **PDF**: $f(x) = \lambda e^{-\lambda x}$ for $x \ge 0$, and $0$ for $x < 0$.
- **CDF**: $F(x) = 1 - e^{-\lambda x}$ for $x \ge 0$.
- **Survival Function**: $P(X > x) = 1 - F(x) = e^{-\lambda x}$ for $x \ge 0$.
- **Mean**: $E[X] = \frac{1}{\lambda}$. (Watch out: some textbooks parameterize by scale $\beta = 1/\lambda$, so $E[X]=\beta$! Always check whether the parameter is rate $\lambda$ or mean $\beta$.)
- **Variance**: $\text{Var}(X) = \frac{1}{\lambda^2}$. (Notice $\text{SD}(X) = \text{Mean}(X) = 1/\lambda$.)
- **Memoryless Property**: For all $s, t \ge 0$:
  $$P(X > s + t \mid X > s) = P(X > t)$$
  *(Exponential is the **unique** continuous distribution with the memoryless property; Geometric is the unique discrete one.)*
- **Minimum of Independent Exponentials**: If $X_1 \sim \text{Exp}(\lambda_1), \dots, X_n \sim \text{Exp}(\lambda_n)$ are independent, then
  $$\min(X_1, \dots, X_n) \sim \text{Exp}\left(\sum_{i=1}^n \lambda_i\right)$$

#### (c) Normal (Gaussian) & Standard Normal: $X \sim \mathcal{N}(\mu, \sigma^2)$
- **PDF**: $f(x) = \frac{1}{\sqrt{2\pi}\sigma} \exp\left(-\frac{(x - \mu)^2}{2\sigma^2}\right)$ for $x \in (-\infty, \infty)$.
- **Standard Normal ($Z \sim \mathcal{N}(0, 1)$)**: $\phi(z) = \frac{1}{\sqrt{2\pi}} e^{-z^2/2}$, CDF $\Phi(z) = \int_{-\infty}^z \phi(t)\,dt$.
  - **Symmetry**: $\Phi(-z) = 1 - \Phi(z)$, and $\Phi(0) = 0.5$.
- **Standardization**: If $X \sim \mathcal{N}(\mu, \sigma^2)$, then $Z = \frac{X - \mu}{\sigma} \sim \mathcal{N}(0, 1)$.
- **Empirical (68–95–99.7) Rule**:
  - $P(|X - \mu| \le 1\sigma) \approx 0.6827$ ($\approx 68\%$)
  - $P(|X - \mu| \le 2\sigma) \approx 0.9545$ ($\approx 95\%$)
  - $P(|X - \mu| \le 3\sigma) \approx 0.9973$ ($\approx 99.7\%$)
- **Linear Combination**: If $X_1 \sim \mathcal{N}(\mu_1, \sigma_1^2)$ and $X_2 \sim \mathcal{N}(\mu_2, \sigma_2^2)$ are **independent**, then for any constants $a, b, c$:
  $$aX_1 + bX_2 + c \sim \mathcal{N}\big(a\mu_1 + b\mu_2 + c,\; a^2\sigma_1^2 + b^2\sigma_2^2\big)$$
- **Central Limit Theorem (CLT)**: If $X_1, \dots, X_n$ are i.i.d. with finite mean $\mu$ and variance $\sigma^2 > 0$, then as $n \to \infty$:
  $$\frac{\bar{X}_n - \mu}{\sigma / \sqrt{n}} \xrightarrow{d} \mathcal{N}(0, 1)$$

---

### 3. DA-Specific Topics (`DA-PS-005`)

#### (a) Conditional PDF & Joint Continuous Distributions
Given a joint PDF $f_{X,Y}(x, y)$:
- **Marginal PDF**: $f_X(x) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,dy$, and $f_Y(y) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,dx$.
- **Conditional PDF of $Y$ given $X = x$** (for $x$ with $f_X(x) > 0$):
  $$f_{Y \mid X}(y \mid x) = \frac{f_{X,Y}(x, y)}{f_X(x)}$$
  *(Notice $\int_{-\infty}^{\infty} f_{Y \mid X}(y \mid x)\,dy = \frac{1}{f_X(x)} \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,dy = 1$, so $f_{Y \mid X}(\cdot \mid x)$ is a genuine 1D PDF for each fixed $x$!)*
- **Independence**: $X$ and $Y$ are independent iff $f_{X,Y}(x, y) = f_X(x) f_Y(y)$ for all $(x, y)$.
  - **Crucial Support Check**: If the support where $f_{X,Y} > 0$ is **not a Cartesian product** (e.g., triangle $0 < x < y < 1$, or disk $x^2 + y^2 \le 1$), $X$ and $Y$ are **immediately dependent**!

#### (b) Chi-Squared Distribution: $W \sim \chi^2_k$ ($k \in \mathbb{Z}^+$ degrees of freedom)
- **Definition**: If $Z_1, Z_2, \dots, Z_k \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, 1)$, then
  $$W = \sum_{i=1}^k Z_i^2 \sim \chi^2_k$$
- **Support**: $[0, \infty)$ (right-skewed; approaches Normal as $k \to \infty$ by CLT).
- **Mean**: $E[W] = k$.
- **Variance**: $\text{Var}(W) = 2k$.
- **Additive Property**: If $W_1 \sim \chi^2_{k_1}$ and $W_2 \sim \chi^2_{k_2}$ are independent, then $W_1 + W_2 \sim \chi^2_{k_1 + k_2}$.
- **Sampling Variance Connection**: For i.i.d. $X_1, \dots, X_n \sim \mathcal{N}(\mu, \sigma^2)$, $\frac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}$.

#### (c) Student's $t$-Distribution: $T \sim t_\nu$ ($\nu > 0$ degrees of freedom)
- **Definition**: If $Z \sim \mathcal{N}(0, 1)$ and $V \sim \chi^2_\nu$ are **independent**, then
  $$T = \frac{Z}{\sqrt{V / \nu}} \sim t_\nu$$
- **Properties**:
  - Symmetric, bell-shaped around $0$, with **heavier tails** than $\mathcal{N}(0, 1)$ (more probability in the extremes because $V$ in the denominator introduces extra uncertainty).
  - **Mean**: $E[T] = 0$ (for $\nu > 1$; undefined for $\nu = 1$, which is the Cauchy distribution!).
  - **Variance**: $\text{Var}(T) = \frac{\nu}{\nu - 2}$ (for $\nu > 2$; infinite for $1 < \nu \le 2$). Notice $\frac{\nu}{\nu-2} > 1$, reflecting heavier tails than $\mathcal{N}(0,1)$.
  - **Limit**: As $\nu \to \infty$, $t_\nu \xrightarrow{d} \mathcal{N}(0, 1)$.
  - **Use in Statistics / DA**: Used when estimating the mean of a normal population with **unknown $\sigma$**: $\frac{\bar{X} - \mu}{S / \sqrt{n}} \sim t_{n-1}$.

---

## D. Mathematical Treatment

### 1. Deriving Binomial Mean & Variance via Indicator RVs
Write $X = \sum_{i=1}^n I_i$, where $I_i \sim \text{Bernoulli}(p)$ are independent.
- $E[I_i] = 1 \cdot p + 0 \cdot (1-p) = p$.
- $\text{Var}(I_i) = E[I_i^2] - (E[I_i])^2 = p - p^2 = p(1 - p)$ (since $I_i^2 = I_i$).
- By linearity of expectation: $E[X] = \sum_{i=1}^n E[I_i] = np$.
- By independence: $\text{Var}(X) = \sum_{i=1}^n \text{Var}(I_i) = np(1 - p)$.

### 2. Deriving Poisson PMF as the Limit of Binomial($n, \lambda/n$)
Let $p = \lambda / n$ with $\lambda > 0$ fixed, and take $n \to \infty$:
$$P(X = k) = \binom{n}{k} \left(\frac{\lambda}{n}\right)^k \left(1 - \frac{\lambda}{n}\right)^{n - k} = \frac{n(n-1)\cdots(n-k+1)}{n^k} \cdot \frac{\lambda^k}{k!} \cdot \left(1 - \frac{\lambda}{n}\right)^n \cdot \left(1 - \frac{\lambda}{n}\right)^{-k}$$
As $n \to \infty$:
- $\frac{n(n-1)\cdots(n-k+1)}{n^k} = 1 \cdot \left(1 - \frac{1}{n}\right) \cdots \left(1 - \frac{k-1}{n}\right) \to 1$.
- $\left(1 - \frac{\lambda}{n}\right)^n \to e^{-\lambda}$, and $\left(1 - \frac{\lambda}{n}\right)^{-k} \to 1$.
Thus $P(X = k) \to \frac{e^{-\lambda} \lambda^k}{k!}$.
Check normalization: $\sum_{k=0}^\infty \frac{e^{-\lambda} \lambda^k}{k!} = e^{-\lambda} \sum_{k=0}^\infty \frac{\lambda^k}{k!} = e^{-\lambda} \cdot e^{\lambda} = 1$.

### 3. Deriving Exponential Memoryless Property & Mean/Variance
For $X \sim \text{Exp}(\lambda)$ and $s, t \ge 0$:
$$P(X > s + t \mid X > s) = \frac{P(X > s + t \text{ and } X > s)}{P(X > s)} = \frac{P(X > s + t)}{P(X > s)} = \frac{e^{-\lambda(s+t)}}{e^{-\lambda s}} = e^{-\lambda t} = P(X > t)$$
**Mean** (integration by parts with $u = x$, $dv = \lambda e^{-\lambda x}dx \implies v = -e^{-\lambda x}$):
$$E[X] = \int_0^\infty x \lambda e^{-\lambda x}\,dx = \Big[-x e^{-\lambda x}\Big]_0^\infty + \int_0^\infty e^{-\lambda x}\,dx = 0 + \left[-\frac{e^{-\lambda x}}{\lambda}\right]_0^\infty = \frac{1}{\lambda}$$
**Second moment** ($u = x^2$, $dv = \lambda e^{-\lambda x}dx$):
$$E[X^2] = \int_0^\infty x^2 \lambda e^{-\lambda x}\,dx = 0 + \int_0^\infty 2x e^{-\lambda x}\,dx = \frac{2}{\lambda} E[X] = \frac{2}{\lambda^2}$$
$$\implies \text{Var}(X) = E[X^2] - (E[X])^2 = \frac{2}{\lambda^2} - \frac{1}{\lambda^2} = \frac{1}{\lambda^2}$$

### 4. Deriving the Gaussian Integral $\int_{-\infty}^\infty e^{-z^2/2}\,dz = \sqrt{2\pi}$
Let $I = \int_{-\infty}^\infty e^{-z^2/2}\,dz$. Then:
$$I^2 = \left(\int_{-\infty}^\infty e^{-x^2/2}\,dx\right)\left(\int_{-\infty}^\infty e^{-y^2/2}\,dy\right) = \int_{-\infty}^\infty \int_{-\infty}^\infty e^{-(x^2+y^2)/2}\,dx\,dy$$
Switch to polar coordinates ($x = r\cos\theta$, $y = r\sin\theta$, $dx\,dy = r\,dr\,d\theta$):
$$I^2 = \int_0^{2\pi} \int_0^\infty e^{-r^2/2} r\,dr\,d\theta = 2\pi \Big[-e^{-r^2/2}\Big]_0^\infty = 2\pi(1) = 2\pi \implies I = \sqrt{2\pi}$$

### 5. Deriving $\chi^2_k$ Mean & Variance
Let $W = \sum_{i=1}^k Z_i^2$ with $Z_i \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, 1)$.
- $E[Z_i^2] = \text{Var}(Z_i) + (E[Z_i])^2 = 1 + 0 = 1 \implies E[W] = k \cdot 1 = k$.
- For $\mathcal{N}(0, 1)$, $E[Z_i^4] = 3$ (by integration by parts: $\int z^3 \cdot z e^{-z^2/2}dz = 3 \int z^2 e^{-z^2/2}dz = 3$).
- $\text{Var}(Z_i^2) = E[Z_i^4] - (E[Z_i^2])^2 = 3 - 1^2 = 2$.
- By independence: $\text{Var}(W) = \sum_{i=1}^k \text{Var}(Z_i^2) = 2k$.

---

## E. Worked Examples

### Example 1 (Beginner — Binomial Distribution)
A biased coin has $P(\text{Head}) = 0.6$. If flipped $5$ times independently, what is the probability of getting **at least 4 Heads**?

**Solution**:
Let $X \sim \text{Binomial}(5, 0.6)$.
$$P(X \ge 4) = P(X = 4) + P(X = 5) = \binom{5}{4}(0.6)^4(0.4)^1 + \binom{5}{5}(0.6)^5(0.4)^0$$
$$= 5(0.1296)(0.4) + 1(0.07776) = 0.2592 + 0.07776 = \mathbf{0.33696}$$

---

### Example 2 (Intermediate — Poisson Distribution)
A web server receives requests according to a Poisson process with an average rate of $\lambda = 3$ requests per minute. What is the probability that it receives **at least 2 requests** in a 1-minute interval?

**Solution**:
Let $X \sim \text{Poisson}(3)$.
$$P(X \ge 2) = 1 - P(X = 0) - P(X = 1) = 1 - \frac{e^{-3} 3^0}{0!} - \frac{e^{-3} 3^1}{1!} = 1 - 4e^{-3} \approx 1 - 4(0.04979) \approx \mathbf{0.8009}$$

---

### Example 3 (GATE-Level — Exponential Memoryless & Minimum)
A system has two independent components $A$ and $B$ whose lifetimes follow $\text{Exp}(\lambda_1 = 0.2\text{ hr}^{-1})$ and $\text{Exp}(\lambda_2 = 0.3\text{ hr}^{-1})$. The system works only while **both** components work ($T = \min(A, B)$).
1. Find the expected lifetime $E[T]$ of the system.
2. Given that the system has already survived $1$ hour, what is the probability it survives past $4$ hours?

**Solution**:
1. $T = \min(A, B) \sim \text{Exp}(\lambda_1 + \lambda_2) = \text{Exp}(0.5)$. Thus $E[T] = \frac{1}{0.5} = \mathbf{2\text{ hours}}$.
2. By the memoryless property of $T \sim \text{Exp}(0.5)$:
   $$P(T > 4 \mid T > 1) = P(T > 3) = e^{-0.5 \times 3} = e^{-1.5} \approx \mathbf{0.2231}$$

---

### Example 4 (GATE-Level, DA Emphasis — Conditional PDF on Non-Rectangular Support)
Let $(X, Y)$ have joint PDF $f_{X,Y}(x, y) = 8xy$ for $0 < x < y < 1$, and $0$ otherwise.
1. Are $X$ and $Y$ independent?
2. Find the conditional PDF $f_{X \mid Y}(x \mid y)$ for $0 < y < 1$.
3. Compute $E[X \mid Y = 0.5]$.

**Solution**:
1. **No**, because the support $\{0 < x < y < 1\}$ is a triangle (non-rectangular).
2. Marginal $f_Y(y)$: For a fixed $y \in (0, 1)$, $x$ ranges from $0$ to $y$:
   $$f_Y(y) = \int_0^y 8xy\,dx = 8y \left[\frac{x^2}{2}\right]_0^y = 4y^3 \quad (0 < y < 1)$$
   Conditional PDF:
   $$f_{X \mid Y}(x \mid y) = \frac{f_{X,Y}(x, y)}{f_Y(y)} = \frac{8xy}{4y^3} = \frac{2x}{y^2} \quad \text{for } 0 < x < y$$
3. At $y = 0.5$: $f_{X \mid Y}(x \mid 0.5) = \frac{2x}{0.25} = 8x$ for $0 < x < 0.5$.
   $$E[X \mid Y = 0.5] = \int_0^{0.5} x (8x)\,dx = 8 \left[\frac{x^3}{3}\right]_0^{0.5} = \frac{8(0.125)}{3} = \frac{1}{3} \approx \mathbf{0.3333}$$

---

## F. GATE Problem-Solving

### Common Patterns & Shortcuts
1. **Poisson Rate Scaling**: If events arrive at rate $\lambda$ per hour, then in $t$ hours the count is $\text{Poisson}(\lambda t)$.
2. **Normal Symmetry**: Never memorize $z$-tables for GATE; GATE either gives $\Phi(z)$ values or uses $z \in \{0, \pm 1, \pm 2, \pm 3\}$ (68–95–99.7 rule). Remember $\Phi(-z) = 1 - \Phi(z)$ and $P(|Z| \le z) = 2\Phi(z) - 1$.
3. **$\chi^2$ & $t$ Recognition**: Whenever you see $\sum Z_i^2$ for i.i.d. standard normals, immediately think $\chi^2_k$ with mean $k$ and variance $2k$. Whenever you see $\frac{Z}{\sqrt{V/\nu}}$, think $t_\nu$.
4. **Uniform Conditional Probability**: If $X \sim U(a, b)$, conditioning $X$ on a sub-interval $(c, d) \subseteq (a, b)$ simply gives $U(c, d)$!

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [NAT — Binomial Parameter Recovery] *(ORIGINAL PRACTICE)*
Let $X \sim \text{Binomial}(n, p)$ with $E[X] = 12$ and $\text{Var}(X) = 8$. Find $n$.

<details>
<summary><b>Solution</b></summary>

- $\frac{\text{Var}(X)}{E[X]} = \frac{np(1-p)}{np} = 1 - p = \frac{8}{12} = \frac{2}{3} \implies p = \frac{1}{3}$.
- Since $np = 12$, $n = \frac{12}{1/3} = \mathbf{36}$.

</details>

---

### Q2. [NAT — Poisson Distribution] *(ORIGINAL PRACTICE)*
Let $X \sim \text{Poisson}(\lambda)$ ($\lambda > 0$) satisfy $P(X = 1) = P(X = 2)$. Find $\text{Var}(3X + 1)$.

<details>
<summary><b>Solution</b></summary>

- $P(X=1) = P(X=2) \implies \frac{e^{-\lambda}\lambda^1}{1!} = \frac{e^{-\lambda}\lambda^2}{2!} \implies \lambda = \frac{\lambda^2}{2} \implies \lambda = 2$ (since $\lambda > 0$).
- For $\text{Poisson}(2)$, $\text{Var}(X) = \lambda = 2$.
- $\text{Var}(3X + 1) = 3^2 \text{Var}(X) = 9 \times 2 = \mathbf{18}$.

</details>

---

### Q3. [NAT — `DA-PS-005` Chi-Squared Distribution] *(ORIGINAL PRACTICE)*
Let $Z_1, Z_2, Z_3, Z_4$ be i.i.d. $\mathcal{N}(0, 1)$ random variables, and define $W = Z_1^2 + Z_2^2 + Z_3^2 + Z_4^2$. Find $E[W^2]$.

<details>
<summary><b>Solution</b></summary>

- $W \sim \chi^2_4$, so $E[W] = 4$ and $\text{Var}(W) = 2(4) = 8$.
- Using $\text{Var}(W) = E[W^2] - (E[W])^2$:
  $$E[W^2] = \text{Var}(W) + (E[W])^2 = 8 + 4^2 = \mathbf{24}$$
- *Distractor note*: Confusing $E[W^2]$ with $\text{Var}(W) = 8$ or $(E[W])^2 = 16$ is a classic trap.

</details>

---

### Q4. [NAT — `DA-PS-005` Student's $t$-Distribution] *(ORIGINAL PRACTICE)*
Let $T$ follow a Student's $t$-distribution with $\nu = 6$ degrees of freedom. Find $\text{Var}(T)$.

<details>
<summary><b>Solution</b></summary>

- For $T \sim t_\nu$ with $\nu > 2$, $\text{Var}(T) = \frac{\nu}{\nu - 2} = \frac{6}{6 - 2} = \mathbf{1.5}$.

</details>

---

### Q5. [MSQ — Properties of Standard Distributions] *(ORIGINAL PRACTICE)*
Which of the following statements is/are **TRUE**?
- (A) If $X \sim \text{Poisson}(\lambda_1)$ and $Y \sim \text{Poisson}(\lambda_2)$ are independent, then $X + Y \sim \text{Poisson}(\lambda_1 + \lambda_2)$.
- (B) If $X \sim \text{Binomial}(n_1, p_1)$ and $Y \sim \text{Binomial}(n_2, p_2)$ are independent with $p_1 \ne p_2$, then $X + Y$ follows a Binomial distribution.
- (C) The Exponential distribution is the only continuous distribution with the memoryless property.
- (D) As degrees of freedom $\nu \to \infty$, the Student's $t_\nu$ distribution converges to $\mathcal{N}(0, 1)$.

<details>
<summary><b>Solution</b></summary>

- **(A) TRUE**: Additive property of independent Poissons.
- **(B) FALSE**: $X + Y$ is Binomial only when $p_1 = p_2$.
- **(C) TRUE**: Uniqueness of the memoryless property among continuous RVs.
- **(D) TRUE**: $t_\nu \xrightarrow{d} \mathcal{N}(0, 1)$ as $\nu \to \infty$.
- **Answer**: **(A), (C), (D)**

</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2025-Q56` | CS 2025 | NAT (2M) | Independent Bit Error Probability Over Noisy Channel | `0.949 to 0.952` | `PYQ_DATABASE/CS/CS_2025.md` |
| `DA-2024-Q11` | DA 2024 | MCQ (1M) | Poisson & Standard Normal Mean and Variance | `A` | `PYQ_DATABASE/DA/GATE_DA_2024.md` |
| `DA-2025-Q19` | DA 2025 | MCQ (1M) | Continuous RV CDF & Median | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q20` | DA 2025 | MCQ (1M) | Linear Transformation of Standard Normal RV | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q21` | DA 2025 | MCQ (1M) | Exponential Distribution Tail Probability | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q36` | DA 2025 | MCQ (2M) | Chi-Squared(1) Variance from Standard Normal Squared | `B` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q39` | DA 2025 | MCQ (2M) | Probability from Continuous CDF | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q40` | DA 2025 | MCQ (2M) | Sum of i.i.d. Bernoulli RVs (Binomial / CLT) | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q41` | DA 2025 | MCQ (2M) | Floor of Exponential RV (Geometric Distribution) | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q54` | DA 2025 | MSQ (2M) | Sample Proportion Estimator Properties | `A;C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q61` | DA 2025 | NAT (2M) | Binomial Distribution Expectation/Variance with Replacement | `66.6 to 66.7` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q28` | DA 2026 | MSQ (1M) | Standard Normal vs t_1 (Cauchy) Tail Comparison | `A;C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q34` | DA 2026 | NAT (1M) | Memoryless Property of Exponential Distribution | `0.34 to 0.36` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q44` | DA 2026 | MCQ (2M) | Variance of Product of Independent Bernoulli & Normal RVs | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q53` | DA 2026 | MSQ (2M) | Distribution of Sample Mean & Variance of Normal RVs | `A;B;C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q54` | DA 2026 | MSQ (2M) | Properties of Discrete RV CDF | `B;C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q63` | DA 2026 | NAT (2M) | Correlation of X ~ U(-1,1) and Y|X ~ U(x^2-0.1, x^2+0.1) | `0 to 0` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q64` | DA 2026 | NAT (2M) | Joint Probability of Row & Column Sums in Bernoulli Matrix | `0.08 to 0.12` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Distribution Summary Sheet
| Distribution | Type | Parameters | Mean | Variance | Key Property |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Bernoulli($p$)** | Disc | $p \in [0,1]$ | $p$ | $p(1-p)$ | Single trial |
| **Binomial($n,p$)** | Disc | $n \in \mathbb{Z}^+, p$ | $np$ | $np(1-p)$ | Sum of $n$ i.i.d. $\text{Bern}(p)$ |
| **Poisson($\lambda$)** | Disc | $\lambda > 0$ | $\lambda$ | $\lambda$ | Rare events; $\text{Mean} = \text{Var}$ |
| **Uniform($a,b$)** | Cont | $a < b$ | $\frac{a+b}{2}$ | $\frac{(b-a)^2}{12}$ | Constant PDF $\frac{1}{b-a}$ |
| **Exponential($\lambda$)** | Cont | $\lambda > 0$ | $\frac{1}{\lambda}$ | $\frac{1}{\lambda^2}$ | Memoryless; $\min \sim \text{Exp}(\sum \lambda_i)$ |
| **Normal($\mu,\sigma^2$)** | Cont | $\mu, \sigma > 0$ | $\mu$ | $\sigma^2$ | 68–95–99.7; closed under linear comb. |
| **Chi-Squared($k$)** | Cont | $k \in \mathbb{Z}^+$ | $k$ | $2k$ | $\sum_{i=1}^k Z_i^2$, $Z_i \stackrel{\text{iid}}{\sim} \mathcal{N}(0,1)$ |
| **Student's $t_\nu$** | Cont | $\nu > 0$ | $0$ ($\nu>1$) | $\frac{\nu}{\nu-2}$ ($\nu>2$) | $\frac{Z}{\sqrt{V/\nu}}$; heavier tails than $\mathcal{N}(0,1)$ |

---

## J. Mastery Test
**Time**: 15 Minutes | **Total Marks**: 8

1. **[1 Mark, NAT]** Let $X \sim U(2, 10)$. Find $P(X > 4 \mid X < 8)$ (round to 4 decimal places).
2. **[2 Marks, NAT]** An electronic component has an exponentially distributed lifetime with mean $5$ years. Find the probability that it lasts more than $10$ years (round to 4 decimal places; use $e^{-2} \approx 0.1353$).
3. **[2 Marks, NAT]** Let $X_1 \sim \mathcal{N}(10, 4)$ and $X_2 \sim \mathcal{N}(15, 9)$ be independent. Find the **standard deviation** of $Y = 2X_1 - X_2$.
4. **[2 Marks, NAT]** Let $X \sim \chi^2_{10}$ and $Y \sim \chi^2_6$ be independent. Find $\text{Var}(X + Y)$.
5. **[1 Mark, MCQ]** Which distribution has **mean equal to variance**?
   - (A) Binomial (B) Exponential (C) Poisson (D) Student's $t$

### Answer Key & Solutions
1. **0.6667** ($2/3$): $P(X > 4 \mid X < 8) = \frac{P(4 < X < 8)}{P(X < 8)} = \frac{(8-4)/8}{(8-2)/8} = \frac{4}{6} = \frac{2}{3} \approx 0.6667$.
2. **0.1353**: $E[X] = 1/\lambda = 5 \implies \lambda = 0.2$. $P(X > 10) = e^{-0.2 \times 10} = e^{-2} \approx 0.1353$.
3. **5**: $\text{Var}(2X_1 - X_2) = 2^2 \text{Var}(X_1) + (-1)^2 \text{Var}(X_2) = 4(4) + 1(9) = 25 \implies \text{SD}(Y) = \sqrt{25} = 5$.
4. **32**: $X + Y \sim \chi^2_{10+6} = \chi^2_{16}$, so $\text{Var}(X + Y) = 2(16) = 32$.
5. **(C)**: $\text{Poisson}(\lambda)$ has $E[X] = \text{Var}(X) = \lambda$.

**Mastery Criteria**: Score $\ge 6.5 / 8$ ($\ge 80\%$) without notes.
