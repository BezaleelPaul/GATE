# GATE DA — Mixed-Concept High-Difficulty Practice Bank (ORIGINAL PRACTICE)

> [!IMPORTANT]
> **ORIGINAL PRACTICE ONLY**: Every question in this bank is an **original** GATE-level problem created from first principles to test cross-subject synthesis. None of these are Previous-Year Questions (PYQs).

**Target Paper:** GATE DA  
**Difficulty:** Hard (IIT-level cross-subject synthesis)  
**Question Count:** 15 (Mix of MCQ, MSQ, and NAT)  
**Subjects Spanned:** Probability & Statistics, Linear Algebra, Calculus & Optimization, Machine Learning, Artificial Intelligence, Python Programming & Data Structures, and SQL / Database Management.

---

## Questions

### Q1. [ORIGINAL PRACTICE | NAT | 2 Marks | Linear Algebra + ML (Ridge Regression)]
Consider a linear regression dataset with design matrix $X \in \mathbb{R}^{3 \times 2}$ and target vector $y \in \mathbb{R}^3$:
$$X = \begin{bmatrix} 1 & 0 \\ 0 & 2 \\ 0 & 0 \end{bmatrix}, \qquad y = \begin{bmatrix} 2 \\ 4 \\ 1 \end{bmatrix}$$
We fit a Ridge Regression model minimizing $J(w) = \|Xw - y\|_2^2 + \lambda \|w\|_2^2$ with regularization parameter $\lambda = 1$.

Compute the squared Euclidean norm $\|\hat{w}_{\text{ridge}}\|_2^2 = \hat{w}_1^2 + \hat{w}_2^2$ (exact decimal).

---

### Q2. [ORIGINAL PRACTICE | NAT | 2 Marks | Probability (Bayes) + Standard Distributions (Poisson)]
Incoming API requests to a server follow a Poisson process. Under normal traffic (Hypothesis $H_0$, prior probability $0.7$), the arrival rate is $\lambda_0 = 1$ request/hour. Under bot-attack traffic (Hypothesis $H_1$, prior probability $0.3$), the arrival rate is $\lambda_1 = 3$ requests/hour.

In a 1-hour observation window, exactly $N = 2$ requests arrive. Compute the posterior probability $P(H_1 \mid N = 2)$ rounded to **3 decimal places** (use $e^{-1} \approx 0.3679$, $e^{-3} \approx 0.0498$).

---

### Q3. [ORIGINAL PRACTICE | MCQ | 2 Marks | Calculus + ML (Logistic Regression with L2)]
For binary classification with $y \in \{0, 1\}$, a regularized logistic regression model minimizes:
$$L(w) = -\left[ y \ln \sigma(w^T x) + (1 - y) \ln(1 - \sigma(w^T x)) \right] + \frac{\lambda}{2} \|w\|_2^2$$
where $\sigma(z) = \frac{1}{1 + e^{-z}}$. Starting at $w^{(0)} = [0, 0]^T$, given a single training example $x = [2, -1]^T$ with label $y = 1$, learning rate $\eta = 0.5$, and $\lambda = 0.2$, what is the updated weight vector $w^{(1)}$ after one gradient descent step?
- (A) $[0.50, -0.25]^T$
- (B) $[-0.50, 0.25]^T$
- (C) $[0.40, -0.20]^T$
- (D) $[1.00, -0.50]^T$

---

### Q4. [ORIGINAL PRACTICE | NAT | 2 Marks | Linear Algebra (Eigenvalues) + ML (PCA)]
A centered 2D dataset has sample covariance matrix:
$$\Sigma = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$$
If Principal Component Analysis (PCA) projects the data onto the **first principal component** (1D), what fraction of the total variance is **retained**? (Round to **4 decimal places**.)

---

### Q5. [ORIGINAL PRACTICE | MCQ | 2 Marks | Python Programming (Closures + Mutable Defaults)]
What is the output of the following Python 3 code?
```python
def make_funcs():
    funcs = []
    for i in range(3):
        def f(x, acc=[]):
            acc.append(x + i)
            return sum(acc)
        funcs.append(f)
    return funcs

fs = make_funcs()
print([fs[0](1), fs[1](2), fs[2](3)])
```
- (A) `[1, 3, 5]`
- (B) `[3, 4, 5]`
- (C) `[3, 7, 12]`
- (D) `[1, 4, 9]`

---

### Q6. [ORIGINAL PRACTICE | MSQ | 2 Marks | SQL + Data Management]
Consider a table `Sales(id INT, dept TEXT, amt INT)` containing the following 6 rows:
```
(1, 'AI', 100)
(2, 'AI', NULL)
(3, 'AI', 200)
(4, 'ML', 50)
(5, 'ML', 50)
(6, NULL, 300)
```
We execute the following standard SQL query:
```sql
SELECT dept, COUNT(*), COUNT(amt), AVG(amt)
FROM Sales
GROUP BY dept
HAVING COUNT(*) >= 2;
```
Which of the following statements is/are **TRUE** about the query result?
- (A) The result contains exactly 2 rows: one for `'AI'` and one for `'ML'`.
- (B) For `'AI'`, `COUNT(*)` is `3` and `COUNT(amt)` is `2`.
- (C) For `'AI'`, `AVG(amt)` is `100.0` because `NULL` is treated as `0` by `AVG`.
- (D) The row `(6, NULL, 300)` is discarded by `HAVING COUNT(*) >= 2`, not because `dept` is `NULL`.

---

### Q7. [ORIGINAL PRACTICE | NAT | 2 Marks | ML (Decision Trees + Gini Impurity)]
A binary classification node contains $10$ samples: $6$ positive and $4$ negative. A candidate split partitions the node into a Left child ($4$ positive, $1$ negative) and a Right child ($2$ positive, $3$ negative).

Compute the **Gini impurity reduction** ($\Delta \text{Gini}$) achieved by this split (exact decimal).

---

### Q8. [ORIGINAL PRACTICE | NAT | 2 Marks | ML (SVM) + Optimization]
Consider a hard-margin linear SVM in $\mathbb{R}^2$ trained on three points:
- $x_1 = (1, 1)^T, \; y_1 = +1$
- $x_2 = (2, 0)^T, \; y_2 = +1$
- $x_3 = (0, 0)^T, \; y_3 = -1$

Find the minimum value of $\frac{1}{2}\|w\|_2^2$ subject to $y_i(w^T x_i + b) \ge 1$ for $i = 1, 2, 3$ (exact integer).

---

### Q9. [ORIGINAL PRACTICE | MCQ | 2 Marks | Calculus (Hessian) + Optimization (Newton's Method)]
Consider minimizing the smooth function $f(x, y) = x^4 + y^2 - 2xy + 4x$ using Newton's method:
$$z^{(k+1)} = z^{(k)} - \left[\nabla^2 f(z^{(k)})\right]^{-1} \nabla f(z^{(k)})$$
Starting at $z^{(0)} = (1, 1)^T$, what is $z^{(1)}$ after one full Newton step?
- (A) $(0.5, 0.5)^T$
- (B) $(0.4, 0.4)^T$
- (C) $(0.4, 1.0)^T$
- (D) $(-0.6, -0.6)^T$

---

### Q10. [ORIGINAL PRACTICE | MSQ | 2 Marks | AI (Informed Search: A*)]
Let $h_1(n)$ and $h_2(n)$ be two **admissible** and **consistent** heuristics for a graph search problem with strictly positive edge costs. Which of the following heuristics is/are guaranteed to be **both admissible and consistent**?
- (A) $h_A(n) = \max(h_1(n), h_2(n))$
- (B) $h_B(n) = \min(h_1(n), h_2(n))$
- (C) $h_C(n) = h_1(n) + h_2(n)$
- (D) $h_D(n) = 0.4 h_1(n) + 0.6 h_2(n)$

---

### Q11. [ORIGINAL PRACTICE | MCQ | 1 Mark | Statistics (Hypothesis Testing)]
A random sample of size $n = 25$ is drawn from a normal population with known standard deviation $\sigma = 5$. The sample mean is $\bar{X} = 52$. We test $H_0: \mu = 50$ against the two-sided alternative $H_1: \mu \neq 50$ at significance level $\alpha = 0.05$ (critical value $z_{0.025} = 1.96$, and $\Phi(2.0) \approx 0.97725$). Which of the following is **TRUE**?
- (A) The test statistic is $z = 2.0$, the two-sided $p$-value is $\approx 0.0455$, and we **reject** $H_0$.
- (B) The test statistic is $z = 2.0$, the two-sided $p$-value is $\approx 0.0228$, and we **reject** $H_0$.
- (C) The test statistic is $z = 0.4$, and we **fail to reject** $H_0$.
- (D) The test statistic is $z = 2.0$, and we **fail to reject** $H_0$ because $2.0 < 2.576$.

---

### Q12. [ORIGINAL PRACTICE | NAT | 2 Marks | ML (Naive Bayes) + Probability]
A Multinomial Naive Bayes spam filter has vocabulary size $|V| = 4$: `{free, win, meeting, project}` and uses **Laplace smoothing** ($\alpha = 1$).
- Prior probabilities: $P(\text{Spam}) = 0.5$, $P(\text{Ham}) = 0.5$.
- In Spam training documents, total word count is $6$, with counts: `free: 3, win: 2, meeting: 0, project: 1`.
- In Ham training documents, total word count is $6$, with counts: `free: 0, win: 1, meeting: 3, project: 2`.

Given a new message `"free meeting"`, compute the posterior probability $P(\text{Spam} \mid \text{"free meeting"})$ (exact fraction or decimal to **2 decimal places**).

---

### Q13. [ORIGINAL PRACTICE | MSQ | 2 Marks | ML (K-Means) + Python/Algorithms]
Consider running Lloyd's $K$-means clustering algorithm with $K = 2$ on 1D points $\{1, 2, 8, 10\}$ using squared Euclidean distance. Which of the following statements is/are **TRUE**?
- (A) If initial centroids are $\mu_1 = 1, \mu_2 = 2$, the algorithm converges in 2 assignment-update iterations to clusters $\{1, 2\}$ and $\{8, 10\}$.
- (B) The final converged within-cluster sum of squares (WCSS) for clusters $\{1, 2\}$ and $\{8, 10\}$ is $2.5$.
- (C) $K$-means is guaranteed to converge to the global minimum of WCSS regardless of initialization.
- (D) Each iteration of Lloyd's algorithm monotonically non-increases the WCSS objective.

---

### Q14. [ORIGINAL PRACTICE | NAT | 1 Mark | Statistics (Covariance & Linear Combinations)]
Let $X$ and $Y$ be two random variables with $\text{Var}(X) = 4$, $\text{Var}(Y) = 9$, and correlation coefficient $\rho(X, Y) = -0.5$.

Compute $\text{Var}(2X - Y)$ (exact integer).

---

### Q15. [ORIGINAL PRACTICE | NAT | 2 Marks | ML (Neural Networks & Backpropagation)]
Consider a 2-layer neural network with scalar input $x = 2$, hidden ReLU unit $a_1 = \max(0, w_1 x + b_1)$, and linear output $\hat{y} = w_2 a_1 + b_2$. The loss function is $L = \frac{1}{2}(\hat{y} - y)^2$ with true target $y = 3$.

Given current parameters $w_1 = 1.5, b_1 = -1, w_2 = -0.5, b_2 = 2$, compute the sum of gradients:
$$\frac{\partial L}{\partial w_1} + \frac{\partial L}{\partial w_2}$$
(exact integer/decimal).

---
---

## Detailed Solutions & Distractor Analysis

### Solution 1 — Answer: `3.56`
**Step-by-step derivation:**
- The Ridge normal equation is $(X^T X + \lambda I)\hat{w} = X^T y$.
- Compute $X^T X$:
  $$X^T X = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 0 & 2 \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 4 \end{bmatrix}.$$
- Add $\lambda I = I_2$:
  $$X^T X + I = \begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix}.$$
- Compute $X^T y$:
  $$X^T y = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \end{bmatrix} \begin{bmatrix} 2 \\ 4 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 \\ 8 \end{bmatrix}.$$
- Solve: $\hat{w}_1 = 2/2 = 1.0$, $\hat{w}_2 = 8/5 = 1.6$.
- $\|\hat{w}_{\text{ridge}}\|_2^2 = 1.0^2 + 1.6^2 = 1 + 2.56 = 3.56$.

---

### Solution 2 — Answer: `0.343`
**Step-by-step derivation:**
- Under Poisson($\lambda$), $P(N = 2 \mid \lambda) = \frac{e^{-\lambda} \lambda^2}{2!}$.
- $P(N = 2 \mid H_0) = \frac{e^{-1} \cdot 1^2}{2} = \frac{0.36788}{2} \approx 0.18394$.
- $P(N = 2 \mid H_1) = \frac{e^{-3} \cdot 3^2}{2} = \frac{0.04979 \times 9}{2} \approx 0.22404$.
- By Bayes' Theorem:
  $$P(H_1 \mid N = 2) = \frac{0.3 \times 0.22404}{0.3 \times 0.22404 + 0.7 \times 0.18394} = \frac{0.06721}{0.06721 + 0.12876} = \frac{0.06721}{0.19597} \approx 0.343.$$

---

### Solution 3 — Answer: `(A) [0.50, -0.25]^T`
**Step-by-step derivation:**
- Gradient of $L(w)$: $\nabla L(w) = (\sigma(w^T x) - y) x + \lambda w$.
- At $w^{(0)} = [0, 0]^T$: $\sigma(0) = 0.5$, and $\lambda w^{(0)} = [0, 0]^T$.
- $\nabla L(w^{(0)}) = (0.5 - 1) [2, -1]^T = [-1, 0.5]^T$.
- Update: $w^{(1)} = w^{(0)} - \eta \nabla L(w^{(0)}) = [0, 0]^T - 0.5 [-1, 0.5]^T = [0.50, -0.25]^T$.
**Distractor Analysis:**
- **(B)** adds the gradient instead of subtracting.
- **(C)** erroneously applies $\lambda$ to $x$ or scales by $(1-\lambda)$.
- **(D)** forgets $\eta = 0.5$ or $\sigma(0) = 0.5$.

---

### Solution 4 — Answer: `0.8571`
**Step-by-step derivation:**
- Characteristic polynomial of $\Sigma$: $\det(\Sigma - \lambda I) = (5 - \lambda)(2 - \lambda) - 4 = \lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1) = 0$.
- Eigenvalues are $\lambda_1 = 6$, $\lambda_2 = 1$.
- Fraction of variance retained by the first PC:
  $$\frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{6}{6 + 1} = \frac{6}{7} \approx 0.8571.$$

---

### Solution 5 — Answer: `(B) [3, 4, 5]`
**Step-by-step trace:**
1. On each iteration `i` (`0, 1, 2`), Python executes `def f(x, acc=[]):`, creating a **distinct function object** with its own fresh default list `acc`.
2. However, `i` inside `f`'s body is a **closure variable** resolved via late binding when `f` is *called*, at which point the loop has finished and `i == 2`.
3. `fs[0](1)` appends `1 + 2 = 3` to `fs[0]`'s `acc` $\implies$ `sum([3]) = 3`.
4. `fs[1](2)` appends `2 + 2 = 4` to `fs[1]`'s `acc` $\implies$ `sum([4]) = 4`.
5. `fs[2](3)` appends `3 + 2 = 5` to `fs[2]`'s `acc` $\implies$ `sum([5]) = 5`.
**Distractor Analysis:**
- **(A)** assumes early binding of `i` (`0, 1, 2`).
- **(C)** is the classic trap assuming all three functions share the *same* `acc` list (which only happens if `f` is defined once and called multiple times, not redefined per loop iteration).

---

### Solution 6 — Answer: `(A), (B), (D)`
**Step-by-step derivation:**
- `GROUP BY dept` forms 3 groups: `'AI'` (3 rows), `'ML'` (2 rows), and `NULL` (1 row).
- `HAVING COUNT(*) >= 2` keeps `'AI'` (3) and `'ML'` (2), and discards `NULL` (count 1 < 2). Thus **(A)** and **(D)** are true.
- For `'AI'`, `COUNT(*)` counts all 3 rows, whereas `COUNT(amt)` ignores `NULL` and counts 2 non-null values. Thus **(B)** is true.
- `AVG(amt)` ignores `NULL` and computes $(100 + 200)/2 = 150.0$, NOT $100.0$. Thus **(C)** is false.

---

### Solution 7 — Answer: `0.08`
**Step-by-step derivation:**
- Parent Gini: $1 - (0.6^2 + 0.4^2) = 1 - (0.36 + 0.16) = 0.48$.
- Left child ($5$ samples): $1 - (0.8^2 + 0.2^2) = 1 - (0.64 + 0.04) = 0.32$.
- Right child ($5$ samples): $1 - (0.4^2 + 0.6^2) = 0.48$.
- Weighted child Gini: $0.5(0.32) + 0.5(0.48) = 0.40$.
- $\Delta \text{Gini} = 0.48 - 0.40 = 0.08$.

---

### Solution 8 — Answer: `1`
**Step-by-step derivation:**
- Notice $x_1 = (1, 1)$ and $x_2 = (2, 0)$ lie on the line $u_1 + u_2 = 2$, while $x_3 = (0, 0)$ is at $u_1 + u_2 = 0$.
- Taking $w = (1, 1)^T$ and $b = -1$:
  - $y_1(w^T x_1 + b) = +1(2 - 1) = 1$
  - $y_2(w^T x_2 + b) = +1(2 - 1) = 1$
  - $y_3(w^T x_3 + b) = -1(0 - 1) = 1$
- Can $\|w\|_2$ be smaller? The distance between $(0,0)$ and the line passing through $(1,1)$ and $(2,0)$ is $\frac{2}{\sqrt{2}} = \sqrt{2}$, so the maximum possible slab width $2/\|w\|_2$ is at most $\sqrt{2}$, meaning $\|w\|_2 \ge \sqrt{2} \implies \frac{1}{2}\|w\|_2^2 \ge 1$.
- Hence the minimum is $1$.

---

### Solution 9 — Answer: `(B) (0.4, 0.4)^T`
**Step-by-step derivation:**
- Gradient: $\nabla f(x, y) = \begin{bmatrix} 4x^3 - 2y + 4 \\ 2y - 2x \end{bmatrix}$. At $(1, 1)$: $\nabla f(1, 1) = \begin{bmatrix} 6 \\ 0 \end{bmatrix}$.
- Hessian: $\nabla^2 f(x, y) = \begin{bmatrix} 12x^2 & -2 \\ -2 & 2 \end{bmatrix}$. At $(1, 1)$: $H = \begin{bmatrix} 12 & -2 \\ -2 & 2 \end{bmatrix}$.
- $\det(H) = 24 - 4 = 20$, so $H^{-1} = \frac{1}{20} \begin{bmatrix} 2 & 2 \\ 2 & 12 \end{bmatrix}$.
- Newton step: $-H^{-1} \nabla f = -\frac{1}{20} \begin{bmatrix} 12 \\ 12 \end{bmatrix} = \begin{bmatrix} -0.6 \\ -0.6 \end{bmatrix}$.
- $z^{(1)} = \begin{bmatrix} 1 \\ 1 \end{bmatrix} + \begin{bmatrix} -0.6 \\ -0.6 \end{bmatrix} = \begin{bmatrix} 0.4 \\ 0.4 \end{bmatrix}$.
**Distractor Analysis:**
- **(D)** reports the step $\Delta z = (-0.6, -0.6)^T$ instead of $z^{(0)} + \Delta z$.

---

### Solution 10 — Answer: `(A), (B), (D)`
**Step-by-step derivation:**
- **(A) True:** Both admissibility ($\max(h_1, h_2) \le h^*$) and consistency ($\max(h_1(n), h_2(n)) \le c(n, n') + \max(h_1(n'), h_2(n'))$) are preserved under $\max$.
- **(B) True:** Similarly preserved under $\min$ (since $\min(a,b) \le a \le c + h_1(n')$ and $\le c + h_2(n')$).
- **(C) False:** $h_1 + h_2$ can exceed $h^*(n)$ (e.g., if $h_1 = h_2 = h^*$, their sum is $2h^* > h^*$), violating admissibility.
- **(D) True:** Any convex combination $\alpha h_1 + (1-\alpha) h_2$ with $\alpha \in [0, 1]$ preserves both admissibility and consistency.

---

### Solution 11 — Answer: `(A)`
**Step-by-step derivation:**
- Standard error: $\text{SE} = \sigma / \sqrt{n} = 5 / \sqrt{25} = 1$.
- $z = \frac{52 - 50}{1} = 2.0$.
- Two-sided $p$-value $= 2 \cdot (1 - \Phi(2.0)) = 2(1 - 0.97725) = 0.0455$.
- Since $0.0455 < \alpha = 0.05$ (equivalently $|z| = 2.0 > 1.96$), we **reject** $H_0$.
**Distractor Analysis:**
- **(B)** gives the one-sided $p$-value $0.02275$.
- **(C)** forgets $\sqrt{n}$ in the denominator ($\frac{52-50}{5} = 0.4$).

---

### Solution 12 — Answer: `0.5` (or `0.50`)
**Step-by-step derivation:**
- With Laplace smoothing ($\alpha = 1$, $|V| = 4$), denominator for both classes is $6 + 4 = 10$.
- **Spam:** $P(\text{free} \mid \text{Spam}) = \frac{3+1}{10} = 0.4$, $P(\text{meeting} \mid \text{Spam}) = \frac{0+1}{10} = 0.1$.
  - Joint likelihood $\propto 0.5 \times 0.4 \times 0.1 = 0.02$.
- **Ham:** $P(\text{free} \mid \text{Ham}) = \frac{0+1}{10} = 0.1$, $P(\text{meeting} \mid \text{Ham}) = \frac{3+1}{10} = 0.4$.
  - Joint likelihood $\propto 0.5 \times 0.1 \times 0.4 = 0.02$.
- $P(\text{Spam} \mid \text{"free meeting"}) = \frac{0.02}{0.02 + 0.02} = 0.50$.

---

### Solution 13 — Answer: `(A), (B), (D)`
**Step-by-step derivation:**
- Iteration 1: $\mu_1 = 1, \mu_2 = 2$. Assignments: $\{1\}$ and $\{2, 8, 10\}$. New centroids: $\mu_1 = 1$, $\mu_2 = (2+8+10)/3 = 20/3 \approx 6.67$.
- Iteration 2: Distance from $2$ to $1$ is $1$, to $6.67$ is $4.67 \implies 2$ moves to cluster 1! Assignments: $\{1, 2\}$ and $\{8, 10\}$. New centroids: $\mu_1 = 1.5, \mu_2 = 9$.
- Iteration 3: Assignments unchanged $\implies$ converged in 2 update steps (**A is true**).
- WCSS $= (1 - 1.5)^2 + (2 - 1.5)^2 + (8 - 9)^2 + (10 - 9)^2 = 0.25 + 0.25 + 1 + 1 = 2.5$ (**B is true**).
- Lloyd's algorithm can get stuck in local minima (**C is false**), though each step monotonically non-increases WCSS (**D is true**).

---

### Solution 14 — Answer: `37`
**Step-by-step derivation:**
- $\text{Cov}(X, Y) = \rho(X, Y) \sqrt{\text{Var}(X)\text{Var}(Y)} = -0.5 \times 2 \times 3 = -3$.
- $\text{Var}(2X - Y) = 2^2 \text{Var}(X) + (-1)^2 \text{Var}(Y) + 2(2)(-1)\text{Cov}(X, Y)$
  $$= 4(4) + 9 - 4(-3) = 16 + 9 + 12 = 37.$$

---

### Solution 15 — Answer: `-2`
**Step-by-step derivation:**
- Forward pass:
  - $z_1 = w_1 x + b_1 = 1.5(2) - 1 = 2.0 > 0 \implies a_1 = 2.0$.
  - $\hat{y} = w_2 a_1 + b_2 = (-0.5)(2.0) + 2 = 1.0$.
- Backward pass:
  - $\frac{\partial L}{\partial \hat{y}} = \hat{y} - y = 1.0 - 3.0 = -2.0$.
  - $\frac{\partial L}{\partial w_2} = \frac{\partial L}{\partial \hat{y}} \cdot a_1 = (-2.0)(2.0) = -4.0$.
  - $\frac{\partial L}{\partial a_1} = \frac{\partial L}{\partial \hat{y}} \cdot w_2 = (-2.0)(-0.5) = 1.0$.
  - Since $z_1 > 0$, $\frac{\partial a_1}{\partial z_1} = 1 \implies \frac{\partial L}{\partial w_1} = 1.0 \cdot x = 2.0$.
- Sum: $\frac{\partial L}{\partial w_1} + \frac{\partial L}{\partial w_2} = 2.0 + (-4.0) = -2$.
