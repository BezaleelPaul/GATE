# Computer Networks — Module 1: Layering, Switching, Performance Metrics & Data Link Layer

## Metadata
- **Syllabus IDs**: `CS-CN-001`, `CS-CN-002`, `CS-CN-003`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-009` (Kurose & Ross, *Computer Networking: A Top-Down Approach*)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> **10. Computer Networks:**
> Principles of Layering; Basics of switching (circuit, packet and virtual circuit) and performance metrics; Data link layer: error detection, Medium Access Control, Ethernet;

### Unique Syllabus IDs
| Syllabus ID | Topic Scope |
|---|---|
| `CS-CN-001` | Layering (OSI/TCP-IP), Switching & Network Performance Metrics (Delay, Throughput) |
| `CS-CN-002` | Data Link Layer: Framing, Error Detection (CRC), Flow Control (Stop-Wait, GBN, SR) |
| `CS-CN-003` | MAC Protocols (ALOHA, CSMA/CD) & Ethernet |

### Prerequisites
- Basic Digital Logic (XOR, modulo-2 arithmetic, binary representation)
- Elementary Probability (independent trials, geometric expectation $E[X] = 1/p$)

### Related CS/DA Topics
- `CS-CN-004`, `CS-CN-005` (Network Layer — depends on framing, MAC addressing, and packet switching concepts)
- `CS-CN-006` (Transport Layer — TCP sliding window and congestion control generalize DLL ARQ and flow control)
- *Note*: Computer Networks is a **CS-only** subject (not in GATE DA).

---

## B. Fundamentals

### 1. Why Layering?
Suppose you want to send a web request from a browser on your laptop over Wi-Fi, through fiber-optic ISP routers, to a server in another country. Writing one monolithic program that handles HTML formatting, reliable byte delivery, global IP routing, Wi-Fi radio modulation, and fiber laser pulses all at once would be impossible to maintain or evolve.

**Layering** solves this via **separation of concerns**:
- Each layer solves one well-defined problem using services provided by the layer immediately below it, and offers services to the layer immediately above it.
- **Protocol**: Horizontal rules between peer entities at the *same* layer on different machines (e.g., HTTP between browser and web server, TCP between two OS kernels).
- **Service / Interface (SAP)**: Vertical contract between adjacent layers on the *same* machine (e.g., Socket API between Application and Transport layers).

### 2. Encapsulation & Protocol Data Units (PDUs)
As application data travels down the protocol stack on the sender, each layer wraps the data from above with its own **header** (and sometimes a **trailer** at the Data Link Layer). This is **encapsulation**. The receiver performs **decapsulation** in reverse order.

```
Application Layer  : [        Message        ]
Transport Layer    : [TH |     Message       ]             --> Segment (TCP) / Datagram (UDP)
Network Layer      : [NH | TH |   Message    ]             --> Packet / Datagram (IP)
Data Link Layer    : [LH | NH | TH | Message | LT]         --> Frame (Ethernet)
Physical Layer     : 101100101011101010010101...           --> Bits / Signals
```

### 3. Switching: How Networks Share Wires
- **Circuit Switching**: Reserves a dedicated end-to-end physical path (or fixed time/frequency slice) *before* data flows. Three phases: **Connection Setup → Data Transfer → Teardown**. Analogy: an old landline telephone call. Zero queueing delay once connected, but idle periods waste reserved bandwidth.
- **Packet Switching**: Breaks data into small chunks (**packets**). Each packet carries destination metadata and travels independently across shared links using **Store-and-Forward** (a router must receive the *entire* packet before forwarding it onto the next link). Analogy: postal mail. Enables **statistical multiplexing** (many users share one link on demand), at the cost of variable **queueing delay** and possible **packet loss** when buffers overflow.
- **Virtual Circuit (VC) Switching**: A hybrid inside packet switching (e.g., ATM, Frame Relay, MPLS). A path is chosen during a signaling/setup phase, and routers store a small **VC table** mapping `(incoming port, incoming VCI) → (outgoing port, outgoing VCI)`. Packets carry a short **Virtual Circuit Identifier (VCI)** rather than a full global address, ensuring in-order delivery along a fixed path while still sharing link bandwidth statistically.

### 4. Why Error Detection & MAC Exist
- **Physical wires and wireless channels are noisy**: Cosmic rays, thermal noise, and interference flip bits. The Data Link Layer (DLL) groups bits into **frames** and appends redundant check bits (e.g., **CRC**) so the receiver can detect corruption.
- **Shared broadcast media**: When multiple stations share a single wire (classic Ethernet bus) or radio channel (Wi-Fi), simultaneous transmissions collide and destroy each other. **Medium Access Control (MAC)** protocols (ALOHA, CSMA/CD) coordinate *who speaks when*.

---

## C. Complete Conceptual Coverage

### 1. OSI 7-Layer Model vs. TCP/IP Model

| OSI Layer | TCP/IP Layer | Core Responsibilities | Typical Devices / Protocols |
|---|---|---|---|
| 7. Application | Application | User-facing network services | HTTP, DNS, SMTP, FTP |
| 6. Presentation | *(in Application)* | Encryption, compression, data encoding (TLS/ASCII) | TLS/SSL, JPEG |
| 5. Session | *(in Application)* | Dialog control, synchronization checkpoints | RPC, NetBIOS |
| 4. Transport | Transport | Process-to-process delivery, ports, reliability, flow/congestion control | TCP, UDP |
| 3. Network | Internet | Host-to-host logical addressing, routing, forwarding | IPv4/IPv6, ICMP, **Router** |
| 2. Data Link | Link / Network Access | Hop-to-hop framing, MAC addressing, error detection, flow control | Ethernet, Wi-Fi, **Switch / Bridge** |
| 1. Physical | Physical | Raw bit transmission over medium (voltages, frequencies, encoding) | Manchester, NRZ, **Hub / Repeater** |

**Device Layering Rule (High-Yield GATE Concept):**
- **Repeater / Hub (L1)**: Amplifies/broadcasts electrical signals to all ports; **single collision domain, single broadcast domain**.
- **Bridge / L2 Switch (L2)**: Learns MAC addresses, forwards frames selectively per port; **each port is a separate collision domain**, all ports share **one broadcast domain**.
- **Router (L3)**: Routes packets using IP addresses; **each interface is a separate broadcast domain** (and separate collision domain).

### 2. Switching Comparison

| Property | Circuit Switching | Datagram Packet Switching | Virtual Circuit Packet Switching |
|---|---|---|---|
| Dedicated physical path? | Yes (FDM or TDM) | No | No (bandwidth shared statistically) |
| Setup phase required? | Yes | No | Yes (assigns VCIs) |
| Per-flow state in routers? | Yes (circuit reservation) | No (stateless per packet) | Yes (VC translation table) |
| Packet ordering | In-order | May arrive out-of-order | In-order |
| Header overhead | None during data phase | High (full src/dst IP) | Low (short VCI) |
| Queueing delay | None (after setup) | Yes (variable) | Yes (variable) |

### 3. Framing Methods (Data Link Layer)
1. **Character Count**: Header specifies byte count. Fatal flaw: if the count field is corrupted, synchronization is lost for all subsequent frames.
2. **Byte Stuffing (Character Stuffing)**: Special `FLAG` byte marks start/end. Any `FLAG` or `ESC` byte inside the payload is prefixed with an `ESC` byte.
3. **Bit Stuffing**: Flag pattern is `01111110` (six consecutive `1`s). Whenever the sender sees **five consecutive `1`s** in the payload, it automatically inserts a **`0`** bit. The receiver removes any `0` immediately following five `1`s.
   - *Example*: Payload `01111101111110` → stuffed: `011111`**`0`**`011111`**`0`**`10`.
4. **Physical Layer Coding Violations**: Used in Manchester/4B5B where unused signal transitions mark frame boundaries.

### 4. Error Detection: Parity, Checksum, Hamming Distance, CRC
- **Hamming Distance ($d(x, y)$)**: Number of bit positions in which two codewords $x$ and $y$ differ.
- **Minimum Hamming Distance ($d_{\min}$)** of a code: Minimum Hamming distance between any two *valid* codewords.
  - To **detect** up to $t$ bit errors: $d_{\min} \ge t + 1$.
  - To **correct** up to $t$ bit errors: $d_{\min} \ge 2t + 1$.
- **CRC (Cyclic Redundancy Check)**:
  - Treat a $k$-bit message $M$ as a degree-$(k-1)$ polynomial $M(x)$ over $\mathbb{F}_2$ (addition and subtraction are both **XOR**, with no carry/borrow).
  - Sender and receiver agree on a **generator polynomial** $G(x)$ of degree $r$ (which has $r+1$ bits, with MSB = 1 and LSB = 1).
  - **Algorithm**:
    1. Append $r$ zero bits to $M$ (forming $x^r M(x)$).
    2. Divide $x^r M(x)$ by $G(x)$ using modulo-2 (XOR) division to get the $r$-bit remainder $R(x)$.
    3. Transmit $T(x) = x^r M(x) \oplus R(x)$ (which is simply $M$ followed by $R$).
    4. Receiver divides received $T'(x)$ by $G(x)$. If remainder $\ne 0$, an error is detected!
  - **Error Detection Capabilities of $G(x)$** (assuming $G(x)$ has $\ge 2$ terms, i.e., $x^0 = 1$ term is present):
    - **All single-bit errors**: $E(x) = x^i$ is never divisible by $G(x)$ if $G(x)$ has $\ge 2$ non-zero terms.
    - **All double-bit errors**: $E(x) = x^i(x^{j-i} + 1)$ is detected as long as $G(x)$ does not divide $x^k + 1$ for any $k \le \text{frame length} - 1$.
    - **All odd numbers of bit errors**: Detected if and only if $(x + 1)$ divides $G(x)$ (equivalently, $G(x)$ has an **even** number of non-zero terms, so $G(1) = 0 \pmod 2$).
    - **All burst errors of length $\le r$** (where $r = \deg(G)$): Always detected! (A burst of length $b$ is $x^i B(x)$ where $\deg(B) \le b-1 < r = \deg(G)$.)

### 5. Flow Control & Reliable Delivery (ARQ Protocols)
Let $k$ be the number of bits in the sequence number field (so $2^k$ distinct sequence numbers: $0, 1, \dots, 2^k-1$).

1. **Stop-and-Wait ARQ**:
   - Sender transmits 1 frame, waits for ACK before sending next.
   - Sequence numbers needed: $0$ and $1$ ($k = 1$ bit) to distinguish a new frame from a duplicate retransmission when an ACK is lost.
   - Sender window $W_s = 1$, Receiver window $W_r = 1$.

2. **Go-Back-N (GBN) ARQ**:
   - Sender can have up to $W_s$ unacknowledged frames in flight (pipelining).
   - Receiver accepts **only in-order** frames ($W_r = 1$); out-of-order frames are discarded and receiver re-sends ACK for the last in-order frame (**cumulative ACK**).
   - On timeout for the oldest unacked frame, sender **goes back and retransmits all frames** from that frame onward.
   - **Window Size Constraint**: $W_s \le 2^k - 1$.
     - *Proof of why $W_s = 2^k$ fails*: Suppose $k=2$ ($0,1,2,3$) and $W_s = 4$. Sender sends $0,1,2,3$. Receiver gets all 4, advances its expected seq# to $0$, and sends ACKs. All 4 ACKs are lost. Sender times out and retransmits $0$. Receiver thinks this retransmitted $0$ is the *new* frame $0$! With $W_s \le 2^k - 1 = 3$, sender sends $0,1,2$; receiver expects $3$; if ACKs are lost and sender retransmits $0$, receiver knows $0 \ne 3$ and discards it as a duplicate.

3. **Selective Repeat (SR) ARQ**:
   - Receiver buffers out-of-order frames within its window ($W_r > 1$) and sends **individual ACKs** (and optionally NAKs). Sender only retransmits frames that time out or receive a NAK.
   - **Window Size Constraint**: $W_s + W_r \le 2^k$. For symmetric windows ($W_s = W_r$), $W_s = W_r \le 2^{k-1}$.
     - *Proof of why $W_s = W_r > 2^{k-1}$ fails*: Suppose $k=2$ ($0,1,2,3$), $W_s = W_r = 3$. Sender sends $0,1,2$. Receiver gets all 3 and advances its window to $\{3, 0, 1\}$. All ACKs are lost. Sender times out and retransmits $0$. Since $0 \in \{3, 0, 1\}$, receiver cannot distinguish the old $0$ from a new $0$! With $W_s = W_r = 2^{k-1} = 2$, receiver's new window is $\{2, 3\}$, which is disjoint from $\{0, 1\}$.

### 6. Medium Access Control (MAC) & Ethernet
- **Random Access Protocols**:
  - **Pure ALOHA**: Transmit whenever ready. Collision occurs if another station transmits during $[t_0 - T_t, t_0 + T_t]$ (vulnerable time = $2T_t$).
  - **Slotted ALOHA**: Time divided into slots of size $T_t$; transmit only at slot boundaries. Vulnerable time = $T_t$.
  - **CSMA (Carrier Sense Multiple Access)**: Listen before transmitting.
    - *1-persistent*: Sense channel; if busy, keep sensing; as soon as idle, transmit with probability 1. (Causes collisions if $\ge 2$ stations were waiting.)
    - *Non-persistent*: If busy, wait a random backoff time before sensing again. (Lower collision rate, higher delay.)
    - *$p$-persistent*: Used in slotted channels; if idle, transmit with probability $p$, defer to next slot with probability $1-p$.
- **CSMA/CD (Collision Detection — IEEE 802.3 Ethernet)**:
  - Listen *while* transmitting. If a collision is detected, abort immediately, send a **32-bit (or 48-bit) Jam Signal**, and run **Binary Exponential Backoff (BEB)**:
    - After $c$ collisions for the same frame, pick $K \in \{0, 1, \dots, 2^{\min(c, 10)} - 1\}$ uniformly at random, wait $K \times \text{slot time}$ (where $1\text{ slot time} = 2T_p = 51.2\,\mu\text{s} = 512\text{ bit-times}$ at 10 Mbps). Give up after $c = 16$ collisions.
  - **Crucial Condition**: To guarantee the sender detects a collision *before* finishing transmission, we MUST have:
    $$T_t \ge 2 T_p \implies L_{\min} \ge 2 \times R \times T_p = 2 \times R \times \frac{d}{v}$$
    Why $2 T_p$? Worst-case: Station A at one end starts transmitting at $t=0$. Signal reaches Station B at the far end at $t = T_p - \epsilon$. Station B starts transmitting just before hearing A, causing a collision. The collision wave travels back to A, reaching A at $t = 2T_p$. A must still be transmitting at $t = 2T_p$ to notice!

- **IEEE 802.3 Classic Ethernet Frame Format**:
  ```
  +----------+-----+----------+----------+------+---------------+-----+
  | Preamble | SFD | Dest MAC | Src MAC  | Type |    Payload    | FCS |
  |  7 B     | 1 B |   6 B    |   6 B    | 2 B  |  46 - 1500 B  | 4 B |
  +----------+-----+----------+----------+------+---------------+-----+
  |<----------- Not counted in 64-1518 B frame size ----------->|
  ```
  - **Minimum Frame Size** (Dest MAC to FCS): $6 + 6 + 2 + 46 + 4 = 64\text{ bytes} = 512\text{ bits}$.
  - **Maximum Frame Size**: $6 + 6 + 2 + 1500 + 4 = 1518\text{ bytes}$ (MTU = 1500 bytes).
  - **MAC Address**: 48 bits (6 bytes, written in hex e.g. `AA:BB:CC:DD:EE:FF`). First 24 bits = OUI (manufacturer). Least significant bit of the *first* byte: `0` = Unicast, `1` = Multicast. `FF:FF:FF:FF:FF:FF` = Broadcast.
  - **Encoding**: Classic 10 Mbps Ethernet uses **Manchester Encoding** (every bit has a mid-bit transition: `0` = high-to-low, `1` = low-to-high, requiring $20\text{ Mbaud}$ signaling rate for $10\text{ Mbps}$).

---

## D. Mathematical Treatment

### 1. Network Delays & End-to-End Latency
For a packet of size $L$ bits on a link of bandwidth (transmission rate) $R$ bps, physical distance $d$ meters, and signal propagation speed $v$ m/s:
- **Transmission Delay**: $T_t = \frac{L}{R}$ (time to push all $L$ bits onto the wire).
- **Propagation Delay**: $T_p = \frac{d}{v}$ (time for 1 bit to travel from sender to receiver; typically $v \approx 2 \times 10^8\text{ m/s}$ in copper/fiber).
- **Nodal Delay**: $d_{\text{nodal}} = d_{\text{proc}} + d_{\text{queue}} + T_t + T_p$.

**End-to-End Delay over $H$ hops (with $H-1$ routers), assuming $d_{\text{proc}} = d_{\text{queue}} = 0$:**
- **Single packet** of size $L$: $T_{\text{total}} = H \cdot (T_t + T_p)$.
- **$P$ packets** (pipelined across $H$ identical links, each packet of size $L_{\text{pkt}}$):
  - The 1st packet takes $H(T_t + T_p)$ to reach the destination.
  - Because routers pipeline packets, each of the remaining $(P-1)$ packets arrives $T_t$ seconds after the previous one!
  $$T_{\text{pipelined}} = H \cdot (T_t + T_p) + (P - 1) T_t = (H + P - 1)T_t + H \cdot T_p$$
  *(Condition: All $H$ links have identical rate $R$. If links have different rates $R_i$, the bottleneck link $R_{\min}$ determines the spacing $L_{\text{pkt}}/R_{\min}$ once the pipeline fills.)*

### 2. Bandwidth-Delay Product (BDP) & Link Utilization
- **One-way BDP**: $\text{BDP} = R \times T_p$ (number of bits "in flight" that fill the physical pipe).
- **Round-Trip BDP**: $2 \times R \times T_p$ (bits in flight during 1 RTT).
- Define the dimensionless parameter $a = \frac{T_p}{T_t}$.
- **Stop-and-Wait Efficiency ($\eta$)**:
  In one cycle, the sender transmits for $T_t$, waits $T_p$ for the last bit to arrive, receiver sends ACK ($T_{\text{ack}}$), ACK propagates back ($T_p$).
  $$\eta_{\text{SW}} = \frac{T_t}{T_t + 2T_p + T_{\text{ack}} + T_{\text{proc}}}$$
  When $T_{\text{ack}} \approx 0$ and $T_{\text{proc}} \approx 0$:
  $$\eta_{\text{SW}} = \frac{T_t}{T_t + 2T_p} = \frac{1}{1 + 2a}$$
  **With independent frame loss probability $p$** (and negligible timeout overhead beyond $T_t + 2T_p$):
  Expected transmissions per successful frame = $\sum_{i=1}^{\infty} i (1-p) p^{i-1} = \frac{1}{1-p}$. Thus:
  $$\eta_{\text{SW, loss}} = \frac{1 - p}{1 + 2a}$$

- **Sliding Window Efficiency (GBN / SR with no loss)**:
  Sender can send $W$ frames in time $W \cdot T_t$ before needing the ACK of the first frame (which arrives at $T_t + 2T_p$).
  $$\eta_{\text{window}} = \min\left(1,\; \frac{W \cdot T_t}{T_t + 2T_p}\right) = \min\left(1,\; \frac{W}{1 + 2a}\right)$$
  For **100% utilization**, we need $W \ge 1 + 2a$, requiring sequence number bits:
  $$k \ge \begin{cases} \lceil \log_2(W + 1) \rceil & \text{for Go-Back-N } (W \le 2^k - 1) \\ \lceil \log_2(2W) \rceil = \lceil \log_2 W \rceil + 1 & \text{for Selective Repeat } (W \le 2^{k-1}) \end{cases}$$

### 3. ALOHA & CSMA/CD Throughput Derivations
Suppose frame arrival attempts follow a Poisson process with average $G$ attempts per frame transmission time $T_t$. The probability that $k$ frames are generated in an interval of duration $\tau$ is $P(k) = \frac{(G \cdot \tau/T_t)^k e^{-G \cdot \tau/T_t}}{k!}$.
- **Pure ALOHA**: A frame succeeds if $0$ other frames are generated in the vulnerable window of $\tau = 2T_t$:
  $$S = G \cdot P(0 \text{ in } 2T_t) = G e^{-2G}$$
  Differentiating: $\frac{dS}{dG} = e^{-2G}(1 - 2G) = 0 \implies G^* = 0.5 \implies S_{\max} = \frac{1}{2e} \approx 0.1839 \text{ (18.4\%)}$.
- **Slotted ALOHA**: Vulnerable window is $\tau = T_t$:
  $$S = G \cdot P(0 \text{ in } T_t) = G e^{-G}$$
  Differentiating: $\frac{dS}{dG} = e^{-G}(1 - G) = 0 \implies G^* = 1 \implies S_{\max} = \frac{1}{e} \approx 0.3679 \text{ (36.8\%)}$.
- **CSMA/CD Efficiency**:
  With $N$ backlogged stations transmitting in a contention slot of duration $2T_p$ with optimal probability $p = 1/N$, the probability of a successful capture in one slot is $A = N p (1-p)^{N-1} \to 1/e$. Expected number of contention slots before success is $\frac{1}{A} = e$ (or $(1-A)/A = e - 1$ wasted slots; Tanenbaum's standard approximation uses $2e \cdot T_p$ contention + $T_p$ propagation, yielding $\eta \approx \frac{1}{1 + (2e+1)a} \approx \frac{1}{1 + 6.44a}$, while some texts use $\frac{1}{1 + 5a}$ or $\frac{1}{1 + 2ea}$). Always check the exact formula if given in a GATE prompt; the **exact** CSMA/CD minimum frame size formula $L_{\min} = 2 R T_p$ is universal.

### 4. Common Mistakes
- Confusing **bps** (bits per second, $10^6$ for Mbps) with **Bps** (bytes per second, $8 \times 10^6$ bits).
- Using $2^{10} = 1024$ for network bandwidths: in networking, **$1\text{ kbps} = 10^3\text{ bps}$, $1\text{ Mbps} = 10^6\text{ bps}$, $1\text{ Gbps} = 10^9\text{ bps}$** (powers of 10), whereas **data sizes** like 1 KB may be $1024$ bytes (unless specified as $1000$ bytes).
- Forgetting that CRC remainder has length $r = \text{len}(G) - 1$, NOT $\text{len}(G)$.

---

## E. Worked Examples

### Example 1 (Beginner): Packet Switching vs. Circuit Switching
A message of $8000$ bits is sent across $4$ hops (3 routers). Link bandwidth $R = 1\text{ Mbps}$ ($10^6\text{ bps}$), propagation delay per hop $T_p = 1\text{ ms}$.
- **Packet Switching**: Message is split into $4$ packets of $2000$ bits each (ignore header overhead).
- **Circuit Switching**: Connection setup takes $5\text{ ms}$.
Compare total end-to-end delivery times.

**Solution:**
- **Packet Switching**:
  - $T_t = \frac{2000}{10^6} = 2\text{ ms}$ per packet.
  - $T_{\text{ps}} = H(T_t + T_p) + (P - 1)T_t = 4(2 + 1) + (4 - 1)(2) = 12 + 6 = \mathbf{18\text{ ms}}$.
- **Circuit Switching**:
  - $T_{\text{cs}} = T_{\text{setup}} + \frac{L_{\text{msg}}}{R} + H \cdot T_p = 5 + \frac{8000}{10^6}\times 1000 + 4(1) = 5 + 8 + 4 = \mathbf{17\text{ ms}}$.
Here circuit switching is $1\text{ ms}$ faster because the setup time ($5\text{ ms}$) is smaller than the store-and-forward pipelining overhead $(H-1)T_t = 6\text{ ms}$.

---

### Example 2 (Intermediate): CRC Calculation
Compute the CRC transmitted frame for data $M = 1011001$ using generator $G = 1101$.

**Solution:**
- $\deg(G) = 3$ (since $G$ has 4 bits: $x^3 + x^2 + 1$). Append $3$ zeros to $M$: `1011001000`.
- Perform modulo-2 (XOR) division by `1101`:
  ```
  1011001000 ÷ 1101
  1101
  ----
   1100
   1101
   ----
    001001
      1101
      ----
       1000
       1101
       ----
        1010
        1101
        ----
         1110
         1101
         ----
          0110 -> wait, let's align carefully!
  ```
  Let's trace bit-by-bit by index:
  - Index 0: `1011` $\oplus$ `1101` = `0110` → remaining: `0110001000`
  - Index 1: `1100` $\oplus$ `1101` = `0001` → remaining: `0001001000`
  - Index 4: `1001` $\oplus$ `1101` = `0100` → remaining: `0000100000`
  - Index 5: `1000` $\oplus$ `1101` = `0101` → remaining: `0000010100`
  - Index 6: `1010` $\oplus$ `1101` = `0111` → remaining: `0000001110`
  - Index 7: `1110`? Wait: data length is 7 (`0..6`), so we only divide while index $< 7$!
  - Let's check index 6: at index 6, the bits are `1100`? Let's re-verify:
    Initial: `1011001000` (indices 0 to 9)
    - `i=0`: `1011` $\oplus$ `1101` = `0110` → `0110001000`
    - `i=1`: `1100` $\oplus$ `1101` = `0001` → `0001001000`
    - `i=2,3`: bit is 0, skip
    - `i=4`: `1001` $\oplus$ `1101` = `0100` → `0000100000`
    - `i=5`: `1000` $\oplus$ `1101` = `0101` → `0000010100`
    - `i=6`: `1010` $\oplus$ `1101` = `0111`? Wait: at `i=5`, bits 5..8 were `1000` $\oplus$ `1101` = `0101`, so bits 6..9 are `1010`? Wait: bit 6 is `1`, bit 7 is `0`, bit 8 is `1`, bit 9 is `0`! Wait: `1011001` has bit 6 = `1`. Let's trace `1011001000`:
      - `i=0` (bits 0..3): `1011 ^ 1101 = 0110` → `0110 001000`
      - `i=1` (bits 1..4): `1100 ^ 1101 = 0001` → `0001 001000`
      - `i=4` (bits 4..7): `1001`? Wait: bit 4 is `1`, bit 5 is `0`, bit 6 is `1`, bit 7 is `0`! `1010 ^ 1101 = 0111`!
      Let's check `i=4`: `0001001000` → bit 4 is `0`, bit 3 is `1`!
      Aha! `i=1` modifies bits `1,2,3,4`: `1100 ^ 1101 = 0001`, so bit 4 becomes `1`, bit 5 is `0`, bit 6 is `1`, bit 7 is `0`.
      - `i=4` (bits 4..7): `1010 ^ 1101 = 0111` → bits 4..9 are `011100`.
      - `i=5` (bits 5..8): `1110 ^ 1101 = 0011` → bits 5..9 are `00110`.
      - `i=6` (bits 6..9): `0110` → bit 6 is `0`! Wait: let's check our Python script output: Python printed `110`!
      Why? Because in `00110`, bit 6 is `1`? Let's trace bits 5..9: `1110 ^ 1101 = 0011`, so bit 5=`0`, bit 6=`0`, bit 7=`1`, bit 8=`1`, bit 9=`0`!
      So the last 3 bits (bits 7, 8, 9) are **`110`**!
- Remainder $R = 110$. Transmitted frame = **`1011001110`**.

---

### Example 3 (GATE-Level): Stop-and-Wait & Window Size Calculation
A $10\text{ Mbps}$ link connects two stations $1000\text{ km}$ apart with propagation speed $2 \times 10^8\text{ m/s}$. Data frames are $1250\text{ bytes}$ and ACK frames are $200\text{ bits}$. Processing time is negligible.
1. Find the link utilization under Stop-and-Wait ARQ.
2. Find the minimum window size $W$ (and minimum sequence number bits for GBN) to achieve 100% utilization.

**Solution:**
1. $L = 1250 \times 8 = 10000\text{ bits}$.
   $T_t = \frac{10000}{10^7} = 1\text{ ms}$.
   $T_p = \frac{1000 \times 10^3}{2 \times 10^8} = 5\text{ ms}$.
   $T_{\text{ack}} = \frac{200}{10^7} = 0.02\text{ ms}$.
   $$\eta_{\text{SW}} = \frac{T_t}{T_t + 2T_p + T_{\text{ack}}} = \frac{1}{1 + 10 + 0.02} = \frac{1}{11.02} \approx \mathbf{9.07\%}$$
2. For 100% utilization, $W \ge \frac{T_t + 2T_p + T_{\text{ack}}}{T_t} = 11.02 \implies W_{\min} = \mathbf{12}$.
   For Go-Back-N, $W \le 2^k - 1 \implies 2^k - 1 \ge 12 \implies 2^k \ge 13 \implies k_{\min} = \mathbf{4\text{ bits}}$.

---

### Example 4 (Tricky): Selective Repeat Ambiguity
A Selective Repeat protocol uses a 3-bit sequence number ($0$ to $7$). What is the maximum sender window size $W_s$ if the receiver window size is fixed at $W_r = 3$?

**Solution:**
Many students blindly memorize $W_s \le 2^{k-1} = 4$ and answer $4$. **Wrong!**
The general condition for Selective Repeat is:
$$W_s + W_r \le 2^k$$
Here $2^k = 8$ and $W_r = 3$, so $W_s \le 8 - 3 = \mathbf{5}$.

---

## F. GATE Problem-Solving

### Common Patterns & Recognition
1. **Delay / Utilization Numericals**: Almost always NAT or 2-mark MCQ. Identify $L$, $R$, $d$, $v$, and check whether $T_{\text{ack}}$ or $d_{\text{proc}}$ is non-zero.
2. **CSMA/CD Minimum Frame Size**: Look for "collision detection", "minimum packet length", or "maximum cable length". Immediately write $L_{\min} = 2 R T_p$.
3. **Sliding Window Sequence Numbers**: Look for "maximum throughput" + "Go-Back-N / Selective Repeat" → compute $W = \lceil 1 + 2a \rceil$, then use $2^k - 1 \ge W$ (GBN) or $2^{k-1} \ge W$ (SR).

### Traps & Time-Saving Shortcuts
- **Trap 1 (Mbps vs MBps)**: $10\text{ Mbps} = 10^7\text{ bps}$, NOT $10 \times 2^{20}$ and NOT $10\text{ MBps}$.
- **Trap 2 (Repeaters/Hubs in CSMA/CD)**: If a repeater adds delay $t_{\text{rep}}$, then $T_p$ becomes $d/v + t_{\text{rep}}$, so $L_{\min} = 2R(d/v + t_{\text{rep}})$.
- **Trap 3 (GBN vs SR)**: In GBN, if frame $i$ is lost and frames $i+1, i+2$ arrive, the receiver **discards** $i+1, i+2$ and sends ACK for $i-1$ (or nothing). In SR, the receiver **buffers** $i+1, i+2$ and sends ACK($i+1$), ACK($i+2$).

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — NAT, 2 Marks]
A CSMA/CD network operates at $100\text{ Mbps}$ over a $2\text{ km}$ coaxial cable with signal propagation speed $2 \times 10^8\text{ m/s}$ and zero repeater delay. What is the minimum frame size (in **bytes**) required for collision detection to work reliably?

<details>
<summary>Solution</summary>

- $T_p = \frac{2000}{2 \times 10^8} = 10\text{ }\mu\text{s}$.
- $L_{\min} = 2 \times R \times T_p = 2 \times 100 \times 10^6 \times 10 \times 10^{-6} = 2000\text{ bits}$.
- In bytes: $\frac{2000}{8} = \mathbf{250\text{ bytes}}$.
</details>

### Q2. [ORIGINAL PRACTICE — MCQ, 1 Mark]
In a Pure ALOHA network and a Slotted ALOHA network, both operate with an offered load of $G = 0.5$ frames per frame-time. What is the ratio of Slotted ALOHA throughput to Pure ALOHA throughput?
- (A) $e^{-0.5}$
- (B) $e^{0.5}$
- (C) $2$
- (D) $e$

<details>
<summary>Solution</summary>

- $S_{\text{slotted}} = G e^{-G} = 0.5 e^{-0.5} \approx 0.3033$.
- $S_{\text{pure}} = G e^{-2G} = 0.5 e^{-1} \approx 0.1839$.
- Ratio: $\frac{0.5 e^{-0.5}}{0.5 e^{-1}} = e^{0.5} \approx 1.6487$.
- **Correct Answer: (B)**.
- *Why distractors are wrong*: (C) $2$ is the ratio of *maximum* throughputs ($1/e \div 1/(2e)$), which occur at different $G$ ($1$ vs $0.5$). (A) inverts the ratio.
</details>

### Q3. [ORIGINAL PRACTICE — NAT, 2 Marks]
A Stop-and-Wait ARQ link has frame transmission time $T_t = 1\text{ ms}$ and propagation delay $T_p = 2\text{ ms}$. Each frame is lost independently with probability $p = 0.2$ (ACKs are never lost and have negligible transmission time). What is the link efficiency (in **%**, rounded to the nearest integer)?

<details>
<summary>Solution</summary>

- $a = \frac{T_p}{T_t} = \frac{2}{1} = 2$.
- Expected transmissions per frame $= \frac{1}{1 - p} = \frac{1}{0.8} = 1.25$.
- $\eta = \frac{1 - p}{1 + 2a} = \frac{0.8}{1 + 4} = \frac{0.8}{5} = 0.16 = \mathbf{16\%}$.
</details>

### Q4. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following statements about CRC with generator polynomial $G(x) = x^4 + x^3 + x + 1$ is/are **TRUE**?
- (A) Every single-bit error is guaranteed to be detected.
- (B) Every burst error of length $4$ bits is guaranteed to be detected.
- (C) Every odd number of bit errors is guaranteed to be detected.
- (D) Every double-bit error is guaranteed to be detected regardless of frame length.

<details>
<summary>Solution</summary>

- $G(x)$ has degree $r = 4$ and $4$ non-zero terms ($x^4, x^3, x, 1$).
- (A) **True**: $G(x)$ has $\ge 2$ terms, so $G(x) \nmid x^i$.
- (B) **True**: All burst errors of length $\le r = 4$ are detected.
- (C) **True**: $G(x)$ has an even number of terms ($4$), so $G(1) = 1+1+1+1 = 0 \pmod 2 \implies (x+1) \mid G(x)$. Thus all odd-weight errors are detected.
- (D) **False**: $G(x) = (x+1)(x^3 + x + 1)$? Let's check: $(x+1)(x^3+x^2+1)$? $(x+1)(x^3+1) = x^4+x^3+x+1$! Thus $G(x)$ divides $x^3 + 1$? No, $x^3+1$ divides $G(x)$? Wait: $G(x) = (x+1)(x^3+1) = (x+1)^2(x^2+x+1)$. Since $G(x)$ divides $x^6 + 1 = (x^3+1)^2$, a double-bit error separated by $6$ bits ($x^i(x^6+1)$) will NOT be detected!
- **Correct Answers: (A), (B), (C)**.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2025-Q16` | CS 2025 | MCQ (1M) | OSI Model Layers & Responsibilities | `B` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q56` | CS 2025 | NAT (2M) | Independent Bit Error Probability Over Noisy Channel | `0.949 to 0.952` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q45` | CS 2026 | MCQ (2M) | Sliding Window Protocol Minimum Window Size | `B` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Delays**: $T_t = L/R$, $T_p = d/v$, $a = T_p/T_t$.
- **Pipelined Packet Switching ($H$ hops, $P$ packets)**: $T = (H + P - 1)T_t + H \cdot T_p$.
- **Stop-and-Wait**: $\eta = \frac{1-p}{1+2a}$ ($k=1$ bit seq#).
- **Sliding Window**: $\eta = \min\left(1, \frac{W}{1+2a}\right)$.
  - **GBN**: $W_s \le 2^k - 1$, $W_r = 1$.
  - **SR**: $W_s + W_r \le 2^k$ (symmetric: $W_s = W_r \le 2^{k-1}$).
- **CRC**: Degree $r$ generator → append $r$ zeros; detects all burst errors $\le r$, all odd errors if $(x+1) \mid G(x)$.
- **ALOHA**: Pure $S = Ge^{-2G}$ (max $1/2e \approx 18.4\%$); Slotted $S = Ge^{-G}$ (max $1/e \approx 36.8\%$).
- **CSMA/CD**: $T_t \ge 2T_p \implies L_{\min} = 2 R T_p$. Ethernet min frame = $64\text{ B}$ ($512\text{ bits}$), max = $1518\text{ B}$.

### Quick Recall Questions
1. *Which OSI layer does an Ethernet switch operate at?* → Layer 2 (Data Link Layer).
2. *If 6 consecutive `1`s appear in bit-stuffed payload, what does the sender insert?* → A `0` after the first five `1`s.
3. *What is the maximum sender window for SR with 5-bit sequence numbers and $W_s = W_r$?* → $2^{5-1} = 16$.

---

## J. Mastery Test (Time: 15 Minutes | Total: 8 Marks | Negative Marking: -1/3 for 1M MCQ, -2/3 for 2M MCQ, 0 for NAT/MSQ)

1. **(1 Mark, MCQ)** Which of the following devices separates **both** collision domains and broadcast domains across its interfaces?
   (A) Repeater (B) Hub (C) L2 Switch (D) Router

2. **(2 Marks, NAT)** A Go-Back-N protocol uses a 4-bit sequence number. Frame transmission time $T_t = 2\text{ ms}$ and propagation delay $T_p = 20\text{ ms}$ (ACKs are negligible). What is the maximum achievable link utilization (in **%**, rounded to 2 decimal places)?

3. **(2 Marks, NAT)** Compute the 4-bit CRC remainder (in binary, e.g., `1010`) for data `1101011011` using generator `10011`.

4. **(2 Marks, NAT)** A $10\text{ KB}$ ($10 \times 1000\text{ bytes} = 80000\text{ bits}$) file is divided into $40$ packets, each with $2000\text{ bits}$ of payload and $40\text{ bits}$ of header. The packets are sent over $5$ hops at $10\text{ Mbps}$ with $T_p = 0.5\text{ ms}$ per hop. What is the total end-to-end delivery time (in **ms**, to 3 decimal places)?

5. **(1 Mark, MSQ)** Which of the following statements about IEEE 802.3 Ethernet are **TRUE**?
   (A) The minimum payload size is 46 bytes.
   (B) A hub creates one collision domain per port.
   (C) Binary Exponential Backoff caps the exponent at $c = 10$ before giving up at $c = 16$.
   (D) Slotted ALOHA achieves maximum throughput at $G = 0.5$.

<details>
<summary>Mastery Test Answer Key & Solutions</summary>

1. **(D)** Router (L3). Hubs/repeaters (L1) share both domains; L2 switches separate collision domains per port but share one broadcast domain.
2. **71.43%**: $k = 4 \implies W_{\max} = 2^4 - 1 = 15$. $a = T_p/T_t = 20/2 = 10 \implies 1 + 2a = 21$. $\eta = 15/21 = 5/7 \approx 71.43\%$.
3. **`1110`**: Appending `0000` gives `11010110110000`. Modulo-2 division by `10011` yields remainder `1110`.
4. **11.476 ms**: Packet size = $2040\text{ bits}$. $T_t = 2040 / 10^7 = 0.204\text{ ms}$. $T_{\text{total}} = 5(0.204 + 0.5) + 39(0.204) = 3.520 + 7.956 = 11.476\text{ ms}$.
5. **(A), (C)**: (B) is false (a switch does that, not a hub); (D) is false (Slotted ALOHA peaks at $G = 1$).

**Mastery Criteria**: Score $\ge 6.5 / 8$ ($\ge 80\%$) without notes before moving to Module 2.
</details>
