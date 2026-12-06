# Trees, Binary Search Trees (BST), AVL Trees, and Binary Heaps

- **Syllabus IDs**: `CS-PDS-006`, `CS-PDS-007`, `CS-PDS-008`
- **Paper(s)**: Shared (`CS` + `DA` — `DA-PDA-002` also includes *trees*)
- **Sources**: `SRC-001`, `SRC-002`, `SRC-006`, `SRC-014`

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`SRC-001`, Section 4 — Programming and Data Structures)**: *"Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs."*
- **GATE DA (`SRC-002`, Section 4 — Programming, Data Structures and Algorithms)**: *"basic data structures: stacks, queues, linked lists, trees, hash tables;"*

### Unique Syllabus IDs
| Syllabus ID | Paper | Subtopic Focus |
|---|---|---|
| `CS-PDS-006` | CS (+ DA) | Trees & Binary Trees (Traversals, Properties) |
| `CS-PDS-007` | CS | Binary Search Trees (BST) & AVL Trees |
| `CS-PDS-008` | CS | Binary Heaps & Priority Queues |

### Prerequisites
- Recursion, Call Stack, and Linked Lists (`CS-PDS-002`, `CS-PDS-004`, `CS-PDS-005`)
- Asymptotic Notation and Recurrence Relations (`CS-ALG-001`)

### Related CS vs. DA Scope
- **GATE CS**: Deeply tests binary tree combinatorics (Catalan numbers, $l = i + 1$), traversal-based tree reconstruction, BST deletion cases, AVL single/double rotations and Fibonacci height bounds, and exact array-index arithmetic and $O(n)$ `build_heap` proof for binary heaps.
- **GATE DA**: Focuses on hierarchical tree representations, traversals, BST search/order properties, and Priority Queues (`heapq` in Python) used in Dijkstra's algorithm, Huffman coding, and top-$k$ selection.

---

## B. Fundamentals

### 1. Why Hierarchical Data Structures Exist
Arrays and linked lists are **linear**—every element has at most one predecessor and one successor. Searching an unsorted linked list takes $O(n)$, while inserting into a sorted array takes $O(n)$.

A **Tree** introduces **hierarchy** (branching), allowing us to eliminate *half* (or a constant fraction) of the remaining search space in a single comparison. That drops search, insertion, and deletion from $O(n)$ down to $O(\log n)$!

### 2. Core Tree Terminology
A **Tree** is a connected, acyclic undirected graph (or a rooted hierarchy where every node except the **root** has a unique **parent**).
- **Root**: The topmost node (no parent).
- **Leaf (External Node)**: A node with 0 children.
- **Internal Node**: A node with at least 1 child.
- **Depth of a node $u$**: Number of edges on the path from the root to $u$ ($\text{depth}(\text{root}) = 0$).
- **Height of a node $u$**: Number of edges on the longest downward path from $u$ to a leaf ($\text{height}(\text{leaf}) = 0$).
- **Height of a tree**: Height of its root (empty tree has height $-1$ by edge-count convention; single-node tree has height $0$).
  > **Convention Alert:** Some textbooks count *nodes* instead of *edges* for height (giving single-node height $= 1$). GATE problems usually clarify this, or use edge-count ($\text{height}(\text{single node}) = 0$). Always check!

### 3. Binary Trees and Their Special Shapes
A **Binary Tree** is a rooted tree in which every node has **at most two children**, explicitly distinguished as **left child** and **right child** (even if one is missing).

| Type | Definition | Key Property |
|---|---|---|
| **Full (Strict) Binary Tree** | Every node has either **0 or 2** children. | $l = i + 1$ (leaves = internal nodes + 1). |
| **Complete Binary Tree** | Every level except possibly the last is completely filled, and all nodes on the last level are as far **left** as possible. | Can be stored in an **array with zero wasted slots** (used for Binary Heaps!). |
| **Perfect Binary Tree** | All internal nodes have 2 children and all leaves are at the **same depth $h$**. | Total nodes $n = 2^{h+1} - 1$. |
| **Skewed Binary Tree** | Every node has at most 1 child (degenerate linked list). | Height $h = n - 1$ (worst case). |

### 4. Binary Search Trees (BST) & AVL Trees
A **Binary Search Tree (BST)** is a binary tree that satisfies the **BST Invariant** at every node $x$:
- Every key in $x$'s **left subtree** is **$< x.\text{key}$** (or $\le$, depending on duplicate policy).
- Every key in $x$'s **right subtree** is **$> x.\text{key}$**.

An **AVL Tree** (Adelson-Velsky and Landis) is a **self-balancing BST** where, for every node, the **Balance Factor**
$$\text{BF}(u) = \text{height}(\text{left}(u)) - \text{height}(\text{right}(u)) \in \{-1, 0, +1\}.$$
If an insertion or deletion violates this, local **rotations** restore balance in $O(1)$ per rotation, guaranteeing height $O(\log n)$ always.

### 5. Binary Heaps
A **Binary Heap** is a **Complete Binary Tree** satisfying the **Heap Property**:
- **Max-Heap**: For every node $i$ (except root), $A[\text{parent}(i)] \ge A[i]$ (maximum is at the root).
- **Min-Heap**: For every node $i$ (except root), $A[\text{parent}(i)] \le A[i]$ (minimum is at the root).

**Crucial distinction:** A BST orders keys *left < root < right* (global sorted order via inorder traversal). A Heap only orders keys *parent $\ge$ children* (partial order along root-to-leaf paths); siblings have **no** required order!

---

## C. Complete Conceptual Coverage

### 1. Binary Tree Traversals
Given a node `u`:
- **Preorder (NLR)**: Visit `u` $\to$ Traverse `u.left` $\to$ Traverse `u.right`. (Used to clone/serialize a tree, prefix expressions.)
- **Inorder (LNR)**: Traverse `u.left` $\to$ Visit `u` $\to$ Traverse `u.right`. (On a BST, produces keys in **sorted ascending order**!)
- **Postorder (LRN)**: Traverse `u.left` $\to$ Traverse `u.right` $\to$ Visit `u`. (Used to delete/free a tree bottom-up, postfix expressions, compute subtree sizes/heights.)
- **Level-Order (BFS)**: Visit nodes level by level using a **Queue**.

**Time & Space Complexity:** All four traversals visit each node once: **$\Theta(n)$ time**.
- Recursive DFS (Pre/In/Post) uses **$O(h)$** call-stack space ($O(\log n)$ balanced, $O(n)$ skewed).
- Level-order uses **$O(w)$** queue space, where $w$ is the maximum width of the tree (up to $\lceil n/2 \rceil = \Theta(n)$ for a complete binary tree).

#### Tree Reconstruction from Traversals
- **Preorder + Inorder** $\implies$ **Unique** binary tree! (`Pre[0]` is root; locate it in `In` to split left/right subtrees.)
- **Postorder + Inorder** $\implies$ **Unique** binary tree! (`Post[-1]` is root; locate it in `In` to split left/right subtrees.)
- **Preorder + Postorder** $\implies$ **NOT unique** in general! (A single child could be either left or right.) However, if the tree is known to be a **Full (Strict) Binary Tree**, then Pre + Post *does* uniquely determine the tree.

---

### 2. Binary Search Tree (BST) Operations

| Operation | Average Case (Random BST) | Worst Case (Skewed BST) |
|---|---|---|
| Search / Insert / Delete | $O(\log n)$ | $O(n)$ |
| Find Min / Max | $O(\log n)$ | $O(n)$ |
| Inorder Traversal (Sorted Output) | $\Theta(n)$ | $\Theta(n)$ |

#### BST Deletion (3 Cases)
To delete node `z`:
1. **Case 1 (`z` is a leaf)**: Simply remove `z` (set parent's child pointer to `NULL`).
2. **Case 2 (`z` has 1 child)**: Bypass `z` by connecting `z`'s parent directly to `z`'s single child.
3. **Case 3 (`z` has 2 children)**: Find `z`'s **Inorder Successor** (minimum node in `z.right`, i.e., go right once then all the way left) *or* **Inorder Predecessor** (maximum in `z.left`). Copy its key into `z`, then delete that successor/predecessor (which is guaranteed to have at most 1 child—reducing to Case 1 or 2!).

---

### 3. AVL Tree Rotations
When an insertion/deletion makes $|\text{BF}(z)| = 2$ at the lowest unbalanced ancestor $z$:
1. **LL Imbalance** (inserted in Left subtree of Left child of $z$): **Right Rotate($z$)** (1 rotation).
2. **RR Imbalance** (inserted in Right subtree of Right child of $z$): **Left Rotate($z$)** (1 rotation).
3. **LR Imbalance** (inserted in Right subtree of Left child $y$ of $z$): **Left Rotate($y$)**, then **Right Rotate($z$)** (2 rotations).
4. **RL Imbalance** (inserted in Left subtree of Right child $y$ of $z$): **Right Rotate($y$)**, then **Left Rotate($z$)** (2 rotations).

*Note on AVL Deletion:* Unlike insertion (which needs at most 1 single or double rotation to fix the entire tree), **deletion** in an AVL tree may require up to $O(\log n)$ rotations propagating back up to the root!

---

### 4. Binary Heaps & Priority Queues

#### Array Representation
- **0-indexed (`0` to `n-1`)** (used in C & Python `heapq`):
  - `parent(i) = (i - 1) // 2` (for $i > 0$)
  - `left(i) = 2 * i + 1`
  - `right(i) = 2 * i + 2`
  - **Leaves** are at indices $\lfloor n/2 \rfloor$ through $n - 1$.
- **1-indexed (`1` to `n`)** (used in CLRS):
  - `parent(i) = i // 2`, `left(i) = 2 * i`, `right(i) = 2 * i + 1`.

#### Core Heap Operations (on $n$ elements)
| Operation | Mechanism | Time Complexity |
|---|---|---|
| `find_max` / `find_min` | Return `A[0]` | $O(1)$ |
| `insert(x)` | Append at `A[n]`, **sift-up** (bubble up) while violating heap property | $O(\log n)$ |
| `extract_max()` / `extract_min()` | Save `A[0]`, move `A[n-1]` to `A[0]`, shrink size, **sift-down** (`heapify(0)`) | $O(\log n)$ |
| `build_heap(A)` (bottom-up) | Call `heapify(i)` from $i = \lfloor n/2 \rfloor - 1$ down to $0$ | **$\Theta(n)$** (NOT $O(n \log n)$!) |
| `heapsort(A)` | `build_heap` ($O(n)$) + $n-1$ `extract_max` ($O(n \log n)$) | $\Theta(n \log n)$, $O(1)$ extra space |

> **Python `heapq` Note:** Python's built-in `heapq` module implements a **Min-Heap** on a standard `list` (`heapq.heapify(L)` is $O(n)$ in-place; `heapq.heappush`, `heapq.heappop` are $O(\log n)$). To simulate a **Max-Heap** in Python for numbers, negate the keys (`-x`) on push and negate back on pop.

---

## D. Mathematical Treatment

### 1. Binary Tree Structural Identities
Let $n$ = total nodes, $i$ = internal nodes, $l$ = leaves, $h$ = height (edge-count).
1. **Nodes vs. Edges**: Every tree with $n \ge 1$ nodes has exactly $n - 1$ edges.
2. **Full Binary Tree Leaf Identity**: In a full binary tree, every internal node has degree 2 (2 children) and every leaf has 0 children.
   - Total edges = $2i$ (counting outgoing edges from internal nodes) = $n - 1$ (counting incoming edges to non-root nodes).
   - Also $n = i + l$.
   - Substituting $n$: $2i = (i + l) - 1 \implies \mathbf{l = i + 1}$ and $n = 2i + 1 = 2l - 1$.
3. **Height Bounds for $n$ Nodes**:
   - Maximum nodes at level $k$: $2^k$. Maximum total nodes in height $h$: $\sum_{k=0}^{h} 2^k = 2^{h+1} - 1 \ge n \implies h \ge \lceil \log_2(n+1) \rceil - 1 = \lfloor \log_2 n \rfloor$.
   - Minimum nodes in height $h$: $h + 1$ (skewed) $\implies h \le n - 1$.
   - Thus: $\lfloor \log_2 n \rfloor \le h \le n - 1$.

### 2. Number of Distinct Binary Trees (Catalan Numbers)
- **Unlabeled binary trees** with $n$ nodes: $C_n = \frac{1}{n+1}\binom{2n}{n}$.
  *(Derivation: Fix 1 node as root. Remaining $n-1$ nodes split as $k$ in left subtree and $n-1-k$ in right subtree, giving $C_n = \sum_{k=0}^{n-1} C_k C_{n-1-k}$, the Catalan recurrence!)*
- **Labeled binary trees** with $n$ distinct keys: $n! \cdot C_n = \frac{(2n)!}{(n+1)!}$.
- **Distinct BSTs** with $n$ distinct keys: **$C_n$** (because the BST property fixes the inorder sequence, so each unlabeled shape has only 1 valid key assignment!).

### 3. AVL Tree Height Bound (Fibonacci Derivation)
Let $N(h)$ be the **minimum** number of nodes in an AVL tree of height $h$.
- Base cases: $N(0) = 1$ (single root), $N(1) = 2$ (root + 1 child).
- To minimize nodes at height $h$ while keeping $|\text{BF}| \le 1$, one subtree must have height $h-1$ and the other must have height $h-2$:
  $$N(h) = N(h-1) + N(h-2) + 1.$$
- Compare with Fibonacci numbers ($F_1=1, F_2=1, F_3=2, \dots$): by induction, $N(h) = F_{h+3} - 1$.
- Since $F_k \approx \frac{\phi^k}{\sqrt{5}}$ where $\phi = \frac{1+\sqrt{5}}{2} \approx 1.618$:
  $$n \ge N(h) > \phi^h \implies h < \log_\phi(n) \approx 1.44 \log_2 n = \mathbf{O(\log n)}.$$
*(Numerical check: $N(0)=1, N(1)=2, N(2)=4, N(3)=7, N(4)=12, N(5)=20$.)*

### 4. Why Bottom-Up `build_heap` is $\Theta(n)$ (Not $O(n \log n)$)
In a heap of $n$ nodes, at height $h$ (measured *upward* from the leaves, so leaves have $h=0$ and root has $h = \lfloor \log_2 n \rfloor$), there are at most $\lceil n / 2^{h+1} \rceil$ nodes.
`heapify` on a node at height $h$ does at most $O(h)$ work. Summing over all heights:
$$T(n) = \sum_{h=0}^{\lfloor \log_2 n \rfloor} \left\lceil \frac{n}{2^{h+1}} \right\rceil c h \le c n \sum_{h=0}^{\infty} \frac{h}{2^{h+1}} = \frac{c n}{2} \sum_{h=0}^{\infty} \frac{h}{2^h}.$$
Using the identity $\sum_{h=0}^{\infty} h x^h = \frac{x}{(1-x)^2}$ for $|x| < 1$, at $x = 1/2$:
$$\sum_{h=0}^{\infty} \frac{h}{2^h} = \frac{1/2}{(1 - 1/2)^2} = 2.$$
Therefore, $T(n) \le \frac{cn}{2} \cdot 2 = cn = \mathbf{\Theta(n)}$.

---

## E. Worked Examples

### Example 1 (Beginner): Reconstructing a Binary Tree from Preorder & Inorder
Given:
- **Preorder**: `A B D E C F G`
- **Inorder**: `D B E A F C G`

**Step-by-step:**
1. First element of Preorder is `A` $\implies$ **Root = `A`**.
2. Find `A` in Inorder: `[D B E] A [F C G]`.
   - Left subtree has 3 nodes (`In: D B E`, `Pre: B D E`).
   - Right subtree has 3 nodes (`In: F C G`, `Pre: C F G`).
3. Left subtree: `Pre[0] = B` is root. In `D B E`, `D` is left of `B`, `E` is right of `B`.
4. Right subtree: `Pre[0] = C` is root. In `F C G`, `F` is left of `C`, `G` is right of `C`.
```
        A
       / \
      B   C
     / \ / \
    D  E F  G
```
**Postorder (LRN):** `D E B F G C A`.

### Example 2 (Intermediate): C BST Insertion & Inorder Trace
```c
struct Node {
    int key;
    struct Node *left, *right;
};

struct Node* insert(struct Node* root, int key) {
    if (root == NULL) {
        struct Node* n = (struct Node*)malloc(sizeof(struct Node));
        n->key = key; n->left = n->right = NULL;
        return n;
    }
    if (key < root->key)
        root->left = insert(root->left, key);
    else if (key > root->key)
        root->right = insert(root->right, key);
    return root;
}
```
**Trace:** Insert `30, 20, 40, 25`:
1. `insert(NULL, 30)` $\to$ creates `30`, returns its pointer.
2. `insert(30, 20)` $\to$ `20 < 30` $\to$ `30->left = insert(NULL, 20)` $\to$ `20` becomes left child of `30`.
3. `insert(30, 40)` $\to$ `40 > 30` $\to$ `40` becomes right child of `30`.
4. `insert(30, 25)` $\to$ `25 < 30` (go left to `20`) $\to$ `25 > 20` (go right to `NULL`) $\to$ `25` becomes right child of `20`.
Notice that **returning `struct Node*` and assigning `root->left = ...`** avoids needing a double pointer `struct Node**`!

### Example 3 (GATE-Level): AVL Insertion with LR Rotation
Insert `10, 20, 30, 15, 12` into an initially empty AVL tree:
1. Insert `10, 20, 30`: `10` has `BF = -2` (RR imbalance) $\to$ **Left Rotate(10)** $\to$ root is `20` (`left=10, right=30`).
2. Insert `15`: goes to `10.right`. `BF(10) = -1`, `BF(20) = +1`. Still balanced!
3. Insert `12`: goes to `15.left`. Now `BF(15) = +1`, `BF(10) = -2` (right-heavy at `10`, and `12` was inserted in the *left* subtree of `10`'s right child `15` $\implies$ **RL Imbalance** at `10`!).
4. Fix RL at `10`:
   - **Right Rotate(15)**: `12` becomes right child of `10`, and `15` becomes right child of `12`.
   - **Left Rotate(10)**: `12` rises to replace `10` (`12.left = 10`, `12.right = 15`).
   Final tree: root `20`, `20.left = 12` (`10`, `15`), `20.right = 30`. Every node has `BF = 0`!

### Example 4 (Tricky Python `heapq` Trace): Bottom-Up `build_heap` & Pop/Push
```python
import heapq

arr = [4, 1, 3, 2, 16, 9, 10, 14, 8, 7]
heapq.heapify(arr)  # Min-heap in-place, O(n)
x = heapq.heappop(arr)
heapq.heappush(arr, 5)
```
Let's trace **Max-Heap** on the same array `[4, 1, 3, 2, 16, 9, 10, 14, 8, 7]` (0-indexed, $n=10$):
- Last non-leaf index: $\lfloor 10/2 \rfloor - 1 = 4$.
- `i=4` (`16`): children `9,10` (`8, 7`) $\to$ `16` is largest, no swap.
- `i=3` (`2`): children `7,8` (`14, 8`) $\to$ swap `2` with `14` $\to$ `[4,1,3,14,16,9,10,2,8,7]`.
- `i=2` (`3`): children `5,6` (`9, 10`) $\to$ swap `3` with `10` $\to$ `[4,1,10,14,16,9,3,2,8,7]`.
- `i=1` (`1`): children `14, 16` $\to$ swap `1` with `16`, then `1` (at idx 4) with `8`? Wait: idx 4's children are `9, 10` (only idx 9 exists: `7`), so swap `1` with `7` $\to$ `[4,16,10,14,7,9,3,2,8,1]`.
- `i=0` (`4`): children `16, 10` $\to$ swap `4` with `16` (idx 1); at idx 1 children are `14, 7` $\to$ swap `4` with `14` (idx 3); at idx 3 children are `2, 8` $\to$ swap `4` with `8` (idx 8).
- **Final Max-Heap:** `[16, 14, 10, 8, 7, 9, 3, 2, 4, 1]`.

---

## F. GATE Problem-Solving Strategies

1. **BST vs. Heap Quick Filter**: If a question gives a tree array and asks "Is this a BST or a Max-Heap?", check **Inorder** for BST (must be strictly sorted) and **Parent $\ge$ Children** for Max-Heap.
2. **AVL Minimum Nodes Shortcut**: Memorize the first few $N(h)$ values: $1, 2, 4, 7, 12, 20, 33, 54, 88, 143$ for $h = 0, 1, \dots, 9$. If a GATE question asks "Maximum height of an AVL tree with 50 nodes", since $N(6)=33 \le 50 < 54=N(7)$, the max height is immediately **`6`**!
3. **2nd/3rd Largest in a Max-Heap**: In a Max-Heap, the largest element is at `A[0]`. The **2nd largest** must be one of `A[1]` or `A[2]` ($O(1)$!). The **3rd largest** must be in `{A[1], A[2], A[3], A[4], A[5], A[6]}` ($O(1)$!). However, finding the **minimum** in a Max-Heap takes $\Omega(n)$ because it can be at *any* of the $\lceil n/2 \rceil$ leaves.
4. **Preorder of a BST**: Given *only* the Preorder of a BST, you can uniquely reconstruct the BST! Why? Because Inorder of a BST is simply the sorted order of its elements!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1 (MCQ — ORIGINAL PRACTICE)
A **full (strict) binary tree** has `25` leaves. How many total nodes does it have?
- (A) `48`
- (B) `49`
- (C) `50`
- (D) `51`

**Solution:**
In a full binary tree, $l = i + 1 \implies i = l - 1 = 25 - 1 = 24$.
Total nodes $n = i + l = 24 + 25 = 49$ (equivalently, $2l - 1 = 49$).
**Answer: (B)**
*Why distractors are wrong:* (A) `48` is $2l-2$; (C) `50` is $2l$; (D) `51` uses $l = i - 1$.

### Q2 (MCQ — ORIGINAL PRACTICE)
Which of the following sequences **cannot** be the Preorder traversal of a Binary Search Tree?
- (A) `10, 5, 2, 8, 15, 12, 20`
- (B) `10, 5, 12, 8, 15`
- (C) `50, 30, 20, 40, 70, 60, 80`
- (D) `10, 20, 30, 40, 50`

**Solution:**
In a BST's Preorder (`Root, Left, Right`), once a key larger than `Root` appears (entering `Right` subtree), **no subsequent key can be smaller than `Root`**.
In **(B)**: `10` is root, `5` is in left subtree, `12 > 10` enters the right subtree of `10`, and then `8 < 10` appears! Impossible in a BST.
**Answer: (B)**
*Why distractors are wrong:* (A), (C), (D) all satisfy the BST split invariant at every subtree (and correspond to valid stack-obtainable permutations of their sorted order!).

### Q3 (MSQ — ORIGINAL PRACTICE)
Which of the following statements about Binary Heaps are **TRUE**?
- (A) Building a Max-Heap from an arbitrary array of $n$ elements using bottom-up `heapify` takes $\Theta(n)$ time.
- (B) Finding the minimum element in a Max-Heap of $n$ elements takes $O(\log n)$ time in the worst case.
- (C) In a 0-indexed Max-Heap of $n$ elements, all elements at indices $\lfloor n/2 \rfloor$ to $n-1$ are leaves.
- (D) Deleting an arbitrary element at a known index $i$ in a Min-Heap takes $O(\log n)$ time.

**Solution:**
- **(A) TRUE**: Proven in Section D.4 via $\sum h/2^{h+1}$.
- **(B) FALSE**: The minimum can be any of the $\lceil n/2 \rceil$ leaves, requiring $\Theta(n)$ scan.
- **(C) TRUE**: Left child of $\lfloor n/2 \rfloor$ is $2\lfloor n/2 \rfloor + 1 \ge n$, which is out of bounds.
- **(D) TRUE**: Replace `A[i]` with `A[n-1]`, shrink size, then either sift-up or sift-down as needed ($O(\log n)$).
**Answer: (A), (C), (D)**

### Q4 (NAT — ORIGINAL PRACTICE)
Consider the Max-Heap `H = [50, 30, 40, 10, 20, 35, 25]`. Perform two `extract_max()` operations, followed by `insert(45)`. What is the sum of the elements at indices `0` and `2` (0-indexed) in the resulting Max-Heap?

**Solution:**
1. Initial: `[50, 30, 40, 10, 20, 35, 25]`.
2. `extract_max()` #1: Remove `50`, move `25` to root $\to$ `[25, 30, 40, 10, 20, 35]`. Sift-down: swap `25` with `40` (idx 2), then `25` with `35` (idx 5) $\to$ `[40, 30, 35, 10, 20, 25]`.
3. `extract_max()` #2: Remove `40`, move `25` to root $\to$ `[25, 30, 35, 10, 20]`. Sift-down: swap `25` with `35` (idx 2) $\to$ `[35, 30, 25, 10, 20]`.
4. `insert(45)`: Append at idx 5 $\to$ `[35, 30, 25, 10, 20, 45]`. Sift-up: parent of idx 5 is idx 2 (`25 < 45`), swap $\to$ `[35, 30, 45, 10, 20, 25]`. Parent of idx 2 is idx 0 (`35 < 45`), swap $\to$ `[45, 30, 35, 10, 20, 25]`.
Indices `0` and `2` are `45` and `35`. Sum = $45 + 35 = 80$.
**Answer: `80`**

### Q5 (NAT — ORIGINAL PRACTICE)
What is the **maximum possible height** (counting edges, where a single-node tree has height `0`) of an AVL tree containing `30` nodes?

**Solution:**
Using $N(h)$ (minimum nodes for height $h$):
$N(0)=1, N(1)=2, N(2)=4, N(3)=7, N(4)=12, N(5)=20, N(6)=33$.
Since $N(5) = 20 \le 30 < 33 = N(6)$, an AVL tree of height $6$ requires at least $33$ nodes. Thus, with `30` nodes, the maximum height is `5`.
**Answer: `5`**

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q41` | CS 2024 | MCQ (2M) | Max-Heap Construction (Heapify) | `D` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q43` | CS 2024 | MCQ (2M) | Binary Min-Heap Maximum Element Position | `A` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q26` | CS 2025 | MSQ (1M) | Binary Search Tree (BST) Properties | `A;B` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q35` | CS 2025 | NAT (1M) | Height of Binary Min-Heap with 32 Keys | `5 to 5` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q23` | CS 2026 | MSQ (1M) | Non-Leaf Node Indices in Binary Min-Heap | `B;C` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q33` | CS 2026 | NAT (1M) | Maximum Height of a Full Binary Tree | `11 to 11` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q40` | CS 2026 | MCQ (2M) | Insertion Order into Complete BST | `D` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q62` | CS 2026 | NAT (2M) | BST Preorder to Postorder Traversal Position | `7 to 7` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Property Sheet
- **Full Binary Tree**: $l = i + 1$, $n = 2i + 1 = 2l - 1$.
- **Unlabeled Binary Trees / Distinct BSTs ($n$ nodes)**: $C_n = \frac{1}{n+1}\binom{2n}{n}$.
- **Unique Reconstruction**: (Pre + In) or (Post + In). Pre + Post is unique *only* for Full Binary Trees.
- **BST**: Inorder = sorted. Worst-case height $O(n)$; Delete with 2 children uses Inorder Successor/Predecessor.
- **AVL Tree**: $|\text{BF}| \le 1$; $N(h) = N(h-1) + N(h-2) + 1 \implies h < 1.44 \log_2 n$. Insertion: $\le 1$ single/double rotation; Deletion: up to $O(\log n)$ rotations.
- **Binary Heap**: Complete binary tree in array. `build_heap` = $\Theta(n)$, `insert` / `extract` = $O(\log n)$, `find_min` in Max-Heap = $\Theta(n)$.

### Common Mistakes to Avoid
1. Confusing `build_heap` ($O(n)$) with $n$ repeated `insert`s ($O(n \log n)$).
2. Mixing up edge-count height ($\text{height}(\text{single node}) = 0$) with node-count height ($\text{height}(\text{single node}) = 1$).
3. Thinking Preorder + Postorder uniquely defines any binary tree (it doesn't!).

### Quick Recall Questions
1. *Which traversal of a BST gives keys in non-decreasing order?* — **Inorder (LNR)**.
2. *In a 0-indexed array heap of size $n$, what is the parent of index $i$ ($i > 0$)?* — **$\lfloor (i-1)/2 \rfloor$**.
3. *How many distinct BSTs can be formed with 4 distinct keys?* — **$C_4 = 14$**.

---

## J. Mastery Test (15 Minutes | 10 Marks)

*Marking: Q1–Q2 carry 1 mark each (-0.33 for wrong MCQ). Q3–Q6 carry 2 marks each (-0.66 for wrong MCQ; 0 negative for NAT/MSQ).*

1. **[1M, MCQ]** Which pair of traversals is sufficient to uniquely reconstruct *any* binary tree with distinct node labels?
   (A) Preorder and Postorder (B) Preorder and Level-order (C) Postorder and Inorder (D) Level-order and Postorder
2. **[1M, MCQ]** What is the worst-case time complexity to search for the *largest* element in a Min-Heap of $n$ elements?
   (A) $O(1)$ (B) $O(\log n)$ (C) $O(n)$ (D) $O(n \log n)$
3. **[2M, NAT]** A binary tree has Inorder `B D A E C` and Postorder `D B E C A`. What is the number of nodes in the **left subtree** of the root?
4. **[2M, NAT]** How many distinct unlabeled binary trees exist with `5` nodes?
5. **[2M, MCQ]** Keys `10, 5, 15, 3, 7, 12, 20` are inserted in order into an empty BST. If `10` is deleted using its **inorder successor**, which key becomes the new root?
   (A) `5` (B) `7` (C) `12` (D) `15`
6. **[2M, MSQ]** Which of the following are **TRUE** about AVL trees?
   (A) Search, insert, and delete all run in $O(\log n)$ worst-case time.
   (B) An insertion can cause at most one single or double rotation.
   (C) A deletion can cause at most one single or double rotation.
   (D) An AVL tree with height $4$ (edge-count) has at least `12` nodes.

### Answer Key & Solutions
1. **(C)** Postorder identifies the root; Inorder splits left and right subtrees.
2. **(C)** The largest element in a Min-Heap must be a leaf, and there are $\lceil n/2 \rceil$ leaves to scan.
3. **`2`** — Root is `A` (last of Postorder). Left of `A` in Inorder is `B D` (2 nodes).
4. **`42`** — $C_5 = \frac{1}{6}\binom{10}{5} = 42$.
5. **(C)** Right subtree of `10` is `{15, 12, 20}`; its minimum (inorder successor of `10`) is `12`.
6. **(A), (B), (D)** — (C) is false because AVL deletion may require $O(\log n)$ rotations up to the root.

**Mastery Criteria:** Score $\ge 8/10$ without notes before moving to `03_Graphs_and_Traversals.md`.
