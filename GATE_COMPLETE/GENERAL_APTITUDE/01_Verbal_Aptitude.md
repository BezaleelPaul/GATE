# 01. Verbal Aptitude

- **Syllabus IDs**: `GA-VA-001`, `GA-VA-002`
- **Paper(s)**: GA (Common to GATE CS & GATE DA)
- **Sources**: `SRC-003` (GATE 2027 GA Official Syllabus)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
- **`GA-VA-001`**: *"Basic English grammar: tenses, articles, adjectives, prepositions, conjunctions, verb-noun agreement, and other parts of speech."*
- **`GA-VA-002`**: *"Basic vocabulary: words, idioms, and phrases in context. Reading and comprehension, Narrative sequencing."*

### Unique Syllabus IDs
| ID | Sub-Topic | Focus |
|---|---|---|
| `GA-VA-001` | English Grammar & Sentence Correction | Structural accuracy, agreement, tense consistency, modifiers, prepositions, articles |
| `GA-VA-002` | Vocabulary, Reading Comprehension & Narrative Sequencing | Contextual word choice, idioms, inference, tone, para-jumbles |

### Prerequisites
- None (foundational module). Basic familiarity with reading academic English prose.

### Related CS/DA Topics
- **General Aptitude Weightage**: In both **GATE CS** and **GATE DA**, General Aptitude (GA) carries **15 marks** (5 questions of 1 mark + 5 questions of 2 marks = 10 questions total). Verbal Aptitude typically accounts for **4–6 marks** (2–3 questions).
- **CS vs DA Style**: There is no syllabus difference between CS and DA for Verbal Aptitude. However, recent GATE papers often embed vocabulary, reading comprehension, or sentence-completion questions inside **scientific, algorithmic, or data-science contexts** (e.g., interpreting statements about experiments, causality, or logical claims).
- **Connection to Technical Subjects**: Precision with quantifiers, negation, conditionals, and logical connectives directly supports [Propositional & First-Order Logic](../SHARED_CONCEPTS/) and [Analytical Aptitude](./02_Quantitative_and_Analytical_Aptitude.md).

---

## B. Fundamentals

### Why Grammar and Verbal Reasoning Matter in Engineering
In natural language, meaning depends on **structure** (syntax) and **word choice** (semantics) just as a program depends on grammar rules (parser) and variable bindings. A misplaced modifier or wrong tense in an engineering specification changes what the system is required to do. GATE Verbal Aptitude tests whether you can:
1. Parse sentence structure accurately (identifying the true subject, main verb, and modifiers).
2. Detect subtle breaks in logic, time reference, or agreement.
3. Extract exact meaning from dense prose without importing outside assumptions.

### Core Building Blocks (Parts of Speech)
Every English sentence is built from eight functional categories:

| Part of Speech | Function | Concrete Example |
|---|---|---|
| **Noun** | Names a person, place, thing, idea, or quantity | *algorithm*, *latency*, *committee* |
| **Pronoun** | Substitutes for a noun (its **antecedent**) | *it*, *they*, *which*, *whom* |
| **Verb** | Expresses action, state, or occurrence | *computes*, *was*, *have converged* |
| **Adjective** | Modifies a noun or pronoun | *optimal* solution, *three* nodes |
| **Adverb** | Modifies a verb, adjective, another adverb, or whole clause | runs *quickly*, *highly* accurate |
| **Preposition** | Shows spatial, temporal, or logical relation before a noun phrase | *in* memory, *since* 2020, *between* A and B |
| **Conjunction** | Connects words, phrases, or clauses | *and*, *but*, *although*, *neither...nor* |
| **Determiner / Article** | Specifies definiteness or quantity before a noun | *a*, *an*, *the*, *each*, *every* |

### Clause Anatomy: The Foundation of Sentence Parsing
Before checking grammar, strip a sentence to its **core clause**:
$$\text{Core Clause} = [\text{Subject (Noun Phrase)}] + [\text{Finite Verb}] + [\text{Object / Complement (if any)}]$$

**Example**:
> *"The **set** of distributed servers running the legacy protocol **was** shut down."*

Notice how *"of distributed servers running the legacy protocol"* is a **prepositional + participial modifier** describing *set*. The true subject is **set** (singular), not *servers* (plural), so the verb must be **was** (singular).

```
[The set] <---(Subject: Singular)
   └── of distributed servers running the legacy protocol  <---(Modifier: ignore for verb agreement)
[was shut down] <---(Verb: Singular)
```

---

## C. Complete Conceptual Coverage

### 1. Subject–Verb Agreement (Verb–Noun Agreement)
The finite verb must agree in **number** (singular/plural) and **person** with its **grammatical subject**.

1. **Intervening Phrases**: Ignore phrases introduced by *of*, *with*, *along with*, *together with*, *as well as*, *in addition to*, *including*, *except*.
   - *The **professor**, along with her students, **is** attending the conference.* (Subject = *professor*, singular.)
2. **Compound Subjects**:
   - Joined by *and*: Usually plural (*The CPU and the GPU **are** busy*).
     - **Exception**: When two nouns form a single conceptual unit (*Bread and butter **is** my breakfast*; *The poet and philosopher **has** arrived* — one person, one article *the*).
   - Joined by *or*, *nor*, *either...or*, *neither...nor*, *not only...but also*: **Proximity Rule** — the verb agrees with the **nearest** subject.
     - *Neither the manager nor the **engineers were** notified.*
     - *Neither the engineers nor the **manager was** notified.*
3. **Indefinite Pronouns**:
   - **Always Singular**: *each, every, everyone, everybody, someone, anyone, no one, nobody, either, neither, much, one*.
     - *Each of the algorithms **has** $O(n \log n)$ complexity.*
   - **Always Plural**: *both, few, many, several*.
   - **Context-Dependent (SANAM: Some, Any, None, All, Most)**: Look at the noun inside the *of*-phrase.
     - *All of the **data is** corrupted.* (uncountable *data* / mass noun)
     - *All of the **files are** corrupted.* (countable plural *files*)
     - *(Note: In formal GATE English, "data" may be treated as plural in scientific contexts or singular as a mass noun; follow the cue in the sentence such as "these data" vs "this data".)*
4. **Collective Nouns**: *team, committee, jury, audience, class, faculty*.
   - Acting as a single unit $\rightarrow$ **singular** (*The committee **has** reached a decision*).
   - Acting as individuals $\rightarrow$ **plural** (*The committee **are** divided in their opinions*).
5. **"The number of" vs "A number of"**:
   - *The number of* + plural noun $\rightarrow$ **singular** verb (*The number of errors **is** decreasing*).
   - *A number of* + plural noun $\rightarrow$ **plural** verb (*A number of errors **were** detected* — means "several").
6. **Relative Clauses (`who`, `which`, `that`)**: The verb inside the relative clause agrees with the **antecedent** of the relative pronoun.
   - *She is one of those researchers who **publish** regularly.* (Antecedent of *who* is *researchers*, plural.)
   - *She is the only one of those researchers who **publishes** regularly.* (Antecedent is *the only one*, singular.)

---

### 2. Tenses and Conditionals
English encodes **Time** (Past, Present, Future) and **Aspect** (Simple, Continuous/Progressive, Perfect, Perfect Continuous).

| Aspect | Present | Past | Future | Core Meaning |
|---|---|---|---|---|
| **Simple** | *writes* | *wrote* | *will write* | Habit, fact, completed point event |
| **Continuous** | *is writing* | *was writing* | *will be writing* | Ongoing action at a reference point |
| **Perfect** | *has written* | *had written* | *will have written* | Action completed **before** a reference point |
| **Perfect Continuous** | *has been writing* | *had been writing* | *will have been writing* | Duration up to a reference point |

#### Crucial Tense Rules for GATE
1. **Past Perfect (`had + V3`) Requires Two Past Events**: Use Past Perfect *only* to mark the **earlier** of two past events. If there is only one past event, use Simple Past.
   - Wrong: *I had finished my exam yesterday.*
   - Right: *By the time the invigilator arrived, I **had finished** my exam.*
2. **Present Perfect (`has/have + V3`) vs Simple Past**:
   - Never pair Present Perfect with a **finished past time marker** (*yesterday, in 2019, two hours ago, last week*).
   - Wrong: *The server has crashed two hours ago.* $\rightarrow$ Right: *The server **crashed** two hours ago.*
3. **`Since` vs `For`**:
   - *Since* + **starting point** (*since 2021, since Monday, since the system booted*) $\rightarrow$ pairs with Perfect / Perfect Continuous.
   - *For* + **duration** (*for three hours, for five years*).
4. **Universal Truths in Reported Speech**: When the reporting verb is past (*said*), statements of timeless scientific fact remain in **Simple Present** (*The professor explained that water **boils** at $100^\circ\text{C}$*).
5. **Conditional Sentences**:

| Type | Condition ($P$) | Result ($Q$) | Meaning |
|---|---|---|---|
| **Zero** | Present Simple | Present Simple | General/scientific truth (*If you heat ice, it melts.*) |
| **First** | Present Simple | *will* + $V_1$ | Real future possibility (*If it rains, we will cancel.*) |
| **Second** | Past Simple (*were* for *be*) | *would* + $V_1$ | Counterfactual/hypothetical present or future (*If I **were** you, I **would** accept.*) |
| **Third** | Past Perfect (*had + V3*) | *would have* + $V_3$ | Counterfactual past (*If she **had studied**, she **would have passed**.*) |

> **Trap**: Never put *would* inside the *if*-clause in standard conditionals! (*If I would have known...* is **incorrect**; use *If I had known...* or *Had I known...*).

---

### 3. Articles (`a`, `an`, `the`, Zero Article)
1. **`a` vs `an` — Sound, Not Spelling**:
   - Use **`an`** before a **vowel sound**: *an hour* (`/aʊər/`), *an honest person*, *an MBA* (`/ɛm/`), *an SQL query* (`/ɛs/`).
   - Use **`a`** before a **consonant sound**: *a university* (`/juː/`), *a European* (`/j/`), *a one-way street* (`/w/`).
2. **`the` (Definite Article)**: Use when the referent is **unique** or **already identified** in context.
   - Specific second mention (*I bought **a** book. **The** book is on logic.*).
   - Superlatives and ordinals (*the best*, *the first*).
   - *The + adjective* representing a class (*the rich*, *the elderly* — takes a **plural** verb).
   - Geographical rules: *the* with rivers, oceans, mountain ranges (*the Himalayas*), plural countries (*the United States*, *the Netherlands*), NOT with single peaks (*Mount Everest*), most countries (*India*), or continents (*Asia*).
3. **Zero Article ($\emptyset$)**:
   - Plural countable nouns or uncountable nouns used **generically**: ***Algorithms** require precision*; ***Information** is valuable*.
   - Abstract nouns in general sense: *Honesty is the best policy.* (Contrast: *The honesty **of the witness** impressed the court.* — specific.)

---

### 4. Adjectives, Adverbs, and Modifiers
1. **Adjective vs Adverb**:
   - Linking verbs (*be, seem, appear, look, feel, taste, sound, become*) take **adjectives**, not adverbs, when describing the subject: *The soup tastes **good*** (not *well*); *He feels **bad*** (not *badly* unless meaning tactile ability).
   - Action verbs take **adverbs**: *The algorithm runs **efficiently***.
2. **Comparison Rules**:
   - Two items $\rightarrow$ **comparative** (*-er / more*): *Of the two solutions, this one is **better*** (not *best*).
   - Three or more $\rightarrow$ **superlative** (*-est / most*).
   - **Never double-compare**: *more faster*, *most optimal* (note: *unique, perfect, ideal, supreme, infinite* are absolute adjectives; avoid *more unique*).
   - **Parallelism in comparisons**: Compare like with like (*The population of Tokyo is larger than **that of** Delhi*, NOT *larger than Delhi*).
3. **Dangling & Misplaced Modifiers**:
   - An introductory participial phrase MUST modify the **subject of the main clause** immediately following the comma.
   - Wrong: *Walking through the lab, **the server** began to beep.* (Servers don't walk!)
   - Right: *Walking through the lab, **I** heard the server begin to beep.*

---

### 5. Prepositions & Conjunctions
- **Key Preposition Distinctions**:
  - *Between* (two distinct entities, or pairwise relationships among $n$ items) vs *Among* (three or more indistinctly/collectively).
  - *Beside* (next to) vs *Besides* (in addition to).
  - *In* (enclosed space / longer periods: *in 2026, in May*) vs *On* (surface / specific days: *on Monday, on June 5*) vs *At* (exact point/time: *at 5 PM, at the gate*).
  - *By* (agent or deadline) vs *With* (instrument): *The tree was cut **by** the woodcutter **with** an axe.*
  - Fixed verb-preposition pairs: *comply **with***, *abide **by***, *refrain **from***, *accuse **of***, *prefer X **to** Y* (not *than*), *different **from*** (preferred over *than*), *angry **with** a person / **at** a situation*.
- **Conjunctions**:
  - Never use **double conjunctions**: *Although ... but* is WRONG (*Although it rained, **yet/but** we played* $\rightarrow$ drop *but/yet*). *Because ... so* is WRONG.
  - **Correlative Conjunctions** require **strict parallelism** (same grammatical form after both halves):
    - *neither X nor Y*, *either X or Y*, *not only X but also Y*, *both X and Y*, *hardly/scarcely ... when*, *no sooner ... than*.
    - Wrong: *He not only **lost** his wallet but also **his keys**.* (verb vs noun)
    - Right: *He lost not only **his wallet** but also **his keys**.* (noun vs noun)

---

### 6. Vocabulary, Idioms, and Contextual Clues (`GA-VA-002`)
1. **Morphology (Roots, Prefixes, Suffixes)**:
   - Prefixes: *bene-* (good: *benevolent*), *mal-* (bad: *malicious*), *ambi-/amphi-* (both: *ambiguous*), *circum-* (around: *circumvent*), *eu-* (good/well: *euphemism*), *a-/an-* (without: *amoral*, *anomaly*).
   - Roots: *cred* (believe: *credible*), *greg* (flock/group: *aggregate*, *egregious*), *loqu/loc* (speak: *eloquent*), *path* (feeling: *apathy*, *empathy*), *spec/spect* (look: *circumspect*, *retrospect*), *voc/vok* (call: *equivocal*, *revoke*).
2. **Contextual Clue Types** in Sentence Completion:
   - **Contrast signals**: *although, however, yet, despite, whereas, paradoxically* $\rightarrow$ blank is opposite in tone/meaning to the clue.
   - **Cause-effect / reinforcement signals**: *therefore, thus, consequently, moreover, indeed, since* $\rightarrow$ blank aligns with the clue.
   - **Definition / apposition**: commas, colons, or dashes often directly define the missing word.
3. **High-Frequency Confusable Pairs**:
   - *Affect* (verb: to influence) vs *Effect* (noun: result; verb: to bring about).
   - *Complement* (completes/enhances) vs *Compliment* (praise).
   - *Disinterested* (impartial, unbiased) vs *Uninterested* (bored, lacking interest).
   - *Elicit* (draw out) vs *Illicit* (illegal).
   - *Imply* (speaker hints) vs *Infer* (listener concludes).
   - *Principal* (main / head / capital sum) vs *Principle* (fundamental rule).

---

### 7. Reading Comprehension & Narrative Sequencing (`GA-VA-002`)
- **Reading Comprehension (RC)**:
  - **Main Idea**: Must cover the whole passage (neither too narrow/detail-only nor too broad/unsupported).
  - **Inference**: What *must* be true based strictly on the text (never bring external world knowledge that contradicts or goes beyond the passage).
  - **Tone**: *Analytical/objective*, *critical*, *cautious/skeptical*, *laudatory*, *satirical*.
- **Narrative Sequencing (Para-Jumbles)**:
  - Find the **Opening Sentence** (introduces the topic/entity without dangling pronouns like *it, this, they, such* or backward connectors like *however, therefore*).
  - Build **Mandatory Pairs** using:
    1. **Pronoun–Antecedent links** (Noun first $\rightarrow$ Pronoun later).
    2. **Acronym expansion** (*Natural Language Processing* $\rightarrow$ *NLP*).
    3. **Chronological / Causal flow** (Problem $\rightarrow$ Solution; Cause $\rightarrow$ Effect; General $\rightarrow$ Specific example).
    4. **Demonstrative determiners** (*this approach, these findings, such a model* must immediately follow the sentence introducing that approach/finding/model).

---

## D. Mathematical Treatment

Although Verbal Aptitude is linguistic, formalizing its core mechanisms prevents intuition traps.

### 1. Reichenbach's Tense Logic (Timeline Model)
Every tense relates three points on the real timeline $\mathbb{R}$:
- $S$: **Speech time** (when the sentence is uttered)
- $E$: **Event time** (when the action occurs)
- $R$: **Reference time** (the temporal anchor under discussion)

Using the ordering relations $<$ (earlier than) and $=$ (simultaneous with):
- **Simple Past**: $E = R < S$ (completed at a past anchor)
- **Present Perfect**: $E < R = S$ (completed *before* now, relevant *now*)
- **Past Perfect**: $E < R < S$ (completed *before* a past anchor $R$, which itself precedes $S$)
- **Future Perfect**: $S < E < R$ (completed *before* a future anchor $R$)

**Why "I had seen him yesterday" is ill-formed**: "Yesterday" fixes $R < S$, and without a second event to place $E < R$, the two-event ordering $E < R < S$ collapses to $E = R < S$ (Simple Past: *"I saw him yesterday"*).

### 2. Set-Theoretic View of Quantifiers, Articles, and Agreement
Let $U$ be the universe of discourse and $P(x)$ be a predicate:
- **Definite Article (`the` $P$)**: Asserts **existence** ($\exists x\, P(x)$) AND **uniqueness** ($\forall y\, (P(y) \implies y = x)$) within the active context $C \subseteq U$.
- **Indefinite Article (`a/an` $P$)**: Asserts $\exists x \in C$ such that $P(x)$, without uniqueness.
- **Zero Article (plural $P$s)**: Generic universal/typical quantification over the kind $P$.
- **Proximity Rule as Nearest-Head Binding**: For $S_1 \oplus S_2$ where $\oplus \in \{\text{or}, \text{nor}, \text{either}\dots\text{or}, \text{neither}\dots\text{nor}\}$, verb number $N(V)$ satisfies:
  $$N(V) = N(S_2)$$
  whereas for $S_1 \land S_2$ (with distinct referents), $N(V) = \text{Plural}$.

### 3. Narrative Sequencing as Topological Sorting of a DAG
Given $n$ sentences $\{s_1, s_2, \dots, s_n\}$, there are $n!$ permutations. Each linguistic constraint (pronoun reference $s_i \to s_j$, causal marker, temporal order) adds a directed edge $(s_i, s_j)$ in a Directed Acyclic Graph (DAG) $G = (V, E)$.
- A valid narrative sequence is a **topological ordering** of $G$.
- Identifying even **2 mandatory pairs** reduces the search space dramatically: e.g., for $n = 4$ sentences ($4! = 24$ permutations), locking two adjacent pairs $(A, B)$ and $(C, D)$ reduces candidates to $2! = 2$ sequences ($ABCD$ or $CDAB$).

---

## E. Worked Examples

### Example 1 (Beginner — Subject-Verb Agreement & Prepositions)
**Question**: Identify the grammatically correct sentence:
(A) Neither the compiler nor the linker are working properly.
(B) Neither the compiler nor the linkers is working properly.
(C) Neither the compiler nor the linkers are working properly.
(D) Neither the compilers nor the linker are working properly.

**Solution**:
Apply the **Proximity Rule** for *neither ... nor*: the verb agrees with the noun closest to it.
- (A) Nearest subject = *linker* (singular), verb = *are* (plural) $\rightarrow$ Incorrect.
- (B) Nearest subject = *linkers* (plural), verb = *is* (singular) $\rightarrow$ Incorrect.
- (C) Nearest subject = *linkers* (plural), verb = *are* (plural) $\rightarrow$ **Correct**.
- (D) Nearest subject = *linker* (singular), verb = *are* (plural) $\rightarrow$ Incorrect.

---

### Example 2 (Intermediate — Tenses & Conditionals)
**Question**: Fill in the blanks with the most appropriate option:
*"If the caching layer ______ configured earlier, the database ______ under heavy load yesterday."*
(A) was, would not crash
(B) had been, would not have crashed
(C) would have been, had not crashed
(D) has been, will not crash

**Solution**:
- The time marker *"yesterday"* places the entire scenario in the **past**.
- The sentence expresses a **counterfactual past** (Type 3 conditional): the caching layer was *not* configured, and the database *did* crash.
- Type 3 formula: `If + Past Perfect (had + V3), ... would have + V3`.
- Hence: *"had been"*, *"would not have crashed"* $\rightarrow$ **(B)**.
- Why others fail: (A) mixes Simple Past with Type 2 present/future result; (C) puts *would have* in the *if*-clause; (D) uses Present Perfect with *yesterday*.

---

### Example 3 (GATE-Level — Contextual Vocabulary & Logic)
**Question**: *"Although the early benchmarks appeared ______, subsequent stress tests revealed ______ flaws in the memory allocator that rendered the system unusable at scale."*
(A) promising ... fatal
(B) dismal ... trivial
(C) encouraging ... negligible
(D) catastrophic ... severe

**Solution**:
- Spot the **contrast signal**: *"Although"* sets up an opposition between Clause 1 (early benchmarks) and Clause 2 (subsequent stress tests).
- Clause 2 ends with *"rendered the system unusable at scale"* (strongly negative). Therefore, the second blank must be strongly negative (*fatal* or *severe*).
- By contrast (*Although*), the first blank must be positive (*promising* or *encouraging*).
- Only **(A)** (*promising ... fatal*) satisfies both polarity and contrast.

---

### Example 4 (Tricky — Dangling Modifier & Pronoun Reference)
**Question**: Which sentence is free from grammatical and structural errors?
(A) Having optimized the inner loop, the execution time dropped by 40%.
(B) Having optimized the inner loop, the engineer observed a 40% drop in execution time.
(C) Between the three sorting algorithms, QuickSort performed best on random inputs.
(D) Each of the packets were inspected by the firewall before forwarding.

**Solution**:
- (A) **Dangling modifier**: Who optimized the inner loop? The subject after the comma is *the execution time*, which cannot optimize a loop. Incorrect.
- (B) Subject after the comma is *the engineer*, who actually performed the optimization. **Correct**.
- (C) *Between* is used for 3 items collectively where *among* is required (unless specifying pairwise comparison). Also, *best* is fine for 3, but *between* is the classic GATE error here.
- (D) *Each* is singular, so *were* is wrong; it must be *was*.

---

## F. GATE Problem-Solving Strategies

1. **The Bracket-Out Technique (For Long Sentences)**:
   Cross out prepositional phrases (*of ...*, *in ...*, *along with ...*) and relative clauses (*which ...*) mentally to expose the bare `Subject + Verb`.
2. **Signal-Word Scanning (For Fill-in-the-Blanks)**:
   Before reading the options, classify the blank's **polarity** ($+$, $-$, or neutral) using connector words (*but, yet, however* = flip polarity; *and, moreover, therefore* = preserve polarity).
3. **Elimination by Grammatical Category**:
   In vocabulary questions, check if the blank requires a **noun, verb, adjective, or adverb**. Often 1–2 options have the wrong part of speech or wrong preposition collocation.
4. **Para-Jumble Anchor Method**:
   Don't try to read all $4!$ permutations. Find:
   - First: **Opening sentence** (no backward-pointing pronouns/connectors).
   - Second: **Mandatory pair** (noun $\to$ pronoun, or *this/such* link).
   - Third: **Closing sentence** (concluding words like *thus, consequently, ultimately*).
5. **RC "Scope & Extreme" Filter**:
   Eliminate RC options containing unwarranted **extreme qualifiers** (*always, never, only, all, impossible*) unless the passage explicitly uses them.

---

## G. Practice (`ORIGINAL PRACTICE`)

> All questions below are **ORIGINAL PRACTICE** problems designed to match GATE CS/DA standards.

### Q1 (MCQ — 1 Mark — Grammar)
Identify the segment that contains a grammatical error:
*"The committee, along with its external advisors, / are planning to revise / the evaluation rubric / before the next semester begins."*
(A) The committee, along with its external advisors,
(B) are planning to revise
(C) the evaluation rubric
(D) before the next semester begins.

### Q2 (MCQ — 1 Mark — Articles & Prepositions)
Fill in the blanks:
*"She was appointed as ______ honorary member of the panel ______ recognition of her seminal work ______ graph theory."*
(A) a, in, on
(B) an, in, on
(C) an, for, at
(D) a, with, in

### Q3 (MCQ — 2 Marks — Contextual Vocabulary)
*"Far from being ______, the reviewer's critique was remarkably ______, offering concrete counterexamples and actionable fixes for every flaw she identified."*
(A) constructive ... vitriolic
(B) perfunctory ... thorough
(C) scathing ... superficial
(D) candid ... ambiguous

### Q4 (MSQ — 2 Marks — Sentence Correction)
Which of the following sentences are grammatically **CORRECT**? (Select all that apply.)
(A) Neither the primary server nor the backup nodes were responding to the ping.
(B) Scarcely had the patch been deployed than a new regression surfaced.
(C) The latency of the new router is significantly lower than that of the legacy model.
(D) Had the team tested edge cases earlier, the outage could have been avoided.

### Q5 (NAT — 2 Marks — Narrative Sequencing)
Arrange the following four sentences (1–4) into a coherent paragraph. Enter the 4-digit sequence (e.g., `1234`):
1. Consequently, organizations are shifting toward hybrid architectures that keep sensitive inference local while offloading batch training to the cloud.
2. Large language models have transformed enterprise automation over the past decade.
3. This tension between capability and data sovereignty makes purely cloud-hosted deployments risky for regulated industries.
4. However, transmitting proprietary customer records to external APIs introduces severe privacy and compliance concerns.

### Q6 (MCQ — 2 Marks — Reading Comprehension)
Read the passage and answer the question:
> *"While automated static analysis tools can flag syntactic vulnerabilities in seconds, they frequently generate high false-positive rates because they lack awareness of business-logic context. Conversely, manual code audits capture subtle semantic flaws but scale poorly across millions of lines of code. Effective security engineering therefore treats both methods as complementary filters rather than mutually exclusive alternatives."*

Which of the following can be **validly inferred** from the passage?
(A) Manual code audits produce zero false positives.
(B) Automated static analysis tools should replace manual audits in large codebases.
(C) Neither automated static analysis nor manual auditing alone is sufficient for scalable, context-aware security.
(D) Syntactic vulnerabilities are more dangerous than semantic flaws.

---

### Detailed Solutions (Section G)

- **Q1 — Answer: (B)**
  - **Explanation**: The true subject is *The committee* (singular). The intervening phrase *"along with its external advisors"* does not change the number of the subject. Hence *"are planning"* must be *"is planning"*.
  - **Distractor analysis**: (A) correctly sets off the parenthetical phrase with commas; (C) and (D) are well-formed noun and adverbial clauses.

- **Q2 — Answer: (B)**
  - **Explanation**: *Honorary* begins with a silent *h* (vowel sound `/ˈɒnərəri/`), requiring **an**. The standard idiom is **in recognition of**. Work/research is done **on** a subject (*work on graph theory*).
  - **Distractor analysis**: (A) and (D) fail on *a honorary* (orthographic trap); (C) uses non-idiomatic *for recognition of* and *at graph theory*.

- **Q3 — Answer: (B)**
  - **Explanation**: *"Far from being X, ... was remarkably Y"* signals a sharp contrast. The second half (*offering concrete counterexamples and actionable fixes*) describes something **thorough** ($+$). Thus X must be its opposite: **perfunctory** (done hastily with minimal effort).
  - **Distractor analysis**: (A) flips the polarity (*vitriolic* = bitterly abusive, which contradicts *actionable fixes*); (C) puts *superficial* in the second blank; (D) pairs *candid* with *ambiguous*, which doesn't match the evidence.

- **Q4 — Answer: (A), (C), (D)**
  - **Explanation**:
    - (A) **Correct**: Proximity rule with *neither...nor* $\to$ *backup nodes* (plural) takes *were*.
    - (B) **Incorrect**: *Scarcely/Hardly* pairs with **when**, NOT *than* (*No sooner ... than* is the pair that uses *than*).
    - (C) **Correct**: Properly compares *latency* with *that [the latency] of the legacy model*.
    - (D) **Correct**: Inverted Type 3 conditional (*Had the team tested... = If the team had tested...*).

- **Q5 — Answer: `2431`**
  - **Explanation**:
    - **2** is the clear opener (introduces *Large language models* broadly, no dangling pronouns).
    - **4** follows **2** (*However* contrasts the transformative benefit with privacy concerns).
    - **3** follows **4** (*This tension* refers directly to the conflict between LLM capability in 2 and privacy concerns in 4).
    - **1** concludes (**Consequently** gives the resulting architectural shift).
    - Sequence: **2431**.

- **Q6 — Answer: (C)**
  - **Explanation**: Static tools fail on context (high false positives); manual audits fail on scale. Treating them as *complementary filters* implies neither alone suffices for both scale and context.
  - **Distractor analysis**: (A) is an extreme claim (*zero* false positives is never stated); (B) directly contradicts the passage; (D) makes an unsupported comparison of danger.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q02` | DA 2025 | MCQ (1M) | Verb Tenses (Past Perfect Continuous) | `B` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q06` | DA 2025 | MCQ (2M) | Dialogue Context & Idiomatic Response Matching | `B` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q05` | DA 2026 | MCQ (1M) | Counterfactual Conditional Inference | `D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q06` | DA 2026 | MCQ (2M) | Preposition Usage in Context | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary
1. **Subject–Verb Agreement**: Strip modifiers (*along with, of, including*). Apply the **Proximity Rule** for *or / nor*. Remember *each/every/neither/either* = singular; *the number of* = singular; *a number of* = plural.
2. **Tenses**: *Past Perfect* (`had + V3`) requires 2 past events. *Present Perfect* (`has/have + V3`) never takes finished past time adverbs (*yesterday, ago*). Conditionals: Type 2 (`If + V2, would + V1`), Type 3 (`If + had V3, would have V3`).
3. **Articles**: `a/an` follows **sound**, not letter (*an hour, a university*). Generic plurals/uncountables take **zero article**.
4. **Modifiers**: Introductory participles must modify the **immediate subject** after the comma. Compare like with like (*that of / those of*).
5. **Conjunctions**: *Hardly/Scarcely ... when*; *No sooner ... than*; never *although ... but*.
6. **Vocabulary & RC**: Use polarity signals (*although, however* vs *therefore, moreover*). Never import outside assumptions into RC inferences.
7. **Para-Jumbles**: Anchor opener (no dangling pronoun) $\to$ mandatory pairs (noun $\to$ *this/it*) $\to$ closer (*thus/consequently*).

### Quick Recall Questions
1. *Verb for "Neither the CEO nor the directors (was/were) present"?* $\rightarrow$ **were** (nearest subject *directors* is plural).
2. *Article before "European Union"?* $\rightarrow$ **the** (union/group name; if using indefinite, *a European country* because `/j/` is a consonant sound).
3. *Fix: "Being a rainy day, we stayed indoors."* $\rightarrow$ **It being a rainy day, we stayed indoors.** (Dangling participle: *we* are not a rainy day.)
4. *Difference between "imply" and "infer"?* $\rightarrow$ Speaker **implies**; listener **infers**.
5. *Which correlative pairs with "no sooner"?* $\rightarrow$ **than** (*No sooner had X happened than Y occurred*).

---

## J. Mastery Test

**Instructions**: 5 Questions | **Time**: 12 Minutes | **Max Marks**: 8
- **Marking Scheme**: Q1–Q2 carry **1 mark** ($-1/3$ for wrong MCQ); Q3–Q5 carry **2 marks** ($-2/3$ for wrong MCQ; $0$ negative marking for MSQ/NAT).

### Questions

**M1 (MCQ — 1 Mark)**:
Choose the grammatically correct sentence:
(A) The number of applicants have risen sharply this year.
(B) A number of applicants has risen sharply this year.
(C) The number of applicants has risen sharply this year.
(D) A large number of applicant have applied this year.

**M2 (MCQ — 1 Mark)**:
Fill in the blank: *"The researcher was ______ to admit that her initial hypothesis was flawed, even though the data clearly contradicted it."*
(A) eager
(B) loath
(C) prone
(D) oblivious

**M3 (MSQ — 2 Marks)**:
Which of the following sentences use articles and prepositions **CORRECTLY**?
(A) He completed an M.Tech degree from a university in Europe.
(B) The manager was angry at the delay in the delivery.
(C) She prefers coffee than tea during late-night debugging.
(D) The twins divided the prize money among themselves.

**M4 (NAT — 2 Marks)**:
Order the sentences (1–4) into a logical paragraph (enter 4 digits):
1. These micro-adjustments allow the controller to stabilize the drone even in turbulent wind.
2. Modern quadcopters rely on high-frequency feedback loops to maintain balance.
3. Every few milliseconds, onboard gyroscopes measure pitch, roll, and yaw deviations.
4. Based on these measurements, the flight computer alters the speed of individual rotors.

**M5 (MCQ — 2 Marks)**:
*"In 1998, the town's only bridge collapsed, isolating the eastern district for months. Had the municipality acted on the 1995 structural audit, the disaster ______."*
(A) would be averted
(B) will have been averted
(C) would have been averted
(D) had been averted

---

### Answer Key & Step-by-Step Solutions

| Q | Type | Answer | Marks |
|---|---|---|---|
| M1 | MCQ | **(C)** | 1 |
| M2 | MCQ | **(B)** | 1 |
| M3 | MSQ | **(A), (B)** | 2 |
| M4 | NAT | **`2341`** | 2 |
| M5 | MCQ | **(C)** | 2 |

- **M1**: *The number of* + plural noun takes a **singular** verb (*has risen*). (B) fails because *a number of* takes plural *have*; (D) uses singular *applicant*.
- **M2**: *"even though the data clearly contradicted it"* signals reluctance. **Loath** means reluctant/unwilling. (*Eager* and *prone* fail polarity; *oblivious* takes *of/to*, not *to admit*).
- **M3**: (A) *an M.Tech* (`/ɛm/` vowel sound), *a university* (`/j/` consonant sound) — both correct. (B) *angry at* a thing/situation — correct. (C) Wrong: *prefer X **to** Y*, not *than*. (D) Wrong: *twins* = 2 people, so **between** themselves, not *among*.
- **M4**: **2** introduces quadcopters and feedback loops; **3** explains the first step (gyroscopes measure); **4** (*these measurements*) links to 3 and describes rotor speed adjustments; **1** (*These micro-adjustments*) links to 4 and states the outcome. Sequence: **`2341`**.
- **M5**: *Had the municipality acted...* is an inverted Type 3 conditional (`If it had acted...`), requiring `would have + V3` $\rightarrow$ **would have been averted** **(C)**.

### Mastery Criteria
- **Target**: $\ge 6.5 / 8$ marks ($\ge 80\%$) within 12 minutes without notes. If below target, review Section C subsections corresponding to missed questions and re-attempt.
