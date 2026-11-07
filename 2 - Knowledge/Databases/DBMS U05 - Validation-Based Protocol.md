---
type: concept
course: DBMS
unit: 5
aliases:
  - DBMS Unit V - Validation Based Protocol
  - Validation-Based Protocol
  - Optimistic Concurrency Control
  - OCC
tags:
  - dbms
  - dbms/unit-05
---

# Validation-Based Concurrency Control Protocol

> [!abstract] Core Concept  
> The **Validation-Based Protocol**, also known as **Optimistic Concurrency Control (OCC)**, coordinates concurrent transactions by allowing them to execute without locking or delaying. Before any transaction commits, the DBMS validates whether its execution preserves serializability. If conflicts are detected, the transaction is aborted and restarted.

---

## 1. Introduction

Traditional locking protocols (like 2PL) are **pessimistic**: they assume conflicts will happen and lock data items in advance, incurring locking overhead, delays, and deadlock risks.

In contrast, **Optimistic Concurrency Control (OCC)** assumes that conflicts between transactions are rare (such as in read-heavy workloads or query-intensive database applications).

### Why Is It Called "Optimistic"?

It operates on the optimistic assumption that:

1. Most transactions will not interfere with each other.
2. Transactions should be allowed to proceed without locking or waiting.
3. Conflict checking is postponed until commit time (the Validation Phase).

---

## 2. Three Phases of Validation-Based Protocol

Each transaction executing under OCC passes through three distinct chronological phases:

```mermaid
flowchart LR
    A["Transaction Begins"] --> B["1. Read & Execution Phase"]
    B --> C["2. Validation Phase"]
    C --> D{"Validation Succeeded?"}
    D -->|Yes| E["3. Write Phase"]
    E --> F["Commit & Finish"]
    D -->|No| G["Abort & Rollback"]
    G --> H["Restart Transaction"]
```

### 2.1 Read and Execution Phase
``
- The transaction reads data items from the database.
- All modifications are applied **only to local working copies** (in private memory / buffer workspace).
- **No changes** are written directly to the physical database.
- The set of data items read is recorded in the transaction's **Read Set** ($RS$).
- The set of data items modified in memory is recorded in the **Write Set** ($WS$).

### 2.2 Validation Phase

- When the transaction finishes its operations, it enters the **Validation Phase**.
- The DBMS performs a **validation test** to check whether applying the local updates to the database would violate serializability.
- The validation check inspects conflicts with all concurrently executing or recently completed transactions.

### 2.3 Write Phase

- **If Validation Passes:** The transaction enters the **Write Phase**. All local updates buffered in memory are permanently written to the database (and logged to stable storage), and the transaction commits.
- **If Validation Fails:** The transaction is aborted immediately, its local workspace is discarded, and it is restarted with fresh timestamps.

---

## 3. Read Set and Write Set

The protocol tracks two data sets for each transaction $T_i$:

| Set | Symbol | Meaning | Purpose |
| :--- | :--- | :--- | :--- |
| **Read Set** | $RS(T_i)$ | Set of all data items read by $T_i$ | Detects read-write conflicts with other transactions |
| **Write Set** | $WS(T_i)$ | Set of all data items modified by $T_i$ | Detects write-read and write-write conflicts |

### Understanding Set Intersection

The mathematical set intersection ($\cap$) identifies overlapping data items:

$$
RS(T_1) = \{A, B, C\}, \quad WS(T_2) = \{C, D\} \implies RS(T_1) \cap WS(T_2) = \{C\}
$$

- If $RS(T_1) \cap WS(T_2) \neq \varnothing$: A potential conflict exists because $T_2$ modified item $C$ which $T_1$ read.
- If $RS(T_1) \cap WS(T_2) = \varnothing$: No read-write conflict exists between these two transactions on these data items.

---

## 4. Timestamps in the Validation Protocol

To establish a formal serialization order, the DBMS assigns three key timestamps to every transaction $T_i$:

| Timestamp | Symbol | Definition |
| :--- | :--- | :--- |
| **Start Time** | $Start(T_i)$ | The time when $T_i$ started its Read Phase. |
| **Validation Time** | $Validation(T_i)$ | The time when $T_i$ completed its Read Phase and entered Validation. **This timestamp determines the logical serialization order:** $TS(T_i) = Validation(T_i)$. |
| **Finish Time** | $Finish(T_i)$ | The time when $T_i$ completed its Write Phase (or aborted). |

The chronological progression for any successful transaction is strictly:

$$
Start(T_i) < Validation(T_i) < Finish(T_i)
$$

### Execution Timeline

```mermaid
sequenceDiagram
    participant Ti as Transaction Ti
    participant DB as Database Engine

    Ti->>DB: Start(Ti)
    Note over Ti: Phase 1: Read & Computation (Local Workspace)
    Ti->>DB: Validation(Ti) [Timestamp TS(Ti) assigned]
    Note over Ti: Phase 2: Validation Check against earlier transactions
    Ti->>DB: Write updates to database
    Note over Ti: Phase 3: Write Phase
    Ti->>DB: Finish(Ti) [Committed]
```

---

## 5. Validation Test for Transaction Tj

When transaction $T_j$ enters validation, the DBMS verifies that $T_j$ does not conflict with any transaction $T_i$ that has an earlier validation timestamp ($TS(T_i) < TS(T_j)$).

In database theory, the validation rules are presented under two architectural models:
1. **Formulation A: Serialized Write Phase (Standard B.Tech / Two-Condition Model)**
2. **Formulation B: Concurrent Write Phases (General Three-Condition Model / Silberschatz & Korth)**

---

### Formulation A: Two-Condition Model (Serialized Write Phase)

> [!note] Architectural Assumption  
> This formulation assumes that the **Validation and Write phases execute atomically inside a critical section** (i.e., write phases do not overlap). Under this assumption, for any earlier-validated transaction $T_i$, $Finish(T_i) < Validation(T_j)$ is guaranteed.

For all $T_i$ such that $TS(T_i) < TS(T_j)$, **at least one** of the following two conditions must hold:

#### Condition 1: Completely Non-Overlapping Execution

$$
Finish(T_i) < Start(T_j)
$$

- **Meaning:** $T_i$ finished its Write Phase before $T_j$ even started its Read Phase.
- **Result:** Their executions are entirely disjoint in time; no conflict is possible.

```mermaid
sequenceDiagram
    participant Ti as Earlier Transaction Ti
    participant Tj as Later Transaction Tj

    Ti->>Ti: Read Phase
    Ti->>Ti: Validation Phase
    Ti->>Ti: Write Phase [Finish(Ti)]
    Note over Ti,Tj: Finish(Ti) < Start(Tj)
    Tj->>Tj: Start(Tj) -> Read Phase
    Tj->>Tj: Validation Phase
    Tj->>Tj: Write Phase [Finish(Tj)]
```

#### Condition 2: Overlapping Read Phase with Disjoint Data Sets

$$
Start(T_j) < Finish(T_i) < Validation(T_j) \quad \text{AND} \quad WS(T_i) \cap RS(T_j) = \varnothing
$$

- **Meaning:** $T_j$ started reading while $T_i$ was still executing, but $T_i$ completed its Write Phase before $T_j$ validated. Furthermore, $T_i$ did not modify any data item that $T_j$ read.
- **Result:** $T_j$ never read obsolete data written by $T_i$, so the serial execution order $T_i \rightarrow T_j$ is preserved.

```mermaid
sequenceDiagram
    participant Ti as Earlier Transaction Ti
    participant Tj as Later Transaction Tj

    Ti->>Ti: Start(Ti) -> Read Phase
    Tj->>Tj: Start(Tj) -> Read Phase (Concurrent)
    Ti->>Ti: Validation(Ti) -> Write Phase [Finish(Ti)]
    Note over Ti,Tj: Finish(Ti) < Validation(Tj) and WS(Ti) ∩ RS(Tj) = ∅
    Tj->>Tj: Validation(Tj) -> Validation Succeeds!
    Tj->>Tj: Write Phase [Finish(Tj)]
```

---

### Formulation B: General Three-Condition Model (Concurrent Write Phases)

If the database engine permits **concurrent write phases** (to increase write throughput), $Finish(T_i)$ may occur after $Validation(T_j)$. In this general case, standard DBMS literature (Kung & Robinson; Silberschatz, Korth, Sudarshan) defines three validation rules:

For all $T_i$ with $TS(T_i) < TS(T_j)$, validation of $T_j$ succeeds if **any one** of the following holds:

$$
\begin{aligned}
\textbf{Case 1:} \quad & Finish(T_i) < Start(T_j) \\[8pt]
\textbf{Case 2:} \quad & Start(T_j) < Finish(T_i) < Validation(T_j) \quad \land \quad WS(T_i) \cap RS(T_j) = \varnothing \\[8pt]
\textbf{Case 3:} \quad & Validation(T_i) < Validation(T_j) < Finish(T_i) \quad \land \quad WS(T_i) \cap (RS(T_j) \cup WS(T_j)) = \varnothing
\end{aligned}
$$

#### Explaining Case 3 (Overlapping Write Phases)

- **Condition:** $T_i$ completes its Read Phase before $T_j$ completes its Read Phase ($Validation(T_i) < Validation(T_j)$), but $T_i$ is still writing when $T_j$ enters validation ($Finish(T_i) > Validation(T_j)$).
- **Requirement:** $WS(T_i) \cap RS(T_j) = \varnothing$ (to prevent $T_j$ from reading uncommitted/conflicting data from $T_i$) **AND** $WS(T_i) \cap WS(T_j) = \varnothing$ (to prevent write-write conflicts / blind write overwrites during concurrent disk writes).

### Summary Comparison of Formulations

| Dimension | Formulation A (Two-Condition Model) | Formulation B (Three-Condition Model) |
| :--- | :--- | :--- |
| **Write Phase Concurrency** | Serialized / Atomic | Concurrent Write Phases Allowed |
| **Implementation Complexity** | Low (Single validation-write mutex) | Higher (Fine-grained write buffer management) |
| **Conditions Checked** | Case 1 OR Case 2 | Case 1 OR Case 2 OR Case 3 |
| **Academic Context** | Standard B.Tech / AKTU syllabus presentation | General textbook formulation (Silberschatz/Korth) |

---

## 6. Worked Example: Validation Succeeds

Consider two transactions $T_1$ and $T_2$ with the following execution trace:

| Metric | Transaction $T_1$ | Transaction $T_2$ |
| :--- | :---: | :---: |
| $Start$ | $0$ | $2$ |
| $Validation$ | $4$ | $8$ |
| $Finish$ | $6$ | $10$ |
| $RS$ | $\{A\}$ | $\{C, D\}$ |
| $WS$ | $\{A, B\}$ | $\{D, E\}$ |

### Validation Steps for $T_2$

1. **Serialization Order:** $TS(T_1) = Validation(T_1) = 4$, $TS(T_2) = Validation(T_2) = 8$. Since $TS(T_1) < TS(T_2)$, $T_2$ must validate against $T_1$.
2. **Check Condition 1:**
   $$Finish(T_1) < Start(T_2) \implies 6 < 2 \quad \text{(False)}$$
3. **Check Condition 2:**
   - Timestamp Check:
     $$Start(T_2) < Finish(T_1) < Validation(T_2) \implies 2 < 6 < 8 \quad \text{(True)}$$
   - Data Set Check:
     $$WS(T_1) \cap RS(T_2) = \{A, B\} \cap \{C, D\} = \varnothing \quad \text{(True)}$$

**Conclusion:** Condition 2 is satisfied. $T_2$ passes validation, enters the Write Phase, and successfully commits!

---

## 7. Worked Example: Validation Fails

Consider the same transaction timestamps, but modified read/write sets:

| Metric | Transaction $T_1$ | Transaction $T_2$ |
| :--- | :---: | :---: |
| $Start$ | $0$ | $2$ |
| $Validation$ | $4$ | $8$ |
| $Finish$ | $6$ | $10$ |
| $RS$ | $\{A\}$ | $\{B, C\}$ |
| $WS$ | $\{A, B\}$ | $\{C, D\}$ |

### Validation Steps for $T_2$

1. **Check Condition 1:**
   $$Finish(T_1) < Start(T_2) \implies 6 < 2 \quad \text{(False)}$$
2. **Check Condition 2:**
   - Timestamp Check:
     $$Start(T_2) < Finish(T_1) < Validation(T_2) \implies 2 < 6 < 8 \quad \text{(True)}$$
   - Data Set Check:
     $$WS(T_1) \cap RS(T_2) = \{A, B\} \cap \{B, C\} = \{B\} \neq \varnothing \quad \text{(False)}$$

**Conclusion:** $T_1$ wrote data item $B$ while $T_2$ was reading data item $B$. Validation fails. $T_2$ is **aborted**, its private workspace is purged, and it is restarted!

---

## 8. Advantages and Disadvantages of OCC

### Advantages

1. **Completely Deadlock-Free:** Because transactions never hold locks while executing, deadlocks cannot occur.
2. **Zero Locking Overhead:** No lock allocation, lock table management, or lock conversion costs during execution.
3. **High Throughput in Read-Heavy Systems:** When write contention is low, transactions execute at maximum concurrency without blocking.
4. **Cascadeless:** Updates are kept private until commit; uncommitted changes are never exposed to concurrent transactions, preventing cascading aborts.

### Disadvantages

1. **Starvation under High Contention:** In write-intensive systems with conflicting data access, long transactions may repeatedly fail validation and restart indefinitely.
2. **Wasted Computation:** If a transaction is aborted during validation, all CPU work and disk reads performed during its Read Phase are discarded.
3. **Storage Overhead:** Maintaining local buffer copies for read and write sets increases memory consumption.

---

## 9. Comparison: Locking vs Timestamp Ordering vs Validation

| Feature | Lock-Based (2PL) | Timestamp-Based (TO) | Validation-Based (OCC) |
| :--- | :--- | :--- | :--- |
| **Core Philosophy** | Pessimistic | Dynamic Serialization | Optimistic |
| **When Checked?** | Prior to every read/write | At every read/write | At commit time (Validation phase) |
| **Deadlock Possibility** | Yes (requires detection/prevention) | No (transactions abort on out-of-order access) | **No** (completely deadlock-free) |
| **Concurrency Mechanism** | Shared/Exclusive locks | Read/Write timestamps on data items | Private workspace + commit validation |
| **Best Workload** | High write contention | General workloads | Read-heavy workloads, low contention |
| **Rollback Risk** | During execution (deadlocks) | During execution (stale operations) | At end of transaction (validation failure) |

---

## 10. Exam-Oriented Summary & Key Takeaways

> [!important] Exam Key Takeaways  
> - **Three Phases:** Read Phase (local buffer) $\rightarrow$ Validation Phase (conflict check) $\rightarrow$ Write Phase (permanent flush).
> - **Serialization Order:** Fixed at the **Validation Phase**, $TS(T_i) = Validation(T_i)$.
> - **Condition 1:** $Finish(T_i) < Start(T_j)$ (completely non-overlapping).
> - **Condition 2:** $Start(T_j) < Finish(T_i) < Validation(T_j)$ and $WS(T_i) \cap RS(T_j) = \varnothing$.
> - **Condition 3 (Concurrent Writes):** $WS(T_i) \cap (RS(T_j) \cup WS(T_j)) = \varnothing$.
> - **Deadlocks:** Impossible under OCC because transactions never hold locks.

---

## 11. Active Recall and Self-Test

> [!question] Test Your Understanding  
> 1. Why is the serialization timestamp assigned at $Validation(T_i)$ rather than $Start(T_i)$ in OCC?
> 2. Explain why OCC is inherently free from deadlocks.
> 3. What assumption allows textbooks to omit Condition 3 and use only the Two-Condition model?
> 4. In Condition 2, why must $WS(T_i) \cap RS(T_j) = \varnothing$? What anomaly would occur if this intersection were non-empty?
> 5. Why is OCC unsuitable for high-contention, write-heavy banking systems?

---

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS U05 - Concurrency Control|DBMS U05 - Concurrency Control Overview]]
- [[DBMS U05 - Locking Techniques|DBMS U05 - Locking Techniques & 2PL]]
- [[DBMS U05 - Timestamp Ordering Protocol|DBMS U05 - Timestamp Ordering Protocol]]
- [[DBMS U05 - Multiversion Concurrency Control|DBMS U05 - Multiversion Concurrency Control]]
- [[DBMS U04 - Serializability|DBMS U04 - Serializability Theory]]
- [[DBMS U04 - Recovery Techniques|DBMS U04 - Recovery Techniques]]
