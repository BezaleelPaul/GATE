# Syntax-Directed Translation, Runtime Environments, and Intermediate Code Generation

- **Syllabus IDs**: `CS-CD-003`, `CS-CD-004`, `CS-CD-005`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-011` (Compilers: Principles, Techniques, and Tools — Aho, Lam, Sethi, Ullman)

---

## A. Syllabus Mapping

- **Official Syllabus Wording** (`SRC-001`, Section 7: Compiler Design):
  > *"Lexical analysis, parsing, syntax-directed translation. Runtime environments. Intermediate code generation."*
- **Unique Syllabus IDs**:
  - `CS-CD-003`: Syntax-Directed Translation (S-attributed & L-attributed)
  - `CS-CD-004`: Runtime Environments (Activation Records, Static/Dynamic Scoping, Parameter Passing)
  - `CS-CD-005`: Intermediate Code Generation (Three-Address Code, DAGs, SSA)
- **Prerequisites**:
  - `CS-CD-002`: [01_Lexical_Analysis_and_Parsing.md](./01_Lexical_Analysis_and_Parsing.md) (Top-down `LL(1)` and bottom-up `LR` parsing)
  - `CS-PDS-002`: Stacks, Recursion, Trees, and Graph Traversals
- **Related CS/DA Topics**:
  - *Computer Organization & Architecture*: Procedure call conventions, stack pointer (`SP`), frame pointer (`FP`), register conventions.
  - *Next Module*: [03_Optimization_and_Data_Flow.md](./03_Optimization_and_Data_Flow.md) (`CS-CD-006` Local Optimization & Data Flow Analysis operates directly on Three-Address Code and CFGs built here).
  - *Note*: Compiler Design is exclusive to **GATE CS**.

---

## B. Fundamentals

### 1. Why Syntax-Directed Translation (SDT)?
A parser only answers *"Is this token stream syntactically valid?"* and produces a parse tree. To **type-check**, **evaluate expressions**, or **generate intermediate code**, we attach **attributes** (such as `val`, `type`, `code`, `place`) to grammar symbols and **semantic rules** to productions.
- **Syntax-Directed Definition (SDD)**: A CFG together with attributes and semantic rules. It specifies *what* to compute, without forcing a specific evaluation order.
- **Syntax-Directed Translation Scheme (SDT)**: A CFG with **program fragments (semantic actions)** embedded in curly braces `{ ... }` directly inside the RHS of productions. It specifies *when* (during parsing) each action executes.

### 2. Why Runtime Environments Matter
When a high-level language allows **recursion**, **nested functions**, and **local variables**, a single static memory location per variable cannot work—every active recursive call needs its own copy of local variables and return address!
- The **Runtime Stack** holds an **Activation Record (Stack Frame)** for each currently active procedure call.
- When `A()` calls `B()`, `B`'s activation record is pushed onto the stack; when `B()` returns, it is popped.

### 3. Why Intermediate Code Generation (ICG)?
Suppose a compiler supports $M$ source languages (C, Rust, Python) and $N$ target architectures (x86-64, ARM64, RISC-V). Without an intermediate representation (IR), you would need $M \times N$ separate compilers!
With a clean, machine-independent **Intermediate Representation** (like **Three-Address Code** or **SSA**):
- You build $M$ front-ends (Source $\to$ IR) and $N$ back-ends (IR $\to$ Machine Code), requiring only $M + N$ components.
- Machine-independent optimizations (CSE, constant propagation, dead-code elimination) are written **once** on the IR.

---

## C. Complete Conceptual Coverage

### 1. Syntax-Directed Translation (`CS-CD-003`)

#### Synthesized vs. Inherited Attributes
For a node $N$ in an annotated parse tree:
1. **Synthesized Attribute**: Its value at node $N$ is computed **solely** from the attributes of $N$'s **children** (and $N$ itself).
   - *Intuition*: Information flows **bottom-up** (leaves $\to$ root).
   - *Terminals*: Terminals can have synthesized attributes (provided by the lexer, e.g., `digit.lexval`), but **never** inherited attributes.
2. **Inherited Attribute**: Its value at node $N$ is computed from the attributes of $N$'s **parent**, **$N$'s siblings**, and $N$ itself.
   - *Intuition*: Information flows **top-down** and/or **left-to-right** (e.g., passing a `type` from `int` down to a list of identifiers `a, b, c`, or passing an accumulator in left-recursion elimination).

#### Dependency Graphs & Evaluation Order
A **Dependency Graph** has a node for every attribute instance in a parse tree and a directed edge $b \to a$ if attribute $a$ depends on attribute $b$.
- If the dependency graph has **no cycles**, any **topological sort** gives a valid evaluation order.
- **Circular SDDs** (with cycles) cannot be evaluated.

#### S-Attributed Definitions
- **Definition**: An SDD is **S-attributed** if it uses **ONLY synthesized attributes**.
- **Evaluation**: Always acyclic; can be evaluated **bottom-up** in a single pass during **`LR` parsing**! Each grammar symbol on the `LR` parser stack carries its attribute value; when reducing $A \to X_1 X_2 \dots X_k$, the semantic action pops/reads the $k$ values from the stack and pushes $A$'s synthesized value.

#### L-Attributed Definitions
- **Definition**: An SDD is **L-attributed** if every attribute in every production $A \to X_1 X_2 \dots X_n$ is either:
  1. **Synthesized**, OR
  2. **Inherited** on $X_j$ ($1 \le j \le n$), and depends **ONLY** on:
     - Inherited attributes of the parent $A$, AND/OR
     - Attributes (synthesized or inherited) of **left siblings** $X_1, X_2, \dots, X_{j-1}$, AND/OR
     - Attributes of $X_j$ itself (provided there is no cycle within $X_j$).
- **Key Rule**: An inherited attribute on $X_j$ **MUST NOT** depend on any right sibling $X_{j+1}, \dots, X_n$ or on synthesized attributes of $A$!
- **Hierarchy**: Every **S-attributed** SDD is automatically **L-attributed** ($\text{S-attributed} \subsetneq \text{L-attributed}$).
- **Evaluation**: Can always be evaluated in a single **depth-first left-to-right traversal** of the parse tree (naturally matches **top-down `LL(1)` parsing**!).

#### Converting SDDs to SDTs & Left-Recursion Elimination
- For an **S-attributed** SDD, place `{ action }` at the **very end** (rightmost position) of each production RHS (postfix SDT).
- For an **L-attributed** SDD:
  - Compute inherited attribute of $X_j$ in an action placed **immediately before** $X_j$.
  - Compute synthesized attribute of $A$ in an action placed at the **end** of the production.
- **Eliminating Left Recursion in SDTs**: If $A \to A_1 Y \{A.a = g(A_1.a, Y.y)\} \mid X \{A.a = f(X.x)\}$ has only synthesized attributes, transform it using an inherited attribute $A'.i$ and synthesized attribute $A'.s$:
  $$A \to X \{A'.i = f(X.x)\} \; A' \{A.a = A'.s\}$$
  $$A' \to Y \{A'_1.i = g(A'.i, Y.y)\} \; A'_1 \{A'.s = A'_1.s\} \mid \varepsilon \{A'.s = A'.i\}$$

---

### 2. Runtime Environments (`CS-CD-004`)

#### Memory Layout of a Process
```
+---------------------------+ High Address
|  Stack (grows downward)   |  <-- Activation Records (local vars, return addr)
|            |              |
|            v              |
|         (free)            |
|            ^              |
|            |              |
|  Heap (grows upward)      |  <-- Dynamic allocation (malloc / new)
+---------------------------+
|  Static / Global Data     |  <-- Global & static variables
+---------------------------+
|  Code (Text) Segment      |  <-- Compiled machine instructions (read-only)
+---------------------------+ Low Address
```

#### Activation Record (Stack Frame) Fields
1. **Return Value**: Space for the callee to place its return value (or passed in a register).
2. **Actual Parameters**: Arguments passed by the caller.
3. **Control Link (Dynamic Link)**: Pointer to the activation record of the **caller** (restores the caller's frame pointer `FP` on return).
4. **Access Link (Static Link)**: Pointer to the activation record of the **lexically enclosing** procedure (used in languages with nested functions + static scoping, like Pascal, Ada, Python, GCC nested C).
5. **Saved Machine Status**: Return address (saved `PC`) and saved registers.
6. **Local Data**: Local variables of this invocation.
7. **Temporaries**: Intermediate expression values that didn't fit in registers.

#### Static (Lexical) Scoping vs. Dynamic Scoping
- **Static (Lexical) Scoping** (C, Java, Python, Pascal): A non-local variable reference `x` is resolved by looking at the **lexical nesting structure of the source code**—walk outward to the nearest enclosing block/function in the program text that declares `x`.
  - With nested functions, `Access Link` points to the most recent activation of the lexically enclosing function. If a variable is at nesting depth difference $\Delta d = d_{\text{use}} - d_{\text{decl}}$, follow $\Delta d$ access links!
- **Dynamic Scoping** (old Lisp, Bash, Tcl, Perl `local`): A non-local variable reference `x` is resolved by walking **backward along the runtime call stack (Control Links)** until an active frame containing a declaration of `x` is found.

#### Parameter Passing Mechanisms
Consider `f(arg)` where `x` is passed:
1. **Call-by-Value**: Evaluate `arg` once before the call and copy its **r-value** into the formal parameter's local slot. Changes to the formal parameter do **not** affect `x` (though if `x` is a pointer, `*p = ...` still mutates the pointee).
2. **Call-by-Reference**: Evaluate the **l-value (address)** of `arg` and pass the pointer. The formal parameter is a true **alias** for `arg`. If `arg` is an expression like `a + b`, either disallowed or a temporary address is passed.
3. **Call-by-Value-Result (Copy-In / Copy-Out)**: Copy `arg`'s value into the formal parameter on entry (**copy-in**), execute the body using the local copy, and copy the final value back to `arg`'s address on exit (**copy-out**).
   - *Subtlety*: Differs from Call-by-Reference when **aliasing** occurs (e.g., `f(x, x)` or accessing a global `x` inside `f(x)`), or when an exception/early abort skips copy-out!
4. **Call-by-Name** (Algol 60): Textually substitute the actual argument expression for every occurrence of the formal parameter in the callee (avoiding name capture via $\alpha$-renaming). Implemented at runtime using parameterless functions called **thunks**. The argument expression is **re-evaluated every time** the formal parameter is used!

---

### 3. Intermediate Code Generation (`CS-CD-005`)

#### Directed Acyclic Graphs (DAGs) for Expressions
A **DAG** for a basic block is like a syntax tree, except **identical subexpressions share the same node**.
- **Value-Number Method**: Maintain a hash table of `(op, left_node_id, right_node_id)`. Before creating a new node, check if `(op, l, r)` already exists; if so, reuse it!
- **Benefit**: Automatically detects **local common subexpressions** and reduces the number of generated 3AC instructions.

#### Three-Address Code (3AC)
Every instruction has **at most one operator** on the RHS and at most three addresses (operands): `x = y op z`, `x = op y`, `x = y`, `goto L`, `if x relop y goto L`, `param x`, `call p, n`, `x = y[i]`, `x = *y`.

**Three Standard Implementations of 3AC**:
1. **Quadruples**: Array of structs `(op, arg1, arg2, result)`.
   - *Pro*: Easy to **rearrange/move** instructions during optimization (instructions reference temporary names like `t1`, not instruction indices).
   - *Con*: Extra space for temporary names.
2. **Triples**: Array of structs `(op, arg1, arg2)`. The result is implicitly the **index** `(0), (1), (2), ...` of the instruction itself!
   - *Pro*: No temporary names needed.
   - *Con*: **Hard to move instructions** during optimization because moving instruction `(2)` breaks every later instruction that referenced `(2)`!
3. **Indirect Triples**: A list of **pointers** to triples (in execution order).
   - *Pro*: Combines space efficiency of triples with easy code movement (just reorder the pointer array, not the triples!).

#### Static Single Assignment (SSA) Form
**Definition**: An IR is in **SSA form** if **every variable is assigned (defined) at most once** in the program text, and every use is dominated by its unique definition.
- **Straight-line code**: Rename each redefinition: `x = 1; x = x + 2;` $\to$ `x1 = 1; x2 = x1 + 2;`.
- **Control-Flow Merge (Join) Points**: What if `x` is defined as `x1` in the `if`-branch and `x2` in the `else`-branch? After the `if-else`, which `x` should be used?
  - Insert a special pseudo-instruction called a **$\phi$-function (phi node)**: `x3 = phi(x1, x2)`, which evaluates to `x1` if control arrived from the `if`-branch and `x2` if from the `else`-branch.
- **Where are $\phi$-functions placed?** At the **Dominance Frontier** $DF(B)$ of each block $B$ that defines a variable!
- **Why SSA is so powerful**: Every variable has a **single definition**, making def-use chains explicit and trivializing constant propagation, dead-code elimination, and copy propagation.

---

## D. Mathematical Treatment

### 1. S-Attributed vs. L-Attributed Formal Conditions
Let production $p$ be $A \to X_1 X_2 \dots X_n$.
- **S-attributed**: $\forall$ attribute $a$ of $A$, $A.a = f(X_1.\text{synth}, \dots, X_n.\text{synth})$, and no symbol $X_j$ has any inherited attribute.
- **L-attributed**: For each $j \in \{1, \dots, n\}$ and each inherited attribute $X_j.i$:
  $$X_j.i = f(A.\text{inh}, \; X_1.\text{all}, \dots, X_{j-1}.\text{all}, \; X_j.\text{other})$$
  (with no intra-$X_j$ cycles).

**Common Mistake**: Thinking $A.s = f(X_1.s, X_2.s)$ violates L-attributedness because $A$ depends on $X_2$. False! The L-attributed restriction applies **only to inherited attributes** of RHS symbols $X_j$; synthesized attributes of the LHS $A$ can depend on **all** attributes of **all** children $X_1, \dots, X_n$!

### 2. Static Link Traversal Depth
If procedure $P$ at lexical nesting depth $d_P$ references variable $x$ declared in lexically enclosing procedure $Q$ at nesting depth $d_Q$ ($d_Q < d_P$):
$$\text{Number of Access Links to follow} = d_P - d_Q$$
Notice this depends **only** on static nesting depth, regardless of how many recursive calls sit on the runtime stack!

---

## E. Worked Examples

### Example 1 (Beginner): S-Attributed vs. L-Attributed Classification
**Problem**: Classify each SDD rule set:
1. $E \to E_1 + T \{E.\text{val} = E_1.\text{val} + T.\text{val}\}$
2. $T \to F T' \{T'.\text{inh} = F.\text{val}; \; T.\text{val} = T'.\text{syn}\}$
3. $A \to B C \{B.\text{inh} = C.\text{val}; \; A.\text{val} = B.\text{val}\}$

**Solution**:
1. **S-attributed** (and therefore also **L-attributed**): Uses only synthesized attributes.
2. **L-attributed, NOT S-attributed**: $T'.\text{inh}$ is an inherited attribute depending only on left sibling $F.\text{val}$.
3. **Neither S-attributed nor L-attributed**: $B.\text{inh}$ depends on **right sibling** $C.\text{val}$, violating the L-attributed condition.

### Example 2 (Intermediate): Static vs. Dynamic Scoping
**Problem**: What does the following pseudo-C program print under (a) Static Scoping and (b) Dynamic Scoping?
```c
int x = 5;
void g() {
    print(x);
}
void f() {
    int x = 10;
    g();
}
int main() {
    f();
    return 0;
}
```
**Solution**:
- **(a) Static Scoping**: `g()` is lexically enclosed in the global scope (not inside `f()`). Thus `x` in `g()` binds to global `x = 5`. Output: **`5`**.
- **(b) Dynamic Scoping**: Call stack at `g()` is `main() -> f() -> g()`. Walking backward along control links, `f()` has local `x = 10`. Output: **`10`**.

### Example 3 (GATE-Level): All 4 Parameter Passing Mechanisms
**Problem**: Trace the output of `print(x)` under Call-by-Value, Call-by-Reference, Call-by-Value-Result (copy-out left-to-right), and Call-by-Name:
```c
int x = 10;
void f(int a, int b) {
    a = a + 5;
    x = x + b;
}
int main() {
    f(x, x);
    print(x);
}
```
**Line-by-Line Trace** (verified with Python):
1. **Call-by-Value**: `a = 10`, `b = 10` (local copies). `a = 15` (local). `x = 10 + 10 = 20`. Output: **`20`**.
2. **Call-by-Reference**: `a`, `b`, and `x` all alias the same memory location!
   - `a = a + 5` $\implies$ `x` becomes `15` (so `a = b = x = 15`).
   - `x = x + b` $\implies$ `x = 15 + 15 = 30`. Output: **`30`**.
3. **Call-by-Value-Result** (copy-out left-to-right):
   - Copy-in: `a = 10`, `b = 10`.
   - Body: `a = 10 + 5 = 15`; `x = 10 + 10 = 20`.
   - Copy-out: First `x = a` (`x = 15`), then `x = b` (`x = 10`). Output: **`10`**.
4. **Call-by-Name**: Substitute `a -> x`, `b -> x` in `f`:
   - `x = x + 5` $\implies$ `x = 15`.
   - `x = x + x` $\implies$ `x = 30`. Output: **`30`**.

### Example 4 (Tricky): DAG Construction & Minimum 3AC Instructions
**Problem**: Construct the DAG for `x = (a + b) * (a + b + c)` and find the minimum number of 3AC instructions (assuming `a, b, c` are already in registers/variables).

**Solution**:
1. Nodes: leaves `a`, `b`, `c`.
2. `t1 = a + b` (internal node `+` with children `a, b`).
3. `t2 = t1 + c` (reuses `t1`! Node `+` with children `t1, c`).
4. `x = t1 * t2` (reuses `t1`! Node `*` with children `t1, t2`).
- Total DAG nodes = **6** (`a`, `b`, `c`, `+ (t1)`, `+ (t2)`, `* (x)`).
- Minimum 3AC instructions = **3** (`t1 = a + b`, `t2 = t1 + c`, `x = t1 * t2`).

---

## F. GATE Problem-Solving

1. **SDT Questions**:
   - Draw the **parse tree** first, then draw **dependency edges**. If an arrow goes from a **right sibling** to a **left sibling** (or from a child to a sibling's inherited attribute to the right? Wait: left-to-right sibling is OK for L-attributed, right-to-left sibling is NOT!), check carefully.
   - Remember: An `LR` parser can evaluate **S-attributed** SDDs directly; an `LL` parser can evaluate **L-attributed** SDDs directly.
2. **Parameter Passing Questions**:
   - **Jensen's Device** (`sum(i, n, expr)` where `expr` depends on `i`): Classic hallmark of **Call-by-Name**!
   - **Aliasing `f(x, x)` or `f(i, a[i])`**: Always separates Call-by-Reference from Call-by-Value-Result and Call-by-Name!
   - For `f(i, a[i])` where `f(x, y) { x++; y++; }`: In Call-by-Reference, `y` is bound to `a[old_i]` on entry; in Call-by-Name, `y` becomes `a[i]` and re-evaluates `i` *after* `x++`, so it increments `a[new_i]`!
3. **3AC / DAG / SSA**:
   - **Triples vs Quadruples**: If a question asks *"Which representation is best suited for code motion/reordering?"*, answer **Quadruples** or **Indirect Triples** (never Triples!).
   - **SSA**: Count $\phi$-nodes by checking every join block where at least two incoming paths carry different versions of a variable.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1 (ORIGINAL PRACTICE — MCQ, 1 Mark)
Which of the following statements is **FALSE**?
- (A) Every S-attributed SDD is also L-attributed.
- (B) In an L-attributed SDD, a synthesized attribute of the LHS non-terminal may depend on inherited attributes of its RHS children.
- (C) In an L-attributed SDD, an inherited attribute of a RHS symbol $X_j$ may depend on a synthesized attribute of $X_{j+1}$.
- (D) Every terminal symbol can have synthesized attributes but not inherited attributes.

<details>
<summary><b>Solution</b></summary>

**Answer: (C)**
- **(C) is FALSE**: In an L-attributed SDD, inherited attributes of $X_j$ can only depend on the parent's inherited attributes and **left** siblings $X_1, \dots, X_{j-1}$, never right siblings $X_{j+1}$.
- (A), (B), (D) are all true by definition.

</details>

### Q2 (ORIGINAL PRACTICE — NAT, 2 Marks)
Consider the following C-like program using **Call-by-Name** parameter passing:
```c
int sum(int i, int n, int term) {
    int total = 0;
    for (i = 1; i <= n; i = i + 1) {
        total = total + term;
    }
    return total;
}
int main() {
    int k = 0;
    print(sum(k, 4, k * k));
}
```
What integer value is printed?

<details>
<summary><b>Solution</b></summary>

**Answer: `30`**
- Under Call-by-Name (Jensen's Device), `i` is substituted by `k` and `term` is substituted by `k * k`.
- The loop runs `k = 1, 2, 3, 4` and re-evaluates `k * k` each iteration:
  $$1^2 + 2^2 + 3^2 + 4^2 = 1 + 4 + 9 + 16 = 30.$$
- *Trap*: Under Call-by-Value, `term` would be evaluated once before the call as `0 * 0 = 0`, giving `0`.

</details>

### Q3 (ORIGINAL PRACTICE — MCQ, 2 Marks)
Consider the program with nested procedures and **static scoping**:
```text
program P:
  var x = 1;
  procedure A():
    var x = 2;
    procedure B():
      print(x);
    procedure C():
      var x = 3;
      B();
    C();
  A();
```
When `B()` executes `print(x)`, how many **access links** does `B` follow to find `x`, and what value is printed?
- (A) 1 access link; prints `2`
- (B) 1 access link; prints `3`
- (C) 2 access links; prints `1`
- (D) 0 access links; prints `2`

<details>
<summary><b>Solution</b></summary>

**Answer: (A)**
- `B` is lexically nested directly inside `A` ($d_B - d_A = 1$). `C` is a sibling of `B`, not an ancestor!
- Thus `B`'s access link points to `A`'s activation record, where `x = 2`. It follows **1** access link and prints **`2`**.
- *Distractor (B)* confuses static link with dynamic link (`C` called `B`, so dynamic scoping would print `3`).

</details>

### Q4 (ORIGINAL PRACTICE — MSQ, 2 Marks)
Which of the following statements about intermediate code representations are **TRUE**?
- (A) In Triples representation, moving an instruction during optimization requires updating references in subsequent instructions.
- (B) Indirect Triples allow code reordering without modifying the triples themselves.
- (C) In SSA form, every variable is assigned at most once statically in the IR.
- (D) A DAG for a basic block can contain cycles if the basic block has self-assignments like `x = x + 1`.

<details>
<summary><b>Solution</b></summary>

**Answer: (A), (B), (C)**
- **(A), (B), (C) are TRUE**.
- **(D) is FALSE**: A DAG (**Directed Acyclic Graph**) is acyclic by definition! For `x = x + 1`, the leaf node represents the initial value `x_0`, and the `+` node represents the new value `x_1`, with no cycle.

</details>

### Q5 (ORIGINAL PRACTICE — NAT, 2 Marks)
Consider the basic block:
```text
t1 = a + b
t2 = c + d
t3 = a + b
t4 = t1 * t2
t5 = t3 * t2
```
How many **nodes** (including leaf nodes for `a, b, c, d`) are in the DAG for this basic block?

<details>
<summary><b>Solution</b></summary>

**Answer: `7`**
- 4 leaf nodes: `a`, `b`, `c`, `d`.
- `t1 = a + b`: 1 node (`+` over `a, b`). `t3 = a + b` reuses this exact same node!
- `t2 = c + d`: 1 node (`+` over `c, d`).
- `t4 = t1 * t2`: 1 node (`*` over `t1, t2`). `t5 = t3 * t2` has the exact same children `(t1, t2)` and operator `*`, so it reuses this node!
- Total nodes = $4 + 1 + 1 + 1 = 7$.

</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q37` | CS 2024 | MCQ (2M) | Syntax-Directed Definition (SDD) Evaluation | `A` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q39` | CS 2024 | MCQ (2M) | Basic Blocks Identification in 3-Address Code | `D` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q52` | CS 2025 | NAT (2M) | Basic Blocks in 3-Address Code | `6 to 6` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q34` | CS 2026 | NAT (1M) | Variable Shadowing & Block Scope in C | `9 to 9` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q53` | CS 2026 | MSQ (2M) | S-Attributed vs L-Attributed Syntax-Directed Definitions | `A;B;D` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
1. **SDT**:
   - **S-attributed**: Synthesized only $\implies$ bottom-up (`LR` stack).
   - **L-attributed**: Synthesized + inherited from parent or **left** siblings only $\implies$ top-down (`LL` DFS).
2. **Activation Record**: Return value, Actual params, Control link (dynamic = caller), Access link (static = lexical parent), Saved status, Locals, Temps.
3. **Scoping**: Static = lexical nesting ($\Delta d$ access links); Dynamic = runtime call stack (control links).
4. **Parameter Passing**:
   - **Value**: Copy r-value.
   - **Reference**: Alias via l-value.
   - **Value-Result**: Copy-in, execute locally, copy-out on return.
   - **Name**: Textual substitution (thunks); re-evaluates on every use.
5. **ICG**:
   - **Quadruples**: `(op, arg1, arg2, res)` — easy code motion.
   - **Triples**: `(op, arg1, arg2)` — index-based, hard code motion.
   - **Indirect Triples**: Pointer list + triples — compact & easy code motion.
   - **DAG**: Shares common subexpressions; always acyclic.
   - **SSA**: Static single assignment; $\phi$-functions at join points (dominance frontiers).

### Quick Recall Questions
1. *Can an L-attributed SDD be evaluated bottom-up?* — Yes, if rewritten with marker non-terminals (for `LL` grammars, always; for general `LR` grammars, not always in one pass without rewriting).
2. *Which link is used to implement recursion?* — **Control link (Dynamic link)**, to return to the previous activation frame.
3. *Why does SSA need $\phi$-functions?* — To merge different static versions of a variable arriving along distinct incoming control-flow edges at a join block.

---

## J. Mastery Test (15 Minutes, 10 Marks)

*Marking: Q1–Q2 (1 mark each, $-1/3$ for wrong MCQ); Q3–Q6 (2 marks each, $-2/3$ for wrong MCQ; 0 negative for NAT/MSQ). Target: $\ge 8/10$ without notes.*

1. **(1 Mark, MCQ)** Which of the following is NOT stored in an Activation Record?
   - (A) Control Link
   - (B) Local variables
   - (C) Global variables
   - (D) Return address

2. **(1 Mark, NAT)** Suppose `x = 5` globally. Procedure `f(a)` does `{ a = a + 2; x = x + a; }`. If `f(x)` is called using **Call-by-Value-Result**, what is the value of `x` immediately after `f(x)` returns?

3. **(2 Marks, MCQ)** Consider the SDD:
   - $S \to A B \quad \{ A.\text{in} = 1; \; B.\text{in} = A.\text{syn}; \; S.\text{syn} = B.\text{syn} \}$
   - $A \to a \quad \{ A.\text{syn} = A.\text{in} + 1 \}$
   - $B \to b \quad \{ B.\text{syn} = B.\text{in} + 2 \}$
   This SDD is:
   - (A) S-attributed only
   - (B) L-attributed but not S-attributed
   - (C) Neither S-attributed nor L-attributed
   - (D) Circular (cannot be evaluated)

4. **(2 Marks, MSQ)** Which of the following statements are TRUE?
   - (A) In Quadruples, moving an instruction to another location in a basic block does not break references to its result temporary.
   - (B) Static scoping requires Access Links (or Displays) when nested procedures can access non-local variables.
   - (C) Call-by-Reference and Call-by-Value-Result always produce the exact same output for every program.
   - (D) Converting a CFG to SSA form may require inserting $\phi$-functions at join nodes.

5. **(2 Marks, NAT)** In the following 3AC code, how many **variables** (including temporaries) are assigned **more than once** (violating SSA)?
   ```text
   t1 = a + b
   x = t1 * 2
   if x > 10 goto L1
   x = x + 1
   L1: y = x + t1
   ```

6. **(2 Marks, MCQ)** For `int i = 1; int a[3] = {10, 20, 30}; void p(int x, int y) { x = x + 1; y = y + 5; }`, if `p(i, a[i])` is called using **Call-by-Name**, what is the resulting array `a`?
   - (A) `{10, 25, 30}`
   - (B) `{10, 20, 35}`
   - (C) `{15, 20, 30}`
   - (D) `{10, 20, 30}`

<details>
<summary><b>Mastery Test Answer Key & Step-by-Step Solutions</b></summary>

1. **(C)** Global variables are stored in the Static/Global Data segment, not in activation records on the stack.
2. **`7`** — Copy-in: `a = 5`. Body: `a = 7`; `x = 5 + 7 = 12`. Copy-out: `x = a = 7` (overwrites `12`!).
3. **(B)** `A.in` uses a constant `1`; `B.in` uses left sibling `A.syn`; `S.syn` uses `B.syn`. Uses inherited attributes $\implies$ not S-attributed, but satisfies L-attributed.
4. **(A), (B), (D)** — (C) is false when aliasing occurs (e.g., `f(x, x)` or global `x` modified inside `f(x)`).
5. **`1`** — Only `x` is assigned twice (`x = t1 * 2` and `x = x + 1`). `t1` and `y` are each assigned once.
6. **(B)** Under Call-by-Name, `p(i, a[i])` executes `i = i + 1` (`i` becomes `2`), then `a[i] = a[i] + 5`, which modifies `a[2]` from `30` to `35`!

</details>
