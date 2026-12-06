# Central Limit Theorem, Confidence Intervals & Hypothesis Testing ($z$, $t$, $\chi^2$)

- **Syllabus IDs**: `DA-PS-006`
- **Paper(s)**: DA (Data Science & Artificial Intelligence)
- **Sources**: `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-005` (MIT 6.042J), `SRC-017` (IITM BS / NPTEL Probability & Statistics), `SRC-018` (GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> **Section 1: Probability and Statistics** — "Central limit theorem, confidence interval, z-test, t-test, chi-squared test."

### Unique Syllabus ID(s)
- `DA-PS-006`

### Prerequisites
- `DA-PS-001` to `DA-PS-005`: Axioms of probability, random variables, expectation, variance, covariance, standard discrete & continuous distributions (Bernoulli, Binomial, Poisson, Uniform, Exponential, Normal/Gaussian), and sampling concepts.

### Related CS/DA Topics
- **GATE DA** treats inferential statistics (`DA-PS-006`) as a core pillar for Machine Learning model evaluation, A/B testing, regression coefficient significance ($t$-test on $\hat{\beta}_j$), and feature independence ($\chi^2$ test).
- **GATE CS** covers basic probability and distributions (`CS-EM-PS`), but **does not** test $z$-tests, $t$-tests, $\chi^2$-tests, or confidence intervals. This module is therefore **DA-specific**.

---

## B. Fundamentals

### 1. Why Inferential Statistics Exists
Suppose you want to know the true average latency $\mu$ of a search engine across *all* possible queries (the **population**). Measuring every query is impossible. Instead, you collect a **random sample** of $n$ queries $X_1, X_2, \dots, X_n$ and compute the sample mean $\bar{X} = \frac{1}{n}\sum_{i=1}^n X_i$.

Two immediate problems arise:
1. **Randomness of estimates**: If you take a second sample of $n$ queries, $\bar{X}$ will change! So $\bar{X}$ is itself a **random variable** with its own distribution (called its **sampling distribution**).
2. **Decision-making under uncertainty**: If your new algorithm yields $\bar{X} = 48\text{ ms}$ while the old baseline was $\mu_0 = 50\text{ ms}$, is the $2\text{ ms}$ improvement real, or just luck from a finite sample?

Inferential statistics solves both problems using three interconnected tools:
- **Central Limit Theorem (CLT)**: Tells us the *shape* of $\bar{X}$'s distribution for large $n$, regardless of the population's shape.
- **Confidence Intervals (CIs)**: Gives a plausible *range* of values for an unknown population parameter, quantifying estimation uncertainty.
- **Hypothesis Testing ($z$, $t$, $\chi^2$)**: Provides a formal decision rule to judge whether observed sample evidence contradicts a baseline claim ($H_0$).

### 2. Core Definitions
- **Population**: The complete set of all items/measurements of interest, governed by an unknown (or partially known) probability distribution with parameters like mean $\mu$ and variance $\sigma^2$.
- **i.i.d. Random Sample**: $X_1, X_2, \dots, X_n$ are **independent and identically distributed** random variables, each having the same distribution as the population.
- **Statistic**: Any function $T(X_1, \dots, X_n)$ of the sample data alone (no unknown parameters). Examples: $\bar{X}$, sample variance $S^2$.
- **Estimator vs. Estimate**: The formula $\bar{X}$ (a random variable) is an *estimator*; the numerical value $\bar{x} = 52.3$ computed from observed data is an *estimate*.
- **Standard Error (SE)**: The standard deviation of a statistic's sampling distribution (e.g., $\text{SE}(\bar{X}) = \sigma / \sqrt{n}$).

### 3. Intuition Behind the Central Limit Theorem
Imagine rolling a single fair 6-sided die ($X$). Its distribution is completely flat (Uniform on $\{1,2,3,4,5,6\}$)—not bell-shaped at all.
- Now roll $n = 2$ dice and average them: $\bar{X}_2 = \frac{X_1 + X_2}{2}$. The value $3.5$ can be formed in 6 ways $(1,6),(2,5),\dots,(6,1)$, whereas $1.0$ can only be formed in 1 way $(1,1)$. A triangular peak forms in the middle!
- Roll $n = 30$ dice and average them: extreme averages near $1$ or $6$ require almost all 30 dice to land on $1$ or $6$ simultaneously, which is astronomically rare. Most combinations cancel out around $3.5$, producing a smooth **Gaussian (Normal) bell curve**.

```
n = 1 (Flat)        n = 2 (Triangle)      n = 30 (Bell Curve)
| * * * * * *       |       *             |         ***
| * * * * * *       |     * * *           |       *     *
| * * * * * *       |   * * * * *         |     *         *
+------------       +--------------       +---*-------------*---
  1 2 3 4 5 6         1   3.5   6           1      3.5        6
```

---

## C. Complete Conceptual Coverage

### 1. Sampling Distribution of $\bar{X}$ and $S^2$
For any i.i.d. sample $X_1, \dots, X_n$ with $\mathbb{E}[X_i] = \mu$ and $\text{Var}(X_i) = \sigma^2 < \infty$:
1. **Mean of $\bar{X}$**: $\mathbb{E}[\bar{X}] = \mu$ (always unbiased).
2. **Variance of $\bar{X}$**: $\text{Var}(\bar{X}) = \frac{\sigma^2}{n}$, so $\text{SE}(\bar{X}) = \frac{\sigma}{\sqrt{n}}$.
3. **Sample Variance**:
   $$S^2 = \frac{1}{n-1}\sum_{i=1}^n (X_i - \bar{X})^2$$
   The $(n-1)$ denominator (Bessel's correction) makes $S^2$ an **unbiased estimator** of $\sigma^2$ ($\mathbb{E}[S^2] = \sigma^2$).

### 2. Central Limit Theorem (Lindeberg–Lévy CLT)
Let $X_1, X_2, \dots, X_n$ be i.i.d. random variables with finite mean $\mu$ and finite positive variance $\sigma^2 > 0$. Define the standardized sample mean:
$$Z_n = \frac{\bar{X}_n - \mu}{\sigma / \sqrt{n}} = \frac{\sum_{i=1}^n X_i - n\mu}{\sigma\sqrt{n}}$$
Then as $n \to \infty$, $Z_n$ **converges in distribution** to the standard normal distribution:
$$Z_n \xrightarrow{d} \mathcal{N}(0, 1), \quad \text{i.e., } \lim_{n \to \infty} P(Z_n \le z) = \Phi(z) \quad \forall z \in \mathbb{R}$$

**Key Edge Cases & Limitations**:
- **Infinite variance**: If $\sigma^2 = \infty$ (e.g., **Cauchy distribution** or Pareto with $\alpha \le 2$), the classical CLT **fails**! The average of $n$ i.i.d. Cauchy variables has the *exact same* Cauchy distribution as a single variable.
- **Rule of thumb for $n$**: $n \ge 30$ is standard for moderately skewed distributions. If the population is already Normal, $\bar{X}_n \sim \mathcal{N}(\mu, \sigma^2/n)$ **exactly for every $n \ge 1$**. If heavily skewed, $n > 50$ or $100$ may be needed.
- **Continuity Correction**: When approximating a discrete sum (like Binomial $B(n,p)$) using CLT, $P(S_n \le k) \approx \Phi\!\left(\frac{k + 0.5 - np}{\sqrt{np(1-p)}}\right)$ improves accuracy.

### 3. Confidence Intervals (CIs)
A $(1-\alpha)100\%$ **Confidence Interval** for an unknown parameter $\theta$ is a random interval $[L(X_1,\dots,X_n),\; U(X_1,\dots,X_n)]$ such that before sampling:
$$P\big(L \le \theta \le U\big) = 1 - \alpha$$

**Crucial Interpretation**: Once you plug in observed numbers—say $[50.04, 53.96]$—the probability is **NOT** $0.95$ that $\mu \in [50.04, 53.96]$. The true $\mu$ is a fixed constant (either inside or outside). Rather, $95\%$ is the **long-run success rate of the procedure**: if we repeated the experiment 100 times, ~95 of the resulting intervals would capture $\mu$.

### 4. Hypothesis Testing Framework
1. **Null Hypothesis ($H_0$)**: The status quo / no-effect claim (always contains equality: $=$, $\le$, or $\ge$).
2. **Alternative Hypothesis ($H_1$ or $H_a$)**: The claim we seek evidence for ($\ne$ two-tailed; $>$ right-tailed; $<$ left-tailed).
3. **Test Statistic**: A standardized quantity $T$ computed from the sample assuming $H_0$ is true.
4. **Significance Level ($\alpha$)**: Maximum tolerable probability of a **Type I error** (rejecting $H_0$ when $H_0$ is true): $\alpha = P(\text{Reject } H_0 \mid H_0 \text{ true})$.
5. **Type II Error ($\beta$) & Power ($1 - \beta$)**:
   - $\beta = P(\text{Fail to reject } H_0 \mid H_1 \text{ true})$.
   - **Power** $= 1 - \beta = P(\text{Reject } H_0 \mid H_1 \text{ true})$.
6. **$p$-value**: The probability, assuming $H_0$ is true, of observing a test statistic at least as extreme as the observed value. **Decision rule**: Reject $H_0$ if $p\text{-value} \le \alpha$.

| Decision \ Truth | $H_0$ is True | $H_1$ is True |
| :--- | :--- | :--- |
| **Fail to Reject $H_0$** | Correct ($1 - \alpha$) | Type II Error ($\beta$) |
| **Reject $H_0$** | Type I Error ($\alpha$) | Correct / Power ($1 - \beta$) |

### 5. Which Test to Use? ($z$, $t$, $\chi^2$)
- **$z$-test**:
  1. Population is Normal with **known** $\sigma$, OR $n \ge 30$ (by CLT, using $\sigma$ or $s$ for large $n$).
  2. Testing a **population proportion** $p$ for large $n$ ($np_0 \ge 5, n(1-p_0) \ge 5$).
  3. Comparing two means with known $\sigma_1, \sigma_2$ or large samples.
- **Student's $t$-test**:
  1. Population is (approximately) Normal and $\sigma$ is **unknown** (estimated by $S$), especially when $n < 30$. Uses $\text{df} = n - 1$.
  2. **Paired $t$-test**: Two dependent samples (before/after on the same subjects); compute differences $D_i = X_i - Y_i$ and run a one-sample $t$-test on $D_i$ ($\text{df} = n - 1$).
  3. **Two-sample independent $t$-test** (pooled variance when $\sigma_1 = \sigma_2$): $\text{df} = n_1 + n_2 - 2$.
  4. **Properties of $t_\nu$**: Symmetric around $0$, bell-shaped, **heavier tails** than $\mathcal{N}(0,1)$ (because estimating $\sigma$ adds extra uncertainty). As $\nu \to \infty$, $t_\nu \xrightarrow{d} \mathcal{N}(0,1)$.
- **Chi-Squared ($\chi^2$) Test**:
  1. **Goodness-of-Fit**: Tests whether observed categorical counts $O_i$ match expected counts $E_i$ across $k$ categories ($\text{df} = k - 1 - m$, where $m$ is the number of parameters estimated from data).
  2. **Test of Independence / Homogeneity**: Tests whether two categorical variables in an $r \times c$ contingency table are independent ($\text{df} = (r-1)(c-1)$).
  3. **Test for Population Variance $\sigma^2$**: Tests $H_0: \sigma^2 = \sigma_0^2$ under Normality ($\text{df} = n - 1$).
  4. **Condition**: Expected cell counts should satisfy $E_i \ge 5$.

---

## D. Mathematical Treatment

### 1. Derivation of $\mathbb{E}[\bar{X}]$, $\text{Var}(\bar{X})$, and Bessel's Correction $(n-1)$
Let $X_1, \dots, X_n$ be i.i.d. with mean $\mu$ and variance $\sigma^2$.

**Mean and Variance of $\bar{X}$**:
$$\mathbb{E}[\bar{X}] = \mathbb{E}\!\left[\frac{1}{n}\sum_{i=1}^n X_i\right] = \frac{1}{n}\sum_{i=1}^n \mathbb{E}[X_i] = \frac{n\mu}{n} = \mu$$
Because $X_i$ are independent, $\text{Cov}(X_i, X_j) = 0$ for $i \ne j$, so variances add:
$$\text{Var}(\bar{X}) = \text{Var}\!\left(\frac{1}{n}\sum_{i=1}^n X_i\right) = \frac{1}{n^2}\sum_{i=1}^n \text{Var}(X_i) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n}$$

**Why $(n-1)$ in $S^2$?**
Expand $\sum_{i=1}^n (X_i - \bar{X})^2$ by adding and subtracting $\mu$:
$$\sum_{i=1}^n (X_i - \mu + \mu - \bar{X})^2 = \sum_{i=1}^n (X_i - \mu)^2 - 2(\bar{X}-\mu)\sum_{i=1}^n (X_i - \mu) + \sum_{i=1}^n (\bar{X}-\mu)^2$$
Since $\sum_{i=1}^n (X_i - \mu) = n(\bar{X} - \mu)$, this simplifies to:
$$\sum_{i=1}^n (X_i - \bar{X})^2 = \sum_{i=1}^n (X_i - \mu)^2 - n(\bar{X} - \mu)^2$$
Taking expectations on both sides:
$$\mathbb{E}\!\left[\sum_{i=1}^n (X_i - \bar{X})^2\right] = \sum_{i=1}^n \mathbb{E}[(X_i - \mu)^2] - n\,\mathbb{E}[(\bar{X} - \mu)^2] = n\sigma^2 - n\left(\frac{\sigma^2}{n}\right) = (n-1)\sigma^2$$
Dividing by $(n-1)$ yields $\mathbb{E}[S^2] = \sigma^2$. Dividing by $n$ would systematically *underestimate* $\sigma^2$ by a factor of $\frac{n-1}{n}$!

### 2. Why CLT Works (Moment Generating Function Proof Sketch)
Assume $X_i$ has a Moment Generating Function (MGF) $M_X(t) = \mathbb{E}[e^{tX}]$ near $t=0$. Define $Y_i = \frac{X_i - \mu}{\sigma}$, so $\mathbb{E}[Y_i] = 0$ and $\mathbb{E}[Y_i^2] = 1$.
By Taylor expansion around $t = 0$:
$$M_Y(t) = 1 + \mathbb{E}[Y]t + \frac{\mathbb{E}[Y^2]}{2!}t^2 + o(t^2) = 1 + \frac{t^2}{2} + o(t^2)$$
Now $Z_n = \frac{1}{\sqrt{n}}\sum_{i=1}^n Y_i$. By independence, the MGF of $Z_n$ is:
$$M_{Z_n}(t) = \left[M_Y\!\left(\frac{t}{\sqrt{n}}\right)\right]^n = \left[1 + \frac{t^2}{2n} + o\!\left(\frac{t^2}{n}\right)\right]^n$$
Using the limit $\lim_{n\to\infty}(1 + \frac{a}{n})^n = e^a$:
$$\lim_{n\to\infty} M_{Z_n}(t) = e^{t^2 / 2}$$
Since $e^{t^2/2}$ is the unique MGF of $\mathcal{N}(0, 1)$, Lévy's Continuity Theorem guarantees $Z_n \xrightarrow{d} \mathcal{N}(0,1)$.

### 3. Confidence Interval Formulas
**A. Known $\sigma$ (or large $n$)** — $(1-\alpha)100\%$ CI for $\mu$:
Since $P\!\left(-z_{\alpha/2} \le \frac{\bar{X} - \mu}{\sigma/\sqrt{n}} \le z_{\alpha/2}\right) = 1-\alpha$, solving for $\mu$ gives:
$$\bar{X} \pm z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$$
Common critical values: $90\% \to z_{0.05} = 1.645$; $\;95\% \to z_{0.025} = 1.96$; $\;99\% \to z_{0.005} = 2.576$.

**Sample Size for Margin of Error $E$**:
Setting $E \ge z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$ gives:
$$n = \left\lceil \left(\frac{z_{\alpha/2}\,\sigma}{E}\right)^2 \right\rceil$$

**B. Unknown $\sigma$, Normal population** — $(1-\alpha)100\%$ $t$-CI for $\mu$:
$$\bar{X} \pm t_{\alpha/2,\, n-1}\frac{S}{\sqrt{n}}$$

**C. Population Proportion $p$ (Large $n$)** — $(1-\alpha)100\%$ Wald CI:
$$\hat{p} \pm z_{\alpha/2}\sqrt{\frac{\hat{p}(1-\hat{p})}{n}}, \quad \text{where } \hat{p} = \frac{X}{n}$$

### 4. Test Statistics & Distributions
1. **One-Sample $z$-test** ($H_0: \mu = \mu_0$):
   $$Z = \frac{\bar{X} - \mu_0}{\sigma / \sqrt{n}} \sim \mathcal{N}(0, 1) \text{ under } H_0$$
2. **One-Sample $t$-test** ($H_0: \mu = \mu_0$, $\sigma$ unknown):
   $$T = \frac{\bar{X} - \mu_0}{S / \sqrt{n}} \sim t_{n-1} \text{ under } H_0$$
   *Why $t_{n-1}$?* If $Z \sim \mathcal{N}(0,1)$ and $V = \frac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}$ are independent, then by definition $T = \frac{Z}{\sqrt{V / (n-1)}} = \frac{\bar{X}-\mu_0}{S/\sqrt{n}} \sim t_{n-1}$.
3. **Chi-Squared Distribution**: If $Z_1, \dots, Z_k \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0,1)$, then $\sum_{i=1}^k Z_i^2 \sim \chi^2_k$, with $\mathbb{E}[\chi^2_k] = k$ and $\text{Var}(\chi^2_k) = 2k$.
4. **Pearson's $\chi^2$ Statistic** (Goodness-of-Fit & Independence):
   $$\chi^2 = \sum_{i} \frac{(O_i - E_i)^2}{E_i}$$
   For an $r \times c$ contingency table with total $N$, expected count under independence is:
   $$E_{ij} = \frac{(\text{Row } i \text{ Total}) \times (\text{Col } j \text{ Total})}{N}$$
5. **$\chi^2$ Test for Variance** ($H_0: \sigma^2 = \sigma_0^2$, Normal population):
   $$\chi^2 = \frac{(n-1)S^2}{\sigma_0^2} \sim \chi^2_{n-1} \text{ under } H_0$$

### 5. Common Mistakes
- **Using $t_{\alpha}$ instead of $t_{\alpha/2}$** for a two-tailed test or confidence interval.
- **Forgetting $\sqrt{n}$** in the denominator of $\text{SE}(\bar{X}) = \sigma / \sqrt{n}$.
- **Applying $\chi^2$ test to proportions/percentages** instead of raw counts $O_i, E_i$. The $\chi^2$ formula requires **counts**, not percentages!
- **Confusing $\text{df}$**: One-sample $t$-test has $\text{df}=n-1$; two-sample pooled $t$-test has $\text{df}=n_1+n_2-2$; goodness-of-fit has $\text{df}=k-1-m$; $r \times c$ independence has $\text{df}=(r-1)(c-1)$.

---

## E. Worked Examples

### Example 1 (Beginner — CLT Probability)
**Problem**: Service times at a ticket counter are i.i.d. $\text{Uniform}(0, 12)$ minutes. For a random sample of $n = 48$ customers, approximate $P(\bar{X} > 6.5)$.

**Solution**:
1. Population mean: $\mu = \frac{0+12}{2} = 6$.
2. Population variance: $\sigma^2 = \frac{(12-0)^2}{12} = 12$.
3. By CLT ($n = 48 \ge 30$): $\bar{X} \approx \mathcal{N}\!\left(6,\; \frac{12}{48}\right) = \mathcal{N}(6,\; 0.25)$, so $\text{SE}(\bar{X}) = \sqrt{0.25} = 0.5$.
4. Standardize:
   $$P(\bar{X} > 6.5) \approx P\!\left(Z > \frac{6.5 - 6}{0.5}\right) = P(Z > 1) = 1 - \Phi(1) \approx 1 - 0.8413 = \mathbf{0.1587}$$

---

### Example 2 (Intermediate — Confidence Interval & Sample Size)
**Problem**: A random sample of $n = 64$ servers has mean response time $\bar{x} = 52\text{ ms}$. Known population standard deviation is $\sigma = 8\text{ ms}$.
(a) Construct a $95\%$ CI for $\mu$ ($z_{0.025} = 1.96$).
(b) How many servers must be sampled to achieve a margin of error $E \le 1\text{ ms}$ at $95\%$ confidence?

**Solution**:
(a) $\text{SE} = \frac{8}{\sqrt{64}} = 1\text{ ms}$.
    $95\%\text{ CI} = 52 \pm 1.96(1) = \mathbf{[50.04,\; 53.96]\text{ ms}}$.
(b) $n = \left\lceil \left(\frac{1.96 \times 8}{1}\right)^2 \right\rceil = \lceil (15.68)^2 \rceil = \lceil 245.8624 \rceil = \mathbf{246}$.

---

### Example 3 (GATE-Level — One-Sample $t$-Test)
**Problem**: A battery manufacturer claims mean life is $\mu_0 = 100$ hours. A consumer group tests $n = 16$ batteries (assumed Normal) and finds $\bar{x} = 105$ hours with sample standard deviation $s = 8$ hours. Test $H_0: \mu = 100$ vs $H_1: \mu \ne 100$ at $\alpha = 0.05$. Given $t_{0.025, 15} = 2.131$.

**Solution**:
1. Since $\sigma$ is unknown and $n = 16 < 30$, use a one-sample $t$-test with $\text{df} = 16 - 1 = 15$.
2. Compute test statistic:
   $$t = \frac{105 - 100}{8 / \sqrt{16}} = \frac{5}{2} = \mathbf{2.5}$$
3. Compare $|t| = 2.5$ with $t_{0.025, 15} = 2.131$.
4. Since $|t| = 2.5 > 2.131$ (two-tailed $p\text{-value} \approx 0.0245 < 0.05$), we **reject $H_0$** at $\alpha = 0.05$.

---

### Example 4 (Tricky — $\chi^2$ Test of Independence vs. Proportions Trap)
**Problem**: An ML team tests two models (A and B) on 100 samples (50 each) and records Correct vs. Incorrect predictions:
- Model A: 30 Correct, 20 Incorrect (Total 50)
- Model B: 10 Correct, 40 Incorrect (Total 50)
Test whether accuracy is independent of the model at $\alpha = 0.05$ ($\chi^2_{0.05, 1} = 3.841$).

**Solution**:
1. Overall totals: Correct $= 40$, Incorrect $= 60$, Grand Total $N = 100$.
2. Expected counts under $H_0$ (independence):
   - $E_{A,\text{Correct}} = \frac{50 \times 40}{100} = 20$, $\;E_{A,\text{Incorrect}} = \frac{50 \times 60}{100} = 30$.
   - $E_{B,\text{Correct}} = \frac{50 \times 40}{100} = 20$, $\;E_{B,\text{Incorrect}} = \frac{50 \times 60}{100} = 30$.
3. Compute $\chi^2$:
   $$\chi^2 = \frac{(30-20)^2}{20} + \frac{(20-30)^2}{30} + \frac{(10-20)^2}{20} + \frac{(40-30)^2}{30} = 5 + \frac{10}{3} + 5 + \frac{10}{3} = \frac{50}{3} \approx \mathbf{16.67}$$
4. $\text{df} = (2-1)(2-1) = 1$. Since $16.67 > 3.841$, **reject $H_0$**. Model choice and accuracy are not independent.

---

## F. GATE Problem-Solving

### How Questions Are Framed in GATE DA
1. **NAT (Numerical Answer Type)**: Compute a $z$-statistic, $t$-statistic, $\chi^2$-statistic, minimum sample size $n$, or CI width/endpoint.
2. **Conceptual MCQ/MSQ**: Interpreting $p$-values, confidence intervals, Type I/II errors, power, degrees of freedom, and CLT assumptions (e.g., infinite variance).

### Common Patterns & Shortcuts
- **CI Width Scaling**: Width $W = 2 z_{\alpha/2} \frac{\sigma}{\sqrt{n}}$. To **halve** the CI width, you must **quadruple ($4\times$)** the sample size $n$.
- **$z$-test vs. $t$-test Dual Check**: A two-sided hypothesis test $H_0: \mu = \mu_0$ at level $\alpha$ rejects $H_0$ **if and only if** $\mu_0$ lies **outside** the $(1-\alpha)100\%$ confidence interval for $\mu$.
- **$\chi^2$ Goodness-of-Fit with Uniform $E_i$**: When $E_1 = \dots = E_k = E$, $\chi^2 = \frac{1}{E}\sum O_i^2 - N$ (fast arithmetic check!).

### Common Traps
1. **Trap**: "The $p$-value is the probability that $H_0$ is true." $\to$ **FALSE**. $p$-value is $P(\text{data this extreme or more} \mid H_0 \text{ is true})$.
2. **Trap**: "A $95\%$ CI $[a, b]$ means $P(a \le \mu \le b) = 0.95$." $\to$ **FALSE** once $a, b$ are fixed numbers.
3. **Trap**: Using $n$ instead of $n-1$ for $\text{df}$ in a one-sample $t$-test or $\chi^2$ variance test.

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — MCQ (Conceptual)]
Which of the following statements about a $95\%$ confidence interval $[L, U]$ for a population mean $\mu$ is **TRUE**?
- (A) There is a $0.95$ probability that the true mean $\mu$ lies in the observed interval $[12.4, 15.6]$.
- (B) If the sample size $n$ is doubled while keeping $\sigma$ and confidence level fixed, the width of the confidence interval is halved.
- (C) Increasing the confidence level from $95\%$ to $99\%$ (with $n$ and $\sigma$ fixed) increases the width of the confidence interval.
- (D) The Central Limit Theorem guarantees that $X_i$ becomes normally distributed as $n \to \infty$.

**Solution**: **Correct Answer: (C)**.
- Increasing confidence from $95\%$ to $99\%$ increases $z_{\alpha/2}$ from $1.96$ to $2.576$, widening $\bar{X} \pm z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$.
- **Why (A) is wrong**: $[12.4, 15.6]$ is a realized fixed interval; $\mu$ is a fixed constant, so it is either in the interval (prob 1) or not (prob 0).
- **Why (B) is wrong**: Width scales as $1/\sqrt{n}$, so doubling $n$ divides width by $\sqrt{2}$, not $2$ (you need $4n$ to halve width).
- **Why (D) is wrong**: CLT applies to the *sample mean* $\bar{X}$ (or sum), not the individual observations $X_i$.

---

### Q2. [ORIGINAL PRACTICE — NAT]
A data scientist wants to estimate the mean click-through time with a $95\%$ confidence interval of margin of error at most $2$ seconds. From historical data, the population standard deviation is $\sigma = 10$ seconds. Using $z_{0.025} = 1.96$, what is the **minimum** integer sample size $n$ required?

**Solution**:
$$E = z_{0.025}\frac{\sigma}{\sqrt{n}} \le 2 \implies \sqrt{n} \ge \frac{1.96 \times 10}{2} = 9.8 \implies n \ge (9.8)^2 = 96.04$$
Since $n$ must be an integer, $n_{\min} = \mathbf{97}$.
*(Distractor check: rounding $96.04$ down to $96$ fails to meet $E \le 2$.)*

---

### Q3. [ORIGINAL PRACTICE — MSQ]
Which of the following statements regarding hypothesis testing are **CORRECT**?
- (A) Decreasing the significance level $\alpha$ (while keeping $n$ fixed) generally increases the Type II error probability $\beta$.
- (B) Student's $t$-distribution with $\nu$ degrees of freedom has heavier tails than $\mathcal{N}(0, 1)$.
- (C) In a $\chi^2$ goodness-of-fit test with $6$ categories where $1$ parameter is estimated from the sample, the degrees of freedom are $5$.
- (D) If a $p$-value is $0.03$, we reject $H_0$ at $\alpha = 0.05$ but fail to reject $H_0$ at $\alpha = 0.01$.

**Solution**: **Correct Answers: (A), (B), (D)**.
- **(A) True**: Tightening the rejection threshold $\alpha$ makes it harder to reject $H_0$, increasing $\beta$ (and lowering power $1-\beta$).
- **(B) True**: Estimating $\sigma$ by $S$ adds variability, giving $t_\nu$ heavier tails than $\mathcal{N}(0,1)$.
- **(C) False**: $\text{df} = k - 1 - m = 6 - 1 - 1 = 4$, not $5$.
- **(D) True**: Reject iff $p \le \alpha$. Here $0.01 < 0.03 \le 0.05$.

---

### Q4. [ORIGINAL PRACTICE — NAT]
A fair 6-sided die is suspected of bias. It is rolled $120$ times, yielding observed counts $[18, 22, 16, 24, 15, 25]$ for faces $1$ through $6$. Compute the Pearson $\chi^2$ test statistic for testing $H_0$: the die is fair. (Round to 2 decimal places.)

**Solution**:
Expected count for each face under $H_0$: $E_i = 120 / 6 = 20$.
$$\chi^2 = \frac{(18-20)^2 + (22-20)^2 + (16-20)^2 + (24-20)^2 + (15-20)^2 + (25-20)^2}{20}$$
$$\chi^2 = \frac{4 + 4 + 16 + 16 + 25 + 25}{20} = \frac{90}{20} = \mathbf{4.50}$$

---

### Q5. [ORIGINAL PRACTICE — MCQ]
A sample of $n = 25$ observations from a Normal population gives sample variance $s^2 = 18$. To test $H_0: \sigma^2 = 10$ vs $H_1: \sigma^2 > 10$, what is the test statistic and its distribution under $H_0$?
- (A) $45.0$, $\chi^2_{25}$
- (B) $43.2$, $\chi^2_{24}$
- (C) $43.2$, $t_{24}$
- (D) $1.8$, $F_{24, 24}$

**Solution**: **Correct Answer: (B)**.
$$\chi^2 = \frac{(n-1)s^2}{\sigma_0^2} = \frac{24 \times 18}{10} = \mathbf{43.2} \sim \chi^2_{24}$$
- **Why (A) is wrong**: Uses $n=25$ instead of $n-1=24$.
- **Why (C) is wrong**: Variance tests use $\chi^2$, not $t$.
- **Why (D) is wrong**: $F$-test is for comparing *two* sample variances, not one sample variance against a constant $\sigma_0^2$.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q40` | DA 2025 | MCQ (2M) | Sum of i.i.d. Bernoulli RVs (Binomial / CLT) | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q54` | DA 2025 | MSQ (2M) | Sample Proportion Estimator Properties | `A;C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q45` | DA 2026 | MCQ (2M) | Limit of Poisson Partial Sum via CLT | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q53` | DA 2026 | MSQ (2M) | Distribution of Sample Mean & Variance of Normal RVs | `A;B;C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
| Concept | Formula / Rule | Conditions / df |
| :--- | :--- | :--- |
| **CLT** | $\frac{\bar{X} - \mu}{\sigma/\sqrt{n}} \xrightarrow{d} \mathcal{N}(0,1)$ | i.i.d., $\mu, \sigma^2 < \infty$, large $n$ ($n \ge 30$) |
| **$z$-CI for $\mu$** | $\bar{X} \pm z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$ | Normal with known $\sigma$, or large $n$ |
| **$t$-CI for $\mu$** | $\bar{X} \pm t_{\alpha/2, n-1}\frac{S}{\sqrt{n}}$ | Normal population, $\sigma$ unknown ($\text{df}=n-1$) |
| **Proportion CI** | $\hat{p} \pm z_{\alpha/2}\sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$ | $n\hat{p} \ge 5,\; n(1-\hat{p}) \ge 5$ |
| **$z$-test ($\mu$)** | $Z = \frac{\bar{X}-\mu_0}{\sigma/\sqrt{n}}$ | Normal with known $\sigma$, or large $n$ |
| **$t$-test ($\mu$)** | $T = \frac{\bar{X}-\mu_0}{S/\sqrt{n}}$ | Normal, $\sigma$ unknown ($\text{df}=n-1$) |
| **$\chi^2$ GoF** | $\sum \frac{(O_i - E_i)^2}{E_i}$ | $E_i \ge 5$; $\text{df} = k - 1 - m$ |
| **$\chi^2$ Indep.** | $\sum \frac{(O_{ij} - E_{ij})^2}{E_{ij}}$ | $E_{ij} = \frac{R_i C_j}{N}$; $\text{df} = (r-1)(c-1)$ |
| **$\chi^2$ Variance** | $\frac{(n-1)S^2}{\sigma_0^2}$ | Normal population; $\text{df} = n-1$ |

### Quick Recall Questions
1. **When does the classical CLT fail?** When the population has infinite variance (e.g., Cauchy distribution).
2. **Why is $S^2$ divided by $n-1$?** To make $\mathbb{E}[S^2] = \sigma^2$ (unbiased), compensating for the 1 degree of freedom lost in estimating $\mu$ by $\bar{X}$.
3. **If $p$-value $= 0.02$ and $\alpha = 0.05$, what is the decision?** Reject $H_0$ ($p \le \alpha$).

---

## J. Mastery Test
**Instructions**: 5 questions | 15 minutes | Total Marks: 8 (Q1–Q2: 1 mark each, $-1/3$ negative marking for MCQ; Q3–Q5: 2 marks each, $-2/3$ negative marking for MCQ, $0$ for MSQ/NAT). **Target**: $\ge 6.5 / 8$ ($\ge 80\%$) without notes.

1. **[1 Mark — MCQ]** If $X_1, \dots, X_{100}$ are i.i.d. with mean $10$ and variance $25$, what is $\text{Var}(\bar{X})$?
   - (A) $25$ (B) $2.5$ (C) $0.25$ (D) $0.5$
2. **[1 Mark — MCQ]** A $90\%$ CI for $\mu$ is $[20, 30]$. Which null hypothesis $H_0: \mu = \mu_0$ is rejected at $\alpha = 0.10$ (two-tailed)?
   - (A) $\mu_0 = 22$ (B) $\mu_0 = 25$ (C) $\mu_0 = 30$ (D) $\mu_0 = 32$
3. **[2 Marks — NAT]** For a one-sample $t$-test with $n = 9$, $\bar{x} = 14$, $s = 6$, and $H_0: \mu = 10$, compute the $t$-statistic.
4. **[2 Marks — NAT]** A $3 \times 4$ contingency table is tested for independence using a $\chi^2$ test. What are the degrees of freedom?
5. **[2 Marks — MSQ]** Which of the following increase the **Power** ($1-\beta$) of a hypothesis test?
   - (A) Increasing sample size $n$
   - (B) Decreasing significance level $\alpha$
   - (C) Increasing the true effect size $|\mu_1 - \mu_0|$
   - (D) Decreasing population standard deviation $\sigma$

### Answer Key & Solutions
1. **(C) $0.25$**: $\text{Var}(\bar{X}) = \sigma^2/n = 25/100 = 0.25$.
2. **(D) $\mu_0 = 32$**: Reject $H_0$ at $\alpha = 0.10$ iff $\mu_0 \notin [20, 30]$. Only $32$ is outside.
3. **$2$**: $t = \frac{14 - 10}{6/\sqrt{9}} = \frac{4}{2} = 2$.
4. **$6$**: $\text{df} = (r-1)(c-1) = (3-1)(4-1) = 2 \times 3 = 6$.
5. **(A), (C), (D)**: Larger $n$, larger effect size, and smaller $\sigma$ all increase signal-to-noise ratio and power. Decreasing $\alpha$ (B) *decreases* power.
