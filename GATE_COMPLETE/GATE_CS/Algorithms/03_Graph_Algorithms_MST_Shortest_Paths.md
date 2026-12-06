# Graph Algorithms: Minimum Spanning Trees and Shortest Paths

## Metadata
- **Syllabus IDs**: `CS-ALG-008`, `CS-ALG-009`
- **Paper(s)**: CS (partially shared with DA via `SHARED-ADS-SP`)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-006` (CLRS 4th Ed), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
- **CS-ALG-008, CS-ALG-009**: *"Graph traversals, minimum spanning trees, shortest paths."*

### Unique Syllabus IDs & Topic Titles
- `CS-ALG-008`: Minimum Spanning Trees (Kruskal's Algorithm, Prim's Algorithm, Cut & Cycle Properties)
- `CS-ALG-009`: Shortest Paths (DAG Shortest Paths, Dijkstra's Algorithm, Bellman-Ford Algorithm, Floyd-Warshall Algorithm, Negative Cycles)

### Prerequisites
- Graph Traversals: BFS, DFS, Topological Sort, Graph Representations (`CS-ALG-007`)
- Disjoint Set Union (Union-Find) & Priority Queues / Heaps (`CS-PDS-008`)
- Greedy & Dynamic Programming Paradigms (`CS-ALG-005`, `CS-ALG-006`)

### Related CS / DA Topics
- **Shared Core (`SHARED-ADS-SP`)**: Both GATE CS and GATE DA cover Dijkstra, Bellman-Ford, and Floyd-Warshall.
- **CS vs DA Depth**:
  - **GATE CS** emphasizes formal proofs (Cut Property, Cycle Property, MST uniqueness, weight-transformation invariance, Fibonacci vs Binary heap bounds, Bellman-Ford $V-1$ bound, and negative-cycle detection).
  - **GATE DA** focuses on applying shortest-path and MST algorithms to graph problems and analyzing standard complexities.

---

## B. Fundamentals

### 1. Graph Representations & Traversals (Quick Recap)
For a graph $G = (V, E)$ with $|V|$ vertices and $|E|$ edges:
- **Adjacency List**: $\Theta(V + E)$ space. Ideal for **sparse** graphs ($|E| \ll |V|^2$).
- **Adjacency Matrix**: $\Theta(V^2)$ space. $O(1)$ edge lookup. Ideal for **dense** graphs ($|E| \approx |V|^2$).
- **BFS / DFS**: Both take $\Theta(V + E)$ with adjacency lists and $\Theta(V^2)$ with an adjacency matrix.

### 2. What is a Minimum Spanning Tree (MST)?
Given a **connected, undirected, weighted** graph $G = (V, E)$:
- A **spanning tree** $T \subseteq E$ is an acyclic subset of edges that connects all $|V|$ vertices. Every spanning tree has **exactly $|V| - 1$ edges**.
- A **Minimum Spanning Tree (MST)** is a spanning tree that minimizes the total edge weight $w(T) = \sum_{e \in T} w(e)$.
- *Why it exists*: Designing minimum-cost road/fiber/power networks connecting all cities without redundant cycles.

### 3. What is the Shortest Path Problem?
Given a **directed** (or undirected) weighted graph $G = (V, E)$ with weight function $w: E \to \mathbb{R}$:
- The weight of path $p = \langle v_0, v_1, \dots, v_k \rangle$ is $w(p) = \sum_{i=1}^k w(v_{i-1}, v_i)$.
- The **shortest-path weight** $\delta(u, v)$ is $\min\{w(p) : u \leadsto v\}$ (or $\infty$ if unreachable).
- **Variants**:
  1. **Single-Source Shortest Paths (SSSP)**: From one source $s$ to all $v \in V$ (DAGs, Dijkstra, Bellman-Ford).
  2. **All-Pairs Shortest Paths (APSP)**: Between every pair $(u, v) \in V \times V$ (Floyd-Warshall, Johnson).

### 4. Why Negative-Weight Cycles Break Shortest Paths
If a path from $s$ to $v$ can reach a cycle whose total weight is $< 0$, we can traverse that cycle infinitely many times, driving the path weight to $-\infty$. Thus $\delta(s, v) = -\infty$ (no finite shortest path exists).

```
Negative-weight cycle example:
  s --(2)--> a --(3)--> b
             ^          |
             '--(-7)----'   Cycle weight = 3 + (-7) = -4 < 0  ==>  delta(s, a) = -inf
```

---

## C. Complete Conceptual Coverage

### 1. Minimum Spanning Trees (`CS-ALG-008`)

#### A. Two Fundamental Properties of MSTs
1. **Cut Property**: A **cut** $(S, V \setminus S)$ partitions $V$ into two non-empty sets. An edge $(u, v)$ *crosses* the cut if $u \in S$ and $v \in V \setminus S$. If $e$ is a **minimum-weight edge** crossing $(S, V \setminus S)$ (and no edges of the cut are already violated), then $e$ **belongs to at least one MST** (and if $e$ is strictly the unique minimum edge crossing the cut, $e$ belongs to **every** MST).
2. **Cycle Property**: For any cycle $C$ in $G$, if $e$ is a **strictly heaviest** edge in $C$, then $e$ **cannot belong to any MST**.

#### B. Kruskal's Algorithm (Edge-Centric Greedy)
Grows a forest of trees by always adding the globally cheapest edge that does not create a cycle.
```text
function kruskal(V, E, w):
    sort E in non-decreasing order of weight w
    initialize Disjoint-Set Union (DSU) for each v in V
    MST = empty set
    for each (u, v) in E:
        if find(u) != find(v):
            MST = MST U {(u, v)}
            union(u, v)
            if |MST| == |V| - 1: break
    return MST
```
- **Time Complexity**:
  - Sorting edges: $O(E \log E) = O(E \log V)$ (since $E \le V^2 \implies \log E \le 2 \log V$).
  - DSU operations ($2E$ `find`s and $V-1$ `union`s) with Union-by-Rank + Path Compression: $O(E \alpha(V))$, where $\alpha$ is the inverse Ackermann function ($\le 4$ for all practical inputs).
  - **Total**: $O(E \log V)$ (or $O(E \alpha(V))$ if edges are pre-sorted!).
- **Space**: $O(V + E)$.

#### C. Prim's Algorithm (Vertex-Centric Greedy)
Grows a **single tree** starting from an arbitrary root $r$. At each step, adds the cheapest edge connecting a tree vertex to a non-tree vertex (directly applying the Cut Property!).
```text
function prim(G, w, r):
    for each u in V:
        key[u] = INF; parent[u] = NIL; inMST[u] = false
    key[r] = 0
    PQ = min-priority queue of all vertices keyed by key[u]
    while PQ is not empty:
        u = extract_min(PQ)
        inMST[u] = true
        for each v in Adj[u]:
            if not inMST[v] and w(u, v) < key[v]:
                parent[v] = u
                key[v] = w(u, v)
                decrease_key(PQ, v, key[v])
```
- **Time Complexity** (depends on Priority Queue implementation):
  - **Unsorted Array / Adj Matrix**: $O(V^2)$ — best for **dense** graphs ($E = \Theta(V^2)$)!
  - **Binary Min-Heap + Adj List**: $O((V + E) \log V) = O(E \log V)$ for connected graphs.
  - **Fibonacci Heap + Adj List**: $O(E + V \log V)$ (since `decrease_key` is $O(1)$ amortized!).

#### D. MST Uniqueness & Edge-Weight Transformations
- **Uniqueness**:
  - If all edge weights are **distinct**, the MST is **unique**.
  - *Converse is FALSE*: A graph can have a unique MST even with duplicate edge weights (e.g., a tree itself with all weights $= 1$, or a triangle with weights $1, 1, 2$? Wait: triangle $1, 1, 2$ has two MSTs! A triangle with weights $1, 2, 2$ has a **unique** MST $\{1, 2\}$? No, $\{1, 2\text{-left}\}$ and $\{1, 2\text{-right}\}$ are two MSTs! What about a graph with 4 vertices: a path $A-B-C-D$ of weights $1, 1, 1$ plus $A-C$ of weight $5$? Only one MST $\{AB, BC, CD\}$ even though weights are not distinct!).
- **Transformations on ALL edge weights**:
  1. Adding a constant $c$ ($w'(e) = w(e) + c$): **MST does NOT change!** Every spanning tree has exactly $|V|-1$ edges, so its weight shifts by $(|V|-1)c$.
  2. Multiplying by $c > 0$ ($w'(e) = c \cdot w(e)$): **MST does NOT change!**
  3. Applying any strictly increasing function (e.g., $w'(e) = w(e)^2$ for $w(e) > 0$): **MST does NOT change** (Kruskal's sorted order is preserved!).
  - **WARNING**: Shortest Paths **DO** change under $+c$ or $w(e)^2$! (Because paths can have different numbers of edges!)

---

### 2. Shortest Paths (`CS-ALG-009`)

#### A. Edge Relaxation & Optimal Substructure
Every shortest-path algorithm maintains an upper bound $d[v] \ge \delta(s, v)$ and updates it via **relaxation**:
```text
function relax(u, v, w):
    if d[u] + w(u, v) < d[v]:
        d[v] = d[u] + w(u, v)
        pred[v] = u
```
**Triangle Inequality**: For every edge $(u, v) \in E$, $\delta(s, v) \le \delta(s, u) + w(u, v)$.

#### B. Single-Source Shortest Paths in a DAG
Since a Directed Acyclic Graph (DAG) has no cycles (hence no negative cycles!), we can topologically sort $V$ and relax outgoing edges of each vertex in topological order.
- **Time**: $\Theta(V + E)$ (linear!). Works with **negative edge weights**.

#### C. Dijkstra's Algorithm (Non-Negative Weights Only!)
Greedy algorithm: maintains a set $S$ of vertices whose final shortest-path weights from $s$ are already determined. Repeatedly picks $u \in V \setminus S$ with minimum $d[u]$, adds $u$ to $S$, and relaxes all outgoing edges $(u, v)$.
- **Precondition**: **All edge weights must be $\ge 0$**!
- **Why Dijkstra FAILS with negative edges**: Once $u$ is popped from the priority queue, Dijkstra assumes $d[u] = \delta(s, u)$ because any future path through unvisited vertices would only *add* non-negative weights. With negative edges, a longer path discovered later can become cheaper!
- **Time Complexity**:
  - Array: $O(V^2)$
  - Binary Min-Heap: $O((V + E) \log V)$
  - Fibonacci Heap: $O(E + V \log V)$

#### D. Bellman-Ford Algorithm (Handles Negative Weights & Detects Negative Cycles)
Relaxes **every** edge in $E$ for $|V| - 1$ passes. Then performs one final pass ($|V|$-th pass) to check if any edge can still be relaxed.
```text
function bellman_ford(V, E, w, s):
    for each v in V: d[v] = INF; pred[v] = NIL
    d[s] = 0
    for i = 1 to |V| - 1:
        for each (u, v) in E:
            relax(u, v, w)
    for each (u, v) in E:
        if d[u] + w(u, v) < d[v]:
            return "NEGATIVE CYCLE REACHABLE FROM s"
    return d, pred
```
- **Why $|V| - 1$ passes?** Any simple shortest path has at most $|V| - 1$ edges. After pass $k$, all shortest paths using $\le k$ edges are guaranteed to be exact.
- **Time**: $\Theta(VE)$. **Space**: $\Theta(V)$.
- **Limitation**: Only detects negative cycles **reachable from $s$**. (To detect *any* negative cycle in $G$, add a dummy super-source $s_0$ with 0-weight edges to all vertices.)

#### E. Floyd-Warshall Algorithm (All-Pairs Shortest Paths)
Dynamic Programming over intermediate vertices. Let $d_{ij}^{(k)}$ be the shortest path weight from $i$ to $j$ using only intermediate vertices from $\{1, 2, \dots, k\}$:
$$d_{ij}^{(0)} = \begin{cases} 0 & \text{if } i = j \\ w(i, j) & \text{if } (i, j) \in E \\ \infty & \text{otherwise} \end{cases}$$
$$d_{ij}^{(k)} = \min\Big(d_{ij}^{(k-1)},\; d_{ik}^{(k-1)} + d_{kj}^{(k-1)}\Big) \quad \text{for } k = 1, \dots, |V|$$
- **Time**: $\Theta(V^3)$. **Space**: $\Theta(V^2)$ (in-place update works because $d_{ik}^{(k)} = d_{ik}^{(k-1)}$ and $d_{kj}^{(k)} = d_{kj}^{(k-1)}$ when there are no negative cycles).
- **Negative Cycle Detection**: After $k = |V|$, a negative cycle exists iff **any diagonal entry $d_{ii}^{(|V|)} < 0$**.
- **Transitive Closure (Warshall's Algorithm)**: Replace $\min$ with $\lor$ (OR) and $+$ with $\land$ (AND) on boolean adjacency matrix.

---

## D. Mathematical Treatment

### 1. Proof of the Cut Property (By Exchange Argument)
Let $A \subseteq E$ be a subset of some MST $T^*$, and let $(S, V \setminus S)$ be any cut that *respects* $A$ (no edge in $A$ crosses the cut). Let $(u, v)$ be a minimum-weight edge crossing $(S, V \setminus S)$.
- If $(u, v) \in T^*$, we are done.
- Otherwise, $(u, v) \notin T^*$. Since $T^*$ is a spanning tree, adding $(u, v)$ to $T^*$ creates a unique cycle $C$.
- Because $u \in S$ and $v \in V \setminus S$, the cycle $C$ must cross the cut $(S, V \setminus S)$ at least one other time via some edge $(x, y) \in T^*$.
- Since $(x, y)$ also crosses the cut and $(u, v)$ has minimum weight among crossing edges, $w(u, v) \le w(x, y)$.
- Also $(x, y) \notin A$ (since $(S, V \setminus S)$ respects $A$).
- Removing $(x, y)$ from $T^* \cup \{(u, v)\}$ yields a new spanning tree $T' = (T^* \setminus \{(x, y)\}) \cup \{(u, v)\}$ with $A \subseteq T'$ and $w(T') = w(T^*) + w(u, v) - w(x, y) \le w(T^*)$. Since $T^*$ is an MST, $w(T') = w(T^*)$, so $T'$ is also an MST containing $(u, v)$! $\blacksquare$

### 2. Comparison Summary of Shortest-Path Algorithms

| Algorithm | Problem | Negative Edges? | Negative Cycle Detection? | Time Complexity |
|---|---|---|---|---|
| BFS | SSSP (unweighted) | N/A | N/A | $\Theta(V + E)$ |
| DAG-SP | SSSP (DAGs) | Yes | N/A (acyclic) | $\Theta(V + E)$ |
| Dijkstra | SSSP | **No** | **No** | $O((V+E)\log V)$ (Binary Heap) / $O(E + V\log V)$ (Fib) |
| Bellman-Ford | SSSP | Yes | **Yes** | $\Theta(VE)$ |
| Floyd-Warshall | APSP | Yes | **Yes** ($d_{ii} < 0$) | $\Theta(V^3)$ |
| Johnson's | APSP (sparse) | Yes | **Yes** | $O(V^2 \log V + VE)$ |

---

## E. Worked Examples

### Example 1 (Beginner): Kruskal vs Prim on a 6-Vertex Graph
**Problem**: Find the MST weight and edge selection order for undirected graph $V = \{A, B, C, D, E, F\}$ with edges:
`(B,C):1, (A,C):2, (D,E):2, (E,F):3, (A,B):4, (B,D):5, (D,F):6, (C,D):8, (C,E):10`.

**Solution**:
- **Kruskal's Order** (sorted by weight):
  1. `(B, C) = 1` $\to$ Add
  2. `(A, C) = 2` $\to$ Add
  3. `(D, E) = 2` $\to$ Add
  4. `(E, F) = 3` $\to$ Add
  5. `(A, B) = 4` $\to$ **Skip** (forms cycle $A-B-C$)
  6. `(B, D) = 5` $\to$ Add ($5$ edges = $|V|-1$, stop!)
  - **Total Weight**: $1 + 2 + 2 + 3 + 5 = \mathbf{13}$.

- **Prim's Order** (starting from $A$):
  1. From $\{A\}$: min edge is `(A, C) = 2` $\to$ Visit $C$.
  2. From $\{A, C\}$: min edge is `(C, B) = 1` $\to$ Visit $B$.
  3. From $\{A, C, B\}$: min edge is `(B, D) = 5` $\to$ Visit $D$.
  4. From $\{A, C, B, D\}$: min edge is `(D, E) = 2` $\to$ Visit $E$.
  5. From $\{A, C, B, D, E\}$: min edge is `(E, F) = 3` $\to$ Visit $F$.
  - **Total Weight**: $2 + 1 + 5 + 2 + 3 = \mathbf{13}$.

---

### Example 2 (Intermediate): Counterexample Where Dijkstra Fails
**Problem**: Show a 4-vertex graph where Dijkstra gives the wrong shortest path due to a negative edge.

**Graph**: Directed edges $S \xrightarrow{5} A$, $S \xrightarrow{2} B$, $A \xrightarrow{-4} B$, $B \xrightarrow{3} C$.
- **Dijkstra's Trace**:
  1. Initialize $d = \{S:0, A:\infty, B:\infty, C:\infty\}$.
  2. Pop $S$: $d[A] = 5, d[B] = 2$.
  3. Pop $B$ (smallest $d[B]=2$): marks $B$ **finalized**. Relaxes $B \to C$: $d[C] = 2 + 3 = 5$.
  4. Pop $A$ ($d[A]=5$): $d[A] + (-4) = 1 < d[B]$, **but $B$ is already finalized**! Standard Dijkstra ignores $B$ (or fails to re-propagate to $C$), reporting $d[C] = 5$.
- **True Shortest Path**: $S \to A \to B \to C$ has weight $5 - 4 + 3 = \mathbf{4} < 5$.

---

### Example 3 (GATE-Level): Bellman-Ford Trace
**Problem**: Run Bellman-Ford from source $S$ on vertices $\{S, T, X, Y, Z\}$ with edges:
`(S,T):6, (S,Y):7, (T,X):5, (T,Y):8, (T,Z):-4, (X,T):-2, (Y,X):-3, (Y,Z):9, (Z,S):2, (Z,X):7`.

**Solution**:
- Init: $d = \{S:0, T:\infty, X:\infty, Y:\infty, Z:\infty\}$.
- **Pass 1**:
  - `(S,T):6` $\to d[T]=6$; `(S,Y):7` $\to d[Y]=7$; `(T,X):5` $\to d[X]=11$; `(T,Z):-4` $\to d[Z]=2$; `(Y,X):-3` $\to d[X]=4$.
- **Pass 2**:
  - `(X,T):-2` $\to d[T] = 4 + (-2) = 2$; `(T,Z):-4` $\to d[Z] = 2 + (-4) = -2$.
- **Pass 3 & Pass 4**: No further improvements.
- **Pass 5 (Cycle Check)**: No edge relaxes $\implies$ No negative cycle!
- **Final Distances**: $S:0, T:2, X:4, Y:7, Z:-2$.

---

### Example 4 (Tricky): Floyd-Warshall Step-by-Step
**Problem**: Compute the final All-Pairs Shortest Path matrix $D^{(4)}$ for the 4-vertex directed graph with initial matrix:
$$D^{(0)} = \begin{pmatrix} 0 & 3 & \infty & 7 \\ 8 & 0 & 2 & \infty \\ 5 & \infty & 0 & 1 \\ 2 & \infty & \infty & 0 \end{pmatrix}$$

**Solution**:
- **$k = 1$** (via vertex 1):
  - $d_{24}^{(1)} = \min(\infty, d_{21}+d_{14}) = 8+7 = 15$
  - $d_{32}^{(1)} = \min(\infty, d_{31}+d_{12}) = 5+3 = 8$
  - $d_{42}^{(1)} = \min(\infty, d_{41}+d_{12}) = 2+3 = 5$
- **$k = 2$** (via vertex 2):
  - $d_{13}^{(2)} = \min(\infty, d_{12}+d_{23}) = 3+2 = 5$
  - $d_{43}^{(2)} = \min(\infty, d_{42}+d_{23}) = 5+2 = 7$
- **$k = 3$** (via vertex 3):
  - $d_{14}^{(3)} = \min(7, d_{13}+d_{34}) = \min(7, 5+1) = 6$
  - $d_{21}^{(3)} = \min(8, d_{23}+d_{31}) = \min(8, 2+5) = 7$
  - $d_{24}^{(3)} = \min(15, d_{23}+d_{34}) = \min(15, 2+1) = 3$
- **$k = 4$** (via vertex 4):
  - $d_{21}^{(4)} = \min(7, d_{24}+d_{41}) = \min(7, 3+2) = 5$
  - $d_{31}^{(4)} = \min(5, d_{34}+d_{41}) = \min(5, 1+2) = 3$
  - $d_{32}^{(4)} = \min(8, d_{34}+d_{42}) = \min(8, 1+5) = 6$

**Final Matrix $D^{(4)}$**:
$$D^{(4)} = \begin{pmatrix} 0 & 3 & 5 & 6 \\ 5 & 0 & 2 & 3 \\ 3 & 6 & 0 & 1 \\ 2 & 5 & 7 & 0 \end{pmatrix}$$

---

## F. GATE Problem-Solving

### Common Question Patterns
1. **Weight Transformation**: "If every edge weight in $G$ is increased by $5$, what happens to the MST and shortest paths?"
   - *Rule*: MST is **unchanged**; shortest paths **can change** (a path with fewer edges becomes relatively cheaper!).
2. **Edge Weight Bound for Inclusion in MST**: Given an MST and a new/modified edge $(u, v)$ of weight $w$, for what values of $w$ is $(u, v)$ in the new MST?
   - *Shortcut*: Find the unique path between $u$ and $v$ in the current MST. Let $w_{\max}$ be the **maximum** edge weight on that path. By the Cycle Property, $(u, v)$ enters the MST iff $w \le w_{\max}$ (strictly $< w_{\max}$ for uniqueness).
3. **Complexity Matching**: Matching Prim (Fib/Binary/Matrix), Kruskal, Dijkstra, Bellman-Ford, Floyd-Warshall to their exact complexities.
4. **Second-Best MST**: To find the second-best MST, try replacing each non-MST edge $(u, v)$ with the heaviest edge on the $u$–$v$ path in the MST, and take the minimum weight increase.

### Common Traps
- **Trap 1**: Assuming Dijkstra works on graphs with negative edges as long as there are no negative cycles. **FALSE!** Even a single negative edge without any cycle breaks Dijkstra.
- **Trap 2**: Assuming "Unique MST $\implies$ Distinct edge weights". **FALSE!** (Distinct weights $\implies$ Unique MST, not the converse.)
- **Trap 3**: In Kruskal's algorithm, thinking $O(E \log E)$ is worse than $O(E \log V)$. Since $E \le V^2$, $\log E \le 2\log V$, so $\Theta(E \log E) = \Theta(E \log V)$.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 2 Marks]
Let $G = (V, E)$ be a connected, undirected graph with positive edge weights, and let $T$ be its unique MST. Suppose the weight of every edge $e \in E$ is replaced by $w'(e) = w(e) + 10$. Which of the following is **TRUE**?
- (A) $T$ remains the unique MST of $G$, and all shortest paths between pairs of vertices remain unchanged.
- (B) $T$ remains the unique MST of $G$, but shortest paths between some pairs of vertices may change.
- (C) $T$ may no longer be an MST of $G$, but all shortest paths remain unchanged.
- (D) Both the MST and shortest paths may change.

**Solution**: **Correct Answer: (B)**
Every spanning tree has $|V|-1$ edges, so adding $10$ to every edge increases every spanning tree's weight by $10(|V|-1)$, preserving the exact ordering of all spanning trees. However, two paths $P_1, P_2$ between $u$ and $v$ with $k_1 < k_2$ edges gain $10k_1$ vs $10k_2$, so a path with fewer edges can overtake a lighter path with more edges!
- *Distractors*: (A) ignores differing edge counts on paths; (C) and (D) wrongly think MST changes.

### Q2. [ORIGINAL PRACTICE — NAT, 2 Marks]
In a connected undirected graph $G$ with $8$ vertices, an MST $T$ has total weight $42$. A new edge $(u, v)$ of weight $w$ is added between two vertices $u, v \in V$, where the maximum edge weight on the unique path between $u$ and $v$ in $T$ is $9$. If $w = 4$, what is the total weight of the new MST?

**Solution**:
Adding $(u, v)$ creates a cycle with the $u$–$v$ path in $T$. The heaviest edge on that cycle has weight $9 > 4$. Replacing it with $(u, v)$ reduces the MST weight by $9 - 4 = 5$, giving $42 - 5 = 37$.
**Answer**: `37`

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following statements about Shortest Path algorithms are **TRUE**?
- (A) Bellman-Ford can detect any negative-weight cycle reachable from the source vertex $s$.
- (B) Floyd-Warshall detects a negative-weight cycle if and only if at least one diagonal entry $d_{ii}^{(|V|)}$ is negative.
- (C) On a sparse graph with $E = \Theta(V)$, Prim's algorithm with a Binary Heap runs in $O(V \log V)$ time.
- (D) Dijkstra's algorithm runs in $\Theta(V + E)$ time on a DAG with negative edge weights.

**Solution**: **Correct Answers: (A), (B), (C)**
- **(A) True**: Checked in the $|V|$-th pass.
- **(B) True**: A negative diagonal $d_{ii} < 0$ means a negative-weight path from $i$ back to $i$.
- **(C) True**: $O((V+E)\log V) = O(V \log V)$ when $E = \Theta(V)$.
- **(D) False (Tempting distractor!)**: Topological-sort-based **DAG-SP** runs in $\Theta(V+E)$ and handles negative weights; **Dijkstra** does NOT handle negative weights and uses a priority queue!

### Q4. [ORIGINAL PRACTICE — NAT, 1 Mark]
What is the minimum number of edges in a connected graph with $12$ vertices that has **at least two** distinct spanning trees?

**Solution**:
A tree on $12$ vertices has $11$ edges and has a unique spanning tree (itself). Adding $1$ edge ($12$ edges total) creates a cycle of length $\ge 3$, yielding at least $3$ spanning trees.
**Answer**: `12`

### Q5. [ORIGINAL PRACTICE — MCQ, 2 Marks]
For a dense graph where $|E| = \Theta(|V|^2)$, which implementation of Prim's algorithm has the **best** asymptotic time complexity?
- (A) Binary Min-Heap with Adjacency List: $O(E \log V)$
- (B) Unsorted Array with Adjacency Matrix: $O(V^2)$
- (C) Kruskal's Algorithm with Union-Find: $O(E \log V)$
- (D) Both (B) and a Fibonacci Heap implementation achieve $\Theta(V^2)$

**Solution**: **Correct Answer: (D)**
When $E = \Theta(V^2)$, Binary Heap Prim and Kruskal take $\Theta(V^2 \log V)$, whereas Unsorted Array Prim takes $\Theta(V^2)$ and Fibonacci Heap Prim takes $O(E + V \log V) = \Theta(V^2)$. Thus **(D)** is the most accurate answer!

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2025-Q18` | CS 2025 | MCQ (1M) | Shortest Path in Graph vs MST Path Distance | `B` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q41` | CS 2026 | MCQ (2M) | Hop-Bounded Shortest Paths (Bellman-Ford Invariant) | `A` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q49` | CS 2026 | MSQ (2M) | MST Cut and Cycle Properties (Unique Edge Weights) | `A;D` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary
- **MST**: Cut Property (min edge crossing cut is safe) & Cycle Property (strictly max edge in cycle is never in MST).
- **Kruskal**: $O(E \log V)$ via sorting + DSU. **Prim**: $O(V^2)$ (matrix), $O(E \log V)$ (binary heap), $O(E + V \log V)$ (Fibonacci heap).
- **MST Invariance**: $+c$, $\times c$ ($c>0$), $w^2$ (for $w>0$) preserve MST; **only $\times c$ ($c>0$)** preserves shortest paths!
- **Shortest Paths**:
  - DAG: $\Theta(V + E)$ (negative weights OK).
  - Dijkstra: $O((V+E)\log V)$ (NO negative weights!).
  - Bellman-Ford: $\Theta(VE)$ (negative weights OK, detects reachable negative cycles in $|V|$-th pass).
  - Floyd-Warshall: $\Theta(V^3)$ APSP (negative weights OK, detects negative cycles via $d_{ii} < 0$).

### Quick Recall Questions
1. **Q**: How many edges does every spanning tree of a connected graph with $n$ vertices have?
   **A**: $n - 1$.
2. **Q**: Why does Bellman-Ford run for $|V| - 1$ relaxation passes?
   **A**: Every simple path has at most $|V| - 1$ edges.
3. **Q**: In Floyd-Warshall, how do you detect a negative-weight cycle?
   **A**: Check if any diagonal entry $d_{ii}^{(|V|)} < 0$.

---

## J. Mastery Test

**Time**: 15 minutes | **Total Marks**: 10 | **Negative Marking**: $-1/3$ for 1-mark MCQs, $-2/3$ for 2-mark MCQs, $0$ for MSQ/NAT.

1. **[1 Mark, MCQ]** Which algorithm is guaranteed to find shortest paths in a directed graph with negative edge weights (and no negative cycles) from a single source?
   (A) Dijkstra's Algorithm  (B) Prim's Algorithm  (C) Bellman-Ford Algorithm  (D) Kruskal's Algorithm

2. **[2 Marks, NAT]** Consider a complete graph $K_5$ where every edge has weight $3$. How many distinct Minimum Spanning Trees does $K_5$ have? *(Hint: Cayley's formula states $K_n$ has $n^{n-2}$ spanning trees.)*

3. **[2 Marks, MCQ]** What is the time complexity of Floyd-Warshall's algorithm for All-Pairs Shortest Paths on a graph with $V$ vertices and $E$ edges?
   (A) $\Theta(V^2)$  (B) $\Theta(VE)$  (C) $\Theta(V^3)$  (D) $\Theta(E \log V)$

4. **[2 Marks, MSQ]** Which of the following statements are **TRUE**?
   (A) If all edge weights in a connected undirected graph are distinct, the MST is unique.
   (B) If the MST of a connected undirected graph is unique, then all edge weights must be distinct.
   (C) Prim's algorithm is a greedy algorithm based on the Cut Property.
   (D) Single-source shortest paths in a DAG with negative edge weights can be computed in $\Theta(V + E)$ time.

5. **[3 Marks, NAT]** Consider a directed graph with 3 vertices $A, B, C$ and directed edges $A \to B$ (weight $4$), $B \to C$ (weight $-2$), $A \to C$ (weight $5$), and $C \to A$ (weight $1$). What is the shortest path distance from $A$ to $C$?

---

### Mastery Test Answer Key & Solutions
1. **(C)** Bellman-Ford handles negative edge weights in $\Theta(VE)$ time.
2. **`125`**: Since all edges have equal weight $3$, *every* spanning tree of $K_5$ has weight $4 \times 3 = 12$ and is an MST. By Cayley's formula, $5^{5-2} = 5^3 = 125$.
3. **(C)** $\Theta(V^3)$.
4. **(A), (C), (D)**: (B) is false (e.g., a tree with all edge weights equal to $1$ has a unique MST).
5. **`2`**: $A \to B \to C$ has weight $4 + (-2) = 2 < 5$. (Cycle $A \to B \to C \to A$ has weight $4 - 2 + 1 = 3 > 0$, so no negative cycle.)

**Mastery Criteria**: Score $\ge 8 / 10$ without notes.
