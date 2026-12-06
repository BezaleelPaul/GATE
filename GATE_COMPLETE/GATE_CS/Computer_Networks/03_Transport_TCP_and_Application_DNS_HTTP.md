# Computer Networks — Module 3: Transport Layer (UDP, TCP, Socket API) & Application Layer (DNS, HTTP)

## Metadata
- **Syllabus IDs**: `CS-CN-006`, `CS-CN-007`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-009` (Kurose & Ross, *Computer Networking: A Top-Down Approach*)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> **10. Computer Networks:**
> TCP- flow control and congestion control, socket API; DNS and HTTP.

### Unique Syllabus IDs
| Syllabus ID | Topic Scope |
|---|---|
| `CS-CN-006` | Transport Layer: UDP, TCP (3-Way Handshake, Flow Control, Congestion Control, Socket API) |
| `CS-CN-007` | Application Layer: DNS & HTTP |

### Prerequisites
- `CS-CN-002` (Sliding Window ARQ: Go-Back-N & Selective Repeat)
- `CS-CN-005` (IPv4 Addressing & NAT)

### Related CS/DA Topics
- `CS-CN-001` (Delay, RTT, Throughput)
- *Note*: Computer Networks is a **CS-only** subject (not in GATE DA).

---

## B. Fundamentals

### 1. Why the Transport Layer Exists
The Network Layer (IP) only delivers packets **host-to-host** (best-effort, unreliable, unordered). Inside a single host, dozens of processes run simultaneously—your browser, Spotify, and an SSH terminal. The **Transport Layer** provides **process-to-process** communication using **16-bit Port Numbers** ($0–65535$):
- **Multiplexing**: Gathering data chunks from multiple sockets on the sender, adding transport headers, and passing them to IP.
- **Demultiplexing**: Delivering incoming transport segments to the exact right socket on the receiver.
  - **UDP** demultiplexes using a **2-tuple**: `(DstIP, DstPort)`.
  - **TCP** demultiplexes using a **4-tuple**: `(SrcIP, SrcPort, DstIP, DstPort)`. (This is why a web server on port `80` can serve thousands of clients simultaneously—each client has a distinct `(SrcIP, SrcPort)`!)

### 2. Flow Control vs. Congestion Control (Crucial Distinction!)
Students often confuse these two. They solve completely different problems:
- **Flow Control (`rwnd`)**: Protects a **slow receiver** from being overwhelmed by a fast sender. The receiver advertises its remaining buffer space (`rwnd` = Receive Window) in every ACK.
- **Congestion Control (`cwnd`)**: Protects the **shared network (router buffers)** from collapsing under too much traffic. Because IP routers do not explicitly tell senders their buffer occupancy, TCP infers congestion from **packet loss** (timeouts or duplicate ACKs) and dynamically adjusts its **Congestion Window (`cwnd`)**.

### 3. Why DNS & HTTP Exist
- **DNS (Domain Name System)**: Humans remember names like `gate.iitk.ac.in`, while routers need 32-bit/128-bit IP addresses. DNS is a distributed, hierarchical directory that translates hostnames to IP addresses.
- **HTTP (HyperText Transfer Protocol)**: The stateless request-response protocol of the Web, running on top of TCP (or QUIC in HTTP/3) to fetch HTML pages, images, and APIs.

---

## C. Complete Conceptual Coverage

### 1. UDP (User Datagram Protocol)
- **Characteristics**: Connectionless, unreliable, no ordering, no flow control, no congestion control, preserves message boundaries.
- **Header (8 bytes fixed)**:
  ```
  0                   16                  31
  +-------------------+-------------------+
  |    Source Port    | Destination Port  |
  +-------------------+-------------------+
  |      Length       |     Checksum      |
  +-------------------+-------------------+
  ```
  - `Length`: Header (8B) + payload in bytes.
  - `Checksum`: Optional in IPv4, mandatory in IPv6; computed over **Pseudo-Header (SrcIP, DstIP, 0, Proto=17, UDP Length) + UDP Header + Payload**.
- **Use Cases**: DNS, DHCP, SNMP, real-time VoIP/video streaming, QUIC (HTTP/3).

### 2. TCP (Transmission Control Protocol)
- **Characteristics**: Connection-oriented, full-duplex, **byte-stream** (no message boundaries), reliable, in-order, flow-controlled, congestion-controlled.
- **TCP Header (20 bytes fixed + 0–40 bytes options)**:
  - `SrcPort` (16b), `DstPort` (16b).
  - `Sequence Number` (32b): Byte-stream number of the **first data byte** in this segment.
  - `Acknowledgment Number` (32b): **Cumulative ACK**—the sequence number of the **next byte expected** from the peer.
  - `HLEN` (4b): Header length in **4-byte words** (min 5 = 20B, max 15 = 60B).
  - `Flags` (6b): `URG`, `ACK`, `PSH`, `RST`, `SYN`, `FIN`.
  - `Receive Window` (16b): `rwnd` in bytes (up to $65535\text{ B}$, or up to $1\text{ GB}$ with the Window Scale option).
  - `Checksum` (16b): Covers Pseudo-Header + TCP Header + Payload.

### 3. TCP 3-Way Handshake & 4-Way Teardown
**Connection Establishment (3-Way Handshake):**
1. Client → Server: `SYN = 1`, `seq = x` (Client's Initial Sequence Number, ISN).
2. Server → Client: `SYN = 1, ACK = 1`, `seq = y`, `ack = x + 1`.
3. Client → Server: `ACK = 1`, `seq = x + 1`, `ack = y + 1` (may carry first application data!).

*Rule*: Both `SYN` and `FIN` flags consume **1 sequence number** even though they carry 0 bytes of application data. Pure `ACK` segments with 0 data bytes consume **0 sequence numbers**.

**Connection Teardown (4-Way):**
- Active closer sends `FIN (seq=u)` → Peer sends `ACK (ack=u+1)` (half-closed state: peer can still send data!) → Peer sends `FIN (seq=v)` → Active closer sends `ACK (ack=v+1)` and enters **`TIME_WAIT`** for **$2 \times \text{MSL}$** (Maximum Segment Lifetime) to ensure the final ACK is received and old delayed segments expire from the network.

### 4. TCP Flow Control (`rwnd`)
- Receiver allocates buffer `RcvBuffer`. At any time:
  $$\text{rwnd} = \text{RcvBuffer} - (\text{LastByteRcvd} - \text{LastByteRead})$$
- Sender enforces:
  $$\text{LastByteSent} - \text{LastByteAcked} \le \min(\text{cwnd},\; \text{rwnd})$$
- **Zero-Window Deadlock Prevention**: If `rwnd = 0`, sender stops sending data, but periodically sends **1-byte Zero-Window Probes** (using the Persist Timer) so it learns when `rwnd` opens again (since pure ACKs are not reliably delivered).
- **Silly Window Syndrome**: Sending tiny 1-byte segments wastes 40B of TCP/IP header. Prevented by **Nagle's Algorithm** (sender buffers small writes until an ACK arrives or MSS is full) and **Clark's Solution** (receiver waits until `rwnd >= min(MSS, RcvBuffer/2)` before advertising non-zero window).

### 5. TCP Congestion Control (`cwnd` & AIMD)
Three phases:
1. **Slow Start**:
   - Begins at `cwnd = 1 MSS` (or initial window).
   - For every new ACK received, `cwnd += 1 MSS`.
   - Result: `cwnd` **doubles every RTT** (exponential growth: $1 \to 2 \to 4 \to 8 \dots$).
   - Ends when `cwnd >= ssthresh` (Slow Start Threshold) or packet loss occurs.
2. **Congestion Avoidance (AIMD — Additive Increase, Multiplicative Decrease)**:
   - When `cwnd >= ssthresh`, for every ACK received, `cwnd += MSS * (MSS / cwnd)`.
   - Result: `cwnd` increases by **$\approx +1\text{ MSS}$ per RTT** (linear growth).
3. **Loss Handling (Multiplicative Decrease)**:
   - **Timeout (RTO expires)**: Indicates severe congestion (no packets getting through).
     - `ssthresh = max(cwnd / 2, 2 MSS)` (typically `cwnd / 2` in GATE problems).
     - `cwnd = 1 MSS`.
     - Re-enter **Slow Start** (both TCP Tahoe and TCP Reno).
   - **3 Duplicate ACKs (Fast Retransmit)**: Indicates mild congestion (3 later segments arrived!).
     - Immediately retransmit the missing segment without waiting for RTO.
     - **TCP Tahoe**: Sets `ssthresh = cwnd / 2`, `cwnd = 1 MSS` → enters **Slow Start**.
     - **TCP Reno (Fast Recovery)**: Sets `ssthresh = cwnd / 2`, `cwnd = ssthresh` (or `ssthresh + 3 MSS` during Fast Recovery inflation, settling to `ssthresh` once the lost packet is ACKed) → enters **Congestion Avoidance** directly (skips Slow Start!).

### 6. Socket API (BSD Sockets)
| Call | Role (TCP Server / Client / UDP) | Blocking / Behavior |
|---|---|---|
| `socket()` | All | Creates an endpoint, returns file descriptor (`sockfd`). |
| `bind()` | Server (TCP & UDP) | Assigns local `(IP, Port)` to `sockfd`. |
| `listen()` | TCP Server only | Marks `sockfd` as passive listening socket with backlog queue. |
| `accept()` | TCP Server only | Blocks until 3-way handshake finishes; returns a **new** `connfd` for that client! |
| `connect()` | TCP Client (optional UDP) | Initiates TCP 3-way handshake with server. |
| `send()` / `recv()` | TCP (connected) | Reads/writes byte stream on `connfd`. |
| `sendto()` / `recvfrom()` | UDP | Sends/receives datagrams with explicit peer address. |
| `close()` | All | Initiates TCP 4-way `FIN` teardown. |

### 7. DNS (Domain Name System)
- **Port**: UDP `53` (queries/responses $\le 512\text{ B}$); TCP `53` (zone transfers, large responses).
- **Hierarchy**: Root Servers (13 logical clusters) → TLD Servers (`.com`, `.org`, `.in`) → Authoritative Name Servers.
- **Query Modes**:
  - **Recursive Query**: Client asks Local DNS Resolver to return the final answer; Local DNS does the legwork.
  - **Iterative Query**: Local DNS asks Root → gets referral to TLD → asks TLD → gets referral to Authoritative → asks Authoritative → gets IP.
- **Resource Records (RR)**: `(Name, Value, Type, TTL)`
  - `Type = A`: Hostname → IPv4 address.
  - `Type = AAAA`: Hostname → IPv6 address.
  - `Type = NS`: Domain → Hostname of authoritative DNS server.
  - `Type = CNAME`: Alias hostname → Canonical hostname.
  - `Type = MX`: Domain → Mail server hostname (plus priority).

### 8. HTTP (HyperText Transfer Protocol)
- **Port**: TCP `80` (HTTPS = TCP `443` over TLS).
- **Stateless**: Server retains no memory of past client requests; **Cookies** (`Set-Cookie`, `Cookie` headers) enable sessions.
- **Connection Modes**:
  - **Non-Persistent (HTTP/1.0)**: Opens a fresh TCP connection for *each* HTTP request/response pair.
  - **Persistent (HTTP/1.1 default)**: Keeps a single TCP connection open for multiple objects.
    - *Without Pipelining*: Client sends next request only after receiving previous response.
    - *With Pipelining*: Client sends back-to-back requests without waiting for responses (limited by Head-of-Line blocking; solved in HTTP/2 multiplexing and HTTP/3 QUIC).
- **Key Methods**: `GET` (fetch), `POST` (submit form/body), `HEAD` (headers only, no body), `PUT` (upload/replace), `DELETE`.
- **Key Status Codes**: `200 OK`, `301 Moved Permanently`, `304 Not Modified` (used with `If-Modified-Since` Conditional GET), `400 Bad Request`, `403 Forbidden`, `404 Not Found`, `500 Internal Server Error`.

---

## D. Mathematical Treatment

### 1. TCP RTT & Timeout Estimation (Jacobson / Karels)
$$\text{EstimatedRTT} \leftarrow (1 - \alpha)\,\text{EstimatedRTT} + \alpha\,\text{SampleRTT} \quad (\alpha = 0.125)$$
$$\text{DevRTT} \leftarrow (1 - \beta)\,\text{DevRTT} + \beta\,|\text{SampleRTT} - \text{EstimatedRTT}| \quad (\beta = 0.25)$$
$$\text{TimeoutInterval (RTO)} = \text{EstimatedRTT} + 4 \cdot \text{DevRTT}$$
*(Condition: Only measure `SampleRTT` for segments that were **not** retransmitted—Karn's Algorithm avoids retransmission ambiguity.)*

### 2. TCP Steady-State Throughput & Wrap-Around Time
- **Sawtooth Throughput**: If loss occurs whenever window reaches $W$ segments, TCP Reno drops to $W/2$ and grows linearly back to $W$. Average window $\bar{W} = \frac{W/2 + W}{2} = \frac{3}{4}W$:
  $$\text{Throughput} \approx \frac{0.75 \cdot W \cdot \text{MSS}}{\text{RTT}}$$
- **32-bit Sequence Number Wrap-Around Time** at link rate $R$ bps:
  $$T_{\text{wrap}} = \frac{2^{32} \text{ bytes} \times 8 \text{ bits/byte}}{R} = \frac{2^{35}}{R}\text{ seconds}$$

### 3. HTTP Latency Formulas
Let base HTML take $T_{\text{html}}$ to transmit, each of $N$ embedded objects take $T_{\text{obj}}$ to transmit, and one round-trip time be $\text{RTT}$.
- **Non-Persistent (Serial, 1 TCP connection at a time)**:
  $$T_{\text{NP}} = (2\,\text{RTT} + T_{\text{html}}) + N(2\,\text{RTT} + T_{\text{obj}})$$
- **Persistent (Non-Pipelined)**:
  $$T_{\text{P, NP}} = \text{RTT}_{\text{TCP}} + (\text{RTT} + T_{\text{html}}) + N(\text{RTT} + T_{\text{obj}})$$
- **Persistent (Pipelined)**:
  $$T_{\text{P, P}} = \text{RTT}_{\text{TCP}} + (\text{RTT} + T_{\text{html}}) + \text{RTT} + N \cdot T_{\text{obj}}$$

### 4. Common Mistakes
- **3-Way Handshake**: Forgetting that `SYN` consumes 1 sequence number, so the first data byte sent by the client has `seq = x + 1`.
- **HTTP Non-Persistent**: Counting 1 RTT instead of 2 RTTs per object (1 RTT for TCP `SYN`/`SYN-ACK` + 1 RTT for HTTP `GET`/Response).
- **TCP Reno vs Tahoe**: Under 3 duplicate ACKs, Tahoe drops `cwnd` to `1 MSS`, whereas Reno drops `cwnd` to `ssthresh` (`cwnd/2`) and stays in Congestion Avoidance.

---

## E. Worked Examples

### Example 1 (Beginner): TCP RTT & Timeout
Suppose $\text{EstimatedRTT} = 100\text{ ms}$, $\text{DevRTT} = 10\text{ ms}$, $\alpha = 0.125$, $\beta = 0.25$. A new $\text{SampleRTT} = 140\text{ ms}$ is measured. Compute the updated $\text{TimeoutInterval}$.

**Solution:**
- $\text{EstimatedRTT}_{\text{new}} = (1 - 0.125)(100) + 0.125(140) = 87.5 + 17.5 = \mathbf{105.0\text{ ms}}$.
- $\text{DevRTT}_{\text{new}} = (1 - 0.25)(10) + 0.25|140 - 105.0| = 7.5 + 8.75 = \mathbf{16.25\text{ ms}}$.
- $\text{TimeoutInterval} = 105.0 + 4(16.25) = 105.0 + 65.0 = \mathbf{170.0\text{ ms}}$.

---

### Example 2 (Intermediate): HTTP Persistent vs. Non-Persistent Latency
A web page has a base HTML file ($T_{\text{html}} = 2\text{ ms}$) referencing $5$ images ($T_{\text{obj}} = 5\text{ ms}$ each). $\text{RTT} = 20\text{ ms}$. Find the total load time for:
1. Non-persistent HTTP (serial)
2. Persistent HTTP without pipelining
3. Persistent HTTP with pipelining

**Solution:**
1. **Non-persistent (serial)**: $(2(20) + 2) + 5(2(20) + 5) = 42 + 225 = \mathbf{267\text{ ms}}$.
2. **Persistent (non-pipelined)**: $20 + (20 + 2) + 5(20 + 5) = 20 + 22 + 125 = \mathbf{167\text{ ms}}$.
3. **Persistent (pipelined)**: $20 + (20 + 2) + 20 + 5(5) = 20 + 22 + 20 + 25 = \mathbf{87\text{ ms}}$.

---

### Example 3 (GATE-Level): TCP Congestion Window (`cwnd`) Trace
A TCP Reno connection has $\text{MSS} = 1\text{ KB}$, initial `cwnd` $= 1\text{ KB}$, and initial `ssthresh` $= 8\text{ KB}$.
- At the end of RTT 5, **3 duplicate ACKs** occur.
Trace `cwnd` and `ssthresh` from RTT 1 to RTT 8.

**Solution:**
- **RTT 1**: `cwnd = 1 KB` → Slow Start doubles to `2 KB`.
- **RTT 2**: `cwnd = 2 KB` → doubles to `4 KB`.
- **RTT 3**: `cwnd = 4 KB` → doubles to `8 KB` (hits `ssthresh = 8 KB`, switches to Congestion Avoidance).
- **RTT 4**: `cwnd = 8 KB` → linear $+1\text{ KB}$ → `9 KB`.
- **RTT 5**: `cwnd = 9 KB` → linear $+1\text{ KB}$ → `10 KB`.
- **Event (end of RTT 5)**: 3 duplicate ACKs at `cwnd = 10 KB`!
  - `ssthresh = 10 / 2 = 5 KB`.
  - Under TCP Reno (Fast Recovery), `cwnd` settles to `ssthresh = 5 KB` and enters Congestion Avoidance.
- **RTT 6**: `cwnd = 5 KB` → `6 KB`.
- **RTT 7**: `cwnd = 6 KB` → `7 KB`.
- **RTT 8**: `cwnd = 7 KB` → `8 KB`.

---

### Example 4 (Tricky): TCP Sequence & ACK Numbers with Pure ACKs
Host A establishes a TCP connection with Host B. A's ISN is $500$, B's ISN is $900$.
1. After the 3-way handshake, A sends $100\text{ bytes}$ of data.
2. B sends an ACK with $0\text{ bytes}$ of data.
3. B then sends $250\text{ bytes}$ of data.
What are the `(seq, ack)` numbers on B's two segments (steps 2 and 3)?

**Solution:**
- Handshake: A sends `SYN(seq=500)`; B sends `SYN-ACK(seq=900, ack=501)`; A sends `ACK(seq=501, ack=901)`.
- Step 1 (A → B, 100B): `seq = 501, ack = 901` (bytes `501..600`).
- Step 2 (B → A, 0B ACK): **`seq = 901, ack = 601`**.
- Step 3 (B → A, 250B data): Because step 2 carried 0 data bytes, it consumed 0 sequence numbers! So step 3 ALSO has **`seq = 901, ack = 601`** (bytes `901..1150`).

---

## F. GATE Problem-Solving

### Common Patterns & Recognition
1. **`cwnd` Graph / Value after $N$ RTTs**: Identify whether loss is a **Timeout** (`cwnd = 1 MSS`) or **3 Dup ACKs** (`cwnd = ssthresh` in Reno, `1 MSS` in Tahoe).
2. **Sequence Number Wrap-Around**: Compute $2^{32} \times 8 / R$ (watch units: $2^{32}$ *bytes*, rate $R$ in *bits/sec*).
3. **Socket API Order**: Remember `accept()` returns a **new** socket descriptor on the server; `listen()` does not block.

### Traps & Time-Saving Shortcuts
- **Trap 1**: In Slow Start, `cwnd` grows exponentially ($1, 2, 4, 8 \dots$). Don't overshoot `ssthresh`—once `cwnd == ssthresh`, switch immediately to linear $+1\text{ MSS/RTT}$.
- **Trap 2**: In HTTP, count carefully whether the HTML file itself is included in the $N$ objects or is separate ($1 + N$ total objects).

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — NAT, 2 Marks]
A TCP connection operates over a $1\text{ Gbps}$ ($10^9\text{ bps}$) link. What is the minimum time (in **seconds**, rounded to 2 decimal places) before the 32-bit TCP sequence number wraps around?

<details>
<summary>Solution</summary>

- Total sequence space $= 2^{32}\text{ bytes} = 2^{32} \times 8 = 2^{35}\text{ bits} \approx 3.43597 \times 10^{10}\text{ bits}$.
- $T_{\text{wrap}} = \frac{3.43597 \times 10^{10}}{10^9} = \mathbf{34.36\text{ seconds}}$.
</details>

### Q2. [ORIGINAL PRACTICE — NAT, 2 Marks]
A TCP connection has $\text{MSS} = 1500\text{ bytes}$ and current `cwnd` $= 24\text{ KB}$ ($16\text{ MSS}$). A **timeout** occurs. How many RTTs does it take for `cwnd` to reach $18\text{ KB}$ ($12\text{ MSS}$) again?

<details>
<summary>Solution</summary>

- On timeout: `ssthresh` $= 16 / 2 = 8\text{ MSS}$ ($12\text{ KB}$), `cwnd` $= 1\text{ MSS}$.
- Slow Start: `1 → 2` (RTT 1), `2 → 4` (RTT 2), `4 → 8` (RTT 3).
- Congestion Avoidance: `8 → 9` (RTT 4), `9 → 10` (RTT 5), `10 → 11` (RTT 6), `11 → 12` (RTT 7).
- Total = **7 RTTs**.
</details>

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following statements about DNS, HTTP, and Sockets are **TRUE**?
- (A) A TCP server calls `accept()`, which blocks until a client completes the 3-way handshake and returns a new socket descriptor.
- (B) A DNS `CNAME` record maps an alias hostname to its canonical hostname.
- (C) HTTP is a stateful protocol by design, which is why it does not need cookies.
- (D) UDP demultiplexing uses only the destination IP address and destination port number.

<details>
<summary>Solution</summary>

- (A) **True**.
- (B) **True**.
- (C) **False**: HTTP is *stateless*; cookies are used precisely to add session state on top of HTTP.
- (D) **True** (2-tuple `(DstIP, DstPort)`).
- **Correct Answers: (A), (B), (D)**.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q16` | CS 2024 | MCQ (1M) | DNS, TCP, and HTTP Request Ordering | `C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q29` | CS 2024 | MSQ (1M) | TCP 3-Way Handshake Sequence & Ack Numbers | `A;D` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q22` | CS 2025 | MSQ (1M) | TCP 3-Way Handshake Flags (SYN, ACK) | `B;D` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q18` | CS 2026 | MCQ (1M) | TCP Connection Establishment & Simultaneous Close | `D` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q19` | CS 2026 | MSQ (1M) | HTTP/1.1 Persistent Connections & Pipelining | `A;C;D` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q44` | CS 2026 | MCQ (2M) | TCP Slow Start Segment Transmission Time | `B` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Demux**: UDP = 2-tuple `(DstIP, DstPort)`; TCP = 4-tuple `(SrcIP, SrcPort, DstIP, DstPort)`.
- **TCP Handshake**: `SYN(x)` → `SYN-ACK(y, x+1)` → `ACK(x+1, y+1)`. `SYN`/`FIN` consume 1 seq#.
- **Flow Control**: `rwnd` protects receiver buffer. **Congestion Control**: `cwnd` protects network.
- **Slow Start**: $+1\text{ MSS}$ per ACK ($2\times$ per RTT). **CA (AIMD)**: $+1\text{ MSS}$ per RTT.
- **Loss**: Timeout → `ssthresh = cwnd/2`, `cwnd = 1`. 3 Dup ACKs → Reno sets `cwnd = ssthresh` (CA); Tahoe sets `cwnd = 1` (SS).
- **RTO**: $\text{EstRTT} + 4 \cdot \text{DevRTT}$.
- **DNS**: UDP/TCP `53`; `A`, `AAAA`, `NS`, `CNAME`, `MX`.
- **HTTP**: TCP `80`; Persistent (reuses TCP) vs Non-Persistent ($2\text{ RTT} + T_{\text{obj}}$ per object).

### Quick Recall Questions
1. *Which TCP socket call initiates the 3-way handshake?* → `connect()` on the client.
2. *What is the purpose of `TIME_WAIT` ($2\text{ MSL}$)?* → Ensures final ACK reaches peer and old delayed segments expire.
3. *Which DNS record type specifies a mail server?* → `MX`.

---

## J. Mastery Test (Time: 15 Minutes | Total: 8 Marks | Negative Marking: -1/3 for 1M MCQ, -2/3 for 2M MCQ, 0 for NAT/MSQ)

1. **(2 Marks, MCQ)** Client A (ISN = $1000$) connects to Server B (ISN = $5000$). After the 3-way handshake, A sends $200\text{ bytes}$ to B, and B sends $150\text{ bytes}$ to A. What is the acknowledgment number in A's ACK for B's $150\text{ bytes}$, and B's acknowledgment number for A's $200\text{ bytes}$, respectively?
   (A) `5150, 1200` (B) `5151, 1201` (C) `5151, 1200` (D) `5150, 1201`

2. **(2 Marks, NAT)** In a TCP Reno connection ($\text{MSS} = 1\text{ KB}$), `cwnd` is $16\text{ KB}$ when 3 duplicate ACKs are received. Assuming no further packet loss, what will `cwnd` (in **KB**) be after $3$ more RTTs?

3. **(2 Marks, NAT)** A web page consists of a base HTML file ($T_{\text{html}} = 4\text{ ms}$) and $4$ embedded images ($T_{\text{obj}} = 3\text{ ms}$ each). With $\text{RTT} = 10\text{ ms}$, what is the total time (in **ms**) to fetch the page using **persistent HTTP with pipelining**?

4. **(2 Marks, MSQ)** Which of the following statements about TCP and UDP are **TRUE**?
   (A) In TCP, `LastByteSent - LastByteAcked <= min(cwnd, rwnd)`.
   (B) UDP provides reliable, in-order delivery if the underlying IP layer is congested.
   (C) A TCP segment carrying only a pure `ACK` (0 data bytes) consumes 0 sequence numbers.
   (D) `listen()` on a TCP server is a blocking call that waits for a client connection.

<details>
<summary>Mastery Test Answer Key & Solutions</summary>

1. **(B) `5151, 1201`**: Handshake ends with A at `seq=1001`, B at `seq=5001`. A sends 200B (`1001..1200`), so B acks `1201`. B sends 150B (`5001..5150`), so A acks `5151`.
2. **11 KB**: 3 dup ACKs at `16 KB` → Reno sets `ssthresh = 8 KB`, `cwnd = 8 KB` (Congestion Avoidance). After 3 RTTs: `8 + 3(1) = 11 KB`.
3. **46 ms**: $1\text{ RTT}$ (TCP setup = 10) $+ (\text{RTT} + T_{\text{html}} = 14) + 1\text{ RTT}$ (pipelined requests = 10) $+ 4 \times 3\text{ ms}$ (images = 12) $= 10 + 14 + 10 + 12 = \mathbf{46\text{ ms}}$.
4. **(A), (C)**: (B) is false (UDP is unreliable); (D) is false (`accept()` blocks, `listen()` does not).

**Mastery Criteria**: Score $\ge 6.5 / 8$ ($\ge 80\%$) without notes.
</details>
