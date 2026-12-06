# 01. C Programming, Pointers, and Memory Model

- **Syllabus IDs**: `CS-PDS-001`
- **Paper(s)**: CS
- **Sources**: `SRC-001`, `SRC-014`, `SRC-018`

---

## A. Syllabus Mapping

- **Official Syllabus Wording (GATE 2027 CS — Section 4: Programming and Data Structures)**:
  > *"Programming in C."*
- **Unique Syllabus ID**: `CS-PDS-001`
- **Prerequisites**:
  - Basic binary number representation and two's complement arithmetic (Digital Logic / Computer Organization).
  - High-school algebra and basic logical reasoning.
- **Related CS/DA Topics**:
  - **GATE CS**:
    - [02. Recursion](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/GATE_CS/Programming_and_Data_Structures/02_Recursion.md) (`CS-PDS-002`) — builds directly on C's stack frame, parameter passing, and `static` storage class.
    - [03. Arrays, Stacks, Queues, and Linked Lists](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/GATE_CS/Programming_and_Data_Structures/03_Arrays_Stacks_Queues_LinkedLists.md) (`CS-PDS-003`) — applies pointer arithmetic and `struct` pointers to linear data structures.
    - **Compiler Design & COA**: Activation records, linkage, alignment/padding, and memory hierarchy.
  - **GATE DA**: GATE DA tests Python (`DA-PDA-001`) rather than C. While GATE CS focuses on explicit memory addresses, pointer arithmetic, static typing, and undefined behavior in C, GATE DA focuses on Python's object-reference model, dynamic typing, and scoping.

---

## B. Fundamentals

### 1. Why C Exists and Why GATE Tests It So Heavily
C is a **systems programming language** designed to sit one thin layer above assembly language. Unlike Python or Java, C does not hide the machine's memory behind automatic garbage collection or bounds checking. Every variable in C occupies a concrete region of **Random Access Memory (RAM)** with:
1. A **type** (telling the compiler how many bytes to read and how to interpret the bits),
2. A **value** (the bit pattern stored in those bytes), and
3. An **address** (the byte offset in virtual memory where the variable begins).

GATE CS uses C to test whether you truly understand how a computer executes programs—how expressions are parsed, how memory is laid out, how pointers alias data, and where the language specification stops guaranteeing behavior.

### 2. Memory as a Byte-Addressed Array
Think of RAM as a giant 1D array of bytes, where each byte has a unique integer index called its **address**:

```text
Address:   0x1000   0x1001   0x1002   0x1003   0x1004   0x1005   0x1006   0x1007
          +--------+--------+--------+--------+--------+--------+--------+--------+
Memory:   |  0x2A  |  0x00  |  0x00  |  0x00  |  0x00  |  0x10  |  0x00  |  0x00  |
          +--------+--------+--------+--------+--------+--------+--------+--------+
          |<----------- int x = 42 ---------->|<---- pointer p (example 4B) ----->|
```

- A **variable** is a human-readable name bound to an address (e.g., `x` is at `0x1000`).
- A **pointer** is simply a variable whose *value* is the *address* of another memory location. If `int *p = &x;`, then `p` stores `0x1000`.

### 3. Fundamental Technical Terms
- **L-value (Locator value)**: An expression that refers to an identifiable location in memory (e.g., `x`, `*p`, `arr[i]`). An L-value can appear on the left-hand side of `=` (unless `const`-qualified).
- **R-value (Read value)**: A temporary value that does not necessarily have a persistent memory address (e.g., `5`, `x + y`, `a < b`). You cannot write `&(x + 1)` or `(x + 1) = 5`.
- **Declaration vs. Definition**: A *declaration* introduces a name and its type to the compiler (`extern int g;`). A *definition* also allocates storage (`int g = 10;`).
- **Undefined Behavior (UB)**: Operations for which the C standard imposes *no requirements* (e.g., signed integer overflow, dereferencing `NULL`, modifying a variable twice without a sequence point). A program with UB is invalid; it might crash, print garbage, or appear to work on one compiler and fail on another.
- **Implementation-Defined Behavior**: Behavior that the C standard leaves to the compiler/platform, *which the implementation must document* (e.g., `sizeof(int)`, whether `char` is signed or unsigned, right-shift `>>` of negative signed integers).
- **Unspecified Behavior**: Behavior where the standard provides two or more valid choices and the compiler need not document which it picks (e.g., order of evaluation of function arguments `f(g(), h())`).

---

## C. Complete Conceptual Coverage

### 1. Data Types, Sizes, and Conversions

#### Standard Primitive Types (Typical 32/64-bit LP64/LLP64 Systems)
The C standard guarantees minimum ranges and `sizeof(char) == 1`, plus `sizeof(char) <= sizeof(short) <= sizeof(int) <= sizeof(long) <= sizeof(long long)`.

| Type | Typical Size (GATE Assumption) | Signed Range (2's complement) | Unsigned Range |
| :--- | :--- | :--- | :--- |
| `char` | 1 byte | $-128$ to $127$ (if signed) | $0$ to $255$ |
| `short` | 2 bytes | $-32{,}768$ to $32{,}767$ | $0$ to $65{,}535$ |
| `int` | 4 bytes | $-2^{31}$ to $2^{31}-1$ | $0$ to $2^{32}-1$ |
| `long` | 4 or 8 bytes | Platform-dependent | Platform-dependent |
| `float` | 4 bytes | IEEE 754 single precision | N/A |
| `double` | 8 bytes | IEEE 754 double precision | N/A |

#### Integer Promotions and Usual Arithmetic Conversions
1. **Integer Promotion**: Whenever `char` or `short` (signed or unsigned) is used in an expression, it is promoted to `int` (if `int` can represent all values of the original type) or `unsigned int`.
2. **Usual Arithmetic Conversions (The Signed/Unsigned Trap)**: If an operator has one `int` operand and one `unsigned int` operand (both same rank), the `int` is implicitly converted to `unsigned int` modulo $2^w$ (where $w$ is the bit-width of `unsigned int`).
   - Example: `int s = -2; unsigned int u = 1;`
   - In `s < u`, `-2` becomes $2^{32} - 2 = 4{,}294{,}967{,}294$, which is **not** less than `1`! So `s < u` evaluates to `0` (false).

---

### 2. Operators, Precedence, Associativity, and Evaluation Order

**Crucial Distinction**: **Precedence** and **Associativity** determine *how operators group with operands* (the parse tree). They do **NOT** determine the *order of evaluation* of subexpressions!

#### Key Precedence & Associativity Table (Highest to Lowest)

| Level | Operators | Description | Associativity |
| :--- | :--- | :--- | :--- |
| 1 | `()` `[]` `->` `.` `++` `--` (postfix) | Function call, subscript, member, postfix inc/dec | Left-to-Right |
| 2 | `++` `--` (prefix) `+` `-` `!` `~` `(type)` `*` `&` `sizeof` | Unary operators | **Right-to-Left** |
| 3 | `*` `/` `%` | Multiplicative | Left-to-Right |
| 4 | `+` `-` | Additive | Left-to-Right |
| 5 | `<<` `>>` | Bitwise shift | Left-to-Right |
| 6 | `<` `<=` `>` `>=` | Relational | Left-to-Right |
| 7 | `==` `!=` | Equality | Left-to-Right |
| 8 | `&` | Bitwise AND | Left-to-Right |
| 9 | `^` | Bitwise XOR | Left-to-Right |
| 10 | `\|` | Bitwise OR | Left-to-Right |
| 11 | `&&` | Logical AND (**short-circuits**) | Left-to-Right |
| 12 | `\|\|` | Logical OR (**short-circuits**) | Left-to-Right |
| 13 | `?:` | Ternary conditional (**short-circuits** untaken branch) | **Right-to-Left** |
| 14 | `=` `+=` `-=` `*=` `/=` `%=` `&=` `^=` `\|=` `<<=` `>>=` | Assignment | **Right-to-Left** |
| 15 | `,` | Comma operator (evaluates LHS, discards, returns RHS) | Left-to-Right |

#### Short-Circuit Evaluation & Sequence Points
- **`A && B`**: Evaluate `A`. If `A == 0`, `B` is **not evaluated** and result is `0`. Otherwise evaluate `B`; result is `1` if `B != 0`, else `0`.
- **`A || B`**: Evaluate `A`. If `A != 0`, `B` is **not evaluated** and result is `1`. Otherwise evaluate `B`; result is `1` if `B != 0`, else `0`.
- **Sequence Points (C89/C99) / Sequenced-Before (C11+)**: Points where all side effects of previous evaluations are complete and no side effects of subsequent evaluations have begun. They exist at:
  1. End of a full expression (`;`)
  2. After the first operand of `&&`, `||`, `?:`, and `,`
  3. After evaluating all arguments and the function designator, right before entering a function call.
- **Undefined Behavior Rule**: Between two sequence points, an object's stored value shall be modified **at most once**, and its prior value shall be read *only* to determine the value to be stored. Thus, `i = i++`, `a[i] = i++`, and `printf("%d %d", i, i++)` are **Undefined Behavior**.

---

### 3. Pointers, Pointer Arithmetic, and `const`

#### Pointer Fundamentals
- `int *p = &x;` — `p` has type `int *` (pointer to `int`). `&x` yields the address of `x`. `*p` dereferences `p` to access `x`.
- `void *vp;` — Generic pointer. Can hold any object address, **cannot be dereferenced** directly and **cannot participate in pointer arithmetic** in standard C without casting.
- `NULL` — A null pointer constant (typically `(void *)0`). Dereferencing `NULL` is UB.

#### Pointer Arithmetic Rules
If `p` has type `T *` and points to element `arr[i]` of an array:
1. **Addition/Subtraction with integer**: `p + k` points to `arr[i + k]`. At the byte level:
   $$\text{addr}(p + k) = \text{addr}(p) + k \times \text{sizeof}(T)$$
2. **Pointer Subtraction (`q - p`)**: Valid **only** if `p` and `q` point into the *same array* (or one past its last element). It returns the signed difference in **number of elements** (`ptrdiff_t`), NOT bytes:
   $$q - p = \frac{\text{addr}(q) - \text{addr}(p)}{\text{sizeof}(T)}$$
3. **Invalid Operations**: `p + q` (adding two pointers), `p * 2`, `p / 2` are syntax errors.

#### `const` with Pointers (Read Right-to-Left)
- `const int *p` (or `int const *p`): *Pointer to a constant `int`*. You cannot change `*p`, but you can change `p`.
- `int * const p`: *Constant pointer to an `int`*. You can change `*p`, but you cannot change `p`.
- `const int * const p`: *Constant pointer to a constant `int`*. Neither `p` nor `*p` can be changed.

---

### 4. Arrays vs. Pointers & Complex Declarations

#### Array-to-Pointer Decay
When an array name `a` (of type `int [5]`) appears in most expressions, it **decays** to `&a[0]` (type `int *`).
**Exceptions where `a` does NOT decay**:
1. `sizeof(a)` — returns total bytes of the array ($5 \times \text{sizeof}(\text{int})$), not `sizeof(int *)`.
2. `&a` — returns a pointer to the *entire array*, of type `int (*)[5]`. Note that `&a` and `a` have the **same numeric address**, but `&a + 1` advances by $5 \times \text{sizeof}(\text{int})$ bytes, whereas `a + 1` advances by $\text{sizeof}(\text{int})$ bytes!
3. `_Alignof(a)` (C11) and string literal initialization (`char s[] = "hi";`).

#### Array Indexing Equivalence
By definition in C, `a[i]` is **exact syntactic sugar** for `*(a + i)`. Since addition is commutative, `*(a + i) == *(i + a) == i[a]`. Thus `2[arr]` is valid C and equals `arr[2]`.

#### Pointer to Array vs. Array of Pointers
- `int *p[5];` — **Array of 5 pointers to `int`** (`[]` has higher precedence than `*`).
- `int (*p)[5];` — **Pointer to an array of 5 `int`s**. Incrementing `p` (`p + 1`) advances by $5 \times \text{sizeof}(\text{int})$ bytes.

#### The Clockwise / Spiral Rule for Reading Declarations
Start at the identifier, spiral outward: go right until you hit `)` or end, then go left inside parentheses.
- `int (*fp)(int, int);` $\rightarrow$ `fp` is a pointer to a function taking `(int, int)` returning `int`.
- `int (*(*arr[3])(void))[5];` $\rightarrow$ `arr` is an array of 3 pointers to functions taking `void` and returning a pointer to an array of 5 `int`s.

---

### 5. Dynamic Memory Allocation (`<stdlib.h>`)
- `void *malloc(size_t size)`: Allocates `size` bytes on the **Heap**. Contents are **uninitialized (garbage)**. Returns `NULL` on failure.
- `void *calloc(size_t n, size_t size)`: Allocates `n * size` bytes and **zero-initializes** all bits to `0`.
- `void *realloc(void *ptr, size_t new_size)`: Resizes an existing heap block (may move it to a new address and copy contents).
- `void free(void *ptr)`: Releases heap memory. Calling `free` twice (**double free**) or using memory after `free` (**dangling pointer / use-after-free**) is UB. Losing all pointers to allocated heap memory causes a **memory leak**.

---

### 6. Storage Classes, Scope, Lifetime, and Linkage

| Storage Class | Where Declared | Storage Location | Default Initial Value | Scope | Lifetime | Linkage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `auto` (default local) | Inside block/function | Stack (or register) | Garbage (indeterminate) | Block | Until block exits | None |
| `register` | Inside block/function | CPU register (hint) | Garbage | Block | Until block exits | None (cannot take `&`) |
| `static` (local) | Inside block/function | Data / BSS segment | `0` | Block | **Entire program** | None |
| `static` (global) | File scope (outside fn) | Data / BSS segment | `0` | File | Entire program | **Internal** (this `.c` file only) |
| Global (no keyword) | File scope | Data / BSS segment | `0` | File (all files via `extern`) | Entire program | **External** |
| `extern` | Block or File scope | Defined elsewhere | N/A (declaration) | Block/File | Entire program | External |

---

### 7. Structures, Unions, and Alignment/Padding
- **`struct`**: Members occupy **distinct** consecutive memory locations. Total size may include **padding bytes** so each member satisfies its **alignment requirement** (typically `k`-byte type must start at an address divisible by `k`), and total size is a multiple of the largest member's alignment.
- **`union`**: All members share the **same starting address**. Size of a `union` is $\ge$ the size of its largest member (padded to the strictest alignment). Writing one member and reading another is used for type punning (implementation-defined/unspecified in standard C, though common in systems code).

---

## D. Mathematical Treatment

### 1. Unsigned Modular Arithmetic
An unsigned $w$-bit integer represents values in $\{0, 1, \dots, 2^w - 1\}$. Any arithmetic operation $+, -, \times$ is performed modulo $2^w$:
$$x \oplus_{\text{unsigned}} y = (x \oplus y) \bmod 2^w$$
For `unsigned int` ($w = 32$), `0u - 1u` $= (-1) \bmod 2^{32} = 2^{32} - 1 = 4{,}294{,}967{,}295$.

### 2. Two's Complement Conversion to Unsigned
When a negative `int` $x \in [-2^{w-1}, -1]$ is converted to `unsigned int`:
$$U(x) = x + 2^w$$
**Condition**: Only applies to signed-to-unsigned conversion. Unsigned-to-signed conversion when the value exceeds $2^{w-1}-1$ is implementation-defined (on 2's complement machines, it wraps modulo $2^w$).

### 3. Struct Size with Alignment Derivation
Given members $m_1, m_2, \dots, m_k$ with sizes $s_i$ and alignments $a_i$:
1. Set $\text{offset}_1 = 0$.
2. For $i = 2, \dots, k$:
   $$\text{raw}_i = \text{offset}_{i-1} + s_{i-1}$$
   $$\text{offset}_i = \left\lceil \frac{\text{raw}_i}{a_i} \right\rceil \times a_i$$
3. Let $A_{\max} = \max_{1 \le i \le k} a_i$. The total struct size is:
   $$\text{Size} = \left\lceil \frac{\text{offset}_k + s_k}{A_{\max}} \right\rceil \times A_{\max}$$

**Numerical Example**: `struct S1 { char a; int b; char c; };` (assume `char`: size 1, align 1; `int`: size 4, align 4).
- $\text{offset}_1 = 0$ (`a` at byte `0`).
- $\text{raw}_2 = 0 + 1 = 1 \implies \text{offset}_2 = \lceil 1/4 \rceil \times 4 = 4$ (`b` at bytes `4..7`; bytes `1..3` are padding).
- $\text{raw}_3 = 4 + 4 = 8 \implies \text{offset}_3 = \lceil 8/1 \rceil \times 1 = 8$ (`c` at byte `8`).
- $A_{\max} = 4$. $\text{Size} = \lceil (8 + 1)/4 \rceil \times 4 = \lceil 9/4 \rceil \times 4 = 12$ bytes!
If reordered as `struct S2 { char a; char c; int b; };`:
- `a` at `0`, `c` at `1`, `b` at `4..7` $\implies$ $\text{Size} = \lceil 8/4 \rceil \times 4 = 8$ bytes.

**Common Mistake**: Forgetting **trailing padding** after the last member (`char c` in `S1`), which is required so that in an array `struct S1 arr[10]`, `arr[1].b` remains 4-byte aligned!

---

## E. Worked Examples

### Example 1 (Beginner): Short-Circuiting and Relational Chaining
```c
int a = 5, b = 10, c = 15;
int res = a < b < c;
int res2 = (a = 0) && (b = 20);
int res3 = (a = 1) || (c = 30);
printf("res=%d res2=%d b=%d res3=%d c=%d\n", res, res2, b, res3, c);
```
**Line-by-Line Trace**:
1. `a < b < c`: `<` is Left-to-Right associative, so it parses as `(a < b) < c`. `5 < 10` is `1`. Then `1 < 15` is `1`. Thus `res = 1`. *(Trap: if `a=15, b=10, c=5`, `15 < 10 < 5` becomes `(15 < 10) < 5` $\to$ `0 < 5` $\to$ `1`!)*
2. `(a = 0) && (b = 20)`: `a` becomes `0`; the assignment evaluates to `0`. Because LHS of `&&` is `0`, RHS `(b = 20)` is **short-circuited** (not executed). `res2 = 0`, `b` stays `10`.
3. `(a = 1) || (c = 30)`: `a` becomes `1`; LHS of `||` is non-zero, so `(c = 30)` is **short-circuited**. `res3 = 1`, `c` stays `15`.
**Output**: `res=1 res2=0 b=10 res3=1 c=15`.

### Example 2 (Intermediate): Array Decay vs. `&a`
```c
int a[5] = {1, 2, 3, 4, 5};
int *p = (int *)(&a + 1);
printf("%d %d\n", *(a + 1), *(p - 1));
```
**Line-by-Line Trace**:
1. `a` decays to `&a[0]` (type `int *`). `a + 1` points to `a[1]`, so `*(a + 1)` is `2`.
2. `&a` has type `int (*)[5]` (pointer to the entire 5-element array).
3. `&a + 1` advances by $1 \times 5 \times \text{sizeof}(\text{int})$ bytes—pointing **one past the end** of `a` (i.e., right after `a[4]`).
4. Casting to `int *` makes `p` point just past `a[4]`. Then `p - 1` steps back by $1 \times \text{sizeof}(\text{int})$, pointing to `a[4]`.
5. `*(p - 1)` is `5`.
**Output**: `2 5`.

### Example 3 (GATE-Level): Triple Pointer Manipulation
```c
char *c[] = {"GATE", "CS", "2027", "EXAM"};
char **cp[] = {c + 3, c + 2, c + 1, c};
char ***cpp = cp;
printf("%s ", **++cpp);
printf("%s ", *--*++cpp + 3);
printf("%s ", *cpp[-2] + 3);
printf("%s\n", cpp[-1][-1] + 1);
```
**Step-by-Step Trace** (Notice separate `printf` statements $\implies$ sequence points between each!):
- Initial state:
  - `c[0] -> "GATE"`, `c[1] -> "CS"`, `c[2] -> "2027"`, `c[3] -> "EXAM"`
  - `cp[0] = c+3`, `cp[1] = c+2`, `cp[2] = c+1`, `cp[3] = c`
  - `cpp` points to `cp[0]`.
1. `**++cpp`:
   - `++cpp` moves `cpp` to `cp[1]`.
   - `*cpp` is `cp[1]` $= c + 2$.
   - `**cpp` is `*(c + 2)` $= c[2] \to$ `"2027"`. Prints `2027 `.
2. `*--*++cpp + 3`:
   - Precedence: prefix `++`, `*`, `--`, `*`, binary `+`. (All unary operators are Right-to-Left!)
   - `++cpp` moves `cpp` to `cp[2]`.
   - `*cpp` accesses `cp[2]` (which holds `c + 1`).
   - `--(*cpp)` decrements `cp[2]` in place from `c + 1` to `c`!
   - `*` dereferences `c`, giving `c[0]`, which points to `"GATE"`.
   - `+ 3` advances 3 chars into `"GATE"`, pointing to `"E"`. Prints `E `.
3. `*cpp[-2] + 3`:
   - `cpp` is currently at `cp[2]`. `cpp[-2]` is `*(cpp - 2) = cp[0] = c + 3`.
   - `*cpp[-2]` is `*(c + 3) = c[3]`, pointing to `"EXAM"`.
   - `+ 3` advances 3 chars into `"EXAM"`, pointing to `"M"`. Prints `M `.
4. `cpp[-1][-1] + 1`:
   - `cpp` is still at `cp[2]`. `cpp[-1]` is `cp[1] = c + 2`.
   - `cpp[-1][-1]` is `(c + 2)[-1] = c[1]`, pointing to `"CS"`.
   - `+ 1` advances 1 char into `"CS"`, pointing to `"S"`. Prints `S`.
**Output**: `2027 E M S`.

### Example 4 (Tricky): Unspecified Evaluation Order vs. Sequence Points
```c
int f(int n) {
    static int x = 1;
    x += n;
    return x;
}
// Case A (Separate statements - Well-defined):
int r1 = f(2); // x = 1+2 = 3, r1 = 3
int r2 = f(3); // x = 3+3 = 6, r2 = 6
int r3 = f(4); // x = 6+4 = 10, r3 = 10

// Case B (Single printf - Unspecified order!):
printf("%d %d %d\n", f(2), f(3), f(4));
```
In Case B, the C standard does **not** specify whether `f(2)`, `f(3)`, or `f(4)` is called first. On x86_64 GCC (right-to-left argument evaluation), it prints `10 8 5`, whereas on another compiler (left-to-right), it prints `3 6 10`. Notice that this is **Unspecified Behavior** (not Undefined Behavior, because each function call has sequence points at entry/exit, so `x` is not modified unsequenced).

---

## F. GATE Problem-Solving

### Common GATE Framing Patterns
1. **Pointer Aliasing & Pass-by-Value**: Passing `int *p` to a function allows modifying `*p` (the pointee), **NOT** the caller's pointer `p` itself! To modify a caller's pointer, you must pass `int **p`.
2. **Comma Operator & Ternary**: Look for `z = (x++, y++, x + y);` (parentheses make `,` an operator) vs `z = x++, y++;` (where `=` has higher precedence than `,`, so `(z = x++), y++;`).
3. **2D Array Pointer Arithmetic**: Questions giving `int a[3][4]` and asking for `*(*(a + i) + j)` or `((int (*)[4])p)[i][j]`.
4. **Static Variables in Functions**: Tracing how `static` retains its value across multiple calls (and is initialized *only once* at compile/load time).

### Elimination & Time-Saving Techniques
- **Type-check every dereference**: Before computing values, write the exact type of each subexpression (`int ***` $\to$ `*` gives `int **` $\to$ `*` gives `int *` $\to$ `*` gives `int`). This prevents off-by-one dereference errors.
- **Check for UB/Unspecified first**: If a GATE question asks "What is the output?" and options include "Undefined/Unspecified" or "Compiler dependent", immediately check for `i = i++`, uninitialized `auto` variables, or multiple calls to a stateful function in one expression.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
What is the output of the following C code on a 32-bit or 64-bit little-endian machine with 4-byte `int`?
```c
#include <stdio.h>
int main() {
    int x = 10, y = 20, z;
    z = (x++, y++, x + y);
    printf("%d %d %d\n", x, y, z);
    return 0;
}
```
(A) `10 20 30`  
(B) `11 21 30`  
(C) `11 21 32`  
(D) `11 20 31`  

**Solution**: **(C)**
- The comma operator `,` evaluates its left operand, discards the result, and has a **sequence point** before evaluating the next operand.
- `x++` increments `x` to `11`. `y++` increments `y` to `21`. Then `x + y` evaluates `11 + 21 = 32`, which is assigned to `z`.
- *Why distractors are wrong*: (A) ignores increments; (B) assumes `x + y` uses old values `10 + 20`, forgetting that `,` introduces a sequence point; (D) forgets `y++` executes.

### Q2. [ORIGINAL PRACTICE — MCQ, 2 Marks]
What does the following C program print?
```c
#include <stdio.h>
void mystery(int *p, int *q) {
    p = q;
    *p = 2;
}
int main() {
    int i = 0, j = 1;
    mystery(&i, &j);
    printf("%d %d\n", i, j);
    return 0;
}
```
(A) `2 1`  
(B) `0 2`  
(C) `2 2`  
(D) `0 1`  

**Solution**: **(B)**
- C passes all arguments **by value**. `p` receives a copy of `&i`, and `q` receives a copy of `&j`.
- `p = q;` only changes the local parameter `p` to point to `j`; it does **not** affect `i`.
- `*p = 2;` dereferences `p` (which now points to `j`), setting `j = 2`. `i` remains `0`.
- *Why distractors are wrong*: (A) and (C) confuse `p = q` with `*p = *q`; (D) forgets `*p = 2` modifies `j` in `main`.

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Consider the declaration `int a[4][5];`. Which of the following expressions is/are valid and have type `int *` (assuming no out-of-bounds UB)?
(A) `a[2]`  
(B) `*(a + 2)`  
(C) `&a[2]`  
(D) `a[2] + 3`  

**Solution**: **(A), (B), (D)**
- `a` has type `int [4][5]`.
- `a[2]` has type `int [5]`, which in value context decays to `int *` pointing to `a[2][0]`. Thus (A) is correct.
- `*(a + 2)` is identical to `a[2]`, so (B) is also `int *`.
- `a[2] + 3` performs pointer arithmetic on `int *`, yielding `int *` pointing to `a[2][3]`. Thus (D) is correct.
- `&a[2]` takes the address of a 5-element array, so its type is `int (*)[5]`, **NOT** `int *`. Thus (C) is wrong.

### Q4. [ORIGINAL PRACTICE — NAT, 2 Marks]
Assume `sizeof(char) = 1`, `sizeof(int) = 4`, `sizeof(double) = 8`, and each type's alignment equals its size. What is the value of `sizeof(struct Node)` (in bytes)?
```c
struct Node {
    char c1;
    double d;
    int i;
    char c2;
};
```
**Solution**: `24`
- `c1` at offset `0` (size 1).
- `d` needs 8-byte alignment $\implies$ 7 bytes padding (`1..7`), `d` at `8..15`.
- `i` needs 4-byte alignment $\implies$ `16` is divisible by 4, so `i` at `16..19`.
- `c2` needs 1-byte alignment $\implies$ `c2` at `20`.
- Current size = `21`. Max alignment = `8`. Trailing padding to next multiple of 8 gives $\lceil 21/8 \rceil \times 8 = 24$ bytes.

### Q5. [ORIGINAL PRACTICE — NAT, 1 Mark]
What is the output printed by the following code?
```c
#include <stdio.h>
int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int *p = arr + 1;
    int *q = arr + 4;
    printf("%td", q - p);
    return 0;
}
```
**Solution**: `3`
- `q` points to `arr[4]`, `p` points to `arr[1]`. Pointer subtraction yields $(4 - 1) = 3$ elements (not $3 \times 4 = 12$ bytes).

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q18` | CS 2024 | MCQ (1M) | C Control Flow & Integer Division | `C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q33` | CS 2024 | NAT (1M) | Operator Precedence & Associativity | `6 to 6` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q48` | CS 2024 | MSQ (2M) | C Function Growth Rate & Loop Analysis | `B;D` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q34` | CS 2025 | NAT (1M) | C Pointers and Call-by-Reference | `25 to 25` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q61` | CS 2025 | NAT (2M) | Recursive C Function Counting Distinct Adjacent Runs | `5 to 5` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q63` | CS 2025 | NAT (2M) | C Digit Extraction Function | `46 to 46` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q34` | CS 2026 | NAT (1M) | Variable Shadowing & Block Scope in C | `9 to 9` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary
- **Precedence $\ne$ Evaluation Order**: Precedence builds the syntax tree; only `&&`, `||`, `?:`, `,`, and function call boundaries enforce evaluation order (sequence points).
- **Pointer Arithmetic**: `p + k` shifts by $k \times \text{sizeof}(*p)$ bytes; `q - p` returns element count.
- **Arrays vs. Pointers**: `a` decays to `&a[0]` *except* in `sizeof(a)` and `&a`. `a[i]` is strictly `*(a + i)`.
- **Storage Classes**: Local `static` lives for the entire program (default `0`), retains values across calls, and has block scope.
- **Struct Padding**: Align every member to its alignment, and pad the total size to a multiple of the largest member alignment.

### Quick Recall Questions
1. **Q**: What is the difference between `const int *p` and `int * const p`?
   **A**: `const int *p` cannot modify `*p` (pointee is read-only); `int * const p` cannot modify `p` (pointer itself is read-only).
2. **Q**: Why does `int s = -1; unsigned int u = 1; s < u` evaluate to `0`?
   **A**: Usual arithmetic conversion promotes `s` to `unsigned int`, turning `-1` into $2^{32}-1 > 1$.
3. **Q**: What is the type of `&a` if `int a[10];`?
   **A**: `int (*)[10]` (pointer to an array of 10 `int`s).

---

## J. Mastery Test (15 Minutes | 10 Marks | -1/3 Negative Marking on MCQs)

1. **[MCQ, 1 Mark]** Which of the following is **NOT** a sequence point in C99?
   (A) `;` at the end of a full expression  
   (B) Between the LHS and RHS of `&&`  
   (C) Between the LHS and RHS of `+`  
   (D) Between the first and second operand of `,`  

2. **[MCQ, 2 Marks]** What is the output?
   ```c
   #include <stdio.h>
   int main() {
       int a[3][4] = {{1,2,3,4},{5,6,7,8},{9,10,11,12}};
       int (*p)[4] = a;
       printf("%d %d", *(*(p + 1) + 2), (*p)[3]);
       return 0;
   }
   ```
   (A) `7 4`  (B) `6 4`  (C) `7 3`  (D) `10 4`

3. **[MSQ, 2 Marks, No Negative Marking]** Which statements about `void *` in standard C are TRUE?
   (A) `void *` can be assigned to any object pointer without an explicit cast in C.  
   (B) Dereferencing a `void *` directly (`*vp`) is a compile-time error.  
   (C) `vp + 1` is valid in standard ISO C and increments by 1 byte.  
   (D) `malloc` returns `void *`.  

4. **[NAT, 2 Marks]** Consider:
   ```c
   int f(int n) {
       static int c = 0;
       c = c + n;
       return c;
   }
   int main() {
       int a = f(1);
       int b = f(2);
       int d = f(3);
       printf("%d", a + b + d);
       return 0;
   }
   ```
   What integer is printed?

5. **[NAT, 3 Marks]** On a machine with 1-byte `char`, 2-byte `short`, 4-byte `int` (alignment = size), what is `sizeof(struct A) - sizeof(struct B)`?
   ```c
   struct A { char x; int y; short z; };
   struct B { int y; short z; char x; };
   ```

### Answer Key & Solutions
1. **(C)** — `+` has no sequence point; its operands can be evaluated in any order.
2. **(A)** — `p + 1` points to row 1 (`{5,6,7,8}`); `*(p + 1) + 2` points to `7`; `(*p)[3]` is `a[0][3] = 4`.
3. **(A), (B), (D)** — In standard ISO C, pointer arithmetic on `void *` is illegal (GCC allows it only as a non-standard extension).
4. **`10`** — `a = 1` (`c=1`), `b = 3` (`c=3`), `d = 6` (`c=6`). `1 + 3 + 6 = 10`.
5. **`4`** — `struct A`: `x`(0), pad(1..3), `y`(4..7), `z`(8..9), trailing pad(10..11) $\implies 12$. `struct B`: `y`(0..3), `z`(4..5), `x`(6), trailing pad(7) $\implies 8$. $12 - 8 = 4$.

- **Mastery Criteria**: Score $\ge 8/10$ without notes to proceed to [02. Recursion](file:///home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE/GATE_CS/Programming_and_Data_Structures/02_Recursion.md).
