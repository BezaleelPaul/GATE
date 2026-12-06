# 02. Process Synchronization, IPC, and Deadlock

- **Syllabus IDs**: `CS-OS-003`, `CS-OS-004`
- **Paper(s)**: CS (GATE Computer Science & Information Technology)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-007` (Silberschatz, Galvin, Gagne — *Operating System Concepts*, 10th Ed.), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
From `SRC-001` (Section 8: Operating System):
- **System calls, processes, threads, inter-process communication, concurrency and synchronization.**
- **Deadlock.**

### Unique Syllabus IDs Covered
| Syllabus ID | Topic Title | Focus in This Module |
|---|---|---|
| `CS-OS-003` | IPC, Critical Section, Mutex, Semaphores & Classical Sync Problems | Race conditions, 3 CS requirements, Peterson's solution, hardware TSL/CAS, semaphores, Producer-Consumer, Readers-Writers, Dining Philosophers |
| `CS-OS-004` | Deadlock (Conditions, RAG, Banker's Algorithm, Prevention/Avoidance/Detection) | 4 Coffman conditions, Resource Allocation Graphs, Safe State, Banker's Algorithm, Deadlock Detection & Recovery, minimum resource bounds |

### Prerequisites
- **`CS-OS-001`**: Processes, threads, context switching, and shared vs. private memory.

### Related CS/DA Topics
- **CS-only**: Hardware atomic instructions, semaphores, and Banker's algorithm are core **GATE CS** topics (not in GATE DA).
- **Databases (`CS-DB` Transactions)**: Two-Phase Locking (2PL) and wait-for graphs share the exact same deadlock theory (cycle detection) as OS Resource Allocation Graphs.

---

## B. Fundamentals

### 1. Why Synchronization Exists: The Race Condition
Suppose two threads $T_1$ and $T_2$ share a global integer `count = 5` and both execute `count++`. At the machine-code level, `count++` is **not** a single atomic instruction; it is three instructions:
1. `LOAD R1, count`
2. `ADD R1, 1`
3. `STORE count, R1`

If a context switch occurs between steps 1 and 3:
- $T_1$ loads `5` into its register `R1`, increments to `6`, and is **preempted**.
- $T_2$ loads `5` into its `R1`, increments to `6`, stores `6` into `count`.
- $T_1$ resumes and stores its `R1` (`6`) into `count`.
Both threads incremented `count`, yet `count` is **`6` instead of `7`**! This is a **race condition**: the outcome depends on the unpredictable interleaving of concurrent executions.

### 2. Inter-Process Communication (IPC)
Processes (unlike threads) have isolated address spaces, so they communicate via two fundamental models:
1. **Shared Memory**: A region of memory is mapped into the address spaces of both processes (via `shmget`/`mmap`). Fast (no kernel involvement after setup), but requires explicit programmer synchronization.
2. **Message Passing**: Processes exchange messages via kernel-managed `send()` and `receive()` system calls (pipes, FIFOs, message queues, sockets). Easier to synchronize, slower due to kernel copying.

### 3. The Critical Section (CS) Problem
The segment of code where a process accesses shared mutable state is its **Critical Section**. Every valid solution to the CS problem must satisfy **three requirements**:
1. **Mutual Exclusion**: If process $P_i$ is executing in its CS, **no other process** can execute in its CS at the same time.
2. **Progress**: If no process is in its CS and some processes wish to enter, only processes *not* in their remainder section can participate in deciding who enters next, and this selection **cannot be postponed indefinitely** (no deadlock).
3. **Bounded Waiting**: There exists a **bound** on the number of times other processes are allowed to enter their CS after a process has made a request to enter its CS and before that request is granted (no starvation).

### 4. What is a Deadlock?
A **deadlock** is a permanent blocking of a set of processes where every process in the set is waiting for an event (typically resource release) that can **only** be caused by another process in the same set.
> **Deadlock vs. Starvation:** In **deadlock**, *no* process in the cycle can ever proceed. In **starvation (livelock/indefinite postponement)**, the system as a whole makes progress, but one specific process is perpetually overlooked.

---

## C. Complete Conceptual Coverage

### 1. Software Solution: Peterson's Algorithm (2 Processes)
For two processes $P_0$ and $P_1$ (with `j = 1 - i`):
```c
// Shared variables:
int turn;
bool flag[2] = {false, false};

// Process Pi:
flag[i] = true;          // I want to enter
turn = j;                // Politely give priority to the other process
while (flag[j] && turn == j); // Busy wait
// --- CRITICAL SECTION ---
flag[i] = false;         // I am done
```
- **Why it works**:
  - *Mutual Exclusion*: Both $P_0$ and $P_1$ cannot be in CS simultaneously because `turn` can only be `0` or `1`, not both. Whoever wrote `turn` *last* waits!
  - *Progress & Bounded Waiting*: If $P_j$ is not interested (`flag[j] == false`), $P_i$ enters immediately. If $P_j$ exits CS, it sets `flag[j] = false`, allowing $P_i$ to enter within at most 1 turn.
- **Limitation**: Assumes sequential memory consistency (modern CPUs/compilers may reorder `flag[i]=true` and `turn=j` unless memory barriers are used) and uses **busy waiting** (spinlock).

### 2. Hardware Synchronization: `TestAndSet` (TSL) & `CompareAndSwap` (CAS)
Modern CPUs provide **atomic** read-modify-write instructions:
```c
bool TestAndSet(bool *target) {
    bool rv = *target;
    *target = true;
    return rv; // Entire function executes atomically!
}
```
Using TSL for a spinlock (`lock` initialized to `false`):
```c
while (TestAndSet(&lock)); // Acquire lock (busy wait)
// --- CRITICAL SECTION ---
lock = false;              // Release lock
```
- **Satisfies**: Mutual Exclusion, Progress.
- **Does NOT satisfy**: **Bounded Waiting** (a waiting process can starve if another process repeatedly re-acquires `lock` faster). *(Bounded-waiting TSL requires an extra `waiting[n]` array.)*

### 3. Semaphores (`wait`/`P` and `signal`/`V`)
A **semaphore** $S$ is an integer variable accessed only through two **atomic** operations:
```c
wait(S) {   // Also called P(S) or down(S)
    S--;
    if (S < 0) {
        // Add this process to S.list and block() (sleep, NO busy wait)
    }
}
signal(S) { // Also called V(S) or up(S)
    S++;
    if (S <= 0) {
        // Remove a process P from S.list and wakeup(P)
    }
}
```
- **Counting Semaphore**: $S$ can range over unrestricted integers (tracks $k$ identical resource instances).
- **Binary Semaphore (Mutex)**: $S \in \{0, 1\}$. Used for mutual exclusion (`S = 1`) or ordering (`S = 0`).
- **Interpreting negative $S$**: If $S = -k$ ($k > 0$), there are **$k$ processes currently blocked** in $S$'s waiting queue.

### 4. Classical Synchronization Problems
1. **Bounded-Buffer (Producer–Consumer) Problem**:
   - Buffer of size $N$. Three semaphores: `mutex = 1` (CS access), `empty = N` (free slots), `full = 0` (filled slots).
   - **Producer**: `wait(empty); wait(mutex); /* add item */ signal(mutex); signal(full);`
   - **Consumer**: `wait(full); wait(mutex); /* remove item */ signal(mutex); signal(empty);`
   - **CRITICAL TRAP**: If Producer swaps `wait(empty)` and `wait(mutex)` $\implies$ **DEADLOCK** when buffer is full (Producer holds `mutex` and sleeps on `empty`; Consumer cannot acquire `mutex` to drain buffer).
2. **Readers–Writers Problem**:
   - Multiple readers may read simultaneously; writers require exclusive access.
   - First Readers–Writers (Readers' Priority): `rw_mutex = 1`, `mutex = 1`, `read_count = 0`.
     - First reader (`read_count == 1`) does `wait(rw_mutex)`; last reader (`read_count == 0`) does `signal(rw_mutex)`.
     - **Drawback**: Writers can **starve** if readers keep arriving continuously.
3. **Dining Philosophers Problem**:
   - 5 philosophers, 5 chopsticks (`chopstick[5]` initialized to `1`).
   - Naive solution (`wait(chopstick[i]); wait(chopstick[(i+1)%5]);`) $\implies$ **DEADLOCK** if all 5 pick up their left chopstick simultaneously!
   - **Deadlock-free fixes**:
     - Allow at most **4** philosophers at the table simultaneously.
     - **Asymmetric solution**: Odd philosophers pick Left then Right; Even philosophers pick Right then Left.
     - Pick up both chopsticks atomically in a critical section.

### 5. Deadlock Characterization & Handling
**Four Necessary Conditions (Coffman Conditions)** — *all four must hold simultaneously for deadlock to occur*:
1. **Mutual Exclusion**: At least one resource is non-shareable.
2. **Hold and Wait**: A process holds at least one resource while waiting for additional resources.
3. **No Preemption**: Resources cannot be forcibly taken away; they must be released voluntarily.
4. **Circular Wait**: A closed chain $\{P_0, P_1, \dots, P_{k-1}\}$ exists where $P_i$ waits for a resource held by $P_{(i+1)\bmod k}$.

**Resource Allocation Graph (RAG)**:
- Request edge $P_i \to R_j$; Assignment edge $R_j \to P_i$.
- **Single-instance resources**: Cycle in RAG $\iff$ **Deadlock** (necessary AND sufficient).
- **Multi-instance resources**: Cycle in RAG is **necessary, NOT sufficient** (a cycle may exist without deadlock if another process outside the cycle releases an instance).

**Four Strategies to Handle Deadlocks**:
1. **Deadlock Prevention**: Break at least one Coffman condition:
   - *No Hold & Wait*: Request all resources up front (low utilization, starvation).
   - *Allow Preemption*: If a request fails, release all held resources.
   - *Break Circular Wait*: Impose a **total ordering** on resource types ($R_1 < R_2 < \dots < R_m$); processes must request in strictly increasing order. *(Most practical prevention method!)*
2. **Deadlock Avoidance (Banker's Algorithm)**:
   - Dynamically checks whether granting a resource request leaves the system in a **Safe State** (there exists a *safe sequence* $\langle P_{i_1}, \dots, P_{i_n} \rangle$ where every process can finish using currently available + previously released resources).
   - **Safe State $\implies$ No Deadlock**. **Unsafe State $\implies$ Deadlock is *possible* (not guaranteed!)**.
3. **Deadlock Detection & Recovery**: Run detection periodically (Wait-For Graph for single-instance; matrix detection for multi-instance). Recover via process termination or resource preemption (rollback).
4. **Deadlock Ignorance (Ostrich Algorithm)**: Pretend deadlocks never happen (used by Linux/Windows for general user processes).

---

## D. Mathematical Treatment

### 1. Minimum Resources to Guarantee Deadlock Freedom
Suppose $n$ processes compete for $R$ identical instances of a single resource type, and process $P_i$ requires at most $M_i$ instances ($M_i \ge 1$) to complete.
- **Worst-case deadlock-prone state**: Each process holds $M_i - 1$ instances and waits for 1 more. Total held $= \sum_{i=1}^n (M_i - 1)$.
- Adding **1 more instance** guarantees at least one process reaches $M_i$, finishes, and releases all its resources, cascading to completion:
  $$R_{\min} = \left(\sum_{i=1}^n (M_i - 1)\right) + 1 = \left(\sum_{i=1}^n M_i\right) - n + 1$$
- **Special Case (Uniform demand $M_i = k$)**:
  $$R_{\min} = n(k - 1) + 1$$
  And for a given $R$, the **maximum number of processes** that can safely run without deadlock is:
  $$n_{\max} = \left\lfloor \frac{R - 1}{k - 1} \right\rfloor \quad (k > 1)$$

### 2. Banker's Algorithm Equations
For $n$ processes and $m$ resource types:
- $\text{Need}[i][j] = \text{Max}[i][j] - \text{Allocation}[i][j]$
- **Safety Algorithm** (Time complexity: $O(m n^2)$):
  1. Initialize $\text{Work} = \text{Available}$, $\text{Finish}[i] = \text{false}$ for all $i$.
  2. Find $i$ such that $\text{Finish}[i] = \text{false}$ and $\text{Need}[i] \le \text{Work}$ (element-wise).
  3. Set $\text{Work} = \text{Work} + \text{Allocation}[i]$, $\text{Finish}[i] = \text{true}$, repeat step 2.
  4. If $\text{Finish}[i] = \text{true}$ for all $i$, the state is **Safe**.

---

## E. Worked Examples

### Example 1 (Beginner): Minimum Resources for Deadlock Freedom
**Problem:** A system has 3 processes $P_1, P_2, P_3$ sharing a resource $R$. Their maximum requirements are 3, 4, and 6 instances respectively. What is the minimum number of instances of $R$ needed to guarantee that deadlock can never occur?

**Solution:**
Worst-case allocation without anyone finishing:
- $P_1$ holds $3 - 1 = 2$
- $P_2$ holds $4 - 1 = 3$
- $P_3$ holds $6 - 1 = 5$
Total held in worst case $= 2 + 3 + 5 = 10$.
Adding 1 more instance guarantees at least one process can finish:
$$R_{\min} = 10 + 1 = \mathbf{11}$$

---

### Example 2 (Intermediate): Counting Semaphore Value Trace
**Problem:** A counting semaphore $S$ is initialized to `7`. Then `20 P` (wait) operations and `15 V` (signal) operations are performed on $S$. What is the final value of $S$?
**Solution:**
Each `P` decrements $S$ by 1; each `V` increments $S$ by 1 (assuming all blocked processes are eventually woken up as `V`s occur, or simply tracking the net integer value):
$$S_{\text{final}} = 7 - 20 + 15 = \mathbf{2}$$
*(Note: If at any point $S$ became negative, say $-k$, those $k$ processes blocked; subsequent `V` operations woke them up and brought $S$ back up to $+2$.)*

---

### Example 3 (GATE-Level): Banker's Algorithm Safety & Request Check
**Problem:** Consider 5 processes ($P_0$–$P_4$) and 3 resource types ($A, B, C$) with `Available = (3, 3, 2)`:
| Process | Allocation (A B C) | Max (A B C) | Need (A B C) = Max - Alloc |
|---|---|---|---|
| $P_0$ | 0 1 0 | 7 5 3 | **7 4 3** |
| $P_1$ | 2 0 0 | 3 2 2 | **1 2 2** |
| $P_2$ | 3 0 2 | 9 0 2 | **6 0 0** |
| $P_3$ | 2 1 1 | 2 2 2 | **0 1 1** |
| $P_4$ | 0 0 2 | 4 3 3 | **4 3 1** |

1. Is the current state safe? Find a safe sequence.
2. If $P_1$ requests `(1, 0, 2)`, can it be granted immediately?

**Solution:**
1. **Safety Check** ($\text{Work} = (3, 3, 2)$):
   - $P_1$: $\text{Need}(1,2,2) \le (3,3,2)$ $\checkmark \implies \text{Work} = (3,3,2) + (2,0,0) = (5,3,2)$
   - $P_3$: $\text{Need}(0,1,1) \le (5,3,2)$ $\checkmark \implies \text{Work} = (5,3,2) + (2,1,1) = (7,4,3)$
   - $P_0$: $\text{Need}(7,4,3) \le (7,4,3)$ $\checkmark \implies \text{Work} = (7,4,3) + (0,1,0) = (7,5,3)$
   - $P_2$: $\text{Need}(6,0,0) \le (7,5,3)$ $\checkmark \implies \text{Work} = (7,5,3) + (3,0,2) = (10,5,5)$
   - $P_4$: $\text{Need}(4,3,1) \le (10,5,5)$ $\checkmark \implies \text{Work} = (10,5,7)$
   - **Yes, Safe!** Safe sequence: **$\langle P_1, P_3, P_0, P_2, P_4 \rangle$**.
2. **Request $P_1 = (1, 0, 2)$**:
   - Check $\text{Request}_1(1,0,2) \le \text{Need}_1(1,2,2)$ $\checkmark$
   - Check $\text{Request}_1(1,0,2) \le \text{Available}(3,3,2)$ $\checkmark$
   - Pretend to allocate:
     - New `Available` $= (3,3,2) - (1,0,2) = (2, 3, 0)$
     - New `Alloc[P1]` $= (3, 0, 2)$, New `Need[P1]` $= (0, 2, 0)$
   - Run Safety Algorithm with $\text{Work} = (2, 3, 0)$:
     - $P_1$: $(0,2,0) \le (2,3,0)$ $\checkmark \implies \text{Work} = (5,3,2)$
     - Remainder follows $\langle P_3, P_0, P_2, P_4 \rangle$ $\checkmark$!
   - **Yes, the request can be granted immediately.**

---

### Example 4 (Tricky): Deadlock via Semaphore Ordering
**Problem:** Two processes $P_1, P_2$ share binary semaphores `S1 = 1`, `S2 = 1`:
- $P_1$: `wait(S1); wait(S2); /* CS */ signal(S2); signal(S1);`
- $P_2$: `wait(S2); wait(S1); /* CS */ signal(S1); signal(S2);`

Can this deadlock?
**Trace:**
1. $P_1$ executes `wait(S1)` (`S1` becomes `0`) and is preempted.
2. $P_2$ executes `wait(S2)` (`S2` becomes `0`) and then `wait(S1)` ($P_2$ blocks on `S1`).
3. $P_1$ resumes and executes `wait(S2)` ($P_1$ blocks on `S2`).
**Result:** **Yes, Deadlock!** Both are blocked forever. *Fix:* Both must acquire `S1` before `S2` (Resource Ordering).

---

## F. GATE Problem-Solving

1. **Banker's Algorithm Shortcut**: Always check `Request <= Need` AND `Request <= Available` **first**! Many GATE questions give a request exceeding `Need` or `Available`, which is immediately invalid/must wait without running the safety algorithm.
2. **Semaphore Code Tracing**: When given a tricky semaphore program (e.g., `S1 = 1, S2 = 0` with `P` and `V` across two processes), draw a **timeline of possible interleavings** to see if two processes can enter the CS simultaneously (violating Mutual Exclusion) or both block (Deadlock).
3. **Peterson's / TSL Traps**:
   - Peterson's satisfies **all 3** CS requirements (for 2 processes).
   - Basic TSL/Swap satisfies Mutual Exclusion and Progress, **NOT Bounded Waiting**.
4. **RAG Shortcut**: Cycle + Single Instance $\implies$ **Definitely Deadlock**. Cycle + Multi Instance $\implies$ **Maybe Deadlock** (must check if any process in the cycle can still finish using free instances or instances held by non-blocked processes).

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
In the **Bounded-Buffer (Producer–Consumer)** problem using semaphores `mutex = 1`, `empty = N`, and `full = 0`, what happens if the **Consumer** swaps `wait(full)` and `wait(mutex)` (so it executes `wait(mutex)` *before* `wait(full)`) while the Producer remains unchanged?
- (A) Mutual exclusion is violated.
- (B) The system can deadlock when the buffer is empty.
- (C) The system can deadlock when the buffer is full.
- (D) No deadlock occurs; only performance degrades.

> **Answer:** **(B)**
> **Explanation:** If the buffer is **empty** (`full == 0`) and the Consumer runs first, it acquires `mutex = 0`, then blocks on `wait(full)`. When the Producer tries to add an item, it executes `wait(empty)` (succeeds) and then blocks on `wait(mutex)`. Both block forever $\implies$ **Deadlock**. (C) happens if the *Producer* swaps `wait(empty)` and `wait(mutex)`.

---

### Q2. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following statements about **Deadlock** are **TRUE**?
- (A) Every unsafe state in Banker's algorithm immediately leads to a deadlock.
- (B) If a Resource Allocation Graph with multi-instance resources contains a cycle, a deadlock *may* exist, but is not guaranteed.
- (C) Imposing a linear ordering on all resource types prevents deadlock by breaking the Circular Wait condition.
- (D) A system in a safe state is guaranteed to be deadlock-free.

> **Answer:** **(B), (C), (D)**
> **Explanation:** (A) is **FALSE**—an unsafe state only means the OS *cannot guarantee* deadlock avoidance if processes request their maximum remaining needs; processes might release resources early and never deadlock. (B), (C), and (D) are all true.

---

### Q3. [ORIGINAL PRACTICE — NAT, 2 Marks]
A system has **4 identical processes**, each requiring at most **5 instances** of a single resource type $R$ to complete. What is the **minimum number of instances of $R$** required to guarantee that the system is deadlock-free?

> **Answer:** **17**
> **Solution:**
> Using $R_{\min} = n(k - 1) + 1$ with $n = 4, k = 5$:
> $$R_{\min} = 4(5 - 1) + 1 = 16 + 1 = \mathbf{17}$$

---

### Q4. [ORIGINAL PRACTICE — NAT, 2 Marks]
A binary semaphore `S` is initialized to `1`. Five processes $P_1, P_2, P_3, P_4, P_5$ each execute:
`wait(S); /* CS */ signal(S);`
At a certain instant, $P_1$ is inside the critical section, and $P_2, P_3, P_4$ have executed `wait(S)` and are blocked. Assuming the textbook semaphore definition where `wait(S)` decrements `S` before checking `S < 0`, what is the current integer value of `S`?

> **Answer:** **-3**
> **Solution:**
> - Initial `S = 1`.
> - $P_1$ calls `wait(S)` $\implies S = 0$ (enters CS).
> - $P_2, P_3, P_4$ call `wait(S)` $\implies S = -1, -2, -3$ (all 3 block).
> - Current value of $S$ is **$-3$** (magnitude equals the 3 blocked processes).

---

### Q5. [ORIGINAL PRACTICE — MCQ, 2 Marks]
Consider two processes $P_0$ and $P_1$ executing Peterson's solution, but with the two lines in the entry section **swapped**:
```c
turn = j;
flag[i] = true;
while (flag[j] && turn == j);
```
Which requirement(s) will this modified algorithm **violate**?
- (A) Only Progress
- (B) Only Bounded Waiting
- (C) Mutual Exclusion
- (D) None; it still works correctly

> **Answer:** **(C)**
> **Explanation:** Trace: $P_0$ sets `turn = 1` and is preempted *before* setting `flag[0] = true`. $P_1$ sets `turn = 0`, `flag[1] = true`, sees `flag[0] == false`, and enters the CS! Now $P_0$ resumes, sets `flag[0] = true`, sees `turn == 0` (so `turn == 1` is false!), exits the `while` loop, and **also enters the CS**. Mutual Exclusion is violated!

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q40` | CS 2024 | MCQ (2M) | Concurrent Thread Interleaving | `A` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2026-Q29` | CS 2026 | MSQ (1M) | Deadlock Avoidance (Banker's Algorithm) & RAG Edges | `A;C` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q35` | CS 2026 | NAT (1M) | Minimum Resource Instances for Deadlock Freedom | `6 to 6` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2021-S1-OS` | CS 2021 | MSQ (2M) | Counting Semaphore Deadlock and Race Condition | `A;B;D` | `PYQ_DATABASE/CS/CS_LANDMARK_2020_2022.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **3 CS Requirements**: Mutual Exclusion, Progress, Bounded Waiting.
- **Peterson's Algorithm**: Software solution for 2 processes; satisfies all 3 requirements.
- **TSL / CAS**: Hardware atomic instructions; basic spinlock violates Bounded Waiting.
- **Semaphore**: `wait(S)` decrements, blocks if `< 0`; `signal(S)` increments, wakes one if `<= 0`.
- **Coffman Conditions (All 4 needed)**: Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait.
- **Minimum Resources for Deadlock Freedom**:
  - Heterogeneous: $R_{\min} = \sum (M_i - 1) + 1$
  - Homogeneous ($n$ processes, max $k$ each): $R_{\min} = n(k - 1) + 1$
- **Banker's Algorithm**: $\text{Need} = \text{Max} - \text{Allocation}$. Safe $\implies$ No Deadlock. Unsafe $\not\implies$ Guaranteed Deadlock.

### Quick Recall Questions
1. *Can a single-instance RAG have a cycle without a deadlock?* **No** (for single-instance resources, cycle $\iff$ deadlock).
2. *Which Coffman condition is broken by numbered resource allocation?* **Circular Wait.**
3. *In Readers–Writers (first problem), who can starve?* **Writers.**

---

## J. Mastery Test
**Instructions:** 5 questions | **15 minutes** | Total Marks: **8**. Target: **$\ge 6.5 / 8$ ($\ge 80\%$) without notes**.

1. **(1 Mark — MCQ)** Which of the following synchronization mechanisms does **NOT** use busy waiting?
   - (A) Peterson's solution
   - (B) `TestAndSet` spinlock
   - (C) Blocking semaphore (`wait`/`signal` with sleep queue)
   - (D) `CompareAndSwap` spinlock
2. **(1 Mark — MCQ)** If a system has 3 resource instances and each process requires at most 2 instances to complete, what is the **maximum number of processes** that can be in the system without any possibility of deadlock?
   - (A) 1
   - (B) 2
   - (C) 3
   - (D) 4
3. **(2 Marks — NAT)** A counting semaphore $S$ is initialized to `10`. After `12 P` operations and `x V` operations, the final value of $S$ is `3`. Find $x$.
4. **(2 Marks — MSQ)** Consider Banker's algorithm. Which of the following statements are **TRUE**?
   - (A) If a request `Req_i` satisfies `Req_i <= Available`, it is always safe to grant it immediately.
   - (B) If `Req_i > Need_i`, the process has exceeded its maximum claim (error).
   - (C) The time complexity of the safety algorithm for $n$ processes and $m$ resource types is $O(m n^2)$.
   - (D) A safe sequence, if it exists, is always unique.
5. **(2 Marks — NAT)** A system has 3 processes $P_1, P_2, P_3$ with maximum resource needs of $4, 6, 8$ units respectively of a single resource type. Currently they hold $2, 3, 5$ units respectively, and $2$ units are available. Is the state safe? If safe, enter `1`; if unsafe, enter `0`.

### Answer Key & Solutions
1. **(C)** Blocking semaphores put waiting processes into a sleep queue (`Blocked` state), freeing the CPU.
2. **(B)** $n_{\max} = \lfloor (R - 1)/(k - 1) \rfloor = \lfloor (3 - 1)/(2 - 1) \rfloor = \mathbf{2}$. (With 3 processes, each could hold 1 and wait for 1 $\implies$ deadlock!)
3. **5**: $10 - 12 + x = 3 \implies x = \mathbf{5}$.
4. **(B), (C)**: (A) is false because granting `Req_i <= Available` might leave the system in an *unsafe* state. (D) is false because multiple safe sequences can exist.
5. **1** (Safe):
   - $\text{Need}_1 = 4-2 = 2$, $\text{Need}_2 = 6-3 = 3$, $\text{Need}_3 = 8-5 = 3$.
   - $\text{Work} = 2$: $P_1$ finishes ($\text{Need}_1 = 2 \le 2$) $\implies \text{Work} = 2 + 2 = 4$.
   - Now $P_2$ ($\text{Need}_2 = 3 \le 4$) finishes $\implies \text{Work} = 4 + 3 = 7$.
   - Now $P_3$ ($\text{Need}_3 = 3 \le 7$) finishes. Safe sequence $\langle P_1, P_2, P_3 \rangle \implies \mathbf{1}$.
