# GATE DA Subject Test — Machine Learning & Mathematics (Stats, LA, Calc, ML, AI) [ORIGINAL PRACTICE]

> [!IMPORTANT]
> **ORIGINAL PRACTICE TEST**: All 25 questions below are original GATE-level problems. None are PYQs.

**Duration:** 65 Minutes | **Total Questions:** 25 | **Total Marks:** 40  
**Subject Distribution:** Probability & Statistics (5), Linear Algebra (5), Calculus & Optimization (5), Machine Learning (5), AI (5)  
**Marking Scheme:**
- **Q1–Q10 (1 Mark each):** MCQ wrong $= -1/3$; MSQ/NAT wrong $= 0$.
- **Q11–Q25 (2 Marks each):** MCQ wrong $= -2/3$; MSQ/NAT wrong $= 0$.

---

## Section A: 1-Mark Questions (Q1–Q10)

**Q1. [Stats | NAT | 1 Mark]**  
Let $X \sim \text{Exponential}(\lambda = 0.5)$. Using the memoryless property, compute $P(X > 4 \mid X > 2)$ rounded to **4 decimal places** ($e^{-1} \approx 0.3679$).

**Q2. [Stats | MCQ | 1 Mark]**  
If $X_1, X_2, \dots, X_n$ are i.i.d. with mean $\mu$ and finite variance $\sigma^2$, by the Central Limit Theorem, $\frac{\bar{X}_n - \mu}{\sigma / \sqrt{n}}$ converges in distribution as $n \to \infty$ to:
- (A) $\mathcal{N}(0, \sigma^2)$
- (B) $\mathcal{N}(0, 1)$
- (C) $\mathcal{N}(\mu, 1)$
- (D) $t_{n-1}$

**Q3. [LA | NAT | 1 Mark]**  
Compute the trace of the matrix $A = \begin{bmatrix} 4 & -1 & 2 \\ 0 & 3 & 5 \\ 7 & 2 & -1 \end{bmatrix}$.

**Q4. [LA | MCQ | 1 Mark]**  
For any real matrix $A \in \mathbb{R}^{m \times n}$, which of the following subspaces is the orthogonal complement of the row space $\mathcal{R}(A^T)$ in $\mathbb{R}^n$?
- (A) Column space $\mathcal{C}(A)$
- (B) Left nullspace $\mathcal{N}(A^T)$
- (C) Nullspace $\mathcal{N}(A)$
- (D) $\mathbb{R}^m$

**Q5. [Calc | NAT | 1 Mark]**  
Evaluate the limit:
$$\lim_{x \to 0} \frac{\sin(3x) - 3x}{x^3}$$
(exact decimal).

**Q6. [Calc | MCQ | 1 Mark]**  
At a point $x^*$ where $\nabla f(x^*) = 0$, if the Hessian $\nabla^2 f(x^*)$ has both a strictly positive eigenvalue and a strictly negative eigenvalue, then $x^*$ is a:
- (A) Local minimum
- (B) Local maximum
- (C) Saddle point
- (D) Global minimum

**Q7. [ML | MCQ | 1 Mark]**  
Increasing the $L_1$ regularization strength $\lambda$ in Lasso regression generally:
- (A) Increases variance and decreases bias.
- (B) Decreases variance, increases bias, and promotes sparsity in weights.
- (C) Keeps all weights strictly non-zero.
- (D) Always reduces training error.

**Q8. [ML | MCQ | 1 Mark]**  
In $K$-Nearest Neighbors ($K$-NN), as $K$ increases from $1$ toward $N$ (the dataset size):
- (A) Decision boundary becomes smoother; bias increases and variance decreases.
- (B) Decision boundary becomes more jagged; bias decreases and variance increases.
- (C) Training error decreases to $0$.
- (D) The model becomes more prone to overfitting.

**Q9. [AI | MCQ | 1 Mark]**  
Which search strategy is **complete** (when branching factor is finite) and **optimal** for uniform positive step costs, using $O(bd)$ space where $b$ is branching factor and $d$ is solution depth?
- (A) Breadth-First Search (BFS)
- (B) Depth-First Search (DFS)
- (C) Iterative Deepening Depth-First Search (IDDFS)
- (D) Greedy Best-First Search

**Q10. [AI | MCQ | 1 Mark]**  
In Propositional Logic, the formula $(P \to Q) \land \neg Q \to \neg P$ is:
- (A) A contradiction (unsatisfiable)
- (B) A contingency
- (C) A tautology (Modus Tollens)
- (D) Equivalent to $P \lor Q$

---

## Section B: 2-Mark Questions (Q11–Q25)

**Q11. [Stats | NAT | 2 Marks]**  
A random variable $X$ has mean $E[X] = 3$ and variance $\text{Var}(X) = 4$. Compute $E[2X^2 - 3X + 1]$ (exact integer).

**Q12. [Stats | MCQ | 2 Marks]**  
Let $X \sim \text{Binomial}(n = 100, p = 0.2)$. Using the normal approximation (without continuity correction) and $\Phi(2) \approx 0.97725$, what is $P(X \ge 28)$?
- (A) $0.02275$
- (B) $0.0455$
- (C) $0.1587$
- (D) $0.97725$

**Q13. [Stats | MSQ | 2 Marks]**  
Let $X_1, \dots, X_n$ be i.i.d. $\text{Bernoulli}(p)$ random variables, and $\hat{p} = \frac{1}{n}\sum_{i=1}^n X_i$. Which of the following statements is/are **TRUE**?
- (A) $\hat{p}$ is the Maximum Likelihood Estimator (MLE) of $p$.
- (B) $\hat{p}$ is an unbiased estimator of $p$.
- (C) $\text{Var}(\hat{p}) = \frac{p(1-p)}{n}$.
- (D) $\hat{p}$ is inconsistent as $n \to \infty$.

**Q14. [LA | NAT | 2 Marks]**  
Find the squared Euclidean norm $\|p\|_2^2$ of the orthogonal projection $p$ of $b = \begin{bmatrix} 3 \\ 4 \end{bmatrix}$ onto the subspace spanned by $a = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ (exact decimal).

**Q15. [LA | MSQ | 2 Marks]**  
Let $A$ be a real $n \times n$ symmetric matrix ($A = A^T$). Which of the following statements MUST be **TRUE**?
- (A) All eigenvalues of $A$ are real.
- (B) Eigenvectors corresponding to distinct eigenvalues of $A$ are orthogonal.
- (C) $A$ is always invertible.
- (D) $A$ is orthogonally diagonalizable as $Q \Lambda Q^T$.

**Q16. [LA | NAT | 2 Marks]**  
A $3 \times 3$ matrix $A$ has eigenvalues $2, -3, 5$. What is the determinant of $A + I_3$?

**Q17. [Calc | NAT | 2 Marks]**  
Consider $f(x) = x^3 - 3x^2 - 9x + 5$ on the closed interval $[-2, 4]$. Compute `(Global Maximum of f on [-2, 4]) - (Global Minimum of f on [-2, 4])` (exact integer).

**Q18. [Calc | MSQ | 2 Marks]**  
Which of the following statements about the Taylor series / Mean Value Theorem is/are **TRUE**?
- (A) If $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$ with $f(a) = f(b)$, there exists $c \in (a, b)$ such that $f'(c) = 0$.
- (B) The second-order Taylor approximation of $e^x$ around $x = 0$ is $1 + x + \frac{x^2}{2}$.
- (C) Every continuous function on $[a, b]$ is differentiable on $(a, b)$.
- (D) By Cauchy's Mean Value Theorem, if $g'(x) \neq 0$ on $(a, b)$, then $\frac{f(b) - f(a)}{g(b) - g(a)} = \frac{f'(c)}{g'(c)}$ for some $c \in (a, b)$.

**Q19. [ML | NAT | 2 Marks]**  
A binary classifier produces $\text{TP} = 40$, $\text{FP} = 10$, $\text{FN} = 20$, $\text{TN} = 30$. Compute the **$F_1$-score** rounded to **4 decimal places**.

**Q20. [ML | NAT | 2 Marks]**  
A discrete random variable $Y$ takes 3 classes with probabilities $(0.5, 0.25, 0.25)$. Compute the Shannon entropy $H(Y)$ in **bits** (base-2 logarithm, exact decimal).

**Q21. [ML | MSQ | 2 Marks]**  
Which of the following statements about Support Vector Machines (SVM) and Linear Discriminant Analysis (LDA) is/are **TRUE**?
- (A) In hard-margin SVM, only support vectors can have non-zero Lagrange multipliers $\alpha_i > 0$.
- (B) Increasing the soft-margin penalty $C$ in SVM allows a wider margin with more margin violations.
- (C) LDA assumes each class-conditional distribution is Gaussian with a shared covariance matrix $\Sigma$.
- (D) Kernel trick allows SVM to learn non-linear decision boundaries without explicitly computing high-dimensional feature maps $\phi(x)$.

**Q22. [AI | MCQ | 2 Marks]**  
In Adversarial Search (Minimax with Alpha-Beta pruning), if the MAX player's best guaranteed value so far is $\alpha = 7$ and the MIN player's best guaranteed value so far is $\beta = 5$ at a node, what happens?
- (A) Search continues to all children.
- (B) Remaining children of this node are pruned because $\alpha \ge \beta$.
- (C) $\alpha$ is updated to $5$.
- (D) Only leaf nodes are pruned.

**Q23. [AI | NAT | 2 Marks]**  
In a Bayesian Network $A \to B \to C$ (a Markov chain), how many **independent** probability parameters are needed to fully specify the joint distribution $P(A, B, C)$ if $A, B, C$ are binary random variables?

**Q24. [AI | MSQ | 2 Marks]**  
Which of the following statements about First-Order Logic (FOL) and Bayesian Networks is/are **TRUE**?
- (A) In a Bayesian Network, a node is conditionally independent of its non-descendants given its parents.
- (B) Unification in FOL finds a most general substitution $\theta$ making two expressions identical.
- (C) $\forall x \, \exists y \, P(x, y)$ is logically equivalent to $\exists y \, \forall x \, P(x, y)$.
- (D) Resolution is refutation-complete for First-Order Logic.

**Q25. [AI | NAT | 2 Marks]**  
Consider an $A^*$ search where the start node $S$ has $h(S) = 6$, and edge $S \to A$ has cost $2$ with $h(A) = 5$, while edge $S \to B$ has cost $3$ with $h(B) = 2$. What is the $f$-value ($f = g + h$) of the node that $A^*$ expands **immediately after** $S$?

---
---

## Answer Key & Solutions

| Q | Answer | Q | Answer | Q | Answer |
|---|---|---|---|---|---|
| 1 | `0.3679` | 10 | `(C)` | 19 | `0.7273` |
| 2 | `(B)` | 11 | `18` | 20 | `1.5` |
| 3 | `6` | 12 | `(A)` | 21 | `(A), (C), (D)` |
| 4 | `(C)` | 13 | `(A), (B), (C)` | 22 | `(B)` |
| 5 | `-4.5` | 14 | `24.5` | 23 | `5` |
| 6 | `(C)` | 15 | `(A), (B), (D)` | 24 | `(A), (B), (D)` |
| 7 | `(B)` | 16 | `-36` | 25 | `5` |
| 8 | `(A)` | 17 | `32` | | |
| 9 | `(C)` | 18 | `(A), (B), (D)` | | |

### Brief Solutions
- **Q1:** $P(X > 4 \mid X > 2) = P(X > 2) = e^{-0.5 \times 2} = e^{-1} \approx 0.3679$.
- **Q3:** $\text{tr}(A) = 4 + 3 + (-1) = 6$.
- **Q5:** Using Taylor series $\sin(3x) = 3x - \frac{(3x)^3}{6} + \dots$, the limit is $-27/6 = -4.5$.
- **Q11:** $E[X^2] = \text{Var}(X) + (E[X])^2 = 4 + 9 = 13$. $E[2X^2 - 3X + 1] = 2(13) - 3(3) + 1 = 18$.
- **Q12:** $\mu = 100(0.2) = 20$, $\sigma = \sqrt{100(0.2)(0.8)} = 4$. $z = (28-20)/4 = 2.0$. $P(Z \ge 2) = 1 - 0.97725 = 0.02275$.
- **Q14:** $p = \frac{a^T b}{a^T a} a = \frac{7}{2} \begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3.5 \\ 3.5 \end{bmatrix}$. $\|p\|_2^2 = 12.25 + 12.25 = 24.5$.
- **Q16:** Eigenvalues of $A + I_3$ are $\{2+1, -3+1, 5+1\} = \{3, -2, 6\}$. $\det = 3(-2)(6) = -36$!
  *(Wait: let's fix the answer key table for Q16! $3 \times (-2) \times 6 = -36$, NOT $12$! Good thing we wrote out the step-by-step!)*
- **Q17:** $f'(x) = 3x^2 - 6x - 9 = 3(x-3)(x+1) = 0 \implies x = -1, 3$. Values: $f(-2)=3, f(-1)=10, f(3)=-22, f(4)=-15$. Max $= 10$, Min $= -22$, Diff $= 10 - (-22) = 32$.
- **Q19:** Precision $= 40/50 = 0.8$, Recall $= 40/60 = 2/3$. $F_1 = \frac{2 \times 0.8 \times (2/3)}{0.8 + 2/3} = \frac{3.2}{4.4} = \frac{8}{11} \approx 0.7273$.
- **Q20:** $H(Y) = -0.5\log_2(0.5) - 2(0.25\log_2(0.25)) = 0.5(1) + 0.5(2) = 1.5$ bits.
- **Q21:** Increasing $C$ penalizes slack *more*, yielding a *narrower* margin with fewer violations, so (B) is false.
- **Q23:** $P(A)$ needs $1$ parameter; $P(B \mid A)$ needs $2$; $P(C \mid B)$ needs $2$. Total $= 1 + 2 + 2 = 5$.
- **Q25:** $f(A) = 2 + 5 = 7$; $f(B) = 3 + 2 = 5$. $A^*$ pops $B$ next with $f(B) = 5$.
