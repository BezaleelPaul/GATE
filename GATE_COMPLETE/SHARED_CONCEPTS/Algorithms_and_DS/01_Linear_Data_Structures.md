# Linear Data Structures: Arrays, Stacks, Queues, and Linked Lists

- **Syllabus IDs**: `CS-PDS-004`, `CS-PDS-005`, `DA-PDA-002`
- **Paper(s)**: Shared (`CS` + `DA`)
- **Sources**: `SRC-001`, `SRC-002`, `SRC-006`, `SRC-014`

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`SRC-001`, Section 4 — Programming and Data Structures)**: *"Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs."*
- **GATE DA (`SRC-002`, Section 4 — Programming, Data Structures and Algorithms)**: *"basic data structures: stacks, queues, linked lists, trees, hash tables;"*

### Unique Syllabus IDs
| Syllabus ID | Paper | Subtopic Focus |
|---|---|---|
| `CS-PDS-004` | CS | Stacks & Queues (Applications, Circular Queue) |
| `CS-PDS-005` | CS | Linked Lists (Singly, Doubly, Circular) |
| `DA-PDA-002` | DA | Linear DS (Stacks, Queues, Linked Lists) |

### Prerequisites
- C Programming fundamentals: pointers, `struct`, dynamic memory allocation (`malloc`/`free`) — `CS-PDS-001`, `CS-PDS-003`
- Python fundamentals: lists, references, mutability, object model — `DA-PDA-001`
- Asymptotic analysis ($O, \Omega, \Theta$) and amortized analysis basics — `CS-ALG-001`

### Related CS vs. DA Scope
- **GATE CS**: Heavy emphasis on C-level pointer manipulation (`struct node*`), memory layout of 1D/2D arrays (row-major vs. column-major address arithmetic), circular queue modulo conditions, stack-based expression evaluation/conversions, and exact time/space complexity of pointer operations.
- **GATE DA**: Emphasizes algorithmic behavior, abstract data type (ADT) operations, Python's `list` (dynamic array) vs. `collections.deque` (doubly-linked block list) performance characteristics, amortized $O(1)$ append, and applying stacks/queues in graph traversals and data pipelines.

---

## B. Fundamentals

### 1. Why Data Structures Exist
Computer memory (RAM) is a giant, flat, one-dimensional sequence of bytes, each identified by a numeric address. Yet real-world problems rarely look like flat byte arrays—we deal with undo histories, print job queues, playlists, and mathematical expressions.

A **Data Structure** is a systematic way of organizing and storing data in memory so that specific operations (access, insertion, deletion, search) can be performed efficiently.

An **Abstract Data Type (ADT)** specifies *what* operations are supported and their mathematical behavior (the interface), without specifying *how* they are implemented in memory.
- **Stack** and **Queue** are **ADTs**: they define rules on *where* you can insert and remove elements.
- **Array** and **Linked List** are **concrete physical representations**: they define *how* elements sit in RAM (contiguous vs. scattered with pointers).

### 2. Arrays: Contiguous Memory
An **array** is a collection of homogeneous elements (or fixed-size references in Python) stored at **contiguous** memory addresses.

**Why it exists:** Contiguous placement enables **$O(1)$ random access**. If the base address of element `0` is $B$ and each element occupies $w$ bytes, the address of element `i` is simply $B + i \times w$—a single multiply-and-add instruction, regardless of whether the array has 10 or 10 million elements.

**The trade-off:** Because elements are packed tightly next to each other, inserting or deleting in the middle requires shifting all subsequent elements, costing $O(n)$ time.

### 3. Linked Lists: Scattered Memory Connected by Pointers
A **linked list** stores each element inside a **node**, which contains the data plus one or more **pointers (references)** holding the memory address of neighboring nodes.

```
Singly Linked List:
[ head ] ---> [ 10 | * ] ---> [ 20 | * ] ---> [ 30 | NULL ]

Doubly Linked List:
[ head ] ---> [ NULL | 10 | * ] <===> [ * | 20 | * ] <===> [ * | 30 | NULL ]
```

**Why it exists:** By decoupling logical order from physical adjacency, inserting or deleting a node at a known position requires only rewiring $O(1)$ pointers—no shifting! The trade-off is losing $O(1)$ random access: reaching the $k$-th node requires following $k$ pointers sequentially ($O(k)$ time), plus extra memory per node for pointers and poor CPU cache locality.

### 4. Stacks: Last-In, First-Out (LIFO)
A **stack** is a restricted linear ADT where insertions (`push`) and deletions (`pop`) occur only at one end, called the **top**.

**Intuition:** Think of a stack of plates in a cafeteria. You place a new plate on top (`push`) and take the top plate off (`pop`). The last plate placed is the first one removed (**LIFO**).

**Why it exists:** Whenever a process must remember pending tasks in reverse order of arrival—such as nested function calls (the **call stack**), matching parentheses, browser "Back" history, or Depth-First Search (DFS)—a stack is the exact mathematical model.

### 5. Queues: First-In, First-Out (FIFO)
A **queue** is a restricted linear ADT where insertions (`enqueue`) occur at the **rear** (tail) and deletions (`dequeue`) occur at the **front** (head).

**Intuition:** A ticket counter line. The first person to join the line is the first person served (**FIFO**).

**Why it exists:** Queues model fairness, buffering, and level-by-level exploration—such as CPU ready queues, I/O buffers, producer-consumer pipelines, and Breadth-First Search (BFS).

---

## C. Complete Conceptual Coverage

### 1. Arrays (1D, 2D, and Dynamic Arrays)

#### Static 1D and 2D Arrays (C Model)
In C, `int A[10];` allocates $10 \times \text{sizeof(int)}$ contiguous bytes.
For a 2D array `int M[R][C];` with $R$ rows and $C$ columns, RAM is still 1D, so the compiler must linearize 2D coordinates $(i, j)$ into a 1D offset:
1. **Row-Major Order** (used by **C, C++, Python/NumPy default**): Rows are laid out one after another. All elements of row $0$, then row $1$, etc.
2. **Column-Major Order** (used by **Fortran, MATLAB, R**): Columns are laid out one after another.

#### Dynamic Arrays (Python `list` / C++ `std::vector`)
A static array has fixed capacity. A **dynamic array** allocates a contiguous buffer of capacity $C$. When size $n$ reaches $C$, it allocates a new buffer of size $2C$ (geometric growth), copies the $n$ elements, and frees the old buffer.
- **Python `list` nuance**: A Python `list` is a dynamic array of **object pointers** (`PyObject*`), not raw integers! Even `a = [1, 2, 3]` stores 3 pointers (8 bytes each on 64-bit systems) pointing to `int` objects on the heap. That is why a single Python `list` can hold heterogeneous types `[1, "hi", 3.5]`, and why `a[i]` is $O(1)$ pointer dereference.

---

### 2. Stacks

#### Core Operations & Complexities
| Operation | Meaning | Array / Python `list` | Singly Linked List (at head) |
|---|---|---|---|
| `push(x)` | Insert `x` at top | $O(1)$ amortized (dynamic) / $O(1)$ (fixed) | $O(1)$ |
| `pop()` | Remove & return top | $O(1)$ | $O(1)$ |
| `peek()` / `top()` | Return top without removing | $O(1)$ | $O(1)$ |
| `isEmpty()` | Check if size == 0 | $O(1)$ | $O(1)$ |

**Edge Cases:**
- **Stack Overflow**: Calling `push` on a full fixed-capacity array stack.
- **Stack Underflow**: Calling `pop` or `peek` on an empty stack.

#### Key Applications (High-Yield for GATE)
1. **Balanced Parentheses / Delimiters**: Push opening brackets `(`, `[`, `{`. On a closing bracket, pop and verify it matches the type. Valid iff no mismatch occurs and stack is empty at the end.
2. **Infix, Postfix (Reverse Polish), and Prefix (Polish) Expressions**:
   - **Infix**: `A + B` (ambiguous without precedence & associativity rules).
   - **Postfix**: `A B +` (unambiguous, no parentheses needed, evaluated left-to-right with one stack).
   - **Prefix**: `+ A B` (unambiguous, evaluated right-to-left with one stack).
3. **Infix-to-Postfix Conversion (Shunting-Yard Rule)**:
   Scan tokens left-to-right:
   - **Operand**: Append directly to output.
   - **`(`**: Push onto operator stack.
   - **`)`**: Pop and output until `(` is reached; discard `(`.
   - **Operator `op`**: While stack is non-empty, top is not `(`, and:
     $$\text{prec}(\text{top}) > \text{prec}(\text{op}) \quad \text{OR} \quad \big(\text{prec}(\text{top}) == \text{prec}(\text{op}) \text{ and } \text{op} \text{ is left-associative}\big)$$
     pop `top` to output. Then push `op`.
   - **End of input**: Pop all remaining operators to output.
4. **Function Call Stack & Recursion**: Each function call pushes a **stack frame** (return address, parameters, local variables). Deep recursion without tail-call optimization causes **Stack Overflow** ($\Theta(\text{depth})$ space).

---

### 3. Queues and Circular Queues

#### Why Linear Array Queues Fail
If we implement a queue in an array `Q[0..N-1]` with `front` and `rear` moving forward on `dequeue` and `enqueue`, after $N$ enqueues and $N$ dequeues, `rear == N - 1` even though the array is completely empty!

#### Circular Queue (Ring Buffer)
We wrap indices around modulo $N$ using `(idx + 1) % N`.
There are **two standard ways** to distinguish **Full** from **Empty** when `front == rear` could otherwise mean either:

1. **Method 1: Sacrifice 1 slot** (array of size $N$ holds at most $N - 1$ elements):
   - Initialize: `front = 0, rear = 0`
   - **Empty**: `front == rear`
   - **Full**: `(rear + 1) % N == front`
   - **Enqueue(x)**: Check full; else `Q[rear] = x; rear = (rear + 1) % N;` (or advance `rear` first if `rear` points to last element; always check the convention in the question!).
   - **Dequeue()**: Check empty; else `x = Q[front]; front = (front + 1) % N; return x;`
2. **Method 2: Maintain an explicit `count` variable** (holds all $N$ elements):
   - Empty: `count == 0`, Full: `count == N`.

#### Variants of Queues
- **Deque (Double-Ended Queue)**: Insertion and deletion at *both* front and rear in $O(1)$. Python's `collections.deque` implements this via a doubly-linked list of fixed-size blocks (`append`, `appendleft`, `pop`, `popleft` are all $O(1)$).
  > **Warning (DA Trap):** Never use Python's `list.pop(0)` or `list.insert(0, x)` to implement a queue! That shifts all $n$ elements and takes $O(n)$ time. Use `collections.deque`.
- **Priority Queue**: Elements are removed by priority (highest/lowest key), not arrival order. Typically implemented with a **Binary Heap** ($O(\log n)$ insert/extract).

#### Implementing Queue Using Two Stacks (and Stack Using Two Queues)
- **Queue via 2 Stacks (`in_stack`, `out_stack`)**:
  - `enqueue(x)`: `in_stack.push(x)` — $O(1)$
  - `dequeue()`: If `out_stack` is empty, pop all elements from `in_stack` and push to `out_stack`. Then `out_stack.pop()`.
  - **Amortized complexity**: Every element is pushed at most twice and popped at most twice across its lifetime $\implies$ **$O(1)$ amortized** per operation (worst-case $O(n)$ for a single `dequeue`).
- **Stack via 2 Queues**: Either `push` is $O(n)$ and `pop` is $O(1)$, or `push` is $O(1)$ and `pop` is $O(n)$.

---

### 4. Linked Lists (Singly, Doubly, Circular)

#### Comparison of Linked List Types and Array
| Operation | Dynamic Array | Singly LL (head only) | Singly LL (head + tail) | Doubly LL (head + tail) |
|---|---|---|---|---|
| Access $k$-th element | $O(1)$ | $O(k)$ | $O(k)$ | $O(k)$ |
| Insert at front | $O(n)$ | $O(1)$ | $O(1)$ | $O(1)$ |
| Delete at front | $O(n)$ | $O(1)$ | $O(1)$ | $O(1)$ |
| Insert at end | $O(1)$ amort. | $O(n)$ | $O(1)$ | $O(1)$ |
| Delete at end | $O(1)$ | $O(n)$ | **$O(n)$** (need prev!) | $O(1)$ |
| Delete given node pointer `p` | $O(n)$ | $O(n)$ (unless copy-next trick) | $O(n)$ | $O(1)$ |
| Extra space per element | $0$ (aside from slack) | $1$ pointer | $1$ pointer | $2$ pointers |

> **Critical GATE Detail:** Even with a `tail` pointer, **deleting the last node of a singly linked list takes $\Theta(n)$ time**, because you must traverse from `head` to find the node *before* `tail` so you can set its `next = NULL`. A **doubly linked list** solves this in $O(1)$ using `tail->prev`.

#### Circular Linked List
The last node's `next` points back to `head` (instead of `NULL`).
- **Advantage with a single `tail` pointer**: Maintaining just *one* pointer `tail` gives $O(1)$ access to **both** the rear (`tail`) and the front (`tail->next`)! This makes a circular singly linked list ideal for implementing a queue with a single pointer.
- **Trap**: Traversal loops must use `do { ... } while (curr != head);` (after checking `head != NULL`) instead of `while (curr != NULL)`, otherwise you get an infinite loop.

#### Classic Pointer Algorithms
1. **Reversing a Singly Linked List** ($O(n)$ time, $O(1)$ space): Maintain `prev = NULL, curr = head, next = NULL`. At each step: save `next = curr->next`, point `curr->next = prev`, advance `prev = curr; curr = next`.
2. **Floyd's Cycle Detection (Tortoise and Hare)** ($O(n)$ time, $O(1)$ space): `slow` moves 1 step, `fast` moves 2 steps. If there is a cycle, `fast` catches `slow` inside the cycle. To find the cycle's entry point: reset `slow = head`, keep `fast` at meeting point, advance both 1 step at a time—they meet at the cycle start.

---

## D. Mathematical Treatment

### 1. 2D Array Address Arithmetic (Exact Derivation)
Let array $M$ have row indices $L_r \le i \le U_r$ and column indices $L_c \le j \le U_c$.
Number of rows: $R = U_r - L_r + 1$.
Number of columns: $C = U_c - L_c + 1$.
Let base address be $B$ and element size be $w$ bytes.

- **Row-Major Order**: To reach $(i, j)$, we skip $(i - L_r)$ complete rows (each of length $C$ elements), plus $(j - L_c)$ elements in row $i$:
  $$\text{Addr}_{\text{row}}(M[i][j]) = B + \big((i - L_r) \cdot C + (j - L_c)\big) \times w$$
- **Column-Major Order**: To reach $(i, j)$, we skip $(j - L_c)$ complete columns (each of length $R$ elements), plus $(i - L_r)$ elements in column $j$:
  $$\text{Addr}_{\text{col}}(M[i][j]) = B + \big((j - L_c) \cdot R + (i - L_r)\big) \times w$$

**Numerical Example:** Let `int A[10][20]` (0-indexed, $w = 4$ bytes) start at $B = 1000$. Find `A[3][7]`.
- Row-major: $1000 + (3 \times 20 + 7) \times 4 = 1000 + 67 \times 4 = 1268$.
- Column-major: $1000 + (7 \times 10 + 3) \times 4 = 1000 + 73 \times 4 = 1292$.

### 2. Amortized Analysis of Dynamic Array Doubling
Suppose we start with capacity $1$ and perform $n$ `append` operations, doubling capacity whenever $n$ exceeds current capacity ($1 \to 2 \to 4 \to \dots \to 2^k$, where $2^{k-1} < n \le 2^k$).
- Normal append cost: $1$ unit.
- Resize at size $2^j$: copies $2^j$ elements.
Total cost $T(n)$ for $n$ appends:
$$T(n) = n + \sum_{j=0}^{\lfloor \log_2(n-1) \rfloor} 2^j < n + 2n = 3n$$
Therefore, the **amortized cost per append** is $\frac{T(n)}{n} < 3 = \Theta(1)$.
*(Note: If you grow by a fixed constant $+c$ instead of multiplying by $2$, resizing happens $\approx n/c$ times, giving $\sum_{k=1}^{n/c} kc = \Theta(n^2)$ total, or $\Theta(n)$ amortized per append!)*

### 3. Circular Queue Modulo Formula
For a circular buffer of size $N$ with indices $0, \dots, N-1$, where `front` points to the first element and `rear` points to the last occupied element (non-empty):
$$\text{Number of elements} = \big(\text{rear} - \text{front} + N\big) \bmod N + 1$$
If `rear` points to the *next free slot* (and 1 slot is kept empty):
$$\text{Number of elements} = \big(\text{rear} - \text{front} + N\big) \bmod N$$
**Numerical Check:** $N = 5$, `front = 3`, `rear = 1` (occupied slots are $3, 4, 0, 1$).
$(1 - 3 + 5) \bmod 5 + 1 = 3 \bmod 5 + 1 = 4$ elements. Exact!

### 4. Number of Stack-Sortable Permutations (Catalan Numbers)
Given $n$ distinct elements $1, 2, \dots, n$ arriving in order at a stack, how many distinct output permutations can be generated using `push` and `pop`?
Each valid sequence corresponds to $n$ pushes (`+1`) and $n$ pops (`-1`) such that the prefix sum never goes negative (valid balanced parentheses). By the reflection principle, the count is the **$n$-th Catalan number**:
$$C_n = \frac{1}{n+1} \binom{2n}{n}$$
For $n = 4$: $C_4 = \frac{1}{5} \binom{8}{4} = \frac{70}{5} = 14$ valid permutations (out of $4! = 24$ total).
**Characterization of invalid permutation:** A permutation is *not* stack-obtainable iff it contains a **231-pattern** (there exist indices $i < j < k$ with $p_k < p_i < p_j$—e.g., `3, 1, 2` cannot be produced from `1, 2, 3`, wait: `3, 1, 2`: push 1,2,3; pop 3; now 2 is on top of 1, so 1 cannot be popped before 2!).

---

## E. Worked Examples

### Example 1 (Beginner): C Singly Linked List Insertion & Line-by-Line Trace
```c
#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

void mystery(struct Node** head_ref, int val) {
    struct Node* new_node = (struct Node*)malloc(sizeof(struct Node));
    new_node->data = val;
    new_node->next = *head_ref;
    *head_ref = new_node;
}
```
**Trace:** Suppose `head` points to node `[10 | NULL]` at address `0x200`. We call `mystery(&head, 5)`.
1. `head_ref` holds `&head` (address of the caller's `head` pointer, say `0x100`).
2. `malloc` allocates a new node on the heap, say at `0x300`.
3. `new_node->data = 5` sets data at `0x300` to `5`.
4. `new_node->next = *head_ref` sets `0x300->next` to `0x200` (the old `head`).
5. `*head_ref = new_node` updates `head` at `0x100` to `0x300`.
**Result:** List becomes `5 -> 10 -> NULL`. Notice why **double pointer `struct Node**`** was needed: in C, arguments are passed by value, so passing `struct Node* head` would only modify a local copy of `head`, leaving the caller's `head` unchanged!

### Example 2 (Intermediate): Infix to Postfix with Right-Associative Operator
Convert `A + B * ( C - D ) / E ^ F ^ G` to postfix.
Precedence: `^` (3, right-assoc) > `*`, `/` (2, left-assoc) > `+`, `-` (1, left-assoc).

| Token | Action | Stack | Output |
|---|---|---|---|
| `A` | Operand | `[]` | `A` |
| `+` | Push `+` | `[+]` | `A` |
| `B` | Operand | `[+]` | `A B` |
| `*` | `prec(*) > prec(+)`, push | `[+, *]` | `A B` |
| `(` | Push `(` | `[+, *, (]` | `A B` |
| `C` | Operand | `[+, *, (]` | `A B C` |
| `-` | Push `-` | `[+, *, (, -]` | `A B C` |
| `D` | Operand | `[+, *, (, -]` | `A B C D` |
| `)` | Pop until `(` | `[+, *]` | `A B C D -` |
| `/` | `prec(*) == prec(/)` (left), pop `*`; push `/` | `[+, /]` | `A B C D - *` |
| `E` | Operand | `[+, /]` | `A B C D - * E` |
| `^` | `prec(^) > prec(/)`, push | `[+, /, ^]` | `A B C D - * E` |
| `F` | Operand | `[+, /, ^]` | `A B C D - * E F` |
| `^` | `prec(^) == prec(^)` (right!), push `^` | `[+, /, ^, ^]` | `A B C D - * E F` |
| `G` | Operand | `[+, /, ^, ^]` | `A B C D - * E F G` |
| END | Pop all | `[]` | `A B C D - * E F G ^ ^ / +` |

### Example 3 (GATE-Level): Postfix Evaluation Trace
Evaluate `6 2 3 + - 3 8 2 / + * 2 ^ 3 +` (where `/` is integer division and `^` is exponentiation).
1. Push `6, 2, 3` $\to$ `[6, 2, 3]`
2. `+`: pop `3` (right), `2` (left) $\to 2 + 3 = 5 \to$ `[6, 5]`
3. `-`: pop `5` (right), `6` (left) $\to 6 - 5 = 1 \to$ `[1]` (Order matters: `a - b`, not `b - a`!)
4. Push `3, 8, 2` $\to$ `[1, 3, 8, 2]`
5. `/`: $8 // 2 = 4 \to$ `[1, 3, 4]`
6. `+`: $3 + 4 = 7 \to$ `[1, 7]`
7. `*`: $1 \times 7 = 7 \to$ `[7]`
8. Push `2` $\to$ `[7, 2]`
9. `^`: $7^2 = 49 \to$ `[49]`
10. Push `3` $\to$ `[49, 3]`
11. `+`: $49 + 3 = 52 \to$ **`52`**.

### Example 4 (Tricky Python Reference & `deque` Trace)
```python
from collections import deque

def trace_demo():
    a = [1, 2]
    q = deque([a])
    a.append(3)
    b = q.popleft()
    b.append(4)
    return a, len(q)
```
**Line-by-Line Trace (Python Object Model):**
1. `a = [1, 2]`: `a` references list object $L_1 = [1, 2]$.
2. `q = deque([a])`: `q` holds a reference to $L_1$ (shallow copy of references, NOT a deep copy of `a`!).
3. `a.append(3)`: Mutates $L_1$ in place to `[1, 2, 3]`.
4. `b = q.popleft()`: Removes the reference from `q` and binds `b` to $L_1$. Now `q` is empty (`len(q) == 0`).
5. `b.append(4)`: Mutates $L_1$ in place to `[1, 2, 3, 4]`.
6. **Return:** `([1, 2, 3, 4], 0)`. Both `a` and `b` alias the same list object!

---

## F. GATE Problem-Solving Strategies

1. **Postfix/Prefix Operand Order Trap**: When evaluating `a b -` or `a b /`, the *first* popped item is the **right** operand (`b`), and the *second* popped item is the **left** operand (`a`). Reversing them is the #1 careless error.
2. **Circular Queue Boundary Check**: Always read the problem's exact definition of `front` and `rear` (does `front` point to the first element or one before it? Is `0`-indexed or `1`-indexed? Is 1 slot wasted?). Test with $N=2$ or $N=3$ on paper in 10 seconds to be 100% certain.
3. **Stack-Obtainable Permutation Shortcut**: To check if a permutation of $1..n$ is stack-obtainable, scan for any element $x$ followed later by $y$ and $z$ where $z < x < y$ (a `2-3-1` relative pattern, e.g., `4` followed later by `1` then `2` is `4-1-2` which is `3-1-2`!). If such a triple exists, the permutation is **impossible**.
4. **C Pointer Questions**: Draw boxes with hex addresses (`0x100`, `0x200`). Never trace pointers in your head! Check for `NULL` dereferences on empty list or 1-node list edge cases.
5. **Time Complexity of Linked List vs. Array**: Remember that "insert at position $i$" has two parts: *finding* position $i$ ($O(i)$ in LL, $O(1)$ in array) + *performing* the insert ($O(1)$ in LL, $O(n-i)$ in array).

---

## G. Practice (ORIGINAL PRACTICE)

### Q1 (MCQ — ORIGINAL PRACTICE)
Consider a 2D array `double M[12][15]` stored in **column-major** order with base address `2000` (each `double` is `8` bytes, 0-indexed). What is the address of `M[5][4]`?
- (A) `2512`
- (B) `2424`
- (C) `2632`
- (D) `2400`

**Solution:**
Column-major formula: $B + (j \cdot R + i) \times w$. Here $B = 2000$, $R = 12$, $C = 15$, $i = 5$, $j = 4$, $w = 8$.
$$\text{Addr} = 2000 + (4 \times 12 + 5) \times 8 = 2000 + (48 + 5) \times 8 = 2000 + 53 \times 8 = 2000 + 424 = 2424.$$
**Answer: (B)**
*Why distractors are wrong:* (A) `2512` uses row-major: $2000 + (5 \times 15 + 4)\times 8 = 2632$ (that's C!), and `2512` swaps $R$ and $C$ or off-by-one. (D) `2400` forgets `+ i` ($4 \times 12 \times 8 = 384$, or $50 \times 8$).

### Q2 (MCQ — ORIGINAL PRACTICE)
Which of the following permutations of `{1, 2, 3, 4, 5}` **cannot** be obtained as the output of a stack when elements are pushed in the order `1, 2, 3, 4, 5`?
- (A) `3, 2, 1, 5, 4`
- (B) `2, 4, 3, 5, 1`
- (C) `4, 2, 3, 1, 5`
- (D) `1, 5, 4, 3, 2`

**Solution:**
Check for a `3-1-2` pattern (an element $x$, followed later by $z < y < x$? No: $x$ is largest, followed later by $z$ then $y$ with $z < y < x$!).
In **(C)** `4, 2, 3, 1, 5`: look at the subsequence `4, 2, 3`. Here `4` is pushed (meaning `1, 2, 3, 4` were all pushed), `4` is popped. Now the stack has `[1, 2, 3]` with `3` on top. It is **impossible** to pop `2` before `3`!
**Answer: (C)**
*Why distractors are wrong:* (A) push 1,2,3, pop 3,2,1, push 4,5, pop 5,4. (B) push 1,2, pop 2, push 3,4, pop 4,3, push 5, pop 5,1. (D) push 1, pop 1, push 2,3,4,5, pop 5,4,3,2.

### Q3 (MSQ — ORIGINAL PRACTICE)
Which of the following statements about data structures are **TRUE**?
- (A) Deleting the last node of a singly linked list with both `head` and `tail` pointers takes $\Theta(n)$ time in the worst case.
- (B) A circular queue implemented in an array of size $N$ using 1 empty slot can store at most $N-1$ elements.
- (C) In Python, `list.pop(0)` and `collections.deque.popleft()` both run in $O(1)$ time.
- (D) A queue implemented using two stacks has $O(1)$ amortized time per `enqueue` and `dequeue`.

**Solution:**
- **(A) TRUE**: With a singly linked list, `tail` has no `prev` pointer, so updating `tail` requires finding the second-to-last node by traversing from `head` ($\Theta(n)$).
- **(B) TRUE**: Sacrificing 1 slot leaves `(rear + 1) % N == front` as the full condition, capping capacity at $N-1$.
- **(C) FALSE**: `list.pop(0)` shifts $n-1$ pointers left, taking $\Theta(n)$ time; only `deque.popleft()` is $O(1)$.
- **(D) TRUE**: Each element is moved from `in_stack` to `out_stack` at most once.
**Answer: (A), (B), (D)**

### Q4 (NAT — ORIGINAL PRACTICE)
A circular queue is implemented using an array of size `N = 8` (indices `0` to `7`), with `front` pointing to the first element and `rear` pointing to the last occupied element. Currently `front = 6` and `rear = 2`. How many elements are currently in the queue?

**Solution:**
Occupied indices from `front = 6` wrapping around to `rear = 2` are: `6, 7, 0, 1, 2`.
By formula: $(2 - 6 + 8) \bmod 8 + 1 = 4 + 1 = 5$.
**Answer: `5`**

### Q5 (NAT — ORIGINAL PRACTICE)
Evaluate the following postfix expression (where `/` is integer division):
`10 2 3 * + 4 2 - /`

**Solution:**
- `2 3 *` $\to 6$. Stack: `[10, 6]`
- `+` $\to 10 + 6 = 16$. Stack: `[16]`
- `4 2 -` $\to 4 - 2 = 2$. Stack: `[16, 2]`
- `/` $\to 16 // 2 = 8$.
**Answer: `8`**

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2026-Q39` | CS 2026 | MCQ (2M) | Recursive Singly Linked List Length in C | `B` | `PYQ_DATABASE/CS/CS_2026.md` |
| `DA-2025-Q18` | DA 2025 | MCQ (1M) | Hash Table with Linear Probing | `D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q64` | DA 2025 | NAT (2M) | Stack Pseudocode Execution Trace | `24 to 24` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q25` | DA 2026 | MSQ (1M) | Binary Tree Reconstruction from Pre-order & In-order | `A;B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary & Property Sheet
- **1D Array**: $\text{Addr}(A[i]) = B + (i - L) \cdot w$. Random access $O(1)$, mid-insert/delete $O(n)$.
- **2D Array**:
  - Row-major: $B + ((i - L_r)C + (j - L_c)) \cdot w$
  - Col-major: $B + ((j - L_c)R + (i - L_r)) \cdot w$
- **Dynamic Array**: Doubling on full $\implies O(1)$ amortized append. Fixed $+c$ growth $\implies \Theta(n)$ amortized append.
- **Stack (LIFO)**: `push`/`pop`/`peek` in $O(1)$. Used for recursion, expression conversion/evaluation, DFS, parenthesis matching. $n$ elements yield $C_n = \frac{1}{n+1}\binom{2n}{n}$ stack permutations.
- **Circular Queue (FIFO)**: Wrap via `(idx + 1) % N`. Full condition (1-slot wasted): `(rear + 1) % N == front`. Python: use `collections.deque`, never `list.pop(0)`.
- **Linked Lists**: Singly LL delete-at-tail is $\Theta(n)$ even with `tail`; Doubly LL is $O(1)$. Circular LL with single `tail` pointer gives $O(1)$ enqueue and dequeue!

### Common Mistakes to Avoid
1. Forgetting that `a b -` in postfix means `a - b`, not `b - a`.
2. Treating `^` (exponentiation) as left-associative instead of right-associative.
3. Assuming a `tail` pointer in a *singly* linked list makes `delete_last` $O(1)$ (it's still $O(n)$).
4. Using `list.pop(0)` in Python for a queue ($O(n)$ instead of $O(1)$).

### Quick Recall Questions
1. *What is the minimum number of queues needed to implement a stack?* — **2 queues** (or 1 queue by rotating $n-1$ elements on every push).
2. *In Floyd's cycle detection, what are the time and space complexities?* — **$O(n)$ time, $O(1)$ space**.
3. *Why does C need `struct Node**` to update `head` inside a function?* — Because C passes pointers by value; modifying the caller's `head` requires its address.

---

## J. Mastery Test (15 Minutes | 10 Marks)

*Marking: Q1–Q3 carry 1 mark each (-0.33 for wrong MCQ). Q4–Q5 carry 2 marks each (-0.66 for wrong MCQ; 0 negative for NAT/MSQ).*

1. **[1M, MCQ]** Which data structure is used by a compiler to convert an infix expression with parentheses and operator precedences into postfix form?
   (A) Queue (B) Stack (C) Binary Heap (D) Circular Linked List
2. **[1M, MCQ]** What is the worst-case time complexity of deleting the *last* node of a singly linked list of $n$ nodes if you are given both `head` and `tail` pointers?
   (A) $O(1)$ (B) $O(\log n)$ (C) $O(n)$ (D) $O(n \log n)$
3. **[1M, MCQ]** In a circular queue of capacity `N` (array size `N+1`, 1 slot unused) with `front` at the first element and `rear` at the next free slot, when is the queue full?
   (A) `front == rear` (B) `(rear + 1) % (N + 1) == front` (C) `(front + 1) % (N + 1) == rear` (D) `rear == N`
4. **[2M, NAT]** How many distinct output permutations can be generated by a stack from the input sequence `1, 2, 3, 4, 5`?
5. **[2M, NAT]** Consider an array `int A[8][10]` (`sizeof(int) = 4`, base `1000`, 0-indexed) in **row-major** order. What is the address of `A[4][6]`?
6. **[3M, MSQ]** Which of the following are **TRUE** about Python's `list` and `collections.deque`?
   (A) `list.append(x)` has $O(1)$ amortized time complexity.
   (B) `deque[k]` (random indexing) has $O(1)$ worst-case time complexity.
   (C) `deque.popleft()` has $O(1)$ time complexity.
   (D) `list.insert(0, x)` has $O(n)$ worst-case time complexity.

### Answer Key & Solutions
1. **(B)** Stack holds operators and `(` according to precedence/associativity.
2. **(C)** You need the predecessor of `tail`, which requires an $O(n)$ traversal from `head`.
3. **(B)** Advancing `rear` by 1 modulo `N+1` would collide with `front`.
4. **`42`** — $C_5 = \frac{1}{6}\binom{10}{5} = \frac{252}{6} = 42$.
5. **`1184`** — $1000 + (4 \times 10 + 6) \times 4 = 1000 + 46 \times 4 = 1184$.
6. **(A), (C), (D)** — (B) is false because `deque` is a doubly-linked list of blocks, so indexing `deque[k]` takes $O(n)$ time!

**Mastery Criteria:** Score $\ge 8/10$ without notes before moving to `02_Trees_BST_and_Heaps.md`.
