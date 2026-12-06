# Python Fundamentals, Data Types, Control Flow, Functions, Scoping & OOP

- **Syllabus IDs**: `DA-PDA-001`
- **Paper(s)**: DA (Data Science & Artificial Intelligence)
- **Sources**: `SRC-002` (GATE 2027 DA Official Syllabus), Python 3 Official Language Reference, `SRC-018` (GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> **Section 4: Programming, Data Structures and Algorithms** — "Programming in Python,"

### Unique Syllabus ID(s)
- `DA-PDA-001`

### Prerequisites
- None (foundational programming module for GATE DA).

### Related CS/DA Topics
- **GATE CS** tests **C programming** (`CS-PD-001`: pointers, `malloc`, static/global storage, undefined behavior).
- **GATE DA** replaces C with **Python** (`DA-PDA-001`): dynamic typing, object references, mutability, LEGB scoping, slicing, iterators/generators, and OOP (MRO, dunders). Never confuse C's value-copying variables with Python's name-to-object binding!

---

## B. Fundamentals

### 1. Why Python's Object Model Matters
In C, a variable `int x = 5;` is a *named box* in memory holding the bits for `5`. Assigning `y = x` copies the bits into a second box.

In Python, **everything is an object** stored on the heap, and **variables are merely labels (references/names)** attached to objects—like sticky notes on boxes.
- `x = 5` creates an `int` object `5` and sticks label `x` onto it.
- `y = x` sticks label `y` onto the **exact same object** `5` (aliasing!).
- `x = x + 1` does **not** change the `5` box; `int` is *immutable*, so Python creates a *new* `int` object `6` and moves sticky note `x` to `6`. `y` still points to `5`.

```
Before x = x + 1:          After x = x + 1:
  x ----+                    x ----> [ int: 6 ]
        v
      [ int: 5 ]             y ----> [ int: 5 ]
        ^
  y ----+
```

### 2. Core Definitions
- **Object Identity (`id(obj)`)**: Unique integer (memory address in CPython) fixed for an object's lifetime. `a is b` checks `id(a) == id(b)`, whereas `a == b` checks value equality (`__eq__`).
- **Mutable vs. Immutable Types**:
  - **Immutable**: `int`, `float`, `bool`, `str`, `tuple`, `frozenset`, `bytes`. Their internal state cannot be altered after creation.
  - **Mutable**: `list`, `dict`, `set`, `bytearray`, user-defined class instances (by default). Their contents can be modified *in-place* without changing `id()`.
- **Reference Counting & Garbage Collection**: CPython frees an object when its reference count drops to 0 (plus a cyclic GC for reference cycles).

---

## C. Complete Conceptual Coverage

### 1. Built-in Data Types & Hashability
- **Sequences**: `list` (mutable, dynamic array), `tuple` (immutable, fixed-size), `str` (immutable Unicode sequence), `range` (lazy arithmetic sequence).
- **Sets & Mappings**: `set` (mutable hash table of unique *hashable* elements), `frozenset` (immutable set), `dict` (hash table mapping *hashable* keys to any objects; insertion-ordered since Python 3.7).
- **Hashability Rule**: An object is hashable iff it implements `__hash__` and `__eq__` and its hash never changes during its lifetime. Mutable containers (`list`, `dict`, `set`) are **unhashable** (`TypeError: unhashable type`). A `tuple` is hashable **only if all its elements are hashable** (e.g., `([1, 2], 3)` is *not* hashable!).

### 2. Slicing Mechanics (`seq[start:stop:step]`)
- `start` defaults to `0` (if `step > 0`) or `len(seq) - 1` (if `step < 0`).
- `stop` is **exclusive** (defaults to `len(seq)` if `step > 0`, or before index `0` if `step < 0`).
- **Negative indices**: `-k` translates to `len(seq) - k`.
- **Crucial Property**: Slicing a `list` creates a **shallow copy** (`b = a[:]`), *not* an alias of the outer list—though nested mutable objects inside `a` are still shared!
- **Out-of-bounds slicing**: Unlike indexing (`a[99]` raises `IndexError`), slicing (`a[2:99]`) clamps silently to valid bounds.

### 3. Scoping: The LEGB Rule & Closures
Python resolves any bare variable name by searching four scopes in strict order:
1. **L (Local)**: Inside the current function (parameters + any name *assigned* anywhere in the function body).
2. **E (Enclosing)**: In the local scopes of enclosing `def` / `lambda` functions (inner to outer).
3. **G (Global)**: Module-level names.
4. **B (Built-in)**: Python's `builtins` module (`len`, `sum`, `int`, etc.).

**Critical Rules**:
- **Assignment implies Local**: If a function assigns `x = ...` (or `x += ...`) *anywhere* in its body, Python marks `x` as **Local** for the *entire* function at compile time! Reading `x` before that assignment raises `UnboundLocalError`.
- **`global x`**: Tells Python `x` lives in Global scope (allows rebinding).
- **`nonlocal x`**: Tells Python `x` lives in the nearest Enclosing function scope (allows rebinding; cannot refer to Global).
- **Closures & Late Binding**: Inner functions capture **variable bindings (cells)**, not values at loop iteration time. In `[lambda: i for i in range(3)]`, all 3 lambdas share the *same* `i`, which equals `2` when the loop ends! Fix with default argument `[lambda i=i: i for i in range(3)]`.

### 4. Functions: Parameter Passing & Default Arguments
- **Pass-by-Object-Reference (Call by Sharing)**: Arguments are passed as references to the caller's objects.
  - Rebinding a parameter (`param = new_obj`) inside the function **does not** affect the caller.
  - Mutating a mutable argument in-place (`param.append(1)`) **does** affect the caller.
- **Mutable Default Argument Trap**: Default arguments are evaluated **once at function definition (`def`) time**, *not* on each call!
  ```python
  def add_item(val, lst=[]):  # lst is created ONCE
      lst.append(val)
      return lst
  ```
  Always use `lst=None` and `if lst is None: lst = []`.

### 5. Iterators & Generators
- **Iterable**: Any object with `__iter__()` returning an iterator (e.g., `list`, `tuple`, `dict`, `str`, `range`). Can be iterated multiple times.
- **Iterator**: Any object with `__iter__()` (returning `self`) and `__next__()` (returning the next item or raising `StopIteration`). **Single-use**: once exhausted, `next()` continues raising `StopIteration`.
- **Generator Function**: Any function containing `yield`. Calling it does **not** execute the body; it returns a generator object (which is an iterator). Execution pauses at each `yield` and resumes on `next()`. A `return val` inside a generator raises `StopIteration(val)`.
- **Generator Expression**: `(x*x for x in range(4))` — lazy $O(1)$ memory, unlike list comprehension `[x*x for x in range(4)]` which allocates $O(n)$ memory.

### 6. Object-Oriented Programming (OOP)
- **Class vs. Instance Attributes**: Lookup `obj.attr` searches `obj.__dict__` first, then `type(obj).__dict__`, then base classes via **MRO**. Assigning `obj.attr = val` creates/updates an **instance** attribute in `obj.__dict__`, shadowing any class attribute of the same name without modifying the class!
- **Method Resolution Order (MRO)**: Python uses **C3 Linearization** (`Cls.__mro__`), which preserves local precedence order (left-to-right base classes) and monotonicity (subclasses before superclasses). `super()` delegates to the *next* class in `type(self).__mro__`, not necessarily the direct parent!
- **Dunder (Magic) Methods**: `__init__` (initializer, returns `None`), `__new__` (allocator), `__str__` (human-readable), `__repr__` (unambiguous representation), `__eq__`, `__len__`, `__call__`.

---

## D. Mathematical / Computational Complexity & Execution Model

### 1. Time Complexities of Built-in Operations (CPython)
| Structure | Index / Lookup | Append / Insert | Delete | Membership (`in`) |
| :--- | :--- | :--- | :--- | :--- |
| `list` | $O(1)$ | Append: $O(1)$ amortized; Insert(0): $O(n)$ | Pop(): $O(1)$; Pop(0): $O(n)$ | $O(n)$ |
| `tuple` / `str` | $O(1)$ | N/A (immutable) | N/A | $O(n)$ |
| `dict` / `set` | $O(1)$ avg, $O(n)$ worst | $O(1)$ avg | $O(1)$ avg | $O(1)$ avg |

### 2. Why `+=` Behaves Differently on `list` vs `tuple`
- For `list`: `a += [3]` calls `a.__iadd__([3])`, which mutates `a` **in-place** (`id(a)` stays unchanged, so aliases `b = a` also see `[1, 2, 3]`).
- For `tuple`: `t1 += (3,)` has no `__iadd__`, so Python falls back to `t1 = t1.__add__((3,))`, creating a **new tuple** and rebinding `t1` (`id(t1)` changes, so alias `t2 = t1` still sees `(1, 2)`).

### 3. Common Mistakes
- **Shallow List Multiplication**: `grid = [[0] * 2] * 3` creates 3 references to the **same** inner list `[0, 0]`. Modifying `grid[0][1] = 5` changes all 3 rows to `[0, 5]`! Use `[[0] * 2 for _ in range(3)]`.
- **Modifying a `list` while iterating over it**: `for x in lst: lst.remove(x)` skips elements because indices shift left. Iterate over a copy `lst[:]` or use a comprehension.
- **Truthy / Falsy Pitfalls**: Empty containers (`[]`, `{}`, `set()`, `""`), `0`, `0.0`, and `None` are Falsy.

---

## E. Worked Examples (Line-by-Line Traces)

### Example 1 (Beginner — Slicing & Aliasing)
```python
a = [10, 20, 30, 40, 50]  # Line 1
b = a[1:4]                # Line 2
b[0] = 99                 # Line 3
c = a[::-2]               # Line 4
d = a[4:1:-1]             # Line 5
print(a, b, c, d)         # Line 6
```
**Line-by-Line Trace**:
- **Line 1**: `a` binds to list `[10, 20, 30, 40, 50]`.
- **Line 2**: Slicing `a[1:4]` creates a *new* list `[20, 30, 40]` and binds `b` to it.
- **Line 3**: Mutates `b[0]` to `99`. `b` is `[99, 30, 40]`. `a` is untouched (`[10, 20, 30, 40, 50]`).
- **Line 4**: `step = -2` starts at index `4` (`50`), steps by `-2` to index `2` (`30`), then index `0` (`10`) $\to$ `c = [50, 30, 10]`.
- **Line 5**: Starts at index `4` (`50`), stops *before* index `1` (`20`), step `-1` $\to$ indices `4, 3, 2` $\to$ `d = [50, 40, 30]`.
- **Output**: `[10, 20, 30, 40, 50] [99, 30, 40] [50, 30, 10] [50, 40, 30]`.

---

### Example 2 (Intermediate — LEGB Scoping & `nonlocal`)
```python
x = 10                    # Line 1
def outer():              # Line 2
    x = 20                # Line 3
    def inner():          # Line 4
        nonlocal x        # Line 5
        x += 5            # Line 6
        return x          # Line 7
    res = inner()         # Line 8
    return res, x         # Line 9
print(outer(), x)         # Line 10
```
**Line-by-Line Trace**:
- **Line 1**: Global `x = 10`.
- **Line 10 calls `outer()`**:
  - **Line 3**: Local `x` in `outer` is bound to `20`.
  - **Line 8 calls `inner()`**:
    - **Line 5**: `nonlocal x` binds `inner`'s `x` to `outer`'s local `x` (NOT global `x`).
    - **Line 6**: `outer`'s `x` becomes `20 + 5 = 25`.
    - **Line 7**: Returns `25`.
  - **Line 9**: Returns `(25, 25)`.
- **Line 10**: Global `x` was never touched! Prints `(25, 25) 10`.

---

### Example 3 (GATE-Level — Mutable Default Argument)
```python
def add_item(val, lst=[]):  # Line 1: default [] created ONCE
    lst.append(val)         # Line 2
    return lst              # Line 3

r1 = add_item(1)            # Line 4
r2 = add_item(2)            # Line 5
r3 = add_item(3, [])        # Line 6
r4 = add_item(4)            # Line 7
print(r1, r2, r3, r4)       # Line 8
```
**Line-by-Line Trace**:
- **Line 4**: Uses default list $L_0 = []$. Appends `1` $\to L_0 = [1]$. `r1` points to $L_0$.
- **Line 5**: `lst` omitted, so uses *same* $L_0$. Appends `2` $\to L_0 = [1, 2]$. `r2` also points to $L_0$!
- **Line 6**: Explicit `[]` passed ($L_1$). Appends `3` $\to L_1 = [3]$. `r3` points to $L_1$.
- **Line 7**: `lst` omitted, uses $L_0$. Appends `4` $\to L_0 = [1, 2, 4]$. `r4` points to $L_0$.
- **Line 8**: Since `r1`, `r2`, `r4` all alias $L_0$, prints `[1, 2, 4] [1, 2, 4] [3] [1, 2, 4]`.

---

### Example 4 (Tricky — OOP Diamond Inheritance & MRO)
```python
class A:
    x = 1
class B(A):
    pass
class C(A):
    x = 3
class D(B, C):
    pass

print([cls.__name__ for cls in D.__mro__], D().x)
b_obj = B()
b_obj.x = 99
print(A.x, B.x, b_obj.x)
```
**Trace**:
- **MRO of `D`**: C3 linearization gives `['D', 'B', 'C', 'A', 'object']`. Notice `C` is searched *before* `A` (even though `B` inherits from `A`), because `A` is a common ancestor of both `B` and `C`.
- `D().x`: Not in `D().__dict__`, not in `D`, not in `B`, found in `C` (`3`).
- `b_obj.x = 99`: Inserts `'x': 99` into `b_obj.__dict__`. Neither `A.x` (`1`) nor `B.x` (`1`) changes.
- **Output**: `['D', 'B', 'C', 'A', 'object'] 3` followed by `1 1 99`.

---

## F. GATE Problem-Solving

### How Questions Are Framed in GATE DA
1. **Code Output Tracing**: Short 6–12 line snippets testing scoping (`UnboundLocalError`, `nonlocal`), closures, mutable defaults, slicing, `+=` aliasing, or generator exhaustion.
2. **Complexity / Data Structure Choice**: Choosing between `list`, `set`, `dict` for $O(1)$ vs $O(n)$ operations.
3. **OOP & MRO**: Predicting attribute lookup order or `super()` execution order.

### Traps to Watch Out For
- **Generator Exhaustion**: `g = (x for x in range(4)); print(sum(g), sum(g))` prints `6 0` (the second `sum(g)` sees an empty exhausted iterator!).
- **`is` vs `==`**: Small integer caching (`-5` to `256`) in CPython is an implementation detail; never rely on `is` for value equality except `is None`.
- **Late-binding closures**: `[lambda: i for i in range(3)]` evaluates to `[2, 2, 2]`.

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — MCQ]
What is the output of the following Python code?
```python
grid = [[0] * 2] * 3
grid[0][1] = 5
print(grid)
```
- (A) `[[0, 5], [0, 0], [0, 0]]`
- (B) `[[0, 5], [0, 5], [0, 5]]`
- (C) `[[5, 0], [5, 0], [5, 0]]`
- (D) `TypeError`

**Solution**: **Correct Answer: (B)**.
`[0] * 2` creates one list `[0, 0]`. Multiplying `[ [0, 0] ] * 3` replicates the *reference* to that single inner list 3 times. Mutating `grid[0][1] = 5` mutates the shared inner list, so all 3 rows become `[0, 5]`.
- **Why (A) is wrong**: Assumes `* 3` performs a deep copy of `[0, 0]`.

---

### Q2. [ORIGINAL PRACTICE — NAT]
What integer is printed by the following Python snippet?
```python
g = (x * x for x in range(4))
s1 = sum(g)
s2 = sum(g)
print(s1 + s2)
```

**Solution**:
`range(4)` yields `0, 1, 2, 3`, so `g` yields `0, 1, 4, 9`.
`s1 = sum(g) = 0 + 1 + 4 + 9 = 14`. This exhausts the generator `g`.
`s2 = sum(g) = 0` (empty iterator).
Thus `s1 + s2 = 14 + 0 = 14`.

---

### Q3. [ORIGINAL PRACTICE — MSQ]
Which of the following Python snippets will raise an exception?
- (A) `d = {(1, 2): "ok"}`
- (B) `d = {(1, [2]): "fail"}`
- (C) `x = 5; def f(): x += 1; f()`
- (D) `a = [1, 2]; b = a[10:20]`

**Solution**: **Correct Answers: (B), (C)**.
- **(B) Raises `TypeError: unhashable type: 'list'`**: A tuple containing a mutable list is not hashable and cannot be a `dict` key.
- **(C) Raises `UnboundLocalError`**: `x += 1` inside `f()` is an assignment, making `x` local to `f()`, so reading `x` before assignment fails.
- **(A) Valid**: Tuple of ints is hashable.
- **(D) Valid**: Out-of-bounds slicing returns `[]` without error.

---

### Q4. [ORIGINAL PRACTICE — MCQ]
What is printed by the following code?
```python
a = [1, 2]
b = a
a += [3]
t1 = (1, 2)
t2 = t1
t1 += (3,)
print(a is b, t1 is t2)
```
- (A) `True True`
- (B) `True False`
- (C) `False True`
- (D) `False False`

**Solution**: **Correct Answer: (B)**.
`list.__iadd__` mutates `a` in-place, so `a` and `b` still refer to the same list (`True`). `tuple` is immutable, so `t1 += (3,)` creates a new tuple and rebinds `t1`, leaving `t2` pointing to `(1, 2)` (`False`).

---

### Q5. [ORIGINAL PRACTICE — MCQ]
What is the output of:
```python
funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])
```
- (A) `[0, 1, 2]`
- (B) `[2, 2, 2]`
- (C) `[3, 3, 3]`
- (D) `NameError`

**Solution**: **Correct Answer: (B)**.
Because of **late binding**, `i` is looked up in the comprehension's enclosing scope when each `f()` is *called*, not when it is defined. After `range(3)` finishes, `i` holds `2`, so all three calls return `2`.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q23` | DA 2025 | MCQ (1M) | Python List Methods (extend vs append) | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q47` | DA 2025 | MCQ (2M) | Python Set Operations & Loop Trace | `B` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q63` | DA 2025 | NAT (2M) | Python Recursion Trace | `160 to 160` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q16` | DA 2026 | MCQ (1M) | Python Mutable Default Argument Behavior | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q39` | DA 2026 | MCQ (2M) | Python Recursion Call Stack Trace | `C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q50` | DA 2026 | MSQ (2M) | Python Closures & Lexical Scoping | `B;D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q58` | DA 2026 | NAT (2M) | Python Recursive Bubble-Pass Swap Counter | `8 to 8` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Cheat Sheet
- **Variables**: References to heap objects. `is` compares `id()`, `==` compares values.
- **Mutability**: Mutable = `list, dict, set`; Immutable = `int, float, str, tuple, frozenset`.
- **LEGB**: Local $\to$ Enclosing $\to$ Global $\to$ Built-in. Assignment anywhere in a function forces Local scope.
- **Generators**: `yield` pauses execution; single-pass iterators; $O(1)$ memory.
- **MRO**: C3 linearization (`Cls.__mro__`). `super()` follows MRO.

### Quick Recall Questions
1. **Why does `def f(x=[]):` cause bugs?** Default argument `[]` is evaluated once at `def` time and shared across all calls.
2. **What does `a[::-1]` do?** Returns a reversed shallow copy of sequence `a`.

---

## J. Mastery Test
**Instructions**: 5 questions | 15 minutes | Total Marks: 8 (Q1–Q2: 1 mark, $-1/3$ for MCQ; Q3–Q5: 2 marks, $-2/3$ for MCQ, $0$ for MSQ/NAT). **Target**: $\ge 6.5 / 8$ without notes.

1. **[1 Mark — MCQ]** Which of the following is **hashable** in Python?
   - (A) `[1, 2]` (B) `{1, 2}` (C) `(1, (2, 3))` (D) `(1, [2, 3])`
2. **[1 Mark — NAT]** What is the output of `len("gate"[1:10:2])`?
3. **[2 Marks — MCQ]** What does the following print?
   ```python
   def gen():
       yield 10
       return 20
   g = gen()
   print(list(g))
   ```
   - (A) `[10, 20]` (B) `[10]` (C) `[20]` (D) `StopIteration`
4. **[2 Marks — NAT]** Trace and find the printed integer:
   ```python
   def f(x, y=[]):
       y.append(x)
       return len(y)
   print(f(1) + f(2) + f(3, [9]))
   ```
5. **[2 Marks — MSQ]** Which statements about Python OOP are **TRUE**?
   - (A) `super()` always calls the direct parent class listed first in `class Child(P1, P2)`.
   - (B) Assigning `self.x = 5` modifies `self.__dict__`, not the class attribute `x`.
   - (C) `__init__` must return `None` (returning another value raises `TypeError`).
   - (D) `Cls.__mro__` is computed using C3 linearization.

### Answer Key & Solutions
1. **(C)**: Tuple of immutable ints/tuples is hashable. Lists, sets, and tuples containing lists are unhashable.
2. **$2$**: `"gate"[1:10:2]` takes indices `1` (`'a'`) and `3` (`'e'`) $\to$ `"ae"`, length `2`.
3. **(B) `[10]`**: `list(g)` iterates until `StopIteration` is raised by `return 20`; the return value of a generator is attached to `StopIteration.value` and is *not* yielded into `list(g)`.
4. **$5$**: `f(1)` appends `1` to default `y` (`[1]`, len `1`); `f(2)` appends `2` to *same* default `y` (`[1, 2]`, len `2`); `f(3, [9])` appends `3` to `[9]` (`[9, 3]`, len `2`). Total $= 1 + 2 + 2 = 5$.
5. **(B), (C), (D)**: (A) is false because `super()` follows the MRO of `type(self)`, which in diamond inheritance can jump to a sibling class before a parent.
