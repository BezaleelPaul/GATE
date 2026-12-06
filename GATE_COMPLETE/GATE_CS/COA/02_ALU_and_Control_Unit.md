# ALU Design and Control Unit

- **Syllabus IDs**: `CS-COA-002`, `CS-COA-003`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-012` (Patterson & Hennessy, *Computer Organization and Design*), `SRC-013` (M. Morris Mano, *Computer System Architecture*), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

### A. Syllabus Mapping

- **Official Syllabus Wording**:
  - `CS-COA-002`: *"Design of arithmetic and logic unit (ALU)."*
  - `CS-COA-003`: *"Design of control unit – hardwired and microprogrammed."*
- **Unique Syllabus IDs**: `CS-COA-002`, `CS-COA-003`
- **Prerequisites**:
  - `CS-DL-003`: Combinational Circuits (Half Adder, Full Adder, Multiplexers, Decoders)
  - `CS-DL-005`: Number Representations and Computer Arithmetic (2's complement, overflow detection, IEEE 754)
  - `CS-COA-001`: Instruction Set and Addressing Modes (opcodes, instruction cycle, RTN)
- **Related CS Topics**:
  - `CS-COA-006` (Instruction Pipelining — single-cycle vs. multi-cycle datapaths, why hardwired control pairs naturally with RISC pipelines)
  - `CS-DL-004` (Sequential Circuits — registers, counters, finite state machines)

---

### B. Fundamentals

#### 1. The Datapath vs. Control Unit Split
A processor is cleanly divided into two cooperating halves:
1. **The Datapath** (registers, multiplexers, buses, and the **ALU**): stores and transforms data. It is *passive*—on its own, it does not know *when* to add, *which* register to read, or *where* to write.
2. **The Control Unit (CU)**: the "conductor" of the CPU. Given the opcode in the **Instruction Register (IR)**, the current **timing step**, and **ALU status flags** ($Z, N, C, V$), it generates the binary **control signals** (`RegWrite`, `MemRead`, `ALUSrc`, `ALUOp`, `PCWrite`, etc.) that orchestrate every register transfer in the datapath.

```
         +-------------------+       Control Signals        +-------------------+
         |   Control Unit    | ===========================> |     Datapath      |
         | (FSM / Microprog) |                              | (Regs, Mux, ALU)  |
         +-------------------+ <=========================== +-------------------+
                                 IR[opcode], Status Flags
```

#### 2. Why ALU Speed Dominates the Clock Cycle
In a single-cycle or pipelined processor, the **Execute** stage must complete an arithmetic/logic operation within one clock period $T_{\text{clk}}$. Bitwise logic (`AND`, `OR`, `XOR`, `NOT`) takes $O(1)$ gate delay because bit $i$ does not depend on bit $i-1$. **Addition**, however, has a fundamental dependency: the carry-out $C_{i+1}$ from bit $i$ feeds into bit $i+1$. Without clever hardware (like Carry-Lookahead), a 64-bit adder would ripple through 64 stages, throttling the entire CPU clock!

#### 3. Why Signed Multiplication Needs Special Hardware (Booth's Insight)
Unsigned multiplication simply shifts and adds the multiplicand $M$ whenever the multiplier bit $q_i = 1$. In **2's complement**, the MSB has weight $-2^{n-1}$ (negative!), so naive shift-and-add fails for negative numbers. **Booth's Algorithm** handles both positive and negative 2's complement numbers *uniformly* by looking at **transitions** $(q_i, q_{i-1})$ rather than individual bits—replacing a long run of `1`s (`0111110` $= 2^6 - 2^1$) with just **one addition and one subtraction**!

---

### C. Complete Conceptual Coverage

#### Part 1: ALU Design (`CS-COA-002`)

##### 1. Combinational ALU Architecture (1-Bit Slice & $n$-Bit ALU)
An $n$-bit ALU is built from $n$ 1-bit ALU slices plus flag logic:
- **Logic Unit**: Computes `A AND B`, `A OR B`, `A XOR B`, `NOT A` in parallel, selected by a multiplexer.
- **Arithmetic Unit (Adder/Subtractor)**: Uses a single $n$-bit adder for both $A + B$ and $A - B$:
  - Subtraction uses 2's complement identity: $A - B = A + \overline{B} + 1$.
  - Controlled by a single bit `Binvert` (also fed as $C_{\text{in}} = 1$ for subtraction, $0$ for addition).
- **Status Flags**:
  - **Zero ($Z$)**: $Z = 1$ iff all result bits are $0$ ($\overline{R_{n-1} + R_{n-2} + \dots + R_0}$).
  - **Sign / Negative ($N$ or $S$)**: $N = R_{n-1}$ (MSB of result).
  - **Carry ($C$)**: $C = C_n$ (carry-out of MSB; indicates unsigned overflow for addition, or borrow-complement for subtraction).
  - **Overflow ($V$)**: Signed 2's complement overflow! $V = C_{n} \oplus C_{n-1}$ (equivalently, adding two positives gives negative, or two negatives gives positive).

##### 2. Ripple-Carry Adder (RCA) vs. Carry-Lookahead Adder (CLA)
- **Ripple-Carry Adder (RCA)**: Chains $n$ Full Adders (FAs). Each FA takes $2$ gate delays for carry ($C_{i+1} = A_i B_i + (A_i \oplus B_i) C_i$), so total delay is $\Theta(n)$ gate delays ($2n$ for carry + 1–2 for final sum).
- **Carry-Lookahead Adder (CLA)**: Eliminates sequential carry waiting by defining at each bit $i$:
  - **Carry Generate**: $G_i = A_i \cdot B_i$ (creates a carry regardless of $C_i$)
  - **Carry Propagate**: $P_i = A_i \oplus B_i$ (or $A_i + B_i$; passes $C_i$ through to $C_{i+1}$)
  - Then $C_{i+1} = G_i + P_i C_i$. Unrolling recursively expresses *every* carry $C_1, C_2, \dots, C_n$ purely in terms of $G_0 \dots G_{n-1}$, $P_0 \dots P_{n-1}$, and $C_0$ in **constant $O(1)$ gate levels** (typically 2-level SOP: AND-OR).
  - **Hardware Limitation**: Fan-in grows as $O(n)$ (a 64-bit flat CLA needs a 65-input OR gate and 65-input AND gates, which is physically impractical).
  - **Hierarchical (Multi-Level) CLA**: Group bits into 4-bit CLA blocks. Each 4-bit block outputs **Group Generate** ($G^*$) and **Group Propagate** ($P^*$) to a second-level CLA, achieving $O(\log_4 n)$ delay with bounded fan-in $\le 5$.

##### 3. Booth's Multiplication Algorithm (2's Complement)
Let $M$ be the $n$-bit multiplicand and $Q$ be the $n$-bit multiplier (both in 2's complement).
- **Registers**:
  - $A$ ($n$-bit accumulator, initialized to `0`)
  - $Q$ ($n$-bit multiplier)
  - $Q_{-1}$ (1-bit register to the right of $Q_0$, initialized to `0`)
  - $M$ ($n$-bit multiplicand), and $-M$ (2's complement of $M$)
  - `Count` $= n$
- **Algorithm (Repeat $n$ times)**:
  1. Inspect the 2-bit pair $(Q_0, Q_{-1})$:
     - `00` or `11`: Do nothing (middle of a run of 0s or 1s).
     - `10`: Start of a run of 1s $\implies A \leftarrow A - M$.
     - `01`: End of a run of 1s $\implies A \leftarrow A + M$.
  2. Perform **Arithmetic Right Shift (ARS)** on the $(2n+1)$-bit combined register $[A \;|\; Q \;|\; Q_{-1}]$ by 1 bit:
     - $Q_{-1} \leftarrow Q_0$
     - $Q_{n-1} \leftarrow A_0$, and $Q$ shifts right
     - $A_{n-1}$ stays unchanged (sign bit preserved!), and $A$ shifts right.
  3. Decrement `Count`. When `Count == 0`, the $2n$-bit signed product is $[A \;|\; Q]$.

- **Edge Case**: If $M = -2^{n-1}$ (the most negative $n$-bit number, e.g., `-8 = 1000` in 4-bit), $-M$ cannot be represented in $n$ bits (`+8` overflows 4-bit signed)! Hardware avoids this by either using an $(n+1)$-bit $A$ and $M$, or sign-extending $M$ by 1 bit.
- **Worst Case vs. Best Case**:
  - **Best Case**: All `0`s (`00000000`, 0 ops) or all `1`s (`11111111 = -1`, only 1 subtraction).
  - **Worst Case**: Alternating bits (`01010101` or `10101010`), requiring $n$ additions/subtractions!
  - **Modified Booth (Radix-4 / Bit-Pair Recoding)**: Inspects 3 bits $(Q_{i+1}, Q_i, Q_{i-1})$ at a time and shifts by **2 bits** per step, reducing the number of cycles and worst-case add/sub operations from $n$ to $\lceil n/2 \rceil$ using recoded digits $\{-2, -1, 0, +1, +2\}$.

##### 4. Division Basics (Restoring vs. Non-Restoring)
For unsigned $n$-bit division ($Q / M$):
- **Restoring Division**: Shift $[A \;|\; Q]$ left by 1 bit; compute $A \leftarrow A - M$. If $A < 0$, set $Q_0 \leftarrow 0$ and **restore** $A \leftarrow A + M$; else set $Q_0 \leftarrow 1$. Requires up to 2 ALU ops per cycle when $A < 0$.
- **Non-Restoring Division**: Avoids the extra restore step! If $A < 0$ in step $k$, set $Q_0 \leftarrow 0$, shift left in step $k+1$, and **add** $M$ ($A \leftarrow A + M$) instead of subtracting (since $2(A+M) - M = 2A + M$). Only a final correction $A \leftarrow A + M$ is needed at the very end if $A < 0$.

---

#### Part 2: Control Unit Design (`CS-COA-003`)

##### 1. Hardwired Control Unit
- **Principle**: Control signals are generated directly by **combinational logic gates** (decoders, encoders, AND/OR arrays, PLAs) driven by:
  1. Decoded opcode from `IR`
  2. Current timing state from a **Sequence Counter / Ring Counter** (which tracks $T_0, T_1, T_2, \dots$)
  3. Status flags ($Z, N, C, V$) and external signals (e.g., `Interrupt`).
- **Boolean Equation Example**: Suppose signal `PC_out` is needed in $T_0$ (for all instructions) and in $T_3$ only for `CALL`:
  $$\text{PC\_out} = T_0 + T_3 \cdot \text{CALL}$$
- **Pros**: Very fast (pure gate propagation delay, single-cycle or low-CPI), compact for small/regular ISAs (ideal for **RISC**).
- **Cons**: Complex to design and debug for large ISAs; **inflexible**—changing or fixing an instruction bug after fabrication requires redesigning the silicon logic!

##### 2. Microprogrammed Control Unit
- **Principle**: Instead of hardwired gates, each control step is stored as a binary word (**microinstruction**) inside a fast internal ROM/RAM called the **Control Memory (CM)** (or Control Store).
- A sequence of microinstructions implementing one machine instruction is a **microroutine** (stored in **microcode**).
- **Key Hardware Components**:
  - **Control Address Register (CAR / $\mu\text{PC}$)**: Holds the address of the current microinstruction in Control Memory.
  - **Control Data Register (CDR / MIR)**: Holds the fetched microinstruction (its control bits drive the datapath).
  - **Next-Address Generator (Microprogram Sequencer)**: Determines the next CAR value: $\text{CAR} + 1$, branch address from MIR, mapped opcode address (via a mapping table from `IR`), or subroutine return (`SBR`).

##### 3. Horizontal vs. Vertical Microprogramming

| Feature | Horizontal Microprogramming | Vertical Microprogramming |
| :--- | :--- | :--- |
| **Control Word Encoding** | **Unencoded**: 1 bit per control signal | **Encoded**: $k$-bit fields decoded by $k$-to-$2^k$ decoders |
| **Microinstruction Width** | Very **wide** (e.g., 64–200+ bits) | **Narrow** (e.g., 16–40 bits) |
| **Parallelism** | **High** (multiple independent signals active in same cycle) | **Low** (mutually exclusive signals share an encoded field) |
| **Hardware Overhead** | **No decoders** needed between MIR and datapath | Requires **external decoders** (adds gate delay) |
| **Execution Speed** | **Faster** (no decode delay) | **Slower** (decoder delay + less parallelism $\implies$ more microinstructions) |
| **Control Memory Size** | Large | Small |

> [!TIP]
> **Hybrid (Field-Encoded) Microprogramming** sits in between: mutually exclusive signals (like `ALU_Add`, `ALU_Sub`, `ALU_And`, `ALU_Or`) are grouped into small encoded fields, while independent signals keep dedicated bits.

---

### D. Mathematical Treatment

#### 1. Carry-Lookahead Adder (CLA) Equations & Delay Derivation
At bit position $i$:
$$G_i = A_i B_i, \qquad P_i = A_i \oplus B_i, \qquad S_i = P_i \oplus C_i$$
For a 4-bit CLA block (bits $0, 1, 2, 3$):
$$C_1 = G_0 + P_0 C_0$$
$$C_2 = G_1 + P_1 C_1 = G_1 + P_1 G_0 + P_1 P_0 C_0$$
$$C_3 = G_2 + P_2 G_1 + P_2 P_1 G_0 + P_2 P_1 P_0 C_0$$
$$C_4 = G_3 + P_3 G_2 + P_3 P_2 G_1 + P_3 P_2 P_1 G_0 + P_3 P_2 P_1 P_0 C_0$$
- **Gate Delay of 4-bit CLA** (assuming 1 gate delay per level, XOR = 1 or 2 levels depending on convention—always check problem statement! Standard 2-level SOP convention):
  1. Compute all $P_i, G_i$ in parallel: **1 gate delay** (if XOR = 1) or **2 gate delays** (if XOR = 2).
  2. Compute all $C_1 \dots C_4$ via 2-level AND-OR: **+2 gate delays**.
  3. Compute $S_i = P_i \oplus C_i$: **+1 (or +2) gate delays**.
  - Notice that $C_4$ is ready in just $1 + 2 = 3$ (or $2 + 2 = 4$) gate delays regardless of bit position!
- **Group Generate & Group Propagate** for a 4-bit block:
  $$P^* = P_3 P_2 P_1 P_0, \qquad G^* = G_3 + P_3 G_2 + P_3 P_2 G_1 + P_3 P_2 P_1 G_0$$
  Then $C_4 = G^* + P^* C_0$, allowing a 2nd-level CLA to compute carries for a 16-bit adder in $O(1)$ extra levels!

#### 2. Booth's Recoding Formula
Given an $n$-bit 2's complement multiplier $Q = -q_{n-1} 2^{n-1} + \sum_{i=0}^{n-2} q_i 2^i$:
Notice that with $q_{-1} = 0$:
$$Q = \sum_{i=0}^{n-1} (q_{i-1} - q_i) 2^i$$
where each recoded signed digit $d_i = q_{i-1} - q_i \in \{-1, 0, +1\}$:
- $(q_i, q_{i-1}) = (0, 0) \implies d_i = 0$
- $(q_i, q_{i-1}) = (1, 1) \implies d_i = 0$
- $(q_i, q_{i-1}) = (1, 0) \implies d_i = -1$ (subtract $M$)
- $(q_i, q_{i-1}) = (0, 1) \implies d_i = +1$ (add $M$)

This identity proves mathematically why Booth's algorithm works for **both positive and negative** 2's complement numbers without any sign-correction step!

#### 3. Control Memory Sizing (Horizontal vs. Vertical)
Suppose a microprogrammed control unit has:
- $N_w$ words in Control Memory $\implies$ Address field width $b_{\text{addr}} = \lceil \log_2 N_w \rceil$ bits.
- $N_c$ status/branch conditions $\implies$ Condition select field $b_{\text{cond}} = \lceil \log_2 N_c \rceil$ bits.
- $S$ total control signals:
  - **Pure Horizontal**: Control field width $= S$ bits.
    $$\text{Word Width} = S + b_{\text{cond}} + b_{\text{addr}}$$
  - **Vertical / Field-Encoded**: If $S$ signals are partitioned into $G$ mutually exclusive groups of $k_1, k_2, \dots, k_G$ signals (plus a "no-op / none active" state if needed in each group):
    $$\text{Control Field Width} = \sum_{j=1}^{G} \lceil \log_2(k_j + 1) \rceil \quad (\text{or } \lceil \log_2 k_j \rceil \text{ if one signal is always active})$$
    $$\text{Control Memory Size (bits)} = N_w \times \text{Word Width}$$

---

### E. Worked Examples

#### Example 1 (Beginner): 2's Complement Overflow in an ALU
**Problem**: An 8-bit ALU adds $A = \text{0x7A}$ ($+122$) and $B = \text{0x12}$ ($+18$). Determine the 8-bit sum and the values of flags $C$ (Carry), $V$ (Overflow), $N$ (Negative), and $Z$ (Zero).

**Solution**:
1. Binary addition:
   - $A = 0111\;1010$ ($+122$)
   - $B = 0001\;0010$ ($+18$)
   - Sum $= 1000\;1100$ ($\text{0x8C}$, which in signed 8-bit is $-116$).
2. Carry into MSB ($C_7$): adding bit 6 ($1 + 0 + 1_{\text{carry from bit 5}} = 10_2$) gives $C_7 = 1$.
3. Carry out of MSB ($C_8$): adding bit 7 ($0 + 0 + C_7 = 1$) gives $C_8 = 0$.
4. Flags:
   - $C = C_8 = \mathbf{0}$ (no unsigned overflow: $122 + 18 = 140 < 256$).
   - $V = C_8 \oplus C_7 = 0 \oplus 1 = \mathbf{1}$ (signed overflow! Two positives gave a negative).
   - $N = \text{MSB of sum} = \mathbf{1}$.
   - $Z = \mathbf{0}$ (sum is non-zero).

---

#### Example 2 (Intermediate): Booth's Algorithm Trace
**Problem**: Multiply $M = -6$ and $Q = +5$ using 4-bit 2's complement Booth's algorithm.

**Solution**:
- $M = -6 = 1010_2$, so $-M = +6 = 0110_2$.
- $Q = +5 = 0101_2$.
- Initialize $A = 0000$, $Q = 0101$, $Q_{-1} = 0$, $\text{Count} = 4$.

| Step | $(Q_0, Q_{-1})$ | Operation | $A$ (before ARS) | $A$ (after ARS) | $Q$ (after ARS) | $Q_{-1}$ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Init | — | — | `0000` | `0000` | `0101` | `0` |
| 1 | `(1, 0)` | $A \leftarrow A - M = 0000 + 0110$ | `0110` | `0011` | `0010` | `1` |
| 2 | `(0, 1)` | $A \leftarrow A + M = 0011 + 1010$ | `1101` | `1110` | `1001` | `0` |
| 3 | `(1, 0)` | $A \leftarrow A - M = 1110 + 0110$ | `0100` | `0010` | `0100` | `1` |
| 4 | `(0, 1)` | $A \leftarrow A + M = 0010 + 1010$ | `1100` | `1110` | `0010` | `0` |

Final 8-bit result $[A \;|\; Q] = 1110\;0010_2$.
Check: $1110\;0010_2 = -128 + 64 + 32 + 2 = \mathbf{-30} = (-6) \times 5$.

---

#### Example 3 (GATE-Level): Horizontal vs. Vertical Control Memory Size
**Problem**: A microprogrammed control unit has **512** words of control memory, **8** status condition inputs (including an unconditional branch), and **56** distinct control signals.
- In a **horizontal** design, each control signal gets 1 bit.
- In a **vertical (field-encoded)** design, the 56 signals are partitioned into **8** mutually exclusive groups of **7** signals each, where each group also requires a "no-signal (NOP)" encoding.
Calculate the Control Memory size (in **bytes**) for both designs.

**Solution**:
1. Shared fields:
   - Next-address field: $\lceil \log_2 512 \rceil = 9$ bits.
   - Condition-select field: $\lceil \log_2 8 \rceil = 3$ bits.
2. **Horizontal**:
   - Word width $= 56 + 3 + 9 = 68$ bits.
   - Total size $= 512 \times 68$ bits $= 512 \times \frac{68}{8}$ bytes $= 64 \times 68 = \mathbf{4352\text{ bytes}}$.
3. **Vertical**:
   - Each group has $7$ signals $+ 1$ NOP $= 8$ states $\implies \lceil \log_2 8 \rceil = 3$ bits per group.
   - 8 groups $\implies 8 \times 3 = 24$ bits for control signals.
   - Word width $= 24 + 3 + 9 = 36$ bits.
   - Total size $= 512 \times 36$ bits $= 64 \times 36 = \mathbf{2304\text{ bytes}}$.

---

#### Example 4 (Tricky): Booth's Recoding Operation Count
**Problem**: An 8-bit multiplier $Q = 124_{10} = 0111\;1100_2$ is multiplied by a multiplicand $M$ using standard Booth's algorithm vs. standard unsigned shift-and-add. How many additions/subtractions are performed by each?

**Solution**:
- **Unsigned shift-and-add**: Adds $M$ once for every `1` bit in $Q$. There are **5** `1`s in `01111100` $\implies$ **5 additions**.
- **Booth's algorithm**: Append $q_{-1} = 0$ on the right: `01111100_0`. Scan pairs $(q_i, q_{i-1})$ from right to left ($i = 0 \dots 7$):
  - $i=0$: `(0,0)` $\to 0$
  - $i=1$: `(0,0)` $\to 0$
  - $i=2$: `(1,0)` $\to -M$ (**1 subtraction**)
  - $i=3,4,5,6$: `(1,1)` $\to 0$
  - $i=7$: `(0,1)` $\to +M$ (**1 addition**)
  Total $= \mathbf{2}$ operations ($+M \cdot 2^7 - M \cdot 2^2 = 128M - 4M = 124M$).

---

### F. GATE Problem-Solving Strategies

1. **Booth's Shortcut (No Full Trace Needed for Op Count!)**:
   To find the exact number of additions and subtractions for multiplier $Q$ in standard Booth's algorithm, just append a `0` to the right of $Q$ and **count the number of bit transitions** (`0->1` or `1->0`)!
   - Every `0 -> 1` (reading right-to-left) is a **subtraction** (`-M`).
   - Every `1 -> 0` (reading right-to-left) is an **addition** (`+M`).
   - Example: `01010101` + trailing `0` $\to$ `010101010` has **8** transitions $\implies$ 8 ops!

2. **CLA vs. RCA Gate Delay Traps**:
   - Always check whether the question specifies **XOR gate delay = 1** or **XOR gate delay = 2** (built from AND-OR-NOT).
   - In a hierarchical CLA (e.g., 16-bit built from four 4-bit CLAs), don't forget that $S_i$ inside block 3 still waits for $C_{12}$ from the 2nd-level CLA!

3. **Hardwired vs. Microprogrammed Recognition**:
   - Keywords: *"fast, RISC, combinational logic, hard to modify"* $\implies$ **Hardwired**.
   - Keywords: *"flexible, CISC, control store/ROM, emulation, easy to patch"* $\implies$ **Microprogrammed**.
   - Keywords: *"maximum parallelism, wide word, no decoders"* $\implies$ **Horizontal**.
   - Keywords: *"compact control memory, mutually exclusive fields, decoders"* $\implies$ **Vertical**.

---

### G. Practice (ORIGINAL PRACTICE)

#### Q1 (ORIGINAL PRACTICE — MCQ, 1 Mark)
Which of the following 8-bit 2's complement multipliers causes the **maximum** number of additions/subtractions in standard Booth's multiplication algorithm?
(A) `11111111` ($-1$)
(B) `01111111` ($+127$)
(C) `10101010` ($-86$)
(D) `10000000` ($-128$)

#### Q2 (ORIGINAL PRACTICE — NAT, 2 Marks)
A microprogrammed control unit has **1024** words in its Control Memory and supports **16** branch condition signals. It must generate **60** control signals, which are grouped into **10** mutually exclusive groups of **6** signals each (each group also needs a "no-signal" state). Using vertical (field-encoded) microprogramming, what is the minimum width (in **bits**) of each microinstruction?

#### Q3 (ORIGINAL PRACTICE — MSQ, 2 Marks)
Which of the following statements about ALU and Control Unit design is/are **TRUE**?
(A) In a 2's complement adder, signed overflow occurs if and only if the carry into the sign bit differs from the carry out of the sign bit ($C_{n-1} \oplus C_n = 1$).
(B) Horizontal microprogramming requires external decoders to activate individual control signals, increasing critical-path delay.
(C) In Booth's algorithm, the shift performed at the end of every step is a **logical** right shift of $[A \;|\; Q]$.
(D) Hardwired control units are generally faster than microprogrammed control units for the same ISA.

#### Q4 (ORIGINAL PRACTICE — MCQ, 2 Marks)
An 8-bit ALU computes `A - B` using 2's complement addition `A + (~B) + 1`, where `A = 0x35` and `B = 0x5A`. What are the values of the Sign flag ($N$) and Overflow flag ($V$) after the operation?
(A) $N = 1, V = 0$
(B) $N = 1, V = 1$
(C) $N = 0, V = 0$
(D) $N = 0, V = 1$

#### Q5 (ORIGINAL PRACTICE — NAT, 2 Marks)
Using standard 4-bit Booth's algorithm to multiply $M = -7$ (`1001`) by $Q = -3$ (`1101`), how many total **non-NOP** arithmetic operations (additions + subtractions) are performed across the 4 steps?

#### Q6 (ORIGINAL PRACTICE — MCQ, 2 Marks)
In a 4-bit Carry-Lookahead Adder (CLA), assume each basic gate (`AND`, `OR`, `NOT`) has a delay of $1\text{ ns}$ and each `XOR` gate has a delay of $2\text{ ns}$. What is the total time required to produce **all four sum bits** $S_0, S_1, S_2, S_3$ after inputs $A, B, C_0$ are applied?
(A) $4\text{ ns}$
(B) $5\text{ ns}$
(C) $6\text{ ns}$
(D) $7\text{ ns}$

---

#### Solutions & Distractor Analysis (Section G)

1. **Answer: (C)**
   - **Explanation**: Appending `0` to `10101010` gives `10101010_0` $\to$ 7 transitions (`10` at bit 1, `01` at bit 2, ..., `10` at bit 7) = **7 ops**.
   - **Distractors**: (A) `11111111_0` has only 1 transition (`-M`). (B) `01111111_0` has 2 transitions. (D) `10000000_0` has 2 transitions.

2. **Answer: `44`**
   - **Derivation**:
     - Next-address bits: $\lceil \log_2 1024 \rceil = 10$ bits.
     - Condition bits: $\lceil \log_2 16 \rceil = 4$ bits.
     - Each group of 6 signals + 1 NOP $= 7$ states $\implies \lceil \log_2 7 \rceil = 3$ bits/group.
     - 10 groups $\implies 10 \times 3 = 30$ bits.
     - Total width $= 30 + 4 + 10 = \mathbf{44}$ bits.

3. **Answer: (A), (D)**
   - **(A) TRUE**: $V = C_{n-1} \oplus C_n$ is the exact condition for 2's complement overflow.
   - **(B) FALSE**: **Vertical** microprogramming requires decoders; horizontal has 1 bit per signal directly.
   - **(C) FALSE**: Booth's algorithm requires an **Arithmetic** Right Shift (sign-extending $A_{n-1}$) to preserve the sign of the partial product.
   - **(D) TRUE**: Hardwired control avoids Control Memory lookup delay.

4. **Answer: (A)**
   - **Derivation**:
     - $A = \text{0x35} = +53$, $B = \text{0x5A} = +90$.
     - $A - B = 53 - 90 = -37$, which fits easily inside $[-128, +127]$!
     - Therefore, there is **no signed overflow** ($V = 0$), and the result is negative ($N = 1$).
   - **Distractors**: (B) confuses `C` (borrow/carry-out = 0) with `V`.

5. **Answer: `3`**
   - **Derivation**: $Q = 1101$, append `0` $\to$ `11010`.
   - Step 1 (`1,0`): `-M` (1)
   - Step 2 (`0,1`): `+M` (2)
   - Step 3 (`1,0`): `-M` (3)
   - Step 4 (`1,1`): NOP
   - Total $= \mathbf{3}$ operations.

6. **Answer: (C) 6 ns**
   - **Derivation**:
     - Level 1: $P_i = A_i \oplus B_i$ takes $2\text{ ns}$ (while $G_i = A_i B_i$ takes $1\text{ ns}$). All $P_i, G_i$ are ready at $t = 2\text{ ns}$.
     - Level 2–3: $C_1, C_2, C_3$ take 2 gate levels (`AND` + `OR` $= 2\text{ ns}$), so carries are ready at $t = 2 + 2 = 4\text{ ns}$.
     - Level 4: $S_i = P_i \oplus C_i$ takes $2\text{ ns}$ (`XOR`), so all $S_i$ are ready at $t = 4 + 2 = \mathbf{6\text{ ns}}$.

---

### H. Previous-Year Questions (PYQs)

- **Status**: *Pending PYQ verification / Pending PYQ database cross-link* (`PYQ_DATABASE/CS/` currently contains no verified entries for `CS-COA-002` or `CS-COA-003`).

---

### I. Final Revision

#### One-Page Summary
- **ALU Flags**: $Z$ (zero), $N$ (MSB), $C$ (unsigned carry-out), $V = C_n \oplus C_{n-1}$ (signed overflow).
- **Adders**: RCA = $\Theta(n)$ delay; CLA = $O(1)$ per block using $G_i = A_i B_i$, $P_i = A_i \oplus B_i$, $C_{i+1} = G_i + P_i C_i$.
- **Booth's Algorithm**: Scans $(Q_0, Q_{-1})$: `10 -> A-M`, `01 -> A+M`, `00/11 -> NOP`, then **Arithmetic Right Shift** $[A|Q|Q_{-1}]$. Best case: all 0s/1s; worst case: alternating `0101...`.
- **Hardwired CU**: Combinational gates + Sequence Counter; fast, rigid, RISC.
- **Microprogrammed CU**: Control Memory + CAR + MIR; flexible, CISC. **Horizontal** = 1 bit/signal (wide, fast, parallel); **Vertical** = encoded fields + decoders (narrow, slower).

#### Quick Recall Questions
1. *In 2's complement addition, when does $V = 1$?* $\to$ When $C_n \ne C_{n-1}$ (carry-in to MSB $\ne$ carry-out of MSB).
2. *What is the purpose of $Q_{-1}$ in Booth's algorithm?* $\to$ Stores the previous LSB of $Q$ so transitions $(Q_0, Q_{-1})$ can be detected.
3. *Why does a 4-bit CLA not scale to a flat 64-bit CLA?* $\to$ Maximum gate fan-in grows linearly ($n+1$ inputs).
4. *Which control unit type allows easy bug fixes via firmware/microcode updates?* $\to$ Microprogrammed Control Unit.

---

### J. Mastery Test

- **Time Limit**: 15 Minutes | **Total Marks**: 10 Marks
- **Marking Scheme**: Q1–Q2 (1 mark, `-1/3` wrong MCQ); Q3–Q6 (2 marks, `-2/3` wrong MCQ, `0` MSQ/NAT).
- **Mastery Criteria**: Score **$\ge 8 / 10$ (80%)** without notes.

#### Questions
1. **[1 Mark, MCQ]** Which of the following is the primary advantage of **Non-Restoring Division** over **Restoring Division**?
   (A) It works on floating-point numbers directly.
   (B) It eliminates the extra restoration addition inside the loop when the partial remainder becomes negative.
   (C) It halves the number of shift operations.
   (D) It requires no ALU subtraction.

2. **[1 Mark, MCQ]** A processor's ISA must be updated to support two new complex instructions after the chip has already been taped out (assuming writable control store). Which control unit design makes this possible without changing hardware gates?
   (A) Hardwired PLA Control Unit
   (B) Ring-Counter Hardwired Control Unit
   (C) Microprogrammed Control Unit
   (D) Carry-Lookahead Control Unit

3. **[2 Marks, NAT]** A horizontal microprogrammed control unit has **256** words in Control Memory, **32** control signals, and **4** condition flags (including unconditional). What is the size of the Control Memory in **bytes**?

4. **[2 Marks, NAT]** Using 4-bit Booth's algorithm to multiply $M = +5$ (`0101`) and $Q = -6$ (`1010`), what is the 4-bit binary value of register $A$ (in decimal signed 2's complement, or just write the 4-bit unsigned value? Let's ask cleanly: *what is the decimal value of the 8-bit product $[A \;|\; Q]$ after Step 2 (out of 4)?* — wait, let's ask for the exact number of additions/subtractions performed, or the 4-bit value of $A$ in decimal signed form after Step 2). Let's make it unambiguous: *After Step 2 of 4-bit Booth's algorithm for $M = +5$ (`0101`) and $Q = -6$ (`1010`), what is the signed decimal value held in the 4-bit register $A$?*

5. **[2 Marks, MSQ]** For a 16-bit Ripple-Carry Adder vs. a 16-bit two-level Carry-Lookahead Adder (four 4-bit CLA blocks + one 2nd-level CLA), which of the following is/are **TRUE**?
   (A) The RCA delay scales linearly with the number of bits $n$.
   (B) In a 4-bit CLA block, Group Propagate $P^* = P_3 \cdot P_2 \cdot P_1 \cdot P_0$.
   (C) The CLA requires fewer logic gates than the RCA.
   (D) Both RCA and CLA produce identical sum and carry-out outputs for all inputs.

6. **[2 Marks, NAT]** An 8-bit 2's complement ALU performs `A + B` with `A = -70` and `B = -80`. What is the value of `2*V + C` (where $V$ is the Overflow flag and $C$ is the Carry-out flag)?

---

#### Mastery Test Answer Key & Solutions
1. **Answer: (B)** — Non-restoring division avoids restoring $A \leftarrow A + M$ in the same cycle; instead, it shifts and adds $M$ in the next cycle.
2. **Answer: (C)** — Microprogrammed control stores microroutines in Control Memory, which can be updated if writable.
3. **Answer: `1344`** — Address bits $= \log_2 256 = 8$, Condition bits $= \log_2 4 = 2$, Control bits $= 32$. Word width $= 32 + 2 + 8 = 42$ bits. Size $= 256 \times 42 / 8 = 32 \times 42 = \mathbf{1344}$ bytes.
4. **Answer: `-3`** — From our verified trace for `5 * -6`:
   - Init: $A=0000, Q=1010, Q_{-1}=0$.
   - Step 1 (`0,0`): NOP $\to$ ARS $\to A=0000, Q=0101, Q_{-1}=0$.
   - Step 2 (`1,0`): $A \leftarrow A - M = 0000 + 1011 = 1011$ $\to$ ARS $\to A = 1101_2 = \mathbf{-3}$.
5. **Answer: (A), (B), (D)** — (C) is false because CLA trades *more* hardware (gates) for *higher* speed.
6. **Answer: `3`** —
   - $-70$ in 8-bit 2's complement: $256 - 70 = 186 = 1011\;1010_2$.
   - $-80$ in 8-bit 2's complement: $256 - 80 = 176 = 1011\;0000_2$.
   - Sum $= 186 + 176 = 362 = 256 + 106 \implies C = 1$ (carry-out of bit 7), and 8-bit result is $106 = 0110\;1010_2$ (positive!).
   - Adding two negatives yielded a positive $\implies V = 1$.
   - $2V + C = 2(1) + 1 = \mathbf{3}$.
