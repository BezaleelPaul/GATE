# Standalone Topic Test 02 — DA: Linear Algebra & ML Optimization Math (ORIGINAL PRACTICE)

> **Label:** `ORIGINAL PRACTICE` | **Duration:** 20 Minutes | **Total Marks:** 10 (6 Questions)  
> **Marking Scheme:** Q1–Q2 (1 Mark each; MCQ: $-1/3$, NAT: $0$); Q3–Q6 (2 Marks each; MCQ: $-2/3$, MSQ/NAT: $0$).

---

## Questions

**Q1. [ORIGINAL PRACTICE | NAT | 1 Mark]**  
Let $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Compute $\det(A^3)$ (exact integer).

**Q2. [ORIGINAL PRACTICE | NAT | 1 Mark]**  
Find the nullity of the matrix $M = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{bmatrix}$.

**Q3. [ORIGINAL PRACTICE | MCQ | 2 Marks]**  
Consider the least-squares objective $f(w) = \frac{1}{2}\|Xw - y\|_2^2$ where $X = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and $y = \begin{bmatrix} 5 \\ 11 \end{bmatrix}$. What is the gradient $\nabla f(w)$ evaluated at $w = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$?
- (A) $[38, 54]^T$
- (B) $[-38, -54]^T$
- (C) $[-19, -27]^T$
- (D) $[-16, -24]^T$

**Q4. [ORIGINAL PRACTICE | MSQ | 2 Marks]**  
Let $B = \begin{bmatrix} 3 & 0 \\ 0 & -4 \end{bmatrix}$. Which of the following statements about $B$ is/are **TRUE**?
- (A) The singular values of $B$ are $4$ and $3$.
- (B) The eigenvalues of $B$ are $3$ and $-4$.
- (C) The Frobenius norm $\|B\|_F$ is $5$.
- (D) The spectral norm $\|B\|_2$ (induced 2-norm) is $3$.

**Q5. [ORIGINAL PRACTICE | NAT | 2 Marks]**  
For binary cross-entropy loss $L(z, y) = -[y \ln \sigma(z) + (1 - y)\ln(1 - \sigma(z))]$ where $\sigma(z) = \frac{1}{1 + e^{-z}}$, compute $L(0, 1)$ rounded to **3 decimal places** ($\ln 2 \approx 0.6931$).

**Q6. [ORIGINAL PRACTICE | MCQ | 2 Marks]**  
A function $f: \mathbb{R}^n \to \mathbb{R}$ is twice continuously differentiable. If its Hessian $\nabla^2 f(x)$ is **positive definite** for all $x \in \mathbb{R}^n$, which of the following MUST hold?
- (A) $f$ is strictly convex and any stationary point is the unique global minimum.
- (B) $f$ has at least one stationary point.
- (C) $f$ is bounded above.
- (D) Every eigenvalue of $\nabla^2 f(x)$ is non-positive.

---

## Answer Key & Solutions

| Q | Type | Marks | Answer |
|---|---|---|---|
| Q1 | NAT | 1 | `27` |
| Q2 | NAT | 1 | `1` |
| Q3 | MCQ | 2 | `(B)` |
| Q4 | MSQ | 2 | `(A), (B), (C)` |
| Q5 | NAT | 2 | `0.693` |
| Q6 | MCQ | 2 | `(A)` |

- **Q1:** Eigenvalues of $A$ are $2 \pm 1 = \{3, 1\}$, so $\det(A) = 3 \cdot 1 = 3$, and $\det(A^3) = 3^3 = 27$.
- **Q2:** Row 2 is $2 \times$ Row 1, while Row 3 is linearly independent of Row 1 $\implies \text{rank}(M) = 2$. By Rank-Nullity, $\text{nullity}(M) = 3 - 2 = 1$.
- **Q3:** $\nabla f(w) = X^T(Xw - y)$. At $w = 0$, $\nabla f(0) = -X^T y = -\begin{bmatrix} 1 & 3 \\ 2 & 4 \end{bmatrix} \begin{bmatrix} 5 \\ 11 \end{bmatrix} = -\begin{bmatrix} 38 \\ 54 \end{bmatrix} = [-38, -54]^T$.
- **Q4:** Singular values are $\sqrt{\lambda(B^T B)} = \{4, 3\}$ **(A)**. Diagonal entries are eigenvalues $3, -4$ **(B)**. $\|B\|_F = \sqrt{3^2 + (-4)^2} = 5$ **(C)**. Spectral norm $\|B\|_2 = \sigma_{\max}(B) = 4 \neq 3$ **(D is false)**.
- **Q5:** $\sigma(0) = 0.5$, so $L(0, 1) = -\ln(0.5) = \ln 2 \approx 0.693$.
- **Q6:** Positive definite Hessian everywhere implies strict convexity, so at most one stationary point exists and, if it exists, it is the unique global minimum **(A)**. (Note: $f(x) = e^x$ has $f''(x) = e^x > 0$ everywhere but has NO stationary point, so (B) is false!)
