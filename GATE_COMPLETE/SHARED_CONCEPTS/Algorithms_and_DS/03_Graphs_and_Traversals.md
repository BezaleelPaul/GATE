# Graphs, Graph Representations, Traversals (BFS/DFS), Topological Sort, and SCCs

- **Syllabus IDs**: `CS-PDS-009`, `CS-ALG-007`, `DA-PDA-005`
- **Paper(s)**: Shared (`CS` + `DA`)
- **Sources**: `SRC-001`, `SRC-002`, `SRC-006`, `SRC-014`

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`SRC-001`, Section 4 — Programming and Data Structures)**: *"Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs."*
- **GATE CS (`SRC-001`, Section 5 — Algorithms)**: *"Graph traversals, minimum spanning trees, shortest paths."*
- **GATE DA (`SRC-002`, Section 4 — Programming, Data Structures and Algorithms)**: *"introduction to graph theory; basic graph algorithms: traversals and shortest path."*

### Unique Syllabus IDs
| Syllabus ID | Paper | Subtopic Focus |
|---|---|---|
| `CS-PDS-009` | CS | Graph Representations (Adjacency Matrix / Adjacency List) |
| `CS-ALG-007` | CS | Graph Traversals (BFS, DFS, Topological Sort, SCC) |
| `DA-PDA-005` | DA | Graph Theory, Traversals (BFS/DFS) & Shortest Path Basics |

### Prerequisites
- Discrete Mathematics: Graphs, degrees, paths, trees (`CS-EM-DM-006`)
- Stacks and Queues (`CS-PDS-004`, `DA-PDA-002`, `01_Linear_Data_Structures.md`)
- Binary Heaps (`CS-PDS-008`, `02_Trees_BST_and_Heaps.md`)

### Related CS vs. DA Scope
- **GATE CS**: Tests exact time/space tradeoffs between Adjacency Matrix and Adjacency List, DFS edge classification (Tree, Back, Forward, Cross), discovery/finish time Parenthesis Theorem, Topological Sort (Kahn's & DFS), and Kosaraju's/Tarjan's Strongly Connected Components (SCCs). (MST and full weighted shortest paths are covered in dedicated Algorithm modules.)
- **GATE DA**: Focuses on basic graph theory definitions, representing graphs in Python (`dict` of `list`/`set` vs. NumPy matrix), BFS/DFS traversals, and shortest path basics (BFS for unweighted, Dijkstra's algorithm for non-negative weights).

---

## B. Fundamentals

### 1. Why Graphs Exist
Trees are restricted to strict hierarchies (one parent, no cycles). Real-world networks—roads, social networks, web links, prerequisite dependencies, neural network computation graphs—have arbitrary connections and cycles.

A **Graph** $G = (V, E)$ consists of:
- A finite set of **vertices (nodes)** $V$, with $|V|$ often denoted $V$ or $n$.
- A set of **edges** $E$, with $|E|$ often denoted $E$ or $m$, connecting pairs of vertices.

### 2. Essential Graph Terminology
- **Undirected Graph**: Edges are unordered pairs $\{u, v\}$.
- **Directed Graph (Digraph)**: Edges are ordered pairs $(u, v)$ from $u$ to $v$.
- **Weighted Graph**: Each edge has a numerical weight $w(u, v)$ (e.g., distance, cost).
- **Degree**:
  - Undirected: $\deg(v)$ = number of incident edges (a self-loop contributes 2).
  - Directed: **in-degree** $\deg^-(v)$ (incoming edges) and **out-degree** $\deg^+(v)$ (outgoing edges).
- **Path & Cycle**: A sequence of vertices $v_0, v_1, \dots, v_k$ with $(v_i, v_{i+1}) \in E$. A **simple path** has no repeated vertices. A **cycle** has $v_0 = v_k$ ($k \ge 1$).
- **DAG (Directed Acyclic Graph)**: A directed graph with **no directed cycles** (models task scheduling, build systems, and ML computation graphs).
- **Connectedness**:
  - Undirected graph is **connected** if every pair of vertices has a path between them.
  - Directed graph is **strongly connected** if for every pair $u, v$, there is a directed path $u \leadsto v$ **and** $v \leadsto u$. It is **weakly connected** if replacing directed edges with undirected edges makes it connected.

---

## C. Complete Conceptual Coverage

### 1. Graph Representations: Adjacency Matrix vs. Adjacency List

| Property / Operation | Adjacency Matrix ($V \times V$ array `M`) | Adjacency List (`Adj[u]` list of neighbors) |
|---|---|---|
| **Space Complexity** | $\Theta(V^2)$ | $\Theta(V + E)$ |
| **Check if edge $(u,v) \in E$** | **$O(1)$** (`M[u][v] != 0`) | $O(\deg^+(u))$ (scan `Adj[u]`) |
| **Iterate all neighbors of $u$** | $\Theta(V)$ (must scan entire row) | **$\Theta(\deg^+(u))$** |
| **Insert / Delete edge $(u,v)$** | $O(1)$ | Insert: $O(1)$, Delete: $O(\deg^+(u))$ |
| **BFS / DFS Total Time** | **$\Theta(V^2)$** | **$\Theta(V + E)$** |
| **Best suited for** | **Dense graphs** ($E \approx V^2$) | **Sparse graphs** ($E \ll V^2$) |

> **Python Representation (DA):** In Python, an adjacency list is idiomatically stored as `adj = {u: [] for u in V}` or `collections.defaultdict(list)`. If $O(1)$ edge lookup is also needed, use `dict` of `set`s (`adj[u]` is a `set`), giving $O(1)$ average lookup and $\Theta(V+E)$ space.

---

### 2. Breadth-First Search (BFS)
BFS explores the graph in **concentric waves** (level by level) from a source vertex $s$, using a **FIFO Queue**.
1. Mark all vertices unvisited (`dist[v] = INF`). Set `dist[s] = 0`, `parent[s] = NULL`, enqueue `s`.
2. While queue is non-empty: dequeue `u`. For each neighbor `v` of `u`:
   - If `v` is unvisited: set `dist[v] = dist[u] + 1`, `parent[v] = u`, enqueue `v`.

**Key Properties of BFS:**
- **Shortest Path (Unweighted Graphs)**: `dist[v]` is guaranteed to be the **minimum number of edges** from $s$ to $v$.
- **Bipartite Testing (2-Coloring)**: A graph is **bipartite** (no odd-length cycles) iff BFS can color vertices alternately `0` and `1` with no edge connecting two vertices of the same color.
- **Time Complexity**: $\Theta(V + E)$ with adjacency list; $\Theta(V^2)$ with adjacency matrix.
- **Space Complexity**: $\Theta(V)$ for `dist`, `parent`, and the queue.

---

### 3. Depth-First Search (DFS)
DFS explores as **deeply as possible** along each branch before backtracking, using recursion (or an explicit **Stack**).
We track **3 colors** (states) and **2 timestamps** per vertex $u$:
- **WHITE**: Unvisited.
- **GRAY**: Discovered (currently on the recursion stack!), timestamp $d[u]$ recorded.
- **BLACK**: Finished (all neighbors explored), timestamp $f[u]$ recorded.

**Time Complexity**: $\Theta(V + E)$ (adj list) or $\Theta(V^2)$ (adj matrix). Every vertex is discovered once and finished once ($1 \le d[u] < f[u] \le 2|V|$).

#### DFS Edge Classification (Critical for GATE CS!)
When DFS explores edge $(u, v)$:
1. **Tree Edge**: `v` is **WHITE** (first time `v` is discovered via $(u, v)$).
2. **Back Edge**: `v` is **GRAY** (`v` is an ancestor of `u` on the current stack).
   > **Cycle Theorem:** A directed (or undirected) graph has a cycle **if and only if** DFS encounters at least one **Back Edge**!
3. **Forward Edge**: `v` is **BLACK** and $d[u] < d[v]$ (`v` is a proper descendant of `u` in the DFS tree, already finished).
4. **Cross Edge**: `v` is **BLACK** and $d[v] < d[u]$ (all other edges—between different subtrees or different DFS trees).

> **Crucial Undirected Graph Property:** In an **undirected** graph, every edge in DFS is **either a Tree Edge or a Back Edge**—there are **never** Forward or Cross edges! (Because if `v` were reachable from `u` earlier, `u` would have been explored from `v` when `v` was still GRAY.)

---

### 4. Topological Sort (DAGs Only)
A **Topological Sort** of a DAG $G = (V, E)$ is a linear ordering of all vertices such that for every directed edge $(u, v) \in E$, $u$ appears **before** $v$ in the ordering.
- **Existence:** A directed graph has a topological ordering **iff** it is a **DAG** (no cycles).
- **Uniqueness:** A DAG has a *unique* topological sort iff it contains a **Hamiltonian directed path** (a directed path visiting every vertex).

Two $\Theta(V + E)$ algorithms:
1. **DFS-based**: Run DFS on $G$. As each vertex finishes, push it to the front of a list (or sort by **decreasing finish time $f[u]$**).
2. **Kahn's Algorithm (In-degree Queue)**:
   - Compute `in_deg[v]` for all $v$. Enqueue all vertices with `in_deg[v] == 0`.
   - Pop `u`, append to result, decrement `in_deg[v]` for all neighbors `v`. If `in_deg[v] == 0`, enqueue `v`.
   - *Bonus:* If fewer than $|V|$ vertices are output, the graph has a **cycle**!

---

### 5. Strongly Connected Components (SCCs)
A **Strongly Connected Component** of a directed graph $G$ is a **maximal** set of vertices $C \subseteq V$ such that for every $u, v \in C$, both $u \leadsto v$ and $v \leadsto u$ exist.
If we contract each SCC into a single super-vertex, the resulting **component graph (condensation graph)** is always a **DAG**!

#### Kosaraju's Algorithm ($\Theta(V + E)$)
1. Run DFS on $G$ to compute finish times $f[u]$ for all $u \in V$.
2. Compute the transpose graph $G^T$ (reverse all edges).
3. Run DFS on $G^T$, processing vertices in **decreasing order of $f[u]$** from Step 1.
4. Each DFS tree formed in Step 3 is one **SCC**!
*(Why it works: The vertex with the globally highest finish time $f[u]$ belongs to a **source SCC** in $G$, which becomes a **sink SCC** in $G^T$—so DFS on $G^T$ from $u$ gets trapped inside that single SCC and cannot leak out!)*

---

### 6. Shortest Path Basics (Bridge for `DA-PDA-005`)
- **Unweighted Graph**: **BFS** gives exact shortest paths in $\Theta(V + E)$.
- **Non-negative Edge Weights ($w \ge 0$)**: **Dijkstra's Algorithm** uses a Min-Priority Queue (`heapq` in Python) to greedily finalize the closest unvisited vertex, running in $O((V + E) \log V)$ with a binary heap.
  > **Warning:** Dijkstra's greedy assumption fails if there are **negative edge weights**! Use **Bellman-Ford** ($O(VE)$) when negative weights exist (it also detects negative-weight cycles).

---

## D. Mathematical Treatment

### 1. Handshaking Lemma
- **Undirected Graph**: Each edge contributes $1$ to the degree of both its endpoints:
  $$\sum_{v \in V} \deg(v) = 2|E|.$$
  *Corollary:* The number of vertices of **odd degree** is always **even**.
- **Directed Graph**: Each edge $(u, v)$ contributes $1$ to $\deg^+(u)$ and $1$ to $\deg^-(v)$:
  $$\sum_{v \in V} \deg^+(v) = \sum_{v \in V} \deg^-(v) = |E|.$$

### 2. Maximum Edges in Simple Graphs
For a simple graph (no self-loops, no parallel edges) with $n = |V|$ vertices:
- **Undirected**: $|E|_{\max} = \binom{n}{2} = \frac{n(n-1)}{2}$.
- **Directed**: $|E|_{\max} = n(n-1)$.
- **Disconnected Undirected Graph with $k$ components**: To maximize edges, put $n - k + 1$ vertices in one clique and $1$ vertex in each of the remaining $k-1$ components:
  $$|E|_{\max} = \binom{n - k + 1}{2} = \frac{(n - k + 1)(n - k)}{2}.$$

### 3. DFS Parenthesis Theorem
In any DFS of a graph $G = (V, E)$, for any two vertices $u$ and $v$, exactly **one** of three conditions holds for their intervals $[d[u], f[u]]$ and $[d[v], f[v]]$:
1. The intervals are **entirely disjoint**: neither $u$ nor $v$ is a descendant of the other.
2. $[d[u], f[u]] \subset [d[v], f[v]]$: $u$ is a proper **descendant** of $v$ in the DFS tree.
3. $[d[v], f[v]] \subset [d[u], f[u]]$: $v$ is a proper **descendant** of $u$ in the DFS tree.
*(Never partially overlapping!)*

---

## E. Worked Examples

### Example 1 (Beginner): BFS Shortest Distances
Consider directed graph with vertices `0..5` and edges:
`0->1, 0->2, 1->3, 2->3, 2->5, 3->4, 4->5`.
Run BFS from source `0` (neighbors visited in numerical order):
1. Start: `Q = [0]`, `dist[0] = 0`.
2. Pop `0`: discover `1` (`dist=1`), `2` (`dist=1`). `Q = [1, 2]`.
3. Pop `1`: discover `3` (`dist=2`). `Q = [2, 3]`.
4. Pop `2`: `3` already visited! Discover `5` (`dist=2`). `Q = [3, 5]`.
5. Pop `3`: discover `4` (`dist=3`). `Q = [5, 4]`.
6. Pop `5`: no outgoing edges. `Q = [4]`.
7. Pop `4`: `5` already visited. `Q = []`.
**BFS Order:** `0, 1, 2, 3, 5, 4`. **Distances:** `{0:0, 1:1, 2:1, 3:2, 5:2, 4:3}`.

### Example 2 (Intermediate): DFS Timestamps & Topological Sort
Run DFS from `0` on the same DAG (`0:[1,2], 1:[3], 2:[3,5], 3:[4], 4:[5], 5:[]`):
- `0` discovered (`d[0]=1`) $\to$ `1` (`d[1]=2`) $\to$ `3` (`d[3]=3`) $\to$ `4` (`d[4]=4`) $\to$ `5` (`d[5]=5`).
- `5` finishes (`f[5]=6`) $\to$ `4` (`f[4]=7`) $\to$ `3` (`f[3]=8`) $\to$ `1` (`f[1]=9`).
- Back at `0`, visit `2` (`d[2]=10`). Neighbors `3` and `5` are BLACK! Since `d[2]=10 > d[3]=3` and `d[2]=10 > d[5]=5`, edges `(2,3)` and `(2,5)` are **Cross Edges**.
- `2` finishes (`f[2]=11`) $\to$ `0` finishes (`f[0]=12`).
**Decreasing finish times:** `0 (12), 2 (11), 1 (9), 3 (8), 4 (7), 5 (6)` $\implies$ Topological Order: **`0, 2, 1, 3, 4, 5`**.

### Example 3 (GATE-Level): Kosaraju's SCCs Trace
Graph $G$: `0->1, 1->2, 2->0, 2->3, 3->4, 4->5, 5->3`.
1. **Pass 1 (DFS on $G$)**: Starting at `0`, DFS visits `0 -> 1 -> 2 -> 3 -> 4 -> 5`. Finish stack (bottom to top): `[5, 4, 3, 2, 1, 0]` (so `0` finished last!).
2. **Transpose $G^T$**: `1->0, 2->1, 0->2, 3->2, 4->3, 5->4, 3->5`.
3. **Pass 2 (DFS on $G^T$ in reverse finish order `0, 1, 2, 3, 4, 5`)**:
   - From `0`: visits `0 -> 2 -> 1` (note `3->2` is reversed to `2<-3`, so `3` is NOT reachable from `2` in $G^T$!). **SCC 1 = `{0, 2, 1}`**.
   - Skip `1, 2` (visited).
   - From `3`: visits `3 -> 5 -> 4`. **SCC 2 = `{3, 5, 4}`**.
**Result:** 2 SCCs: `{0, 1, 2}` and `{3, 4, 5}`.

### Example 4 (C & Python Implementation Comparison — BFS)
```python
from collections import deque

def bfs_distances(adj, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()          # O(1)
        for v in adj[u]:
            if v not in dist:    # O(1) average hash lookup
                dist[v] = dist[u] + 1
                q.append(v)      # O(1)
    return dist
```
In **C**, without a built-in hash map or dynamic `deque`, you allocate an `int dist[V]` array initialized to `-1` and a fixed circular array `int q[V]` (since each vertex is enqueued at most once, queue size never exceeds `V`!). Both run in $\Theta(V + E)$ time.

---

## F. GATE Problem-Solving Strategies

1. **Directed vs. Undirected Edge Classification**:
   - If the graph is **undirected** and a question asks "Can DFS produce a Forward or Cross edge?", the answer is **NO**—only Tree and Back edges exist.
   - In a **directed** graph, $(u, v)$ is a Back edge iff $[d[u], f[u]] \subset [d[v], f[v]]$, Forward iff $[d[v], f[v]] \subset [d[u], f[u]]$ (non-tree), and Cross iff $f[v] < d[u]$.
2. **Cycle Detection Fast Check**:
   - Undirected graph: Any connected component with $k$ vertices and $\ge k$ edges *must* have a cycle (since a tree has $k-1$ edges).
   - Directed graph: Run Kahn's algorithm or check for a Back edge in DFS.
3. **Unique Topological Sort**: If a DAG has $n$ vertices, it has a unique topological sort iff at every step of Kahn's algorithm there is **exactly 1** vertex in the queue with in-degree `0`.
4. **BFS vs. DFS Space Trap**: On a balanced binary tree of $n$ nodes, DFS uses $O(\log n)$ stack space, whereas BFS uses $\Theta(n)$ queue space (the last level has $\approx n/2$ nodes). On a skewed path graph, DFS uses $\Theta(n)$ stack space while BFS uses $O(1)$ queue space!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1 (MCQ — ORIGINAL PRACTICE)
A simple **undirected** graph $G$ has `10` vertices and `3` connected components. What is the **maximum** possible number of edges in $G$?
- (A) `21`
- (B) `28`
- (C) `36`
- (D) `45`

**Solution:**
Using $\binom{n - k + 1}{2}$ with $n = 10, k = 3$:
$$\binom{10 - 3 + 1}{2} = \binom{8}{2} = \frac{8 \times 7}{2} = 28.$$
(One component of 8 vertices as a $K_8$ clique, and 2 isolated vertices.)
**Answer: (B)**
*Why distractors are wrong:* (A) `21` is $\binom{7}{2}$ (putting 2 vertices in each of the other components—not optimal); (C) `36` is $\binom{9}{2}$ (for $k=2$); (D) `45` is $\binom{10}{2}$ (for $k=1$).

### Q2 (MCQ — ORIGINAL PRACTICE)
During a DFS of a directed graph $G$, vertex $u$ has $(d[u], f[u]) = (3, 8)$ and vertex $v$ has $(d[v], f[v]) = (1, 10)$. If $(u, v)$ is an edge in $G$, what type of edge is $(u, v)$?
- (A) Tree edge
- (B) Back edge
- (C) Forward edge
- (D) Cross edge

**Solution:**
Here $[d[u], f[u]] = [3, 8] \subset [1, 10] = [d[v], f[v]]$. This means $v$ was discovered *before* $u$ and finished *after* $u$, so $v$ is an **ancestor** of $u$ (GRAY when $u$ was exploring $(u, v)$). An edge from a descendant $u$ to an ancestor $v$ is a **Back edge**.
**Answer: (B)**
*Why distractors are wrong:* (A) and (C) require $d[v] > d[u]$ ($v$ is descendant of $u$); (D) requires disjoint intervals ($f[v] < d[u]$).

### Q3 (MSQ — ORIGINAL PRACTICE)
Which of the following statements are **TRUE** for any graph $G = (V, E)$?
- (A) In an undirected graph, DFS never produces a Cross edge.
- (B) Breadth-First Search (BFS) always finds the shortest path (minimum total weight) in any weighted graph with positive edge weights.
- (C) Every DAG has at least one vertex with in-degree `0` and at least one vertex with out-degree `0`.
- (D) If a directed graph is represented using an Adjacency Matrix, DFS takes $\Theta(V^2)$ time.

**Solution:**
- **(A) TRUE**: Undirected DFS only has Tree and Back edges.
- **(B) FALSE**: BFS minimizes the **number of edges**, not the sum of edge weights! (E.g., direct edge $A \to B$ of weight 100 vs. 2-edge path $A \to C \to B$ of weight $1+1=2$.)
- **(C) TRUE**: Otherwise, following incoming (or outgoing) edges indefinitely would force a repeated vertex (cycle).
- **(D) TRUE**: Scanning all $V$ entries of each vertex's row takes $\Theta(V)$ per vertex $\implies \Theta(V^2)$ total.
**Answer: (A), (C), (D)**

### Q4 (NAT — ORIGINAL PRACTICE)
Consider an undirected graph with `12` vertices where every vertex has degree `3` or `4`. If there are `21` edges in total, how many vertices have degree `3`?

**Solution:**
Let $x$ be the number of degree-3 vertices, so $12 - x$ vertices have degree 4.
By the Handshaking Lemma:
$$3x + 4(12 - x) = 2|E| = 2(21) = 42$$
$$48 - x = 42 \implies x = 6.$$
**Answer: `6`**

### Q5 (NAT — ORIGINAL PRACTICE)
How many valid **topological orderings** exist for a DAG with 4 vertices `{A, B, C, D}` and directed edges `{A->B, A->C, B->D, C->D}`?

**Solution:**
`A` must come first (only vertex with in-degree 0), and `D` must come last (only vertex with out-degree 0). Between `A` and `D`, `B` and `C` have no dependency between each other, so either `B, C` or `C, B` is valid:
1. `A, B, C, D`
2. `A, C, B, D`
Total = `2`.
**Answer: `2`**

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q45` | CS 2024 | MSQ (2M) | DFS vs BFS Spanning Tree Edge Classification | `C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q60` | CS 2024 | NAT (2M) | DFS Forest Edges & Connected Components | `60 to 60` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q43` | CS 2025 | MCQ (2M) | Graph Diameter and BFS Tree Height Lower Bound | `C` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q50` | CS 2026 | MSQ (2M) | DFS Discovery and Finishing Times on a DAG | `B;D` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q55` | CS 2026 | MSQ (2M) | 2-Colorable (Bipartite) Graphs & BFS Complexity | `B;C` | `PYQ_DATABASE/CS/CS_2026.md` |
| `DA-2025-Q58` | DA 2025 | MSQ (2M) | Shortest Paths in Unweighted Undirected Graph | `A;C;D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q65` | DA 2025 | NAT (2M) | DFS Traversal on Directed Graph | `75 to 75` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q40` | DA 2026 | MCQ (2M) | Directed Graph Properties & Traversals | `D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary & Property Sheet
- **Representations**: Adj Matrix = $\Theta(V^2)$ space, $O(1)$ edge check; Adj List = $\Theta(V+E)$ space, $\Theta(V+E)$ BFS/DFS.
- **Handshaking**: $\sum \deg(v) = 2|E|$ (undirected); $\sum \deg^+(v) = \sum \deg^-(v) = |E|$ (directed).
- **BFS (Queue)**: Unweighted shortest path, bipartite check, $\Theta(V+E)$.
- **DFS (Stack/Recursion)**: Parenthesis Theorem ($[d[u], f[u]]$ nested or disjoint). Cycle $\iff$ Back edge. Undirected DFS has **no** Forward/Cross edges.
- **Topological Sort**: DAGs only. Kahn's (in-degree 0) or decreasing DFS finish times.
- **SCC (Kosaraju)**: 2-pass DFS ($G$, then $G^T$ in decreasing $f[u]$), $\Theta(V+E)$.

### Common Mistakes to Avoid
1. Using BFS for weighted shortest paths (use Dijkstra for $w \ge 0$, Bellman-Ford for negative weights).
2. Thinking DFS on a *directed* graph has no Cross edges (it does; only *undirected* graphs lack Forward/Cross edges).
3. Running Kosaraju's second pass in *increasing* finish time instead of *decreasing* finish time.

### Quick Recall Questions
1. *What is the time complexity of BFS on an adjacency matrix?* — **$\Theta(V^2)$**.
2. *What kind of graph is formed when every SCC of a directed graph is contracted to a single node?* — **A DAG**.
3. *How do you detect a cycle in a directed graph using Kahn's algorithm?* — **Fewer than $|V|$ vertices are output**.

---

## J. Mastery Test (15 Minutes | 10 Marks)

*Marking: Q1–Q2 carry 1 mark each (-0.33 for wrong MCQ). Q3–Q6 carry 2 marks each (-0.66 for wrong MCQ; 0 negative for NAT/MSQ).*

1. **[1M, MCQ]** Which data structure is used internally by Breadth-First Search (BFS)?
   (A) Stack (B) Queue (C) Priority Queue (D) Disjoint Set
2. **[1M, MCQ]** For a sparse graph with $V = 10^4$ vertices and $E = 2 \times 10^4$ edges, which representation is asymptotically faster for running DFS?
   (A) Adjacency Matrix (B) Adjacency List (C) Incidence Matrix (D) Both have identical asymptotic time
3. **[2M, NAT]** A simple undirected graph has `8` vertices. What is the maximum number of edges it can have if it is **disconnected**?
4. **[2M, MCQ]** In a directed graph, Kosaraju's algorithm computes finish times in Pass 1 on $G$. In Pass 2 on $G^T$, vertices are processed in:
   (A) Increasing order of discovery time $d[u]$
   (B) Decreasing order of discovery time $d[u]$
   (C) Increasing order of finish time $f[u]$
   (D) Decreasing order of finish time $f[u]$
5. **[2M, NAT]** In a DFS of a graph with `6` vertices, what is the largest finish time $f[u]$ among all vertices (assuming timestamps start at `1`)?
6. **[2M, MSQ]** Which of the following are **TRUE**?
   (A) A graph is bipartite if and only if it contains no odd-length cycle.
   (B) Dijkstra's algorithm works correctly on graphs with negative-weight edges as long as there are no negative cycles.
   (C) Every tree with $n$ vertices is bipartite.
   (D) Topological sort of a DAG is always unique.

### Answer Key & Solutions
1. **(B)** BFS explores level-by-level using a FIFO Queue.
2. **(B)** Adj List runs in $\Theta(V+E) \approx 3 \times 10^4$, whereas Adj Matrix takes $\Theta(V^2) = 10^8$.
3. **`21`** — Disconnected means $k \ge 2$ components; max edges at $k=2$ is $\binom{8-2+1}{2} = \binom{7}{2} = 21$.
4. **(D)** Decreasing order of finish time $f[u]$ ensures Pass 2 starts at a sink SCC of $G^T$.
5. **`12`** — Each of the 6 vertices has 1 discovery and 1 finish timestamp, so timestamps run from `1` to `2 * 6 = 12`.
6. **(A), (C)** — (B) is false (Dijkstra fails on negative edges even without negative cycles); (D) is false (only unique if Hamiltonian path exists).

**Mastery Criteria:** Score $\ge 8/10$ without notes before moving to `04_Hashing.md`.
