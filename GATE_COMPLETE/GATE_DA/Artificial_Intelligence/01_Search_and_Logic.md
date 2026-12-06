# Search and Logic (AI)

- **Syllabus IDs**: `DA-AI-001`, `DA-AI-002`
- **Paper(s)**: DA (Data Science and Artificial Intelligence); related to CS (`CS-EM-DM-001`)
- **Sources**: `SRC-002` (GATE 2027 DA Official Syllabus)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> *"Search: informed, uninformed, adversarial; logic, propositional, predicate;"*

### Unique Syllabus IDs
- **`DA-AI-001`**: Search: Uninformed (BFS, DFS, UCS, IDS), Informed (Greedy Best-First, $A^*$, Heuristics: admissibility & consistency) & Adversarial (Minimax, Alpha-Beta Pruning)
- **`DA-AI-002`**: Propositional & Predicate Logic, Resolution & Unification (including CNF conversion & Skolemization)

### Prerequisites
- **`DA-PDA-005`**: Graph Algorithms & Data Structures (trees, graphs, queues, stacks, priority queues/heaps, Dijkstra's shortest path)
- **`CS-EM-DM-001`**: Discrete Mathematics — Propositional & Predicate Logic (truth tables, logical equivalences, quantifiers)

### Related CS/DA Topics
- **CS vs. DA Distinction**:
  - In **GATE CS (`CS-EM-DM-001`)**, logic is tested primarily for *formal validity, tautology/satisfiability checking, quantifier negation, and natural deduction/equivalence proofs*.
  - In **GATE DA (`DA-AI-001`, `DA-AI-002`)**, the emphasis is on *automated reasoning and problem-solving*: state-space search algorithms, heuristic properties (admissibility, consistency, dominance), game-tree pruning ($\alpha$-$\beta$), and automated theorem proving via **CNF conversion, Skolemization, Unification (MGU), and Resolution refutation**.

---

## B. Fundamentals

### 1. What is Problem-Solving by Search?
An intelligent **agent** often faces problems where the sequence of actions needed to reach a goal is not known in advance. **Search** is the systematic process of exploring possible sequences of actions in an abstract representation of the world called a **state space**.

A **search problem** is formally defined as a 5-tuple:
1. **Initial State ($s_0$)**: Where the agent starts.
2. **Actions ($\text{Actions}(s)$)**: The set of legal moves available in state $s$.
3. **Transition Model ($\text{Result}(s, a)$)**: Returns the new state $s'$ reached by applying action $a$ in state $s$.
4. **Goal Test ($\text{IsGoal}(s)$)**: Determines whether a given state $s$ is a goal state.
5. **Path Cost ($c(s, a, s')$)**: The numerical step cost (assumed $\ge 0$, and strictly $> 0$ or $\ge \epsilon > 0$ for infinite-graph completeness) of taking action $a$ from $s$ to $s'$.

#### State vs. Search Tree Node (Crucial Distinction!)
- A **state** represents a physical configuration of the world (e.g., being in city *Arad*, or a specific 8-puzzle board).
- A **node** is a data structure in the search tree containing:
  - `node.STATE`: the state it corresponds to,
  - `node.PARENT`: pointer to the parent node that generated it,
  - `node.ACTION`: the action applied to the parent to reach this node,
  - `node.PATH-COST` ($g(n)$): the total cost from $s_0$ to this node along this specific path.
Two different nodes can contain the **same state** if reached via different paths!

#### Search Complexity Parameters
- $b$: **Branching factor** (maximum number of successors of any node).
- $d$: **Depth** of the shallowest goal node (in number of steps).
- $m$: **Maximum depth** of the state space (may be $\infty$ if cycles exist).
- $C^*$: **Cost of the optimal path** from start to goal.
- $\epsilon$: **Minimum step cost** ($\epsilon > 0$).

#### Evaluation Criteria for Search Algorithms
1. **Completeness**: Is the algorithm guaranteed to find a solution if at least one exists?
2. **Optimality**: Is the algorithm guaranteed to find the **lowest-cost** (optimal) solution?
3. **Time Complexity**: How many nodes are generated/expanded in the worst case?
4. **Space Complexity**: How many nodes must be stored in memory in the worst case?

---

### 2. Why Logic Exists in AI
Search algorithms find *action sequences* in explicit/implicit state spaces, but many AI tasks require **declarative knowledge representation** (stating facts and rules about the world) and **automated inference** (deriving new facts from known ones).

- **Syntax**: Defines which sentences are well-formed (grammatically legal).
- **Semantics**: Defines the *meaning* (truth value) of a sentence in a **model** (an assignment of truth values in propositional logic, or a domain + interpretation in first-order logic).
- **Entailment ($\text{KB} \models \alpha$)**: Sentence $\alpha$ is *entailed* by knowledge base $\text{KB}$ iff in **every** model where $\text{KB}$ is true, $\alpha$ is also true ($M(\text{KB}) \subseteq M(\alpha)$).
- **Inference ($\text{KB} \vdash_i \alpha$)**: Algorithm $i$ derives $\alpha$ syntactically from $\text{KB}$.
  - **Soundness**: Every derived sentence is entailed ($\text{KB} \vdash_i \alpha \implies \text{KB} \models \alpha$). Soundness prevents hallucinating false conclusions.
  - **Completeness**: Every entailed sentence can be derived ($\text{KB} \models \alpha \implies \text{KB} \vdash_i \alpha$).

---

## C. Complete Conceptual Coverage

### Part I: Uninformed (Blind) Search
Uninformed search strategies have **no domain-specific knowledge** about how close a state is to the goal; they can only distinguish a goal state from a non-goal state.

#### Tree Search vs. Graph Search
- **Tree Search**: Does not remember previously visited states. Can get stuck in infinite loops on graphs with cycles.
- **Graph Search**: Maintains an **Explored (Closed) Set** of already-expanded states (or states in the frontier) to avoid redundant work and cycles.

#### 1. Breadth-First Search (BFS)
- **Data Structure**: **FIFO Queue** for the frontier. Expands the shallowest unexpanded node first.
- **Completeness**: Yes (if $b$ is finite and $d$ is finite).
- **Optimality**: Yes **only if all step costs are identical** (e.g., unit step cost $c = 1$). Fails optimality on general weighted graphs!
- **Complexity**: Time $O(b^d)$, Space $O(b^d)$ (stores the entire frontier in memory—space is the main bottleneck).

#### 2. Uniform-Cost Search (UCS)
- **Data Structure**: **Min-Priority Queue** ordered by path cost $g(n)$. (Equivalent to Dijkstra's algorithm on an implicit graph).
- **Key Subtlety**: Goal test is applied **when a node is popped for expansion**, NOT when it is generated! Why? Because the first path generated to a goal might be suboptimal; another cheaper path might still be in the priority queue.
- **Completeness**: Yes, provided every step cost $c(s, a, s') \ge \epsilon > 0$ (prevents infinite zero-cost loops).
- **Optimality**: Yes (for non-negative step costs).
- **Complexity**: Time and Space $O\big(b^{1 + \lfloor C^* / \epsilon \rfloor}\big)$.

#### 3. Depth-First Search (DFS)
- **Data Structure**: **LIFO Stack** (or recursion). Expands the deepest unexpanded node first.
- **Completeness**:
  - Tree Search: **No** (can get trapped in infinite paths or cycles).
  - Graph Search: **Yes** only if the state space is **finite**.
- **Optimality**: **No** (returns the *first* goal found, which may be deep and high-cost).
- **Complexity**: Time $O(b^m)$, Space $O(bm)$ (linear in maximum depth—huge memory advantage over BFS).

#### 4. Depth-Limited Search (DLS) & Iterative Deepening DFS (IDS)
- **DLS**: DFS with a cutoff depth limit $\ell$. Incomplete if $d > \ell$; non-optimal. Time $O(b^\ell)$, Space $O(b\ell)$.
- **IDS**: Runs DLS repeatedly with $\ell = 0, 1, 2, \dots$ until a goal is found.
  - Combines the **completeness and unit-cost optimality of BFS** with the **linear space $O(bd)$ of DFS**!
  - **Is re-expanding upper levels wasteful?** No! Most nodes in a tree are at the bottom level; the overhead factor is only $\frac{b}{b-1}$ (for $b=10$, only ~11% extra nodes).
  - **Time**: $O(b^d)$, **Space**: $O(bd)$.

#### 5. Bidirectional Search
- Runs two simultaneous BFS searches: one forward from $s_0$ and one backward from $G$, stopping when frontiers intersect.
- **Time & Space**: $O(b^{d/2})$ (dramatic speedup, since $b^{d/2} + b^{d/2} \ll b^d$). Requires knowing the goal state explicitly and having reversible actions.

---

### Part II: Informed (Heuristic) Search
Informed search uses a **heuristic function** $h(n)$ estimating the cheapest cost from node $n$'s state to a goal state. (By definition, $h(G) = 0$ for any goal state $G$).

#### 1. Greedy Best-First Search
- **Evaluation Function**: $f(n) = h(n)$ (expands the node that *appears* closest to the goal).
- **Completeness**: No in tree search (loops); Yes in finite graph search.
- **Optimality**: **No** (can be misled down a locally promising but globally expensive path).
- **Complexity**: Time & Space $O(b^m)$ worst case, though a good heuristic helps significantly.

#### 2. $A^*$ Search
- **Evaluation Function**:
  $$f(n) = g(n) + h(n)$$
  where $g(n)$ is the exact cost from start to $n$, and $h(n)$ is the estimated cost from $n$ to the goal. Thus $f(n)$ is the **estimated total cost of the cheapest solution passing through $n$**.

#### Admissibility vs. Consistency (Monotonicity)
1. **Admissibility**: A heuristic $h$ is **admissible** iff for every node $n$:
   $$0 \le h(n) \le h^*(n)$$
   where $h^*(n)$ is the *true* minimum cost from $n$ to a goal. That is, an admissible heuristic **never overestimates** the true remaining cost (it is optimistic).
   - **Result**: $A^*$ **Tree Search** is **optimal** if $h$ is admissible.

2. **Consistency (Monotonicity)**: A heuristic $h$ is **consistent** iff for every node $n$ and every successor $n'$ generated by action $a$:
   $$h(n) \le c(n, a, n') + h(n')$$
   (the **triangle inequality**) and $h(G) = 0$ for every goal $G$.
   - **Result 1**: Every consistent heuristic is admissible (proven in Section D). The converse is **FALSE** (an admissible heuristic need not be consistent).
   - **Result 2**: If $h$ is consistent, $f(n)$ is **non-decreasing** along any path: $f(n') \ge f(n)$.
   - **Result 3**: Whenever $A^*$ **Graph Search** selects a node $n$ for expansion, the optimal path to $n$ has *already* been found! Thus $A^*$ Graph Search (with a closed set and **no re-opening**) is **complete and optimal** if $h$ is consistent.

> [!WARNING]
> **Critical Edge Case**: If $h$ is admissible but **inconsistent**, standard $A^*$ Graph Search (which discards states already in `Closed`) can return a **suboptimal** path! To preserve optimality with an inconsistent admissible heuristic, Graph Search must allow **re-opening** a closed node if a strictly cheaper $g$-path to it is found.

#### Heuristic Dominance & Design
- If $h_1$ and $h_2$ are both admissible and $h_2(n) \ge h_1(n)$ for all $n$, then **$h_2$ dominates $h_1$**.
- A dominating heuristic never expands more nodes (excluding tie-breaking) than the dominated one, so **larger admissible heuristics are better**.
- If $h_1, h_2$ are admissible (or consistent), then $h(n) = \max(h_1(n), h_2(n))$ is also admissible (or consistent) and dominates both!
- **Relaxed Problems**: Dropping constraints from the original problem yields an admissible heuristic (e.g., in the 8-puzzle: $h_1 =$ misplaced tiles, $h_2 =$ Manhattan distance; $h_2 \ge h_1$, both are consistent).

---

### Part III: Adversarial Search (Games)
In multi-agent **zero-sum, deterministic, two-player, turn-taking, perfect-information** games:
- **MAX** tries to maximize the terminal utility value.
- **MIN** tries to minimize the terminal utility value.

#### 1. Minimax Algorithm
```text
function MINIMAX(state) -> utility
    if TERMINAL-TEST(state) then return UTILITY(state)
    if PLAYER(state) == MAX then
        v = -inf
        for a in ACTIONS(state):
            v = max(v, MINIMAX(RESULT(state, a)))
        return v
    else (PLAYER(state) == MIN)
        v = +inf
        for a in ACTIONS(state):
            v = min(v, MINIMAX(RESULT(state, a)))
        return v
```
- **Completeness**: Yes (if tree is finite).
- **Optimality**: Yes (against an optimal opponent).
- **Complexity**: Time $O(b^m)$, Space $O(bm)$ (DFS traversal).

#### 2. Alpha-Beta ($\alpha$-$\beta$) Pruning
Minimax evaluates every leaf, even when a branch cannot possibly influence the root decision. Alpha-Beta pruning tracks two bounds along the current path from the root:
- $\alpha$: the **highest** value (best choice) found so far for **MAX** along the path to the root (initially $-\infty$).
- $\beta$: the **lowest** value (best choice) found so far for **MIN** along the path to the root (initially $+\infty$).

**Pruning Rule (Cutoff)**:
- At a **MAX** node: update $v = \max(v, \text{child})$. If $v \ge \beta$ (equivalently $\alpha \ge \beta$ after $\alpha = \max(\alpha, v)$), **prune** all remaining children ($\beta$-cutoff: MIN ancestor already has a better/lower option $\beta$).
- At a **MIN** node: update $v = \min(v, \text{child})$. If $v \le \alpha$ (equivalently $\alpha \ge \beta$ after $\beta = \min(\beta, v)$), **prune** all remaining children ($\alpha$-cutoff: MAX ancestor already has a better/higher option $\alpha$).

```text
function ALPHA-BETA(state, alpha, beta) -> utility
    if TERMINAL-TEST(state) then return UTILITY(state)
    if PLAYER(state) == MAX then
        v = -inf
        for a in ACTIONS(state):
            v = max(v, ALPHA-BETA(RESULT(state, a), alpha, beta))
            alpha = max(alpha, v)
            if alpha >= beta:
                break  // beta-cutoff: prune remaining children
        return v
    else
        v = +inf
        for a in ACTIONS(state):
            v = min(v, ALPHA-BETA(RESULT(state, a), alpha, beta))
            beta = min(beta, v)
            if alpha >= beta:
                break  // alpha-cutoff: prune remaining children
        return v
```
- **Exactness**: Returns the **exact same** minimax value as full Minimax!
- **Complexity**:
  - **Worst-case** (poor move ordering): $O(b^m)$ (no pruning).
  - **Best-case** (optimal move ordering—best moves examined first): $O(b^{m/2})$ (doubles the searchable depth for the same time budget!).

---

### Part IV: Propositional Logic & Resolution

#### Key Concepts
- **Literal**: An atomic proposition $P$ (positive literal) or its negation $\neg P$ (negative literal).
- **Clause**: A disjunction of literals, e.g., $(P \lor \neg Q \lor R)$.
- **Conjunctive Normal Form (CNF)**: A conjunction of clauses: $C_1 \land C_2 \land \dots \land C_k$. Every propositional sentence can be converted to an equivalent CNF.
- **Horn Clause**: A clause with **at most one** positive literal. (Definite clause: *exactly one* positive literal, e.g., $\neg A \lor \neg B \lor C \equiv (A \land B) \to C$).

#### Propositional Resolution Rule
Given two clauses containing **complementary literals** $L$ and $\neg L$:
$$\frac{A_1 \lor \dots \lor A_m \lor L, \qquad B_1 \lor \dots \lor B_n \lor \neg L}{A_1 \lor \dots \lor A_m \lor B_1 \lor \dots \lor B_n}$$
- **Unit Resolution**: One of the clauses is a single literal.
- **Resolution Refutation** (to prove $\text{KB} \models \alpha$):
  1. Negate the goal: add $\neg \alpha$ to $\text{KB}$.
  2. Convert $\text{KB} \land \neg \alpha$ into **CNF** (a set of clauses).
  3. Repeatedly apply the resolution rule to pairs of clauses to derive new clauses.
  4. If the **empty clause ($\square$)** is derived (resolving $P$ and $\neg P$), a contradiction is reached, proving $\text{KB} \models \alpha$!
- **Note**: Resolving **two** pairs of complementary literals at once (e.g., $P \lor Q$ and $\neg P \lor \neg Q$) is **INVALID**! Resolve only **one** pair of complementary literals per step (yielding $Q \lor \neg Q$, a tautology).

---

### Part V: Predicate (First-Order) Logic, Skolemization & Unification

First-Order Logic (FOL) extends propositional logic with **objects**, **predicates** (relations), **functions**, and **quantifiers** ($\forall$ universal, $\exists$ existential).

#### 1. Converting FOL to CNF (6-Step Algorithm)
To apply FOL resolution, every sentence in $\text{KB} \land \neg \alpha$ must be converted to CNF:
1. **Eliminate implications & biconditionals**:
   - $A \leftrightarrow B \;\equiv\; (A \to B) \land (B \to A)$
   - $A \to B \;\equiv\; \neg A \lor B$
2. **Move $\neg$ inward** (using De Morgan's & quantifier negation):
   - $\neg(A \land B) \equiv \neg A \lor \neg B$, $\quad \neg(A \lor B) \equiv \neg A \land \neg B$
   - $\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)$, $\quad \neg \exists x\, P(x) \equiv \forall x\, \neg P(x)$
3. **Standardize variables apart**: Rename bound variables so every quantifier uses a unique variable name (e.g., $\forall x\, P(x) \land \exists x\, Q(x) \longrightarrow \forall x\, P(x) \land \exists y\, Q(y)$).
4. **Skolemization** (eliminate $\exists$):
   - If $\exists y$ is **not** inside the scope of any $\forall$, replace $y$ with a fresh **Skolem constant** $c$ (e.g., $\exists y\, P(y) \longrightarrow P(c)$).
   - If $\exists y$ **is** inside the scope of universal quantifiers $\forall x_1, \dots, \forall x_k$, replace $y$ with a fresh **Skolem function** $f(x_1, \dots, x_k)$ of *all enclosing universal variables*!
     - Example: $\forall x\, \exists y\, \text{Loves}(x, y) \longrightarrow \forall x\, \text{Loves}(x, f(x))$.
     - Counterexample: $\exists y\, \forall x\, \text{Loves}(x, y) \longrightarrow \forall x\, \text{Loves}(x, c)$ (here $y$ does NOT depend on $x$).
   - *Note*: Skolemization does not preserve logical equivalence, but it preserves **satisfiability** (equisatisfiability), which is all refutation needs!
5. **Drop universal quantifiers**: Since all remaining variables are universally quantified, omit $\forall$.
6. **Distribute $\lor$ over $\land$**: Apply $(A \land B) \lor C \equiv (A \lor C) \land (B \lor C)$ to obtain a conjunction of clauses. (Rename variables in separate clauses so no two clauses share a variable name).

#### 2. Unification & Most General Unifier (MGU)
**Unification** finds a substitution $\theta = \{v_1 / t_1, v_2 / t_2, \dots\}$ (meaning variable $v_i$ is replaced by term $t_i$) that makes two expressions $p$ and $q$ identical: $p\theta = q\theta$.
- **Most General Unifier (MGU)**: A unifier $\theta$ is the MGU if *every* other unifier $\sigma$ can be obtained by composing $\theta$ with another substitution ($\sigma = \theta \circ \gamma$).
- **Occurs Check**: A variable $x$ **cannot** be unified with a term $t$ that contains $x$ (e.g., $x$ and $f(x)$ do NOT unify, because any finite substitution would make $f(x)$ strictly deeper than $x$).
- **Standardize Apart**: Before unifying literals from two clauses, ensure they share no variable names.

#### 3. FOL Resolution Rule
Given two clauses $C_1$ and $C_2$ (standardized apart) with literals $l_1 \in C_1$ and $l_2 \in C_2$ such that $\theta = \text{UNIFY}(l_1, \neg l_2)$ exists:
$$\frac{C_1, \qquad C_2}{((C_1 - \{l_1\}) \cup (C_2 - \{l_2\}))\theta}$$
*(Note: **Factoring**—unifying two literals of the same sign within a single clause—is also needed for full FOL completeness, e.g., $P(x) \lor P(y) \to P(x)$ via $\{y/x\}$).*

---

## D. Mathematical Treatment

### 1. Proof: Consistency Implies Admissibility
**Theorem**: If $h$ is consistent ($h(n) \le c(n, a, n') + h(n')$ for all edges $(n, a, n')$, and $h(G) = 0$ for goal $G$), then $h$ is admissible ($h(n) \le h^*(n)$ for all $n$).

**Proof (by induction on the number of steps $k$ on an optimal path from $n$ to a goal $G$)**:
- **Base case ($k = 0$)**: $n = G$. Then $h(G) = 0 = h^*(G)$. Holds.
- **Inductive step**: Assume $h(n') \le h^*(n')$ for all nodes $n'$ at distance $k-1$ steps along an optimal path to $G$. Let $n$ have an optimal path of $k$ steps whose first action $a$ leads to $n'$. Then $h^*(n) = c(n, a, n') + h^*(n')$. By consistency and the inductive hypothesis:
  $$h(n) \le c(n, a, n') + h(n') \le c(n, a, n') + h^*(n') = h^*(n). \quad \blacksquare$$

### 2. Proof: $f(n)$ is Non-Decreasing Along Paths When $h$ is Consistent
Let $n'$ be a child of $n$ via action $a$. Then $g(n') = g(n) + c(n, a, n')$.
$$f(n') = g(n') + h(n') = g(n) + c(n, a, n') + h(n') \ge g(n) + h(n) = f(n)$$
where the inequality follows directly from consistency $c(n, a, n') + h(n') \ge h(n)$. $\blacksquare$

### 3. Proof: Optimality of $A^*$ Tree Search (with Admissible $h$)
Suppose $A^*$ selects a suboptimal goal $G_2$ for expansion, where $g(G_2) > C^*$ (optimal cost). Since $h(G_2) = 0$, $f(G_2) = g(G_2) > C^*$.
Meanwhile, because an optimal path from $s_0$ to an optimal goal $G^*$ exists, there must be some node $n$ currently on the frontier that lies on this optimal path. Since $h$ is admissible:
$$f(n) = g(n) + h(n) = g^*(n) + h(n) \le g^*(n) + h^*(n) = C^* < f(G_2).$$
Therefore $f(n) < f(G_2)$, so $A^*$ would have selected $n$ before $G_2$—contradiction! $\blacksquare$

### 4. IDS Overhead Derivation
In a tree of branching factor $b$ and goal depth $d$, BFS generates $N_{\text{BFS}} = b + b^2 + \dots + b^d$ nodes.
IDS generates nodes at depth 1 ($d$ times), depth 2 ($d-1$ times), ..., depth $d$ (1 time):
$$N_{\text{IDS}} = d b^1 + (d-1)b^2 + \dots + 1\cdot b^d.$$
For large $b$ and $d$, the ratio is:
$$\frac{N_{\text{IDS}}}{b^d} \approx 1 + \frac{2}{b} + \frac{3}{b^2} + \dots = \frac{1}{(1 - 1/b)^2} = \left(\frac{b}{b-1}\right)^2, \quad \text{and } \frac{N_{\text{IDS}}}{N_{\text{BFS}}} \approx \frac{b}{b-1}.$$
For $b = 10, d = 5$: $N_{\text{BFS}} = 111{,}110$ vs $N_{\text{IDS}} = 123{,}450$ (only ~11.1% overhead!).

### 5. Common Mistakes to Avoid
1. **UCS/A* Goal Test Timing**: Testing the goal at *generation* time instead of *expansion* (pop) time breaks optimality.
2. **Alpha-Beta Cutoff Condition**: Pruning only when $\alpha > \beta$ instead of $\alpha \ge \beta$ misses valid prunings (when $\alpha = \beta$, the remaining branch cannot strictly improve the parent's choice).
3. **Skolemization Dependency**: Using a Skolem constant $c$ inside $\forall x \exists y$ instead of $f(x)$, or vice versa.
4. **Resolving Two Literal Pairs Simultaneously**: Resolving $(P \lor Q)$ and $(\neg P \lor \neg Q)$ to $\square$ is a classic fallacy; they resolve to $(Q \lor \neg Q)$ or $(P \lor \neg P)$, which are tautologies!

---

## E. Worked Examples

### Example 1 (Beginner): BFS vs. UCS on a Weighted Graph
Consider graph with start $S$, goal $G$, edges: $S \xrightarrow{1} A \xrightarrow{10} G$, and $S \xrightarrow{3} B \xrightarrow{2} G$.
- **BFS**: Expands $S$ (depth 0), generates $A, B$ (depth 1). Expands $A$, generates $G$ (depth 2). If goal-tested on expansion: pops $B$, generates $G$; pops $G$ via $A$ (cost 11) or $B$ depending on tie-break—either way BFS finds a 2-edge path and ignores weights!
- **UCS**:
  1. Pop $S$ ($g=0$). Frontier: $\{(A, 1), (B, 3)\}$.
  2. Pop $A$ ($g=1$). Generates $(G, 11)$. Frontier: $\{(B, 3), (G, 11)\}$.
  3. Pop $B$ ($g=3$). Generates $(G, 5)$ (updates $G$ in frontier!). Frontier: $\{(G, 5)\}$.
  4. Pop $G$ ($g=5$). **Returns optimal path $S \to B \to G$ with cost 5.**

---

### Example 2 (Intermediate): Admissible-but-Inconsistent Heuristic in $A^*$ Graph Search
Consider: $S \xrightarrow{1} A \xrightarrow{3} G$, and $S \xrightarrow{2} B \xrightarrow{1} A$.
Let $h(S) = 4, h(A) = 1, h(B) = 4, h(G) = 0$.
- **Check Admissibility**: $h^*(S) = 4$ (via $S \to A \to G$ has cost $1+3=4$; $S \to B \to A \to G$ has cost $2+1+3=6$). $h^*(A)=3, h^*(B)=4, h^*(G)=0$. Since $h(n) \le h^*(n)$ for all $n$, $h$ is **admissible**!
- **Check Consistency**: Edge $S \to A$: $h(S) = 4 \le c(S,A) + h(A) = 1 + 1 = 2$ **FALSE!** Thus $h$ is **inconsistent**.
- Notice $f(S) = 0+4=4$, $f(A) = 1+1=2 < f(S)$ ($f$ *decreased*!).

Now suppose we instead had $S \xrightarrow{1} A \xrightarrow{1} C \xrightarrow{10} G$ and $S \xrightarrow{2} B \xrightarrow{1} C$? No—let's make $B$ reach $A$ cheaper? Wait: if $S \xrightarrow{2} A$ ($g=2$) and $S \xrightarrow{1} B \xrightarrow{1} A$ ($g=2$), no difference. Suppose $S \xrightarrow{3} A \xrightarrow{1} G$ ($g=4$) and $S \xrightarrow{1} B \xrightarrow{1} A$ ($g=2 \implies$ total $3$).
With $h(S)=3, h(B)=3, h(A)=1$:
1. Pop $S$ ($f=3$). Frontier: $(A, g=3, f=4), (B, g=1, f=4)$.
2. If tie-break pops $A$ first: $A$ goes into `Closed` with $g=3$! Generates $(G, g=4, f=4)$.
3. Next if $B$ is popped ($g=1$), $B$ generates $A$ with $g=2 < 3$. **If `Closed` blocks re-opening $A$, $A^*$ returns $(G, 4)$ instead of optimal $(G, 3)$!**

---

### Example 3 (GATE-Level): Complete Alpha-Beta Pruning Trace
Consider a 3-ply game tree with root $A$ (MAX), depth-1 nodes $B_1, B_2, B_3$ (MIN), depth-2 nodes $C_1, C_2$ (under $B_1$), $C_3, C_4$ (under $B_2$), $C_5, C_6$ (under $B_3$) (all MAX), and leaves (left-to-right):
- $C_1: [3, 5]$, $C_2: [6, 9]$, $C_3: [1, 2]$, $C_4: [0, -1]$, $C_5: [7, 4]$, $C_6: [8, 2]$.

**Step-by-step trace** (left-to-right DFS):
1. Start at $A$ (MAX, $\alpha=-\infty, \beta=+\infty$) $\to B_1$ (MIN, $-\infty, +\infty$) $\to C_1$ (MAX, $-\infty, +\infty$).
2. $C_1$ evaluates `3`, then `5`: $v(C_1) = \max(3, 5) = 5$. Returns `5` to $B_1$.
3. $B_1$ updates $\beta = \min(+\infty, 5) = 5$. Calls $C_2$ (MAX, $\alpha=-\infty, \beta=5$).
4. $C_2$ evaluates `6`: $v = 6$, updates $\alpha = \max(-\infty, 6) = 6$.
   - **Check cutoff**: $\alpha \ge \beta$ ($6 \ge 5$)! **$\beta$-cutoff at $C_2$: leaf `9` is PRUNED!** $C_2$ returns `6`.
5. $B_1$ gets `6`: $\min(5, 6) = 5$. Returns `5` to $A$.
6. $A$ updates $\alpha = \max(-\infty, 5) = 5$. Calls $B_2$ (MIN, $\alpha=5, \beta=+\infty$) $\to C_3$ (MAX, $5, +\infty$).
7. $C_3$ evaluates `1` ($v=1, \alpha=5$), then `2` ($v=2, \alpha=5$). Returns `2` to $B_2$.
8. $B_2$ updates $\beta = \min(+\infty, 2) = 2$.
   - **Check cutoff**: $\alpha \ge \beta$ ($5 \ge 2$)! **$\alpha$-cutoff at $B_2$: entire subtree $C_4$ (leaves `0, -1`) is PRUNED!** $B_2$ returns `2`.
9. $A$ gets `2`: $\max(5, 2) = 5$ ($\alpha$ stays $5$). Calls $B_3$ (MIN, $\alpha=5, \beta=+\infty$) $\to C_5$ (MAX, $5, +\infty$).
10. $C_5$ evaluates `7` ($v=7, \alpha=7$), then `4` ($v=7$). Returns `7` to $B_3$.
11. $B_3$ updates $\beta = \min(+\infty, 7) = 7$. Calls $C_6$ (MAX, $\alpha=5, \beta=7$).
12. $C_6$ evaluates `8`: $v=8, \alpha = \max(5, 8) = 8$.
    - **Check cutoff**: $\alpha \ge \beta$ ($8 \ge 7$)! **$\beta$-cutoff at $C_6$: leaf `2` is PRUNED!** $C_6$ returns `8`.
13. $B_3$ gets `8`: $\min(7, 8) = 7$. Returns `7` to $A$.
14. $A$ gets `7`: $\max(5, 7) = 7$.

**Summary**: Root Minimax value $= \mathbf{7}$. Out of 12 leaves, **8 leaves are evaluated** (`3, 5, 6, 1, 2, 7, 4, 8`) and **4 leaves are pruned** (`9, 0, -1, 2`).

---

### Example 4 (GATE-Level): FOL-to-CNF, Skolemization & Resolution Proof
**Given**:
1. *"Every student who studies passes."* $\quad \forall x\, (S(x) \land St(x) \to P(x))$
2. *"Ravi is a student."* $\quad S(\text{Ravi})$
3. *"Ravi studies."* $\quad St(\text{Ravi})$
**Prove**: *"Someone passes."* $\quad \exists y\, P(y)$

**Step 1: Negate Goal**: $\neg(\exists y\, P(y)) \equiv \forall y\, \neg P(y)$.

**Step 2: Convert to CNF**:
- Clause 1: $\neg S(x) \lor \neg St(x) \lor P(x)$
- Clause 2: $S(\text{Ravi})$
- Clause 3: $St(\text{Ravi})$
- Clause 4 (Negated Goal): $\neg P(y)$

**Step 3: Resolution with Unification**:
1. Resolve Clause 1 & Clause 2 with $\theta_1 = \{x / \text{Ravi}\}$:
   $$\neg St(\text{Ravi}) \lor P(\text{Ravi})$$
2. Resolve result with Clause 3 ($\theta_2 = \emptyset$):
   $$P(\text{Ravi})$$
3. Resolve $P(\text{Ravi})$ with Clause 4 ($\neg P(y)$) using $\theta_3 = \{y / \text{Ravi}\}$:
   $$\square \text{ (Empty Clause!)}$$
Contradiction derived $\implies \text{KB} \models \exists y\, P(y)$.

---

### Example 5 (Tricky): Unification & Occurs Check
Find the MGU of $P(x, f(y), g(x))$ and $P(a, f(g(z)), w)$:
1. $x$ and $a$ $\implies \theta_1 = \{x / a\}$. Remaining: $P(a, f(y), g(a))$ and $P(a, f(g(z)), w)$.
2. $f(y)$ and $f(g(z))$ $\implies y$ and $g(z)$ $\implies \theta_2 = \{y / g(z)\}$.
3. $g(a)$ and $w$ $\implies \theta_3 = \{w / g(a)\}$.
**MGU**: $\{x / a,\; y / g(z),\; w / g(a)\}$.

Now try unifying $P(x, f(x))$ and $P(y, y)$:
1. $x$ and $y$ $\implies \{x / y\}$.
2. Remaining second arguments: $f(y)$ and $y$.
3. **Occurs check fails** because $y$ appears inside $f(y)$! **Not unifiable.**

---

## F. GATE Problem-Solving

### Common Question Patterns in GATE DA
1. **Uninformed vs. Informed Complexity / Properties (1-mark MCQ/MSQ)**: Comparing BFS, UCS, DFS, IDS, $A^*$ on completeness, optimality, and space/time complexity.
2. **$A^*$ Admissibility & Consistency (2-mark MCQ/NAT)**: Given a graph and heuristic table $h(n)$, determine whether $h$ is admissible/consistent, or trace the exact order of node expansions in $A^*$.
3. **Alpha-Beta Pruning (2-mark NAT/MCQ)**: Given a game tree with leaf values, find the root value and the **number of leaves pruned** (or number of leaves evaluated).
4. **Skolemization & CNF (1-mark MCQ)**: Convert a nested-quantifier FOL sentence (like $\forall x \exists y \forall z \exists w \dots$) into Skolemized form.
5. **Unification (1-mark MCQ)**: Find the MGU or identify why unification fails (occurs check or function symbol mismatch).

### Time-Saving Strategies & Traps
- **Alpha-Beta Trap**: Always check whether the tree is traversed **left-to-right** (standard) or right-to-left, and remember that pruning happens when **$\alpha \ge \beta$** (inclusive!).
- **Skolemization Shortcut**: Every $\exists y$ is replaced by a function of **only the $\forall$-bound variables whose scope encloses $\exists y$** (do *not* include $\forall$ variables that appear *after* $\exists y$ or in a separate branch!).
- **Consistency Shortcut**: Check $h(u) - h(v) \le c(u, v)$ for every directed edge $u \to v$. If it holds for all edges and $h(G)=0$, it is **both consistent and admissible**—no need to compute $h^*(n)$ separately!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Which of the following statements is **ALWAYS TRUE** for $A^*$ Graph Search (with a standard `Closed` set that does not re-open expanded nodes)?
- (A) If $h(n)$ is admissible, $A^*$ Graph Search is guaranteed to return an optimal solution.
- (B) If $h(n)$ is consistent, $A^*$ Graph Search is guaranteed to return an optimal solution.
- (C) If $h(n) = 0$ for all $n$, $A^*$ Graph Search behaves identically to Depth-First Search.
- (D) If $h(n) = h^*(n)$ for all $n$, $A^*$ Graph Search expands $O(b^d)$ nodes.

<details>
<summary>Solution & Distractor Analysis</summary>

**Answer: (B)**
- **(B) is correct**: Consistency guarantees $f(n)$ is non-decreasing along paths, so any node popped from the frontier already has its optimal $g$-value; no re-opening is needed.
- **(A) is wrong**: Admissibility alone only guarantees optimality for *Tree Search* (or Graph Search with re-opening). Without consistency, a suboptimal path to a node can close it early.
- **(C) is wrong**: When $h(n) = 0$, $f(n) = g(n)$, which is **Uniform-Cost Search** (not DFS).
- **(D) is wrong**: With a perfect heuristic $h = h^*$, $A^*$ expands only nodes along optimal paths ($O(d)$ if unique optimal path).

</details>

---

### Q2. [ORIGINAL PRACTICE — NAT, 2 Marks]
Consider a 3-ply Minimax game tree where the root $R$ is a **MAX** node, its children $M_1, M_2$ are **MIN** nodes, and each $M_i$ has two **MAX** children: $M_1 \to (N_1, N_2)$ and $M_2 \to (N_3, N_4)$. The leaf values (left-to-right) are:
- $N_1: [4, 7]$, $N_2: [2, 9]$, $N_3: [1, 6]$, $N_4: [8, 3]$.
If Alpha-Beta pruning is applied from left to right, how many **leaf nodes** are pruned?

<details>
<summary>Solution</summary>

**Answer: 2**
1. $R$ ($\alpha=-\infty, \beta=+\infty$) $\to M_1(-\infty, +\infty) \to N_1(-\infty, +\infty)$.
2. $N_1$ evaluates `4`, `7` $\implies v(N_1) = 7$.
3. $M_1$ updates $\beta = \min(+\infty, 7) = 7$. Calls $N_2(-\infty, 7)$.
4. $N_2$ evaluates `2` ($\alpha$ stays $-\infty$), then `9` ($\alpha = 9 \ge \beta=7$, no remaining leaves under $N_2$ anyway). $v(N_2) = 9$.
5. $M_1$ returns $\min(7, 9) = 7$. $R$ updates $\alpha = 7$.
6. $R$ calls $M_2(7, +\infty) \to N_3(7, +\infty)$.
7. $N_3$ evaluates `1` ($v=1$), then `6` ($v=6$). Returns `6` to $M_2$.
8. $M_2$ updates $\beta = \min(+\infty, 6) = 6$. Now $\alpha = 7 \ge \beta = 6$!
9. **$\alpha$-cutoff at $M_2$**: The entire subtree $N_4$ (containing **2** leaves: `8` and `3`) is pruned!
Total pruned leaves = **2**.

</details>

---

### Q3. [ORIGINAL PRACTICE — MCQ, 1 Mark]
What is the correct Skolemized form of the following first-order logic sentence?
$$\forall x\, \exists y\, \forall z\, \exists w\, P(x, y, z, w)$$
- (A) $P(x, c_1, z, c_2)$
- (B) $P(x, f(x), z, g(x, z))$
- (C) $P(x, f(x, z), z, g(x, z))$
- (D) $P(x, f(x), z, g(x, y, z))$

<details>
<summary>Solution & Distractor Analysis</summary>

**Answer: (B)**
- $\exists y$ is inside the scope of $\forall x$ only, so $y \to f(x)$.
- $\exists w$ is inside the scope of $\forall x$ and $\forall z$, so $w \to g(x, z)$.
- **(A) is wrong**: Uses constants, ignoring universal dependencies.
- **(C) is wrong**: $y$ does not depend on $z$ because $\forall z$ is *inside* $\exists y$.
- **(D) is wrong**: Skolem functions only take universally quantified variables, not $y$ (which is already replaced by $f(x)$).

</details>

---

### Q4. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following pairs of atomic formulas are **unifiable**?
- (A) $P(x, f(y))$ and $P(g(z), f(a))$
- (B) $P(x, x)$ and $P(y, f(y))$
- (C) $P(f(x), g(a, y))$ and $P(f(a), g(x, b))$
- (D) $P(x, y, x)$ and $P(a, b, b)$

<details>
<summary>Solution</summary>

**Answer: (A), (C)**
- **(A) Unifiable**: $\theta = \{x / g(z),\; y / a\}$.
- **(B) Not unifiable**: $x = y$ forces $y = f(y)$, which fails the **occurs check**.
- **(C) Unifiable**: $f(x) = f(a) \implies x = a$; then $g(a, y) = g(a, b) \implies y = b$. MGU is $\{x / a,\; y / b\}$.
- **(D) Not unifiable**: $x = a$ and $y = b$, then third argument requires $x = b \implies a = b$ (two distinct constants cannot unify).

</details>

---

### Q5. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Which of the following uninformed search algorithms is **both complete and optimal** for a graph with arbitrary **positive** edge weights ($c \ge \epsilon > 0$), while using the least asymptotic space among optimal algorithms? (Wait—let's check the options carefully):
- (A) Breadth-First Search
- (B) Iterative Deepening Depth-First Search
- (C) Uniform-Cost Search
- (D) Depth-First Search

<details>
<summary>Solution & Distractor Analysis</summary>

**Answer: (C)**
- **(C) is correct**: Only **Uniform-Cost Search** is guaranteed to be complete and optimal for arbitrary positive edge weights ($c \ge \epsilon > 0$).
- **(A) & (B) are wrong**: BFS and IDS are only optimal when all step costs are equal (e.g., unit cost).
- **(D) is wrong**: DFS is neither optimal nor complete on infinite graphs.

</details>

---

### Q6. [ORIGINAL PRACTICE — NAT, 2 Marks]
Consider a state space graph with start node $S$, goal node $G$, and directed edges:
$S \xrightarrow{2} A$, $S \xrightarrow{5} B$, $A \xrightarrow{4} G$, $B \xrightarrow{1} G$, $A \xrightarrow{1} B$.
Suppose the heuristic values are $h(S)=4, h(A)=2, h(B)=1, h(G)=0$.
How many nodes are **expanded** (popped from the frontier) by $A^*$ Graph Search before it terminates (counting $S$ and $G$)?

<details>
<summary>Solution</summary>

**Answer: 4**
Let's trace $A^*$ Graph Search:
1. Init frontier: $(S, g=0, f=4)$.
2. **Expand $S$** (pop 1): generates $(A, g=2, f=2+2=4)$ and $(B, g=5, f=5+1=6)$.
3. **Expand $A$** (pop 2, lowest $f=4$): generates $(G, g=6, f=6)$ and $(B, g=3, f=3+1=4)$ (updates $B$ from $f=6$ to $f=4$!).
4. Frontier now has $(B, g=3, f=4)$ and $(G, g=6, f=6)$.
5. **Expand $B$** (pop 3, lowest $f=4$): generates $(G, g=4, f=4)$ (updates $G$ from $f=6$ to $f=4$).
6. **Expand $G$** (pop 4, $f=4$): Goal test succeeds! Terminates with optimal cost 4 ($S \to A \to B \to G$).
Total nodes expanded = **4** ($S, A, B, G$).

</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q15` | DA 2025 | MCQ (1M) | Propositional Logic Equivalences & Implication | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q43` | DA 2025 | MCQ (2M) | Minimax & Alpha-Beta Pruning on Game Trees | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q44` | DA 2025 | MCQ (2M) | A* Search Algorithm & Heuristic Cost | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q13` | DA 2026 | MCQ (1M) | Uninformed vs Informed Search (A*) | `C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q14` | DA 2026 | MCQ (1M) | First-Order Predicate Logic Translation & Quantifiers | `C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q24` | DA 2026 | MSQ (1M) | Propositional Entailment & Validity | `A;B;C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q30` | DA 2026 | NAT (1M) | Minimax Game Tree with Alpha-Beta Pruning | `2 to 2` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q38` | DA 2026 | MCQ (2M) | Propositional Logic Formalization | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q48` | DA 2026 | MSQ (2M) | Validity of First-Order Logic Formulas | `B;C;D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Search Algorithms Comparison Sheet
| Algorithm | Complete? | Optimal? | Time | Space |
|---|---|---|---|---|
| **BFS** | Yes (finite $b$) | Yes (unit cost only) | $O(b^d)$ | $O(b^d)$ |
| **UCS** | Yes ($c \ge \epsilon > 0$) | Yes | $O(b^{1+\lfloor C^*/\epsilon\rfloor})$ | $O(b^{1+\lfloor C^*/\epsilon\rfloor})$ |
| **DFS** | No (Tree) / Yes (finite Graph) | No | $O(b^m)$ | $O(bm)$ |
| **IDS** | Yes (finite $b$) | Yes (unit cost only) | $O(b^d)$ | $O(bd)$ |
| **Greedy** | No (Tree) / Yes (finite Graph) | No | $O(b^m)$ | $O(b^m)$ |
| **$A^*$** | Yes ($c \ge \epsilon > 0$) | Yes (Tree: adm.; Graph: cons.) | Exponential | Exponential |
| **Minimax** | Yes (finite) | Yes | $O(b^m)$ | $O(bm)$ |
| **$\alpha$-$\beta$** | Yes (finite) | Yes | $O(b^{m/2})$ best / $O(b^m)$ worst | $O(bm)$ |

### Key Formulas & Rules
- **$A^*$**: $f(n) = g(n) + h(n)$.
- **Admissible**: $0 \le h(n) \le h^*(n)$.
- **Consistent**: $h(n) \le c(n, a, n') + h(n')$ and $h(G) = 0$. (Consistency $\implies$ Admissibility).
- **Alpha-Beta Cutoff**: Prune remaining children when $\alpha \ge \beta$.
- **Skolemization**: Replace $\exists y$ with $f(x_1, \dots, x_k)$ where $x_1, \dots, x_k$ are all enclosing $\forall$ variables.

### Quick Recall Questions
1. *Why does UCS test the goal on expansion rather than generation?*
   - Because a shorter-path (lower $g$) route to the goal might still be waiting in the priority queue.
2. *Does consistency imply admissibility?*
   - Yes, always. Admissibility does *not* imply consistency.
3. *What happens if you resolve $P \lor Q$ and $\neg P \lor \neg Q$?*
   - You get $Q \lor \neg Q$ (tautology), NOT $\square$.

---

## J. Mastery Test
**Instructions**: 5 questions | 10 Marks total | Time: 18 minutes | Negative marking: $-1/3$ for 1-mark MCQ, $-2/3$ for 2-mark MCQ, $0$ for MSQ/NAT.
**Mastery Criteria**: Score $\ge 8 / 10$ without notes.

1. **[1 Mark — MCQ]** Which of the following is true about Iterative Deepening Search (IDS)?
   - (A) It uses $O(b^d)$ space.
   - (B) It is optimal for arbitrary positive edge weights.
   - (C) It combines BFS completeness with DFS $O(bd)$ space.
   - (D) It expands fewer nodes than BFS on trees of depth $d \ge 2$.

2. **[2 Marks — NAT]** In a 2-ply game tree, root $A$ (MAX) has children $B_1, B_2, B_3$ (MIN). Leaves are $B_1: [4, 2, 8]$, $B_2: [1, 9, 5]$, $B_3: [6, 3, 7]$. With left-to-right Alpha-Beta pruning, how many **leaves are evaluated** (not pruned)?

3. **[2 Marks — MCQ]** Which of the following is an **inconsistent** yet **admissible** heuristic on a graph $S \xrightarrow{1} A \xrightarrow{2} G$?
   - (A) $h(S)=3, h(A)=2, h(G)=0$
   - (B) $h(S)=3, h(A)=1, h(G)=0$
   - (C) $h(S)=2, h(A)=2, h(G)=0$
   - (D) $h(S)=1, h(A)=1, h(G)=0$

4. **[2 Marks — MCQ]** Negate and convert to CNF (with Skolemization): $\exists x\, \forall y\, P(x, y)$.
   - (A) $\neg P(c, f(c))$
   - (B) $\neg P(x, f(x))$
   - (C) $\neg P(c, y)$
   - (D) $P(c, f(c))$

5. **[3 Marks — MSQ]** Which statements about Propositional & FOL Resolution are TRUE?
   - (A) Resolution is sound and refutation-complete for Propositional Logic.
   - (B) To prove $\text{KB} \models \alpha$, we convert $\text{KB} \land \alpha$ to CNF and derive $\square$.
   - (C) Occurs check prevents unifying $x$ with $f(x)$.
   - (D) Standardizing variables apart is required before resolving two FOL clauses.

---

### Mastery Test Answer Key & Solutions
1. **Answer: (C)**. IDS has $O(bd)$ space and BFS completeness/unit-cost optimality; it expands slightly *more* nodes than BFS ($\frac{b}{b-1}$ factor).
2. **Answer: 7**.
   - $B_1$: evaluates `4, 2, 8` $\implies \min = 2$. $A$ sets $\alpha = 2$.
   - $B_2$: evaluates `1` $\implies \beta = 1 \le \alpha=2$. **Prunes `9, 5`** (2 pruned). Returns `1`.
   - $B_3$: evaluates `6` ($\beta=6$), `3` ($\beta=3$), `7` ($\beta=3$). Returns `3`. $A = \max(2, 1, 3) = 3$.
   - Evaluated leaves: `4, 2, 8, 1, 6, 3, 7` = **7**.
3. **Answer: (B)**. $h^*(S)=3, h^*(A)=2$, so $h(S)=3 \le 3$ and $h(A)=1 \le 2$ (admissible). For edge $S \xrightarrow{1} A$, $h(S)=3 \not\le 1 + h(A) = 2$ (inconsistent!).
4. **Answer: (B)**. Negation: $\neg(\exists x \forall y\, P(x, y)) \equiv \forall x \exists y\, \neg P(x, y)$. Skolemize $\exists y$ inside $\forall x$: $y \to f(x)$, drop $\forall x$: $\neg P(x, f(x))$.
5. **Answer: (A), (C), (D)**. (B) is false because we negate the goal: $\text{KB} \land \neg \alpha$.
