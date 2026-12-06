# Combinatorics, Recurrence Relations & Generating Functions

## Metadata
- **Syllabus IDs**: `CS-EM-DM-007`, `CS-EM-DM-008`
- **Paper(s)**: CS (partially shared with DA via `SHARED-PS-COUNT`)
- **Sources**: `SRC-001`, `SRC-005`, `SRC-006`, `SRC-018`

---

## A. Syllabus Mapping

### Official Syllabus Wording
> "Combinatorics: counting, recurrence relations, generating functions." (`SRC-001`)

### Unique Syllabus IDs
- `CS-EM-DM-007`: Counting Principles, Permutations, Combinations & Pigeonhole (`SHARED-PS-COUNT`)
- `CS-EM-DM-008`: Recurrence Relations & Generating Functions

### Prerequisites
- Basic arithmetic, algebra (polynomial factoring, partial fractions, geometric series)
- `CS-EM-DM-003`: Sets, Relations, Equivalence Relations & Functions (bijections, surjections, cardinality)

### Related CS/DA Topics
- **DA — Probability & Statistics (`DA-PS`)**: Basic counting (`SHARED-PS-COUNT`) is used to compute sample-space sizes and event probabilities. However, **recurrence relations** and **generating functions** (`CS-EM-DM-008`) are tested in **CS** Engineering Mathematics (and in **CS Algorithms** for time-complexity analysis via the Master Theorem).

---

## B. Fundamentals

### 1. Why Combinatorics Exists
In computer science, we constantly need to know **how many** objects satisfy a constraint without listing them one by one:
- How many distinct $64$-bit keys exist?
- How many comparisons does Merge Sort make on an array of size $n$?
- How many ways can $n$ tasks be distributed to $k$ servers so that no server is idle?

Combinatorics provides systematic rules for **exact counting**, **recursive counting** (recurrence relations), and **algebraic counting** (generating functions).

### 2. The Four Pillars of Counting (First Principles)
1. **Sum Rule (Disjoint Union)**: If a task can be done in $m$ ways OR in $n$ ways, and no way is in both sets (the sets $A$ and $B$ are disjoint, $A \cap B = \emptyset$), then there are $m + n$ ways:
   $$|A \cup B| = |A| + |B| \quad \text{when } A \cap B = \emptyset$$
2. **Product Rule (Sequential Choices / Cartesian Product)**: If a procedure consists of two stages where stage 1 has $m$ outcomes and, *for each* outcome of stage 1, stage 2 has $n$ outcomes, then there are $m \times n$ total outcomes:
   $$|A \times B| = |A| \cdot |B|$$
3. **Bijection Principle**: Two finite sets $A$ and $B$ have the same cardinality ($|A| = |B|$) if and only if there exists a bijection $f: A \to B$.
   *Example*: The number of subsets of an $n$-element set equals the number of $n$-bit binary strings ($2^n$), because each subset corresponds bijectively to its indicator bit-vector.
4. **Pigeonhole Principle (PHP)**:
   - **Simple PHP**: If $n + 1$ pigeons are placed into $n$ pigeonholes, at least one pigeonhole contains $\ge 2$ pigeons.
   - **Generalized PHP**: If $N$ pigeons are placed into $k$ pigeonholes, at least one pigeonhole contains at least $\lceil N / k \rceil$ pigeons.
   *Proof by contradiction*: If every hole had $\le \lceil N/k \rceil - 1 < N/k$ pigeons, the total number of pigeons would be $< k \cdot (N/k) = N$, contradicting $N$ pigeons.

---

## C. Complete Conceptual Coverage

### 1. Permutations and Combinations
- **$r$-Permutation (Order matters, no repetition)**: Number of ordered arrangements of $r$ distinct items chosen from $n$ distinct items:
  $$P(n, r) = \frac{n!}{(n - r)!} \quad (0 \le r \le n)$$
- **$r$-Combination (Order does not matter, no repetition)**: Since each $r$-element subset can be ordered in $r!$ ways, $P(n, r) = \binom{n}{r} \cdot r!$, giving:
  $$\binom{n}{r} = \frac{n!}{r!(n - r)!}$$
- **Key Binomial Identities**:
  - Symmetry: $\binom{n}{r} = \binom{n}{n-r}$
  - Pascal's Identity: $\binom{n}{r} = \binom{n-1}{r-1} + \binom{n-1}{r}$ *(Combinatorial proof: fix one element $x$; subsets of size $r$ either include $x$ or exclude $x$.)*
  - Binomial Theorem: $(x + y)^n = \sum_{r=0}^{n} \binom{n}{r} x^{n-r} y^r$
  - Alternating Sum: $\sum_{r=0}^{n} (-1)^r \binom{n}{r} = 0$ (for $n \ge 1$, set $x=1, y=-1$)
  - Vandermonde's Identity: $\binom{m+n}{r} = \sum_{k=0}^{r} \binom{m}{k}\binom{n}{r-k}$ *(Choose $r$ people from $m$ men and $n$ women by choosing $k$ men and $r-k$ women.)*
- **Permutations with Indistinguishable Objects**: Arranging $n$ objects where $n_1$ are of type 1, $n_2$ of type 2, $\dots$, $n_k$ of type $k$ ($\sum n_i = n$):
  $$\frac{n!}{n_1! n_2! \cdots n_k!}$$
  (This is also the **multinomial coefficient** $\binom{n}{n_1, n_2, \dots, n_k}$.)

### 2. Combinations with Repetition (Stars and Bars)
How many non-negative integer solutions $(x_1, x_2, \dots, x_k)$ satisfy:
$$x_1 + x_2 + \dots + x_k = n \quad (x_i \ge 0)$$
Imagine $n$ identical stars ($\star$) and $k - 1$ identical bars ($|$) separating them into $k$ bins. Any arrangement of $n$ stars and $k - 1$ bars uniquely determines $(x_1, \dots, x_k)$. Total positions $= n + k - 1$, choose $k - 1$ positions for the bars:
$$\text{Number of non-negative solutions} = \binom{n + k - 1}{k - 1} = \binom{n + k - 1}{n}$$
- **Positive integer solutions** ($x_i \ge 1$): Substitute $y_i = x_i - 1 \ge 0$, so $y_1 + \dots + y_k = n - k$:
  $$\text{Number of positive solutions} = \binom{n - 1}{k - 1} \quad (n \ge k)$$
- **Inequality constraint** ($x_1 + \dots + x_k \le n$, $x_i \ge 0$): Introduce a slack variable $x_{k+1} = n - (x_1 + \dots + x_k) \ge 0$, turning it into $x_1 + \dots + x_k + x_{k+1} = n$, which has $\binom{n + k}{k}$ solutions.

### 3. Principle of Inclusion–Exclusion (PIE)
For two sets: $|A \cup B| = |A| + |B| - |A \cap B|$.
For $m$ sets $A_1, A_2, \dots, A_m$:
$$\left|\bigcup_{i=1}^{m} A_i\right| = \sum_{i} |A_i| - \sum_{i < j} |A_i \cap A_j| + \sum_{i < j < k} |A_i \cap A_j \cap A_k| - \dots + (-1)^{m-1} \left|\bigcap_{i=1}^{m} A_i\right|$$
Complement form (elements in **none** of the $A_i$, out of universe $U$):
$$\left|\bigcap_{i=1}^{m} \overline{A_i}\right| = |U| - \left|\bigcup_{i=1}^{m} A_i\right|$$

### 4. Distribution Problems (The Twelvefold Way Summary)
Counting ways to distribute $n$ balls into $k$ boxes:
| Balls ($n$) | Boxes ($k$) | Any box empty allowed | No box empty ($n \ge k$) |
| :--- | :--- | :---: | :---: |
| **Distinct** | **Distinct** | $k^n$ | $k! \, S(n, k) = \sum_{i=0}^{k} (-1)^i \binom{k}{i} (k - i)^n$ |
| **Identical** | **Distinct** | $\binom{n + k - 1}{k - 1}$ | $\binom{n - 1}{k - 1}$ |
| **Distinct** | **Identical** | $\sum_{j=1}^{k} S(n, j)$ *(Bell number $B_n$ if $k \ge n$)* | $S(n, k)$ *(Stirling number of 2nd kind)* |
| **Identical** | **Identical** | $\sum_{j=1}^{k} p_j(n)$ *(integer partitions)* | $p_k(n)$ *(partitions of $n$ into $k$ parts)* |

Here $S(n, k)$ is the **Stirling number of the second kind**, satisfying:
$$S(n, k) = S(n - 1, k - 1) + k \cdot S(n - 1, k), \quad S(n, 1) = 1, \; S(n, n) = 1$$

### 5. Recurrence Relations & Generating Functions (Overview)
- A **recurrence relation** defines a sequence $\{a_n\}$ in terms of earlier terms $a_{n-1}, a_{n-2}, \dots$ plus **initial (boundary) conditions**.
- A **linear recurrence of order $k$ with constant coefficients** has the form:
  $$c_0 a_n + c_1 a_{n-1} + \dots + c_k a_{n-k} = f(n) \quad (c_0 \neq 0, c_k \neq 0)$$
  If $f(n) = 0$, it is **homogeneous**; otherwise **non-homogeneous**.
- An **Ordinary Generating Function (OGF)** encodes a sequence $\{a_n\}_{n=0}^{\infty}$ as a formal power series:
  $$G(x) = \sum_{n=0}^{\infty} a_n x^n$$
  Used for **unlabelled** counting (combinations, integer partitions, coin change) and solving recurrences.
- An **Exponential Generating Function (EGF)** encodes $\{a_n\}$ as:
  $$\hat{G}(x) = \sum_{n=0}^{\infty} a_n \frac{x^n}{n!}$$
  Used for **labelled** counting (permutations, words, derangements, surjections).

---

## D. Mathematical Treatment

### 1. Derivation of Derangements $D_n$ via Inclusion–Exclusion
A **derangement** of $\{1, 2, \dots, n\}$ is a permutation $\pi$ with **no fixed points**, i.e., $\pi(i) \neq i$ for all $i \in \{1, \dots, n\}$.

**Derivation**:
Let $U$ be the set of all $n!$ permutations of $\{1, \dots, n\}$.
Let $A_i = \{\pi \in U : \pi(i) = i\}$ be the set of permutations fixing element $i$.
We want $D_n = \left|\bigcap_{i=1}^{n} \overline{A_i}\right| = |U| - \left|\bigcup_{i=1}^{n} A_i\right|$.
For any subset of $k$ indices $\{i_1, \dots, i_k\} \subseteq \{1, \dots, n\}$, a permutation in $A_{i_1} \cap \dots \cap A_{i_k}$ fixes those $k$ elements and permutes the remaining $n - k$ elements freely:
$$|A_{i_1} \cap \dots \cap A_{i_k}| = (n - k)!$$
There are $\binom{n}{k}$ such $k$-tuples of indices. By PIE:
$$\begin{aligned}
D_n &= n! - \sum_{k=1}^{n} (-1)^{k-1} \binom{n}{k} (n - k)! \\
&= \sum_{k=0}^{n} (-1)^k \frac{n!}{k!(n - k)!} (n - k)! \\
&= \mathbf{n! \sum_{k=0}^{n} \frac{(-1)^k}{k!}}
\end{aligned}$$
**Asymptotic Limit**: Since $e^{-1} = \sum_{k=0}^{\infty} \frac{(-1)^k}{k!}$, for large $n$, $\frac{D_n}{n!} \to \frac{1}{e} \approx 0.36788$ (in fact, $D_n = \left\lfloor \frac{n!}{e} + \frac{1}{2} \right\rfloor$ for $n \ge 1$).
**Values to memorize**: $D_0 = 1, D_1 = 0, D_2 = 1, D_3 = 2, D_4 = 9, D_5 = 44, D_6 = 265$.

---

### 2. Characteristic Equations for Linear Recurrences (Derived from First Principles)
Consider the homogeneous linear recurrence of order $k$:
$$c_0 a_n + c_1 a_{n-1} + \dots + c_k a_{n-k} = 0 \quad (n \ge k)$$

#### Why Try $a_n = r^n$?
For a first-order recurrence $a_n = r a_{n-1}$, the solution is a geometric progression $a_n = A r^n$. Because the recurrence is **linear** and **shift-invariant**, let us test $a_n = r^n$ ($r \neq 0$) as a trial solution:
$$c_0 r^n + c_1 r^{n-1} + \dots + c_k r^{n-k} = 0$$
Factoring out $r^{n-k} \neq 0$ yields the **characteristic equation**:
$$P(r) = c_0 r^k + c_1 r^{k-1} + \dots + c_k = 0$$

- **Case 1: $k$ Distinct Roots $r_1, r_2, \dots, r_k$**:
  Each $r_i^n$ satisfies the recurrence. By linearity, any linear combination
  $$a_n = A_1 r_1^n + A_2 r_2^n + \dots + A_k r_k^n$$
  is a solution. Since the $k$ vectors $(r_i^0, r_i^1, \dots, r_i^{k-1})$ form a Vandermonde matrix with non-zero determinant (as $r_i$ are distinct), any $k$ initial conditions $a_0, \dots, a_{k-1}$ uniquely determine $A_1, \dots, A_k$.

- **Case 2: Why Repeated Roots Multiply by $n, n^2, \dots$**:
  Suppose $r_1$ is a root of multiplicity $2$ (so $P(r_1) = 0$ and $P'(r_1) = 0$).
  Consider the function $f(n, r) = r^n$. Apply the recurrence operator $L$:
  $$L[r^n] = r^{n-k} P(r)$$
  Differentiate both sides with respect to $r$ (since $L$ is a linear combination with constant coefficients in $r$):
  $$L\left[\frac{\partial}{\partial r} (r^n)\right] = \frac{\partial}{\partial r} \left[r^{n-k} P(r)\right] = (n - k) r^{n-k-1} P(r) + r^{n-k} P'(r)$$
  Wait: $\frac{\partial}{\partial r}(r^n) = n r^{n-1} = \frac{1}{r} (n r^n)$. Since $P(r_1) = 0$ AND $P'(r_1) = 0$, evaluating at $r = r_1$ makes the right-hand side **$0$**!
  Therefore, $L[n r_1^{n-1}] = 0$, and multiplying by the constant $r_1$ gives $L[n r_1^n] = 0$!
  Repeating this $m - 1$ times for a root of multiplicity $m$ proves that $r_1^n, n r_1^n, n^2 r_1^n, \dots, n^{m-1} r_1^n$ are all linearly independent solutions, giving the general term:
  $$(A_0 + A_1 n + \dots + A_{m-1} n^{m-1}) r_1^n$$

#### Non-Homogeneous Recurrences: $L[a_n] = f(n)$
By linearity, if $a_n^{(h)}$ is the general solution to $L[a_n] = 0$ and $a_n^{(p)}$ is *any* particular solution to $L[a_n] = f(n)$, then the general solution is:
$$a_n = a_n^{(h)} + a_n^{(p)}$$
**Method of Undetermined Coefficients** for $f(n)$:
- If $f(n) = d \cdot s^n$ (exponential): try $a_n^{(p)} = C \cdot n^m s^n$, where $m$ is the multiplicity of $s$ as a root of the characteristic equation ($m = 0$ if $s$ is not a root!).
- If $f(n)$ is a polynomial of degree $d$: try $a_n^{(p)} = n^m (C_0 + C_1 n + \dots + C_d n^d)$, where $m$ is the multiplicity of $1$ as a characteristic root.

---

### 3. Generating Functions from First Principles

#### Essential Power Series Identities
1. **Geometric Series**:
   $$\frac{1}{1 - x} = \sum_{n=0}^{\infty} x^n, \qquad \frac{1}{1 - ax} = \sum_{n=0}^{\infty} a^n x^n$$
2. **Negative Binomial / Stars-and-Bars Series** (derived by differentiating $\frac{1}{1-x}$ $(k-1)$ times):
   Differentiating $\frac{1}{1-x} = \sum_{n=0}^{\infty} x^n$ once gives $\frac{1}{(1-x)^2} = \sum_{n=0}^{\infty} (n+1) x^n$.
   Differentiating $k - 1$ times and dividing by $(k - 1)!$ gives:
   $$\frac{1}{(1 - x)^k} = \sum_{n=0}^{\infty} \binom{n + k - 1}{k - 1} x^n = \sum_{n=0}^{\infty} \binom{n + k - 1}{n} x^n$$
   Notice that $[x^n] \frac{1}{(1-x)^k}$ (the coefficient of $x^n$) is **literally** the number of non-negative integer solutions to $x_1 + \dots + x_k = n$! That is why generating functions automate stars-and-bars with upper/lower bounds.

#### Solving a Recurrence via OGF (Step-by-Step)
Let us derive the closed form for the Fibonacci sequence $F_0 = 0, F_1 = 1$, $F_n = F_{n-1} + F_{n-2}$ ($n \ge 2$).
1. Define $G(x) = \sum_{n=0}^{\infty} F_n x^n$.
2. Multiply the recurrence by $x^n$ and sum from $n = 2$ to $\infty$:
   $$\sum_{n=2}^{\infty} F_n x^n = \sum_{n=2}^{\infty} F_{n-1} x^n + \sum_{n=2}^{\infty} F_{n-2} x^n$$
3. Express each sum in terms of $G(x)$:
   - LHS $= G(x) - F_0 - F_1 x = G(x) - x$.
   - First RHS term $= x \sum_{n=2}^{\infty} F_{n-1} x^{n-1} = x (G(x) - F_0) = x G(x)$.
   - Second RHS term $= x^2 \sum_{n=2}^{\infty} F_{n-2} x^{n-2} = x^2 G(x)$.
4. Solve for $G(x)$:
   $$G(x) - x = x G(x) + x^2 G(x) \implies G(x)(1 - x - x^2) = x \implies G(x) = \frac{x}{1 - x - x^2}$$
5. Factor $1 - x - x^2 = (1 - \phi x)(1 - \hat{\phi} x)$ where $\phi = \frac{1+\sqrt{5}}{2}$, $\hat{\phi} = \frac{1-\sqrt{5}}{2}$. Partial fractions yield Binet's formula:
   $$F_n = \frac{1}{\sqrt{5}} \left(\phi^n - \hat{\phi}^n\right)$$

#### Catalan Numbers $C_n$ via Generating Functions
Catalan numbers count: valid parenthesizations of $n$ pairs of parentheses, full binary trees with $n+1$ leaves, binary trees with $n$ nodes, and paths from $(0,0)$ to $(n,n)$ not crossing $y = x$.
A binary tree with $n \ge 1$ nodes has a root, a left subtree of $k$ nodes, and a right subtree of $n - 1 - k$ nodes:
$$C_n = \sum_{k=0}^{n-1} C_k C_{n-1-k} \quad (C_0 = 1)$$
Let $C(x) = \sum_{n=0}^{\infty} C_n x^n$. The convolution sum is the coefficient of $x^{n-1}$ in $C(x)^2$, so:
$$C(x) = 1 + x C(x)^2 \implies x C(x)^2 - C(x) + 1 = 0$$
By the quadratic formula (choosing the $-$ sign so $C(0) = \lim_{x \to 0} C(x) = 1$):
$$C(x) = \frac{1 - \sqrt{1 - 4x}}{2x}$$
Expanding $(1 - 4x)^{1/2}$ via Newton's generalized binomial theorem gives:
$$C_n = \frac{1}{n + 1} \binom{2n}{n} \quad (1, 1, 2, 5, 14, 42, \dots)$$

---

## E. Worked Examples

### Example 1 (Beginner): Inclusion–Exclusion & Surjections
**Problem**: How many onto (surjective) functions exist from a set $A$ of size $5$ to a set $B$ of size $3$?
**Solution**:
Total functions from $A$ to $B$: $3^5 = 243$.
Let $P_i$ be the set of functions missing element $b_i \in B$ ($i = 1, 2, 3$).
- $|P_i| = 2^5 = 32$ (each of $5$ elements maps to the remaining $2$ elements).
- $|P_i \cap P_j| = 1^5 = 1$ (maps to the single remaining element).
- $|P_1 \cap P_2 \cap P_3| = 0$.
By PIE, the number of surjective functions is:
$$3^5 - \binom{3}{1} 2^5 + \binom{3}{2} 1^5 - 0 = 243 - 3(32) + 3(1) = 243 - 96 + 3 = 150$$
*(Note: $150 = 3! \cdot S(5, 3) \implies S(5, 3) = 25$.)*

### Example 2 (Intermediate): Generating Functions for Constrained Integer Solutions
**Problem**: Find the number of integer solutions to $x_1 + x_2 + x_3 = 10$ with $x_1 \ge 2, x_2 \ge 2, x_3 \ge 2$.
**Solution (Generating Function Approach)**:
Each $x_i$ contributes $(x^2 + x^3 + x^4 + \dots) = \frac{x^2}{1 - x}$.
We want $[x^{10}]$ in:
$$\left(\frac{x^2}{1 - x}\right)^3 = \frac{x^6}{(1 - x)^3}$$
This equals $[x^4]$ in $(1 - x)^{-3} = \sum_{n=0}^{\infty} \binom{n + 3 - 1}{3 - 1} x^n$:
$$\binom{4 + 3 - 1}{2} = \binom{6}{2} = 15$$
*(Equivalent Stars-and-Bars check: set $y_i = x_i - 2 \ge 0$, so $y_1 + y_2 + y_3 = 4 \implies \binom{4+3-1}{3-1} = \binom{6}{2} = 15$.)*

### Example 3 (GATE-Level): Non-Homogeneous Recurrence with Resonance
**Problem**: Solve $a_n = 5a_{n-1} - 6a_{n-2} + 2^n$ for $n \ge 2$, with $a_0 = 1, a_1 = 4$.
**Solution**:
1. **Homogeneous part**: $r^2 - 5r + 6 = 0 \implies (r - 2)(r - 3) = 0 \implies r = 2, 3$.
   So $a_n^{(h)} = A \cdot 2^n + B \cdot 3^n$.
2. **Particular solution**: The forcing term is $2^n$. Notice $s = 2$ **is a root** of the characteristic equation with multiplicity $m = 1$!
   *(Trap: trying $C \cdot 2^n$ fails because $2^n$ is absorbed into the homogeneous part!)*
   Instead, try $a_n^{(p)} = C \cdot n \cdot 2^n$. Substitute into $a_n - 5a_{n-1} + 6a_{n-2} = 2^n$:
   $$C n 2^n - 5 C (n-1) 2^{n-1} + 6 C (n-2) 2^{n-2} = 2^n$$
   Divide by $2^{n-2}$:
   $$4 C n - 10 C (n - 1) + 6 C (n - 2) = 4$$
   $$(4 - 10 + 6) C n + (10 - 12) C = 4 \implies -2C = 4 \implies C = -2$$
3. **General solution**: $a_n = A \cdot 2^n + B \cdot 3^n - 2n \cdot 2^n$.
4. **Apply initial conditions**:
   - $n = 0$: $A + B = 1$.
   - $n = 1$: $2A + 3B - 4 = 4 \implies 2A + 3B = 8$.
   Solving gives $A = -5, B = 6$.
   Thus $a_n = 6 \cdot 3^n - (5 + 2n) 2^n$.
   *Check*: $a_2 = 6(9) - 9(4) = 54 - 36 = 18$. From recurrence: $5(4) - 6(1) + 2^2 = 20 - 6 + 4 = 18$. Exact match!

### Example 4 (Tricky): Repeated Root Recurrence
**Problem**: Solve $b_n = 4b_{n-1} - 4b_{n-2}$ with $b_0 = 1, b_1 = 6$, and find $b_5$.
**Solution**:
Characteristic equation: $r^2 - 4r + 4 = (r - 2)^2 = 0$, so $r = 2$ with multiplicity $2$.
General solution: $b_n = (A + Bn) 2^n$.
- $b_0 = 1 \implies A = 1$.
- $b_1 = 6 \implies (1 + B) 2^1 = 6 \implies B = 2$.
Thus $b_n = (1 + 2n) 2^n$.
For $n = 5$: $b_5 = (1 + 10) 2^5 = 11 \times 32 = 352$.

---

## F. GATE Problem-Solving

### Common Question Patterns in GATE CS
1. **Constrained Counting / Stars & Bars**: Distributing identical items with lower bounds ($x_i \ge c_i$) and/or upper bounds ($x_i \le u_i$, handled via PIE or generating functions).
2. **Closed-Form of Linear Recurrences**: Identifying the form $A r_1^n + B r_2^n$ or $(A + Bn)r^n$ from characteristic roots, or finding a specific term $a_k$.
3. **Generating Function Coefficient Extraction**: Finding $[x^n]$ in expressions like $\frac{x^3}{(1-x)^4}$ or $\frac{1}{(1-2x)(1-x)}$.
4. **Pigeonhole Principle**: Minimum number of items needed to guarantee $k$ items of the same category, or sum/difference pairs in a subset of integers.
5. **Derangements & Surjections**: Direct application of $D_n$ or $k! S(n, k)$ in small-number problems ($n \le 6$).

### Common Traps & Shortcuts
- **Trap 1 (Order of Indices in Recurrences)**: Always check whether the sequence starts at $a_0$ or $a_1$!
- **Trap 2 (Resonance in Non-Homogeneous Recurrences)**: When $f(n) = s^n$ and $s$ is a characteristic root of multiplicity $m$, the particular trial MUST be $C n^m s^n$, not $C s^n$.
- **Shortcut (MCQ Characteristic Check)**: If an MCQ asks for the closed form of a recurrence, plug in $n = 0, 1, 2$ directly into the options and compare with the recurrence values—this takes 20 seconds and is 100% error-proof!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — NAT]
How many non-negative integer solutions $(x_1, x_2, x_3)$ satisfy $x_1 + x_2 + x_3 = 12$ such that $x_1 \le 5$?

<details>
<summary><b>Solution</b></summary>

- **Answer**: `63`
- **Derivation**:
  Total non-negative solutions without upper bound: $\binom{12 + 3 - 1}{3 - 1} = \binom{14}{2} = \frac{14 \times 13}{2} = 91$.
  Solutions violating $x_1 \le 5$ have $x_1 \ge 6$. Substitute $y_1 = x_1 - 6 \ge 0$:
  $$y_1 + x_2 + x_3 = 6 \implies \binom{6 + 3 - 1}{2} = \binom{8}{2} = \frac{8 \times 7}{2} = 28$$
  Valid solutions $= 91 - 28 = 63$.
</details>

### Q2. [ORIGINAL PRACTICE — MCQ]
What is the coefficient of $x^8$ in the formal power series expansion of $G(x) = \frac{x^2}{(1 - 2x)^3}$?
- (A) $2^6 \binom{8}{2}$
- (B) $2^6 \binom{9}{2}$
- (C) $2^8 \binom{8}{2}$
- (D) $2^6 \binom{7}{2}$

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

- **Correct Answer**: **(A)**
- **Derivation**: $[x^8] \frac{x^2}{(1 - 2x)^3} = [x^6] (1 - 2x)^{-3}$.
  Using $(1 - y)^{-3} = \sum_{n=0}^{\infty} \binom{n + 2}{2} y^n$ with $y = 2x$:
  $$[x^6] (1 - 2x)^{-3} = \binom{6 + 2}{2} 2^6 = \binom{8}{2} 2^6$$
- **Why distractors are wrong**:
  - (B) Uses $n = 7$ instead of $n = 6$ (off-by-one).
  - (C) Uses $2^8$ instead of $2^6$ (forgetting $x^2$ shifts the power by $2$).
  - (D) Uses $\binom{n+1}{2}$ instead of $\binom{n+2}{2}$.
</details>

### Q3. [ORIGINAL PRACTICE — MSQ]
Which of the following statements is/are **TRUE**?
- (A) The number of derangements $D_4$ of $4$ elements is $9$.
- (B) The number of binary trees with $4$ unlabelled nodes is $14$.
- (C) In any set of $10$ integers, there must exist at least two integers whose difference is divisible by $9$.
- (D) The generating function for the sequence $a_n = 3^n$ ($n \ge 0$) is $\frac{1}{1 - 3x}$.

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

- **Correct Answers**: **(A), (B), (C), (D)**
- **Analysis**:
  - **(A) TRUE**: $D_4 = 4!(1 - 1 + \frac{1}{2} - \frac{1}{6} + \frac{1}{24}) = 12 - 4 + 1 = 9$.
  - **(B) TRUE**: Number of binary trees with $n = 4$ nodes is the Catalan number $C_4 = \frac{1}{5}\binom{8}{4} = \frac{70}{5} = 14$.
  - **(C) TRUE**: There are $9$ possible remainders modulo $9$ ($0, 1, \dots, 8$). With $10$ integers, by PHP at least two share the same remainder modulo $9$, so their difference is divisible by $9$.
  - **(D) TRUE**: $\sum_{n=0}^{\infty} 3^n x^n = \frac{1}{1 - 3x}$.
</details>

### Q4. [ORIGINAL PRACTICE — NAT]
A sequence satisfies $a_n = 6a_{n-1} - 9a_{n-2}$ for $n \ge 2$, with $a_0 = 2$ and $a_1 = 9$. Find $a_4$.

<details>
<summary><b>Solution</b></summary>

- **Answer**: `486`
- **Derivation**:
  Characteristic equation: $r^2 - 6r + 9 = (r - 3)^2 = 0$, so $a_n = (A + Bn) 3^n$.
  - $a_0 = 2 \implies A = 2$.
  - $a_1 = 9 \implies (2 + B) 3 = 9 \implies B = 1$.
  Thus $a_n = (2 + n) 3^n$.
  For $n = 4$: $a_4 = (2 + 4) \cdot 3^4 = 6 \times 81 = 486$.
  *(Direct recurrence check: $a_2 = 6(9) - 9(2) = 36$, $a_3 = 6(36) - 9(9) = 135$, $a_4 = 6(135) - 9(36) = 810 - 324 = 486$.)*
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q61` | CS 2024 | NAT (2M) | Counting Strings Not Matched by Regular Expressions | `44 to 44` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q20` | CS 2025 | MCQ (1M) | Linear Recurrence Solution T(n)=2T(n-1)+n2^n | `A` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q30` | CS 2025 | NAT (1M) | Counting Ternary Strings with Consecutive Identical Symbols | `195 to 195` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q12` | CS 2026 | MCQ (1M) | Counting Binary 4x4 Matrices with Even Row/Column Parity | `A` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q17` | CS 2026 | MCQ (1M) | Coupled Divide-and-Conquer Recurrences | `A` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q57` | CS 2026 | NAT (2M) | Number of Matchings in Path Graph P8 | `34 to 34` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Permutations / Combinations**: $P(n, r) = \frac{n!}{(n-r)!}$; $\binom{n}{r} = \frac{n!}{r!(n-r)!}$; $\binom{n}{r} = \binom{n-1}{r-1} + \binom{n-1}{r}$.
- **Stars & Bars**: Non-negative solutions to $\sum_{i=1}^k x_i = n$: $\binom{n+k-1}{k-1}$. Positive solutions: $\binom{n-1}{k-1}$.
- **Derangements**: $D_n = n! \sum_{k=0}^n \frac{(-1)^k}{k!}$ ($D_1=0, D_2=1, D_3=2, D_4=9, D_5=44$).
- **Surjections ($n \to k$)**: $k! \, S(n, k) = \sum_{i=0}^k (-1)^i \binom{k}{i} (k-i)^n$.
- **Catalan Numbers**: $C_n = \frac{1}{n+1}\binom{2n}{n}$, OGF $C(x) = \frac{1-\sqrt{1-4x}}{2x}$.
- **Linear Homogeneous Recurrence**: Characteristic root $r$ of multiplicity $m$ contributes $(A_0 + A_1 n + \dots + A_{m-1} n^{m-1}) r^n$.
- **Key OGFs**:
  - $\frac{1}{1 - ax} = \sum_{n=0}^{\infty} a^n x^n$
  - $\frac{1}{(1 - x)^k} = \sum_{n=0}^{\infty} \binom{n + k - 1}{k - 1} x^n$

### Quick Recall Questions
1. *What is the minimum number of students needed to guarantee at least $4$ were born in the same month?* $12 \times 3 + 1 = 37$.
2. *If $G(x) = \frac{1}{(1-x)^2}$, what is $a_n$?* $n + 1$.
3. *How many ways can $6$ identical balls be placed into $4$ distinct boxes if no box can be empty?* $\binom{6-1}{4-1} = \binom{5}{3} = 10$.

---

## J. Mastery Test
**Instructions**: 5 questions | 15 minutes | +2 marks each (MCQ wrong: $-2/3$; NAT/MSQ: $0$ negative).

1. **[NAT, 2 marks]** How many $5$-letter strings over $\{A, B, C\}$ contain at least one $A$, at least one $B$, and at least one $C$?
2. **[MCQ, 2 marks]** What is the general solution to $a_n = 2a_{n-1} + 3a_{n-2}$?
   - (A) $A \cdot 3^n + B \cdot (-1)^n$ &nbsp; (B) $A \cdot (-3)^n + B \cdot 1^n$ &nbsp; (C) $(A + Bn) 3^n$ &nbsp; (D) $A \cdot 2^n + B \cdot 3^n$
3. **[NAT, 2 marks]** Find the coefficient of $x^5$ in $(1 + x + x^2 + \dots)^4$.
4. **[NAT, 2 marks]** In how many ways can $5$ letters be placed into $5$ addressed envelopes such that **none** of the letters goes into its correct envelope?
5. **[MCQ, 2 marks]** Which generating function corresponds to the sequence $a_n = n \cdot 2^n$ for $n \ge 0$?
   - (A) $\frac{2x}{(1 - 2x)^2}$ &nbsp; (B) $\frac{1}{(1 - 2x)^2}$ &nbsp; (C) $\frac{x}{(1 - 2x)^2}$ &nbsp; (D) $\frac{2x}{1 - 2x}$

<details>
<summary><b>Mastery Test Answer Key & Solutions</b></summary>

1. **`150`**: Equivalent to surjections from $5$ positions to $3$ letters: $3^5 - 3(2^5) + 3(1^5) = 243 - 96 + 3 = 150$.
2. **(A)**: Characteristic equation $r^2 - 2r - 3 = (r - 3)(r + 1) = 0 \implies r = 3, -1$.
3. **`56`**: $(1 + x + x^2 + \dots)^4 = \frac{1}{(1 - x)^4}$, so $[x^5] = \binom{5 + 4 - 1}{4 - 1} = \binom{8}{3} = 56$.
4. **`44`**: $D_5 = 44$.
5. **(A)**: Start from $\frac{1}{1 - 2x} = \sum_{n=0}^{\infty} 2^n x^n$. Differentiate with respect to $x$: $\frac{2}{(1 - 2x)^2} = \sum_{n=1}^{\infty} n 2^n x^{n-1}$. Multiply by $x$: $\frac{2x}{(1 - 2x)^2} = \sum_{n=0}^{\infty} n 2^n x^n$.
</details>

**Mastery Criteria**: Score $\ge 8/10$ ($80\%$) without notes before advancing.
