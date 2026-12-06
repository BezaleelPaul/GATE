# Computer Networks — Module 2: Network Layer, IPv4, Fragmentation, CIDR, NAT & Routing

## Metadata
- **Syllabus IDs**: `CS-CN-004`, `CS-CN-005`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-009` (Kurose & Ross, *Computer Networking: A Top-Down Approach*)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> **10. Computer Networks:**
> Distance vector and link state routing; IPv4 - Fragmentation, CIDR Notation, Network Address Translation;

### Unique Syllabus IDs
| Syllabus ID | Topic Scope |
|---|---|
| `CS-CN-004` | Network Layer Routing: Distance Vector (Bellman-Ford) & Link State (Dijkstra) |
| `CS-CN-005` | IPv4 Addressing, Subnetting, CIDR, Fragmentation & NAT |

### Prerequisites
- `CS-CN-001` (Layering, Packet Switching, Delay)
- `CS-ALG-009` (Shortest Path Algorithms: Dijkstra & Bellman-Ford)
- `CS-DL-005` (Binary arithmetic, bitmasks, bitwise AND/OR)

### Related CS/DA Topics
- `CS-CN-006` (Transport Layer — TCP/UDP checksums and port numbers interact with NAT; Path MTU discovery avoids IPv4 fragmentation)
- *Note*: Computer Networks is a **CS-only** subject (not in GATE DA).

---

## B. Fundamentals

### 1. Forwarding vs. Routing
The Network Layer has two distinct jobs:
- **Forwarding (Data Plane)**: Local action inside a single router—looking up a packet's destination IP in the **forwarding table** and moving the packet from an input port to the right output port (nanoseconds, hardware).
- **Routing (Control Plane)**: Network-wide process where routers exchange messages to compute the best paths and populate those forwarding tables (milliseconds to seconds, software).

### 2. Why Do We Need IPv4 Addressing & CIDR?
MAC addresses (48-bit) are *flat*—like Aadhaar numbers, they identify *who* you are, not *where* you are. You cannot route packets globally on flat IDs without storing billions of entries in every router.
**IPv4 addresses (32-bit)** are *hierarchical*—like a postal address `(Country/City, Street, House)`:
- The **Network Prefix** identifies the network (subnet).
- The **Host ID** identifies the specific interface inside that network.
Originally, IPv4 used rigid **Classful Addressing** (Class A `/8`, B `/16`, C `/24`), which wasted millions of addresses. **CIDR (Classless Inter-Domain Routing)** lets the boundary between network and host bits sit at *any* bit position `/n`, enabling flexible **subnetting** and **route aggregation (supernetting)**.

### 3. Why IPv4 Fragmentation Exists
Different physical networks have different maximum frame sizes (**MTU — Maximum Transmission Unit**, e.g., Ethernet = $1500\text{ B}$, PPP = $576\text{ B}$). If a router receives a $4000\text{ B}$ IPv4 packet and must forward it onto a link with $\text{MTU} = 1500\text{ B}$, the packet cannot fit in a single frame. The router splits the IPv4 packet into smaller **fragments**; only the **final destination host** reassembles them.

### 4. Why NAT Exists
IPv4 has only $2^{32} \approx 4.29 \times 10^9$ addresses—far fewer than the number of phones, laptops, and IoT devices on Earth. **NAT (Network Address Translation)** allows an entire home or office LAN to use **private IP addresses** internally and share a single (or small pool of) **public IPv4 address(es)** when talking to the Internet.

---

## C. Complete Conceptual Coverage

### 1. Distance Vector Routing (DVR) — Bellman-Ford
- **Core Idea**: Each router $x$ maintains a **distance vector** $D_x = [D_x(y) : y \in V]$ of estimated shortest distances to every destination $y$, and periodically shares its entire vector with **only its direct neighbors**.
- **Bellman-Ford Equation**:
  $$D_x(y) = \min_{v \in N(x)} \left\{ c(x, v) + D_v(y) \right\}$$
  where $N(x)$ is the set of direct neighbors of $x$, and $c(x, v)$ is the link cost from $x$ to $v$.
- **Characteristics**: Distributed, asynchronous, iterative, self-terminating.
- **The Count-to-Infinity Problem**:
  - *Good news travels fast*: When a link cost *decreases* or a new shorter path appears, updates propagate in $O(D)$ rounds (where $D$ is network diameter).
  - *Bad news travels slowly*: When a link *breaks* (cost $\to \infty$) or increases sharply, two neighbors can bounce stale estimates back and forth, incrementing costs toward $\infty$!
  - *Classic Trace*: Suppose $A - B - C$ with $c(A,B) = 1$, $c(B,C) = 1$. Initially $D_B(C) = 1$, $D_A(C) = 2$ (via $B$). Now link $B-C$ breaks ($c(B,C) = \infty$).
    - Round 1: $B$ sees $c(B,C)=\infty$, but $A$ advertised $D_A(C)=2$. So $B$ sets $D_B(C) = c(B,A) + D_A(C) = 1 + 2 = 3$!
    - Round 2: $A$ sees $B$ now has $D_B(C)=3$, so $A$ updates $D_A(C) = 1 + 3 = 4$.
    - Round 3: $B$ updates $D_B(C) = 5$, and so on to $\infty$!
  - **Mitigations**:
    1. **Split Horizon**: Do not advertise a route to $y$ back to the neighbor $v$ from which you learned the route to $y$.
    2. **Poison Reverse**: Advertise $D_x(y) = \infty$ back to the neighbor $v$ that is your next hop to $y$. *(Note: Both Split Horizon and Poison Reverse eliminate **2-node loops**, but **fail on 3+ node loops**!)*
    3. **Defining Infinity**: RIP sets $\infty = 16$ hops (limiting network diameter to 15).
    4. **Triggered Updates & Hold-Down Timers**.

### 2. Link State Routing (LSR) — Dijkstra's Algorithm
- **Core Idea**: Every router discovers its direct neighbors and link costs, packages them into a **Link State Advertisement (LSA)** (with a sequence number and age/TTL), and **floods** it to **all** routers in the network.
- Once every router has the identical complete topology graph $G = (V, E)$, each router $u$ independently runs **Dijkstra's Shortest Path First (SPF)** algorithm to build its shortest-path tree:
  1. Initialize $D(u) = 0$; for $v \in N(u)$, $D(v) = c(u, v)$; for $v \notin N(u)$, $D(v) = \infty$. Set visited $S = \{u\}$.
  2. Loop until $S = V$:
     - Pick $w \notin S$ with minimum $D(w)$. Add $w$ to $S$.
     - For every neighbor $v \notin S$ of $w$: $D(v) \leftarrow \min(D(v),\; D(w) + c(w, v))$.
- **Time Complexity**: $O(V^2)$ with array; $O((V + E)\log V)$ with binary min-heap.
- **DVR vs. LSR Comparison**:

| Feature | Distance Vector (e.g., RIP) | Link State (e.g., OSPF) |
|---|---|---|
| Knowledge per router | Neighbors' distance vectors only | Full network topology graph |
| Messages exchanged | Whole vector to neighbors only | Small LSAs flooded to entire network |
| Convergence speed | Slow (count-to-infinity possible) | Fast ($O(\text{diameter})$ flooding + local SPF) |
| Robustness | Low (one bad router corrupts all tables) | High (each router computes its own tree) |
| Oscillation risk | Count-to-infinity | Route oscillation under load-sensitive metrics |

### 3. IPv4 Header Format (20 Bytes Fixed + 0–40 Bytes Options)
```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Version|  HLEN |Type of Service|          Total Length         |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         Identification        |Flags|      Fragment Offset    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Time to Live |    Protocol   |         Header Checksum       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                       Source IP Address                       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Destination IP Address                     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (if HLEN > 5)                      |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```
**Key Fields for GATE:**
- **HLEN (4 bits)**: Header length in **4-byte (32-bit) words**. Minimum = `5` ($5 \times 4 = 20\text{ B}$); Maximum = `15` ($15 \times 4 = 60\text{ B}$).
- **Total Length (16 bits)**: Entire IPv4 packet length (header + payload) in **bytes** (max $65535\text{ B}$).
- **Identification (16 bits)**: Same ID is copied into all fragments belonging to the same original packet.
- **Flags (3 bits)**: `[Bit 0: Reserved=0 | Bit 1: DF (Don't Fragment) | Bit 2: MF (More Fragments)]`.
  - If `DF = 1` and packet $> \text{MTU}$, router drops the packet and sends an **ICMP "Fragmentation Needed"** error.
  - `MF = 1` on every fragment *except* the last fragment (`MF = 0`).
- **Fragment Offset (13 bits)**: Offset of this fragment's payload relative to the original payload, measured in **8-byte (64-bit) units**.
- **TTL (8 bits)**: Decremented by 1 at each router; if TTL reaches 0, packet is dropped and **ICMP Time Exceeded** is sent.
- **Protocol (8 bits)**: Upper-layer protocol (`1` = ICMP, `6` = TCP, `17` = UDP).
- **Header Checksum (16 bits)**: 1's complement sum of the **IPv4 header only** (NOT payload). Must be **recomputed at every router** because TTL changes!

### 4. IPv4 Fragmentation Rules
1. Every fragment gets a copy of the IPv4 header (typically $20\text{ B}$, though options may or may not be copied depending on option type).
2. Because Fragment Offset is in **8-byte units**, the payload size of **every non-last fragment MUST be a multiple of 8 bytes**.
3. If an already-fragmented packet hits a smaller MTU downstream, it is **further fragmented**, preserving the original `Identification` and adjusting `Fragment Offset` relative to the original packet.
4. Only the **last** fragment of the original packet has `MF = 0`. If a middle fragment (`MF = 1`) is split into sub-fragments, **all** resulting sub-fragments keep `MF = 1`!

### 5. Classful Addressing vs. CIDR, Subnetting & Supernetting
- **Classful Ranges (First Octet)**:
  - Class A: `0xxxxxxx` (`0–127`, default `/8`)
  - Class B: `10xxxxxx` (`128–191`, default `/16`)
  - Class C: `110xxxxx` (`192–223`, default `/24`)
  - Class D: `1110xxxx` (`224–239`, Multicast)
  - Class E: `1111xxxx` (`240–255`, Experimental)
  - Special: `127.0.0.0/8` = Loopback, `0.0.0.0/32` = This host, `255.255.255.255` = Limited broadcast.
- **CIDR (`a.b.c.d/n`)**:
  - Network mask has $n$ leading `1`s followed by $32-n$ `0`s.
  - Total addresses in block = $2^{32-n}$.
  - Usable host addresses = $2^{32-n} - 2$ (excluding **Network Address** with all host bits `0` and **Directed Broadcast Address** with all host bits `1`).
- **Route Aggregation (Supernetting) Rules**:
  $K$ CIDR blocks can be merged into a single supernet if and only if:
  1. $K = 2^m$ (a power of 2).
  2. All blocks are **contiguous** (no gaps).
  3. All blocks have the **same prefix length** $/n$.
  4. The starting address of the first block is **divisible by the total supernet size** (i.e., the last $32 - (n - m)$ bits of the first address are all `0`).
- **Longest Prefix Match (LPM)**:
  When a router's forwarding table has multiple entries matching a destination IP (e.g., `10.1.0.0/16` and `10.1.2.0/24` both match `10.1.2.5`), the router **always** chooses the matching prefix with the **longest mask** (`/24` > `/16`). Default route `0.0.0.0/0` has prefix length `0` (matches everything if nothing else does).

### 6. Network Address Translation (NAT)
- **RFC 1918 Private IPv4 Ranges** (never routed on the public Internet):
  - `10.0.0.0/8` (`10.0.0.0 – 10.255.255.255`)
  - `172.16.0.0/12` (`172.16.0.0 – 172.31.255.255`)
  - `192.168.0.0/16` (`192.168.0.0 – 192.168.255.255`)
- **NAPT / PAT (Port Address Translation)**:
  - Outbound packet `(SrcIP=192.168.1.5, SrcPort=4000)` → NAT router assigns a free external port (e.g., `50001`), stores `(192.168.1.5, 4000) ↔ (203.0.113.1, 50001)` in the NAT table, rewrites `SrcIP` and `SrcPort`, and **recomputes both IPv4 Header Checksum and TCP/UDP Checksum**.
  - Inbound reply to `(203.0.113.1, 50001)` → NAT looks up `50001`, rewrites `DstIP` and `DstPort` back to `(192.168.1.5, 4000)`, recomputes checksums, and forwards to the LAN.

---

## D. Mathematical Treatment

### 1. Fragmentation Formulas
Given original IPv4 packet with header length $H$ (bytes), total length $L_{\text{total}}$ (bytes), and link $\text{MTU}$ (bytes):
- Original payload: $P = L_{\text{total}} - H$.
- Maximum payload per fragment (must be a multiple of 8):
  $$P_{\max} = \left\lfloor \frac{\text{MTU} - H}{8} \right\rfloor \times 8$$
- Number of fragments generated:
  $$N_{\text{frag}} = \left\lceil \frac{P}{P_{\max}} \right\rceil$$
- For fragment $i \in \{0, 1, \dots, N_{\text{frag}}-1\}$ (0-indexed):
  - $\text{Payload}_i = \begin{cases} P_{\max} & i < N_{\text{frag}} - 1 \\ P - (N_{\text{frag}} - 1) P_{\max} & i = N_{\text{frag}} - 1 \end{cases}$
  - $\text{TotalLen}_i = H + \text{Payload}_i$
  - $\text{Offset}_i = \frac{i \cdot P_{\max}}{8}$
  - $\text{MF}_i = \begin{cases} 1 & i < N_{\text{frag}} - 1 \\ 0 & i = N_{\text{frag}} - 1 \end{cases}$

### 2. CIDR Subnetting Formulas
- Given a block `/n` and $s$ bits borrowed for subnetting (new prefix `/(n+s)`):
  - Number of subnets created = $2^s$.
  - Total IPs per subnet = $2^{32 - (n + s)}$.
  - Usable hosts per subnet = $2^{32 - (n + s)} - 2$ (for $n+s \le 30$).
- To accommodate $h$ usable hosts in a subnet, we need host bits $b$ such that:
  $$2^b - 2 \ge h \implies b = \lceil \log_2(h + 2) \rceil \implies \text{Prefix} = /(32 - b)$$

### 3. Common Mistakes
- **Fragmentation**: Dividing $(\text{MTU} - H)$ without rounding down to a multiple of 8 (e.g., for $\text{MTU}=1000, H=20$, $1000-20 = 980$, which is **not** divisible by 8! $P_{\max} = \lfloor 980/8 \rfloor \times 8 = 122 \times 8 = \mathbf{976\text{ B}}$).
- **Fragment Offset**: Expressing offset in bytes instead of 8-byte units.
- **VLSM**: Allocating small subnets *before* large subnets, causing alignment fragmentation where a large subnet cannot fit contiguously. **Always allocate largest-to-smallest!**

---

## E. Worked Examples

### Example 1 (Beginner): IPv4 Fragmentation
An IPv4 packet of Total Length $4000\text{ bytes}$ ($H = 20\text{ B}$) traverses a link with $\text{MTU} = 1500\text{ bytes}$. Find the Total Length, Payload, `MF` flag, and Fragment Offset of each fragment.

**Solution:**
- Original payload $P = 4000 - 20 = 3980\text{ B}$.
- $P_{\max} = \lfloor (1500 - 20) / 8 \rfloor \times 8 = \lfloor 1480 / 8 \rfloor \times 8 = 185 \times 8 = 1480\text{ B}$.
- Number of fragments $= \lceil 3980 / 1480 \rceil = 3$:
  - **Frag 1**: Payload $= 1480\text{ B}$, TotalLen $= 1500\text{ B}$, `MF = 1`, Offset $= 0 / 8 = \mathbf{0}$.
  - **Frag 2**: Payload $= 1480\text{ B}$, TotalLen $= 1500\text{ B}$, `MF = 1`, Offset $= 1480 / 8 = \mathbf{185}$.
  - **Frag 3**: Payload $= 3980 - 2960 = 1020\text{ B}$, TotalLen $= 1040\text{ B}$, `MF = 0`, Offset $= 2960 / 8 = \mathbf{370}$.

---

### Example 2 (Intermediate): VLSM Subnetting
An organization is assigned `192.168.10.0/24`. Allocate subnets for:
- Subnet A: $100$ hosts
- Subnet B: $50$ hosts
- Subnet C: $20$ hosts

**Solution** (largest to smallest):
1. **Subnet A** ($100$ hosts): $2^b - 2 \ge 100 \implies b = 7$ ($128$ IPs, `/25`).
   - Block: **`192.168.10.0/25`** (Network: `.0`, Usable: `.1–.126`, Broadcast: `.127`).
2. **Subnet B** ($50$ hosts): $2^b - 2 \ge 50 \implies b = 6$ ($64$ IPs, `/26`).
   - Next aligned block: **`192.168.10.128/26`** (Network: `.128`, Usable: `.129–.190`, Broadcast: `.191`).
3. **Subnet C** ($20$ hosts): $2^b - 2 \ge 20 \implies b = 5$ ($32$ IPs, `/27`).
   - Next aligned block: **`192.168.10.192/27`** (Network: `.192`, Usable: `.193–.222`, Broadcast: `.223`).
Remaining unused: `192.168.10.224/27` ($32$ IPs).

---

### Example 3 (GATE-Level): Dijkstra's Link State Trace
Find the shortest paths from router `A` using Dijkstra's algorithm on the undirected weighted graph:
Edges: `(A,B)=2`, `(A,C)=5`, `(B,C)=1`, `(B,D)=4`, `(C,D)=2`, `(C,E)=6`, `(D,E)=1`.

**Solution:**
| Step | Visited $S$ | $D(B)$ | $D(C)$ | $D(D)$ | $D(E)$ | Next Min |
|---|---|---|---|---|---|---|
| Init | `{A}` | `2, A` | `5, A` | `∞` | `∞` | `B (2)` |
| 1 | `{A, B}` | — | `min(5, 2+1)=3, B` | `2+4=6, B` | `∞` | `C (3)` |
| 2 | `{A, B, C}` | — | — | `min(6, 3+2)=5, C` | `3+6=9, C` | `D (5)` |
| 3 | `{A, B, C, D}` | — | — | — | `min(9, 5+1)=6, D` | `E (6)` |
| 4 | `{A, B, C, D, E}` | — | — | — | — | Done |

Shortest distances from `A`: $B=2$, $C=3$ (via $B$), $D=5$ (via $B \to C$), $E=6$ (via $B \to C \to D$).

---

### Example 4 (Tricky): Longest Prefix Match (LPM)
A router has the following forwarding table:
1. `128.96.170.0/23` → Interface 0
2. `128.96.171.0/24` → Interface 1
3. `128.96.171.128/25` → Interface 2
4. `0.0.0.0/0` → Interface 3

Where is a packet destined for `128.96.171.130` forwarded?

**Solution:**
- `128.96.170.0/23` covers `128.96.170.0 – 128.96.171.255` → **Matches** (prefix len 23).
- `128.96.171.0/24` covers `128.96.171.0 – 128.96.171.255` → **Matches** (prefix len 24).
- `128.96.171.128/25` covers `128.96.171.128 – 128.96.171.255` → **Matches** (prefix len 25).
- `0.0.0.0/0` → **Matches** (prefix len 0).
Longest prefix is `/25`, so it goes to **Interface 2**.

---

## F. GATE Problem-Solving

### Common Patterns & Recognition
1. **Two-Stage Fragmentation**: Packet passes through Router 1 ($\text{MTU}_1$) and then Router 2 ($\text{MTU}_2 < \text{MTU}_1$). Watch out for `MF` flag preservation on sub-fragments of non-last fragments!
2. **CIDR Aggregation**: Given 4 `/24` networks, check if they align on a `/22` boundary (3rd octet must be divisible by $4$!).
3. **DVR Count-to-Infinity**: Asked conceptually about Split Horizon / Poison Reverse failing on 3+ node cycles, or asked to trace $k$ rounds of Bellman-Ford.

### Traps & Time-Saving Shortcuts
- **Trap 1**: `HLEN` is in **4-byte** units, `Fragment Offset` is in **8-byte** units, `Total Length` is in **1-byte** units. Memorize: **4 – 8 – 1**.
- **Trap 2**: When checking if an IP is a usable host address, convert *only the interesting octet* to binary. Never convert all 32 bits!
- **Shortcut (CIDR Block Size)**: For `/n` where $24 \le n \le 32$, block size in the 4th octet is $2^{32-n}$. For $16 \le n < 24$, block size in the 3rd octet is $2^{24-n}$.

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — NAT, 2 Marks]
An IPv4 packet of Total Length $2420\text{ bytes}$ (with a $20\text{ byte}$ header) travels through Router 1 onto a link with $\text{MTU} = 1000\text{ bytes}$, and then through Router 2 onto a link with $\text{MTU} = 500\text{ bytes}$. How many fragments arrive at the final destination?

<details>
<summary>Solution</summary>

- Original payload = $2420 - 20 = 2400\text{ B}$.
- **Hop 1 ($\text{MTU} = 1000$)**: $P_{\max,1} = \lfloor (1000 - 20)/8 \rfloor \times 8 = \lfloor 980/8 \rfloor \times 8 = 122 \times 8 = 976\text{ B}$.
  - Fragments leaving Router 1: `976 B` (Off=0, MF=1), `976 B` (Off=122, MF=1), `448 B` (Off=244, MF=0).
- **Hop 2 ($\text{MTU} = 500$)**: $P_{\max,2} = \lfloor (500 - 20)/8 \rfloor \times 8 = 60 \times 8 = 480\text{ B}$.
  - `976 B` splits into: `480 B` (Off=0, MF=1), `480 B` (Off=60, MF=1), `16 B` (Off=120, MF=1) → **3 fragments**.
  - Second `976 B` splits into: `480 B` (Off=122, MF=1), `480 B` (Off=182, MF=1), `16 B` (Off=242, MF=1) → **3 fragments**.
  - `448 B` fits in $480\text{ B}$ → **1 fragment** (Off=244, MF=0).
- Total fragments arriving at destination = $3 + 3 + 1 = \mathbf{7}$.
</details>

### Q2. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Which of the following sets of CIDR blocks can be aggregated into a single `/22` supernet?
- (A) `200.10.22.0/24`, `200.10.23.0/24`, `200.10.24.0/24`, `200.10.25.0/24`
- (B) `200.10.24.0/24`, `200.10.25.0/24`, `200.10.26.0/24`, `200.10.27.0/24`
- (C) `200.10.24.0/24`, `200.10.25.0/24`, `200.10.26.0/24`
- (D) `200.10.24.0/24`, `200.10.25.0/24`, `200.10.26.0/24`, `200.10.28.0/24`

<details>
<summary>Solution</summary>

- A `/22` supernet merges $2^{24-22} = 4$ contiguous `/24` blocks whose starting 3rd octet is divisible by $4$.
- (A) starts at `22` ($22 \bmod 4 = 2 \ne 0$) → Wrong.
- (B) starts at `24` ($24 \bmod 4 = 0$) and has contiguous `24, 25, 26, 27` → **`200.10.24.0/22`**.
- (C) only 3 blocks (not a power of 2).
- (D) non-contiguous (`27` is missing).
- **Correct Answer: (B)**.
</details>

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following statements about Distance Vector Routing (DVR) and Link State Routing (LSR) are **TRUE**?
- (A) Poison Reverse completely prevents count-to-infinity in any arbitrary network topology.
- (B) In LSR, each router computes shortest paths locally using Dijkstra's algorithm on the full topology graph.
- (C) In DVR, routers periodically exchange their entire routing/distance vectors only with direct neighbors.
- (D) An IPv4 router must recompute the IPv4 header checksum at every hop because the TTL field is decremented.

<details>
<summary>Solution</summary>

- (A) **False**: Poison Reverse prevents 2-node loops, NOT 3+ node loops.
- (B) **True**.
- (C) **True**.
- (D) **True**.
- **Correct Answers: (B), (C), (D)**.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q31` | CS 2024 | MSQ (1M) | NAT IP Header Field Modifications | `A;C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q58` | CS 2024 | NAT (2M) | IP Router Forwarding Table & Longest Prefix Match | `40 to 40` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q65` | CS 2024 | NAT (2M) | IPv4 Fragmentation Across Two MTU Links | `6 to 6` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2026-Q56` | CS 2026 | MSQ (2M) | CIDR Supernetting & Aligned Block Allocation | `A;B;C` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **IPv4 Header**: 20–60B. `HLEN` in 4B words, `Offset` in 8B units, `TotalLen` in 1B units. Checksum covers header only (recomputed per hop).
- **Fragmentation**: $P_{\max} = \lfloor (\text{MTU} - H)/8 \rfloor \times 8$. Last fragment has `MF = 0`; all others have `MF = 1`.
- **CIDR**: `a.b.c.d/n` has $2^{32-n}$ IPs, $2^{32-n}-2$ usable hosts. LPM chooses largest `/n`.
- **Private IPs**: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`.
- **DVR (Bellman-Ford)**: Neighbor-only exchange, count-to-infinity on bad news; Split Horizon / Poison Reverse fix 2-node loops only.
- **LSR (Dijkstra)**: Flood LSAs globally, local SPF in $O(E \log V)$ / $O(V^2)$.

### Quick Recall Questions
1. *Where are IPv4 fragments reassembled?* → Only at the final destination host.
2. *How many usable host IPs are in a `/28` subnet?* → $2^4 - 2 = 14$.
3. *Does NAT modify TCP/UDP port numbers?* → Yes (in NAPT/PAT), and it must update both IP and TCP/UDP checksums.

---

## J. Mastery Test (Time: 15 Minutes | Total: 8 Marks | Negative Marking: -1/3 for 1M MCQ, -2/3 for 2M MCQ, 0 for NAT/MSQ)

1. **(2 Marks, NAT)** An IPv4 packet with $1800\text{ bytes}$ of payload and a $20\text{ byte}$ header is sent over a link with $\text{MTU} = 600\text{ bytes}$. What is the **Fragment Offset** (in 8-byte units) of the **last** fragment?

2. **(2 Marks, MCQ)** A router receives a packet for `172.16.25.130`. Its routing table has:
   - `172.16.0.0/16` → Eth0
   - `172.16.24.0/22` → Eth1
   - `172.16.25.0/25` → Eth2
   - `172.16.25.128/26` → Eth3
   Which interface is selected?
   (A) Eth0 (B) Eth1 (C) Eth2 (D) Eth3

3. **(2 Marks, NAT)** An ISP allocates `198.51.100.0/24`. You must create 6 equal-sized subnets with the maximum possible number of hosts per subnet. How many **usable host addresses** will each subnet have?

4. **(2 Marks, MSQ)** Which of the following statements about IPv4 and Routing are **TRUE**?
   (A) If `DF = 1` and packet size exceeds MTU, the router drops the packet.
   (B) In a 3-node cycle `A-B-C-A`, Poison Reverse guarantees no count-to-infinity when link `B-C` fails.
   (C) A `/30` subnet has 2 usable host addresses.
   (D) Link State Routing requires flooding LSAs to all routers in the area/network.

<details>
<summary>Mastery Test Answer Key & Solutions</summary>

1. **216**: $P_{\max} = \lfloor (600 - 20)/8 \rfloor \times 8 = \lfloor 580/8 \rfloor \times 8 = 72 \times 8 = 576\text{ B}$.
   - Frag 1: 576B (Off=0), Frag 2: 576B (Off=72), Frag 3: 576B (Off=144), Frag 4 (last): $1800 - 3(576) = 72\text{ B}$, Offset $= 1728 / 8 = \mathbf{216}$.
2. **(D) Eth3**: `172.16.25.128/26` covers `.128–.191`, which matches `.130` and has the longest prefix (`/26`). (`Eth2` covers `.0–.127`, so it doesn't even match `.130`!)
3. **30**: To get at least 6 equal subnets, we must borrow $s = \lceil \log_2 6 \rceil = 3$ bits (creating $2^3 = 8$ subnets of `/27`). Each `/27` has $2^5 - 2 = \mathbf{30}$ usable hosts.
4. **(A), (C), (D)**: (B) is false—Poison Reverse fails on 3+ node cycles.

**Mastery Criteria**: Score $\ge 6.5 / 8$ ($\ge 80\%$) without notes before moving to Module 3.
</details>
