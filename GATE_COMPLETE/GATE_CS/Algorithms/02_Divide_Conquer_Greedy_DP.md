# Algorithm Design Techniques: Divide-and-Conquer, Greedy, and Dynamic Programming

## Metadata
- **Syllabus IDs**: `CS-ALG-004`, `CS-ALG-005`, `CS-ALG-006`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-006` (CLRS 4th Ed), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
- **CS-ALG-004, CS-ALG-005, CS-ALG-006**: *"Algorithm design techniques: greedy, dynamic programming and divide‐and‐conquer."*

### Unique Syllabus IDs & Topic Titles
- `CS-ALG-004`: Divide-and-Conquer (Strassen, Karatsuba, Closest Pair, Max Subarray, Median-of-Medians)
- `CS-ALG-005`: Greedy Algorithms (Huffman Coding, Fractional Knapsack, Activity Selection, Job Sequencing)
- `CS-ALG-006`: Dynamic Programming (LCS, 0/1 Knapsack, Matrix Chain Multiplication, Optimal BST)

### Prerequisites
- Asymptotic Analysis & Recurrences (`CS-ALG-001` — `01_Asymptotic_Analysis_and_Sorting.md`)
- Recursion, Arrays, Priority Queues / Heaps (`CS-PDS-002`, `CS-PDS-008`)

### Related CS / DA Topics
- **GATE CS** tests all three paradigms deeply, including formal correctness proofs (exchange arguments, DP recurrence derivation, pseudo-polynomial time, Catalan parenthesizations, and OBST expected cost).
- **GATE DA** does not separately list Greedy/DP design paradigms in its core Algorithms syllabus (focusing on Search, Sort, Graph traversal, Shortest Path), though DP/Greedy ideas appear in AI/ML optimization.

---

## B. Fundamentals

### 1. Three Ways to Break Down a Problem
Every complex algorithmic problem is solved by breaking it into smaller subproblems. The three paradigms differ in **how subproblems relate** and **how choices are made**:

1. **Divide-and-Conquer (D&C)**:
   - **Subproblems**: **Independent** (disjoint).
   - **Strategy**: Divide into smaller instances $\to$ Conquer recursively $\to$ Combine solutions.
   - *Example*: Merge Sort splits $[1 \dots n]$ into $[1 \dots n/2]$ and $[n/2+1 \dots n]$. Neither half shares elements with the other.

2. **Dynamic Programming (DP)**:
   - **Subproblems**: **Overlapping** (the same subproblem is needed repeatedly!).
   - **Requirements**:
     1. **Optimal Substructure**: An optimal solution contains optimal solutions to its subproblems.
     2. **Overlapping Subproblems**: Naive recursion recomputes the same state exponentially many times; DP computes each state **once** and stores it in a table (**Memoization** top-down or **Tabulation** bottom-up).
   - *Example*: Fibonacci $F(n) = F(n-1) + F(n-2)$ recomputes $F(n-2)$ in both branches.

3. **Greedy Algorithms**:
   - **Subproblems**: **Only ONE** subproblem remains after making a locally optimal choice!
   - **Requirements**:
     1. **Optimal Substructure**.
     2. **Greedy Choice Property**: A globally optimal solution can be reached by making a **locally optimal (greedy) choice** *without* solving subproblems first or reconsidering earlier choices.
   - *Key Contrast*: DP explores *all* choices and picks the best after solving subproblems; Greedy commits to *one* choice immediately and never looks back.

```
Paradigm Decision Flow:
  Are subproblems independent?
     |-- YES --> Divide & Conquer (Merge Sort, Strassen, Closest Pair)
     |-- NO  --> Do we have Optimal Substructure?
                    |-- Can a local choice be proven globally safe? --> Greedy
                    |-- Must we evaluate all choices & cache states? --> Dynamic Programming
```

---

## C. Complete Conceptual Coverage

### 1. Divide-and-Conquer (`CS-ALG-004`)

#### A. Karatsuba Integer Multiplication
Standard grade-school multiplication of two $n$-digit numbers takes $\Theta(n^2)$ operations. Splitting $X = a \cdot 10^{n/2} + b$ and $Y = c \cdot 10^{n/2} + d$:
$$XY = ac \cdot 10^n + (ad + bc) \cdot 10^{n/2} + bd$$
Naively this uses $4$ half-size multiplications: $T(n) = 4T(n/2) + \Theta(n) = \Theta(n^2)$.
**Karatsuba's Trick**: Compute $(a+b)(c+d)$ once, and obtain $ad + bc = (a+b)(c+d) - ac - bd$. Now only **3** recursive multiplications are needed:
$$T(n) = 3T(n/2) + \Theta(n) \implies T(n) = \Theta(n^{\log_2 3}) \approx \Theta(n^{1.585})$$

#### B. Strassen's Matrix Multiplication
Multiplying two $n \times n$ matrices naively takes $8$ recursive $(n/2) \times (n/2)$ multiplications: $T(n) = 8T(n/2) + \Theta(n^2) = \Theta(n^3)$.
Strassen computes **7** clever products $P_1, \dots, P_7$ using matrix additions/subtractions:
$$T(n) = 7T(n/2) + \Theta(n^2) \implies T(n) = \Theta(n^{\log_2 7}) \approx \Theta(n^{2.807})$$

#### C. Closest Pair of Points in 2D
Given $n$ points in the plane:
1. Sort by $x$-coordinate ($O(n \log n)$).
2. Divide by vertical line $L$ into left half $P_L$ and right half $P_R$.
3. Recursively find $\delta_L = \text{closest}(P_L)$, $\delta_R = \text{closest}(P_R)$, $\delta = \min(\delta_L, \delta_R)$.
4. **Combine**: Only points within horizontal distance $\delta$ of $L$ (the "strip") can beat $\delta$. Sort strip points by $y$-coordinate; for each point, **at most 7 subsequent points** in the strip need to be checked (by a geometric packing argument in a $\delta \times 2\delta$ box).
- **Time**: $T(n) = 2T(n/2) + \Theta(n) = \Theta(n \log n)$ (if $y$-sorted arrays are maintained during merge, avoiding re-sorting at each level).

#### D. Deterministic Linear-Time Selection (Median-of-Medians)
Find the $k$-th smallest element in an unsorted array in **worst-case $\Theta(n)$** time (unlike Quickselect, which is $\Theta(n)$ expected but $\Theta(n^2)$ worst-case):
1. Divide $n$ elements into $\lceil n/5 \rceil$ groups of $5$. Find the median of each group in $O(1)$.
2. Recursively find $x = \text{Median-of-Medians}$ of these $\lceil n/5 \rceil$ medians.
3. Partition the array around $x$.

---

### 2. Greedy Algorithms (`CS-ALG-005`)

#### A. Activity Selection Problem
Given $n$ activities with start times $s_i$ and finish times $f_i$, select the maximum-size subset of mutually non-overlapping activities ($s_j \ge f_i$).
- **Greedy Choice**: Sort activities by **earliest finish time** $f_1 \le f_2 \le \dots \le f_n$. Always pick the next compatible activity with the smallest $f_i$.
- **Why other greedy heuristics FAIL**:
  - *Earliest start time*: A very long activity starting at $t=0$ blocks all short activities.
  - *Shortest duration*: An activity overlapping the boundary of two other activities can block both (e.g., $[0, 4], [3, 6], [5, 9]$: picking $[3, 6]$ gives 1 instead of 2).
- **Time**: $\Theta(n \log n)$ to sort + $\Theta(n)$ to scan (or $\Theta(n)$ if pre-sorted).

#### B. Fractional Knapsack
Given $n$ items with weights $w_i$, values $v_i$, and capacity $W$; items can be broken into fractions.
- **Greedy Choice**: Sort by **value-to-weight ratio** $v_i / w_i$ descending; take as much of the highest-ratio item as fits.
- **Time**: $\Theta(n \log n)$.
- **Why Greedy FAILS for 0/1 Knapsack**: Counterexample: $W = 50$, items $(v=60, w=10, \text{ratio}=6)$, $(v=100, w=20, \text{ratio}=5)$, $(v=120, w=30, \text{ratio}=4)$.
  - Fractional Knapsack takes item 1 + item 2 + $\frac{20}{30}$ of item 3 = $60 + 100 + 80 = 240$.
  - 0/1 Greedy takes item 1 + item 2 (weight 30, value 160); item 3 doesn't fit $\implies 160$.
  - **0/1 Optimal** takes item 2 + item 3 (weight $20+30=50$, value $100+120 = 220 > 160$)!

#### C. Huffman Coding
Given an alphabet of $n$ characters with frequencies $f_1, \dots, f_n$, construct a **prefix-free** binary code (no codeword is a prefix of another, ensuring unambiguous decoding) that minimizes total weighted path length $\sum_{i=1}^n f_i \cdot \text{depth}(i)$.
- **Algorithm**:
  1. Insert all $n$ characters as leaf nodes into a **Min-Heap** keyed by frequency.
  2. Repeat $n-1$ times: extract two minimum-frequency nodes $x, y$; create a new internal node $z$ with $z.\text{freq} = x.\text{freq} + y.\text{freq}$ and children $x, y$; insert $z$ into the Min-Heap.
- **Time**: $\Theta(n \log n)$ using a binary Min-Heap (or $\Theta(n)$ if input frequencies are already sorted, using two queues).
- **Key Property**: Every internal node in an optimal prefix tree is **full** (has exactly 2 children), because a node with 1 child can be bypassed to strictly reduce cost.

---

### 3. Dynamic Programming (`CS-ALG-006`)

#### A. Longest Common Subsequence (LCS)
Given sequences $X = \langle x_1, \dots, x_m \rangle$ and $Y = \langle y_1, \dots, y_n \rangle$, find the longest subsequence (need not be contiguous!) common to both.
Let $L[i, j]$ be the length of the LCS of prefixes $X[1 \dots i]$ and $Y[1 \dots j]$:
$$L[i, j] = \begin{cases} 0 & \text{if } i = 0 \text{ or } j = 0 \\ 1 + L[i-1, j-1] & \text{if } x_i = y_j \\ \max(L[i-1, j],\, L[i, j-1]) & \text{if } x_i \neq y_j \end{cases}$$
- **Time**: $\Theta(mn)$.
- **Space**: $\Theta(mn)$ for reconstruction; $\Theta(\min(m, n))$ if only the *length* is needed (rolling 1D array).

#### B. 0/1 Knapsack
Given $n$ items $(w_i, v_i)$ and integer capacity $W$, maximize $\sum v_i$ subject to $\sum w_i \le W$ (each item taken 0 or 1 times).
Let $K[i, w]$ be the max value using a subset of the first $i$ items with capacity $w$:
$$K[i, w] = \begin{cases} 0 & \text{if } i = 0 \text{ or } w = 0 \\ K[i-1, w] & \text{if } w_i > w \\ \max\big(K[i-1, w],\; v_i + K[i-1, w - w_i]\big) & \text{if } w_i \le w \end{cases}$$
- **Time**: $\Theta(nW)$ — **Pseudo-polynomial**, NOT polynomial! Why? Because the input size of $W$ in binary is $b = \lceil \log_2 W \rceil$ bits, so $W = \Theta(2^b)$ is exponential in the bit-length of $W$. (0/1 Knapsack is NP-complete!)
- **1D Space Optimization**: `for w = W down to w_i: dp[w] = max(dp[w], v_i + dp[w - w_i])`. Iterating $w$ **backwards** prevents using the same item more than once (iterating forwards solves *Unbounded* Knapsack!).

#### C. Matrix Chain Multiplication (MCM)
Given matrices $A_1, A_2, \dots, A_n$ where $A_i$ has dimensions $p_{i-1} \times p_i$, find the parenthesization minimizing total scalar multiplications. (Multiplying a $p \times q$ matrix by a $q \times r$ matrix costs $p \cdot q \cdot r$ scalar multiplications.)
Let $m[i, j]$ be the minimum cost to compute $A_i \cdots A_j$ ($1 \le i \le j \le n$):
$$m[i, j] = \begin{cases} 0 & \text{if } i = j \\ \min_{i \le k < j} \big\{ m[i, k] + m[k+1, j] + p_{i-1} p_k p_j \big\} & \text{if } i < j \end{cases}$$
- **Fill Order**: Increasing chain length $L = j - i + 1$ from $2$ to $n$ (diagonal-by-diagonal).
- **Time**: $\Theta(n^3)$ ($\Theta(n^2)$ states, each taking $O(n)$). **Space**: $\Theta(n^2)$.

#### D. Optimal Binary Search Tree (OBST)
Given $n$ sorted keys $K_1 < K_2 < \dots < K_n$ with successful search probabilities $p_1, \dots, p_n$ and $n+1$ dummy keys $d_0, \dots, d_n$ (representing gaps) with unsuccessful search probabilities $q_0, \dots, q_n$ ($\sum p_i + \sum q_i = 1$), build a BST minimizing expected search cost:
$$E[\text{cost}] = \sum_{i=1}^n p_i (\text{depth}(K_i) + 1) + \sum_{i=0}^n q_i (\text{depth}(d_i) + 1)$$
Let $e[i, j]$ be the minimum expected cost of an OBST containing keys $K_i \dots K_j$ and dummies $d_{i-1} \dots d_j$, and $w(i, j) = \sum_{l=i}^j p_l + \sum_{l=i-1}^j q_l$:
$$e[i, j] = \begin{cases} q_{i-1} & \text{if } j = i - 1 \text{ (empty key range, only dummy } d_{i-1}\text{)} \\ \min_{i \le r \le j} \big\{ e[i, r-1] + e[r+1, j] + w(i, j) \big\} & \text{if } i \le j \end{cases}$$
*Why $+ w(i, j)$?* When $K_r$ becomes the root of the subtree $[i, j]$, every node (real and dummy) in the left subtree $[i, r-1]$ and right subtree $[r+1, j]$ has its depth increased by $1$, adding $1 \times w(i, j)$ to the total expected cost!
- **Time**: $\Theta(n^3)$ ($\Theta(n^2)$ with Knuth's monotonicity optimization $root[i, j-1] \le root[i, j] \le root[i+1, j]$). **Space**: $\Theta(n^2)$.

---

## D. Mathematical Treatment

### 1. Why Median-of-Medians Runs in $\Theta(n)$ (Groups of 5 vs Groups of 3)
With groups of $5$, there are $\lceil n/5 \rceil$ medians. At least half of them ($\approx n/10$ medians) are $\le x$ (the median-of-medians). Each such median has $2$ elements in its group smaller than it, giving at least $3 \cdot (n/10) = \frac{3n}{10}$ elements $\le x$ (ignoring small constants).
Thus, at most $\frac{7n}{10}$ elements can be $> x$ (and symmetrically at most $\frac{7n}{10}$ can be $< x$).
The recurrence is:
$$T(n) \le T(\lceil n/5 \rceil) + T(7n/10 + 6) + \Theta(n)$$
Since $\frac{1}{5} + \frac{7}{10} = \frac{9}{10} < 1$, by Akra-Bazzi (or recursion tree with geometric ratio $9/10$), $T(n) = \Theta(n)$!
- *Why groups of 3 fail*: $\frac{1}{3} + \frac{2}{3} = 1 \implies T(n) = T(n/3) + T(2n/3) + \Theta(n) = \Theta(n \log n)$!

### 2. Exchange Argument Proof for Activity Selection
Let $a_1$ be the activity with the earliest finish time ($f_1 = \min_i f_i$). Let $S^*$ be any optimal solution, and let $b_1 \in S^*$ be the first activity in $S^*$ (earliest finish time in $S^*$).
Since $f_{a_1} \le f_{b_1}$, replacing $b_1$ with $a_1$ in $S^*$ yields $S' = (S^* \setminus \{b_1\}) \cup \{a_1\}$:
1. $a_1$ finishes no later than $b_1$, so $a_1$ does not overlap with any remaining activity in $S^* \setminus \{b_1\}$.
2. $|S'| = |S^*|$, so $S'$ is also optimal and contains the greedy choice $a_1$!
By induction on the remaining compatible activities, the greedy algorithm is optimal.

### 3. Number of Parenthesizations in MCM (Catalan Number)
Let $P(n)$ be the number of ways to fully parenthesize a product of $n$ matrices. Splitting after the $k$-th matrix ($1 \le k \le n-1$) gives:
$$P(n) = \sum_{k=1}^{n-1} P(k) P(n - k), \quad P(1) = 1$$
This is the Catalan recurrence, whose closed form is:
$$P(n) = C_{n-1} = \frac{1}{n} \binom{2n-2}{n-1} = \Omega\left(\frac{4^n}{n^{3/2}}\right)$$
Because $P(n)$ is exponential, brute-force is infeasible, whereas DP solves it in $\Theta(n^3)$.

---

## E. Worked Examples

### Example 1 (Beginner): Huffman Coding
**Problem**: Find the optimal Huffman total weighted path length (in bits) for frequencies `a:5, b:9, c:12, d:13, e:16, f:45`.

**Solution** (step-by-step heap merges):
1. Merge `a(5)` + `b(9)` $\to$ `ab(14)`. Heap: `[12(c), 13(d), 14(ab), 16(e), 45(f)]`.
2. Merge `c(12)` + `d(13)` $\to$ `cd(25)`. Heap: `[14(ab), 16(e), 25(cd), 45(f)]`.
3. Merge `ab(14)` + `e(16)` $\to$ `abe(30)`. Heap: `[25(cd), 30(abe), 45(f)]`.
4. Merge `cd(25)` + `abe(30)` $\to$ `cdabe(55)`. Heap: `[45(f), 55(cdabe)]`.
5. Merge `f(45)` + `cdabe(55)` $\to$ `root(100)`.

Total weighted path length = sum of all internal node frequencies:
$$14 + 25 + 30 + 55 + 100 = 224 \text{ bits}$$
*(Note: Fixed-length 3-bit code for 6 characters would take $100 \times 3 = 300$ bits.)*

---

### Example 2 (Intermediate): LCS Table Construction
**Problem**: Find the LCS of $X = \text{"AGGTAB"}$ ($m=6$) and $Y = \text{"GXTXAYB"}$ ($n=7$).

**DP Table $L[i, j]$**:

| | $\epsilon$ | G | X | T | X | A | Y | B |
|---|---|---|---|---|---|---|---|---|
| **$\epsilon$** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **A** | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| **G** | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **G** | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **T** | 0 | 1 | 1 | 2 | 2 | 2 | 2 | 2 |
| **A** | 0 | 1 | 1 | 2 | 2 | 3 | 3 | 3 |
| **B** | 0 | 1 | 1 | 2 | 2 | 3 | 3 | **4** |

Backtracking from $(6, 7)$: `B` matches `B`, `A` matches `A`, `T` matches `T`, `G` matches `G` $\implies$ **LCS = `"GTAB"`**, length **4**.

---

### Example 3 (GATE-Level): Matrix Chain Multiplication
**Problem**: Find the minimum scalar multiplications for 4 matrices with dimensions $p = [5, 10, 3, 12, 5]$ (so $A_1: 5\times 10$, $A_2: 10\times 3$, $A_3: 3\times 12$, $A_4: 12\times 5$).

**Solution**:
- **Length 1**: $m[1,1]=m[2,2]=m[3,3]=m[4,4]=0$.
- **Length 2**:
  - $m[1,2] = 5 \cdot 10 \cdot 3 = 150$ ($k=1$)
  - $m[2,3] = 10 \cdot 3 \cdot 12 = 360$ ($k=2$)
  - $m[3,4] = 3 \cdot 12 \cdot 5 = 180$ ($k=3$)
- **Length 3**:
  - $m[1,3] = \min\big(m[1,1]+m[2,3]+5\cdot 10\cdot 12,\; m[1,2]+m[3,3]+5\cdot 3\cdot 12\big) = \min(0+360+600,\; 150+0+180) = 330$ ($k=2$).
  - $m[2,4] = \min\big(0+180+10\cdot 3\cdot 5,\; 360+0+10\cdot 12\cdot 5\big) = \min(330,\; 960) = 330$ ($k=2$).
- **Length 4**:
  - $k=1$: $0 + 330 + 5\cdot 10\cdot 5 = 580$
  - $k=2$: $150 + 180 + 5\cdot 3\cdot 5 = 330 + 75 = \mathbf{405}$
  - $k=3$: $330 + 0 + 5\cdot 12\cdot 5 = 630$

**Optimal Cost**: `405`, Parenthesization: $((A_1 A_2)(A_3 A_4))$.

---

### Example 4 (Tricky): Optimal BST Calculation
**Problem**: Given 3 keys $K_1 < K_2 < K_3$ with $p = [0, 0.3, 0.2, 0.1]$ and $q = [0.1, 0.1, 0.1, 0.1]$. Find the minimum expected search cost $e[1, 3]$ and the root.

**Solution**:
- Base cases: $e[1,0]=0.1, e[2,1]=0.1, e[3,2]=0.1, e[4,3]=0.1$.
- Weights $w[i,j]$:
  - $w[1,1]=0.5, w[2,2]=0.4, w[3,3]=0.3$
  - $w[1,2]=0.8, w[2,3]=0.6, w[1,3]=1.0$
- Length 1:
  - $e[1,1] = 0.1 + 0.1 + 0.5 = 0.7$
  - $e[2,2] = 0.1 + 0.1 + 0.4 = 0.6$
  - $e[3,3] = 0.1 + 0.1 + 0.3 = 0.5$
- Length 2:
  - $e[1,2] = \min(r=1: 0.1+0.6+0.8=1.5,\; r=2: 0.7+0.1+0.8=1.6) = 1.5$ (root 1)
  - $e[2,3] = \min(r=2: 0.1+0.5+0.6=1.2,\; r=3: 0.6+0.1+0.6=1.3) = 1.2$ (root 2)
- Length 3 ($[1, 3]$, $w[1,3] = 1.0$):
  - $r=1$: $e[1,0] + e[2,3] + 1.0 = 0.1 + 1.2 + 1.0 = 2.3$
  - $r=2$: $e[1,1] + e[3,3] + 1.0 = 0.7 + 0.5 + 1.0 = \mathbf{2.2}$
  - $r=3$: $e[1,2] + e[4,3] + 1.0 = 1.5 + 0.1 + 1.0 = 2.6$

**Minimum expected cost**: `2.2` with root $K_2$.

---

## F. GATE Problem-Solving

### Common Patterns
1. **MCM / OBST**: Small $n=3$ or $n=4$ table fill; or asking for the number of parenthesizations (Catalan $C_{n-1}$); or asking for the time complexity $\Theta(n^3)$ vs $\Theta(n^2)$ space.
2. **Huffman Coding**: Given frequencies, find average codeword length $\sum p_i l_i$, or maximum possible length of a codeword for $n$ symbols (Fibonacci frequencies give max depth $n-1$!).
3. **LCS**: Given two strings of length 5–7, find LCS length or *number of distinct LCSs* (careful: distinct LCSs require tracking sets or inclusion-exclusion, not just counting arrows!).
4. **0/1 Knapsack**: Small instance ($n=4, W=7$) or conceptual question on pseudo-polynomiality.

### Common Traps
- **Trap 1**: In Huffman coding, a codeword of length $n-1$ is possible when frequencies grow like Fibonacci numbers ($1, 1, 2, 3, 5, 8, \dots$). Do NOT assume max codeword length is $\lceil \log_2 n \rceil$!
- **Trap 2**: In 0/1 Knapsack, the 1D DP loop **must** run from $W$ down to $w_i$. Running from $w_i$ up to $W$ turns it into Unbounded Knapsack.
- **Trap 3**: Confusing $C_n$ vs $C_{n-1}$ for MCM: for $n$ matrices, there are $n-1$ multiplications, so $C_{n-1}$ parenthesizations.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — NAT, 2 Marks]
Consider a 0/1 Knapsack instance with capacity $W = 7$ and $4$ items: $(w, v) \in \{(1, 1), (3, 4), (4, 5), (5, 7)\}$. What is the maximum value achievable?

**Solution**:
Items $(3, 4)$ and $(4, 5)$ have total weight $3 + 4 = 7 \le 7$ and total value $4 + 5 = 9$.
Checking other combinations: $(1,1)+(5,7) \implies w=6, v=8$; $(1,1)+(4,5) \implies w=5, v=6$.
**Answer**: `9`

### Q2. [ORIGINAL PRACTICE — MCQ, 2 Marks]
In the Median-of-Medians deterministic selection algorithm, if the input array of size $n$ is divided into groups of size **3** instead of 5, what is the worst-case time complexity?
- (A) $\Theta(n)$
- (B) $\Theta(n \log \log n)$
- (C) $\Theta(n \log n)$
- (D) $\Theta(n^2)$

**Solution**: **Correct Answer: (C)**
With groups of 3, at least $\frac{1}{2} \cdot \frac{n}{3} = \frac{n}{6}$ medians are $\le x$, and each contributes $2$ elements $\le x$, giving at least $\frac{n}{3}$ elements $\le x$. Thus the second recursive call has size at most $\frac{2n}{3}$. The recurrence is $T(n) = T(n/3) + T(2n/3) + \Theta(n)$, which solves to $\Theta(n \log n)$!
- *Distractors*: (A) holds for group size $\ge 5$ (odd); (B) and (D) are incorrect bounds.

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following statements are **TRUE**?
- (A) In Huffman coding, the two characters with the lowest frequencies always appear at the same maximum depth in the optimal tree.
- (B) The greedy algorithm for Fractional Knapsack always produces an optimal solution.
- (C) 0/1 Knapsack has a polynomial-time algorithm in the size of the input (measured in bits).
- (D) Strassen's matrix multiplication reduces the number of recursive submatrix multiplications from 8 to 7.

**Solution**: **Correct Answers: (A), (B), (D)**
- **(A) True**: By the greedy-choice lemma for Huffman trees, the two lowest-frequency symbols can always be placed as sibling leaves at the maximum depth.
- **(B) True**: Proven by exchange argument on $v_i / w_i$.
- **(C) False (Tempting distractor!)**: $\Theta(nW)$ is **pseudo-polynomial**, because $W$ can be exponential in $\log_2 W$ (its bit-length). Unless $\text{P} = \text{NP}$, no true polynomial-time algorithm exists.
- **(D) True**: $\Theta(n^{\log_2 7})$.

### Q4. [ORIGINAL PRACTICE — NAT, 1 Mark]
How many distinct ways are there to fully parenthesize a chain of $5$ matrices $A_1 A_2 A_3 A_4 A_5$?

**Solution**:
$P(5) = C_{4} = \frac{1}{5} \binom{8}{4} = \frac{70}{5} = 14$.
**Answer**: `14`

### Q5. [ORIGINAL PRACTICE — MCQ, 1 Mark]
What is the worst-case time complexity of multiplying two $n$-bit integers using Karatsuba's algorithm?
- (A) $\Theta(n \log n)$
- (B) $\Theta(n^{\log_2 3})$
- (C) $\Theta(n^{\log_3 2})$
- (D) $\Theta(n^2)$

**Solution**: **Correct Answer: (B)**
$T(n) = 3T(n/2) + \Theta(n) \implies \Theta(n^{\log_2 3}) \approx \Theta(n^{1.585})$.
- *Distractor (C)* swaps $a$ and $b$ in $\log_b a$ ($\log_3 2 < 1$, impossible!).

---

## H. Previous-Year Questions (PYQs)

- *Pending PYQ database cross-link* (`PYQ_DATABASE/CS/` does not yet contain mapped JSON entries for `CS-ALG-004`, `CS-ALG-005`, `CS-ALG-006`).
- High-frequency GATE CS PYQ themes:
  - Huffman coding average bits / max codeword length (`CS-ALG-005`).
  - Activity selection & greedy counterexamples (`CS-ALG-005`).
  - Matrix Chain Multiplication min cost & parenthesization (`CS-ALG-006`).
  - LCS length & 0/1 Knapsack DP (`CS-ALG-006`).
  - Strassen / Karatsuba / Closest Pair recurrences (`CS-ALG-004`).

---

## I. Final Revision

### Formula & Complexity Sheet
| Problem | Paradigm | Time | Space | Key Recurrence / Rule |
|---|---|---|---|---|
| Karatsuba | D&C | $\Theta(n^{\log_2 3})$ | $\Theta(n)$ | $3T(n/2) + \Theta(n)$ |
| Strassen | D&C | $\Theta(n^{\log_2 7})$ | $\Theta(n^2)$ | $7T(n/2) + \Theta(n^2)$ |
| Closest Pair 2D | D&C | $\Theta(n \log n)$ | $\Theta(n)$ | Check $\le 7$ points in strip |
| Median-of-Medians | D&C | $\Theta(n)$ worst | $\Theta(\log n)$ | $T(n/5) + T(7n/10) + \Theta(n)$ |
| Activity Selection | Greedy | $\Theta(n \log n)$ | $\Theta(1)$ | Earliest finish time |
| Huffman Coding | Greedy | $\Theta(n \log n)$ | $\Theta(n)$ | Merge 2 smallest in min-heap |
| LCS | DP | $\Theta(mn)$ | $\Theta(mn)$ or $\Theta(\min(m,n))$ | Match: $1+L[i-1,j-1]$; else $\max$ |
| 0/1 Knapsack | DP | $\Theta(nW)$ | $\Theta(nW)$ or $\Theta(W)$ | Pseudo-polynomial! |
| Matrix Chain | DP | $\Theta(n^3)$ | $\Theta(n^2)$ | $C_{n-1}$ parenthesizations |
| Optimal BST | DP | $\Theta(n^3)$ | $\Theta(n^2)$ | $+ w(i, j)$ at each split |

### Quick Recall Questions
1. **Q**: Why does Greedy fail for 0/1 Knapsack even though it works for Fractional Knapsack?
   **A**: Items cannot be broken, so taking a high-ratio small item can waste remaining capacity that two lower-ratio items could fill completely for higher total value.
2. **Q**: In 0/1 Knapsack with a 1D DP array, in which direction must the inner loop over capacity $w$ run?
   **A**: Backwards ($W$ down to $w_i$), so each item is used at most once.

---

## J. Mastery Test

**Time**: 15 minutes | **Total Marks**: 10 | **Negative Marking**: $-1/3$ for 1-mark MCQs, $-2/3$ for 2-mark MCQs, $0$ for MSQ/NAT.

1. **[1 Mark, MCQ]** Which greedy criterion solves the Activity Selection problem optimally?
   (A) Shortest duration  (B) Earliest start time  (C) Earliest finish time  (D) Fewest conflicts

2. **[2 Marks, NAT]** Find the minimum number of scalar multiplications to multiply $3$ matrices of dimensions $10 \times 20$, $20 \times 5$, and $5 \times 30$.

3. **[2 Marks, NAT]** What is the length of the Longest Common Subsequence of `"ABCDGH"` and `"AEDFHR"`?

4. **[2 Marks, MCQ]** Suppose characters $A, B, C, D, E$ have frequencies $1, 1, 2, 3, 5$. What is the maximum codeword length in an optimal Huffman tree?
   (A) 2  (B) 3  (C) 4  (D) 5

5. **[3 Marks, MSQ]** Which of the following statements about Dynamic Programming are **TRUE**?
   (A) DP requires both optimal substructure and overlapping subproblems.
   (B) Memoization is a bottom-up iterative approach.
   (C) In Matrix Chain Multiplication, $m[i, j]$ depends on $m[i, k]$ and $m[k+1, j]$ for $i \le k < j$.
   (D) Finding the length of the LCS of two strings of length $m$ and $n$ can be done in $\Theta(\min(m, n))$ auxiliary space.

---

### Mastery Test Answer Key & Solutions
1. **(C)** Earliest finish time.
2. **`2500`**:
   - $((A_1 A_2) A_3)$: $10 \cdot 20 \cdot 5 + 10 \cdot 5 \cdot 30 = 1000 + 1500 = 2500$.
   - $(A_1 (A_2 A_3))$: $20 \cdot 5 \cdot 30 + 10 \cdot 20 \cdot 30 = 3000 + 6000 = 9000$.
   Min = `2500`.
3. **`3`**: LCS is `"ADH"`.
4. **(C)** `4`: Merge $1+1=2$, $2+2=4$, $4+3=7$, $7+5=12$. Tree is skewed, depth of the $1$s is $4$.
5. **(A), (C), (D)**: (B) is false because memoization is top-down (tabulation is bottom-up).

**Mastery Criteria**: Score $\ge 8 / 10$ without notes before moving to Module 3.
