#!/usr/bin/env python3
"""
Generates the authoritative extracted syllabus Markdown files and
MASTER_SYLLABUS_COVERAGE.csv from a single zero-omission syllabus registry.
"""
import csv
from pathlib import Path

ROOT = Path("/home/bezaleelpaul/Downloads/GATE/GATE_COMPLETE")

# Schema: (id, paper, section, official_clause, subtopic, shared_concept_id, target_file, prereqs)
SYLLABUS_ITEMS = [
    # ==================== GATE CS ====================
    # Section 1: Engineering Mathematics
    ("CS-EM-DM-001", "CS", "1. Engineering Mathematics - Discrete Mathematics", "Propositional and first order logic.", "Propositional Logic, Equivalences & Inference", "SHARED-DM-LOGIC", "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/01_Propositional_and_First_Order_Logic.md", "Basic set notation"),
    ("CS-EM-DM-002", "CS", "1. Engineering Mathematics - Discrete Mathematics", "Propositional and first order logic.", "First-Order (Predicate) Logic, Quantifiers & Validity", "SHARED-DM-FOL", "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/01_Propositional_and_First_Order_Logic.md", "CS-EM-DM-001"),
    ("CS-EM-DM-003", "CS", "1. Engineering Mathematics - Discrete Mathematics", "Sets, relations, functions, partial orders and lattices.", "Sets, Relations, Equivalence Relations & Functions", "", "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/02_Sets_Relations_Functions.md", "Basic algebra"),
    ("CS-EM-DM-004", "CS", "1. Engineering Mathematics - Discrete Mathematics", "Sets, relations, functions, partial orders and lattices.", "Partial Orders, Hasse Diagrams & Lattices", "", "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/03_Partial_Orders_and_Lattices.md", "CS-EM-DM-003"),
    ("CS-EM-DM-005", "CS", "1. Engineering Mathematics - Discrete Mathematics", "Monoids, Groups.", "Algebraic Structures: Semigroups, Monoids, Groups & Subgroups", "", "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/04_Monoids_and_Groups.md", "CS-EM-DM-003"),
    ("CS-EM-DM-006", "CS", "1. Engineering Mathematics - Discrete Mathematics", "Graphs: connectivity, matching, colouring.", "Graph Theory: Connectivity, Euler/Hamilton, Matching & Colouring", "", "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/05_Graph_Theory.md", "CS-EM-DM-003"),
    ("CS-EM-DM-007", "CS", "1. Engineering Mathematics - Discrete Mathematics", "Combinatorics: counting, recurrence relations, generating functions.", "Counting Principles, Permutations, Combinations & Pigeonhole", "SHARED-PS-COUNT", "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/06_Combinatorics_and_Recurrences.md", "Basic arithmetic"),
    ("CS-EM-DM-008", "CS", "1. Engineering Mathematics - Discrete Mathematics", "Combinatorics: counting, recurrence relations, generating functions.", "Recurrence Relations & Generating Functions", "", "GATE_CS/Engineering_Mathematics/Discrete_Mathematics/06_Combinatorics_and_Recurrences.md", "CS-EM-DM-007"),

    ("CS-EM-LA-001", "CS", "1. Engineering Mathematics - Linear Algebra", "Matrices, determinants, system of linear equations, eigenvalues and eigenvectors, LU decomposition.", "Matrices, Determinants & Rank", "SHARED-LA-MAT", "SHARED_CONCEPTS/Linear_Algebra/01_Matrices_Determinants_Rank.md", "Basic algebra"),
    ("CS-EM-LA-002", "CS", "1. Engineering Mathematics - Linear Algebra", "Matrices, determinants, system of linear equations, eigenvalues and eigenvectors, LU decomposition.", "System of Linear Equations & Gaussian Elimination", "SHARED-LA-SYS", "SHARED_CONCEPTS/Linear_Algebra/02_Systems_of_Linear_Equations.md", "CS-EM-LA-001"),
    ("CS-EM-LA-003", "CS", "1. Engineering Mathematics - Linear Algebra", "Matrices, determinants, system of linear equations, eigenvalues and eigenvectors, LU decomposition.", "Eigenvalues, Eigenvectors & Diagonalization", "SHARED-LA-EIG", "SHARED_CONCEPTS/Linear_Algebra/03_Eigenvalues_and_Eigenvectors.md", "CS-EM-LA-001"),
    ("CS-EM-LA-004", "CS", "1. Engineering Mathematics - Linear Algebra", "Matrices, determinants, system of linear equations, eigenvalues and eigenvectors, LU decomposition.", "LU Decomposition", "SHARED-LA-LU", "SHARED_CONCEPTS/Linear_Algebra/04_Matrix_Decompositions_LU_SVD.md", "CS-EM-LA-002"),

    ("CS-EM-CA-001", "CS", "1. Engineering Mathematics - Calculus", "Limits, continuity and differentiability, Maxima and minima, Mean value theorem, Integration.", "Limits, Continuity & Differentiability", "SHARED-CA-LCD", "SHARED_CONCEPTS/Calculus/01_Limits_Continuity_Differentiability.md", "Pre-calculus"),
    ("CS-EM-CA-002", "CS", "1. Engineering Mathematics - Calculus", "Limits, continuity and differentiability, Maxima and minima, Mean value theorem, Integration.", "Mean Value Theorems & Taylor Series", "SHARED-CA-MVT", "SHARED_CONCEPTS/Calculus/02_Mean_Value_Theorem_and_Taylor_Series.md", "CS-EM-CA-001"),
    ("CS-EM-CA-003", "CS", "1. Engineering Mathematics - Calculus", "Limits, continuity and differentiability, Maxima and minima, Mean value theorem, Integration.", "Maxima and Minima", "SHARED-CA-OPT", "SHARED_CONCEPTS/Calculus/03_Maxima_Minima_and_Optimization.md", "CS-EM-CA-001"),
    ("CS-EM-CA-004", "CS", "1. Engineering Mathematics - Calculus", "Limits, continuity and differentiability, Maxima and minima, Mean value theorem, Integration.", "Definite & Indefinite Integration", "", "GATE_CS/Engineering_Mathematics/Calculus/01_Integration.md", "CS-EM-CA-001"),

    ("CS-EM-PS-001", "CS", "1. Engineering Mathematics - Probability and Statistics", "Conditional probability and Bayes theorem.", "Probability Axioms, Conditional Probability & Bayes Theorem", "SHARED-PS-BAYES", "SHARED_CONCEPTS/Probability_and_Statistics/01_Probability_Axioms_and_Bayes.md", "CS-EM-DM-007"),
    ("CS-EM-PS-002", "CS", "1. Engineering Mathematics - Probability and Statistics", "Random variables, Uniform, normal, exponential, Poisson and binomial distributions.", "Random Variables, PMF, PDF & CDF", "SHARED-PS-RV", "SHARED_CONCEPTS/Probability_and_Statistics/02_Random_Variables_and_Expectation.md", "CS-EM-PS-001"),
    ("CS-EM-PS-003", "CS", "1. Engineering Mathematics - Probability and Statistics", "Random variables, Uniform, normal, exponential, Poisson and binomial distributions.", "Standard Distributions (Uniform, Binomial, Poisson, Exponential, Normal)", "SHARED-PS-DIST", "SHARED_CONCEPTS/Probability_and_Statistics/03_Standard_Distributions.md", "CS-EM-PS-002"),
    ("CS-EM-PS-004", "CS", "1. Engineering Mathematics - Probability and Statistics", "Mean, median, mode and standard deviation.", "Descriptive Statistics: Mean, Median, Mode, Variance & Std Dev", "SHARED-PS-DESC", "SHARED_CONCEPTS/Probability_and_Statistics/02_Random_Variables_and_Expectation.md", "CS-EM-PS-002"),

    # Section 2: Digital Logic
    ("CS-DL-001", "CS", "2. Digital Logic", "Boolean algebra and minimization – algebraic technique, Karnaugh map, tabular method.", "Boolean Algebra & Algebraic Minimization", "", "GATE_CS/Digital_Logic/01_Boolean_Algebra_and_Minimization.md", "CS-EM-DM-001"),
    ("CS-DL-002", "CS", "2. Digital Logic", "Boolean algebra and minimization – algebraic technique, Karnaugh map, tabular method.", "Karnaugh Maps (K-Maps) & Tabular (Quine-McCluskey) Method", "", "GATE_CS/Digital_Logic/01_Boolean_Algebra_and_Minimization.md", "CS-DL-001"),
    ("CS-DL-003", "CS", "2. Digital Logic", "Design of combinational and sequential circuits.", "Combinational Circuits (MUX, Decoder, Adder, Comparator)", "", "GATE_CS/Digital_Logic/02_Combinational_Circuits.md", "CS-DL-002"),
    ("CS-DL-004", "CS", "2. Digital Logic", "Design of combinational and sequential circuits.", "Sequential Circuits (Latches, Flip-Flops, Counters, Registers, FSM)", "", "GATE_CS/Digital_Logic/03_Sequential_Circuits.md", "CS-DL-003"),
    ("CS-DL-005", "CS", "2. Digital Logic", "Number representation and arithmetic (fixed and floating point).", "Number Systems, Complements & Fixed-Point Arithmetic", "", "GATE_CS/Digital_Logic/04_Number_Representation_and_Arithmetic.md", "Basic binary"),
    ("CS-DL-006", "CS", "2. Digital Logic", "Number representation and arithmetic (fixed and floating point).", "IEEE 754 Floating-Point Representation & Arithmetic", "", "GATE_CS/Digital_Logic/04_Number_Representation_and_Arithmetic.md", "CS-DL-005"),

    # Section 3: COA
    ("CS-COA-001", "CS", "3. Computer Organization and Architecture", "Instruction set and addressing modes.", "Machine Instructions, Formats & Addressing Modes", "", "GATE_CS/COA/01_Instruction_Set_and_Addressing_Modes.md", "CS-DL-005"),
    ("CS-COA-002", "CS", "3. Computer Organization and Architecture", "Design of arithmetic and logic unit (ALU).", "ALU Design (Adders, Multipliers, Booth's Algorithm)", "", "GATE_CS/COA/02_ALU_and_Control_Unit.md", "CS-DL-003, CS-DL-005"),
    ("CS-COA-003", "CS", "3. Computer Organization and Architecture", "Design of control unit – hardwired and microprogrammed.", "Control Unit Design: Hardwired vs Microprogrammed", "", "GATE_CS/COA/02_ALU_and_Control_Unit.md", "CS-COA-001"),
    ("CS-COA-004", "CS", "3. Computer Organization and Architecture", "Memory interfacing and hierarchy: performance, cache memory mapping.", "Memory Hierarchy, Performance & Cache Mapping/Replacement", "", "GATE_CS/COA/03_Memory_Hierarchy_and_Cache.md", "CS-DL-003"),
    ("CS-COA-005", "CS", "3. Computer Organization and Architecture", "I/O interface (interrupt and DMA).", "I/O Interfaces: Programmed, Interrupt-Driven & DMA", "", "GATE_CS/COA/04_IO_Interface_and_Pipelining.md", "CS-COA-001"),
    ("CS-COA-006", "CS", "3. Computer Organization and Architecture", "Instruction pipelining, pipeline hazards.", "Instruction Pipelining, Speedup & Pipeline Hazards (Structural, Data, Control)", "", "GATE_CS/COA/04_IO_Interface_and_Pipelining.md", "CS-COA-001"),

    # Section 4: Programming and Data Structures
    ("CS-PDS-001", "CS", "4. Programming and Data Structures", "Programming in C.", "C Fundamentals, Types, Operators, Control Flow, Pointers & Memory", "", "GATE_CS/Programming_and_Data_Structures/01_C_Programming_and_Pointers.md", "None"),
    ("CS-PDS-002", "CS", "4. Programming and Data Structures", "Recursion.", "Recursion, Call Stack & Activation Records", "", "GATE_CS/Programming_and_Data_Structures/02_Recursion.md", "CS-PDS-001"),
    ("CS-PDS-003", "CS", "4. Programming and Data Structures", "Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs.", "Arrays & Strings (Row/Column Major, Pointer Arithmetic)", "", "GATE_CS/Programming_and_Data_Structures/03_Arrays_Stacks_Queues_LinkedLists.md", "CS-PDS-001"),
    ("CS-PDS-004", "CS", "4. Programming and Data Structures", "Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs.", "Stacks & Queues (Applications, Circular Queue)", "SHARED-ADS-SQ", "SHARED_CONCEPTS/Algorithms_and_DS/01_Linear_Data_Structures.md", "CS-PDS-003"),
    ("CS-PDS-005", "CS", "4. Programming and Data Structures", "Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs.", "Linked Lists (Singly, Doubly, Circular)", "SHARED-ADS-LL", "SHARED_CONCEPTS/Algorithms_and_DS/01_Linear_Data_Structures.md", "CS-PDS-001"),
    ("CS-PDS-006", "CS", "4. Programming and Data Structures", "Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs.", "Trees & Binary Trees (Traversals, Properties)", "SHARED-ADS-TREE", "SHARED_CONCEPTS/Algorithms_and_DS/02_Trees_BST_and_Heaps.md", "CS-PDS-002"),
    ("CS-PDS-007", "CS", "4. Programming and Data Structures", "Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs.", "Binary Search Trees (BST) & AVL Trees", "SHARED-ADS-BST", "SHARED_CONCEPTS/Algorithms_and_DS/02_Trees_BST_and_Heaps.md", "CS-PDS-006"),
    ("CS-PDS-008", "CS", "4. Programming and Data Structures", "Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs.", "Binary Heaps & Priority Queues", "", "SHARED_CONCEPTS/Algorithms_and_DS/02_Trees_BST_and_Heaps.md", "CS-PDS-006"),
    ("CS-PDS-009", "CS", "4. Programming and Data Structures", "Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs.", "Graph Representations (Adjacency Matrix/List)", "SHARED-ADS-GRAPH", "SHARED_CONCEPTS/Algorithms_and_DS/03_Graphs_and_Traversals.md", "CS-EM-DM-006"),

    # Section 5: Algorithms
    ("CS-ALG-001", "CS", "5. Algorithms", "Asymptotic worst case time and space complexity.", "Asymptotic Analysis (O, Omega, Theta) & Recurrences", "SHARED-ADS-ASYM", "GATE_CS/Algorithms/01_Asymptotic_Analysis_and_Sorting.md", "CS-EM-DM-008"),
    ("CS-ALG-002", "CS", "5. Algorithms", "Searching, sorting, hashing.", "Searching (Linear, Binary) & Sorting (Insertion, Merge, Quick, Heap, Counting)", "SHARED-ADS-SORT", "GATE_CS/Algorithms/01_Asymptotic_Analysis_and_Sorting.md", "CS-ALG-001"),
    ("CS-ALG-003", "CS", "5. Algorithms", "Searching, sorting, hashing.", "Hashing (Collision Resolution, Open Addressing, Chaining)", "SHARED-ADS-HASH", "SHARED_CONCEPTS/Algorithms_and_DS/04_Hashing.md", "CS-EM-PS-001"),
    ("CS-ALG-004", "CS", "5. Algorithms", "Algorithm design techniques: greedy, dynamic programming and divide‐and‐conquer.", "Divide-and-Conquer", "", "GATE_CS/Algorithms/02_Divide_Conquer_Greedy_DP.md", "CS-ALG-001"),
    ("CS-ALG-005", "CS", "5. Algorithms", "Algorithm design techniques: greedy, dynamic programming and divide‐and‐conquer.", "Greedy Algorithms (Huffman, Fractional Knapsack, Activity Selection)", "", "GATE_CS/Algorithms/02_Divide_Conquer_Greedy_DP.md", "CS-PDS-008"),
    ("CS-ALG-006", "CS", "5. Algorithms", "Algorithm design techniques: greedy, dynamic programming and divide‐and‐conquer.", "Dynamic Programming (LCS, 0/1 Knapsack, Matrix Chain, Optimal BST)", "", "GATE_CS/Algorithms/02_Divide_Conquer_Greedy_DP.md", "CS-PDS-002"),
    ("CS-ALG-007", "CS", "5. Algorithms", "Graph traversals, minimum spanning trees, shortest paths.", "Graph Traversals (BFS, DFS, Topological Sort, SCC)", "SHARED-ADS-TRAV", "SHARED_CONCEPTS/Algorithms_and_DS/03_Graphs_and_Traversals.md", "CS-PDS-009"),
    ("CS-ALG-008", "CS", "5. Algorithms", "Graph traversals, minimum spanning trees, shortest paths.", "Minimum Spanning Trees (Kruskal, Prim)", "", "GATE_CS/Algorithms/03_Graph_Algorithms_MST_Shortest_Paths.md", "CS-ALG-007"),
    ("CS-ALG-009", "CS", "5. Algorithms", "Graph traversals, minimum spanning trees, shortest paths.", "Shortest Paths (Dijkstra, Bellman-Ford, Floyd-Warshall)", "SHARED-ADS-SP", "GATE_CS/Algorithms/03_Graph_Algorithms_MST_Shortest_Paths.md", "CS-ALG-007"),

    # Section 6: Theory of Computation
    ("CS-TOC-001", "CS", "6. Theory of Computation", "Regular expressions and finite automata.", "DFA, NFA, Epsilon-NFA, Minimization & Equivalence", "", "GATE_CS/Theory_of_Computation/01_Finite_Automata_and_Regular_Languages.md", "CS-EM-DM-003"),
    ("CS-TOC-002", "CS", "6. Theory of Computation", "Regular expressions and finite automata.", "Regular Expressions, Arden's Theorem & Closure Properties", "", "GATE_CS/Theory_of_Computation/01_Finite_Automata_and_Regular_Languages.md", "CS-TOC-001"),
    ("CS-TOC-003", "CS", "6. Theory of Computation", "Regular and context-free languages, pumping lemma.", "Pumping Lemma & Decision Properties of Regular Languages", "", "GATE_CS/Theory_of_Computation/01_Finite_Automata_and_Regular_Languages.md", "CS-TOC-002"),
    ("CS-TOC-004", "CS", "6. Theory of Computation", "Context-free grammars and push-down automata.", "Context-Free Grammars (CFG), Normal Forms (CNF/GNF) & Ambiguity", "", "GATE_CS/Theory_of_Computation/02_CFG_PDA_and_CFL.md", "CS-TOC-001"),
    ("CS-TOC-005", "CS", "6. Theory of Computation", "Context-free grammars and push-down automata.", "Pushdown Automata (DPDA, NPDA) & CFL Pumping Lemma/Closure", "", "GATE_CS/Theory_of_Computation/02_CFG_PDA_and_CFL.md", "CS-TOC-004"),
    ("CS-TOC-006", "CS", "6. Theory of Computation", "Turing machines and undecidability.", "Turing Machines, Recursively Enumerable Languages, Decidability & Rice's Theorem", "", "GATE_CS/Theory_of_Computation/03_Turing_Machines_and_Undecidability.md", "CS-TOC-005"),

    # Section 7: Compiler Design
    ("CS-CD-001", "CS", "7. Compiler Design", "Lexical analysis, parsing, syntax-directed translation.", "Lexical Analysis (Tokens, Lexemes, Regular Definitions)", "", "GATE_CS/Compiler_Design/01_Lexical_Analysis_and_Parsing.md", "CS-TOC-002"),
    ("CS-CD-002", "CS", "7. Compiler Design", "Lexical analysis, parsing, syntax-directed translation.", "Top-Down Parsing (LL(1), FIRST/FOLLOW) & Bottom-Up Parsing (LR(0), SLR, LALR, CLR)", "", "GATE_CS/Compiler_Design/01_Lexical_Analysis_and_Parsing.md", "CS-TOC-004"),
    ("CS-CD-003", "CS", "7. Compiler Design", "Lexical analysis, parsing, syntax-directed translation.", "Syntax-Directed Translation (S-attributed & L-attributed)", "", "GATE_CS/Compiler_Design/02_SDT_Runtime_and_ICG.md", "CS-CD-002"),
    ("CS-CD-004", "CS", "7. Compiler Design", "Runtime environments.", "Runtime Environments (Activation Records, Static/Dynamic Scoping, Parameter Passing)", "", "GATE_CS/Compiler_Design/02_SDT_Runtime_and_ICG.md", "CS-PDS-002"),
    ("CS-CD-005", "CS", "7. Compiler Design", "Intermediate code generation.", "Intermediate Code Generation (Three-Address Code, DAGs, SSA)", "", "GATE_CS/Compiler_Design/02_SDT_Runtime_and_ICG.md", "CS-CD-003"),
    ("CS-CD-006", "CS", "7. Compiler Design", "Local optimisation, Data flow analyses: constant propagation, liveness analysis, common sub expression elimination.", "Local Optimization & Data Flow Analysis (Constant Propagation, Liveness, CSE)", "", "GATE_CS/Compiler_Design/03_Optimization_and_Data_Flow.md", "CS-CD-005"),

    # Section 8: Operating Systems
    ("CS-OS-001", "CS", "8. Operating System", "System calls, processes, threads, inter‐process communication, concurrency and synchronization.", "OS Basics, System Calls, Processes & Threads", "", "GATE_CS/Operating_Systems/01_Processes_Threads_and_Scheduling.md", "CS-COA-005"),
    ("CS-OS-002", "CS", "8. Operating System", "CPU and I/O scheduling.", "CPU Scheduling (FCFS, SJF, SRTF, RR, Priority) & I/O Scheduling", "", "GATE_CS/Operating_Systems/01_Processes_Threads_and_Scheduling.md", "CS-OS-001"),
    ("CS-OS-003", "CS", "8. Operating System", "System calls, processes, threads, inter‐process communication, concurrency and synchronization.", "IPC, Critical Section, Mutex, Semaphores & Classical Sync Problems", "", "GATE_CS/Operating_Systems/02_Synchronization_and_Deadlock.md", "CS-OS-001"),
    ("CS-OS-004", "CS", "8. Operating System", "Deadlock.", "Deadlock (Conditions, RAG, Banker's Algorithm, Prevention/Avoidance/Detection)", "", "GATE_CS/Operating_Systems/02_Synchronization_and_Deadlock.md", "CS-OS-003"),
    ("CS-OS-005", "CS", "8. Operating System", "Memory management and virtual memory.", "Memory Management (Contiguous, Paging, Segmentation, Multi-level Paging, TLB)", "", "GATE_CS/Operating_Systems/03_Memory_Management_and_Virtual_Memory.md", "CS-COA-004"),
    ("CS-OS-006", "CS", "8. Operating System", "Memory management and virtual memory.", "Virtual Memory (Demand Paging, Page Replacement, Thrashing)", "", "GATE_CS/Operating_Systems/03_Memory_Management_and_Virtual_Memory.md", "CS-OS-005"),
    ("CS-OS-007", "CS", "8. Operating System", "File systems.", "File Systems (Allocation Methods, Free Space, Inodes, Disk Scheduling)", "", "GATE_CS/Operating_Systems/04_File_Systems.md", "CS-OS-001"),

    # Section 9: Databases
    ("CS-DB-001", "CS", "9. Databases", "ER‐model.", "ER Model & ER-to-Relational Mapping", "SHARED-DB-ER", "SHARED_CONCEPTS/Databases/01_ER_Model_and_Relational_Model.md", "CS-EM-DM-003"),
    ("CS-DB-002", "CS", "9. Databases", "Relational model: relational algebra, tuple calculus, SQL.", "Relational Algebra, Tuple Relational Calculus & SQL", "SHARED-DB-REL", "SHARED_CONCEPTS/Databases/02_Relational_Algebra_TRC_SQL.md", "CS-DB-001"),
    ("CS-DB-003", "CS", "9. Databases", "Integrity constraints, normal forms.", "Functional Dependencies, Integrity Constraints & Normalization (1NF-BCNF, 3NF)", "SHARED-DB-NORM", "SHARED_CONCEPTS/Databases/03_Normalization_and_Normal_Forms.md", "CS-DB-001"),
    ("CS-DB-004", "CS", "9. Databases", "File organization, indexing (e.g., B and B+ trees).", "File Organization, Indexing, B-Trees & B+ Trees", "SHARED-DB-IDX", "SHARED_CONCEPTS/Databases/04_Indexing_B_and_BPlus_Trees.md", "CS-PDS-006"),
    ("CS-DB-005", "CS", "9. Databases", "Transactions and concurrency control.", "Transactions, ACID, Serializability (Conflict/View), Recoverability, 2PL & Timestamping", "", "GATE_CS/Databases/01_Transactions_and_Concurrency_Control.md", "CS-DB-002"),

    # Section 10: Computer Networks
    ("CS-CN-001", "CS", "10. Computer Networks", "Principles of Layering; Basics of switching (circuit, packet and virtual circuit) and performance metrics;", "Layering (OSI/TCP-IP), Switching & Network Performance Metrics (Delay, Throughput)", "", "GATE_CS/Computer_Networks/01_Layering_Switching_and_DLL.md", "None"),
    ("CS-CN-002", "CS", "10. Computer Networks", "Data link layer: error detection, Medium Access Control, Ethernet;", "Data Link Layer: Framing, Error Detection (CRC), Flow Control (Stop-Wait, GBN, SR)", "", "GATE_CS/Computer_Networks/01_Layering_Switching_and_DLL.md", "CS-CN-001"),
    ("CS-CN-003", "CS", "10. Computer Networks", "Data link layer: error detection, Medium Access Control, Ethernet;", "MAC Protocols (ALOHA, CSMA/CD) & Ethernet", "", "GATE_CS/Computer_Networks/01_Layering_Switching_and_DLL.md", "CS-CN-002"),
    ("CS-CN-004", "CS", "10. Computer Networks", "Distance vector and link state routing;", "Network Layer Routing: Distance Vector (Bellman-Ford) & Link State (Dijkstra)", "", "GATE_CS/Computer_Networks/02_Network_Layer_IPv4_and_Routing.md", "CS-ALG-009"),
    ("CS-CN-005", "CS", "10. Computer Networks", "IPv4 - Fragmentation, CIDR Notation, Network Address Translation;", "IPv4 Addressing, Subnetting, CIDR, Fragmentation & NAT", "", "GATE_CS/Computer_Networks/02_Network_Layer_IPv4_and_Routing.md", "CS-DL-005"),
    ("CS-CN-006", "CS", "10. Computer Networks", "TCP- flow control and congestion control, socket API;", "Transport Layer: UDP, TCP (3-Way Handshake, Flow Control, Congestion Control, Socket API)", "", "GATE_CS/Computer_Networks/03_Transport_TCP_and_Application_DNS_HTTP.md", "CS-CN-002"),
    ("CS-CN-007", "CS", "10. Computer Networks", "DNS and HTTP.", "Application Layer: DNS & HTTP", "", "GATE_CS/Computer_Networks/03_Transport_TCP_and_Application_DNS_HTTP.md", "CS-CN-006"),

    # ==================== GATE DA ====================
    # Section 1: Probability and Statistics
    ("DA-PS-001", "DA", "1. Probability and Statistics", "Counting (permutation and combinations), probability axioms, Sample space, events, independent events, mutually exclusive events,", "Counting (Permutations & Combinations), Axioms, Sample Space & Events", "SHARED-PS-COUNT", "SHARED_CONCEPTS/Probability_and_Statistics/01_Probability_Axioms_and_Bayes.md", "Basic algebra"),
    ("DA-PS-002", "DA", "1. Probability and Statistics", "marginal, conditional and joint probability, Bayes Theorem,", "Marginal, Conditional, Joint Probability & Bayes Theorem", "SHARED-PS-BAYES", "SHARED_CONCEPTS/Probability_and_Statistics/01_Probability_Axioms_and_Bayes.md", "DA-PS-001"),
    ("DA-PS-003", "DA", "1. Probability and Statistics", "conditional expectation and variance, mean, median, mode and standard deviation, correlation, and covariance,", "Expectation, Conditional Expectation, Variance, Covariance, Correlation & Descriptive Stats", "SHARED-PS-DESC", "SHARED_CONCEPTS/Probability_and_Statistics/02_Random_Variables_and_Expectation.md", "DA-PS-002"),
    ("DA-PS-004", "DA", "1. Probability and Statistics", "random variables, discrete random variables and probability mass functions, uniform, Bernoulli, binomial distribution,", "Discrete Random Variables, PMF, Uniform, Bernoulli & Binomial Distributions", "SHARED-PS-RV", "SHARED_CONCEPTS/Probability_and_Statistics/03_Standard_Distributions.md", "DA-PS-003"),
    ("DA-PS-005", "DA", "1. Probability and Statistics", "Continuous random variables and probability distribution function, uniform, exponential, Poisson, normal, standard normal, t-distribution, chi-squared distributions, cumulative distribution function, Conditional PDF,", "Continuous RVs, PDF, CDF, Conditional PDF & Distributions (Uniform, Exp, Poisson, Normal, t, Chi-Sq)", "SHARED-PS-DIST", "SHARED_CONCEPTS/Probability_and_Statistics/03_Standard_Distributions.md", "DA-PS-004"),
    ("DA-PS-006", "DA", "1. Probability and Statistics", "Central limit theorem, confidence interval, z-test, t-test, chi-squared test.", "Central Limit Theorem, Confidence Intervals & Hypothesis Testing (z, t, Chi-Squared)", "", "GATE_DA/Probability_and_Statistics/01_CLT_Confidence_Intervals_and_Hypothesis_Testing.md", "DA-PS-005"),

    # Section 2: Linear Algebra
    ("DA-LA-001", "DA", "2. Linear Algebra", "Vector space, subspaces, linear dependence and independence of vectors,", "Vector Spaces, Subspaces, Basis, Dimension & Linear Independence", "", "GATE_DA/Linear_Algebra/01_Vector_Spaces_and_Subspaces.md", "Basic algebra"),
    ("DA-LA-002", "DA", "2. Linear Algebra", "matrices, projection matrix, orthogonal matrix, idempotent matrix, partition matrix and their properties, quadratic forms,", "Special Matrices (Projection, Orthogonal, Idempotent, Partition) & Quadratic Forms", "SHARED-LA-MAT", "SHARED_CONCEPTS/Linear_Algebra/01_Matrices_Determinants_Rank.md", "DA-LA-001"),
    ("DA-LA-003", "DA", "2. Linear Algebra", "systems of linear equations and solutions; Gaussian elimination,", "Systems of Linear Equations & Gaussian Elimination", "SHARED-LA-SYS", "SHARED_CONCEPTS/Linear_Algebra/02_Systems_of_Linear_Equations.md", "DA-LA-002"),
    ("DA-LA-004", "DA", "2. Linear Algebra", "determinant, rank, nullity, projections,", "Determinant, Rank, Nullity (Rank-Nullity Theorem) & Orthogonal Projections", "", "GATE_DA/Linear_Algebra/01_Vector_Spaces_and_Subspaces.md", "DA-LA-001"),
    ("DA-LA-005", "DA", "2. Linear Algebra", "eigenvalues and eigenvectors,", "Eigenvalues, Eigenvectors & Spectral Theorem", "SHARED-LA-EIG", "SHARED_CONCEPTS/Linear_Algebra/03_Eigenvalues_and_Eigenvectors.md", "DA-LA-004"),
    ("DA-LA-006", "DA", "2. Linear Algebra", "LU decomposition, singular value decomposition.", "LU Decomposition & Singular Value Decomposition (SVD)", "SHARED-LA-LU", "SHARED_CONCEPTS/Linear_Algebra/04_Matrix_Decompositions_LU_SVD.md", "DA-LA-005"),

    # Section 3: Calculus and Optimization
    ("DA-CO-001", "DA", "3. Calculus and Optimization", "Functions of a single variable, limit, continuity and differentiability,", "Limits, Continuity & Differentiability (Single Variable)", "SHARED-CA-LCD", "SHARED_CONCEPTS/Calculus/01_Limits_Continuity_Differentiability.md", "Pre-calculus"),
    ("DA-CO-002", "DA", "3. Calculus and Optimization", "Taylor series,", "Taylor Series & Approximations", "SHARED-CA-MVT", "SHARED_CONCEPTS/Calculus/02_Mean_Value_Theorem_and_Taylor_Series.md", "DA-CO-001"),
    ("DA-CO-003", "DA", "3. Calculus and Optimization", "maxima and minima, optimization involving a single variable.", "Maxima, Minima & Single-Variable Optimization (Convexity, Gradient Descent Intuition)", "SHARED-CA-OPT", "SHARED_CONCEPTS/Calculus/03_Maxima_Minima_and_Optimization.md", "DA-CO-002"),

    # Section 4: Programming, Data Structures and Algorithms
    ("DA-PDA-001", "DA", "4. Programming, Data Structures and Algorithms", "Programming in Python,", "Python Fundamentals, Data Types, Control Flow, Functions, Scoping & OOP", "", "GATE_DA/Programming_and_Algorithms/01_Python_Programming.md", "None"),
    ("DA-PDA-002", "DA", "4. Programming, Data Structures and Algorithms", "basic data structures: stacks, queues, linked lists, trees, hash tables;", "Linear DS (Stacks, Queues, Linked Lists), Trees & Hash Tables", "SHARED-ADS-SQ", "SHARED_CONCEPTS/Algorithms_and_DS/01_Linear_Data_Structures.md", "DA-PDA-001"),
    ("DA-PDA-003", "DA", "4. Programming, Data Structures and Algorithms", "Search algorithms: linear search and binary search, basic sorting algorithms: selection sort, bubble sort and insertion sort;", "Linear/Binary Search & Basic Sorting (Selection, Bubble, Insertion)", "SHARED-ADS-SORT", "GATE_DA/Programming_and_Algorithms/02_Searching_Sorting_and_Graphs.md", "DA-PDA-002"),
    ("DA-PDA-004", "DA", "4. Programming, Data Structures and Algorithms", "divide and conquer: mergesort, quicksort;", "Divide and Conquer: Mergesort & Quicksort", "SHARED-ADS-SORT", "GATE_DA/Programming_and_Algorithms/02_Searching_Sorting_and_Graphs.md", "DA-PDA-003"),
    ("DA-PDA-005", "DA", "4. Programming, Data Structures and Algorithms", "introduction to graph theory; basic graph algorithms: traversals and shortest path.", "Graph Theory, Traversals (BFS/DFS) & Shortest Path Algorithms", "SHARED-ADS-TRAV", "SHARED_CONCEPTS/Algorithms_and_DS/03_Graphs_and_Traversals.md", "DA-PDA-002"),

    # Section 5: Database Management and Warehousing
    ("DA-DBW-001", "DA", "5. Database Management and Warehousing", "ER-model, relational model: relational algebra, tuple calculus, SQL,", "ER Model, Relational Algebra, Tuple Calculus & SQL", "SHARED-DB-ER", "SHARED_CONCEPTS/Databases/01_ER_Model_and_Relational_Model.md", "None"),
    ("DA-DBW-002", "DA", "5. Database Management and Warehousing", "integrity constraints, normal form,", "Integrity Constraints & Normal Forms", "SHARED-DB-NORM", "SHARED_CONCEPTS/Databases/03_Normalization_and_Normal_Forms.md", "DA-DBW-001"),
    ("DA-DBW-003", "DA", "5. Database Management and Warehousing", "file organization, indexing,", "File Organization & Indexing", "SHARED-DB-IDX", "SHARED_CONCEPTS/Databases/04_Indexing_B_and_BPlus_Trees.md", "DA-DBW-001"),
    ("DA-DBW-004", "DA", "5. Database Management and Warehousing", "data types, data transformation such as normalization, discretization, sampling, compression;", "Data Types & Data Transformation (Normalization, Discretization, Sampling, Compression)", "", "GATE_DA/Database_Management/01_Data_Transformation_and_Warehousing.md", "DA-PS-003"),
    ("DA-DBW-005", "DA", "5. Database Management and Warehousing", "data warehouse modelling: schema for multidimensional data models, concept hierarchies, measures: categorization and computations.", "Data Warehousing: Star/Snowflake/Fact Constellation Schemas, Concept Hierarchies & Measures", "", "GATE_DA/Database_Management/01_Data_Transformation_and_Warehousing.md", "DA-DBW-001"),

    # Section 6: Machine Learning
    ("DA-ML-001", "DA", "6. Machine Learning", "Supervised Learning: regression and classification problems, simple linear regression, multiple linear regression, ridge regression,", "Linear Regression (Simple, Multiple, OLS) & Ridge Regression (L2)", "", "GATE_DA/Machine_Learning/01_Linear_and_Logistic_Regression.md", "DA-LA-003, DA-CO-003"),
    ("DA-ML-002", "DA", "6. Machine Learning", "logistic regression,", "Logistic Regression, Odds, Cross-Entropy & MLE", "", "GATE_DA/Machine_Learning/01_Linear_and_Logistic_Regression.md", "DA-ML-001"),
    ("DA-ML-003", "DA", "6. Machine Learning", "k-nearest neighbour, naive Bayes classifier, linear discriminant analysis,", "k-NN, Naive Bayes Classifier & Linear Discriminant Analysis (LDA)", "", "GATE_DA/Machine_Learning/02_KNN_NaiveBayes_LDA_and_SVM.md", "DA-PS-002, DA-LA-005"),
    ("DA-ML-004", "DA", "6. Machine Learning", "support vector machine,", "Support Vector Machines (Hard/Soft Margin, Dual, Kernels)", "", "GATE_DA/Machine_Learning/02_KNN_NaiveBayes_LDA_and_SVM.md", "DA-LA-004, DA-CO-003"),
    ("DA-ML-005", "DA", "6. Machine Learning", "decision trees,", "Decision Trees (ID3, Gini, Entropy, Information Gain, Pruning)", "", "GATE_DA/Machine_Learning/03_Decision_Trees_Model_Eval_and_NN.md", "DA-PS-001"),
    ("DA-ML-006", "DA", "6. Machine Learning", "bias-variance trade-off, cross-validation methods such as leave-one-out (LOO) cross-validation, k-folds cross-validation,", "Bias-Variance Trade-off, Cross-Validation (LOO, k-Fold) & Evaluation Metrics", "", "GATE_DA/Machine_Learning/03_Decision_Trees_Model_Eval_and_NN.md", "DA-ML-001"),
    ("DA-ML-007", "DA", "6. Machine Learning", "multi-layer perceptron, feed-forward neural network;", "Multi-Layer Perceptron (MLP), Activations & Backpropagation", "", "GATE_DA/Machine_Learning/03_Decision_Trees_Model_Eval_and_NN.md", "DA-ML-002, DA-CO-003"),
    ("DA-ML-008", "DA", "6. Machine Learning", "Unsupervised Learning: clustering algorithms, k-means/k-medoid, hierarchical clustering, top-down, bottom-up: single-linkage, multiple-linkage,", "Clustering: k-Means, k-Medoids, Hierarchical (Agglomerative/Divisive, Single/Complete/Average Linkage)", "", "GATE_DA/Machine_Learning/04_Clustering_and_PCA.md", "DA-LA-001"),
    ("DA-ML-009", "DA", "6. Machine Learning", "dimensionality reduction, principal component analysis.", "Dimensionality Reduction & Principal Component Analysis (PCA)", "", "GATE_DA/Machine_Learning/04_Clustering_and_PCA.md", "DA-LA-005, DA-LA-006"),

    # Section 7: AI
    ("DA-AI-001", "DA", "7. AI", "Search: informed, uninformed, adversarial;", "Search: Uninformed (BFS, DFS, UCS, IDS), Informed (Greedy, A*, Heuristics) & Adversarial (Minimax, Alpha-Beta)", "", "GATE_DA/Artificial_Intelligence/01_Search_and_Logic.md", "DA-PDA-005"),
    ("DA-AI-002", "DA", "7. AI", "logic, propositional, predicate;", "Propositional & Predicate Logic, Resolution & Unification", "SHARED-DM-LOGIC", "GATE_DA/Artificial_Intelligence/01_Search_and_Logic.md", "CS-EM-DM-001"),
    ("DA-AI-003", "DA", "7. AI", "reasoning under uncertainty topics — conditional independence representation, exact inference through variable elimination, and approximate inference through sampling.", "Bayesian Networks, Conditional Independence, Variable Elimination & Sampling (Rejection, Likelihood Weighting, Gibbs)", "", "GATE_DA/Artificial_Intelligence/02_Reasoning_Under_Uncertainty.md", "DA-PS-002"),

    # ==================== GENERAL APTITUDE ====================
    ("GA-VA-001", "GA", "1. Verbal Aptitude", "Basic English grammar: tenses, articles, adjectives, prepositions, conjunctions, verb-noun agreement, and other parts of speech.", "English Grammar & Sentence Correction", "", "GENERAL_APTITUDE/01_Verbal_Aptitude.md", "None"),
    ("GA-VA-002", "GA", "1. Verbal Aptitude", "Basic vocabulary: words, idioms, and phrases in context. Reading and comprehension, Narrative sequencing.", "Vocabulary, Reading Comprehension & Narrative Sequencing", "", "GENERAL_APTITUDE/01_Verbal_Aptitude.md", "None"),
    ("GA-QA-001", "GA", "2. Quantitative Aptitude", "Data interpretation: data graphs (bar graphs, pie charts, and other graphs representing data), 2-and 3-dimensional plots, maps, and tables.", "Data Interpretation & Graph Reading", "", "GENERAL_APTITUDE/02_Quantitative_and_Analytical_Aptitude.md", "Basic math"),
    ("GA-QA-002", "GA", "2. Quantitative Aptitude", "Numerical computation and estimation: ratios, percentages, powers, exponents and logarithms, permutations and combinations, and series. Mensuration and geometry, Elementary statistics and probability.", "Numerical Computation, Ratios, Logarithms, Mensuration & Elementary Probability", "", "GENERAL_APTITUDE/02_Quantitative_and_Analytical_Aptitude.md", "Basic math"),
    ("GA-AA-001", "GA", "3. Analytical Aptitude", "Logic: deduction and induction, Analogy, Numerical relations and reasoning.", "Deduction, Induction, Analogy & Numerical Reasoning", "", "GENERAL_APTITUDE/02_Quantitative_and_Analytical_Aptitude.md", "None"),
    ("GA-SA-001", "GA", "4. Spatial Aptitude", "Transformation of shapes: translation, rotation, scaling, mirroring, assembling, and grouping paper folding, cutting, and patterns in 2 and 3 dimensions.", "2D/3D Spatial Transformations, Paper Folding & Cutting", "", "GENERAL_APTITUDE/03_Spatial_Aptitude.md", "None"),
]

# Write MASTER_SYLLABUS_COVERAGE.csv
csv_path = ROOT / "MASTER_SYLLABUS_COVERAGE.csv"
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["syllabus_id", "paper", "section", "official_clause", "subtopic", "shared_concept_id", "target_file", "prerequisites", "status", "pyq_count", "practice_count", "last_verified"])
    for row in SYLLABUS_ITEMS:
        writer.writerow([*row, "NOT RESEARCHED", 0, 0, "2026-12-06"])

def write_extracted(paper_code, title, out_name):
    items = [r for r in SYLLABUS_ITEMS if r[1] == paper_code]
    lines = [
        f"# {title} — Extracted Official Syllabus (GATE 2027 Baseline)",
        "",
        "> **Source**: IIT Madras GATE 2027 Official Syllabus PDF (`OFFICIAL_SOURCES/GATE_{paper_code}_Official_Syllabus.pdf`).",
        "> **Zero-Omission Policy**: Every official clause is preserved verbatim and mapped to a traceable Syllabus ID.",
        "",
        "| Syllabus ID | Section | Official Clause (Verbatim) | Subtopic Breakdown | Target File |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for sid, _, sec, clause, sub, shared, target, prereq in items:
        lines.append(f"| `{sid}` | {sec} | {clause} | {sub} | `{target}` |")
    (ROOT / "OFFICIAL_SOURCES" / out_name).write_text("\n".join(lines) + "\n", encoding="utf-8")

write_extracted("CS", "GATE CS", "GATE_CS_SYLLABUS_EXTRACTED.md")
write_extracted("DA", "GATE DA", "GATE_DA_SYLLABUS_EXTRACTED.md")
write_extracted("GA", "GATE General Aptitude", "GATE_GA_SYLLABUS_EXTRACTED.md")

print(f"Generated {len(SYLLABUS_ITEMS)} syllabus items across CS, DA, and GA.")
