# Instruction Set and Addressing Modes

- **Syllabus IDs**: `CS-COA-001`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-012` (Patterson & Hennessy, *Computer Organization and Design*), `SRC-013` (M. Morris Mano, *Computer System Architecture*), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

### A. Syllabus Mapping

- **Official Syllabus Wording**: *"Instruction set and addressing modes."* (Section 3: Computer Organization and Architecture)
- **Unique Syllabus ID**: `CS-COA-001`
- **Prerequisites**:
  - `CS-DL-005`: Number Representations and Computer Arithmetic (2's complement, sign extension, hexadecimal/binary encoding)
  - `CS-DL-003`: Combinational Circuits (multiplexers, decoders)
- **Related CS Topics**:
  - `CS-COA-003` (Control Unit Design — how decoded opcodes and addressing modes generate control signals)
  - `CS-COA-006` (Instruction Pipelining — how RISC fixed-length load-store ISAs enable clean 5-stage pipelines)
  - `CS-CD-005` (Code Generation in Compiler Design — instruction selection, register allocation, stack-frame addressing)
  - *(Note: Computer Organization and Architecture is exclusive to GATE CS and is not part of the GATE DA syllabus.)*

---

### B. Fundamentals

#### 1. What Is an Instruction Set Architecture (ISA)?
A computer processor is a machine that executes a sequence of elementary operations stored in main memory. The **Instruction Set Architecture (ISA)** is the formal contract between the **software** (compilers, assembly programmers, operating systems) and the **hardware** (processor microarchitecture). It defines:
1. The set of operations the CPU can perform (**opcodes**).
2. The programmer-visible storage (**registers**, **memory model**, **program counter**, **status flags**).
3. The binary format of each instruction (**instruction encoding**).
4. How instructions locate their operands (**addressing modes**).

Two processors can share the *exact same ISA* (e.g., Intel Core i9 and AMD Ryzen both implement x86-64) while having completely different internal hardware designs (**microarchitectures**).

#### 2. Why Do Instructions and Addressing Modes Exist?
At the hardware level, an ALU only operates on binary words sitting at its input ports. Why can't every instruction just contain the full 64-bit memory addresses of its two inputs and its output?
- **Instruction Size & Bandwidth**: Three 64-bit memory addresses would require $3 \times 64 = 192$ bits (24 bytes) just for addresses, plus opcode bits! Fetching 24-byte instructions for every `a = b + c` would choke memory bandwidth and bloat code size.
- **Locality & Registers**: Programs reuse a handful of variables frequently. Storing them in a small, fast **register file** (say 32 registers, needing only $\log_2 32 = 5$ bits to name each!) shrinks an operand specifier from 64 bits to 5 bits.
- **Data Structures & Control Flow**: Programs manipulate arrays (`A[i]`), pointers (`*p`), struct fields (`node->next`), local variables on a stack (`SP + offset`), and loops (`goto label`). **Addressing modes** provide compact hardware recipes to compute the **Effective Address (EA)** of an operand dynamically at runtime without modifying the instruction binary in memory.

#### 3. Stored-Program Concept & Memory Model
Under the **Von Neumann (stored-program) architecture**, both program instructions and program data reside in the same unified main memory as raw bit patterns. The CPU distinguishes an instruction from data purely by *which phase* of the instruction cycle fetches it (using the **Program Counter (PC)** vs. an operand address).

- **Byte-Addressable vs. Word-Addressable Memory**:
  - In **byte-addressable** memory, every individual 8-bit byte has a unique address. A 32-bit (4-byte) word occupies 4 consecutive addresses (e.g., `0x1000`, `0x1001`, `0x1002`, `0x1003`), and the word's address is the lowest byte address (`0x1000`).
  - In **word-addressable** memory, each address points to an entire $W$-bit word (e.g., 16-bit or 32-bit). Incrementing PC by 1 moves to the next word, not the next byte.
- **Endianness** (byte ordering within a multi-byte word in byte-addressable memory):
  - **Big-Endian**: The **Most Significant Byte (MSB)** is stored at the **lowest** memory address.
  - **Little-Endian**: The **Least Significant Byte (LSB)** is stored at the **lowest** memory address.

```
32-bit value: 0x12345678 stored at base address 0x1000

Address:        0x1000   0x1001   0x1002   0x1003
Big-Endian:    [  12  ] [  34  ] [  56  ] [  78  ]   (MSB first)
Little-Endian: [  78  ] [  56  ] [  34  ] [  12  ]   (LSB first)
```

- **Alignment**: A $k$-byte data object is **aligned** if its starting byte address is a multiple of $k$ (e.g., a 4-byte word at `0x1000`, `0x1004`, `0x1008`, meaning the lowest $\log_2 k$ address bits are `0`). Unaligned accesses may require two memory bus cycles or trigger a hardware exception.

---

### C. Complete Conceptual Coverage

#### 1. Instruction Formats (3-, 2-, 1-, and 0-Address Machines)
Instructions are classified by the maximum number of explicit operand addresses they specify to compute $Y = A \;\text{op}\; B$:

| Format | Syntax Example (`Y = A + B`) | Implicit Operands | Code Size (Instructions) | Bits per Instruction | Typical Architecture |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **3-Address** | `ADD Y, A, B` | None | Shortest (1 instr.) | Largest | RISC (register-only), some CISC |
| **2-Address** | `MOV Y, A`<br>`ADD Y, B` | Destination overwrites 1st source | Medium | Medium | x86, PDP-11 |
| **1-Address** | `LOAD A`<br>`ADD B`<br>`STORE Y` | **Accumulator (AC)** is both one source and the destination | Long | Small | Early CPUs, simple microcontrollers |
| **0-Address** | `PUSH A`<br>`PUSH B`<br>`ADD`<br>`POP Y` | **Hardware Stack** (`TOS` and `TOS-1`) | Longest (for expressions) | Smallest (opcode only for ALU ops) | JVM bytecode, x87 FPU, stack machines |

> [!NOTE]
> **Expression Evaluation Comparison**: Consider $X = (A + B) \times (C + D)$ where $A, B, C, D, X$ are in memory:
> - **3-Address**: `ADD R1, A, B`; `ADD R2, C, D`; `MUL X, R1, R2` (3 instructions)
> - **2-Address**: `MOV R1, A`; `ADD R1, B`; `MOV R2, C`; `ADD R2, D`; `MUL R1, R2`; `MOV X, R1` (6 instructions)
> - **1-Address (AC)**: `LOAD A`; `ADD B`; `STORE T`; `LOAD C`; `ADD D`; `MUL T`; `STORE X` (7 instructions; requires temporary `T`)
> - **0-Address (Stack)**: `PUSH A`; `PUSH B`; `ADD`; `PUSH C`; `PUSH D`; `ADD`; `MUL`; `POP X` (8 instructions; postfix `A B + C D + *`)

#### 2. RISC vs. CISC Design Philosophies

| Dimension | RISC (e.g., MIPS, RISC-V, ARM) | CISC (e.g., x86, VAX) |
| :--- | :--- | :--- |
| **Instruction Length** | Fixed (typically 32 bits) | Variable (e.g., 1 to 15 bytes in x86) |
| **Memory Access Model** | **Load-Store**: only `LOAD` and `STORE` access memory; ALU ops are register-to-register | **Register-Memory** or **Memory-Memory**: ALU ops can directly read/write memory |
| **Addressing Modes** | Few and simple (Register, Immediate, Base+Offset, PC-relative) | Many and complex (Scaled-indexed, memory-indirect, auto-inc/dec) |
| **Control Unit** | Hardwired (fast, simple decode) | Often microprogrammed (for complex multi-cycle instructions) |
| **CPI vs. Code Density** | Low CPI ($\approx 1$ in pipeline), larger compiled code | Higher/variable CPI, compact code |

#### 3. Complete Taxonomy of Addressing Modes
Let $R$ denote a general-purpose register, $M[A]$ denote the contents of memory at address $A$, $PC$ the Program Counter, and $EA$ the **Effective Address** (the final memory address or register location of the operand).

1. **Implied (Implicit) Addressing**:
   - The operand is fixed by the opcode itself; no operand bits appear in the instruction.
   - Example: `CLC` (Clear Carry flag), `RET` (pops return address from `SP`), `ADD` in a 0-address stack machine.
   - Memory accesses for operand: 0 (unless implicit stack/memory like `RET`).

2. **Immediate Addressing**:
   - The operand value itself is embedded directly in the instruction's address/constant field.
   - `ADD R1, #5` $\implies R1 \leftarrow R1 + 5$.
   - **No $EA$ calculation, 0 extra memory accesses** after instruction fetch.
   - Limitation: Value range is bounded by the immediate field width (usually sign-extended). Cannot be used as a *destination* operand!

3. **Register Direct (Register) Addressing**:
   - The instruction specifies a register number $R_i$; the operand is inside $R_i$.
   - `ADD R1, R2` $\implies R1 \leftarrow R1 + R2$.
   - 0 memory accesses for operand; fastest operand access.

4. **Register Indirect Addressing**:
   - The instruction specifies a register $R_i$ whose *contents* hold the memory address of the operand: $EA = R_i$, Operand $= M[R_i]$.
   - `LOAD R1, (R2)` $\implies R1 \leftarrow M[R2]$.
   - **1 memory access** for operand. Crucial for C pointers (`*p`) because $R_i$ can be modified at runtime.

5. **Direct (Absolute) Addressing**:
   - The instruction contains the full memory address $A$ directly: $EA = A$, Operand $= M[A]$.
   - `LOAD R1, 2000` $\implies R1 \leftarrow M[2000]$.
   - **1 memory access** for operand.
   - Limitation: Address space reachable is limited by the instruction's address field width; code is not position-independent.

6. **Memory Indirect Addressing**:
   - The instruction contains a memory address $A$ (or register $R_i$), and the word stored at that location is a *pointer* to the actual operand:
     - Memory indirect: $EA = M[A]$, Operand $= M[M[A]]$ (**2 memory accesses**).
     - Register-based memory indirect `@(R2)`: $EA = M[R2]$, Operand $= M[M[R2]]$ (**2 memory accesses**).
   - Used for pointer-to-pointer (`**p`) or jump tables.

7. **Displacement-Based Addressing** ($EA = \text{Base} + \text{Displacement}$):
   Three vital special cases depend on what serves as the base and what serves as the variable offset:
   - **PC-Relative Addressing**: $EA = PC + \text{Offset}$ (where $PC$ is the **updated** PC pointing to the *next* instruction after fetch!).
     - Used for conditional/unconditional branches (`BEQ`, `JMP`) and PC-relative data access. Enables **Position-Independent Code (PIC)** because moving the entire program in memory shifts both the branch and its target by the same amount, leaving `Offset` unchanged.
   - **Base-Register Addressing**: $EA = R_{\text{base}} + \text{Offset}$.
     - $R_{\text{base}}$ holds a large starting address (e.g., stack frame pointer `FP`/`SP`, or base of a `struct`), and `Offset` is a small constant field in the instruction (e.g., accessing `struct` field `p->y` at `8(R1)` or local variable `-12(FP)`).
   - **Indexed Addressing**: $EA = \text{Base\_Addr} + R_{\text{index}}$ (or **Scaled Indexed**: $EA = \text{Base\_Addr} + R_{\text{index}} \times S$, where $S \in \{1, 2, 4, 8\}$).
     - `Base_Addr` is the fixed starting address of an array `A`, and $R_{\text{index}}$ holds the loop variable `i`. Scaling by $S$ (element size in bytes) computes `&A[i]` in a single instruction.

8. **Auto-Increment and Auto-Decrement Addressing**:
   - **Post-Increment `(R)+`**: Use $EA = R$ to fetch/store operand, *then* $R \leftarrow R + S$ (where $S$ is the operand size in bytes, e.g., 1, 2, or 4).
   - **Pre-Decrement `-(R)`**: First $R \leftarrow R - S$, *then* use $EA = R$ to fetch/store operand.
   - Why they exist together: They implement a **LIFO stack** cleanly in a single instruction (if stack grows downward toward lower addresses: `-(SP)` pushes, `(SP)+` pops) and accelerate array/buffer loops (`for` loops).

#### 4. The Instruction Cycle & Register Transfer Notation (RTN)
Every instruction goes through:
1. **Fetch**:
   $$\text{MAR} \leftarrow \text{PC}$$
   $$\text{MDR} \leftarrow M[\text{MAR}], \quad \text{PC} \leftarrow \text{PC} + L$$
   $$\text{IR} \leftarrow \text{MDR}$$
   *(Notice that $\text{PC}$ is incremented by instruction length $L$ **during Fetch**, before Decode or Execute begins!)*
2. **Decode**: Control unit inspects opcode and addressing-mode bits in $\text{IR}$.
3. **Effective Address & Operand Fetch**: Depending on addressing mode, 0, 1, or 2 memory reads occur.
4. **Execute & Write-back**: ALU performs operation; result is written to register or memory.
5. **Interrupt Check**: CPU checks if an external interrupt is pending before starting the next Fetch.

#### 5. Edge Cases & Subtle Rules
- **PC-Relative Offset Timing**: Because $\text{PC}$ is incremented during Fetch, when the Execute stage computes $EA = \text{PC} + \text{Offset}$, $\text{PC}$ already holds $\text{PC}_{\text{instr}} + L$ (not $\text{PC}_{\text{instr}}$). For a self-loop (`LOOP: JMP LOOP`), the signed offset is $-L$ (or $-1$ word in word-addressed/word-scaled ISAs), **not** $0$!
- **Sign Extension vs. Zero Extension**: Immediate operands in arithmetic (`ADDI`) and displacement/branch offsets are **sign-extended** (copying the MSB to all higher bits) so negative offsets/constants work in 2's complement. Logical immediates (`ANDI`, `ORI`) are often **zero-extended**.
- **Auto-increment of `PC`**: In fact, instruction fetch itself is conceptually `IR <- M[(PC)+]`! On some CISC CPUs (like PDP-11), Immediate mode `#val` is literally encoded as auto-increment on `PC` (`(PC)+`) because the immediate word sits right after the opcode word.

---

### D. Mathematical Treatment

#### 1. Instruction Field Bit-Width Equations
For a fixed-width $N$-bit instruction:
- Number of bits for opcode to support $K$ distinct instructions: $b_{\text{op}} = \lceil \log_2 K \rceil$.
- Number of bits to specify one of $R$ general-purpose registers: $b_{\text{reg}} = \lceil \log_2 R \rceil$.
- Remaining bits for an immediate or displacement field:
  $$b_{\text{imm}} = N - b_{\text{op}} - m \cdot b_{\text{reg}}$$
  where $m$ is the number of register fields in that format.
  - **Unsigned range**: $[0, \; 2^{b_{\text{imm}}} - 1]$.
  - **Signed (2's complement) range**: $[-2^{b_{\text{imm}}-1}, \; 2^{b_{\text{imm}}-1} - 1]$.

#### 2. Expanding Opcode Theorem (Prefix-Code Capacity Equation)
**Problem**: Suppose an ISA has fixed $N$-bit instructions, and each address/register field is $a$ bits wide. It supports $n_3$ 3-address, $n_2$ 2-address, $n_1$ 1-address, and $n_0$ 0-address instructions. What is the exact feasibility condition?

**Derivation**:
There are $2^N$ total distinct $N$-bit binary strings.
- Each **3-address** instruction leaves $N - 3a$ opcode bits, and its 3 address fields can take any of $2^{3a}$ combinations. Thus, **1** 3-address instruction consumes $2^{3a}$ bit-patterns out of the $2^N$ universe.
- Each **2-address** instruction consumes $2^{2a}$ bit-patterns (for all combinations of its 2 address fields).
- Each **1-address** instruction consumes $2^{a}$ bit-patterns.
- Each **0-address** instruction has no address fields, so it consumes $2^{0} = 1$ bit-pattern.

Since no two instructions may share a bit-pattern (they must be uniquely decodable, i.e., **prefix-free** in the opcode tree), the sum of consumed bit-patterns cannot exceed $2^N$:
$$n_3 \cdot 2^{3a} + n_2 \cdot 2^{2a} + n_1 \cdot 2^{a} + n_0 \le 2^N$$

**Conditions & Assumptions**:
- Assumes $3a \le N$ (otherwise 3-address instructions don't fit in $N$ bits).
- Note that the opcode bits themselves do *not* need to be contiguous; any prefix-free assignment of the remaining $N - k a$ bits for $k$-address instructions satisfies this exact bound, and the bound is tight (achievable whenever $n_3 \le 2^{N-3a}$).
- **Common Mistake**: Subtracting $1$ opcode from $2^{N-3a}$ at each level *even when* $n_3$ already leaves multiple free prefixes, or forgetting that freeing 1 prefix at the 3-address level yields $2^a$ prefixes at the 2-address level (not just 1!). Using the **total bit-pattern budget** $2^N$ avoids all tree-counting errors.

#### 3. PC-Relative Branch Target Derivation
Let an instruction of byte-length $L$ be stored at byte address $A_{\text{curr}}$.
During the Fetch stage, $\text{PC}$ becomes:
$$\text{PC}_{\text{next}} = A_{\text{curr}} + L$$
If the instruction carries a $k$-bit signed offset $\text{off}$ and the architecture scales offsets by $S$ bytes (e.g., $S=1$ for byte-offset, $S=4$ for 4-byte word-aligned RISC branches):
$$\text{Target Address} = (A_{\text{curr}} + L) + \text{sign\_extend}(\text{off}) \times S$$
**Reachable Branch Window** relative to $A_{\text{curr}} + L$:
$$[A_{\text{curr}} + L - 2^{k-1} S, \quad A_{\text{curr}} + L + (2^{k-1} - 1) S]$$

#### 4. Memory Accesses Per Instruction
Let $F$ be the number of memory accesses required to **fetch** the instruction itself:
$$F = \left\lceil \frac{\text{Instruction length in bytes}}{\text{Data bus width in bytes}} \right\rceil$$
*(Assuming aligned fetch; if variable-length and unaligned, worst-case can be $+1$.)*

For each operand, add memory accesses based on its addressing mode:
- Immediate / Register Direct: $0$
- Direct / Register Indirect / Base-Offset / Indexed / Auto-inc/dec: $1$ (read or write)
- Memory Indirect: $2$ (1 to read pointer, 1 to read/write operand)
- **Read-Modify-Write destination** (e.g., `ADD mem_dst, src` in 2-address CISC): destination requires **1 read + 1 write** (plus 1 pointer read if memory-indirect!).

---

### E. Worked Examples

#### Example 1 (Beginner): Instruction Field Encoding
**Problem**: A processor has a 32-bit fixed instruction format, 64 general-purpose registers, and 180 distinct instructions. One format has `Opcode | Rs1 | Rs2 | Immediate`. What is the range of signed 2's complement values that `Immediate` can hold?

**Solution**:
1. Opcode bits: $\lceil \log_2 180 \rceil = 8$ bits (since $2^7 = 128 < 180 \le 256 = 2^8$).
2. Register specifier bits: $\lceil \log_2 64 \rceil = 6$ bits per register.
3. Two register fields take $2 \times 6 = 12$ bits.
4. Remaining bits for `Immediate`: $32 - 8 - 12 = 12$ bits.
5. Signed 2's complement range for $12$ bits:
   $$[-2^{11}, \; 2^{11} - 1] = [-2048, \; +2047]$$

---

#### Example 2 (Intermediate): Expanding Opcode Design
**Problem**: A computer uses 16-bit instructions and 4-bit register/address fields. It supports 3-address, 2-address, 1-address, and 0-address instructions. If the ISA already has **12** 3-address instructions, **50** 2-address instructions, and **100** 1-address instructions, what is the **maximum** number of 0-address instructions it can support?

**Solution**:
Using the bit-pattern budget equation with $N = 16$, $a = 4$:
- Total bit-patterns: $2^{16} = 65536$.
- Consumed by 12 3-address instructions: $12 \times 2^{3 \times 4} = 12 \times 4096 = 49152$.
- Consumed by 50 2-address instructions: $50 \times 2^{2 \times 4} = 50 \times 256 = 12800$.
- Consumed by 100 1-address instructions: $100 \times 2^{1 \times 4} = 100 \times 16 = 1600$.
- Remaining patterns for 0-address instructions:
  $$n_0 = 65536 - (49152 + 12800 + 1600) = 65536 - 63552 = 1984$$
**Answer**: **1984** 0-address instructions.

---

#### Example 3 (GATE-Level): PC-Relative Branching & Byte Addressing
**Problem**: A 32-bit byte-addressable RISC CPU has fixed 4-byte instructions. A branch instruction `BEQ R1, R2, offset` is located at address `0x1000` and needs to jump backward to `0x0FEC`. The `offset` field is a 16-bit signed **word** offset (scaled by 4 bytes) relative to the updated PC. What is the 16-bit hexadecimal value stored in `offset`?

**Solution**:
1. During Fetch of the instruction at `0x1000`, PC is incremented by $L = 4$:
   $$\text{PC}_{\text{next}} = \text{0x1000} + 4 = \text{0x1004}$$
2. Byte difference to target:
   $$\Delta_{\text{bytes}} = \text{0x0FEC} - \text{0x1004} = -24 \text{ bytes}$$
   *(Check: `0x1004 - 0x0FEC = 0x18 = 24`.)*
3. Since `offset` is a word offset ($S = 4$):
   $$\text{offset} = \frac{-24}{4} = -6$$
4. Represent $-6$ in 16-bit 2's complement:
   - $+6 = \text{0x0006}$
   - 1's complement: $\text{0xFFF9}$
   - 2's complement ($+1$): **$\text{0xFFFA}$**.

---

#### Example 4 (Tricky): Memory Accesses & Side Effects in CISC Addressing
**Problem**: A 16-bit CISC machine has a 16-bit data bus and byte-addressable memory. Consider the 2-address instruction:
`ADD (R1)+, @2000(R2)`
where `(R1)+` is the source (post-increment by 2) and `@2000(R2)` is the destination (indexed memory-indirect: `EA_ptr = 2000 + R2`, `EA_dst = M[EA_ptr]`, and `M[EA_dst] <- M[EA_dst] + src`). The instruction itself is 4 bytes long (2-byte opcode/mode + 2-byte displacement `2000`), stored at an aligned address. How many **total memory accesses** (reads + writes) occur during the complete execution of this instruction?

**Solution**:
Trace each phase carefully:
1. **Instruction Fetch**: 4 bytes over a 16-bit (2-byte) bus $\implies$ **2 memory reads**.
2. **Source Operand `(R1)+`**: Read 16-bit value from $M[R1]$ $\implies$ **1 memory read**. *(Incrementing $R1 \leftarrow R1 + 2$ happens internally in the CPU; 0 memory accesses.)*
3. **Destination Operand Read `@2000(R2)`**:
   - Compute `EA_ptr = 2000 + R2` (ALU addition, 0 memory accesses).
   - Read pointer `EA_dst = M[EA_ptr]` $\implies$ **1 memory read**.
   - Read destination operand `val = M[EA_dst]` $\implies$ **1 memory read**.
4. **Execute & Destination Write-back**:
   - Compute `val + src` in ALU.
   - Write result back to `M[EA_dst]` $\implies$ **1 memory write**.

**Total Memory Accesses** $= 2 + 1 + 1 + 1 + 1 = \mathbf{6}$ memory accesses (5 reads, 1 write).

---

### F. GATE Problem-Solving Strategies

1. **Recognizing Question Types**:
   - *"Maximum number of $k$-address instructions..."* $\implies$ Immediately write $n_3 2^{3a} + n_2 2^{2a} + n_1 2^a + n_0 \le 2^N$.
   - *"Which addressing mode is best suited for X?"* $\implies$
     - Relocatable / Position-Independent Code $\to$ **PC-Relative**
     - Array traversal $\to$ **Indexed** (or Auto-increment)
     - Local variables / `struct` fields $\to$ **Base-Register**
     - Constants / loop limits $\to$ **Immediate**
     - Implementing pointers / linked lists $\to$ **Register Indirect**
     - Stack push/pop $\to$ **Auto-decrement / Auto-increment**
   - *"Branch target address / offset..."* $\implies$ Always check **3 things**: (a) Byte- vs Word-addressable, (b) Whether PC is already incremented by $L$, (c) Whether offset is in bytes or words.

2. **Common Traps to Avoid**:
   - **Trap 1 (PC-Increment Error)**: Computing `Target = PC_current + offset` instead of `(PC_current + L) + offset`.
   - **Trap 2 (2-Address Write-Back)**: Forgetting that a 2-address instruction with a memory destination (`ADD mem, reg`) accesses the destination **twice** (1 read + 1 write).
   - **Trap 3 (Word vs Byte Addressing)**: In word-addressable memory with 32-bit words, a 4-word instruction is at `PC`, `PC+1`, `PC+2`, `PC+3`, so `PC_next = PC + 1` (if 1-word instruction), NOT `PC + 4`!
   - **Trap 4 (Endianness)**: Confusing bit-order within a byte (never reversed!) with byte-order across addresses. Only the **bytes** are reversed between Big- and Little-Endian.

---

### G. Practice (ORIGINAL PRACTICE)

> All questions below are **ORIGINAL PRACTICE** problems designed for GATE CS preparation.

#### Q1 (ORIGINAL PRACTICE — MCQ, 1 Mark)
Which of the following addressing modes is most appropriate for writing **position-independent (relocatable) code** that accesses jump targets within the same module without requiring linker relocation at load time?
(A) Direct Addressing
(B) Register Indirect Addressing
(C) PC-Relative Addressing
(D) Indexed Addressing

#### Q2 (ORIGINAL PRACTICE — NAT, 2 Marks)
A processor has a 16-bit instruction format where each register/address field is 4 bits wide. The ISA supports 3-address, 2-address, 1-address, and 0-address instructions. If there are **10** 3-address instructions, **80** 2-address instructions, and **120** 1-address instructions, what is the maximum number of 0-address instructions possible?

#### Q3 (ORIGINAL PRACTICE — MSQ, 2 Marks)
Consider a 32-bit byte-addressable CPU where instructions are 4 bytes long and stored at 4-byte aligned addresses. Which of the following statements is/are **TRUE**?
(A) In Little-Endian representation, the 32-bit hex value `0xAABBCCDD` stored at `0x2000` has `0xAA` at address `0x2003`.
(B) If a PC-relative branch at `0x4000` has a signed byte-offset of `-4`, it branches to itself (`0x4000`).
(C) Immediate addressing requires 1 memory access after instruction fetch to read the constant.
(D) In Register Indirect addressing `LOAD R1, (R2)`, the effective address is the contents of `R2`.

#### Q4 (ORIGINAL PRACTICE — MCQ, 2 Marks)
A CPU has 32-bit instructions, 32 registers, and supports a format with `Opcode | Rd | Rs | Immediate`. If the ISA needs to support at least 100 distinct opcodes, what is the largest positive integer representable in the signed 2's complement `Immediate` field?
(A) 16383
(B) 32767
(C) 8191
(D) 65535

#### Q5 (ORIGINAL PRACTICE — NAT, 2 Marks)
A 32-bit word-addressable processor has 1-word instructions. A branch instruction at word address `500` has a signed 8-bit word-offset of `-12` (relative to the incremented PC). What is the target word address?

#### Q6 (ORIGINAL PRACTICE — MCQ, 2 Marks)
Consider a 2-address instruction `SUB (R1), @300(R2)` on a 32-bit byte-addressable CPU with a 32-bit data bus. The instruction is 8 bytes long (4-byte opcode/mode + 4-byte displacement `300`) and aligned. Here `(R1)` is the source (register indirect) and `@300(R2)` is the destination (indexed memory-indirect, meaning `M[M[300+R2]] <- M[M[300+R2]] - M[R1]`). What is the total number of memory accesses required to fetch and execute this instruction?
(A) 4
(B) 5
(C) 6
(D) 7

---

#### Solutions & Distractor Analysis (Section G)

1. **Answer: (C)**
   - **Explanation**: PC-relative addressing computes `EA = PC + offset`. If the entire program is shifted in memory by $\Delta$, both `PC` and the target shift by $\Delta$, so `offset` remains valid without relocation.
   - **Distractors**: (A) Direct addressing hardcodes an absolute address that breaks if relocated. (B) Register indirect requires loading a base address first. (D) Indexed addressing is for array indexing `Base + R_idx`.

2. **Answer: `2176`**
   - **Derivation**:
     - Total patterns: $2^{16} = 65536$.
     - 3-addr: $10 \times 2^{12} = 10 \times 4096 = 40960$.
     - 2-addr: $80 \times 2^{8} = 80 \times 256 = 20480$.
     - 1-addr: $120 \times 2^{4} = 120 \times 16 = 1920$.
     - Remaining for 0-addr: $65536 - (40960 + 20480 + 1920) = 65536 - 63360 = \mathbf{2176}$.

3. **Answer: (A), (B), (D)**
   - **(A) TRUE**: Little-Endian places LSB (`0xDD`) at `0x2000` and MSB (`0xAA`) at `0x2003`.
   - **(B) TRUE**: After fetching the 4-byte instruction at `0x4000`, `PC` becomes `0x4004`. Adding `-4` yields `0x4004 - 4 = 0x4000`.
   - **(C) FALSE**: Immediate operands are inside the instruction word itself—0 extra memory accesses after fetch.
   - **(D) TRUE**: By definition of Register Indirect, $EA = R2$.

4. **Answer: (A)**
   - **Derivation**:
     - 100 opcodes $\implies \lceil \log_2 100 \rceil = 7$ bits.
     - 32 registers $\implies \lceil \log_2 32 \rceil = 5$ bits each $\implies 2 \times 5 = 10$ bits.
     - Immediate bits $= 32 - 7 - 10 = 15$ bits.
     - Max positive 15-bit 2's complement integer $= 2^{14} - 1 = 16384 - 1 = \mathbf{16383}$.
   - **Distractors**: (B) `32767` is $2^{15}-1$ (forgetting signed bit or using 16 bits). (C) `8191` is $2^{13}-1$ (using 8 opcode bits). (D) `65535` is unsigned 16-bit max.

5. **Answer: `489`**
   - **Derivation**:
     - Word-addressable, 1-word instruction at `500` $\implies \text{PC}_{\text{next}} = 500 + 1 = 501$.
     - Target $= 501 + (-12) = \mathbf{489}$.
     - *(Trap check: Do NOT add 4 to 500 because the memory is word-addressable!)*

6. **Answer: (C) 6**
   - **Derivation**:
     - Fetch 8 bytes over 32-bit (4-byte) bus: **2 reads**.
     - Read source `M[R1]`: **1 read**.
     - Read pointer `EA_dst = M[300 + R2]`: **1 read**.
     - Read destination value `M[EA_dst]`: **1 read**.
     - Write result back to `M[EA_dst]`: **1 write**.
     - Total $= 2 + 1 + 1 + 1 + 1 = \mathbf{6}$.
   - **Distractors**: (B) 5 forgets either the 2-cycle fetch or the write-back. (D) 7 counts `300+R2` as a memory access.

---

### H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2025-Q37` | CS 2025 | MCQ (2M) | Instruction Encoding & Immediate Operand Bits | `B` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q14` | CS 2026 | MCQ (1M) | Addressing Modes & High-Level Language Constructs | `B` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q15` | CS 2026 | MCQ (1M) | Load-Store ISA Instruction Sequence | `D` | `PYQ_DATABASE/CS/CS_2026.md` |

### I. Final Revision

#### One-Page Summary
- **ISA** defines instructions, registers, encoding, and addressing modes.
- **Endianness**: Big-Endian = MSB at lowest address; Little-Endian = LSB at lowest address.
- **Instruction Formats**: 3-addr (compact code, wide instr.), 2-addr (overwrites one src), 1-addr (uses AC), 0-addr (uses hardware Stack).
- **Expanding Opcode**: $n_3 2^{3a} + n_2 2^{2a} + n_1 2^a + n_0 \le 2^N$.
- **Addressing Modes**:
  - Immediate: operand in IR (0 mem)
  - Register Direct: operand in $R$ (0 mem)
  - Direct: $EA = A$ (1 mem)
  - Register Indirect: $EA = R$ (1 mem)
  - Memory Indirect: $EA = M[A]$ or $M[R]$ (2 mem)
  - PC-Relative: $EA = (\text{PC} + L) + \text{off} \times S$ (enables PIC)
  - Base / Indexed: $EA = R_{\text{base}} + \text{off}$ / $A + R_{\text{idx}} \times S$
  - Auto-inc `(R)+` / Auto-dec `-(R)`: stack & array loops.

#### Quick Recall Questions
1. *When is `PC` incremented during instruction execution?*
   $\to$ During the **Fetch** stage, before Decode/Execute.
2. *Why can't Immediate addressing be used for a destination operand?*
   $\to$ A constant inside the read-only instruction stream cannot be overwritten as a storage location.
3. *Which addressing mode naturally implements `*(*p)`?*
   $\to$ Register-based Memory Indirect (`@(R)`).
4. *In a 16-bit ISA with 4-bit register fields, freeing 1 opcode from the 2-address format creates how many 1-address opcodes?*
   $\to$ $2^4 = 16$ opcodes.

---

### J. Mastery Test

- **Time Limit**: 15 Minutes | **Total Marks**: 10 Marks
- **Marking Scheme**: Questions 1–2 (1 mark each, `-1/3` for wrong MCQ); Questions 3–6 (2 marks each, `-2/3` for wrong MCQ, `0` for MSQ/NAT).
- **Mastery Criteria**: Score **$\ge 8 / 10$ (80%)** without consulting notes.

#### Questions
1. **[1 Mark, MCQ]** Which of the following pairs of addressing modes is best suited for implementing `PUSH` and `POP` on a stack that grows toward **higher** memory addresses (with `SP` pointing to the current top element)?
   (A) Pre-increment for `PUSH`, Post-decrement for `POP`
   (B) Post-increment for `PUSH`, Pre-decrement for `POP`
   (C) Pre-decrement for `PUSH`, Post-increment for `POP`
   (D) Post-decrement for `PUSH`, Pre-increment for `POP`

2. **[1 Mark, MCQ]** A 32-bit integer `0x01020304` is stored at byte address `0x100` in a Big-Endian machine. What byte is stored at address `0x102`?
   (A) `0x01`
   (B) `0x02`
   (C) `0x03`
   (D) `0x04`

3. **[2 Marks, NAT]** A processor has 12-bit instructions and 3-bit address fields. It has **5** 2-address instructions and **40** 1-address instructions. What is the maximum number of 0-address instructions it can support?

4. **[2 Marks, NAT]** A 32-bit byte-addressable processor executes fixed 4-byte instructions. An instruction `BNE R1, R2, offset` at `0x2000` must branch to `0x2020`. If `offset` is a signed **word** offset (scaled by 4) relative to the incremented PC, what decimal integer is stored in `offset`?

5. **[2 Marks, MSQ]** Which of the following statements about RISC vs. CISC architectures is/are **FALSE**?
   (A) RISC architectures typically use a Load-Store memory model.
   (B) CISC architectures generally have fixed-length instructions to simplify pipelining.
   (C) RISC architectures rely heavily on microprogrammed control units.
   (D) In a 3-address RISC instruction `ADD R1, R2, R3`, zero data-memory accesses occur.

6. **[2 Marks, NAT]** On a 16-bit byte-addressable CPU with a 16-bit data bus, the 4-byte aligned instruction `MOV (R1)+, @200(R2)` copies a 16-bit word from `M[R1]` (then increments `R1` by 2) into `M[M[200 + R2]]`. How many total memory accesses (reads + writes) are needed to fetch and execute this instruction?

---

#### Mastery Test Answer Key & Solutions
1. **Answer: (A)** — Stack grows toward higher addresses and `SP` points to current top. To `PUSH`, we must first move `SP` to the next free higher slot (`++SP`, **pre-increment**), then write. To `POP`, we read `M[SP]`, then move `SP` down (`SP--`, **post-decrement**).
2. **Answer: (C)** — Big-Endian: `0x100 -> 01`, `0x101 -> 02`, `0x102 -> 03`, `0x103 -> 04`.
3. **Answer: `3456`** — $2^{12} - (5 \times 2^6 + 40 \times 2^3) = 4096 - (320 + 320) = \mathbf{3456}$.
4. **Answer: `7`** — $\text{PC}_{\text{next}} = \text{0x2004}$. Byte diff $= \text{0x2020} - \text{0x2004} = \text{0x1C} = 28$ bytes. Word offset $= 28 / 4 = \mathbf{7}$.
5. **Answer: (B), (C)** — Both (B) and (C) describe properties that are *false* for those architectures (RISC has fixed-length instructions and hardwired control; CISC has variable-length instructions and often microprogrammed control). (A) and (D) are true.
6. **Answer: `5`** — Fetch (4 bytes / 2-byte bus = 2 reads) + Source `M[R1]` (1 read) + Destination pointer `M[200+R2]` (1 read) + Destination write `M[EA_dst]` (1 write; `MOV` does not read the old destination!) $= 2 + 1 + 1 + 1 = \mathbf{5}$.
