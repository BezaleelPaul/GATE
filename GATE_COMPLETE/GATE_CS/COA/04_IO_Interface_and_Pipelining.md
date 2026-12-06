# I/O Interface, Interrupts, DMA, and Instruction Pipelining

- **Syllabus IDs**: `CS-COA-005`, `CS-COA-006`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-012` (Patterson & Hennessy, *Computer Organization and Design*), `SRC-013` (M. Morris Mano, *Computer System Architecture*), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

### A. Syllabus Mapping

- **Official Syllabus Wording**:
  - `CS-COA-005`: *"I/O interface (interrupt and DMA)."*
  - `CS-COA-006`: *"Instruction pipelining, pipeline hazards."*
- **Unique Syllabus IDs**: `CS-COA-005`, `CS-COA-006`
- **Prerequisites**:
  - `CS-COA-001`: Instruction Set and Addressing Modes (instruction cycle, PC, registers)
  - `CS-COA-003`: Control Unit Design (single-cycle vs. multi-cycle execution, control signals)
  - `CS-COA-004`: Memory Hierarchy and Cache (unified vs. split L1 cache)
- **Related CS Topics**:
  - `CS-OS-001`, `CS-OS-007` (OS Interrupt Handling, Device Drivers, I/O Scheduling)
  - `CS-CD-005` (Instruction Scheduling & Loop Unrolling in Compilers to eliminate pipeline stalls)

---

### B. Fundamentals

#### 1. Why I/O Needs Specialized Interfaces
Peripherals (keyboards, NICs, SSDs, printers) are **orders of magnitude slower** than the CPU, operate asynchronously, and use different voltage/data formats. Connecting them directly to the CPU's internal bus would stall the processor and corrupt bus timing. An **I/O Interface** bridges this gap using data buffers, status/control registers, and address decoding.

#### 2. Why Instruction Pipelining Exists
Suppose washing, drying, and folding 1 load of laundry takes $30 + 40 + 20 = 90$ minutes sequentially. Doing 4 loads sequentially takes $4 \times 90 = 360$ minutes.
If you overlap them—putting Load 2 in the washer while Load 1 is in the dryer—you don't make *one* load faster (latency stays 90 min, or slightly higher due to the slowest stage $40$ min), but you **triple the throughput**!
**Instruction Pipelining** applies this assembly-line principle to the CPU: instead of waiting for Instruction 1 to finish all 5 stages (`IF -> ID -> EX -> MEM -> WB`) before fetching Instruction 2, the CPU overlaps different stages of consecutive instructions every clock cycle, targeting an ideal **CPI = 1** (one instruction *completed* per cycle).

---

### C. Complete Conceptual Coverage

#### Part 1: I/O Interface, Interrupts, and DMA (`CS-COA-005`)

##### 1. I/O Addressing: Memory-Mapped I/O vs. Isolated (Port-Mapped) I/O
- **Memory-Mapped I/O (MMIO)**: I/O device registers share the *same* physical address space as main memory. Standard `LOAD` / `STORE` instructions access I/O; no special I/O instructions are needed, and all addressing modes work. Used by RISC (ARM, RISC-V, MIPS).
- **Isolated (I/O-Mapped) I/O**: Separate address space for I/O ports with dedicated instructions (`IN`, `OUT` in x86) and a separate control line (`M/IO#`). Keeps full memory address space intact, but requires extra instructions.

##### 2. Modes of Data Transfer
1. **Programmed I/O (Polling / Busy-Waiting)**:
   - CPU repeatedly reads the device's `Status` register in a loop (`while (!ready);`) until data is available, then transfers 1 word.
   - **Flaw**: Wastes massive CPU cycles spinning on slow devices.

2. **Interrupt-Driven I/O**:
   - CPU initiates I/O and continues useful work. When the device is ready, it asserts an **Interrupt Request (`INTR`)** line.
   - **Interrupt Handling Sequence** (checked at the end of each instruction's Execute stage):
     1. Finish current instruction; save `PC` and `PSW` (Processor Status Word) onto the stack (or banked registers).
     2. Acknowledge interrupt (`INTA`) and identify the source:
        - **Vectored Interrupt**: Device itself supplies its **Interrupt Vector** (address/index into Interrupt Vector Table) over the data bus. Fast!
        - **Non-Vectored (Polled) Interrupt**: CPU jumps to a fixed common handler and polls devices to find who raised `INTR`.
     3. Execute **Interrupt Service Routine (ISR)** to transfer data.
     4. Restore `PSW` and `PC` (`IRET` / `RETI`) and resume the interrupted program.
   - **Priority & Masking**:
     - **Maskable (`INTR`)** vs. **Non-Maskable (`NMI`)** (for critical hardware faults/power fail).
     - Hardware priority: **Daisy Chaining** (serial `PI/PO` grant line; closest to CPU has highest priority) vs. **Parallel Priority** (Priority Encoder + Interrupt Mask Register).
   - **Flaw for High-Speed Devices**: For a 1 GB/s SSD or NIC, interrupting the CPU for *every byte or word* would overwhelm the CPU with ISR context-switch overhead!

3. **Direct Memory Access (DMA)**:
   - A dedicated **DMA Controller (DMAC)** temporarily becomes the **bus master** and transfers blocks of data *directly* between the I/O device and Main Memory **without CPU intervention** for each word.
   - **CPU Setup**: CPU writes 4 parameters to DMAC registers: (1) Memory Start Address, (2) Word/Byte Count, (3) Direction (`Read`/`Write`), (4) Device ID, then starts DMA and continues other work.
   - **Bus Arbitration Signals**: DMAC asserts **`HOLD` (Bus Request)** $\to$ CPU finishes current bus cycle, tri-states its address/data/control buses, and asserts **`HLDA` (Hold Acknowledge / Bus Grant)**.
   - **DMA Transfer Modes**:
     - **Burst (Block) Mode**: DMAC holds the bus continuously until the *entire* block is transferred. Fastest I/O throughput, but stalls the CPU for the whole block duration.
     - **Cycle Stealing**: DMAC steals **one** memory bus cycle per word (whenever a word is ready, or interleaving with CPU), releasing the bus immediately after. Slightly slower I/O, minimal CPU disruption (CPU can keep executing from **cache**!).
     - **Transparent (Hidden) Mode**: DMAC transfers *only* when the CPU is not using the system bus (e.g., during internal ALU cycles or cache hits). Zero CPU stall, slowest DMA.
   - When `Count == 0`, DMAC sends **one** interrupt to the CPU signaling block completion.

---

#### Part 2: Instruction Pipelining & Hazards (`CS-COA-006`)

##### 1. The Classic 5-Stage RISC Pipeline
1. **IF (Instruction Fetch)**: Read instruction from I-Cache using `PC`; update `PC <- PC + 4`.
2. **ID (Instruction Decode & Register Read)**: Decode opcode; read source registers `Rs1`, `Rs2` from Register File; sign-extend immediate.
3. **EX (Execute / Address Calc)**: ALU computes arithmetic/logic result, or `Base + Offset` effective address, or branch target & condition.
4. **MEM (Memory Access)**: Read/write D-Cache for `LOAD`/`STORE` (no-op for ALU instructions).
5. **WB (Write Back)**: Write ALU result or loaded data back to destination register `Rd`.

Between every pair of adjacent stages sits a **Pipeline Register (Inter-stage Latch)**: `IF/ID`, `ID/EX`, `EX/MEM`, `MEM/WB`. Every clock edge advances each instruction by one stage.

##### 2. Pipeline Hazards (Why Ideal CPI = 1 Breaks)
A **hazard** prevents the next instruction in the stream from executing in its designated clock cycle.

1. **Structural Hazards (Hardware Resource Conflict)**:
   - Two instructions in different stages need the **same hardware unit** in the same cycle.
   - *Example*: A single unified memory (Von Neumann bottleneck) accessed simultaneously by Stage 4 (`MEM` of a `LOAD`) and Stage 1 (`IF` of instruction $i+3$).
   - *Resolution*: **Split L1 Cache** (separate I-Cache and D-Cache), or duplicate/pipeline the functional unit, or insert a **stall (bubble)**.

2. **Data Hazards (Instruction Dependency Conflict)**:
   Let instruction $I_1$ precede $I_2$ in program order:
   - **RAW (Read After Write — True Dependency)**: $I_2$ tries to read a register *before* $I_1$ writes it. *(Only true hazard in an in-order 5-stage pipeline!)*
   - **WAR (Write After Read — Anti-Dependency)**: $I_2$ writes a register before $I_1$ reads it. *(Cannot occur in in-order 5-stage pipeline because reads happen in `ID` and writes in `WB`, but occurs in **out-of-order** execution; solved by **register renaming**.)*
   - **WAW (Write After Write — Output Dependency)**: $I_2$ writes a register before $I_1$ writes it. *(Also occurs in out-of-order/multi-latency pipelines; solved by **register renaming**.)*
   - **Resolutions for RAW**:
     - **Data Forwarding (Bypassing)**: Route the ALU output directly from `EX/MEM` or `MEM/WB` pipeline registers back to the ALU inputs of the next instruction (`EX` stage), avoiding waiting for `WB`!
     - **Load-Use Hazard (Unavoidable 1-Cycle Stall)**: If $I_1$ is `LW R1, 0(R2)` and $I_2$ is `ADD R3, R1, R4`, `R1` is only available at the *end* of $I_1$'s `MEM` stage, which is too late for $I_2$'s `EX` stage even with forwarding! Requires **1 stall cycle** (or compiler **instruction scheduling** to place an independent instruction in between).
     - **Register File Internal Forwarding**: Writing to `Rd` in the *first half* of the clock cycle and reading `Rs` in the *second half* eliminates the 3-cycle-apart WB-to-ID stall.

3. **Control (Branch) Hazards**:
   - The pipeline fetches $PC + 4$ every cycle, but a branch instruction doesn't know whether it is **taken** or what its **target address** is until `ID` or `EX`.
   - If the branch is taken, already-fetched instructions in `IF`/`ID` must be **flushed** (converted to NOPs), costing a **branch penalty** of $b$ cycles.
   - **Resolutions**:
     - **Stall on Branch**: Always freeze `IF` until branch resolves.
     - **Static Branch Prediction**: e.g., **Predict-Not-Taken** (continue fetching $PC+4$; 0 penalty if not taken, $b$ cycles if taken), or **BTFNT** (Backward Taken, Forward Not Taken—great for loops!).
     - **Dynamic Branch Prediction**: 1-bit / 2-bit **Saturating Counter** + **Branch Target Buffer (BTB)** to predict both direction and target in `IF`!
     - **Delayed Branching**: Execute the instruction(s) in the **branch delay slot** unconditionally (compiler fills slot with a useful independent instruction).

---

### D. Mathematical Treatment

#### 1. I/O CPU Overhead Equations
- **Polling**:
  $$\text{CPU Overhead} = \frac{\text{Poll Frequency (polls/s)} \times \text{Cycles per Poll}}{\text{CPU Clock Frequency (Hz)}}$$
- **Interrupt-Driven I/O**:
  $$\text{CPU Overhead} = \frac{\text{Interrupt Rate (interrupts/s)} \times \text{ISR Cycles}}{\text{CPU Clock Frequency (Hz)}}$$
- **DMA Cycle Stealing**:
  $$\text{Bus Bandwidth Stolen} = \text{Word Transfer Rate (words/s)} \times T_{\text{bus\_cycle}}$$
  *(Note: If the CPU operates out of L1/L2 cache during non-memory-access instructions, actual CPU slowdown is even smaller than the bus-cycle fraction.)*

#### 2. Pipeline Clock Cycle & Speedup Derivation
Suppose a non-pipelined datapath has $k$ stages with combinational delays $t_1, t_2, \dots, t_k$, and inter-stage pipeline latch delay is $t_{\text{latch}}$:
- **Non-pipelined execution time per instruction**:
  $$T_{\text{non-pipe}} = \sum_{i=1}^{k} t_i$$
- **Pipelined clock cycle time** (determined by the **slowest** stage + latch overhead):
  $$T_{\text{pipe}} = \max_{1 \le i \le k}(t_i) + t_{\text{latch}}$$
- **Time to execute $n$ instructions (ideal, no stalls)**:
  - Non-pipelined: $T_{\text{seq}}(n) = n \cdot T_{\text{non-pipe}}$
  - Pipelined: First instruction finishes in $k$ cycles; remaining $n - 1$ instructions finish 1 per cycle:
    $$T_{\text{pipe\_total}}(n) = (k + n - 1) \cdot T_{\text{pipe}}$$
- **Speedup for $n$ instructions (ideal)**:
  $$S(n) = \frac{n \cdot T_{\text{non-pipe}}}{(k + n - 1) \cdot T_{\text{pipe}}}$$
- **Ideal Asymptotic Speedup** ($n \to \infty$):
  $$S_{\infty} = \frac{T_{\text{non-pipe}}}{T_{\text{pipe}}}$$
  *(If all stages are perfectly balanced $t_1 = \dots = t_k = T_{\text{non-pipe}}/k$ and $t_{\text{latch}} = 0$, then $S_\infty = k$.)*

#### 3. Effective CPI & Speedup with Pipeline Stalls
When hazards insert stall cycles:
$$\text{CPI}_{\text{pipe}} = \text{CPI}_{\text{ideal}} + \text{Stall Cycles per Instruction} = 1 + \sum_{\text{hazard } h} (\text{Freq}_h \times \text{Penalty}_h)$$
For $n$ instructions with $S_{\text{total}}$ stall cycles:
$$T_{\text{pipe\_total}}(n) = (k + n - 1 + S_{\text{total}}) \cdot T_{\text{pipe}}$$
And for large $n$:
$$S_{\infty} = \frac{T_{\text{non-pipe}}}{\text{CPI}_{\text{pipe}} \cdot T_{\text{pipe}}}$$

---

### E. Worked Examples

#### Example 1 (Beginner): Polling vs. Interrupt Overhead
**Problem**: A $500\text{ MHz}$ CPU interfaces with a device producing $20\text{ KB/s}$ of data in 4-byte words ($5000\text{ words/s}$).
- Under **Polling**, the CPU polls $100{,}000$ times/sec, taking $400$ cycles per poll.
- Under **Interrupts**, each word triggers an interrupt whose ISR takes $500$ cycles.
Compare the percentage of CPU time spent on I/O in both cases.

**Solution**:
1. **Polling**:
   $$\text{Fraction} = \frac{100{,}000 \times 400}{500 \times 10^6} = \frac{4 \times 10^7}{5 \times 10^8} = 0.08 = \mathbf{8.00\%}$$
2. **Interrupts**:
   $$\text{Fraction} = \frac{5{,}000 \times 500}{500 \times 10^6} = \frac{2.5 \times 10^6}{5 \times 10^8} = 0.005 = \mathbf{0.50\%}$$

---

#### Example 2 (Intermediate): DMA Cycle Stealing vs. Burst Mode
**Problem**: A disk transfers data at $20\text{ MB/s}$ in 4-byte words via DMA to main memory. The main memory bus cycle is $40\text{ ns}$.
(a) In **Cycle Stealing** mode, what percentage of memory bus cycles are stolen by the DMA?
(b) In **Burst** mode transferring an $8\text{ KB}$ ($8192$-byte) block, for how long is the CPU blocked from the memory bus?

**Solution**:
- **(a)** Word rate $= \frac{20 \times 10^6\text{ B/s}}{4\text{ B/word}} = 5 \times 10^6\text{ words/s}$.
  Total bus time used per second $= 5 \times 10^6 \times 40 \times 10^{-9}\text{ s} = 0.20\text{ s} \implies \mathbf{20\%}$ of memory bus cycles.
- **(b)** Number of 4-byte words in $8192$ bytes $= \frac{8192}{4} = 2048$ words.
  Burst duration $= 2048 \times 40\text{ ns} = 81{,}920\text{ ns} = \mathbf{81.92\ \mu\text{s}}$.

---

#### Example 3 (GATE-Level): Non-Uniform Pipeline Speedup
**Problem**: A non-pipelined processor takes $27\text{ ns}$ across 5 stages with individual delays `4 ns, 5 ns, 6 ns, 8 ns, 4 ns`. When pipelined, each inter-stage latch adds $1\text{ ns}$ delay. Calculate:
(a) The ideal asymptotic speedup ($n \to \infty$).
(b) The speedup for executing $n = 100$ independent instructions (no hazards).

**Solution**:
- $T_{\text{non-pipe}} = 4 + 5 + 6 + 8 + 4 = 27\text{ ns}$.
- $T_{\text{pipe}} = \max(4, 5, 6, 8, 4) + 1 = 8 + 1 = 9\text{ ns}$.
- **(a)** $S_\infty = \frac{27}{9} = \mathbf{3.00\times}$.
- **(b)** $T_{\text{pipe\_total}}(100) = (5 + 100 - 1) \times 9 = 104 \times 9 = 936\text{ ns}$.
  $T_{\text{seq}}(100) = 100 \times 27 = 2700\text{ ns}$.
  $S(100) = \frac{2700}{936} \approx \mathbf{2.885\times}$.

---

#### Example 4 (Tricky): Pipeline Hazard Trace (With & Without Forwarding)
**Problem**: Trace the following code on a 5-stage RISC pipeline (`IF, ID, EX, MEM, WB`), assuming the register file writes in the first half of the cycle and reads in the second half:
```
I1: LW  R1, 0(R2)
I2: ADD R3, R1, R4
I3: SUB R5, R3, R6
```
How many total clock cycles does it take to complete all 3 instructions:
(a) **With** full data forwarding?
(b) **Without** data forwarding?

**Solution**:
- **(a) With Forwarding**:
  - `I1 (LW)` produces `R1` at the end of `MEM` (Cycle 4).
  - `I2 (ADD)` needs `R1` at the start of `EX` $\implies$ **1 stall cycle** (load-use hazard!). So `I2` enters `EX` in Cycle 5 (using forwarded `R1` from `MEM/WB`), and produces `R3` at the end of `EX` (Cycle 5).
  - `I3 (SUB)` enters `EX` in Cycle 6, using forwarded `R3` from `EX/MEM` (**0 extra stalls**!).
  - Timeline:
    - `I1`: `IF(1) ID(2) EX(3) MEM(4) WB(5)`
    - `I2`: `       IF(2) ID(3) ---   EX(5) MEM(6) WB(7)`
    - `I3`: `             IF(3) ---   ID(5) EX(6) MEM(7) WB(8)`
  - Total $= \mathbf{8\text{ cycles}}$.

- **(b) Without Forwarding** (relying on WB in first half, ID read in second half):
  - `I1` writes `R1` in Cycle 5 (`WB`), so `I2` can read `R1` in `ID` in Cycle 5 (**2 stalls** after `I2`'s `ID` in Cycle 3? Wait: if `I2` is in `ID` in Cycle 3, it stalls in `ID` at Cycles 3 and 4, and successfully reads `R1` in `ID` at Cycle 5!).
  - Then `I2` does `EX(6), MEM(7), WB(8)`.
  - `I3` waits in `ID` until `I2`'s `WB` in Cycle 8 $\implies$ `I3` reads `R3` in `ID` at Cycle 8, `EX(9), MEM(10), WB(11)`.
  - Total $= \mathbf{11\text{ cycles}}$.

---

### F. GATE Problem-Solving Strategies

1. **Speedup Formula Trap**:
   - **Never** blindly assume Speedup $= k$ (number of stages)! Always compute $T_{\text{pipe}} = \max(t_i) + t_{\text{latch}}$ and $S_\infty = \frac{T_{\text{non-pipe}}}{\text{CPI}_{\text{pipe}} \cdot T_{\text{pipe}}}$.
2. **Stall-in-ID vs. WB-to-ID Rule**:
   - Check whether the problem states *"register file writes in first half and reads in second half"* (same-cycle WB$\to$ID allowed $\implies$ 2 stalls without forwarding) or *"no internal forwarding"* (WB$\to$ID takes an extra cycle $\implies$ 3 stalls without forwarding).
3. **DMA Mode Selection**:
   - Need maximum I/O throughput, CPU can wait $\implies$ **Burst**.
   - Need CPU and I/O to share bus smoothly $\implies$ **Cycle Stealing**.
   - Need zero CPU bus stall $\implies$ **Transparent**.

---

### G. Practice (ORIGINAL PRACTICE)

#### Q1 (ORIGINAL PRACTICE — MCQ, 1 Mark)
Which of the following data hazards can occur in an **in-order** 5-stage RISC pipeline (`IF, ID, EX, MEM, WB`) where all writes happen in `WB` and all reads happen in `ID`?
(A) RAW (Read After Write) only
(B) WAR (Write After Read) only
(C) WAW (Write After Write) only
(D) RAW, WAR, and WAW

#### Q2 (ORIGINAL PRACTICE — NAT, 2 Marks)
A 5-stage pipelined CPU executes a program where $20\%$ of instructions are conditional branches ($60\%$ of which are **taken**, incurring a 2-cycle branch penalty under Predict-Not-Taken) and $15\%$ of instructions are `LOAD`s ($40\%$ of which are immediately followed by a dependent ALU instruction, incurring a 1-cycle load-use stall despite forwarding). Assuming no other hazards and $\text{CPI}_{\text{ideal}} = 1$, what is the **effective CPI**?

#### Q3 (ORIGINAL PRACTICE — MSQ, 2 Marks)
Which of the following statements regarding I/O interfaces and DMA is/are **TRUE**?
(A) In Memory-Mapped I/O, standard `LOAD` and `STORE` instructions are used to communicate with device registers.
(B) During a DMA Burst transfer, the CPU acts as the bus master and copies every word from the device controller to memory.
(C) A Vectored Interrupt is faster to dispatch than a Non-Vectored (Polled) Interrupt because the device supplies its own ISR vector.
(D) Cycle-stealing DMA steals one memory bus cycle at a time, allowing the CPU to continue executing instructions that hit in cache.

#### Q4 (ORIGINAL PRACTICE — MCQ, 2 Marks)
A non-pipelined processor has a clock period of $50\text{ ns}$ (sum of 5 balanced stages of $10\text{ ns}$ each). It is converted into a 5-stage pipeline with an inter-stage latch delay of $2\text{ ns}$. What is the **maximum (asymptotic) speedup** achievable?
(A) $4.17\times$
(B) $5.00\times$
(C) $4.50\times$
(D) $3.85\times$

#### Q5 (ORIGINAL PRACTICE — NAT, 2 Marks)
A DMA controller transfers a $16\text{ KB}$ ($16{,}384$-byte) block from a peripheral to main memory in **Burst Mode** over a 32-bit (4-byte) data bus. Each memory bus cycle takes $25\text{ ns}$. For how many **microseconds** ($\mu\text{s}$) is the memory bus held by the DMA controller?

#### Q6 (ORIGINAL PRACTICE — MCQ, 2 Marks)
In a 5-stage RISC pipeline (`IF, ID, EX, MEM, WB`) with **full data forwarding**, a conditional branch `BEQ` is resolved at the end of the `MEM` stage (Cycle 4). If the CPU uses **Predict-Not-Taken** and the branch is actually **taken**, how many instructions in the pipeline must be flushed (converted to NOPs)?
(A) 1
(B) 2
(C) 3
(D) 4

---

#### Solutions & Distractor Analysis (Section G)

1. **Answer: (A) RAW only**
   - **Explanation**: Because instructions issue in-order, read in `ID`, and write in `WB`, an earlier instruction always reads before a later instruction writes (no WAR) and writes before a later instruction writes (no WAW). Only RAW can occur.

2. **Answer: `1.30`**
   - **Derivation**:
     - Branch stalls per instruction $= 0.20 \times 0.60 \times 2 = 0.24$.
     - Load-use stalls per instruction $= 0.15 \times 0.40 \times 1 = 0.06$.
     - $\text{CPI}_{\text{eff}} = 1 + 0.24 + 0.06 = \mathbf{1.30}$.

3. **Answer: (A), (C), (D)**
   - **(B) FALSE**: In DMA, the **DMA Controller** (not the CPU) acts as the bus master and transfers words directly.

4. **Answer: (A) 4.17x**
   - **Derivation**:
     - $T_{\text{pipe}} = 10 + 2 = 12\text{ ns}$.
     - $S_\infty = \frac{50}{12} \approx \mathbf{4.17\times}$.
   - **Distractors**: (B) `5.00x` forgets the $2\text{ ns}$ latch delay.

5. **Answer: `102.4`**
   - **Derivation**:
     - Words $= 16384 / 4 = 4096$ words.
     - Time $= 4096 \times 25\text{ ns} = 102{,}400\text{ ns} = \mathbf{102.4\ \mu\text{s}}$.

6. **Answer: (C) 3**
   - **Explanation**: When `BEQ` finishes `MEM` at the end of Cycle 4, the 3 sequential instructions behind it are in `EX` (Cycle 4), `ID` (Cycle 4), and `IF` (Cycle 4). All **3** must be flushed!

---

### H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q15` | CS 2024 | MCQ (1M) | DMA vs Programmed I/O vs Interrupts | `C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q30` | CS 2024 | MSQ (1M) | 5-Stage Pipeline Data Forwarding | `A;B;C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q55` | CS 2024 | NAT (2M) | Amdahl's Law with Parallelization Overhead | `3 to 3` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q11` | CS 2025 | MCQ (1M) | Interrupt Handling Sequence in Non-Pipelined CPU | `A` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q16` | CS 2026 | MCQ (1M) | Pipeline Data Hazards (RAW Dependency) | `B` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q60` | CS 2026 | NAT (2M) | Pipeline Structural Hazard Stall Cycles in EX Stage | `95 to 95` | `PYQ_DATABASE/CS/CS_2026.md` |

### I. Final Revision

#### One-Page Summary
- **I/O Modes**: Programmed I/O (polling, wastes CPU), Interrupt I/O (ISR on ready; vectored vs. polled), DMA (DMAC becomes bus master via `HOLD`/`HLDA`; Burst, Cycle Stealing, Transparent).
- **5-Stage Pipeline**: `IF -> ID -> EX -> MEM -> WB`. Clock period $T_{\text{pipe}} = \max(t_i) + t_{\text{latch}}$.
- **Hazards**:
  - **Structural**: Resource conflict (fix: split I/D cache).
  - **Data**: RAW (fix: forwarding; load-use still needs 1 stall); WAR/WAW (occur in OOO; fix: register renaming).
  - **Control**: Branch penalty (fix: early resolution, branch prediction, BTB, delay slots).
- **Speedup**: $S(n) = \frac{n \cdot T_{\text{non-pipe}}}{(k + n - 1 + \text{Stalls}) \cdot T_{\text{pipe}}}$.

#### Quick Recall Questions
1. *Which signal does the CPU assert to grant bus mastership to the DMAC?* $\to$ `HLDA` (Hold Acknowledge).
2. *Why does a Load-Use hazard still stall for 1 cycle even with forwarding?* $\to$ Data from `MEM` arrives too late for the next instruction's `EX` stage.
3. *What eliminates WAR and WAW hazards in out-of-order processors?* $\to$ Register renaming.
4. *In a 5-stage pipeline with `IF, ID, EX, MEM, WB`, what fixes the structural hazard between `IF` and `MEM`?* $\to$ Separate Instruction Cache and Data Cache (Harvard L1).

---

### J. Mastery Test

- **Time Limit**: 15 Minutes | **Total Marks**: 10 Marks
- **Marking Scheme**: Q1–Q2 (1 mark, `-1/3` wrong MCQ); Q3–Q6 (2 marks, `-2/3` wrong MCQ, `0` MSQ/NAT).
- **Mastery Criteria**: Score **$\ge 8 / 10$ (80%)** without notes.

#### Questions
1. **[1 Mark, MCQ]** Which DMA mode causes **zero** memory-bus contention with the CPU?
   (A) Burst Mode
   (B) Cycle Stealing Mode
   (C) Transparent Mode
   (D) Daisy-Chained Mode

2. **[1 Mark, MCQ]** Which of the following is a **true** data dependency that cannot be eliminated by register renaming?
   (A) RAW
   (B) WAR
   (C) WAW
   (D) Structural Hazard

3. **[2 Marks, NAT]** A $1\text{ GHz}$ CPU handles a device that generates $20{,}000$ interrupts per second. Each ISR takes $1000$ clock cycles (including context save/restore). What percentage (`%`) of CPU time is spent servicing these interrupts?

4. **[2 Marks, NAT]** Consider two instructions `I1: ADD R1, R2, R3` followed immediately by `I2: SUB R4, R1, R5` on a 5-stage pipeline (`IF, ID, EX, MEM, WB`) **with full forwarding**. How many stall cycles are inserted between `I1` and `I2`?

5. **[2 Marks, MSQ]** Which of the following statements about instruction pipelining is/are **TRUE**?
   (A) Pipelining decreases the execution latency of a single isolated instruction.
   (B) Pipelining increases instruction throughput (instructions completed per unit time).
   (C) A balanced $k$-stage pipeline with zero latch overhead and zero hazards achieves an asymptotic speedup of $k$.
   (D) Structural hazards can be caused by a single unified L1 cache serving both `IF` and `MEM`.

6. **[2 Marks, NAT]** A non-pipelined processor has 5 stages with delays `10 ns, 12 ns, 15 ns, 11 ns, 12 ns` (total `60 ns`). It is pipelined with a `1 ns` inter-stage latch delay. What is the **speedup** (rounded to 2 decimal places) when executing **200 instructions**, given that $10\%$ of instructions incur a 1-cycle load-use stall (and no other stalls occur)?

---

#### Mastery Test Answer Key & Solutions
1. **Answer: (C)** — Transparent DMA transfers only when the CPU is not using the system bus.
2. **Answer: (A)** — RAW is a true data dependency; WAR and WAW are false (name) dependencies solved by register renaming.
3. **Answer: `2`** — $\frac{20{,}000 \times 1000}{10^9} = \frac{2 \times 10^7}{10^9} = 0.02 = \mathbf{2\%}$.
4. **Answer: `0`** — `ADD` produces `R1` at the end of `EX`, which is forwarded directly to the start of `I2`'s `EX` stage with **0** stalls.
5. **Answer: (B), (C), (D)** — (A) is false because pipelining actually slightly *increases* single-instruction latency (due to slowest-stage balancing + latch overhead).
6. **Answer: `3.35`** —
   - $T_{\text{non-pipe}} = 60\text{ ns} \implies T_{\text{seq}}(200) = 200 \times 60 = 12{,}000\text{ ns}$.
   - $T_{\text{pipe}} = \max(10,12,15,11,12) + 1 = 16\text{ ns}$.
   - Stalls $= 200 \times 0.10 \times 1 = 20$ cycles.
   - Total pipeline cycles $= 5 + (200 - 1) + 20 = 224$ cycles.
   - $T_{\text{pipe\_total}} = 224 \times 16 = 3584\text{ ns}$.
   - Speedup $= \frac{12000}{3584} = 3.3482 \approx \mathbf{3.35}$.
