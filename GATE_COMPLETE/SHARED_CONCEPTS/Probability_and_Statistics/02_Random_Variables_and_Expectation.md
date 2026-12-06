# Module 02: Random Variables, Expectation, Variance, Covariance & Descriptive Statistics

## Metadata
- **Syllabus IDs**: `CS-EM-PS-002`, `CS-EM-PS-004`, `DA-PS-003`
- **Paper(s)**: Shared (CS + DA)
- **Sources**: `SRC-001` (GATE CS Official Syllabus), `SRC-002` (GATE DA Official Syllabus), `SRC-005` (MIT 6.042J), `SRC-015` (Bishop PRML), `SRC-017` (IIT Madras / NPTEL Probability and Statistics)

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`CS-EM-PS-002`)**:
  > *"Random variables, Uniform, normal, exponential, Poisson and binomial distributions."* *(Note: This module covers the foundational theory of Random Variables, PMF, PDF, and CDF; the five named standard distributions are covered in Module 03.)*
- **GATE CS (`CS-EM-PS-004`)**:
  > *"Mean, median, mode and standard deviation."*
- **GATE DA (`DA-PS-003`)**:
  > *"conditional expectation and variance, mean, median, mode and standard deviation, correlation, and covariance,"*

### Prerequisites
- [Module 01: Probability Axioms & Bayes' Theorem](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/SHARED_CONCEPTS/Probability_and_Statistics/01_Probability_Axioms_and_Bayes.md) (`CS-EM-PS-001`, `DA-PS-001`, `DA-PS-002`).
- Single-variable calculus (differentiation and definite/improper integration for continuous RVs).

### Related CS vs. DA Topics & Depth Distinction
| Topic | GATE CS Emphasis | GATE DA Emphasis |
| :--- | :--- | :--- |
| **Random Variables (PMF, PDF, CDF)** | Single-variable PMF/PDF/CDF, finding normalization constants, computing $E[X]$ and $\text{Var}(X)$. | Single + **joint** PMF/PDF, marginalization, and transformations $Y = g(X)$ for feature engineering & ML theory. |
| **Descriptive Statistics** | Mean, median, mode, standard deviation of raw datasets and simple frequency tables. | All of CS plus **loss-function interpretation** (mean minimizes $L_2$, median minimizes $L_1$), **Bessel's correction** ($n-1$ vs $n$), and robustness to outliers. |
| **Covariance & Correlation** | Rarely tested directly beyond $\text{Var}(X+Y) = \text{Var}(X)+\text{Var}(Y)$ for independent RVs. | **Explicitly tested (`DA-PS-003`)**: $\text{Cov}(X,Y)$, Pearson $\rho_{X,Y} \in [-1,1]$, uncorrelated $\not\implies$ independent, variance of linear combinations. |
| **Conditional Expectation & Variance** | Mostly skipped or reduced to simple 2-step conditioning. | **Explicitly tested (`DA-PS-003`)**: $E[Y \mid X]$ as a random variable, **Law of Iterated Expectations** (Adam's Law), and **Law of Total Variance** (Eve's Law). |

---

## B. Fundamentals

### 1. Why Do We Need Random Variables?
Sample spaces can be messy and non-numeric: $\Omega = \{\text{Head-Tail}, \text{Tail-Head}, \dots\}$, or $\Omega = \{\text{Spam}, \text{Not Spam}\}$. We cannot take the average of "Head" and "Tail" directly.
A **Random Variable (RV)** maps every outcome $\omega \in \Omega$ to a **real number** $X(\omega) \in \mathbb{R}$ so we can apply algebra, calculus, and statistics.

> **Crucial Clarification**: A random variable is **neither random nor a variable** in the algebraic sense—it is a **deterministic function** $X: \Omega \to \mathbb{R}$! The randomness comes from which $\omega \in \Omega$ is drawn by nature.

### 2. Discrete vs. Continuous Random Variables
1. **Discrete RV**: The set of possible values (the **support** $\mathcal{X}$) is finite or countably infinite (e.g., $\{0, 1, 2, \dots\}$).
   - Described by a **Probability Mass Function (PMF)**: $p_X(x) = P(X = x)$.
   - Think of discrete probability as **point masses** placed on the number line.
2. **Continuous RV**: The support is an uncountable interval (or union of intervals) in $\mathbb{R}$, e.g., $[0, 1]$ or $(-\infty, \infty)$.
   - Described by a **Probability Density Function (PDF)**: $f_X(x) \ge 0$.
   - **Why $P(X = x) = 0$ for every single point $x$**: Just as a 1D line segment has non-zero *length* (area under a curve) while a single geometric point has *zero width*, probability for a continuous RV is **area under the density curve**:
     $$P(a \le X \le b) = \int_a^b f_X(x)\,dx$$
   - Because $P(X = a) = \int_a^a f_X(x)\,dx = 0$, for continuous RVs:
     $$P(a \le X \le b) = P(a < X \le b) = P(a \le X < b) = P(a < X < b)$$
   - *Warning*: $f_X(x)$ is **density** (probability per unit length), NOT probability! Therefore, $f_X(x)$ **can be greater than 1** (e.g., $f_X(x) = 4$ on $[0, 0.25]$ integrates to $4 \times 0.25 = 1$).

### 3. Intuition Behind Expectation, Variance, and Descriptive Stats
- **Expectation ($E[X]$)**: The **center of mass** (fulcrum balance point) of the probability distribution. If you cut the PDF/PMF out of cardboard, it balances horizontally at $x = E[X]$.
- **Variance ($\text{Var}(X)$)**: The **moment of inertia**—how spread out the mass is around the mean. Standard deviation $\sigma_X = \sqrt{\text{Var}(X)}$ brings the units back to the original units of $X$.
- **Median**: The **50-50 split point**—half the probability mass lies to its left, half to its right.
- **Mode**: The **peak** (most probable value / highest density point).

---

## C. Complete Conceptual Coverage

### 1. Cumulative Distribution Function (CDF)
The **CDF** of *any* random variable $X$ (discrete, continuous, or mixed) is defined universally for all $x \in \mathbb{R}$ as:
$$F_X(x) = P(X \le x)$$

**Four Defining Properties of a Valid CDF**:
1. **Boundedness**: $0 \le F_X(x) \le 1$ for all $x \in \mathbb{R}$.
2. **Monotone Non-decreasing**: If $x_1 < x_2$, then $F_X(x_1) \le F_X(x_2)$.
3. **Limits at Infinity**: $\lim_{x \to -\infty} F_X(x) = 0$ and $\lim_{x \to +\infty} F_X(x) = 1$.
4. **Right-Continuity**: $\lim_{h \to 0^+} F_X(x + h) = F_X(x)$ for all $x \in \mathbb{R}$.
   - *Why right-continuous?* Because $F_X(x) = P(X \le x)$ includes $x$! At a jump point $x_0$ of a discrete RV, $F_X(x_0)$ equals the *upper* value, and the jump height equals $P(X = x_0) = F_X(x_0) - F_X(x_0^-)$.

**Connecting CDF to PMF & PDF**:
- **Discrete**: $F_X(x) = \sum_{t \le x} p_X(t)$ (a step function).
- **Continuous**: $F_X(x) = \int_{-\infty}^x f_X(t)\,dt$ (a continuous function), and wherever $F_X$ is differentiable,
  $$f_X(x) = \frac{d}{dx} F_X(x)$$
- **Interval Probability**: For *any* RV, $P(a < X \le b) = F_X(b) - F_X(a)$.

### 2. Expectation & Variance Properties
- **Discrete**: $E[X] = \sum_{x \in \mathcal{X}} x \, p_X(x)$ (provided $\sum |x| p_X(x) < \infty$).
- **Continuous**: $E[X] = \int_{-\infty}^{\infty} x \, f_X(x)\,dx$ (provided $\int |x| f_X(x)\,dx < \infty$).
- **LOTUS (Law of the Unconscious Statistician)**: To find $E[g(X)]$, you do **not** need the distribution of $Y = g(X)$:
  $$E[g(X)] = \begin{cases} \sum_x g(x) p_X(x) & \text{(discrete)} \\ \int_{-\infty}^{\infty} g(x) f_X(x)\,dx & \text{(continuous)} \end{cases}$$
- **Linearity of Expectation**: For *any* RVs $X_1, \dots, X_n$ (**even if dependent!**) and constants $a_i, b$:
  $$E\left[\sum_{i=1}^n a_i X_i + b\right] = \sum_{i=1}^n a_i E[X_i] + b$$
- **Variance**: $\text{Var}(X) = E[(X - \mu)^2] = E[X^2] - (E[X])^2 \ge 0$.
  - $\text{Var}(aX + b) = a^2 \text{Var}(X)$ (shifting by $+b$ moves the distribution without changing its spread!).
  - Standard deviation: $\text{SD}(aX + b) = |a| \, \text{SD}(X)$.

### 3. Descriptive Statistics (`CS-EM-PS-004`, `DA-PS-003`)
For a sample dataset $x_1, x_2, \dots, x_n$:
1. **Sample Mean**: $\bar{x} = \frac{1}{n}\sum_{i=1}^n x_i$.
   - *Optimization property (DA)*: $\mu^* = \bar{x}$ uniquely minimizes the sum of squared errors $\sum_{i=1}^n (x_i - c)^2$ ($L_2$ loss). Sensitive to outliers!
2. **Median**: Middle value when sorted (if $n$ is odd, $x_{((n+1)/2)}$; if $n$ is even, average of $x_{(n/2)}$ and $x_{(n/2 + 1)}$). For continuous RV: $F_X(m) = 0.5$.
   - *Optimization property (DA)*: Median minimizes the sum of absolute errors $\sum_{i=1}^n |x_i - c|$ ($L_1$ loss). **Robust to outliers!**
3. **Mode**: Most frequent value (or $\arg\max_x f_X(x)$ for continuous). A distribution can be unimodal, bimodal, or multimodal.
4. **Empirical Skewness Relation** (for moderately skewed unimodal distributions):
   $$\text{Mean} - \text{Mode} \approx 3(\text{Mean} - \text{Median}) \iff \text{Mode} \approx 3\,\text{Median} - 2\,\text{Mean}$$
   - Symmetric distribution: $\text{Mean} = \text{Median} = \text{Mode}$.
   - Right-skewed (positive skew, long right tail): $\text{Mean} > \text{Median} > \text{Mode}$.
   - Left-skewed (negative skew, long left tail): $\text{Mean} < \text{Median} < \text{Mode}$.
5. **Population vs. Sample Variance**:
   - **Population Variance** (when all $N$ items are known, or MLE): $\sigma^2 = \frac{1}{N}\sum_{i=1}^N (x_i - \mu)^2$.
   - **Sample Variance** (unbiased estimator of $\sigma^2$ from a sample of size $n$):
     $$s^2 = \frac{1}{n - 1} \sum_{i=1}^n (x_i - \bar{x})^2$$
     *(Why $n - 1$? Using $\bar{x}$ instead of the true $\mu$ consumes 1 degree of freedom and systematically underestimates spread by factor $\frac{n-1}{n}$; dividing by $n-1$ is **Bessel's correction**.)*

### 4. Covariance & Correlation (`DA-PS-003`)
- **Covariance**: Measures **linear** co-movement between $X$ and $Y$:
  $$\text{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])] = E[XY] - E[X]E[Y]$$
  - Properties: $\text{Cov}(X, X) = \text{Var}(X)$; $\text{Cov}(X, Y) = \text{Cov}(Y, X)$; $\text{Cov}(aX+b, cY+d) = ac\,\text{Cov}(X, Y)$.
  - **Variance of Sum/Difference**:
    $$\text{Var}(X \pm Y) = \text{Var}(X) + \text{Var}(Y) \pm 2\text{Cov}(X, Y)$$
  - If $X$ and $Y$ are **independent**, then $E[XY] = E[X]E[Y]$, so $\text{Cov}(X, Y) = 0$.
  - **Converse is FALSE**: $\text{Cov}(X, Y) = 0$ (uncorrelated) does **NOT** imply independence! (Covariance only detects *linear* relationships, not nonlinear ones like $Y = X^2$.)
- **Pearson Correlation Coefficient ($\rho_{X,Y}$)**: Dimensionless, scale-invariant measure of linear association:
  $$\rho_{X,Y} = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}, \quad -1 \le \rho_{X,Y} \le 1$$
  - $|\rho_{X,Y}| = 1 \iff Y = aX + b$ with probability 1 ($a > 0$ gives $+1$, $a < 0$ gives $-1$).

### 5. Conditional Expectation & Conditional Variance (`DA-PS-003`)
Given two RVs $X, Y$:
- **Conditional Expectation of $Y$ given $X = x$** (a number depending on $x$):
  $$E[Y \mid X = x] = \begin{cases} \sum_y y \, p_{Y \mid X}(y \mid x) & \text{(discrete)} \\ \int_{-\infty}^{\infty} y \, f_{Y \mid X}(y \mid x)\,dy & \text{(continuous)} \end{cases}$$
- **Conditional Expectation $E[Y \mid X]$ as a Random Variable**: Since $X$ is random, $g(X) = E[Y \mid X]$ is a random variable!
- **Law of Iterated Expectations (Adam's Law / Tower Property)**:
  $$E[Y] = E\big[E[Y \mid X]\big]$$
- **Law of Total Variance (Eve's Law)**:
  $$\text{Var}(Y) = E\big[\text{Var}(Y \mid X)\big] + \text{Var}\big(E[Y \mid X]\big)$$
  *(Total Variance = Mean of Conditional Variance ["within-group variance"] + Variance of Conditional Mean ["between-group variance"]).*

---

## D. Mathematical Treatment

### 1. Deriving $\text{Var}(X) = E[X^2] - (E[X])^2$
Let $\mu = E[X]$ (a constant). Using linearity of expectation:
$$\text{Var}(X) = E[(X - \mu)^2] = E[X^2 - 2\mu X + \mu^2] = E[X^2] - 2\mu E[X] + \mu^2 = E[X^2] - 2\mu^2 + \mu^2 = E[X^2] - (E[X])^2$$
*Condition*: Requires $E[X^2] < \infty$ (if $E[X^2] = \infty$, variance is infinite/undefined).

### 2. Deriving $|\rho_{X,Y}| \le 1$ via Cauchy-Schwarz Inequality
Consider the non-negative quadratic in $t \in \mathbb{R}$ (with $\tilde{X} = X - \mu_X$, $\tilde{Y} = Y - \mu_Y$):
$$g(t) = E\big[(t\tilde{X} + \tilde{Y})^2\big] = t^2 E[\tilde{X}^2] + 2t E[\tilde{X}\tilde{Y}] + E[\tilde{Y}^2] = t^2 \text{Var}(X) + 2t\,\text{Cov}(X, Y) + \text{Var}(Y) \ge 0$$
Since a non-negative quadratic $at^2 + bt + c \ge 0$ for all $t$ cannot have two distinct real roots, its discriminant $\Delta = b^2 - 4ac \le 0$:
$$(2\,\text{Cov}(X,Y))^2 - 4\,\text{Var}(X)\text{Var}(Y) \le 0 \implies \big(\text{Cov}(X, Y)\big)^2 \le \text{Var}(X)\text{Var}(Y)$$
Dividing by $\sigma_X^2 \sigma_Y^2 > 0$ gives $\rho_{X,Y}^2 \le 1 \implies -1 \le \rho_{X,Y} \le 1$.

### 3. Deriving the Law of Total Variance (Eve's Law)
Let $\mu_Y = E[Y]$ and $m(X) = E[Y \mid X]$. Note that by Adam's Law, $E[m(X)] = E[Y] = \mu_Y$.
$$\begin{aligned}
\text{Var}(Y) &= E\big[(Y - \mu_Y)^2\big] \\
&= E\big[\big((Y - m(X)) + (m(X) - \mu_Y)\big)^2\big] \\
&= E\big[(Y - m(X))^2\big] + E\big[(m(X) - \mu_Y)^2\big] + 2E\big[(Y - m(X))(m(X) - \mu_Y)\big]
\end{aligned}$$
- First term: $E\big[E[(Y - m(X))^2 \mid X]\big] = E[\text{Var}(Y \mid X)]$.
- Second term: $\text{Var}(m(X)) = \text{Var}(E[Y \mid X])$.
- Cross term: Condition on $X$ via Adam's Law:
  $$E\big[(Y - m(X))(m(X) - \mu_Y) \mid X\big] = (m(X) - \mu_Y) E[Y - m(X) \mid X] = (m(X) - \mu_Y)(m(X) - m(X)) = 0$$
Hence $\text{Var}(Y) = E[\text{Var}(Y \mid X)] + \text{Var}(E[Y \mid X])$.

### 4. Markov's & Chebyshev's Inequalities (Concentration Bounds)
- **Markov's Inequality** (requires $X \ge 0$ and $a > 0$):
  $$P(X \ge a) \le \frac{E[X]}{a}$$
  *Proof*: $X \ge a \cdot \mathbf{1}_{\{X \ge a\}}$. Taking expectations: $E[X] \ge a \, P(X \ge a)$.
- **Chebyshev's Inequality** (for *any* RV with finite mean $\mu$ and variance $\sigma^2$, and $k > 0$):
  $$P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}, \quad \text{or equivalently } P(|X - \mu| \ge \epsilon) \le \frac{\sigma^2}{\epsilon^2}$$
  *Proof*: Apply Markov's inequality to the non-negative RV $Y = (X - \mu)^2$ with $a = k^2 \sigma^2$.

### 5. Common Mistakes
1. **Writing $\text{Var}(X - Y) = \text{Var}(X) - \text{Var}(Y)$**: WRONG! Even for independent RVs, variances **ADD**: $\text{Var}(X - Y) = \text{Var}(X) + \text{Var}(Y)$ because $\text{Var}(-Y) = (-1)^2 \text{Var}(Y) = +\text{Var}(Y)$.
2. **Writing $E[1/X] = 1/E[X]$ or $E[X^2] = (E[X])^2$**: WRONG! In fact, $E[X^2] - (E[X])^2 = \text{Var}(X) \ge 0$, so $E[X^2] \ge (E[X])^2$ always (Jensen's inequality).
3. **Forgetting $n-1$ vs $n$**: Read carefully whether the problem asks for *population* variance ($\div n$) or *sample* variance ($\div (n-1)$).

---

## E. Worked Examples

### Example 1 (Beginner — Discrete PMF, $E[X]$, and $\text{Var}(X)$)
A discrete random variable $X$ takes values in $\{1, 2, 3, 4\}$ with PMF $P(X = k) = c \cdot k$. Find $c$, $E[X]$, and $\text{Var}(X)$.

**Solution**:
- Normalization: $\sum_{k=1}^4 c k = c(1 + 2 + 3 + 4) = 10c = 1 \implies c = \frac{1}{10}$.
- Expectation:
  $$E[X] = \sum_{k=1}^4 k \cdot \frac{k}{10} = \frac{1^2 + 2^2 + 3^2 + 4^2}{10} = \frac{1 + 4 + 9 + 16}{10} = \frac{30}{10} = 3$$
- Second Moment:
  $$E[X^2] = \sum_{k=1}^4 k^2 \cdot \frac{k}{10} = \frac{1^3 + 2^3 + 3^3 + 4^3}{10} = \frac{1 + 8 + 27 + 64}{10} = \frac{100}{10} = 10$$
- Variance:
  $$\text{Var}(X) = E[X^2] - (E[X])^2 = 10 - 3^2 = 1$$

---

### Example 2 (Intermediate — Continuous PDF, Median, Mode & Variance)
Let $X$ be a continuous RV with PDF $f_X(x) = 3x^2$ for $x \in [0, 1]$, and $0$ otherwise. Find its mean, median, mode, and variance.

**Solution**:
- **Check validity**: $\int_0^1 3x^2\,dx = [x^3]_0^1 = 1$. Valid!
- **Mean**: $E[X] = \int_0^1 x (3x^2)\,dx = \int_0^1 3x^3\,dx = \left[\frac{3x^4}{4}\right]_0^1 = \frac{3}{4} = 0.75$.
- **Median ($m$)**: Solve $F_X(m) = \int_0^m 3x^2\,dx = m^3 = 0.5 \implies m = (0.5)^{1/3} \approx 0.7937$.
- **Mode**: $f_X(x) = 3x^2$ is strictly increasing on $[0, 1]$, so its maximum occurs at $x = 1$. (Notice $\text{Mean} < \text{Median} < \text{Mode}$, confirming left-skewness!)
- **Variance**: $E[X^2] = \int_0^1 3x^4\,dx = \frac{3}{5} = 0.6$.
  $$\text{Var}(X) = \frac{3}{5} - \left(\frac{3}{4}\right)^2 = \frac{3}{5} - \frac{9}{16} = \frac{48 - 45}{80} = \frac{3}{80} = 0.0375$$

---

### Example 3 (GATE-Level, DA Emphasis — Uncorrelated $\not\implies$ Independent & Joint Table)
**(a)** Let $X$ take values $\{-1, 0, 1\}$ with equal probability $1/3$ each, and let $Y = X^2$. Show that $\text{Cov}(X, Y) = 0$ even though $X$ and $Y$ are strongly dependent.
**(b)** Given joint PMF $P(0,0)=0.1, P(0,1)=0.2, P(1,0)=0.3, P(1,1)=0.4$, compute $\text{Cov}(X, Y)$ and $\rho_{X,Y}$.

**Solution**:
- **(a)**: $E[X] = \frac{-1 + 0 + 1}{3} = 0$. $E[XY] = E[X^3] = \frac{(-1)^3 + 0^3 + 1^3}{3} = 0$.
  Thus $\text{Cov}(X, Y) = E[XY] - E[X]E[Y] = 0 - 0 = 0$.
  Yet $Y$ is completely determined by $X$! Specifically, $P(X=0, Y=1) = 0 \ne P(X=0)P(Y=1) = \frac{1}{3} \cdot \frac{2}{3} = \frac{2}{9}$.
- **(b)**:
  - Marginals: $P(X=1) = 0.3 + 0.4 = 0.7 \implies E[X] = 0.7$, $\text{Var}(X) = 0.7(0.3) = 0.21$.
  - $P(Y=1) = 0.2 + 0.4 = 0.6 \implies E[Y] = 0.6$, $\text{Var}(Y) = 0.6(0.4) = 0.24$.
  - $E[XY] = 1 \cdot 1 \cdot P(1,1) = 0.4$.
  - $\text{Cov}(X, Y) = 0.4 - (0.7)(0.6) = 0.4 - 0.42 = -0.02$.
  - $\rho_{X,Y} = \frac{-0.02}{\sqrt{0.21 \times 0.24}} = \frac{-0.02}{\sqrt{0.0504}} \approx -0.0891$.

---

### Example 4 (Tricky, DA Emphasis — Adam's Law & Eve's Law)
You roll a fair 6-sided die to get a number $N \in \{1, 2, 3, 4, 5, 6\}$. You then toss a fair coin $N$ times and let $X$ be the total number of Heads. Find $E[X]$ and $\text{Var}(X)$.

**Solution**:
- Given $N = n$, $X \mid N = n$ is the sum of $n$ independent fair coin tosses ($\text{Binomial}(n, 1/2)$), so:
  $$E[X \mid N] = \frac{N}{2}, \qquad \text{Var}(X \mid N) = \frac{N}{4}$$
- For a fair 6-sided die: $E[N] = \frac{1+6}{2} = 3.5 = \frac{7}{2}$, and $\text{Var}(N) = \frac{6^2 - 1}{12} = \frac{35}{12}$.
- **By Adam's Law**:
  $$E[X] = E[E[X \mid N]] = E\left[\frac{N}{2}\right] = \frac{3.5}{2} = 1.75$$
- **By Eve's Law**:
  $$\text{Var}(X) = E[\text{Var}(X \mid N)] + \text{Var}(E[X \mid N]) = E\left[\frac{N}{4}\right] + \text{Var}\left(\frac{N}{2}\right) = \frac{E[N]}{4} + \frac{1}{4}\text{Var}(N)$$
  $$\text{Var}(X) = \frac{7/2}{4} + \frac{1}{4} \cdot \frac{35}{12} = \frac{7}{8} + \frac{35}{48} = \frac{42 + 35}{48} = \frac{77}{48} \approx 1.6042$$

---

## F. GATE Problem-Solving

### Common Patterns & Shortcuts
1. **Symmetry of PDF/PMF**: If $f_X(a + t) = f_X(a - t)$ (symmetric about $a$), then **$\text{Mean} = \text{Median} = a$** (provided the mean exists), and all odd central moments $E[(X-a)^{2k+1}] = 0$.
2. **CDF Jump Trick**: If a CDF $F_X(x)$ has a jump at $x_0$, then $P(X = x_0) = F_X(x_0) - \lim_{t \to x_0^-} F_X(t)$.
3. **Indicator Random Variable Trick (CS)**: To find the expected count of events $A_1, \dots, A_n$, write $X = \sum_{i=1}^n \mathbf{1}_{A_i}$. By linearity of expectation, $E[X] = \sum_{i=1}^n P(A_i)$—even if the $A_i$'s are dependent!
4. **Linearity of Covariance**: $\text{Cov}(aX + bY, cZ) = ac\,\text{Cov}(X, Z) + bc\,\text{Cov}(Y, Z)$. Constants ($+d$) inside $\text{Cov}$ drop out completely!

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [NAT — Descriptive Statistics] *(ORIGINAL PRACTICE)*
Consider the dataset $\{2, 4, 4, 4, 5, 5, 7, 9\}$. Compute the **sample variance** $s^2$ (using Bessel's correction $n-1$). Round to 4 decimal places.

<details>
<summary><b>Solution</b></summary>

- $n = 8$. Mean $\bar{x} = \frac{2+4+4+4+5+5+7+9}{8} = \frac{40}{8} = 5$.
- Squared deviations from $5$: $(-3)^2 + (-1)^2 + (-1)^2 + (-1)^2 + 0^2 + 0^2 + 2^2 + 4^2 = 9 + 1 + 1 + 1 + 0 + 0 + 4 + 16 = 32$.
- Sample variance: $s^2 = \frac{32}{8 - 1} = \frac{32}{7} \approx \mathbf{4.5714}$.
- *Distractor note*: Dividing by $n=8$ gives the population variance $4.0$, not the sample variance.

</details>

---

### Q2. [NAT — Expectation & Variance Transformation] *(ORIGINAL PRACTICE)*
Let $X$ be a random variable with $E[X] = 4$ and $\text{Var}(X) = 5$. Let $Y = 3X - 2$. Find $E[Y^2]$.

<details>
<summary><b>Solution</b></summary>

- $E[Y] = 3E[X] - 2 = 3(4) - 2 = 10$.
- $\text{Var}(Y) = 3^2 \text{Var}(X) = 9(5) = 45$.
- $E[Y^2] = \text{Var}(Y) + (E[Y])^2 = 45 + 10^2 = \mathbf{145}$.

</details>

---

### Q3. [NAT — `DA-PS-003` Covariance & Linear Combinations] *(ORIGINAL PRACTICE)*
Given $\text{Var}(X) = 9$, $\text{Var}(Y) = 16$, and $\text{Cov}(X, Y) = -6$. Find $\text{Var}(2X - Y)$.

<details>
<summary><b>Solution</b></summary>

$$\text{Var}(2X - Y) = 2^2 \text{Var}(X) + (-1)^2 \text{Var}(Y) + 2(2)(-1)\text{Cov}(X, Y)$$
$$= 4(9) + 1(16) - 4(-6) = 36 + 16 + 24 = \mathbf{76}$$
*(Note: Because $\text{Cov}(X, Y) < 0$, subtracting $Y$ actually increases the variance!)*

</details>

---

### Q4. [NAT — `DA-PS-003` Conditional Expectation & Total Variance] *(ORIGINAL PRACTICE)*
Let $X$ be uniformly distributed on $(0, 3)$ (so $E[X] = 1.5$ and $\text{Var}(X) = \frac{9}{12} = 0.75$). Suppose $E[Y \mid X = x] = 2x + 1$ and $\text{Var}(Y \mid X = x) = 4$ for all $x \in (0, 3)$. Find $\text{Var}(Y)$.

<details>
<summary><b>Solution</b></summary>

- By Eve's Law: $\text{Var}(Y) = E[\text{Var}(Y \mid X)] + \text{Var}(E[Y \mid X])$.
- $E[\text{Var}(Y \mid X)] = E[4] = 4$.
- $\text{Var}(E[Y \mid X]) = \text{Var}(2X + 1) = 4\,\text{Var}(X) = 4(0.75) = 3$.
- $\text{Var}(Y) = 4 + 3 = \mathbf{7}$.

</details>

---

### Q5. [MSQ — Properties of CDF, Correlation & Descriptive Stats] *(ORIGINAL PRACTICE)*
Which of the following statements is/are **TRUE**?
- (A) If $F_X(x)$ is the CDF of a random variable $X$, then $F_X$ is always continuous from the right.
- (B) If $\text{Cov}(X, Y) = 0$, then $X$ and $Y$ must be independent.
- (C) Adding a constant $c$ to every observation in a dataset increases the mean by $c$ and leaves the standard deviation unchanged.
- (D) For any two random variables $X$ and $Y$, $\text{Var}(X - Y) = \text{Var}(X) + \text{Var}(Y) - 2\text{Cov}(X, Y)$.

<details>
<summary><b>Solution</b></summary>

- **(A) TRUE**: Right-continuity is one of the 4 defining axioms of a CDF.
- **(B) FALSE**: $\text{Cov}(X, Y) = 0$ only implies *linear* uncorrelatedness, not independence (e.g., $Y = X^2$ with symmetric $X$).
- **(C) TRUE**: $E[X+c] = E[X]+c$, $\text{SD}(X+c) = \text{SD}(X)$.
- **(D) TRUE**: $\text{Var}(X - Y) = \text{Var}(X) + (-1)^2\text{Var}(Y) + 2(1)(-1)\text{Cov}(X, Y)$.
- **Answer**: **(A), (C), (D)**

</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2025-Q58` | CS 2025 | NAT (2M) | Continuous Random Variable PDF Normalization & Probability | `0.300 to 0.302` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q58` | CS 2026 | NAT (2M) | Expected Value of Discrete Random Variable | `4.24 to 4.26` | `PYQ_DATABASE/CS/CS_2026.md` |
| `DA-2025-Q11` | DA 2025 | MCQ (1M) | Law of Total Expectation | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q20` | DA 2025 | MCQ (1M) | Linear Transformation of Standard Normal RV | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q36` | DA 2025 | MCQ (2M) | Chi-Squared(1) Variance from Standard Normal Squared | `B` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q61` | DA 2025 | NAT (2M) | Binomial Distribution Expectation/Variance with Replacement | `66.6 to 66.7` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q07` | DA 2026 | MCQ (2M) | Descriptive Statistics Counting Puzzle | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q44` | DA 2026 | MCQ (2M) | Variance of Product of Independent Bernoulli & Normal RVs | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q62` | DA 2026 | NAT (2M) | Pairwise Squared Differences & Sum of Squared Deviations | `10 to 10` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q63` | DA 2026 | NAT (2M) | Correlation of X ~ U(-1,1) and Y|X ~ U(x^2-0.1, x^2+0.1) | `0 to 0` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Formula & Property Sheet
- **CDF**: $F_X(x) = P(X \le x)$; right-continuous, non-decreasing, $F(-\infty)=0$, $F(+\infty)=1$.
- **Expectation**: $E[aX+b] = aE[X]+b$; $E[\sum X_i] = \sum E[X_i]$ (always!).
- **Variance**: $\text{Var}(X) = E[X^2] - (E[X])^2$; $\text{Var}(aX+b) = a^2\text{Var}(X)$.
- **Descriptive**: Mean minimizes $\sum(x_i-c)^2$; Median minimizes $\sum|x_i-c|$; $\text{Mode} \approx 3\text{Median} - 2\text{Mean}$.
- **Covariance & Correlation**: $\text{Cov}(X,Y) = E[XY] - E[X]E[Y]$; $\rho = \frac{\text{Cov}(X,Y)}{\sigma_X\sigma_Y} \in [-1, 1]$.
- **Adam's Law**: $E[Y] = E[E[Y \mid X]]$.
- **Eve's Law**: $\text{Var}(Y) = E[\text{Var}(Y \mid X)] + \text{Var}(E[Y \mid X])$.
- **Chebyshev**: $P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$.

---

## J. Mastery Test
**Time**: 15 Minutes | **Total Marks**: 8

1. **[2 Marks, NAT]** A continuous RV $X$ has PDF $f(x) = k(1 - x)$ for $x \in [0, 1]$ and $0$ otherwise. Find $E[X]$ (round to 2 decimal places).
2. **[1 Mark, NAT]** Find the median of the dataset $\{10, 2, 8, 4, 6, 12\}$.
3. **[2 Marks, NAT]** Given $\text{Var}(X) = 4$, $\text{Var}(Y) = 9$, and $\text{Cov}(X, Y) = 3$, find $\text{Var}(X - 2Y)$.
4. **[2 Marks, NAT]** A random variable $X$ has mean $50$ and standard deviation $5$. Using Chebyshev's inequality, what is the minimum possible value of $P(40 < X < 60)$?
5. **[1 Mark, MCQ]** Which measure of central tendency is **most robust** to extreme outliers?
   - (A) Arithmetic Mean (B) Median (C) Standard Deviation (D) Range

### Answer Key & Solutions
1. **0.33** ($1/3$): $\int_0^1 k(1-x)dx = k/2 = 1 \implies k = 2$. $E[X] = \int_0^1 2x(1-x)dx = 2(\frac{1}{2} - \frac{1}{3}) = \frac{1}{3} \approx 0.33$.
2. **7**: Sorted: $\{2, 4, 6, 8, 10, 12\}$. Median $= \frac{6+8}{2} = 7$.
3. **28**: $\text{Var}(X - 2Y) = \text{Var}(X) + 4\text{Var}(Y) - 4\text{Cov}(X, Y) = 4 + 36 - 12 = 28$.
4. **0.75**: $P(40 < X < 60) = P(|X - 50| < 10) = 1 - P(|X - 50| \ge 2\sigma) \ge 1 - \frac{1}{2^2} = 0.75$.
5. **(B)**: Median depends only on the middle rank, not the magnitude of extreme values.

**Mastery Criteria**: Score $\ge 6.5 / 8$ ($\ge 80\%$) without notes.
