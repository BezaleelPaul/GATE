# Code Optimization and Data-Flow Analysis

- **Syllabus IDs**: `CS-CD-006`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-011` (Compilers: Principles, Techniques, and Tools — Aho, Lam, Sethi, Ullman)

---

## A. Syllabus Mapping

- **Official Syllabus Wording** (`SRC-001`, Section 7: Compiler Design):
  > *"Local optimisation, Data flow analyses: constant propagation, liveness analysis, common sub expression elimination."*
- **Unique Syllabus ID**:
  - `CS-CD-006`: Local Optimization & Data Flow Analysis (Constant Propagation, Liveness, CSE, Reaching Definitions)
- **Prerequisites**:
  - `CS-CD-005`: [02_SDT_Runtime_and_ICG.md](./02_SDT_Runtime_and_ICG.md) (Three-Address Code, DAGs, SSA)
  - `CS-DM-002` / `CS-AL-004`: Partial Orders, Lattices, Directed Graphs, BFS/DFS
- **Related CS/DA Topics**:
  - *Graph Algorithms*: Dominators, DFS back-edges, topological order.
  - *Discrete Mathematics*: Semilattices, monotonicity, Knaster–Tarski fixed-point theorem.
  - *Note*: Compiler Design is exclusive to **GATE CS**.

---

## B. Fundamentals

### 1. Why Code Optimization?
A compiler's IR generator produces **correct** Three-Address Code, but it is often naive: it recomputes identical expressions (`a + b` twice), keeps dead assignments (`x = 5` when `x` is never read), uses expensive operations (`2 * x` instead of `x + x` or `x << 1`), and allocates a separate temporary for every subexpression.

**Golden Rule of Optimization**: Every transformation MUST be **semantics-preserving** (produce the exact same observable output for all valid inputs) while improving time, code size, or register/power usage.

### 2. Basic Blocks and Control Flow Graphs (CFGs)
Before analyzing a whole function, we partition its Three-Address Code into **Basic Blocks**:
- **Basic Block**: A maximal sequence of consecutive 3AC instructions in which:
  1. Control enters **only** at the first instruction (no jumps into the middle).
  2. Control leaves **only** at the last instruction (no branches or halts in the middle).

**Algorithm to Identify Leaders** (first instruction of each basic block):
1. The **first instruction** of the intermediate code is a leader.
2. Any instruction that is the **target** of a conditional or unconditional jump (`goto L`) is a leader.
3. Any instruction that **immediately follows** a conditional or unconditional jump is a leader.

Each basic block runs from its leader up to (but not including) the next leader.

**Control Flow Graph (CFG)**: A directed graph $G = (V, E)$ where:
- Nodes $V$ are the basic blocks (plus optional `ENTRY` and `EXIT` sentinel blocks).
- There is a directed edge $B_1 \to B_2$ if control can flow immediately from the end of $B_1$ to the start of $B_2$ (either $B_1$ ends with `goto B2`, $B_1$ ends with a conditional branch to $B_2$, or $B_2$ immediately follows $B_1$ and $B_1$ does not end with an unconditional `goto`).

### 3. Local vs. Global Optimization
- **Local Optimization**: Operates **within a single basic block** (no control-flow joins or branches to worry about). Fast and simple, often implemented via **DAGs**.
- **Global Optimization**: Operates **across basic blocks** in a CFG (whole-function scope). Requires **Data-Flow Analysis** to safely summarize facts along *all* possible execution paths!

---

## C. Complete Conceptual Coverage

### 1. Local Optimizations (Within a Basic Block)
1. **Constant Folding**: Evaluating constant expressions at compile time (e.g., `t1 = 3 * 4` $\to$ `t1 = 12`).
2. **Algebraic Identities**: Eliminating trivial operations (`x = x + 0`, `x = x * 1`, `x = x - x` $\to$ `0`).
3. **Strength Reduction**: Replacing expensive operations with cheaper equivalents (`x * 2` $\to$ `x + x` or `x << 1`; `x ** 2` $\to$ `x * x`).
4. **Local Common Subexpression Elimination (CSE)**: If `a + b` was already computed into `t1` and neither `a` nor `b` has been redefined since, replace a later `t2 = a + b` with `t2 = t1` (automatically found by building the block's **DAG**).
5. **Copy Propagation**: After `x = y`, replace subsequent uses of `x` with `y` (until `x` or `y` is redefined), which often turns `x = y` into dead code!
6. **Dead Code Elimination (DCE)**: Removing assignments `x = ...` whose result `x` is never used before being overwritten or exiting (i.e., `x` is **not live** immediately after the statement).

---

### 2. Loops in CFGs: Dominators & Natural Loops
Data-flow analysis converges fastest when we understand loop structure:
- **Dominance ($d \text{ dom } n$)**: Node $d$ **dominates** node $n$ if **every** path from `ENTRY` to $n$ must go through $d$. Every node dominates itself ($n \text{ dom } n$).
- **Immediate Dominator ($\text{idom}(n)$)**: The unique strict dominator of $n$ that is dominated by all other strict dominators of $n$ (forms a **Dominator Tree**).
- **Back Edge**: A directed edge $n \to d$ in the CFG where the target $d$ **dominates** the source $n$ ($d \text{ dom } n$).
- **Natural Loop** of back edge $n \to d$: Consists of $d$ plus all nodes that can reach $n$ without going through $d$ (header is $d$).
- **Reducible CFG**: A CFG whose edges can be partitioned into forward edges (forming a DAG) and back edges; equivalently, every loop has a **single entry point** (header). Structured programs (`if`, `while`, `for`) always produce reducible CFGs.

---

### 3. The Unified Data-Flow Analysis Framework

Every classical data-flow analysis is defined by 5 components:
1. **Direction**: **Forward** (`IN` $\to$ `OUT`, from `ENTRY` to `EXIT`) or **Backward** (`OUT` $\to$ `IN`, from `EXIT` to `ENTRY`).
2. **Domain ($V$)** & **Lattice**: Set of data-flow facts (e.g., subsets of definitions, variables, expressions, or constant maps).
3. **Meet Operator ($\land$)**: How facts from multiple incoming (or outgoing) edges combine:
   - **May** analysis (true along *at least one* path): $\land = \cup$ (Union).
   - **Must** analysis (true along *all* paths): $\land = \cap$ (Intersection).
4. **Boundary & Initial Values**:
   - At `ENTRY` (forward) or `EXIT` (backward): Boundary value (usually $\emptyset$).
   - Initial value for all other blocks before iteration starts: **Top ($\top$)** of the lattice ($\emptyset$ for $\cup$-problems; Universal set $U$ for $\cap$-problems!).
5. **Transfer Function ($f_B$)**: How block $B$ transforms `IN[B]` to `OUT[B]` (forward) or `OUT[B]` to `IN[B]` (backward).

---

### 4. The Four Core Data-Flow Analyses

#### A. Reaching Definitions (Forward, May / $\cup$)
*Question*: Which definitions `d: x = ...` in the program can reach point $p$ without `x` being redefined along the way?
- **Application**: Constant propagation, loop-invariant code motion, building def-use chains.
- **Definitions**:
  - $\text{GEN}[B]$: Definitions inside $B$ that reach the **end** of $B$ (last definition of each variable assigned in $B$).
  - $\text{KILL}[B]$: All *other* definitions in the entire program of variables that are assigned in $B$.
- **Equations**:
  $$\text{IN}[B] = \bigcup_{P \in \text{pred}(B)} \text{OUT}[P], \qquad \text{OUT}[B] = \text{GEN}[B] \cup (\text{IN}[B] - \text{KILL}[B])$$
- **Initialization**: $\text{OUT}[\text{ENTRY}] = \emptyset$, and $\text{OUT}[B] = \emptyset$ for all $B$.

#### B. Live Variable Analysis (Backward, May / $\cup$)
*Question*: Is variable `x` **live** at point $p$ (i.e., is there *some* path from $p$ to `EXIT` along which `x` is read **before** being redefined)?
- **Applications**:
  1. **Register Allocation**: Two variables simultaneously live at any point cannot share the same register (edge in the **Register Interference Graph**).
  2. **Dead Code Elimination**: If `x = expr` defines `x` and `x` is **not** in $\text{OUT}$ of that statement, the assignment is dead!
- **Definitions**:
  - $\text{USE}[B]$: Variables **used (read)** in $B$ *before* any definition of them in $B$.
  - $\text{DEF}[B]$: Variables **defined (written)** in $B$ *before* any use of them in $B$ (or simply variables assigned in $B$, since if used before defined it's already in $\text{USE}[B]$).
- **Equations**:
  $$\text{OUT}[B] = \bigcup_{S \in \text{succ}(B)} \text{IN}[S], \qquad \text{IN}[B] = \text{USE}[B] \cup (\text{OUT}[B] - \text{DEF}[B])$$
- **Initialization**: $\text{IN}[\text{EXIT}] = \emptyset$, and $\text{IN}[B] = \emptyset$ for all $B$.

#### C. Available Expressions (Forward, Must / $\cap$)
*Question*: Is expression `x + y` **available** at point $p$ (i.e., on **every** path from `ENTRY` to $p$, `x + y` has been computed, and neither `x` nor `y` has been redefined since its last computation)?
- **Application**: **Global Common Subexpression Elimination (CSE)**! If `x + y` is in $\text{IN}[B]$ and computed in $B$, we can reuse the previously saved temporary.
- **Definitions**:
  - $e\_\text{gen}[B]$: Expressions evaluated in $B$ whose operands are **not** subsequently redefined in $B$.
  - $e\_\text{kill}[B]$: All expressions in the universe $U$ that contain any variable defined in $B$ (and not recomputed later in $B$).
- **Equations**:
  $$\text{IN}[B] = \bigcap_{P \in \text{pred}(B)} \text{OUT}[P], \qquad \text{OUT}[B] = e\_\text{gen}[B] \cup (\text{IN}[B] - e\_\text{kill}[B])$$
- **CRITICAL Initialization**:
  - $\text{OUT}[\text{ENTRY}] = \emptyset$ (nothing is available before the program starts!).
  - $\text{OUT}[B] = U$ (the **universal set** of all expressions!) for all other blocks $B \ne \text{ENTRY}$.
  - *Why $U$ and not $\emptyset$?* Because the meet operator is $\cap$! If you initialized a loop body $B$ to $\emptyset$, then $B \cap \text{entry}$ at the loop header would permanently wipe out expressions that *were* available before the loop!

#### D. Constant Propagation (Forward, Must-like Lattice)
*Question*: Does variable `x` have a unique constant value $c$ at point $p$ along **all** paths?
- **Lattice for a single variable $x$**:
  - $\text{UNDEF}$ ($\top$): Not yet initialized / unreachable.
  - $c \in \mathbb{Z}$: Known constant $c$.
  - $\text{NAC}$ ($\bot$, **Not A Constant**): Could have two different values (e.g., `1` on one path, `2` on another, or read from user input).
- **Meet Operator ($\land$) Rules**:
  - $\text{UNDEF} \land v = v$
  - $\text{NAC} \land v = \text{NAC}$
  - $c_1 \land c_2 = c_1$ if $c_1 = c_2$, else $\text{NAC}$.
- **Crucial Theoretical Property**: Constant Propagation is **monotone** (so iterative fixed-point analysis always terminates and is sound), but it is **NOT distributive**!
  - *Why?* Consider two paths reaching a merge: Path 1 has $(x=2, y=3)$, Path 2 has $(x=3, y=2)$. Along *both* paths individually, $z = x + y = 5$ (MOP solution says $z = 5$). However, iterative data-flow merges $(x, y)$ *before* evaluating $z = x + y$: $x = 2 \land 3 = \text{NAC}$ and $y = 3 \land 2 = \text{NAC}$, so $z = \text{NAC} + \text{NAC} = \text{NAC}$! Thus $\text{MFP} < \text{MOP}$!

---

## D. Mathematical Treatment

### 1. Summary Table of Data-Flow Equations

| Analysis | Direction | Meet ($\land$) | Boundary | Init (others) | Transfer Function |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Reaching Definitions** | Forward | $\bigcup$ (May) | $\text{OUT}[\text{ENTRY}]=\emptyset$ | $\emptyset$ | $\text{GEN}_B \cup (\text{IN}_B - \text{KILL}_B)$ |
| **Live Variables** | Backward | $\bigcup$ (May) | $\text{IN}[\text{EXIT}]=\emptyset$ | $\emptyset$ | $\text{USE}_B \cup (\text{OUT}_B - \text{DEF}_B)$ |
| **Available Expressions** | Forward | $\bigcap$ (Must) | $\text{OUT}[\text{ENTRY}]=\emptyset$ | $U$ (All exprs) | $e\_\text{gen}_B \cup (\text{IN}_B - e\_\text{kill}_B)$ |
| **Constant Propagation** | Forward | $\land$ (Lattice) | $\text{OUT}[\text{ENTRY}]=\text{UNDEF}$ | $\text{UNDEF}$ ($\top$) | Evaluate RHS in abstract env |

### 2. Convergence & Complexity
- In any finite-height lattice of height $h$ (for bit-vector problems over $N$ items, $h = N$) on a CFG with $|V|$ blocks and $|E|$ edges:
  - Every iteration either stops or moves at least one block strictly down the lattice.
  - Maximum number of iterations is bounded by $O(|V| \cdot h)$, and using **reverse postorder** (forward) or **postorder** (backward), bit-vector problems typically converge in **$\le d + 2$** passes, where $d$ is the **loop-connectedness** (maximum number of back edges on any cycle-free path, usually $\le 3$ in real programs!).

**Common Mistake**: Initializing Available Expressions to $\emptyset$ instead of $U$ (causing false negatives in loops), or forgetting to kill `a + b` when `a` is redefined.

---

## E. Worked Examples

### Example 1 (Beginner): Leaders & Basic Blocks
**Problem**: Partition the following 3AC into basic blocks:
```text
(1) i = 1
(2) if i > 10 goto (6)
(3) t1 = i * 2
(4) i = i + 1
(5) goto (2)
(6) return i
```
**Solution**:
- Leaders:
  - `(1)` (Rule 1: first instruction)
  - `(2)` (Rule 2: target of `goto (2)` at line 5!)
  - `(3)` (Rule 3: immediately follows conditional jump at line 2)
  - `(6)` (Rule 2: target of `goto (6)` at line 2; also Rule 3: follows `goto (2)`)
- Basic Blocks:
  - **B1**: `(1)`
  - **B2**: `(2)`
  - **B3**: `(3), (4), (5)`
  - **B4**: `(6)`
- Edges: `B1 -> B2`, `B2 -> B3`, `B2 -> B4`, `B3 -> B2`. (Back edge: `B3 -> B2` since `B2 dom B3`.)

### Example 2 (Intermediate): Reaching Definitions & Live Variables on a Loop CFG
Consider the 4-block CFG:
- **B1**: `d1: i = 1;  d2: j = 10` $\to$ `B2`
- **B2**: `d3: a = i + 1;  if i < j goto B3 else goto B4`
- **B3**: `d4: i = a + 2;  goto B2`
- **B4**: `d5: x = i + j;  return x`

#### Part A: Reaching Definitions (verified with Python)
- $\text{GEN}[B1] = \{d_1, d_2\}, \; \text{KILL}[B1] = \{d_4\}$
- $\text{GEN}[B2] = \{d_3\}, \; \text{KILL}[B2] = \emptyset$
- $\text{GEN}[B3] = \{d_4\}, \; \text{KILL}[B3] = \{d_1\}$
- $\text{GEN}[B4] = \{d_5\}, \; \text{KILL}[B4] = \emptyset$

| Block | Iteration 1 (IN / OUT) | Iteration 2 (IN / OUT) — Fixed Point! |
| :--- | :--- | :--- |
| **B1** | $\emptyset \;/\; \{d_1, d_2\}$ | $\emptyset \;/\; \{d_1, d_2\}$ |
| **B2** | $\{d_1, d_2\} \;/\; \{d_1, d_2, d_3\}$ | $\{d_1, d_2, d_3, d_4\} \;/\; \{d_1, d_2, d_3, d_4\}$ |
| **B3** | $\{d_1, d_2, d_3\} \;/\; \{d_2, d_3, d_4\}$ | $\{d_1, d_2, d_3, d_4\} \;/\; \{d_2, d_3, d_4\}$ |
| **B4** | $\{d_1, d_2, d_3\} \;/\; \{d_1, d_2, d_3, d_5\}$ | $\{d_1, d_2, d_3, d_4\} \;/\; \{d_1, d_2, d_3, d_4, d_5\}$ |

*(Notice how $d_1$ is killed in `B3`, so $d_1 \notin \text{OUT}[B3]$, yet $d_1 \in \text{IN}[B2]$ because `B1 -> B2` still carries $d_1$!)*

#### Part B: Live Variable Analysis (verified with Python)
- $\text{USE}[B1] = \emptyset, \; \text{DEF}[B1] = \{i, j\}$
- $\text{USE}[B2] = \{i, j\}, \; \text{DEF}[B2] = \{a\}$
- $\text{USE}[B3] = \{a\}, \; \text{DEF}[B3] = \{i\}$
- $\text{USE}[B4] = \{i, j\}, \; \text{DEF}[B4] = \{x\}$ (assuming `return x` uses `x`? Wait: if `return x` is in `B4`, `x` is used *after* `d5: x = i + j`, so `x` is NOT in $\text{USE}[B4]$—it's defined before use!)

Iterating backward (`B4 -> B3 -> B2 -> B1`):

| Block | Iteration 1 (IN / OUT) | Iteration 2 (IN / OUT) — Fixed Point! |
| :--- | :--- | :--- |
| **B4** | $\{i, j\} \;/\; \emptyset$ | $\{i, j\} \;/\; \emptyset$ |
| **B3** | $\{a\} \;/\; \emptyset$ | $\{a, j\} \;/\; \{i, j\}$ |
| **B2** | $\{i, j\} \;/\; \{a, i, j\}$ | $\{i, j\} \;/\; \{a, i, j\}$ |
| **B1** | $\emptyset \;/\; \{i, j\}$ | $\emptyset \;/\; \{i, j\}$ |

*(Notice `j` is live throughout `B3` even though `B3` never mentions `j`! Why? Because `B3` loops back to `B2`, which uses `j`!)*

### Example 3 (GATE-Level): Available Expressions
**Problem**: Given universe $U = \{a+b, \; a*c, \; b-d\}$ and diamond CFG (`B1 -> B2`, `B1 -> B3`, `B2 -> B4`, `B3 -> B4`, with `B1` as entry):
- `B1`: `t1 = a + b; t2 = a * c` ($e\_\text{gen}=\{a+b, a*c\}, e\_\text{kill}=\emptyset$)
- `B2`: `a = a + 1; t3 = b - d` ($e\_\text{gen}=\{b-d\}, e\_\text{kill}=\{a+b, a*c\}$)
- `B3`: `t4 = a + b` ($e\_\text{gen}=\{a+b\}, e\_\text{kill}=\emptyset$)
- `B4`: `t5 = a + b; t6 = b - d`

Compute $\text{IN}[B4]$ (verified with Python):
- $\text{IN}[B1] = \emptyset$, $\text{OUT}[B1] = \{a+b, a*c\}$
- $\text{IN}[B2] = \{a+b, a*c\}$, $\text{OUT}[B2] = \{b-d\}$ (`a = a + 1` kills both `a+b` and `a*c`!)
- $\text{IN}[B3] = \{a+b, a*c\}$, $\text{OUT}[B3] = \{a+b, a*c\}$
- $\text{IN}[B4] = \text{OUT}[B2] \cap \text{OUT}[B3] = \{b-d\} \cap \{a+b, a*c\} = \emptyset$.
Thus, **neither** `a + b` nor `b - d` is available at the entry of `B4`!

### Example 4 (Tricky): Non-Distributivity of Constant Propagation
**Problem**: Why does standard iterative constant propagation fail to fold `z` to `5` in:
```text
if (cond) { x = 2; y = 3; } else { x = 3; y = 2; }
z = x + y;
```
**Explanation**:
- At the join before `z = x + y`:
  - $\text{IN}(x) = 2 \land 3 = \text{NAC}$
  - $\text{IN}(y) = 3 \land 2 = \text{NAC}$
  - $\text{OUT}(z) = \text{NAC} + \text{NAC} = \text{NAC}$.
- Yet along *both* paths individually, $z = 5$. Because $f_{\text{join}}(x \land y) \ne f_1(x_1, y_1) \land f_2(x_2, y_2)$, Constant Propagation is **monotone** but **not distributive** ($\text{MFP} \ne \text{MOP}$).

---

## F. GATE Problem-Solving

1. **Basic Block Counting**:
   - Never forget Rule 3: the instruction **immediately after** a conditional branch (the fall-through target) is ALWAYS a leader!
2. **Liveness & Register Allocation**:
   - Minimum registers needed for a basic block (or CFG) = **chromatic number** of the interference graph (not just the max number of live variables at a point, though for straight-line code / interval graphs they are equal!).
   - A variable `v` is live at the end of block `B` iff `v` $\in \text{OUT}[B]$.
3. **Available Expressions Trap**:
   - Must-analysis uses **Intersection ($\cap$)** and initializes non-entry blocks to **$U$** (NOT $\emptyset$).
   - If `x = x + y`, `x + y` is **generated** first? No! First `x + y` is computed, *then* `x` is assigned, which **kills** `x + y`! So `x = x + y` does **NOT** put `x + y` into $e\_\text{gen}[B]$!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1 (ORIGINAL PRACTICE — NAT, 1 Mark)
How many basic blocks are in the following Three-Address Code segment?
```text
1: i = 0
2: if i >= n goto 7
3: t1 = i * 4
4: a[t1] = 0
5: i = i + 1
6: goto 2
7: return
```

<details>
<summary><b>Solution</b></summary>

**Answer: `4`**
- Leaders:
  - `1` (first instruction)
  - `2` (target of `goto 2` at line 6)
  - `3` (follows conditional jump at line 2)
  - `7` (target of `goto 7` at line 2, and follows `goto 2` at line 6)
- Blocks: `[1]`, `[2]`, `[3, 4, 5, 6]`, `[7]` $\implies$ **4** basic blocks.

</details>

### Q2 (ORIGINAL PRACTICE — MCQ, 2 Marks)
Consider the basic block:
```text
a = b + c
d = a + e
b = b + 1
f = b + c
```
Which of the following optimizations is **INVALID** (changes program semantics)?
- (A) Replacing `f = b + c` with `f = a` (Common Subexpression Elimination)
- (B) Eliminating `d = a + e` if `d` is not live at the end of the block
- (C) Replacing `b = b + 1` with `b` incremented in-place
- (D) None of the above

<details>
<summary><b>Solution</b></summary>

**Answer: (A)**
- `b` is **redefined** at line 3 (`b = b + 1`)! Therefore `b + c` at line 4 has a **different** value from `a` (which holds `old_b + c`). Replacing `f = b + c` with `f = a` is **invalid**.

</details>

### Q3 (ORIGINAL PRACTICE — MSQ, 2 Marks)
Which of the following statements about Data-Flow Analysis are **TRUE**?
- (A) Live Variable Analysis is a backward, may-analysis using union ($\cup$) as the meet operator.
- (B) Available Expressions is a forward, must-analysis where non-entry blocks are initialized to $\emptyset$.
- (C) Constant Propagation is monotone, so iterative fixed-point analysis always terminates on finite-height lattices.
- (D) If variable `x` is assigned in block `B` and `x` $\notin \text{OUT}[B]$ in Live Variable Analysis (and `x` is not used later in `B`), that assignment is dead code.

<details>
<summary><b>Solution</b></summary>

**Answer: (A), (C), (D)**
- **(A), (C), (D) are TRUE**.
- **(B) is FALSE**: Available Expressions initializes non-entry blocks to the **universal set $U$**, not $\emptyset$ (only `OUT[ENTRY]` is $\emptyset$).

</details>

### Q4 (ORIGINAL PRACTICE — NAT, 2 Marks)
In a CFG with 3 blocks `B1 -> B2 -> B3` (and a back edge `B3 -> B2`):
- `B1`: `x = 5; y = 10`
- `B2`: `z = x + y`
- `B3`: `x = x + 1`
- `B3` also has an exit edge `B3 -> EXIT` where `z` is returned (`USE[EXIT] = {z}`).
How many variables are in $\text{IN}[B2]$ for **Live Variable Analysis**?

<details>
<summary><b>Solution</b></summary>

**Answer: `2`**
- `B2` uses `x` and `y` (`USE[B2] = {x, y}`), and defines `z`.
- `B3` uses `x` (`USE[B3] = {x}`) and passes `z` to `EXIT`, plus loops back to `B2` (which needs `x` and `y`).
- Thus `x` and `y` are both live at the entry of `B2` ($\text{IN}[B2] = \{x, y\}$), so **2** variables.

</details>

### Q5 (ORIGINAL PRACTICE — MCQ, 2 Marks)
In a Control Flow Graph, node `A` dominates `B`, and `B` dominates `C`. There is a directed edge `C -> A`. Which of the following MUST be true?
- (A) `C -> A` is a back edge, and the natural loop contains `{A, B, C}`.
- (B) `B -> C` is a back edge.
- (C) `A` does not dominate `C`.
- (D) The CFG is necessarily irreducible.

<details>
<summary><b>Solution</b></summary>

**Answer: (A)**
- Dominance is transitive: `A dom B` and `B dom C` $\implies$ `A dom C`.
- Since there is an edge `C -> A` and `A dom C`, by definition `C -> A` is a **back edge**!
- The natural loop of `C -> A` contains `A` plus all nodes that can reach `C` without going through `A`—which includes `B` and `C` (at least `{A, B, C}`).

</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q39` | CS 2024 | MCQ (2M) | Basic Blocks Identification in 3-Address Code | `D` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q13` | CS 2025 | MCQ (1M) | Live Variable Analysis Applications | `B` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q52` | CS 2025 | NAT (2M) | Basic Blocks in 3-Address Code | `6 to 6` | `PYQ_DATABASE/CS/CS_2025.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
1. **Leaders**: (1) First stmt, (2) Jump target, (3) Stmt immediately after any jump.
2. **Local Optimizations**: Constant folding, algebraic identities, strength reduction, local CSE (via DAG), copy propagation, dead code elimination.
3. **Dominators & Loops**: $d \text{ dom } n$ = all paths `ENTRY -> n` pass through $d$. Back edge $n \to d$ has $d \text{ dom } n$.
4. **Data-Flow Equations**:
   - **Reaching Defs** (Fwd, $\cup$, init $\emptyset$): $\text{OUT}[B] = \text{GEN}[B] \cup (\text{IN}[B] - \text{KILL}[B])$.
   - **Liveness** (Bwd, $\cup$, init $\emptyset$): $\text{IN}[B] = \text{USE}[B] \cup (\text{OUT}[B] - \text{DEF}[B])$.
   - **Available Exprs** (Fwd, $\cap$, init $U$, `OUT[ENTRY]`=$\emptyset$): $\text{OUT}[B] = e\_\text{gen}[B] \cup (\text{IN}[B] - e\_\text{kill}[B])$.
   - **Constant Prop** (Fwd, $\land$): Lattice $\{\text{UNDEF}, c, \text{NAC}\}$; monotone, **non-distributive**.

### Quick Recall Questions
1. *Why is `x = x + y` NOT in $e\_\text{gen}[B]$ for Available Expressions?* — Because `x` is redefined immediately after `x + y` is computed, killing `x + y`.
2. *If two variables are never simultaneously live, can they share a register?* — **Yes** (no edge between them in the interference graph).
3. *Does iterative data-flow analysis always find the exact MOP solution for Constant Propagation?* — **No**, because Constant Propagation is non-distributive ($\text{MFP} \le \text{MOP}$).

---

## J. Mastery Test (15 Minutes, 10 Marks)

*Marking: Q1–Q2 (1 mark each, $-1/3$ for wrong MCQ); Q3–Q6 (2 marks each, $-2/3$ for wrong MCQ; 0 negative for NAT/MSQ). Target: $\ge 8/10$ without notes.*

1. **(1 Mark, MCQ)** Which data-flow analysis is used to determine whether an assignment `x = y + z` is **dead code**?
   - (A) Reaching Definitions
   - (B) Available Expressions
   - (C) Live Variable Analysis
   - (D) Dominator Analysis

2. **(1 Mark, NAT)** Suppose `x = 10` in `B1`, `x = 20` in `B2`, and `B1, B2` both have edges to `B3`. In Constant Propagation, if `B3` has `y = x + 1`, what is the lattice value of `y` at the end of `B3`? (Enter `1` if constant, `0` if `NAC`.)

3. **(2 Marks, MCQ)** Which of the following correctly describes the initialization of **Available Expressions**?
   - (A) `OUT[ENTRY] = U`, all other `OUT[B] = U`
   - (B) `OUT[ENTRY] = empty`, all other `OUT[B] = empty`
   - (C) `OUT[ENTRY] = empty`, all other `OUT[B] = U`
   - (D) `IN[EXIT] = empty`, all other `IN[B] = U`

4. **(2 Marks, MSQ)** Which of the following are valid **local optimizations** within a basic block?
   - (A) Replacing `x = y * 8` with `x = y << 3`
   - (B) Replacing `t = 4 * 5` with `t = 20`
   - (C) Eliminating a duplicate `a + b` when neither `a` nor `b` was modified in between
   - (D) Moving a loop-invariant computation out of a `while` loop

5. **(2 Marks, NAT)** In a basic block, 4 variables `a, b, c, d` are used as follows:
   ```text
   1: a = x + 1
   2: b = a * 2
   3: c = a + b
   4: d = b + c
   5: return d
   ```
   Assuming `x` is dead after line 1 and only `d` is live at `return d`, what is the **minimum number of registers** needed to execute lines 1–5 (without spilling)?

6. **(2 Marks, MCQ)** In Reaching Definitions, if block `B` contains `d1: x = 1` followed by `d2: x = 2`, which definition(s) are in $\text{GEN}[B]$?
   - (A) `{d1, d2}`
   - (B) `{d1}` only
   - (C) `{d2}` only
   - (D) `{}` (empty)

<details>
<summary><b>Mastery Test Answer Key & Step-by-Step Solutions</b></summary>

1. **(C)** Live Variable Analysis: if `x` is not live immediately after `x = y + z`, the assignment is dead.
2. **`0`** (`NAC`) — $10 \land 20 = \text{NAC}$, so `y = NAC + 1 = NAC`.
3. **(C)** `OUT[ENTRY] = empty` (nothing available at start), all other `OUT[B] = U`.
4. **(A), (B), (C)** — (D) is a **loop optimization** (global), not a local optimization within a single basic block.
5. **`2`** — Tracing register reuse: Line 1 reads `x` (dies) and writes `a` in `R1`. Line 2 reads `a` (`R1`) and writes `b` in `R2`. Line 3 reads `a` (`R1`, dies!) and `b` (`R2`), and writes `c` into `R1` (reusing `a`'s register). Line 4 reads `b` (`R2`, dies!) and `c` (`R1`, dies!), and writes `d` into `R1`. Line 5 returns `R1`. Thus only **2** registers are needed!
6. **(C)** Only `d2` reaches the end of `B`; `d1` is killed by `d2` inside `B` itself.

</details>
