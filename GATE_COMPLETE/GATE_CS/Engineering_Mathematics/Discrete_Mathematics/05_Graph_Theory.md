# Graph Theory: Connectivity, Euler/Hamilton, Matching & Colouring

## Metadata
- **Syllabus IDs**: `CS-EM-DM-006`
- **Paper(s)**: CS
- **Sources**: `SRC-001`, `SRC-005`, `SRC-006`, `SRC-018`

---

## A. Syllabus Mapping

### Official Syllabus Wording
> "Graphs: connectivity, matching, colouring." (`SRC-001`)

### Unique Syllabus ID
- `CS-EM-DM-006`: Graph Theory: Connectivity, Euler/Hamilton, Matching & Colouring

### Prerequisites
- `CS-EM-DM-003`: Sets, Relations, Equivalence Relations & Functions (sets, binary relations, equivalence classes, bijections)
- Basic proof techniques (mathematical induction, proof by contradiction, pigeonhole principle)

### Related CS/DA Topics
- **CS — Algorithms (`CS-AL`)**: Graph traversals (BFS, DFS), Minimum Spanning Trees (Kruskal's, Prim's), Shortest Paths (Dijkstra, Bellman-Ford), Network Flow & Bipartite Matching (Ford-Fulkerson). *Note*: Engineering Mathematics tests structural theorems, counting, connectivity bounds, planarity, and chromatic theory; Algorithms tests algorithmic complexity and traversal mechanics.
- **DA**: Not listed as a standalone Engineering Mathematics topic in `DA`, though graph representations appear in AI search (`DA-AI`) and probabilistic graphical models.

---

## B. Fundamentals

### 1. Why Graph Theory Exists
Many real-world and computational systems consist of **entities** and **pairwise relationships** between them:
- Routers connected by fiber links (computer networks)
- Tasks with precedence constraints (scheduling)
- Variables in a compiler competing for CPU registers (register allocation = graph colouring!)
- Job applicants qualified for subsets of open positions (bipartite matching)

Graph theory strips away physical geometry (distances, angles, coordinates) and preserves only **topology**—who is connected to whom.

### 2. Core Definitions from First Principles
A **graph** $G = (V, E)$ consists of:
- A finite, non-empty set of **vertices** (or nodes) $V$. Let $n = |V|$ (called the **order** of $G$).
- A set of **edges** $E$, where each edge connects a pair of vertices. Let $m = |E|$ (called the **size** of $G$).

Depending on what $E$ allows, we distinguish:
1. **Simple Undirected Graph**: $E \subseteq \binom{V}{2}$, i.e., edges are unordered pairs $\{u, v\}$ with $u \neq v$. No self-loops ($\{u, u\}$) and no parallel (multiple) edges between the same pair of vertices.
2. **Multigraph**: Allows multiple edges between the same pair of vertices, but no self-loops.
3. **Pseudograph**: Allows both self-loops and multiple edges.
4. **Directed Graph (Digraph)**: $E \subseteq V \times V$, i.e., edges are ordered pairs $(u, v)$ with a direction from tail $u$ to head $v$.

Unless stated otherwise, "graph" in GATE Discrete Mathematics means a **finite simple undirected graph**.

#### Incidence, Adjacency, and Degree
- Two vertices $u, v$ are **adjacent** (neighbours) if $\{u, v\} \in E$.
- An edge $e = \{u, v\}$ is **incident** to both $u$ and $v$.
- The **open neighbourhood** of $v$ is $N(v) = \{u \in V : \{u, v\} \in E\}$.
- The **degree** of $v$, denoted $\deg(v)$ or $d(v)$, is the number of edges incident to $v$ (with a self-loop counting **twice** in a pseudograph). In a simple graph, $\deg(v) = |N(v)|$.
- $\delta(G) = \min_{v \in V} \deg(v)$ (minimum degree) and $\Delta(G) = \max_{v \in V} \deg(v)$ (maximum degree).
- A vertex with $\deg(v) = 0$ is an **isolated vertex**; a vertex with $\deg(v) = 1$ is a **pendant vertex** (or leaf).
- A graph is **$k$-regular** if $\deg(v) = k$ for every $v \in V$.

```
Simple Graph G:
   (1)-------(2)
    | \       |
    |  \      |
    |   \     |
   (4)-------(3)
V = {1, 2, 3, 4}, E = {{1,2}, {2,3}, {3,4}, {4,1}, {1,3}}
deg(1) = 3, deg(2) = 2, deg(3) = 3, deg(4) = 2.
Sum of degrees = 3 + 2 + 3 + 2 = 10 = 2 * |E|.
```

### 3. The Handshaking Lemma (First Principles)
**Theorem (Handshaking Lemma)**: For any undirected graph (even with loops/multiple edges),
$$\sum_{v \in V} \deg(v) = 2|E|$$

**Derivation**: Construct an incidence table where rows are vertices and columns are edges. Each edge $e = \{u, v\}$ has exactly two endpoints ($u$ and $v$; if $e$ is a self-loop at $u$, both endpoints are at $u$). Therefore, each column contributes $2$ to the total number of endpoint-incidences. Summing across all $|E|$ columns gives $2|E|$. On the other hand, row $v$ counts the number of endpoint-incidences at $v$, which is $\deg(v)$. Summing across all rows gives $\sum_{v \in V} \deg(v)$. Equating both counts yields $\sum_{v \in V} \deg(v) = 2|E|$.

**Corollary (Odd-Degree Parity Theorem)**: Every undirected graph has an **even** number of vertices of odd degree.
*Proof*: Partition $V$ into $V_{\text{even}}$ (even degree) and $V_{\text{odd}}$ (odd degree).
$$\sum_{v \in V_{\text{even}}} \deg(v) + \sum_{v \in V_{\text{odd}}} \deg(v) = 2|E|$$
Since $2|E|$ is even and $\sum_{v \in V_{\text{even}}} \deg(v)$ is a sum of even integers (hence even), $\sum_{v \in V_{\text{odd}}} \deg(v)$ must also be even. A sum of odd integers is even if and only if there is an **even** number of terms. Thus $|V_{\text{odd}}|$ is even.

---

## C. Complete Conceptual Coverage

### 1. Important Standard Graph Families
| Graph Family | Notation | $|V|$ | $|E|$ | Degree / Regularity | Bipartite? |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Complete Graph** | $K_n$ | $n$ | $\frac{n(n-1)}{2}$ | $(n-1)$-regular | Only for $n \le 2$ |
| **Cycle Graph** ($n \ge 3$) | $C_n$ | $n$ | $n$ | $2$-regular | Yes iff $n$ is even |
| **Wheel Graph** ($n \ge 3$) | $W_n$ | $n+1$ | $2n$ | Hub: $n$, Rim: $3$ | No (contains triangles) |
| **Complete Bipartite** | $K_{r,s}$ | $r+s$ | $rs$ | $r$ in one part, $s$ in other | Yes (by definition) |
| **Hypercube** | $Q_n$ | $2^n$ | $n \cdot 2^{n-1}$ | $n$-regular | Yes (even vs odd parity of $1$-bits) |

*Note on $W_n$*: Be careful with notation! Some textbooks define $W_n$ as having $n$ vertices ($C_{n-1}$ plus a hub), while others define $W_n$ as $C_n$ plus a hub ($n+1$ vertices). GATE questions always state the number of vertices explicitly to avoid ambiguity.

### 2. Graph Representations & Isomorphism
- **Adjacency Matrix $A$**: An $n \times n$ matrix where $A_{ij} = 1$ if $\{v_i, v_j\} \in E$ else $0$. For a simple graph, $A$ is symmetric with $0$s on the diagonal. **Key Property**: The $(i, j)$-entry of $A^k$ equals the number of **walks** of length $k$ from $v_i$ to $v_j$.
- **Graph Isomorphism**: $G_1 = (V_1, E_1)$ and $G_2 = (V_2, E_2)$ are isomorphic ($G_1 \cong G_2$) if there exists a bijection $f: V_1 \to V_2$ such that $\{u, v\} \in E_1 \iff \{f(u), f(v)\} \in E_2$.
  - **Necessary invariants** (if any differ, graphs are NOT isomorphic): $|V|$, $|E|$, degree sequence, number of connected components, cycle lengths, chromatic number.
  - **Caution**: Same $|V|, |E|$, and degree sequence are **not sufficient** for isomorphism!

### 3. Walks, Trails, Paths, Circuits, Cycles & Connectivity
Let $v_0, e_1, v_1, e_2, \dots, e_k, v_k$ be an alternating sequence of vertices and edges where $e_i = \{v_{i-1}, v_i\}$:
- **Walk**: Any such sequence (vertices and edges may repeat). Closed if $v_0 = v_k$.
- **Trail**: A walk with **no repeated edges** (vertices may repeat).
- **Path**: A walk with **no repeated vertices** (hence no repeated edges).
- **Circuit (Closed Trail)**: A closed walk ($v_0 = v_k$, $k \ge 1$) with no repeated edges.
- **Cycle**: A closed walk ($v_0 = v_k$, $k \ge 3$ in simple graphs) with no repeated vertices except $v_0 = v_k$.

#### Connectivity Measures
- A graph $G$ is **connected** if there is a path between every pair of distinct vertices. Otherwise it is disconnected and partitions into maximal connected subgraphs called **connected components** (let $c(G)$ denote their number).
- **Cut-vertex (Articulation Point)**: A vertex $v$ whose removal increases the number of connected components: $c(G - v) > c(G)$.
- **Cut-edge (Bridge)**: An edge $e$ whose removal increases the number of connected components: $c(G - e) > c(G)$.
  - **Fundamental Theorem on Bridges**: An edge $e$ is a bridge if and only if $e$ does **not** lie on any cycle in $G$.
- **Vertex Connectivity $\kappa(G)$**: Minimum number of vertices whose removal disconnects $G$ or reduces it to a single vertex ($K_1$). Note: $\kappa(K_n) = n - 1$.
- **Edge Connectivity $\lambda(G)$**: Minimum number of edges whose removal disconnects $G$ (for $n \ge 2$). Note: $\lambda(K_n) = n - 1$.
- **Whitney's Inequality**: For any non-trivial graph $G$,
  $$\kappa(G) \le \lambda(G) \le \delta(G)$$
- **Biconnected Graph**: A connected graph with no cut-vertices ($\kappa(G) \ge 2$ for $n \ge 3$).

#### Trees and Spanning Trees
A **tree** $T$ is a connected acyclic graph. For a graph $T$ with $n$ vertices, the following are equivalent:
1. $T$ is connected and acyclic.
2. $T$ is connected and has $n - 1$ edges.
3. $T$ is acyclic and has $n - 1$ edges.
4. There is a **unique** path between every pair of vertices in $T$.
5. $T$ is minimally connected (every edge is a bridge) and maximally acyclic (adding any edge creates a unique cycle).

**Cayley's Formula**: The number of distinct **labeled** trees on $n$ vertices is $n^{n-2}$ (proved via Prüfer sequences, which give a bijection between labeled trees on $\{1, \dots, n\}$ and sequences of length $n-2$ over $\{1, \dots, n\}$).

### 4. Eulerian and Hamiltonian Graphs
- **Eulerian Trail**: A trail containing **every edge** of $G$ exactly once.
- **Eulerian Circuit**: A closed Eulerian trail. A graph is **Eulerian** if it has an Eulerian circuit.
- **Euler's Theorem (1736)**: Let $G$ be a connected graph (possibly with multiple edges/loops).
  1. $G$ has an Eulerian circuit $\iff$ every vertex in $G$ has **even degree**.
  2. $G$ has an open Eulerian trail (not a circuit) $\iff$ $G$ has **exactly two** vertices of odd degree (and the trail must start at one and end at the other).
  *(If $G$ is disconnected, all edges must lie in a single non-trivial component, i.e., other components can only be isolated vertices.)*

- **Hamiltonian Path / Cycle**: A path / cycle visiting **every vertex** of $G$ exactly once. A graph is **Hamiltonian** if it has a Hamiltonian cycle.
- **Key Contrast**: Eulerianity has an exact, polynomial-time characterization (degree parity). Hamiltonicity has **no known simple necessary and sufficient condition** (deciding Hamiltonicity is NP-complete).
- **Sufficient Conditions for Hamiltonicity** (simple graphs, $n \ge 3$):
  1. **Dirac's Theorem (1952)**: If $\deg(v) \ge \frac{n}{2}$ for every $v \in V$, then $G$ is Hamiltonian.
  2. **Ore's Theorem (1960)**: If $\deg(u) + \deg(v) \ge n$ for every pair of **non-adjacent** vertices $u, v$, then $G$ is Hamiltonian. (Dirac's theorem is a special case of Ore's.)
- **Necessary Condition for Hamiltonicity**: If $G$ is Hamiltonian, then for every non-empty proper subset $S \subset V$, removing $S$ leaves at most $|S|$ connected components: $c(G - S) \le |S|$. (If $c(G - S) > |S|$, $G$ is definitely **not** Hamiltonian!)

### 5. Planar Graphs
A graph is **planar** if it can be drawn in the plane $\mathbb{R}^2$ such that no two edges cross except at shared endpoints. A specific non-crossing drawing is called a **planar embedding** (or plane graph).
- **Faces (Regions)**: A planar embedding divides the plane into maximal connected open regions called **faces** (including the single unbounded **outer/infinite face**).
- **Kuratowski's Theorem (1930)**: A graph is planar $\iff$ it contains no subgraph that is a **subdivision** of $K_5$ or $K_{3,3}$.
- **Wagner's Theorem (1937)**: A graph is planar $\iff$ neither $K_5$ nor $K_{3,3}$ is a **minor** of $G$ (obtainable via edge deletions, vertex deletions, and edge contractions).

### 6. Matching, Covering, and Independence
- **Matching $M \subseteq E$**: A set of pairwise non-adjacent edges (no two edges in $M$ share a vertex).
  - **Maximal matching**: Cannot be extended by adding another edge from $E$.
  - **Maximum matching**: A matching of largest possible cardinality $\alpha'(G)$ (also denoted $\nu(G)$).
  - **Perfect matching**: A matching covering all vertices ($|M| = |V|/2$, so $|V|$ must be even).
- **$M$-Alternating Path**: A path whose edges alternate between $M$ and $E \setminus M$.
- **$M$-Augmenting Path**: An $M$-alternating path whose start and end vertices are both **unmatched** (free). Flipping edges along an augmenting path increases $|M|$ by $1$.
- **Berge's Theorem (1957)**: A matching $M$ is maximum $\iff$ $G$ contains **no** $M$-augmenting path.
- **Vertex Cover $C \subseteq V$**: A set of vertices such that every edge in $E$ has at least one endpoint in $C$. Minimum vertex cover size is $\beta(G)$ (or $\tau(G)$).
- **Independent Set $I \subseteq V$**: A set of pairwise non-adjacent vertices. Maximum independent set size is $\alpha(G)$.
- **Gallai's Identity**: For any graph $G$ without isolated vertices (in fact, for *any* graph for $\alpha + \beta$):
  $$\alpha(G) + \beta(G) = |V|$$
  *Proof*: $I$ is an independent set $\iff$ no edge has both endpoints in $I$ $\iff$ every edge has at least one endpoint in $V \setminus I$ $\iff$ $V \setminus I$ is a vertex cover!
- **König's Theorem (1931)**: In any **bipartite** graph $G$, the size of a maximum matching equals the size of a minimum vertex cover:
  $$\alpha'(G) = \beta(G)$$
  *(In general non-bipartite graphs, $\alpha'(G) \le \beta(G)$ always holds, e.g., for $K_3$, $\alpha' = 1$ while $\beta = 2$.)*

### 7. Graph Colouring
- **Proper $k$-Colouring**: A function $c: V \to \{1, 2, \dots, k\}$ such that $\{u, v\} \in E \implies c(u) \neq c(v)$.
- **Chromatic Number $\chi(G)$**: The minimum $k$ for which $G$ admits a proper $k$-colouring.
- **Fundamental Bounds & Theorems**:
  1. $\chi(K_n) = n$.
  2. $\chi(G) = 1 \iff E = \emptyset$.
  3. **Bipartite Characterization**: $\chi(G) \le 2 \iff G$ is bipartite $\iff G$ has **no odd cycles**.
  4. $\chi(C_n) = 2$ if $n$ is even; $\chi(C_n) = 3$ if $n$ is odd.
  5. **Clique Lower Bound**: $\chi(G) \ge \omega(G)$, where $\omega(G)$ is the size of the largest clique in $G$. (Note: $\chi(G)$ can be arbitrarily larger than $\omega(G)$, e.g., Mycielski graphs are triangle-free with arbitrarily high $\chi$.)
  6. **Independence Lower Bound**: Since each colour class is an independent set of size at most $\alpha(G)$, $\chi(G) \ge \lceil |V| / \alpha(G) \rceil$.
  7. **Greedy Upper Bound**: $\chi(G) \le \Delta(G) + 1$.
  8. **Brooks' Theorem (1941)**: For a connected graph $G$, $\chi(G) \le \Delta(G)$ **unless** $G$ is a complete graph $K_n$ or an odd cycle $C_{2k+1}$ (in which case $\chi(G) = \Delta(G) + 1$).
  9. **Four Colour Theorem (Appel & Haken, 1976)**: Every planar graph has $\chi(G) \le 4$. (The **Five Colour Theorem** $\chi(G) \le 5$ is easily proved from Euler's formula!)
- **Edge Colouring $\chi'(G)$**: Minimum colours to colour edges so incident edges get different colours.
  - **Vizing's Theorem (1964)**: For any simple graph, $\Delta(G) \le \chi'(G) \le \Delta(G) + 1$.
  - For bipartite graphs (König's Edge Colouring Theorem): $\chi'(G) = \Delta(G)$.

---

## D. Mathematical Treatment

### 1. Derivation of Euler's Formula for Planar Graphs
**Theorem (Euler's Formula)**: Let $G$ be a connected planar graph embedded in the plane with $v$ vertices, $e$ edges, and $f$ faces. Then:
$$v - e + f = 2$$

**Step-by-Step Derivation (by Induction on $e$)**:
- **Base Case ($G$ is a tree)**: Suppose $G$ has no cycles. Since $G$ is connected and acyclic, $G$ is a tree, so $e = v - 1$. Because $G$ has no cycles, there are no bounded faces—only the single infinite outer face, so $f = 1$. Thus:
  $$v - e + f = v - (v - 1) + 1 = 2$$
  In particular, for $e = 0$ (which forces $v = 1, f = 1$), $1 - 0 + 1 = 2$.
- **Inductive Step**: Assume the formula holds for all connected plane graphs with $e - 1$ edges. Now let $G$ be a connected plane graph with $e$ edges that is **not** a tree.
  1. Since $G$ is not a tree, $G$ contains at least one cycle. Pick an edge $e^*$ belonging to a cycle.
  2. Removing $e^*$ does **not** disconnect $G$ (an edge on a cycle is not a bridge), so $G' = G - e^*$ is still a connected plane graph with $v' = v$ vertices and $e' = e - 1$ edges.
  3. Since $e^*$ belonged to a cycle, $e^*$ separated two distinct faces in $G$ (one inside the cycle, one outside). Removing $e^*$ merges these two faces into one, so $f' = f - 1$.
  4. By the inductive hypothesis on $G'$:
     $$v' - e' + f' = 2 \implies v - (e - 1) + (f - 1) = 2 \implies v - e + f = 2$$
  By induction, $v - e + f = 2$ holds for all connected plane graphs. $\blacksquare$

**Generalization to $c$ Connected Components**:
If a plane graph $G$ has $c$ connected components, applying Euler's formula to each component $i$ gives $v_i - e_i + f_i^{\text{inner}} + 1 = 2 \implies v_i - e_i + f_i^{\text{inner}} = 1$. Summing over $i = 1, \dots, c$ and adding $1$ for the single shared outer face gives:
$$v - e + f = c + 1$$

---

### 2. Planar Graph Edge Bounds & Non-Planarity of $K_5$ and $K_{3,3}$
Let $G$ be a simple connected planar graph with $v \ge 3$ vertices.
Every face $F_i$ is bounded by a closed walk of length $\text{len}(F_i)$ (the **degree of the face**). Because $G$ is simple and $v \ge 3$, there are no self-loops (length $1$) and no parallel edges (length $2$), so every face boundary has length at least $3$:
$$\text{len}(F_i) \ge 3 \quad \text{for all } i = 1, \dots, f$$
When we sum the boundary lengths of all faces, every edge is counted **at most twice** (usually twice—once for each side of the edge; if the edge is a bridge, both sides lie in the same face, so it is still counted twice along the boundary walk!). Therefore:
$$3f \le \sum_{i=1}^{f} \text{len}(F_i) = 2e \implies f \le \frac{2e}{3}$$
Substitute $f \le \frac{2e}{3}$ into Euler's formula $v - e + f = 2$:
$$2 = v - e + f \le v - e + \frac{2e}{3} = v - \frac{e}{3} \implies \frac{e}{3} \le v - 2 \implies \mathbf{e \le 3v - 6}$$

**Triangle-Free Refinement**:
If $G$ has no triangles (e.g., $G$ is bipartite), the shortest possible cycle has length $4$, so $\text{len}(F_i) \ge 4$ for every face (for $v \ge 3$). Repeating the exact same steps:
$$4f \le 2e \implies f \le \frac{e}{2}$$
$$2 = v - e + f \le v - e + \frac{e}{2} = v - \frac{e}{2} \implies \mathbf{e \le 2v - 4}$$

**Proof that $K_5$ and $K_{3,3}$ are Non-Planar**:
- For $K_5$: $v = 5, e = \binom{5}{2} = 10$. If $K_5$ were planar, we would need $e \le 3v - 6 = 3(5) - 6 = 9$. Since $10 > 9$, $K_5$ is **non-planar**.
- For $K_{3,3}$: $v = 6, e = 3 \times 3 = 9$. Since $K_{3,3}$ is bipartite, it is triangle-free. If it were planar, we would need $e \le 2v - 4 = 2(6) - 4 = 8$. Since $9 > 8$, $K_{3,3}$ is **non-planar**.

**Degree-5 Corollary (Key to the 5-Colour Theorem)**:
For any simple planar graph with $v \ge 3$, $\sum_{v_i \in V} \deg(v_i) = 2e \le 6v - 12$.
Hence the average degree is $\frac{2e}{v} \le 6 - \frac{12}{v} < 6$.
Therefore, **every simple planar graph has at least one vertex of degree $\le 5$** ($\delta(G) \le 5$).

**Common Mistake**: Checking $e \le 3v - 6$ is a **necessary** condition for planarity, **not** sufficient! For example, $K_{3,3}$ satisfies $9 \le 3(6)-6 = 12$, yet $K_{3,3}$ is non-planar.

---

### 3. Chromatic Polynomial $P(G, k)$ — Derivation from First Principles
**Definition**: For a graph $G$ and positive integer $k$, $P(G, k)$ is the number of distinct proper $k$-colourings of $G$. (Note: $\chi(G)$ is the smallest $k \ge 1$ such that $P(G, k) > 0$.)

#### Basic Cases
1. **Empty graph $E_n$** ($n$ vertices, $0$ edges): Each vertex independently chooses any of $k$ colours:
   $$P(E_n, k) = k^n$$
2. **Complete graph $K_n$**: Vertex $1$ has $k$ choices, vertex $2$ has $k-1$, ..., vertex $n$ has $k - n + 1$:
   $$P(K_n, k) = k(k-1)(k-2)\cdots(k - n + 1) = k^{\underline{n}}$$
3. **Tree $T_n$** ($n$ vertices): Root the tree at $v_1$ ($k$ choices). Every other vertex has a unique parent already coloured, giving $k-1$ choices each:
   $$P(T_n, k) = k(k-1)^{n-1}$$

#### Deletion–Contraction Recurrence
Let $e = \{u, v\}$ be any edge of $G$.
- Let $G - e$ be the graph obtained by **deleting** edge $e$.
- Let $G / e$ be the graph obtained by **contracting** edge $e$ (merging $u$ and $v$ into a single vertex $w$, and removing any resulting parallel edges or self-loops).

Consider all proper $k$-colourings of $G - e$. In any such colouring, $u$ and $v$ either receive:
- **Different colours** ($c(u) \neq c(v)$): These are in 1-to-1 correspondence with proper $k$-colourings of $G$. Count $= P(G, k)$.
- **The same colour** ($c(u) = c(v)$): Merging $u$ and $v$ into $w$ gives a proper $k$-colouring of $G / e$. Count $= P(G / e, k)$.

Since these two cases partition the proper $k$-colourings of $G - e$:
$$P(G - e, k) = P(G, k) + P(G / e, k) \implies \mathbf{P(G, k) = P(G - e, k) - P(G / e, k)}$$

#### Derivation of $P(C_n, k)$
For a cycle $C_n$ ($n \ge 3$), delete one edge $e$ to get the path $P_n$ (a tree on $n$ vertices), and contract $e$ to get $C_{n-1}$:
$$P(C_n, k) = P(P_n, k) - P(C_{n-1}, k) = k(k-1)^{n-1} - P(C_{n-1}, k)$$
We claim $P(C_n, k) = (k-1)^n + (-1)^n (k-1)$ for all $n \ge 3$.
- **Base case ($n = 3$)**: $C_3 = K_3$, so $P(C_3, k) = k(k-1)(k-2)$.
  Formula check: $(k-1)^3 - (k-1) = (k-1)[(k-1)^2 - 1] = (k-1)(k^2 - 2k) = k(k-1)(k-2)$. Matches!
- **Inductive step**: Assume true for $n - 1$. Then:
  $$\begin{aligned}
  P(C_n, k) &= k(k-1)^{n-1} - \left[(k-1)^{n-1} + (-1)^{n-1}(k-1)\right] \\
  &= (k - 1)(k-1)^{n-1} - (-1)^{n-1}(k-1) \\
  &= (k-1)^n + (-1)^n(k-1) \quad \blacksquare
  \end{aligned}$$

---

### 4. Hall's Marriage Theorem — Derivation
Let $G = (X \cup Y, E)$ be a bipartite graph with bipartition $(X, Y)$. For any subset $S \subseteq X$, let $N(S) = \bigcup_{x \in S} N(x) \subseteq Y$ be the set of neighbours of $S$.

**Theorem (Hall, 1935)**: $G$ has a matching that saturates (covers) every vertex in $X$ if and only if **Hall's Condition** holds:
$$|N(S)| \ge |S| \quad \text{for all } S \subseteq X$$

**Proof**:
- **Necessity ($\implies$)**: Suppose $M$ is a matching saturating $X$. For any $S \subseteq X$, each $x \in S$ is matched to a distinct partner $m(x) \in N(S)$. Thus $|N(S)| \ge |\{m(x) : x \in S\}| = |S|$.
- **Sufficiency ($\Longleftarrow$)**: We prove by strong induction on $|X|$.
  - **Base case ($|X| = 1$)**: $X = \{x\}$. Hall's condition gives $|N(\{x\})| \ge 1$, so $x$ has at least one neighbour $y \in Y$. The single edge $\{x, y\}$ saturates $X$.
  - **Inductive step**: Assume the theorem holds for all bipartite graphs with $|X'| < |X|$ satisfying Hall's condition. Consider two cases:
    - **Case 1 (Strict inequality for all non-empty proper subsets)**: For every $\emptyset \subsetneq S \subsetneq X$, $|N(S)| \ge |S| + 1$.
      Pick any $x_0 \in X$ and any neighbour $y_0 \in N(x_0)$ (exists since $|N(\{x_0\})| \ge 1$). Match $x_0$ with $y_0$, and consider $G' = G - \{x_0, y_0\}$ with parts $X' = X \setminus \{x_0\}$ and $Y' = Y \setminus \{y_0\}$. For any $S \subseteq X'$, removing $y_0$ can reduce $|N(S)|$ by at most $1$:
      $$|N_{G'}(S)| \ge |N_G(S)| - 1 \ge (|S| + 1) - 1 = |S|$$
      So $G'$ satisfies Hall's condition and $|X'| = |X| - 1 < |X|$. By the inductive hypothesis, $G'$ has a matching $M'$ saturating $X'$. Then $M' \cup \{\{x_0, y_0\}\}$ saturates $X$.
    - **Case 2 (Tight subset exists)**: There exists a non-empty proper subset $S_0 \subsetneq X$ such that $|N(S_0)| = |S_0|$.
      1. Consider the induced subgraph $G_1$ on $S_0 \cup N(S_0)$. For every $S \subseteq S_0$, $N_{G_1}(S) = N_G(S)$, so $|N_{G_1}(S)| \ge |S|$. Since $|S_0| < |X|$, by induction $G_1$ has a matching $M_1$ saturating $S_0$ (and hence also saturating $N(S_0)$, since $|S_0| = |N(S_0)|$).
      2. Consider $G_2 = G - (S_0 \cup N(S_0))$ with parts $X_2 = X \setminus S_0$ and $Y_2 = Y \setminus N(S_0)$. We check Hall's condition for any $T \subseteq X_2$:
         Notice that $N_G(S_0 \cup T) = N_G(S_0) \cup N_{G_2}(T)$ (a disjoint union!). By Hall's condition in $G$ on $S_0 \cup T$:
         $$|N_G(S_0)| + |N_{G_2}(T)| = |N_G(S_0 \cup T)| \ge |S_0 \cup T| = |S_0| + |T|$$
         Since $|N_G(S_0)| = |S_0|$, cancelling gives $|N_{G_2}(T)| \ge |T|$.
      3. Since $|X_2| < |X|$, by induction $G_2$ has a matching $M_2$ saturating $X_2$.
      4. Then $M_1 \cup M_2$ is a matching in $G$ saturating $S_0 \cup X_2 = X$. $\blacksquare$

**Corollary (Regular Bipartite Graphs)**: Every $k$-regular bipartite graph ($k \ge 1$) has a **perfect matching**.
*Proof*: For any $S \subseteq X$, the number of edges leaving $S$ is $k|S|$. Each vertex in $N(S)$ can receive at most $k$ of these edges, so $k|S| \le k|N(S)| \implies |N(S)| \ge |S|$. Also $k|X| = |E| = k|Y| \implies |X| = |Y|$. By Hall's theorem, there is a matching saturating $X$, which is a perfect matching.

---

## E. Worked Examples

### Example 1 (Beginner): Handshaking & Degree Sequence
**Problem**: Can a simple graph have $7$ vertices with degrees $6, 5, 4, 3, 2, 2, 1$?
**Solution**:
Sum of degrees $= 6 + 5 + 4 + 3 + 2 + 2 + 1 = 23$.
By the Handshaking Lemma, $\sum \deg(v) = 2|E|$ must be **even**. Since $23$ is odd (equivalently, there are $3$ odd-degree vertices: $5, 3, 1$), **no such graph exists**.

### Example 2 (Intermediate): Planar Graph Faces
**Problem**: A connected planar graph $G$ has $10$ vertices and is $3$-regular. How many faces does any planar embedding of $G$ have?
**Solution**:
1. By the Handshaking Lemma: $2e = \sum_{v \in V} \deg(v) = 10 \times 3 = 30 \implies e = 15$.
2. By Euler's formula for a connected planar graph: $v - e + f = 2$.
3. $10 - 15 + f = 2 \implies f = 7$.
*(Note: The $5$-prism graph $Y_5$ is an example of a $3$-regular planar graph on $10$ vertices; the Petersen graph is also $3$-regular on $10$ vertices, but it is non-planar!)*

### Example 3 (GATE-Level): Chromatic Polynomial via Deletion–Contraction
**Problem**: Find the chromatic polynomial $P(G, k)$ of the **diamond graph** $G = K_4 - e$ (a $K_4$ with one edge removed), and evaluate $P(G, 4)$.
**Solution**:
Let $e'$ be the missing edge $\{u, v\}$ between the two degree-$2$ vertices of $G$.
Apply deletion–contraction to $G + e' = K_4$ on edge $e'$:
$$P(K_4, k) = P(G, k) - P(K_4 / e', k)$$
Wait—be careful with the direction!
In $K_4$, deleting $e'$ gives $G$, and contracting $e'$ merges $u$ and $v$ (which are both adjacent to the other two vertices) into a single vertex adjacent to both remaining vertices—giving $K_3$!
So by $P(H, k) = P(H - e', k) - P(H / e', k)$ with $H = K_4$:
$$P(K_4, k) = P(G, k) - P(K_3, k) \implies P(G, k) = P(K_4, k) + P(K_3, k)$$
Substitute $P(K_4, k) = k(k-1)(k-2)(k-3)$ and $P(K_3, k) = k(k-1)(k-2)$:
$$P(G, k) = k(k-1)(k-2)\left[(k-3) + 1\right] = k(k-1)(k-2)^2$$
*Sanity check by direct colouring*: Colour the two degree-$3$ vertices first: $k(k-1)$ ways. Each of the two degree-$2$ vertices is adjacent to both degree-$3$ vertices (and not to each other), so each has $(k-2)$ independent choices: $(k-2)^2$. Total $= k(k-1)(k-2)^2$. Matches!
For $k = 4$: $P(G, 4) = 4 \times 3 \times 2^2 = 48$.

### Example 4 (Tricky): Necessary vs Sufficient Conditions for Hamiltonicity
**Problem**: Consider the complete bipartite graph $K_{3, 4}$. Is it Eulerian? Does it have an Eulerian trail? Is it Hamiltonian?
**Solution**:
- **Degrees**: The $3$ vertices in part $A$ each have degree $4$ (even). The $4$ vertices in part $B$ each have degree $3$ (odd).
- **Eulerian?**: No, because $4$ vertices have odd degree (need $0$ odd-degree vertices for an Eulerian circuit, and $2$ for an open Eulerian trail). So it has neither an Eulerian circuit nor an Eulerian trail.
- **Hamiltonian?**: No! Let $S = A$ ($|S| = 3$). Removing $A$ leaves $4$ isolated vertices in $B$, so $c(G - S) = 4 > 3 = |S|$. By the necessary condition $c(G - S) \le |S|$ (or simply because any cycle in a bipartite graph alternates between $A$ and $B$ and must visit an equal number of vertices from each part), $K_{3,4}$ is **not Hamiltonian**.

---

## F. GATE Problem-Solving

### Common Question Patterns in GATE CS
1. **Planarity + Degree/Face Counting**: Given $v$, degree sequence (or $k$-regularity), and planarity, find $f$ using $2e = \sum d_i$ and $v - e + f = 2$. Sometimes given $c$ components, testing $v - e + f = c + 1$.
2. **Maximum Edges in a Planar Graph**: Testing $e \le 3v - 6$ (general) or $e \le 2v - 4$ (bipartite / triangle-free / girth $\ge 4$).
3. **Chromatic Number $\chi(G)$**:
   - Bipartite $\iff$ no odd cycles $\iff \chi(G) \le 2$.
   - Recognizing $C_n$ (even vs odd), $W_n$, $K_n$, or planar graphs ($\chi \le 4$, and $K_5$ is not planar).
   - Computing $P(G, k)$ for small graphs ($4$–$5$ vertices) via direct sequential colouring or deletion–contraction.
4. **Eulerian & Hamiltonian Checks**: Checking degree parity for Eulerian circuits/trails; using $c(G - S) > |S|$ or bipartite part-size mismatch to rule out Hamiltonicity.
5. **Matching & Vertex Cover**: Using König's theorem ($\alpha' = \beta$) and Gallai's identity ($\alpha + \beta = n$) on bipartite graphs or trees.

### Mathematically Valid Shortcuts & Traps
- **Trap 1 (Disconnected Eulerian)**: A graph with all vertices of even degree is **not** Eulerian if it has two or more non-trivial connected components (components with edges). Always check connectivity of the edge set!
- **Trap 2 (Planarity Necessary vs Sufficient)**: $e \le 3v - 6$ is necessary, NOT sufficient. A graph satisfying $e \le 3v - 6$ can still be non-planar (e.g., $K_{3,3}$).
- **Trap 3 (Self-loops in Degree)**: In a pseudograph, a self-loop contributes **$2$** to the degree of its vertex, not $1$.
- **Shortcut (Chromatic Polynomial Coefficient Check)**: For any simple graph $G$ on $n$ vertices with $m$ edges, $P(G, k)$ is a monic polynomial of degree $n$:
  $$P(G, k) = k^n - m k^{n-1} + \dots$$
  The coefficient of $k^{n-1}$ is always $-|E|$! This instantly eliminates wrong polynomial options in GATE MCQs.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ]
Let $G$ be a connected simple planar graph with $12$ vertices, where every face is bounded by a cycle of length $4$ (for example, a $4$-regular or $3$-regular quadrangulation). If $G$ has $20$ edges, how many faces does $G$ have, and is $G$ necessarily bipartite?
- (A) $10$ faces; yes, $G$ is necessarily bipartite.
- (B) $10$ faces; no, $G$ is not necessarily bipartite.
- (C) $8$ faces; yes, $G$ is necessarily bipartite.
- (D) $8$ faces; no, $G$ is not necessarily bipartite.

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

- **Correct Answer**: **(A)**
- **Derivation**: By Euler's formula, $v - e + f = 2 \implies 12 - 20 + f = 2 \implies f = 10$.
  Why is $G$ bipartite? In a plane graph, every cycle is the boundary of a union of faces (Jordan Curve Theorem). If every face boundary has even length ($4$), then the length of any cycle is the sum of the boundary lengths of the enclosed faces minus twice the number of shared interior edges—which is always **even**! Since $G$ has no odd cycles, $G$ is bipartite.
- **Why distractors are wrong**:
  - (B) Wrongly assumes a graph with $4$-cycle faces can still contain an odd cycle.
  - (C), (D) Use $f = 8$, which comes from forgetting the outer face ($v - e + f = 0$) or miscalculating $20 - 12$.
</details>

### Q2. [ORIGINAL PRACTICE — MSQ]
Which of the following statements is/are **TRUE** for every simple undirected graph $G = (V, E)$ with $|V| \ge 3$?
- (A) If $G$ is $3$-regular and bipartite, then $G$ has a perfect matching.
- (B) If $G$ is connected and $\chi(G) = \Delta(G) + 1$, then $G$ must be a complete graph.
- (C) $\alpha(G) + \beta(G) = |V|$, where $\alpha(G)$ is the independence number and $\beta(G)$ is the minimum vertex cover size.
- (D) If $G$ has a Hamiltonian cycle, then $G$ has a spanning tree with maximum degree $2$.

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

- **Correct Answers**: **(A), (C), (D)**
- **Analysis**:
  - **(A) TRUE**: Every $k$-regular bipartite graph ($k \ge 1$) satisfies Hall's condition and has equal part sizes, hence has a perfect matching.
  - **(B) FALSE**: By Brooks' theorem, $\chi(G) = \Delta(G) + 1$ holds for complete graphs **and** odd cycles $C_{2k+1}$ (e.g., $C_5$ has $\Delta = 2, \chi = 3$).
  - **(C) TRUE**: Gallai's identity holds for all graphs: the complement of a maximum independent set is a minimum vertex cover.
  - **(D) TRUE**: Deleting any single edge from a Hamiltonian cycle yields a Hamiltonian path, which is a spanning tree where every internal vertex has degree $2$ and endpoints have degree $1$ (maximum degree $2$).
</details>

### Q3. [ORIGINAL PRACTICE — NAT]
What is the number of proper $3$-colourings of the cycle graph $C_5$?

<details>
<summary><b>Solution</b></summary>

- **Answer**: `30`
- **Derivation**: Using $P(C_n, k) = (k-1)^n + (-1)^n (k-1)$ with $n = 5$ and $k = 3$:
  $$P(C_5, 3) = (3 - 1)^5 + (-1)^5 (3 - 1) = 2^5 - 2 = 32 - 2 = 30$$
</details>

### Q4. [ORIGINAL PRACTICE — MCQ]
Let $G$ be a simple graph with $8$ vertices such that every vertex has degree at least $4$. Which of the following statements is **GUARANTEED** to be true?
- (A) $G$ is Eulerian.
- (B) $G$ is Hamiltonian.
- (C) $G$ is non-planar.
- (D) $\chi(G) \ge 4$.

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

- **Correct Answer**: **(B)**
- **Derivation**: Here $n = 8$ and $\deg(v) \ge 4 = n/2$ for all $v \in V$. By **Dirac's Theorem**, $G$ is guaranteed to be Hamiltonian.
- **Why distractors are wrong**:
  - (A) A $5$-regular graph on $8$ vertices has all odd degrees, so it is not Eulerian.
  - (C) $K_{4,4}$ has $8$ vertices and is $4$-regular (non-planar), but what about a $4$-regular planar graph on $8$ vertices, like the cube $Q_3$? Wait: $Q_3$ is $3$-regular; the $4$-antiprism (square antiprism) is $4$-regular on $8$ vertices and **planar**!
  - (D) $K_{4,4}$ has $8$ vertices, $\deg(v) = 4 \ge n/2$, and is bipartite, so $\chi(K_{4,4}) = 2 < 4$.
</details>

### Q5. [ORIGINAL PRACTICE — NAT]
Consider the hypercube graph $Q_4$. What is the size of a maximum matching $\alpha'(Q_4)$?

<details>
<summary><b>Solution</b></summary>

- **Answer**: `8`
- **Derivation**: $Q_4$ has $2^4 = 16$ vertices, is $4$-regular, and is bipartite (vertices partitioned by even vs. odd Hamming weight). Every $k$-regular bipartite graph ($k \ge 1$) has a perfect matching. Thus $\alpha'(Q_4) = \frac{16}{2} = 8$.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q34` | CS 2024 | NAT (1M) | Cayley's Formula for Spanning Trees | `16 to 16` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q51` | CS 2024 | MSQ (2M) | Graph Chromatic Number & Independent Set | `B;C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q60` | CS 2024 | NAT (2M) | DFS Forest Edges & Connected Components | `60 to 60` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q43` | CS 2025 | MCQ (2M) | Graph Diameter and BFS Tree Height Lower Bound | `C` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q47` | CS 2026 | MSQ (2M) | Minimum Vertex Cover Membership Condition | `A` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q55` | CS 2026 | MSQ (2M) | 2-Colorable (Bipartite) Graphs & BFS Complexity | `B;C` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q57` | CS 2026 | NAT (2M) | Number of Matchings in Path Graph P8 | `34 to 34` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
1. **Handshaking Lemma**: $\sum_{v \in V} \deg(v) = 2|E|$; number of odd-degree vertices is always even.
2. **Trees**: Connected + acyclic $\iff$ connected + $n-1$ edges $\iff$ acyclic + $n-1$ edges. Labeled trees on $n$ vertices: $n^{n-2}$.
3. **Connectivity**: $\kappa(G) \le \lambda(G) \le \delta(G)$. Edge $e$ is a bridge $\iff e$ is on no cycle.
4. **Eulerian**: Connected + all even degrees (circuit); connected + exactly $2$ odd degrees (trail).
5. **Hamiltonian**: Dirac ($\deg(v) \ge n/2$); Ore ($\deg(u)+\deg(v) \ge n$ for non-adjacent $u,v$). Necessary: $c(G - S) \le |S|$.
6. **Planar Graphs**: $v - e + f = 2$ (connected), $v - e + f = c + 1$ ($c$ components). Simple planar ($v \ge 3$): $e \le 3v - 6$, and $\delta(G) \le 5$. Triangle-free planar: $e \le 2v - 4$. Kuratowski: no $K_5$ or $K_{3,3}$ subdivision.
7. **Matching**: Hall's condition $|N(S)| \ge |S|$ $\forall S \subseteq X$. Bipartite: $\alpha'(G) = \beta(G)$ (König). All graphs: $\alpha(G) + \beta(G) = |V|$ (Gallai).
8. **Colouring**: $\chi(G) \le 2 \iff$ bipartite $\iff$ no odd cycles. $\chi(G) \le \Delta(G) + 1$ (Brooks: $\le \Delta$ except $K_n$ and $C_{2k+1}$). Planar $\implies \chi(G) \le 4$.
9. **Chromatic Polynomial**: $P(G, k) = P(G - e, k) - P(G / e, k)$.
   - $P(T_n, k) = k(k-1)^{n-1}$
   - $P(C_n, k) = (k-1)^n + (-1)^n(k-1)$

### Quick Recall Questions
1. *Why can't $K_{3,3}$ be drawn without crossings?* Because it is triangle-free with $v=6, e=9$, violating $e \le 2v - 4 = 8$.
2. *What is the coefficient of $k^{n-1}$ in $P(G, k)$ for a simple graph with $m$ edges?* $-m$.
3. *Does every connected $2$-regular graph have a Hamiltonian cycle?* Yes, a connected $2$-regular finite graph is a single cycle $C_n$.

---

## J. Mastery Test
**Instructions**: 5 questions | 15 minutes | MCQ/NAT: +2 marks (MCQ wrong: $-2/3$; NAT/MSQ: $0$ negative).

1. **[MCQ, 2 marks]** A simple planar graph has $8$ vertices and $13$ edges. What is the number of faces in its planar embedding if it is connected?
   - (A) 5 &nbsp; (B) 6 &nbsp; (C) 7 &nbsp; (D) 8
2. **[NAT, 2 marks]** What is the minimum vertex cover size $\beta(T)$ of a tree $T$ on $10$ vertices that has a maximum matching of size $4$?
3. **[MCQ, 2 marks]** Which of the following graphs has chromatic number $3$?
   - (A) $Q_3$ &nbsp; (B) $K_{4,5}$ &nbsp; (C) $W_4$ (wheel with $5$ vertices: $C_4$ + hub) &nbsp; (D) $C_6$
4. **[MSQ, 2 marks]** Which of the following graphs are Eulerian?
   - (A) $K_5$ &nbsp; (B) $K_6$ &nbsp; (C) $Q_4$ &nbsp; (D) $K_{3,4}$
5. **[NAT, 2 marks]** How many proper $4$-colourings does a tree on $4$ vertices have?

<details>
<summary><b>Mastery Test Answer Key & Solutions</b></summary>

1. **(C) 7**: $v - e + f = 2 \implies 8 - 13 + f = 2 \implies f = 7$.
2. **`4`**: Every tree is bipartite, so by König's theorem $\beta(T) = \alpha'(T) = 4$.
3. **(C) $W_4$**: $Q_3$, $K_{4,5}$, and $C_6$ are all bipartite ($\chi = 2$). $W_4$ has an even cycle $C_4$ ($2$ colours) plus a central hub adjacent to all $4$ rim vertices ($1$ new colour), giving $\chi(W_4) = 3$.
4. **(A), (C)**: $K_5$ is connected and $4$-regular (all even). $Q_4$ is connected and $4$-regular (all even). $K_6$ is $5$-regular (odd). $K_{3,4}$ has $4$ vertices of degree $3$ (odd).
5. **`108`**: $P(T_4, 4) = 4 \cdot (4 - 1)^{4 - 1} = 4 \cdot 27 = 108$.
</details>

**Mastery Criteria**: Score $\ge 8/10$ ($80\%$) without notes before advancing.
