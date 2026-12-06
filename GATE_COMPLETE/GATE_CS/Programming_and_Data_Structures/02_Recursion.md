# 02. Recursion, Call Stack, and Scoping

- **Syllabus IDs**: `CS-PDS-002`
- **Paper(s)**: CS
- **Sources**: `SRC-001`, `SRC-006`, `SRC-014`, `SRC-018`

---

## A. Syllabus Mapping

- **Official Syllabus Wording (GATE 2027 CS — Section 4: Programming and Data Structures)**:
  > *"Recursion."*
- **Unique Syllabus ID**: `CS-PDS-002`
- **Prerequisites**:
  - [01. C Programming, Pointers, and Memory Model](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/GATE_CS/Programming_and_Data_Structures/01_C_Programming_and_Pointers.md) (`CS-PDS-001`) — functions, local `auto` vs `static` variables, pointers, and memory segments.
- **Related CS/DA Topics**:
  - **GATE CS**:
    - **Algorithms**: Divide-and-Conquer, Recurrence Relations (Master Theorem, Recursion Tree), Dynamic Programming (memoization of overlapping recursive subproblems).
    - **Compiler Design**: Runtime environments, activation records, static/access links vs dynamic/control links, parameter passing mechanisms.
    - **Data Structures**: Tree traversals, DFS on graphs, Merge Sort, Quick Sort.
  - **GATE DA**: GATE DA tests recursion conceptually within `DA-PDA-001` (Python functions/recursion) and `DA-PDA-003` (Divide-and-Conquer), whereas GATE CS tests low-level C stack-frame behavior, `static` variables across recursive calls, and static vs. dynamic scoping.

---

## B. Fundamentals

### 1. What Is Recursion and Why Does It Exist?
**Recursion** is a problem-solving and programming technique in which a function calls itself—either directly or indirectly—to solve smaller instances of the same problem.

Every valid recursive function requires two parts (mirroring **Mathematical Induction**):
1. **Base Case(s)**: One or more inputs for which the answer is returned *directly* without making a recursive call (analogous to the base case $P(0)$ in induction). Without a reachable base case, recursion runs indefinitely until the **Call Stack** overflows.
2. **Recursive Step**: Breaks the current problem into strictly smaller subproblem(s) that converge toward the base case (analogous to the inductive step $P(k) \implies P(k+1)$).

### 2. Process Memory Layout and the Call Stack
When a C program runs, the OS gives it a virtual address space divided into segments:

```text
High Address  +---------------------------+
              |          STACK            |  <-- Grows downward (LIFO)
              |    [Activation Records]   |      Holds local auto vars, params, return addr
              |             |             |
              |             v             |
              |                           |
              |             ^             |
              |             |             |
              |           HEAP            |  <-- Grows upward (malloc / calloc)
              +---------------------------+
              |     BSS (uninit globals)  |  <-- Zero-initialized globals & statics
              |    Data (init globals)    |  <-- Explicitly initialized globals & statics
              |    Text (machine code)    |  <-- Read-only instructions
Low Address   +---------------------------+
```

### 3. Activation Records (Stack Frames)
Every time a function is **invoked** (even if it calls itself!), the CPU/runtime pushes a new **Activation Record (Stack Frame)** onto the Call Stack. Each frame contains:
1. **Actual Parameters** (arguments passed to this call).
2. **Return Address** (where in the caller's code to resume when this call finishes).
3. **Control Link (Dynamic Link)** (pointer to the caller's stack frame).
4. **Access Link (Static Link)** (used in languages with nested functions/static scoping to find non-local variables).
5. **Local `auto` Variables** (each recursive call gets its *own private copy*!).
6. **Saved Registers / Return Value slot**.

When a function executes `return`, its stack frame is **popped**, restoring the caller's frame and resuming at the Return Address. **Stack Overflow** occurs when too many active frames exhaust the stack segment.

---

## C. Complete Conceptual Coverage

### 1. Types of Recursion

1. **Direct vs. Indirect (Mutual) Recursion**:
   - *Direct*: `f()` calls `f()`.
   - *Indirect*: `f()` calls `g()`, and `g()` calls `f()`.
2. **Linear vs. Tree (Branched) Recursion**:
   - *Linear*: At most one recursive call is made per invocation (e.g., `fact(n)`).
   - *Tree*: Two or more recursive calls are made per invocation (e.g., `fib(n)`, `MergeSort`), forming a recursion tree.
3. **Tail Recursion vs. Non-Tail Recursion**:
   - **Tail Recursive**: The recursive call is the **very last operation** performed by the function—there is *no pending computation* after the recursive call returns (e.g., `return fact_tail(n - 1, n * acc);`).
   - **Non-Tail Recursive**: Work remains to be done *after* the recursive call returns (e.g., `return n * fact(n - 1);` must still multiply by `n` after `fact(n - 1)` returns; or `printf("%d", n)` placed *after* `fun(n - 1)`).
   - **Tail-Call Optimization (TCO)**: A smart compiler can reuse the *current* stack frame for a tail recursive call, turning $O(n)$ stack space into $O(1)$ stack space (equivalent to a `while` loop).
4. **Nested Recursion**: A recursive call's argument is itself a recursive call, e.g., McCarthy's 91 function: `mc(mc(n + 11))`.

### 2. Static Variables in C Recursion
A `static` local variable is stored in the **Data/BSS segment**, NOT on the stack!
- There is **only ONE shared copy** of a `static` variable across *all* recursive stack frames.
- Its initialization (`static int r = 0;`) executes **only once** at program startup, never on subsequent recursive calls.
- Any modification to it is immediately visible to all frames—including frames that are unwinding!

### 3. Static (Lexical) Scoping vs. Dynamic Scoping
GATE frequently asks you to trace programs under **Static Scoping** (used by C, C++, Java, Python) vs. **Dynamic Scoping** (used by older Lisp, Bash, TeX).

- **Static (Lexical) Scoping**: A non-local variable reference is resolved by looking at the **textual (lexical) nesting** of functions in the source code (enclosing block $\to$ outer function $\to$ global).
- **Dynamic Scoping**: A non-local variable reference is resolved by walking **down the runtime Call Stack** (caller $\to$ caller's caller $\to$ global) to find the most recently created, still-active binding of that variable name.

### 4. Parameter Passing Modes (GATE Perspective)
Although C only has **Call-by-Value** (and simulates Call-by-Reference using pointers), GATE CS tests all four modes:
1. **Call-by-Value**: Formal parameter receives a copy of the argument's value. Changes to the formal parameter do not affect the caller.
2. **Call-by-Reference**: Formal parameter is an *alias* for the caller's variable (shares the same memory address). Changes inside the callee immediately mutate the caller's variable.
3. **Call-by-Value-Result (Copy-Restore)**: Copies the value in on entry, and copies the final value back to the caller's variable on return. Differs from Call-by-Reference when **aliasing** occurs (e.g., passing the same variable twice `f(x, x)` or accessing a global `x` inside `f(x)`).
4. **Call-by-Name / Macro Substitution**: Substitutes the *textual expression* of the argument wherever the parameter appears, re-evaluating it each time (e.g., `swap(i, a[i])` trap!).

---

## D. Mathematical Treatment

### 1. Time vs. Space Complexity of Recursion
Let a recursive function have recursion tree $T$:
- **Time Complexity** $= \sum_{v \in T} (\text{non-recursive work at node } v)$. If each node does $O(1)$ work, Time $= \Theta(\text{total number of calls})$.
- **Space Complexity (Auxiliary Stack Space)** $= (\text{frame size}) \times (\text{maximum depth of the recursion tree})$.
  - *Crucial distinction*: Even if a tree has $2^n$ total calls (like naive `fib(n)`), **only one root-to-leaf path is active on the call stack at any instant!** Once a left subtree returns, its frames are popped before the right subtree reuses that stack memory. Thus, `fib(n)` takes $\Theta(2^n)$ (more precisely $\Theta(\phi^n)$) time, but only $\Theta(n)$ stack space!

### 2. Derivation of Call Count for Naive `fib(n)`
Let $C(n)$ be the total number of calls to `fib(k)` when calling `fib(n)` with base cases `if (n <= 1) return n;`:
- $C(0) = 1$, $C(1) = 1$.
- For $n \ge 2$: $C(n) = 1 + C(n - 1) + C(n - 2)$.
Let's solve this non-homogeneous recurrence by shifting: let $D(n) = C(n) + 1$.
$$D(n) = C(n) + 1 = 2 + C(n-1) + C(n-2) = (C(n-1)+1) + (C(n-2)+1) = D(n-1) + D(n-2)$$
With $D(0) = 2 = 2 F_1$ and $D(1) = 2 = 2 F_2$ (where $F_1 = 1, F_2 = 1, F_3 = 2, F_4 = 3, F_5 = 5, F_6 = 8, \dots$ are standard Fibonacci numbers):
By induction, $D(n) = 2 F_{n+1}$, so:
$$C(n) = 2 F_{n+1} - 1$$
**Check for $n = 5$**: $F_6 = 8 \implies C(5) = 2(8) - 1 = 15$ calls! (Verified by C execution!)

### 3. Towers of Hanoi Recurrence
To move $n$ disks from peg $A$ to peg $C$ using peg $B$:
1. Move $n-1$ disks $A \to B$ ($T(n-1)$ moves)
2. Move largest disk $A \to C$ ($1$ move)
3. Move $n-1$ disks $B \to C$ ($T(n-1)$ moves)
$$T(n) = 2T(n - 1) + 1, \quad T(0) = 0$$
Unrolling $k$ times:
$$T(n) = 2^k T(n - k) + (2^{k-1} + \dots + 2^0) = 2^k T(n-k) + (2^k - 1)$$
Set $k = n$: $T(n) = 2^n T(0) + 2^n - 1 = 2^n - 1$ moves. Total recursive calls (including $n=0$ base calls) $= 2^{n+1} - 1$. Stack depth $= n + 1 = \Theta(n)$.

---

## E. Worked Examples

### Example 1 (Beginner): Pre-Call vs. Post-Call Execution
```c
void fun(int n) {
    if (n <= 0) return;
    printf("%d ", n);   // (1) Before recursive call (winding)
    fun(n - 1);         // (2) Recursive call
    printf("%d ", n);   // (3) After recursive call (unwinding)
}
```
Trace for `fun(3)`:
- `fun(3)` prints `3`, calls `fun(2)`, *pauses at line (3)*.
  - `fun(2)` prints `2`, calls `fun(1)`, *pauses at line (3)*.
    - `fun(1)` prints `1`, calls `fun(0)`.
      - `fun(0)` hits base case and returns.
    - `fun(1)` resumes line (3), prints `1`, returns.
  - `fun(2)` resumes line (3), prints `2`, returns.
- `fun(3)` resumes line (3), prints `3`, returns.
**Output**: `3 2 1 1 2 3`.

### Example 2 (Intermediate): `static` Variable in Recursion
```c
int f(int n) {
    static int r = 0;
    if (n <= 0) return 1;
    if (n > 3) {
        r = n;
        return f(n - 2) + 2;
    }
    return f(n - 1) + r;
}
```
Trace `f(5)` (Remember: `r` is a single shared variable in Data/BSS!):
1. `f(5)`: `n=5 > 3` $\implies$ `r = 5`, calls `f(3) + 2`.
2. `f(3)`: `n=3` (not $> 3$) $\implies$ calls `f(2) + r` *(note: `r` is read when `f(2)` returns, or before—here `r` doesn't change below `n=3`)*.
3. `f(2)`: calls `f(1) + r`.
4. `f(1)`: calls `f(0) + r`.
5. `f(0)`: returns `1`.
Now unwind with `r = 5`:
- `f(1)` returns `1 + 5 = 6`.
- `f(2)` returns `6 + 5 = 11`.
- `f(3)` returns `11 + 5 = 16`.
- `f(5)` returns `16 + 2 = 18`.
**Output**: `18`.

### Example 3 (GATE-Level): Loop Inside Recursion (Catalan-like Recurrence)
```c
int foo(int n) {
    int x = 1, k;
    if (n == 1) return x;
    for (k = 1; k < n; ++k)
        x = x + foo(k) * foo(n - k);
    return x;
}
```
Compute `foo(5)` bottom-up (since `foo` is pure—no globals/statics):
- `foo(1) = 1`
- `foo(2) = 1 + foo(1)*foo(1) = 1 + 1*1 = 2`
- `foo(3) = 1 + foo(1)*foo(2) + foo(2)*foo(1) = 1 + 1*2 + 2*1 = 5`
- `foo(4) = 1 + foo(1)*foo(3) + foo(2)*foo(2) + foo(3)*foo(1) = 1 + 1*5 + 2*2 + 5*1 = 15`
- `foo(5) = 1 + foo(1)*foo(4) + foo(2)*foo(3) + foo(3)*foo(2) + foo(4)*foo(1)`
  $= 1 + 1(15) + 2(5) + 5(2) + 15(1) = 1 + 15 + 10 + 10 + 15 = 51$.
**Output**: `51`.

### Example 4 (Tricky): Static vs. Dynamic Scoping Trace
Consider this pseudo-C program with nested procedures (not standard ISO C, but standard in GATE Compiler/PDS questions):
```text
int x = 10;
void P() {
    print(x);
}
void Q() {
    int x = 20;
    P();
}
void main() {
    int x = 30;
    Q();
    P();
}
```
- **Under Static (Lexical) Scoping**:
  `P` is defined at the top level, so its non-local `x` always refers to the **global `x = 10`**, regardless of who calls `P`.
  - `Q()` calls `P()` $\to$ prints `10`.
  - `main()` calls `P()` $\to$ prints `10`.
  - Output: `10 10`.
- **Under Dynamic Scoping**:
  `P` looks up `x` in the most recent active stack frame:
  - `main()` (`x=30`) calls `Q()` (`x=20`) calls `P()` $\to$ `P` finds `Q`'s `x = 20`. Prints `20`.
  - `Q()` returns (`x=20` is popped!). `main()` (`x=30`) calls `P()` $\to$ `P` finds `main`'s `x = 30`. Prints `30`.
  - Output: `20 30`.

---

## F. GATE Problem-Solving

### Common Patterns & Recognition
1. **"What is the output?" with `static` + `printf` after recursion**:
   - *Trap*: Students assume `d` has its old value when unwinding.
   - *Rule*: Draw a single box outside the stack for `static` variables. When unwinding, read the *current* (final) value in that box!
2. **Counting total calls or print statements**:
   - Draw the recursion tree for small $n$ ($n=1, 2, 3$) and spot the recurrence $C(n) = 1 + \dots$ or $2^n - 1$.
3. **Recurrence with loops (`for (k = 1; k < n; k++)`)**:
   - Never trace top-down for $n=5$; compute **bottom-up** (`f(1)`, `f(2)`, `f(3)`, `f(4)`, `f(5)`) in a table!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 2 Marks]
What is the output of the following C program?
```c
#include <stdio.h>
int g(int n) {
    static int d = 1;
    printf("%d %d ", n, d);
    d++;
    if (n > 1) g(n - 1);
    printf("%d ", d);
    return 0;
}
int main() { g(3); return 0; }
```
(A) `3 1 2 2 1 3 3 2 1`  
(B) `3 1 2 2 1 3 4 3 2`  
(C) `3 1 2 2 1 3 4 4 4`  
(D) `3 1 2 1 1 1 4 4 4`  

**Solution**: **(C)**
- `g(3)`: prints `3 1`, `d` becomes `2`, calls `g(2)`.
- `g(2)`: prints `2 2`, `d` becomes `3`, calls `g(1)`.
- `g(1)`: prints `1 3`, `d` becomes `4`. `n > 1` is false.
- Unwinding: `g(1)` prints `d` (`4`), `g(2)` prints `d` (`4`), `g(3)` prints `d` (`4`).
- *Why distractors are wrong*: (A) and (B) treat `static int d` as an `auto` local variable with a separate copy per frame; (D) forgets `d++` persists across calls.

### Q2. [ORIGINAL PRACTICE — NAT, 2 Marks]
Consider McCarthy's 91 function:
```c
int mc(int n) {
    if (n > 100) return n - 10;
    return mc(mc(n + 11));
}
```
What is the value of `mc(95) + mc(105)`?

**Solution**: `186`
- `mc(105) = 105 - 10 = 95`.
- For `mc(95)`: `mc(mc(106)) = mc(96) = mc(mc(107)) = mc(97) = ... = mc(101) = 91`.
- Thus `mc(95) + mc(105) = 91 + 95 = 186`.

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following statements about recursion and the call stack are TRUE?
(A) A tail-recursive function can always be converted into an iterative loop using $O(1)$ auxiliary space.  
(B) The maximum stack depth of `fib(n)` (naive binary recursion) is $\Theta(2^n)$.  
(C) In C, each recursive call allocates a fresh copy of `auto` local variables on the stack.  
(D) Without a reachable base case, a recursive function typically terminates with a stack overflow (assuming no TCO).  

**Solution**: **(A), (C), (D)**
- (B) is FALSE: The *time* (number of calls) is $\Theta(\phi^n)$ (exponential), but the *maximum stack depth* is only $\Theta(n)$ because the left subtree unwinds before the right subtree runs.

### Q4. [ORIGINAL PRACTICE — MCQ, 2 Marks]
Consider the following pseudo-code with nested functions:
```text
int a = 5;
void f() { a = a + 2; }
void g() {
    int a = 10;
    f();
    print(a);
}
void main() {
    g();
    print(a);
}
```
What is printed under **(i) Static Scoping** and **(ii) Dynamic Scoping**, respectively?
(A) `(i) 10 7` and `(ii) 12 5`  
(B) `(i) 12 5` and `(ii) 10 7`  
(C) `(i) 10 5` and `(ii) 12 7`  
(D) `(i) 12 7` and `(ii) 12 7`  

**Solution**: **(A)**
- Under **Static Scoping**: `f()` modifies global `a` ($5 \to 7$). `g()` prints its local `a` (`10`). `main()` prints global `a` (`7`). $\implies$ `10 7`.
- Under **Dynamic Scoping**: `g()` calls `f()`, so `f()` modifies `g()`'s active `a` ($10 \to 12$). `g()` prints `12` and pops its frame. `main()` prints global `a` (`5`). $\implies$ `12 5`.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q19` | CS 2024 | MCQ (1M) | Recursion & Call Stack Order | `C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q61` | CS 2025 | NAT (2M) | Recursive C Function Counting Distinct Adjacent Runs | `5 to 5` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q39` | CS 2026 | MCQ (2M) | Recursive Singly Linked List Length in C | `B` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q61` | CS 2026 | NAT (2M) | Nested Recursive Functions (Iterated Logarithm) | `65536 to 65536` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### Formula & Property Sheet
- **Stack Space** $= \text{Frame Size} \times \text{Max Recursion Depth}$.
- **Naive `fib(n)`** (`n <= 1` base): Calls $= 2F_{n+1} - 1$; Stack Depth $= n$.
- **Towers of Hanoi** ($n$ disks): Moves $= 2^n - 1$; Stack Depth $= n + 1$.
- **Tail Recursion**: Recursive call is the final action $\implies$ optimizable to $O(1)$ space.
- **Static vs. Dynamic Scoping**: Static = lexical parent in code; Dynamic = caller on runtime stack.

### Quick Recall Questions
1. **Q**: Does C guarantee Tail-Call Optimization (TCO)?
   **A**: No, the ISO C standard does not mandate TCO (though `gcc -O2` often performs it).
2. **Q**: Why does `static` inside a recursive function behave differently from `auto`?
   **A**: `static` has one shared instance in Data/BSS for the entire program, whereas `auto` creates a new instance per stack frame.

---

## J. Mastery Test (15 Minutes | 10 Marks | -1/3 Negative Marking on MCQs)

1. **[NAT, 2 Marks]** For `int fib(int n) { if (n <= 1) return n; return fib(n-1) + fib(n-2); }`, how many total times is `fib` called (including the initial call) when executing `fib(5)`?

2. **[MCQ, 2 Marks]** Which parameter passing mechanism can produce a different result from Call-by-Reference when a global variable is also passed as an argument?
   (A) Call-by-Value  
   (B) Call-by-Value-Result  
   (C) Both (A) and (B)  
   (D) Neither (A) nor (B)  

3. **[MCQ, 2 Marks]** What is the minimum number of moves required to solve the Towers of Hanoi problem with $4$ disks?
   (A) `7`  (B) `15`  (C) `16`  (D) `31`

4. **[MSQ, 2 Marks, No Negative Marking]** Which of the following functions are **tail-recursive**?
   (A) `int f(int n) { if (n == 0) return 1; return n * f(n - 1); }`  
   (B) `int f(int n, int a) { if (n == 0) return a; return f(n - 1, n * a); }`  
   (C) `void f(int n) { if (n == 0) return; printf("%d", n); f(n - 1); }`  
   (D) `void f(int n) { if (n == 0) return; f(n - 1); printf("%d", n); }`  

5. **[NAT, 2 Marks]** What does `foo(4)` return for `foo` defined in Worked Example 3 (`x = 1; for (k=1; k<n; ++k) x += foo(k)*foo(n-k);`)?

### Answer Key & Solutions
1. **`15`** — Using $C(n) = 2F_{n+1} - 1$: $C(5) = 2(8) - 1 = 15$.
2. **(C)** — Call-by-Value never updates the caller's variable; Call-by-Value-Result delays writing back until return, which diverges from Call-by-Reference when aliased with a global.
3. **(B)** — $2^4 - 1 = 15$.
4. **(B), (C)** — In (A), multiplication by `n` happens after `f(n-1)` returns; in (D), `printf` happens after `f(n-1)` returns.
5. **`15`** — `foo(1)=1`, `foo(2)=2`, `foo(3)=5`, `foo(4)=15`.

- **Mastery Criteria**: Score $\ge 8/10$ without notes to proceed to [03. Arrays, Stacks, Queues, and Linked Lists](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/GATE_CS/Programming_and_Data_Structures/03_Arrays_Stacks_Queues_LinkedLists.md).
