# 03. Arrays, Strings, and C Linear Data Structures

- **Syllabus IDs**: `CS-PDS-003` (with shared ADT links to `CS-PDS-004`, `CS-PDS-005` / `SHARED-ADS-SQ`, `SHARED-ADS-LL`)
- **Paper(s)**: CS
- **Sources**: `SRC-001`, `SRC-006`, `SRC-014`, `SRC-018`

---

## A. Syllabus Mapping

- **Official Syllabus Wording (GATE 2027 CS — Section 4: Programming and Data Structures)**:
  > *"Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs."*
- **Unique Syllabus ID**: `CS-PDS-003` (Arrays & Strings: Row/Column Major, Pointer Arithmetic, and C-level Linear DS implementation)
- **Prerequisites**:
  - [01. C Programming, Pointers, and Memory Model](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/GATE_CS/Programming_and_Data_Structures/01_C_Programming_and_Pointers.md) (`CS-PDS-001`) — pointer arithmetic, array decay, `malloc`/`free`, `struct`.
- **Related CS/DA Topics**:
  - **Shared Concept Module (ADT & Algorithmic Depth)**: [01. Linear Data Structures: Arrays, Stacks, Queues, and Linked Lists](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/SHARED_CONCEPTS/Algorithms_and_DS/01_Linear_Data_Structures.md) (`SHARED-ADS-SQ`, `SHARED-ADS-LL`) — covers Stack applications (infix/postfix, parentheses), Circular Queue modular arithmetic, Queue-using-2-Stacks, Floyd's cycle detection, and ADT complexities for both CS and DA.
  - **CS-Specific Depth Here**: Memory address calculation in 1D/2D/3D arrays (Row-Major vs. Column-Major with arbitrary lower bounds), C 2D array pointer decay (`int (*)[C]` vs `int **`), null-terminated C strings (`'\0'`), and C `struct`-based pointer manipulation (`struct Node **head`).

---

## B. Fundamentals

### 1. Why Linearization Matters
RAM is **1-dimensional**—a single flat sequence of byte addresses `0, 1, 2, ...`. However, programs frequently work with **2D tables** (matrices, images) and **3D grids** (tensors, voxel spaces). To store a multi-dimensional array in 1D RAM, the compiler must **linearize** (flatten) it using a deterministic mapping from $(i, j, \dots)$ to a 1D byte offset.

### 2. Row-Major Order (RMO) vs. Column-Major Order (CMO)
Consider a $2 \times 3$ matrix:
$$A = \begin{pmatrix} a_{00} & a_{01} & a_{02} \\ a_{10} & a_{11} & a_{12} \end{pmatrix}$$

- **Row-Major Order (C, C++, Python/NumPy default)**: Store Row 0 completely, then Row 1 completely:
  `[ a00, a01, a02 | a10, a11, a12 ]`
  *(Last index varies fastest!)*
- **Column-Major Order (Fortran, MATLAB, R)**: Store Column 0 completely, then Column 1, then Column 2:
  `[ a00, a10 | a01, a11 | a02, a12 ]`
  *(First index varies fastest!)*

### 3. C Strings: Not a Primitive Type
C has **no built-in `string` type**. A C string is simply a **1D `char` array terminated by the null character `'\0'` (ASCII `0`)**. Every standard library function (`strlen`, `strcpy`, `strcmp`, `printf("%s", s)`) scans byte-by-byte until it hits `'\0'`. Forgetting space for `'\0'` causes buffer overflows and undefined behavior.

---

## C. Complete Conceptual Coverage

### 1. 1D, 2D, and 3D Arrays in C

#### C's 2D Array Model ("Array of Arrays")
When you declare `int a[3][4];`:
- `a` is an array of `3` elements, where each element is an `int [4]`.
- Memory is **strictly contiguous** ($3 \times 4 = 12$ `int`s $= 48$ bytes).
- **Crucial Decay Rule**: In value context, `a` decays to `&a[0]`, which has type **`int (*)[4]`** (pointer to an array of 4 `int`s), **NOT** `int **`!
  - Why? Because `a + 1` must jump by $4 \times \text{sizeof}(\text{int})$ bytes (one full row), whereas `int **` only jumps by `sizeof(int *)` bytes.
  - Therefore, a function receiving `int a[3][4]` MUST declare `void f(int a[][4], int rows)` or `void f(int (*a)[4], int rows)`. Passing `a` to `int **p` is a type mismatch and causes UB if dereferenced.

#### Equivalence of 2D Indexing and Pointers
For `int a[R][C]`:
$$a[i][j] \equiv *(a[i] + j) \equiv *(*(a + i) + j) \equiv ((int *)a)[i \times C + j]$$

#### Jagged Arrays vs. Contiguous 2D Arrays
- `int *p[3];` (Array of 3 pointers, each `malloc`'d separately) is a **jagged array**: rows are *not* necessarily contiguous in memory, and `p` *does* decay to `int **`.
- `int a[3][4];` is a **true contiguous 2D array**: single block of memory, no row-pointer array stored.

---

### 2. C Strings and String Literals

1. **Character Array vs. String Literal Pointer**:
   - `char s1[] = "GATE";` — Allocates a **5-byte writable array** on the stack: `{'G', 'A', 'T', 'E', '\0'}`. `sizeof(s1) == 5`, `strlen(s1) == 4`. Modifying `s1[0] = 'L';` is **valid**.
   - `char *s2 = "GATE";` — `s2` is a pointer (8 bytes on 64-bit) pointing to a **read-only string literal** in the `.rodata` segment. Modifying `s2[0] = 'L';` is **Undefined Behavior** (usually Segmentation Fault).
2. **Key `<string.h>` Functions**:
   - `strlen(s)`: Counts characters *before* `'\0'` in $O(n)$ time.
   - `strcpy(dst, src)`: Copies `src` including `'\0'` into `dst`. Assumes `dst` has enough space!
   - `strcmp(s1, s2)`: Compares lexicographically (`< 0` if `s1 < s2`, `0` if equal, `> 0` if `s1 > s2`).
   - `strcat(dst, src)`: Appends `src` at `dst`'s `'\0'` and adds a new `'\0'`.

---

### 3. C Implementation Nuances for Stacks, Queues, and Linked Lists

> **ADT & Algorithm Reference**: For full coverage of Stack applications (Infix-to-Postfix, Postfix Evaluation), Circular Queue `(rear + 1) % N`, Queue-using-2-Stacks, and Floyd's Cycle Detection, see [01. Linear Data Structures](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/SHARED_CONCEPTS/Algorithms_and_DS/01_Linear_Data_Structures.md).

Here we focus on **C pointer implementation traps** tested in GATE CS:

1. **Modifying the Head Pointer (`struct Node **head`)**:
   ```c
   struct Node { int data; struct Node *next; };

   // WRONG: only modifies local copy of head!
   void push_wrong(struct Node *head, int val);

   // RIGHT: pass address of head pointer
   void push_front(struct Node **head_ref, int val) {
       struct Node *new_node = (struct Node *)malloc(sizeof(struct Node));
       new_node->data = val;
       new_node->next = *head_ref;
       *head_ref = new_node;
   }
   ```
2. **Array-Based Stack & Circular Queue in C**:
   - **Stack**: `int top = -1;`. Push: `arr[++top] = x;` (check `top == MAX - 1`). Pop: `return arr[top--];` (check `top == -1`).
   - **Circular Queue**: `int front = 0, rear = 0;` (sacrificing 1 slot) or tracking `count`:
     - Full condition (1-slot sacrifice): `(rear + 1) % MAX == front`.
     - Empty condition: `front == rear`.
3. **Linked List Deletion Without `prev` Pointer (Trick)**:
   Given only a pointer `p` to a non-last node in a singly linked list, you can "delete" `p` in $O(1)$ by copying `p->next->data` into `p->data` and bypassing `p->next` (`struct Node *tmp = p->next; p->next = tmp->next; free(tmp);`). *Fails if `p` is the tail node!*

---

## D. Mathematical Treatment

### 1. 1D Array Address Formula (Arbitrary Lower Bound $L$)
Let array $A[L \dots U]$ have base address $B$ (address of $A[L]$) and element size $w$ bytes.
To reach $A[i]$, we skip $(i - L)$ elements:
$$\text{Addr}(A[i]) = B + (i - L) \times w$$
**Condition**: $L \le i \le U$. (For C's 0-based indexing, $L = 0 \implies \text{Addr}(A[i]) = B + i \times w$.)

### 2. 2D Array Address Formulas (Row-Major vs. Column-Major)
Let $A[L_1 \dots U_1][L_2 \dots U_2]$ have:
- Number of rows: $M = U_1 - L_1 + 1$
- Number of columns: $N = U_2 - L_2 + 1$
- Base address: $B = \text{Addr}(A[L_1][L_2])$, element size: $w$ bytes.

#### Row-Major Order (RMO) Derivation
To reach $A[i][j]$:
1. Skip $(i - L_1)$ complete rows; each row has $N$ elements $\implies (i - L_1) \cdot N$ elements.
2. Within row $i$, skip $(j - L_2)$ elements.
$$\text{Addr}_{\text{RMO}}(A[i][j]) = B + \Big[(i - L_1) \cdot N + (j - L_2)\Big] \times w$$

#### Column-Major Order (CMO) Derivation
To reach $A[i][j]$:
1. Skip $(j - L_2)$ complete columns; each column has $M$ elements $\implies (j - L_2) \cdot M$ elements.
2. Within column $j$, skip $(i - L_1)$ elements.
$$\text{Addr}_{\text{CMO}}(A[i][j]) = B + \Big[(j - L_2) \cdot M + (i - L_1)\Big] \times w$$

**Common Mistake**: Multiplying $(i - L_1)$ by $M$ (number of rows) instead of $N$ (number of columns) in Row-Major Order! Remember: **each row has $N$ columns**, so skipping 1 row skips $N$ elements.

### 3. 3D Array Address Formulas
Let $A[L_1 \dots U_1][L_2 \dots U_2][L_3 \dots U_3]$ have dimensions $d_1 = U_1 - L_1 + 1$, $d_2 = U_2 - L_2 + 1$, $d_3 = U_3 - L_3 + 1$. Let $i_1 = i - L_1$, $i_2 = j - L_2$, $i_3 = k - L_3$:

- **Row-Major Order** (last index $k$ varies fastest):
  $$\text{Addr}_{\text{RMO}}(A[i][j][k]) = B + \Big[(i_1 \cdot d_2 + i_2) \cdot d_3 + i_3\Big] \times w$$
- **Column-Major Order** (first index $i$ varies fastest):
  $$\text{Addr}_{\text{CMO}}(A[i][j][k]) = B + \Big[(i_3 \cdot d_2 + i_2) \cdot d_1 + i_1\Big] \times w$$

---

## E. Worked Examples

### Example 1 (Beginner): `sizeof` vs. `strlen` on C Strings
```c
char s1[] = "GATE";
char s2[10] = "GATE";
char *s3 = "GATE";
printf("%zu %zu %zu %zu\n", sizeof(s1), strlen(s1), sizeof(s2), sizeof(s3));
```
**Trace** (on 64-bit system where `sizeof(char *) == 8`):
- `s1` is `char [5]` (`'G','A','T','E','\0'`) $\implies$ `sizeof(s1) = 5`, `strlen(s1) = 4`.
- `s2` is `char [10]` $\implies$ `sizeof(s2) = 10` (remaining 5 bytes are `'\0'`).
- `s3` is a `char *` pointer $\implies$ `sizeof(s3) = 8`.
**Output**: `5 4 10 8`.

### Example 2 (Intermediate): 2D Array with Negative Lower Bounds
Given `int A[-3..5][2..8]` with base address $B = 1000$ and `sizeof(int) = 4` bytes. Find $\text{Addr}(A[2][5])$ in (a) Row-Major Order and (b) Column-Major Order.
- $M = 5 - (-3) + 1 = 9$ rows; $N = 8 - 2 + 1 = 7$ columns.
- $i - L_1 = 2 - (-3) = 5$; $j - L_2 = 5 - 2 = 3$.
- **(a) RMO**: $1000 + [5 \times 7 + 3] \times 4 = 1000 + 38 \times 4 = 1000 + 152 = 1152$.
- **(b) CMO**: $1000 + [3 \times 9 + 5] \times 4 = 1000 + 32 \times 4 = 1000 + 128 = 1128$.

### Example 3 (GATE-Level): 3D Array Address Calculation
Given `short B[1..4][0..2][1..5]` with base address $2000$ and `sizeof(short) = 2` bytes. Find $\text{Addr}(B[3][2][4])$ in Row-Major Order and Column-Major Order.
- Dimensions: $d_1 = 4 - 1 + 1 = 4$, $d_2 = 2 - 0 + 1 = 3$, $d_3 = 5 - 1 + 1 = 5$.
- Zero-based offsets: $i_1 = 3 - 1 = 2$, $i_2 = 2 - 0 = 2$, $i_3 = 4 - 1 = 3$.
- **RMO**: $2000 + [(2 \times 3 + 2) \times 5 + 3] \times 2 = 2000 + [8 \times 5 + 3] \times 2 = 2000 + 43 \times 2 = 2086$.
- **CMO**: $2000 + [(3 \times 3 + 2) \times 4 + 2] \times 2 = 2000 + [11 \times 4 + 2] \times 2 = 2000 + 46 \times 2 = 2092$.

### Example 4 (Tricky): Iterative Linked List Reversal in C
```c
struct Node* reverse(struct Node *head) {
    struct Node *prev = NULL, *curr = head, *nxt = NULL;
    while (curr != NULL) {
        nxt = curr->next;   // 1. Save next node before breaking link
        curr->next = prev;  // 2. Reverse pointer
        prev = curr;        // 3. Advance prev
        curr = nxt;         // 4. Advance curr
    }
    return prev;            // New head
}
```
Trace on `10 -> 20 -> 30 -> NULL`:
- Iter 1: `nxt = 20`, `10->next = NULL`, `prev = 10`, `curr = 20`.
- Iter 2: `nxt = 30`, `20->next = 10`, `prev = 20`, `curr = 30`.
- Iter 3: `nxt = NULL`, `30->next = 20`, `prev = 30`, `curr = NULL`.
- Loop ends, returns `prev` (`30 -> 20 -> 10 -> NULL`). Time $O(n)$, Space $O(1)$.

---

## F. GATE Problem-Solving

### Common Patterns & Shortcuts
1. **Back-calculating Base Address or Array Dimensions**: GATE often gives two addresses (e.g., $\text{Addr}(A[2][3]) = 1040$ and $\text{Addr}(A[4][1]) = 1064$) and asks for $\text{Addr}(A[5][5])$ or $N$. Subtract the two equations to eliminate $B$!
2. **2D Pointer Expressions**: Convert `a[i][j]` to `*(*(a + i) + j)` and check types at each `*` and `+`.
3. **In-place Linked List / Stack / Queue**: Always check empty list (`head == NULL`), single-node list (`head->next == NULL`), and off-by-one in circular queues.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — NAT, 2 Marks]
A 2D integer array `A[0..9][0..14]` (each `int` is 4 bytes) is stored in **Column-Major Order**. If the base address is `2000`, what is the address of `A[6][4]`?

**Solution**: `2184`
- $M = 10$ rows, $N = 15$ columns, $w = 4$.
- $\text{Addr}_{\text{CMO}}(A[6][4]) = 2000 + (4 \times 10 + 6) \times 4 = 2000 + 46 \times 4 = 2000 + 184 = 2184$.

### Q2. [ORIGINAL PRACTICE — MCQ, 2 Marks]
Consider the C declaration `int a[3][4] = {{10,20,30,40},{50,60,70,80},{90,100,110,120}};`. What does the following print?
```c
printf("%d %d %d", *(*(a + 2) + 1), *(a[1] + 3), ((int *)a)[9]);
```
(A) `100 80 100`  
(B) `100 70 90`  
(C) `60 80 100`  
(D) `100 80 90`  

**Solution**: **(A)**
- `*(*(a + 2) + 1)` $= a[2][1] = 100$.
- `*(a[1] + 3)` $= a[1][3] = 80$.
- `((int *)a)[9]` treats `a` as a flat 1D array in Row-Major Order: index `9` is $9 = 2 \times 4 + 1 \implies a[2][1] = 100$.
- *Why distractors are wrong*: (B)/(D) misindex 0-based arrays; (C) confuses `a + 2` with `a + 1`.

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following statements about C strings and arrays are TRUE?
(A) `char s[] = "GATE";` creates a mutable array of size 5 bytes.  
(B) `char *p = "GATE"; p[0] = 'L';` is well-defined in ISO C.  
(C) Passing `int a[4][5]` to a function `void f(int **p)` is type-compatible in standard C.  
(D) `strlen("A\0B")` returns `1`.  

**Solution**: **(A), (D)**
- (B) is FALSE: modifying a string literal is Undefined Behavior.
- (C) is FALSE: `a` decays to `int (*)[5]`, which is incompatible with `int **`.
- (D) is TRUE: `strlen` stops at the first `'\0'`.

### Q4. [ORIGINAL PRACTICE — NAT, 2 Marks]
A circular queue is implemented using an array of size `8` (`0..7`), with `front = 5` and `rear = 2`. How many elements are currently in the queue (assuming `front` points to the first element, `rear` points to the last element, and the queue is non-empty)?

**Solution**: `6`
- Elements are at indices `5, 6, 7, 0, 1, 2` $\implies (2 - 5 + 8) \bmod 8 + 1 = 5 + 1 = 6$ elements.

---

## H. Previous-Year Questions (PYQs)

- *Pending PYQ verification* (`PYQ_DATABASE/CS/` is currently empty; verified GATE CS PYQs on 2D arrays, row/column major, C strings, and linked lists will be cross-linked here once ingested).

---

## I. Final Revision

### Formula Sheet
- **1D**: $\text{Addr}(A[i]) = B + (i - L) \cdot w$
- **2D RMO**: $B + [(i - L_1) \cdot N + (j - L_2)] \cdot w$ ($N = U_2 - L_2 + 1$)
- **2D CMO**: $B + [(j - L_2) \cdot M + (i - L_1)] \cdot w$ ($M = U_1 - L_1 + 1$)
- **3D RMO**: $B + [((i - L_1) \cdot d_2 + (j - L_2)) \cdot d_3 + (k - L_3)] \cdot w$
- **3D CMO**: $B + [((k - L_3) \cdot d_2 + (j - L_2)) \cdot d_1 + (i - L_1)] \cdot w$

### Quick Recall Questions
1. **Q**: What does `int a[4][6]` decay to when passed to a function?
   **A**: `int (*)[6]` (pointer to an array of 6 `int`s).
2. **Q**: Why must `push_front` on a C linked list take `struct Node **head` instead of `struct Node *head`?
   **A**: Because C is pass-by-value; changing `head` inside the function only changes the local copy unless you pass `&head`.

---

## J. Mastery Test (15 Minutes | 10 Marks | -1/3 Negative Marking on MCQs)

1. **[NAT, 2 Marks]** For `float M[1..5][1..6]` (`sizeof(float) = 4`, base address `500`), find $\text{Addr}(M[4][3])$ in **Row-Major Order**.

2. **[NAT, 2 Marks]** For the same array `M[1..5][1..6]` (`sizeof(float) = 4`, base address `500`), find $\text{Addr}(M[4][3])$ in **Column-Major Order**.

3. **[MCQ, 2 Marks]** What is the worst-case time complexity to insert a node at the **end** of a singly linked list if you only maintain a `head` pointer (no `tail` pointer)?
   (A) $O(1)$  (B) $O(\log n)$  (C) $O(n)$  (D) $O(n \log n)$

4. **[MSQ, 2 Marks, No Negative Marking]** Which of the following expressions correctly access `a[2][3]` for `int a[5][6];`?
   (A) `*(*(a + 2) + 3)`  
   (B) `*(a[2] + 3)`  
   (C) `(*(a + 2))[3]`  
   (D) `*(*a + 2 * 6 + 3)`  

5. **[MCQ, 2 Marks]** What does `sizeof("GATE\0CS")` evaluate to in C?
   (A) `4`  (B) `5`  (C) `7`  (D) `8`

### Answer Key & Solutions
1. **`580`** — $N = 6$. $500 + [(4 - 1) \times 6 + (3 - 1)] \times 4 = 500 + [18 + 2] \times 4 = 580$.
2. **`552`** — $M_{\text{rows}} = 5$. $500 + [(3 - 1) \times 5 + (4 - 1)] \times 4 = 500 + [10 + 3] \times 4 = 552$.
3. **(C)** — Must traverse $n$ nodes from `head` to reach the last node.
4. **(A), (B), (C), (D)** — All four evaluate to `a[2][3]` (`*a` has type `int *` pointing to `a[0][0]`, so `*a + 15` points to `a[2][3]`).
5. **(D)** — `'G','A','T','E','\0','C','S'` plus the implicit trailing `'\0'` = `8` bytes (`strlen` would return `4`, `sizeof` counts the entire array).

- **Mastery Criteria**: Score $\ge 8/10$ without notes before moving to [01. Linear Data Structures (ADT & Algorithms)](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/SHARED_CONCEPTS/Algorithms_and_DS/01_Linear_Data_Structures.md).
