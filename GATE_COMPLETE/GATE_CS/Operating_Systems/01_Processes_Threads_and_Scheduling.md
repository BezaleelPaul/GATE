# 01. Processes, Threads, System Calls, and CPU/I/O Scheduling

- **Syllabus IDs**: `CS-OS-001`, `CS-OS-002`
- **Paper(s)**: CS (GATE Computer Science & Information Technology)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-007` (Silberschatz, Galvin, Gagne — *Operating System Concepts*, 10th Ed.), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
From `SRC-001` (Section 8: Operating System):
- **System calls, processes, threads, inter-process communication, concurrency and synchronization.**
- **CPU and I/O scheduling.**

### Unique Syllabus IDs Covered
| Syllabus ID | Topic Title | Focus in This Module |
|---|---|---|
| `CS-OS-001` | OS Basics, System Calls, Processes & Threads | Dual-mode execution, trap/syscall mechanism, PCB, process states, `fork()`/`exec()`/`wait()`/`exit()`, ULT vs KLT, threading models |
| `CS-OS-002` | CPU Scheduling (FCFS, SJF, SRTF, RR, Priority) & I/O Scheduling | Scheduling metrics, preemptive vs non-preemptive algorithms, multilevel queues, context switch overhead, CPU + I/O burst overlap |

### Prerequisites
- **Computer Organization & Architecture (`CS-COA-005`)**: Interrupts, exceptions, CPU registers (PC, SP, PSW), stack frames, and memory hierarchy.
- **C Programming & Data Structures**: Pointers, stack vs heap allocation, queues, priority queues (heaps).

### Related CS/DA Topics
- **CS-only**: Process control (`fork`, `exec`), OS-level scheduling, dual-mode protection, and kernel/user thread models are core **GATE CS** topics (not in the GATE DA syllabus).
- **Connections within OS**: `CS-OS-001` is the foundation for `CS-OS-003` (Synchronization), `CS-OS-004` (Deadlock), `CS-OS-005` (Memory Management), and `CS-OS-007` (File Systems).

---

## B. Fundamentals

### 1. Why an Operating System Needs Protection: Dual-Mode Operation
Imagine running a C program with a bug that writes to memory address `0x00000000` or executes a `HALT` instruction. If the CPU allowed any program to touch any hardware resource directly, one buggy (or malicious) program could crash the entire computer or read another user's passwords.

To prevent this, modern CPUs provide **hardware support for at least two execution modes**, controlled by a single hardware bit in the **Program Status Word (PSW)** called the **Mode Bit**:
- **Kernel Mode (Supervisor/Monitor Mode, Mode Bit = `0`)**: The CPU can execute **all** instructions (including **privileged instructions** such as `HALT`, modifying page table base registers, disabling interrupts, or direct I/O port access) and access all memory.
- **User Mode (Mode Bit = `1`)**: The CPU can only execute **non-privileged instructions** and can only access memory mapped to its own process. Attempting a privileged instruction in user mode triggers a **hardware trap** (protection fault), transferring control to the OS kernel, which typically terminates the offending process.

### 2. System Calls: How User Programs Request OS Services
A user program cannot read a file or create a process directly—those require privileged hardware access. Instead, it asks the OS kernel via a **System Call** (an API-wrapped software interrupt/trap).

**Step-by-step execution of a system call (e.g., `read(fd, buf, n)`):**
1. User program calls the C library wrapper `read()`, which places the system call number and arguments in CPU registers (or on the user stack).
2. The wrapper executes a special **trap instruction** (e.g., `syscall` on x86-64, `int 0x80` on legacy x86, `svc` on ARM).
3. Hardware atomically:
   - Saves the user `PC` and `PSW`,
   - Switches **Mode Bit from `1` (user) to `0` (kernel)**,
   - Jumps to the **Interrupt/Trap Vector Table** entry for system calls.
4. The kernel's **system call dispatcher** validates arguments, executes the requested service in kernel mode, and places the return value in a register.
5. The kernel executes a return-from-trap instruction (`sysret`/`iret`), restoring the user `PC` and switching **Mode Bit back to `1`**.

> **Key Distinction — Mode Switch vs. Context Switch:**
> A **mode switch** (User $\to$ Kernel $\to$ User within the *same* process) only saves/restores minimal registers and flips the mode bit. A **context switch** switches the CPU from *one process to another*, requiring saving/restoring the full PCB, kernel stack, and (if switching address spaces) flushing/updating TLB/page-table pointer (`CR3`). Every context switch involves kernel mode, so it is **much more expensive** than a mode switch.

### 3. What is a Process?
A **program** is a passive entity—an executable file sitting on disk. A **process** is an **active entity**—a program in execution, along with its current state (registers, memory, open files).

#### Memory Layout of a Process
```
High Address  +------------------------+
              |  Command-line args &   |
              |  Environment variables |
              +------------------------+
              |         Stack          |  (Local variables, return addresses; grows DOWN)
              |           |            |
              |           v            |
              |                        |
              |           ^            |
              |           |            |
              |          Heap          |  (Dynamic memory: malloc/free; grows UP)
              +------------------------+
              |          BSS           |  (Uninitialized global/static vars, zero-filled)
              +------------------------+
              |          Data          |  (Initialized global/static variables)
              +------------------------+
Low Address   |          Text          |  (Compiled machine code; read-only & shareable)
              +------------------------+
```

#### Process Control Block (PCB)
The OS represents each process internally using a kernel data structure called the **PCB** (in Linux, `struct task_struct`). It stores:
- **Process ID (PID)** and Parent PID (PPID)
- **Process State** (Ready, Running, Waiting, etc.)
- **Program Counter (PC)** and **CPU Registers** (saved during context switch)
- **CPU Scheduling Info** (priority, scheduling queue pointers)
- **Memory Management Info** (page table pointer / base-limit registers)
- **Accounting Info** (CPU time used, time limits)
- **I/O Status Info** (list of open file descriptors, allocated I/O devices)

### 4. Process States & Schedulers
```
          Admitted                 Dispatched (Short-Term Scheduler)
[New] --------------> [Ready] -------------------------------------> [Running]
                         ^                                           /   |   \
                         |         Interrupt / Time Quantum         /    |    \ Exit
                         +-----------------------------------------+     |     v
                         |                                               |  [Terminated]
                         | I/O or Event                                  |
                         | Completion                                    | I/O or Event Wait
                         +----------------- [Waiting / Blocked] <--------+
```
*(In a **7-state model**, **Suspended Ready** and **Suspended Blocked** states are added when the **Medium-Term Scheduler** swaps processes out to disk to relieve memory pressure.)*

- **Long-Term Scheduler (Job Scheduler)**: Moves processes from `New` $\to$ `Ready`. Controls the **degree of multiprogramming** (number of processes in memory). Runs infrequently. Must balance **I/O-bound** and **CPU-bound** processes.
- **Short-Term Scheduler (CPU Scheduler)**: Selects which `Ready` process gets the CPU (`Ready` $\to$ `Running`). Runs very frequently (milliseconds), so it must be **extremely fast**.
- **Medium-Term Scheduler**: Swaps processes out of main memory to disk (`Ready`/`Waiting` $\to$ `Suspended`) and back in later, reducing the degree of multiprogramming when memory is overcommitted.

### 5. Threads: Lightweight Processes
Creating a process requires duplicating an entire address space and PCB. If a web server needs to handle 1,000 concurrent requests, creating 1,000 processes is slow and wastes RAM.

A **thread** is the **basic unit of CPU utilization** within a process. Multiple threads in the same process:
- **SHARE**: Code (Text) section, Data & BSS (global variables), Heap (dynamically allocated memory), Open files, Signals, Process ID.
- **PRIVATE (Per-Thread)**: Thread ID (TID), Program Counter (PC), Register set, **Stack** (for local variables and function calls), Thread-local storage.

---

## C. Complete Conceptual Coverage

### 1. Process Creation & Termination (`fork`, `exec`, `wait`, `exit`)
In POSIX/Unix systems:
- **`fork()`**: Creates an exact duplicate child process. Called **once**, returns **twice**:
  - Returns **`0`** to the **child** process.
  - Returns **`> 0` (Child's PID)** to the **parent** process.
  - Returns **`-1`** on failure (no child created).
  - Modern OSes use **Copy-on-Write (CoW)**: parent and child initially share physical pages marked read-only; a physical copy is made only when either writes to a page.
- **`exec()` family (`execl`, `execv`, `execvp`, etc.)**: Replaces the current process's memory image (Text, Data, Heap, Stack) with a new program. PID does **not** change! Does not return on success.
- **`wait(&status)`**: Suspends the parent until one of its children terminates, and reaps the child's exit status from the process table.
- **`exit(status)`**: Terminates the calling process, closes open files, frees memory, and leaves the exit status in the PCB for the parent.

**Zombie vs. Orphan Process:**
- **Zombie Process**: A child that has called `exit()` (terminated), but its parent has **not** yet called `wait()`. Its memory is freed, but its **PCB entry remains** in the process table to hold its exit status.
- **Orphan Process**: A child whose parent has terminated **before** the child. In Unix, `init` (PID 1) or `systemd` adopts the orphan and later reaps it via `wait()`.

### 2. User-Level Threads (ULT) vs. Kernel-Level Threads (KLT)
| Feature | User-Level Threads (ULT) | Kernel-Level Threads (KLT) |
|---|---|---|
| **Managed by** | User-space thread library (e.g., POSIX user threads, green threads) | OS Kernel (e.g., Linux `clone()`, Windows threads) |
| **Kernel awareness** | Kernel sees only a single process | Kernel is aware of every thread |
| **Creation & Switching** | Very fast (no system call / mode switch) | Slower (requires system call & kernel mode) |
| **Blocking System Call** | **Blocks the entire process** (all threads freeze!) | **Only the calling thread blocks**; other threads run |
| **Multiprocessor Parallelism** | **No** (kernel schedules only 1 process on 1 core) | **Yes** (kernel can schedule threads on different cores) |

**Multithreading Models:**
1. **Many-to-One**: Many ULTs mapped to 1 KLT (fast, no parallelism, one blocking call blocks all).
2. **One-to-One**: Each ULT mapped to 1 KLT (true parallelism, non-blocking, higher creation overhead; used by Linux/Windows).
3. **Many-to-Many**: $M$ ULTs multiplexed onto $N$ KLTs ($N \le M$). Combines parallelism with low overhead.

### 3. CPU Scheduling Criteria & Algorithms
#### Key Metrics
For a process $P_i$ with **Arrival Time** ($AT_i$) and **CPU Burst Time** ($BT_i$):
- **Completion Time ($CT_i$)**: Time at which $P_i$ finishes execution.
- **Turnaround Time ($TAT_i$)**: Total time spent in the system: $TAT_i = CT_i - AT_i$.
- **Waiting Time ($WT_i$)**: Total time spent waiting in the Ready queue: $WT_i = TAT_i - BT_i$ *(for pure CPU-bound processes without I/O)*.
- **Response Time ($RT_i$)**: Time from arrival until the **first** time the process gets the CPU: $RT_i = \text{First CPU Time}_i - AT_i$.
- **CPU Utilization**: $\frac{\text{Busy Time}}{\text{Total Time}} \times 100\%$.
- **Throughput**: $\frac{\text{Number of Processes Completed}}{\text{Total Time}}$.

#### Scheduling Algorithms
1. **FCFS (First-Come, First-Served)** — *Non-preemptive*:
   - Schedules in order of arrival. Simple, starvation-free.
   - **Convoy Effect**: Short CPU-bound processes get stuck behind one long CPU-bound process, causing high average waiting time and poor I/O device utilization.
2. **SJF (Shortest Job First)** — *Non-preemptive*:
   - Among currently arrived ready processes, picks the one with the smallest $BT$.
   - **Provably optimal** (minimum average WT) among all *non-preemptive* algorithms when all processes arrive simultaneously (or over any fixed set of ready jobs).
   - **Limitation**: Cannot know future CPU burst lengths exactly (estimated via exponential averaging: $\tau_{n+1} = \alpha t_n + (1 - \alpha)\tau_n$). Can cause **starvation** of long jobs.
3. **SRTF (Shortest Remaining Time First)** — *Preemptive SJF*:
   - Whenever a new process arrives with $BT < \text{remaining time of currently running process}$, the CPU preempts the running process.
   - **Provably optimal** (minimum average WT) across **all** scheduling algorithms (preemptive and non-preemptive).
   - Can cause **starvation** of long jobs.
4. **Priority Scheduling** — *Preemptive or Non-preemptive*:
   - Each process has a priority. Ties broken by FCFS.
   - **Starvation (Indefinite Blocking)**: Low-priority processes may never run.
   - **Solution — Aging**: Gradually increase the priority of processes that wait in the ready queue for a long time.
5. **Round Robin (RR)** — *Preemptive*:
   - Designed for time-sharing systems. Ready queue is a FIFO circular queue; each process gets at most **time quantum $q$** before being preempted and placed at the tail of the ready queue.
   - **Starvation-free** and gives good **Response Time**.
   - **Edge cases**:
     - If $q \to \infty$ (specifically $q \ge \max(BT_i)$), RR behaves identically to **FCFS**.
     - If $q$ is too small, **context switch overhead** dominates, degrading throughput.
   - **Tie-breaking convention in GATE**: If a running process's quantum expires at time $t$ AND a new process arrives at exact time $t$, **newly arrived processes enter the ready queue before the preempted process is re-queued** (unless stated otherwise).
6. **Multilevel Queue (MLQ) & Multilevel Feedback Queue (MLFQ)**:
   - **MLQ**: Partitions ready queue into fixed queues (e.g., System, Interactive, Batch) with fixed priorities or time-sliced scheduling between queues. Processes stay in their assigned queue permanently.
   - **MLFQ**: Allows processes to **move between queues**. CPU-intensive processes are demoted to lower-priority queues (with larger time quanta); I/O-bound / interactive processes stay in high-priority queues; aging promotes starved processes upward.

### 4. CPU + I/O Burst Scheduling
Real processes alternate between **CPU bursts** and **I/O bursts**:
`CPU burst -> I/O burst -> CPU burst -> ... -> Terminate`.
- While Process A is doing I/O (in the `Waiting` state), the CPU is **free** to execute Process B!
- **Crucial Warning**: For a process with I/O, $WT_i = TAT_i - (\text{Total CPU Burst}_i + \text{Total I/O Time}_i)$, NOT $TAT_i - \text{CPU Burst}_i$!

---

## D. Mathematical Treatment

### 1. Exponential Averaging for Burst Prediction (SJF/SRTF)
$$\tau_{n+1} = \alpha t_n + (1 - \alpha)\tau_n$$
where $t_n$ is the actual length of the $n$-th CPU burst, $\tau_n$ is the predicted length of the $n$-th burst, and $0 \le \alpha \le 1$.
Expanding recursively:
$$\tau_{n+1} = \alpha t_n + (1-\alpha)\alpha t_{n-1} + (1-\alpha)^2 \alpha t_{n-2} + \dots + (1-\alpha)^n \tau_0$$
- If $\alpha = 0$: $\tau_{n+1} = \tau_0$ (recent history ignored).
- If $\alpha = 1$: $\tau_{n+1} = t_n$ (only the most recent burst matters).
- Typically $\alpha = 0.5$.

### 2. Number of Processes Created by `fork()`
- **Sequential `fork()` calls**: If a program executes $n$ unconditional `fork()` statements in sequence:
  $$\text{Total processes} = 2^n, \quad \text{Number of new child processes} = 2^n - 1$$
  *Derivation*: Each `fork()` doubles the number of currently executing processes. Starting with $1$ process: $1 \to 2 \to 4 \to \dots \to 2^n$.
- **Conditional `fork()` with `&&` / `||`**: Short-circuit evaluation applies!
  - `A && B`: `B` executes **only if** `A` returns non-zero (Parent).
  - `A || B`: `B` executes **only if** `A` returns `0` (Child).

### 3. Round Robin with Context Switch Overhead ($\delta$)
If each context switch takes $\delta$ time units:
- A process with burst $B$ running in quantum $q$ experiences $\lceil B / q \rceil$ dispatches.
- **Overhead Trap**: Do **not** add a context switch at time $0$ unless explicitly told the CPU must switch from an idle/kernel state, and do **not** add a context switch when the **same** process continues running because the ready queue is empty!

---

## E. Worked Examples

### Example 1 (Beginner): `fork()` Process Tree with Short-Circuiting
**Problem:** How many **total processes** (including the initial parent) are created by the following C code?
```c
int main() {
    fork() && fork() || fork();
    return 0;
}
```
**Step-by-Step Trace:**
Remember C operator precedence: `&&` has higher precedence than `||`, so this parses as `(fork_1() && fork_2()) || fork_3()`.
1. Start with initial process $P_0$.
2. $P_0$ executes `fork_1()`:
   - $P_0$ receives `pid > 0` (**True**).
   - Child $C_1$ receives `0` (**False**).
3. **Branch $P_0$**: Since `fork_1()` is True, `&&` must evaluate `fork_2()`:
   - $P_0$ receives `pid > 0` (**True**). Now `(True && True)` is **True**, so `||` **short-circuits**! $P_0$ does NOT call `fork_3()`. ($P_0$ finishes: **1**)
   - Child $C_2$ (from $P_0$'s `fork_2()`) receives `0` (**False**). Now `(True && False)` is **False**, so `||` MUST evaluate `fork_3()`:
     - $C_2$ receives `pid > 0` (**2**)
     - Child $C_3$ (from $C_2$'s `fork_3()`) receives `0` (**3**)
4. **Branch $C_1$**: Since `fork_1()` returned `0` (**False**), `&&` **short-circuits** to **False**! $C_1$ skips `fork_2()`, and since the left side of `||` is False, $C_1$ MUST evaluate `fork_3()`:
   - $C_1$ receives `pid > 0` (**4**)
   - Child $C_4$ (from $C_1$'s `fork_3()`) receives `0` (**5**)

**Answer:** **5 total processes** (4 new children).

---

### Example 2 (Intermediate): FCFS vs. SJF vs. SRTF
**Problem:** Consider the following 4 processes:
| Process | Arrival Time ($AT$) | Burst Time ($BT$) |
|---|---|---|
| $P_1$ | 0 | 8 |
| $P_2$ | 1 | 4 |
| $P_3$ | 2 | 9 |
| $P_4$ | 3 | 5 |

Compute Average Turnaround Time (TAT) and Average Waiting Time (WT) under **FCFS**, **SJF (non-preemptive)**, and **SRTF**.

**Solution:**
1. **FCFS**:
   - Gantt: `| P1 (0-8) | P2 (8-12) | P3 (12-21) | P4 (21-26) |`
   - $TAT$: $P_1 = 8-0=8$, $P_2 = 12-1=11$, $P_3 = 21-2=19$, $P_4 = 26-3=23 \implies \text{Avg TAT} = \frac{61}{4} = \mathbf{15.25}$
   - $WT$: $P_1 = 0$, $P_2 = 7$, $P_3 = 10$? Wait: $19 - 9 = 10$, $P_4 = 23 - 5 = 18 \implies$ Wait: let's check $P_3$ carefully: $CT=21, AT=2 \implies TAT=19, WT=19-9=10$. Wait: $0+7+10+18 = 35$, $35/4 = 8.75$! Let's double check:
     - $P_1$: $WT = 0 - 0 = 0$
     - $P_2$: $WT = 8 - 1 = 7$
     - $P_3$: $WT = 12 - 2 = 10$
     - $P_4$: $WT = 21 - 3 = 18$
     - Sum $= 0 + 7 + 10 + 18 = 35 \implies \text{Avg WT} = \mathbf{8.75}$. *(Always compute $WT = TAT - BT$ directly from the table to avoid arithmetic slips!)*
2. **SJF (Non-preemptive)**:
   - At $t=0$: only $P_1$ is ready. $P_1$ runs `0..8`.
   - At $t=8$: $P_2(4), P_3(9), P_4(5)$ are all ready. Shortest is $P_2(4) \to$ `8..12`.
   - Next shortest is $P_4(5) \to$ `12..17`.
   - Last is $P_3(9) \to$ `17..26`.
   - Gantt: `| P1 (0-8) | P2 (8-12) | P4 (12-17) | P3 (17-26) |`
   - $TAT$: $P_1=8, P_2=11, P_4=14, P_3=24 \implies \text{Avg TAT} = \frac{57}{4} = \mathbf{14.25}$
   - $WT$: $P_1=0, P_2=7, P_4=9, P_3=15 \implies \text{Avg WT} = \frac{31}{4} = \mathbf{7.75}$
3. **SRTF (Preemptive SJF)**:
   - $t=0$: $P_1$ starts (rem=8).
   - $t=1$: $P_2(4)$ arrives. $P_1$ has rem=7 $> 4$, so $P_2$ preempts $P_1$.
   - $t=2$: $P_3(9)$ arrives; $P_2$ has rem=3 $< 9$, continues.
   - $t=3$: $P_4(5)$ arrives; $P_2$ has rem=2 $< 5$, continues.
   - $t=5$: $P_2$ finishes! Ready: $P_1(7), P_3(9), P_4(5)$. $P_4(5)$ runs `5..10`.
   - $t=10$: $P_4$ finishes! Ready: $P_1(7), P_3(9)$. $P_1(7)$ runs `10..17`.
   - $t=17$: $P_1$ finishes! $P_3(9)$ runs `17..26`.
   - Gantt: `| P1 (0-1) | P2 (1-5) | P4 (5-10) | P1 (10-17) | P3 (17-26) |`
   - $TAT$: $P_1=17-0=17$, $P_2=5-1=4$, $P_3=26-2=24$, $P_4=10-3=7 \implies \text{Avg TAT} = \frac{52}{4} = \mathbf{13.00}$
   - $WT$: $P_1=9$, $P_2=0$, $P_3=15$, $P_4=2 \implies \text{Avg WT} = \frac{26}{4} = \mathbf{6.50}$

---

### Example 3 (GATE-Level): Round Robin with Staggered Arrivals
**Problem:** Compute Average TAT, Average WT, and Average Response Time for the following processes using **Round Robin ($q = 3$)**:
| Process | $AT$ | $BT$ |
|---|---|---|
| $P_1$ | 0 | 5 |
| $P_2$ | 1 | 3 |
| $P_3$ | 2 | 8 |
| $P_4$ | 4 | 2 |

**Step-by-Step Ready Queue Trace:**
- $t=0$: $P_1$ arrives. Queue: `[P1]`. Dispatch $P_1$ for `0..3` ($P_1$ rem=2).
  - During `0..3`: $P_2$ arrives at $t=1$, $P_3$ arrives at $t=2$. Queue: `[P2, P3]`.
  - At $t=3$: $P_1$ is re-queued at tail. Queue: `[P2, P3, P1]`.
- $t=3$: Dispatch $P_2$ for `3..6` ($P_2$ rem=0, **finishes at 6**).
  - During `3..6`: $P_4$ arrives at $t=4$. Queue: `[P3, P1, P4]`.
- $t=6$: Dispatch $P_3$ for `6..9` ($P_3$ rem=5).
  - At $t=9$: $P_3$ re-queued. Queue: `[P1, P4, P3]`.
- $t=9$: Dispatch $P_1$ for `9..11` ($P_1$ rem=0, **finishes at 11**). Queue: `[P4, P3]`.
- $t=11$: Dispatch $P_4$ for `11..13` ($P_4$ rem=0, **finishes at 13**). Queue: `[P3]`.
- $t=13$: Dispatch $P_3$ for `13..16` (rem=2), then `16..18` (**finishes at 18**).

**Results:**
- $P_1$: $CT=11, TAT=11, WT=6, RT=0-0=0$
- $P_2$: $CT=6, TAT=5, WT=2, RT=3-1=2$
- $P_3$: $CT=18, TAT=16, WT=8, RT=6-2=4$
- $P_4$: $CT=13, TAT=9, WT=7, RT=11-4=7$
- **Avg TAT** $= \frac{41}{4} = \mathbf{10.25}$, **Avg WT** $= \frac{23}{4} = \mathbf{5.75}$, **Avg RT** $= \frac{13}{4} = \mathbf{3.25}$.

---

### Example 4 (Tricky): Buffered `printf()` with `fork()`
**Problem:** What is printed by the following C program (assuming standard output is line-buffered or block-buffered)?
```c
#include <stdio.h>
#include <unistd.h>
int main() {
    printf("Hello");   // NO newline!
    fork();
    printf(" World\n");
    return 0;
}
```
**Trace:**
- `printf("Hello")` writes `"Hello"` into the **user-space `stdout` buffer** (in the process's Data/Heap memory), NOT immediately to the screen, because there is no `\n` and no `fflush(stdout)`.
- `fork()` duplicates the entire user-space memory—**including the `stdout` buffer containing `"Hello"`**!
- Now BOTH parent and child have `"Hello"` in their `stdout` buffers.
- Both execute `printf(" World\n")`, flushing `"Hello World\n"` twice!
- **Output:** `"Hello World\n"` printed **twice** (2 lines). If the first `printf` had been `printf("Hello\n");` (on a terminal), it would flush before `fork()`, printing `"Hello"` once and `" World"` twice.

---

## F. GATE Problem-Solving

1. **Sanity Check on Gantt Charts**: Always verify that $\text{Last CT} - \text{Total Idle Time} = \sum BT_i$. If they don't match, you missed a burst or miscalculated a preemption!
2. **FCFS vs. RR Tie-Breaking**: When two events happen at the same instant $t$ in RR (a quantum expires AND a new process arrives), always place the **new arrival** into the ready queue *before* re-appending the preempted process, unless the question explicitly specifies otherwise.
3. **Starvation Checklist**:
   - **Can starve**: SJF, SRTF, Non-aging Priority, MLQ (lower queues).
   - **Cannot starve**: FCFS, Round Robin, Priority with Aging, MLFQ with Aging.
4. **Thread Sharing Trap**: GATE loves asking what threads share vs. don't share. Remember: **Stack + Registers + PC = Private**; **Heap + Global Data + Code + Open Files = Shared**.
5. **`fork()` Loop Formula**: `for (i = 0; i < n; i++) fork();` creates $2^n$ total processes ($2^n - 1$ children). Look out for `if (fork() == 0)` inside loops—that creates a linear chain of $n+1$ processes instead of $2^n$!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Which of the following statements about **User-Level Threads (ULT)** and **Kernel-Level Threads (KLT)** is **FALSE**?
- (A) A blocking system call by one ULT blocks all other ULTs in the same process.
- (B) Context switching between ULTs of the same process does not require kernel mode.
- (C) Multiple ULTs of the same process can execute simultaneously on a multicore CPU without kernel support.
- (D) KLTs allow one thread to remain runnable while another thread in the same process blocks on I/O.

> **Answer:** **(C)**
> **Explanation:** The kernel is unaware of ULTs and schedules the entire process as a single unit on at most one CPU core at a time. Hence, ULTs cannot achieve true multicore parallelism without kernel support (e.g., 1:1 or M:N mapping). (A), (B), and (D) are all true.

---

### Q2. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following pairs of scheduling algorithms are **guaranteed to be starvation-free** (assuming finite CPU bursts)?
- (A) First-Come, First-Served (FCFS)
- (B) Shortest Remaining Time First (SRTF)
- (C) Round Robin (RR) with fixed finite quantum $q > 0$
- (D) Non-preemptive Priority Scheduling without aging

> **Answer:** **(A), (C)**
> **Explanation:** FCFS serves every process in arrival order, and RR gives every ready process a quantum $q$ in cyclic order, so neither can starve. SRTF (B) can starve a long job if short jobs keep arriving. Priority without aging (D) can starve low-priority jobs.

---

### Q3. [ORIGINAL PRACTICE — NAT, 2 Marks]
Consider the following 5 processes scheduled using **SRTF**:
| Process | $AT$ | $BT$ |
|---|---|---|
| $P_1$ | 0 | 4 |
| $P_2$ | 1 | 5 |
| $P_3$ | 2 | 2 |
| $P_4$ | 3 | 1 |
| $P_5$ | 4 | 6 |

Find the **Average Waiting Time** (in time units, up to 2 decimal places).

> **Answer:** **3.60**
> **Solution:**
> - $t=0..4$: $P_1$ starts with $BT=4$. At $t=1$, $P_1(\text{rem}=3) < P_2(5)$. At $t=2$, $P_1(\text{rem}=2) \le P_3(2)$ (tie: $P_1$ continues). At $t=3$, $P_1(\text{rem}=1) \le P_4(1)$ ($P_1$ continues). $P_1$ finishes at $t=4$.
> - $t=4$: Ready: $P_2(5), P_3(2), P_4(1), P_5(6)$. Shortest is $P_4(1) \to$ runs `4..5`.
> - $t=5$: Shortest is $P_3(2) \to$ runs `5..7`.
> - $t=7$: Shortest is $P_2(5) \to$ runs `7..12`.
> - $t=12$: $P_5(6) \to$ runs `12..18`.
> - $CT$: $P_1=4, P_4=5, P_3=7, P_2=12, P_5=18$.
> - $TAT$: $P_1=4, P_2=11, P_3=5, P_4=2, P_5=14$.
> - $WT = TAT - BT$: $P_1=0, P_2=6, P_3=3, P_4=1, P_5=8$.
> - $\text{Avg WT} = \frac{0+6+3+1+8}{5} = \frac{18}{5} = \mathbf{3.60}$.
> *(Distractor trap: Preempting $P_1$ at $t=2$ or $t=3$ on a tie gives the same completion times here, or a different schedule if tie-breaking isn't careful—always keep the running process on a tie!)*

---

### Q4. [ORIGINAL PRACTICE — NAT, 2 Marks]
Using the **same 5 processes** from Q3, find the **Average Turnaround Time** under **Round Robin with time quantum $q = 2$**.

> **Answer:** **9.40**
> **Solution:**
> - Gantt: `P1(0-2) | P2(2-4) | P3(4-6) | P1(6-8) | P4(8-9) | P5(9-11) | P2(11-13) | P5(13-15) | P2(15-16) | P5(16-18)`
> - $CT$: $P_1=8, P_2=16, P_3=6, P_4=9, P_5=18$.
> - $TAT = CT - AT$: $P_1=8, P_2=15, P_3=4, P_4=6, P_5=14$.
> - $\text{Avg TAT} = \frac{8+15+4+6+14}{5} = \frac{47}{5} = \mathbf{9.40}$.

---

### Q5. [ORIGINAL PRACTICE — NAT, 1 Mark]
How many **new child processes** are created when the following C code is executed?
```c
int main() {
    for (int i = 0; i < 3; i++) {
        if (fork() == 0) {
            fork();
            break;
        }
    }
    return 0;
}
```
> **Answer:** **6**
> **Solution:**
> - Iteration $i=0$: $P_0$ calls `fork()`, creating $C_1$. $P_0$ gets $>0$ (skips `if`, continues loop). $C_1$ gets $0$, enters `if`, calls `fork()` (creating $C_{1a}$), and both $C_1$ and $C_{1a}$ execute `break`. (**2 children** created in $i=0$).
> - Iteration $i=1$: Only $P_0$ is in the loop! Same thing: creates $C_2$ and $C_{2a}$ (**2 children**).
> - Iteration $i=2$: Only $P_0$ is in the loop! Same thing: creates $C_3$ and $C_{3a}$ (**2 children**).
> - Total new child processes $= 2 + 2 + 2 = \mathbf{6}$ (7 total processes including $P_0$).
> *(Distractor trap: Blindly applying $2^n - 1$ gives 7 or 15, ignoring the `break;`!)*

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q24` | CS 2024 | MSQ (1M) | User vs Kernel Threads & Shared Address Space | `D` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q25` | CS 2024 | MSQ (1M) | Process State Transitions | `B;C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q57` | CS 2024 | NAT (2M) | fork() and wait() Process Creation Tree | `14 to 14` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q29` | CS 2025 | NAT (1M) | Process State Transitions & Ready Queue Entries | `21 to 21` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q38` | CS 2025 | MCQ (2M) | Dual-Processor Non-Preemptive Priority Scheduling | `A` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q63` | CS 2026 | NAT (2M) | fork() Loop Process Creation Count | `4 to 4` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q64` | CS 2026 | NAT (2M) | FCFS CPU Scheduling Average Waiting Time | `9.5 to 9.5` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Mode Bit**: `0` = Kernel Mode (all instructions), `1` = User Mode (non-privileged only). System call triggers a hardware trap switching `1 -> 0`.
- **`fork()`**: Returns `0` to child, `child PID` to parent, `-1` on error. $n$ sequential `fork()`s $\implies 2^n$ total processes.
- **Zombie**: Terminated child waiting for parent's `wait()`. **Orphan**: Running child whose parent terminated (adopted by `init`).
- **Threads**: Share Code, Data, Heap, Open Files. Private: PC, Registers, Stack.
- **Scheduling Formulas**:
  - $TAT = CT - AT$
  - $WT = TAT - BT$ (pure CPU-bound)
  - $RT = \text{First CPU time} - AT$
  - Exponential Averaging: $\tau_{n+1} = \alpha t_n + (1 - \alpha)\tau_n$
- **Optimality**: SJF is optimal (min Avg WT) among *non-preemptive* algorithms; SRTF is optimal among *all* algorithms.

### Quick Recall Questions
1. *Does `exec()` change the PID of a process?* **No**, it replaces the memory image while keeping the same PID.
2. *Which scheduler controls the degree of multiprogramming?* **Long-Term Scheduler** (and Medium-Term Scheduler reduces it via swapping).
3. *What happens to Round Robin as $q \to \infty$?* **It reduces to FCFS.**

---

## J. Mastery Test
**Instructions:** 5 questions | **15 minutes** | Total Marks: **8** (1-mark MCQs: $-1/3$ negative; 2-mark MCQs: $-2/3$ negative; NAT/MSQ: $0$ negative). Target: **$\ge 6.5 / 8$ ($\ge 80\%$) without notes**.

1. **(1 Mark — MCQ)** When a process moves from the `Running` state to the `Waiting` state due to an I/O request, which scheduler is invoked next to select another process for the CPU?
   - (A) Long-term scheduler
   - (B) Medium-term scheduler
   - (C) Short-term scheduler
   - (D) Swapper
2. **(1 Mark — MCQ)** Which of the following is NOT stored in a thread's private Thread Control Block (TCB), assuming a standard POSIX thread?
   - (A) Stack pointer
   - (B) Program counter
   - (C) Heap pointer / global variables
   - (D) General-purpose CPU registers
3. **(2 Marks — NAT)** A CPU uses Round Robin scheduling with quantum $q = 4$ and a context switch overhead of $\delta = 1$ unit whenever the CPU switches from one process to a *different* process (no overhead at $t=0$ or at final completion). Processes $P_1(AT=0, BT=6)$ and $P_2(AT=0, BT=5)$ arrive at $t=0$ (order $P_1, P_2$). What is the completion time of $P_2$?
4. **(2 Marks — MSQ)** Which of the following statements are TRUE?
   - (A) The convoy effect is a primary drawback of FCFS scheduling.
   - (B) Aging is a technique used to prevent starvation in priority scheduling.
   - (C) A mode switch always causes a full process context switch.
   - (D) SRTF can never have a higher average waiting time than FCFS on the same workload.
5. **(2 Marks — NAT)** Consider 3 processes: $P_1(AT=0, BT=7)$, $P_2(AT=2, BT=3)$, $P_3(AT=4, BT=2)$. Under **non-preemptive SJF**, what is the Waiting Time of $P_3$?

### Answer Key & Solutions
1. **(C)** Short-term (CPU) scheduler selects from the `Ready` queue whenever the CPU becomes free.
2. **(C)** Heap and global variables are shared across all threads of the process.
3. **14**:
   - $P_1$ runs `0..4` (rem=2). Context switch `4..5`.
   - $P_2$ runs `5..9` (rem=1). Context switch `9..10`.
   - $P_1$ runs `10..12` (finishes at 12). Context switch `12..13`.
   - $P_2$ runs `13..14` (finishes at **14**).
   *(Sanity check: Total CPU burst $= 6 + 5 = 11$, 3 context switches $= 3 \implies 11 + 3 = 14$.)*
4. **(A), (B), (D)**: (C) is false because a mode switch (e.g., system call) can return to the *same* process without a context switch.
5. **3**:
   - $P_1$ runs `0..7`. At $t=7$, $P_2(3)$ and $P_3(2)$ are ready.
   - Non-preemptive SJF picks $P_3(2)$ next $\implies P_3$ runs `7..9`.
   - $WT(P_3) = 7 - 4 = \mathbf{3}$.
