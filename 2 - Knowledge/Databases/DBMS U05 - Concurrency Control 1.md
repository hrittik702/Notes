---
type: unit
course: DBMS
unit: 5
aliases:
  - DBMS Unit V - Concurrency Control
  - Concurrency Control
  - Unit 5
tags:
  - dbms
  - dbms/unit-05
---

# Concurrency Control in DBMS

> [!abstract] Core Concept  
> **Concurrency Control** is the database management subsystem responsible for coordinating simultaneous transaction executions without violating database consistency or allowing concurrency anomalies. It enforces the **Isolation** property of ACID.

## 1. Understanding Concurrency

### What is Concurrency?

**Concurrency** is the execution of multiple transactions during overlapping periods of time.

A DBMS allows multiple users to access and modify the database without requiring each user to wait for every other transaction to finish.

**Example:**

- T1 withdraws ₹1,000 from Account A.
- T2 deposits ₹2,000 into Account B.
- Both transactions access the database during overlapping periods.

This improves ==system throughput== and ==resource utilisation==.

> [!tip] Concurrency vs Parallelism
> 
> - **Concurrency:** Multiple transactions make progress during overlapping periods. Their operations may be interleaved.
>     
> - **Parallelism:** Multiple operations actually execute at the same instant, usually using multiple processors or cores.
>     
> 
> Concurrency does not necessarily mean simultaneous execution.

### Why is Concurrency Control Needed?

Without proper coordination, transactions can interfere with one another.

For example, two transactions may read the same old balance and then overwrite each other's updates. The final database value may be incorrect even though both transactions individually performed valid calculations.

Concurrency control prevents such situations.

## 2. Objectives of Concurrency Control

1. **Consistency:** Maintain database integrity constraints.
2. **Isolation:** Prevent transactions from interfering in an incorrect manner.
3. **Serializability:** Ensure concurrent execution is equivalent to an acceptable serial execution when serializability is the correctness criterion.
4. **Avoid Data Anomalies:** Prevent lost updates, dirty reads and other concurrency problems.
5. **Recoverability:** Help ensure that transaction dependencies do not cause incorrect recovery.
6. **Performance:** Allow concurrent transactions to execute efficiently and improve throughput.

> [!important] Remember  
> The main goal is to achieve **correctness without unnecessarily restricting concurrency**.

## 3. Serial vs Concurrent Execution

### A. Serial Execution

In a serial schedule, one transaction completes before another transaction begins.

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant DB as Database
    participant T2 as Transaction T2

    T1->>DB: Read A
    T1->>DB: Update A
    T1->>DB: Commit
    Note over T1,T2: T1 finishes before T2 starts
    T2->>DB: Read B
    T2->>DB: Update B
    T2->>DB: Commit
```

**Characteristics:**

- Transactions execute one after another.
- No interleaving of operations.
- Easier to maintain correctness.
- Offers less concurrency and may reduce throughput.

### B. Concurrent Execution

In a non-serial schedule, operations of different transactions are interleaved while preserving the internal order of each transaction.

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant DB as Database
    participant T2 as Transaction T2

    T1->>DB: Read A
    T2->>DB: Read B
    T1->>DB: Update A
    T2->>DB: Update B
    T1->>DB: Commit
    T2->>DB: Commit
```

**Characteristics:**

- Multiple transactions make progress together.
- Better resource utilisation.
- Higher transaction throughput.
- Requires concurrency control to prevent incorrect results.

### Comparison

|Serial Execution|Concurrent Execution|
|---|---|
|Sequential transaction execution.|Interleaved transaction operations.|
|No operation interleaving.|Operations of different transactions may interleave.|
|Simpler to manage.|Requires concurrency control.|
|Lower concurrency.|Higher concurrency.|
|May reduce throughput.|Can improve throughput.|

## 4. Common Problems of Concurrent Execution

These problems are called **concurrency anomalies**. They occur when simultaneous transaction operations are not properly controlled.

### 4.1 Lost Update Problem

**Definition:** A Lost Update occurs when two transactions read the same data item and update it, but one transaction overwrites the update made by the other.

**Example:**

Initial Account A = ₹5,000.

- T1 deposits ₹1,000.
- T2 withdraws ₹500.
- Expected balance = ₹5,500.

**Execution:**

|Step|Transaction T1|Transaction T2|
|---|---|---|
|1|Read A = 5000||
|2||Read A = 5000|
|3|Calculate 5000 + 1000||
|4||Calculate 5000 - 500|
|5|Write A = 6000||
|6||Write A = 4500|

<mark>Actual final balance = ₹4,500</mark>, instead of ₹5,500.

T2 overwrites the value written by T1. Therefore, T1's update is lost.

**Mermaid: Lost Update**

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant DB as Database
    participant T2 as Transaction T2

    T1->>DB: Read A = 5000
    T2->>DB: Read A = 5000
    Note over T1,T2: Both read the same old value
    T1->>DB: Write A = 6000
    T2->>DB: Write A = 4500
    Note over DB: T2 overwrites T1's update
    Note over DB: Final balance = 4500
```

**Prevention:** Lock-based protocols, timestamp ordering and other concurrency control techniques.

### 4.2 Dirty Read Problem

**Definition:** A Dirty Read occurs when one transaction reads data modified by another transaction that has **not yet committed**.

**Example:**

1. T1 updates Account A from ₹5,000 to ₹7,000.
2. T2 reads the updated value ₹7,000.
3. T1 fails and performs ROLLBACK.
4. The balance returns to ₹5,000.

T2 has read a value that was never permanently committed.

**Mermaid: Dirty Read**

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant DB as Database
    participant T2 as Transaction T2

    T1->>DB: Write A = 7000
    T2->>DB: Read A = 7000
    Note over T2: Reads uncommitted value
    T1->>DB: ROLLBACK
    Note over DB: A restored to 5000
```

**Prevention:** Strict Two-Phase Locking and appropriate transaction isolation.

### 4.3 Non-Repeatable Read

**Definition:** A Non-Repeatable Read occurs when a transaction reads the same data item twice but obtains different values because another transaction updated and committed that item between the two reads.

**Example:**

1. T1 reads Account A = ₹5,000.
2. T2 updates Account A to ₹6,000 and commits.
3. T1 reads Account A again.
4. T1 now gets ₹6,000.

**Mermaid: Non-Repeatable Read**

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant DB as Database
    participant T2 as Transaction T2

    T1->>DB: First read A
    DB-->>T1: A = 5000
    T2->>DB: Update A = 6000
    T2->>DB: COMMIT
    T1->>DB: Second read A
    DB-->>T1: A = 6000
    Note over T1: Same item, different values
```

**Prevention:** Repeatable Read or Serializable isolation, depending on the required protection.

### 4.4 Phantom Read

**Definition:** A Phantom Read occurs when a transaction executes the same query twice but receives a different set of rows because another transaction inserted, deleted or modified rows matching the query condition.

**Example:**

T1 executes:

```sql
SELECT * FROM Student
WHERE marks > 80;
```

1. First execution returns 5 students.
2. T2 inserts a new student with marks = 90 and commits.
3. T1 executes the same query again.
4. Second execution returns 6 students.

The additional row is called a ==phantom row==.

**Mermaid: Phantom Read**

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant DB as Database
    participant T2 as Transaction T2

    T1->>DB: SELECT students WHERE marks > 80
    DB-->>T1: 5 rows
    T2->>DB: INSERT student with marks = 90
    T2->>DB: COMMIT
    T1->>DB: Execute same SELECT again
    DB-->>T1: 6 rows
    Note over T1: A new matching row appears
```

**Prevention:** Serializable isolation, predicate locking or appropriate range locking.

### 4.5 Comparison of Concurrency Anomalies

|Problem|Main Cause|Result|
|---|---|---|
|Lost Update|One write overwrites another transaction's write.|An update disappears.|
|Dirty Read|Reading uncommitted data.|Transaction uses potentially invalid data.|
|Non-Repeatable Read|Another transaction updates an existing row.|Same row returns a different value.|
|Phantom Read|Another transaction changes the matching row set.|Query returns a different set of rows.|

> [!warning] Important Difference  
> **Non-Repeatable Read:** The value of an already-read row changes.
> 
> **Phantom Read:** The set of rows satisfying a query condition changes.

## 5. Transaction Schedules and Serializability

### What is a Schedule?

A **Schedule** is the chronological order in which operations from multiple concurrent transactions are executed, while preserving the original relative order of operations within each individual transaction.

### Common Notations

| Notation | Meaning |
| :--- | :--- |
| `R1(A)` | Transaction $T_1$ reads data item $A$ |
| `W1(A)` | Transaction $T_1$ writes data item $A$ |
| `R2(B)` | Transaction $T_2$ reads data item $B$ |
| `W2(B)` | Transaction $T_2$ writes data item $B$ |
| `C1` | Transaction $T_1$ commits |
| `A1` | Transaction $T_1$ aborts |

### Types of Schedules

- **Serial Schedule:** All operations of one transaction execute completely before another transaction starts.
- **Non-Serial Schedule:** Operations of different transactions are interleaved.
- **Serializable Schedule:** A concurrent schedule whose end result is mathematically equivalent to some serial schedule of the same transactions.

### What is Serializability?

**Serializability** is the fundamental correctness criterion for concurrent transaction execution. It ensures that interleaving operations does not violate database consistency.

```mermaid
mindmap
  root((Serializability))
    Serial Schedule
    Non Serial Schedule
      Serializable
        Conflict Serializable
        View Serializable
      Non Serializable
```

> [!important] Authoritative Reference: Serializability  
> **Serializability** is the formal theoretical correctness criterion that concurrency control protocols enforce.
> 
> For the authoritative taxonomy of serializable schedules, refer to:
> 
> ![[DBMS U04 - Serializability#3. Types of Serializability]]
> 
> For full precedence graph algorithms, conflict operations, blind writes, and view equivalence proofs, see:
> - [[DBMS U04 - Serializability#4. Conflict Serializability|Conflict Serializability]]
> - [[DBMS U04 - Serializability#5. Precedence Graph|Precedence Graph Algorithm & Cycle Detection]]
> - [[DBMS U04 - Serializability#9. View Serializability|View Serializability]]

## 6. Major Concurrency Control Techniques

Different techniques coordinate concurrent transactions using different mechanisms.

```mermaid
mindmap
  root((Concurrency Control))
    Lock Based Protocol
      Shared Lock
      Exclusive Lock
      Two Phase Locking
      Multiple Granularity
    Timestamp Based Protocol
      Read Timestamp
      Write Timestamp
      Timestamp Ordering
    Validation Based Protocol
      Read Phase
      Validation Phase
      Write Phase
    Multiversion Schemes
      Multiple Data Versions
      Snapshot Reads
```

### 6.1 Lock-Based Protocol

A **Lock** is a mechanism that controls access to a data item. Before accessing a data item, a transaction must acquire an appropriate lock mode.

Two basic types:

| Lock | Read Permission | Write Permission | Mutual Compatibility |
| :--- | :--- | :--- | :--- |
| **Shared (S)** | Allowed | Not allowed | Compatible with other S-locks |
| **Exclusive (X)** | Allowed | Allowed | Incompatible with all locks (S or X) |

- **Shared Lock:** Multiple transactions can hold shared locks on the same item simultaneously.
- **Exclusive Lock:** Only one transaction can hold an exclusive lock on an item, preventing all conflicting accesses.

> [!important] Authoritative Reference: Locking Protocols  
> For complete details on 2PL variants (Basic, Strict, Rigorous, Conservative), lock conversion, deadlock prevention (Wait-Die, Wound-Wait), and recovery, see:
> - [[DBMS U05 - Locking Techniques|DBMS Unit V - Locking Techniques]]
> - [[DBMS U05 - Multiple Granularity Locking|DBMS Unit V - Multiple Granularity (Hierarchical & Intention Locks)]]

### 6.2 Timestamp-Based Protocol

In this technique, every transaction is assigned a unique **timestamp** $TS(T_i)$ when it begins execution.

The timestamp determines the logical serialization order in advance:
- Smaller timestamp = Older transaction (must appear earlier in serialization order).
- Larger timestamp = Younger transaction (must appear later in serialization order).

For every data item $X$, the DBMS maintains:
- **$R\_TS(X)$:** Largest timestamp of any transaction that successfully read $X$.
- **$W\_TS(X)$:** Largest timestamp of any transaction that successfully wrote $X$.

If an operation violates timestamp ordering rules, the transaction is aborted and rolled back with a new timestamp.

> [!important] Authoritative Reference: Timestamp Ordering  
> For complete read/write operation algorithms, detailed decision trees, Thomas's Write Rule, and Strict Timestamp Ordering, see:
> - [[DBMS U05 - Timestamp Ordering Protocol|DBMS Unit V - Timestamp Ordering Protocol]]

### 6.3 Validation-Based Protocol

Also known as **Optimistic Concurrency Control (OCC)**.

It assumes that transaction conflicts are relatively rare. Transactions execute without acquiring locks during their read and computation phases. Before committing, they undergo validation.

**Three phases:**
1. **Read Phase:** Transaction reads data and performs calculations. Updates are buffered in a private local workspace.
2. **Validation Phase:** DBMS checks whether the transaction can safely commit without violating serializability ($Finish(T_i) < Start(T_j)$).
3. **Write Phase:** If validation succeeds, updates are permanently flushed to the database. If validation fails, the transaction is aborted.

```mermaid
flowchart LR
    A["Transaction Starts"] --> B["Read Phase"]
    B --> C["Validation Phase"]
    C --> D{"Validation Successful?"}
    D -->|Yes| E["Write Phase"]
    E --> F["Commit"]
    D -->|No| G["Abort / Restart"]
```

> [!important] Authoritative Reference: Validation Protocol  
> For the formal validation conditions, read/write set intersection tests, timeline representations, and worked failure examples, see:
> - [[DBMS U05 - Validation-Based Protocol|DBMS Unit V - Validation Based Protocol]]

### 6.4 Multiversion Concurrency Control (MVCC)

**MVCC** is a concurrency control technique in which updates do not overwrite existing data in-place; instead, the DBMS creates a new **version** of the data item.

Readers access an appropriate older version snapshot while writers concurrently create a newer version.

```text
Account A Version History:
Version 1 (TS=100) → ₹5,000
Version 2 (TS=200) → ₹6,000
Version 3 (TS=300) → ₹7,000
```

**Key Advantages:**
- **Readers never block writers**, and **writers never block readers**.
- Guarantees consistent snapshot isolation without heavy locking overhead.

> [!important] Authoritative Reference: Multiversion Schemes  
> For Multiversion Timestamp Ordering (MVTO) read/write rules, MV2PL, version cleanup (vacuuming), and real-world database implementations (PostgreSQL, Oracle, MySQL InnoDB), see:
> - [[DBMS U05 - Multiversion Concurrency Control|DBMS Unit V - Multiversion Concurrency Control]]

## 7. Comparison of Concurrency Control Techniques

|Technique|Basic Idea|Main Mechanism|
|---|---|---|
|Lock-Based|Control access before operations.|Shared and Exclusive Locks|
|Timestamp-Based|Order operations using transaction timestamps.|Read_TS and Write_TS|
|Validation-Based|Check conflicts before committing.|Read, Validation and Write phases|
|MVCC|Maintain multiple versions of data.|Version and snapshot management|

## 8. Recovery with Concurrent Transactions

In a multi-user DBMS, multiple transactions execute concurrently. When a system failure or crash occurs, the recovery manager must restore database consistency while accounting for interleaved executions:

### 8.1 Active vs Committed Transactions at Failure

During concurrent recovery, the DBMS uses the Write-Ahead Log (WAL) to inspect transaction status at the time of the crash:
- **REDO List:** Transactions that wrote `<T_i, commit>` before the crash must be **re-done** (reapplying updates to guarantee **Durability**).
- **UNDO List:** Transactions that were active when the failure occurred (logged `<T_i, start>` but lacked `<T_i, commit>`) must be **un-done** (reversing all partial modifications to guarantee **Atomicity**).

### 8.2 Cascading Rollback Prevention

If concurrent transactions read uncommitted modifications from each other, the abort of one transaction forces a cascade of rollbacks across other transactions (**Cascading Rollback**).
- To eliminate cascading aborts in concurrent execution, the concurrency control subsystem enforces **Strict 2PL** or **Strict Timestamp Ordering**, ensuring that no transaction reads or modifies data written by another transaction until that writing transaction has committed or aborted.

> [!important] Authoritative Reference  
> For complete step-by-step log analysis algorithms, active transaction lists, deferred vs immediate modification, and checkpoint recovery procedures, see:
> - [[DBMS U04 - Recovery Techniques#12. Recovery with Concurrent Transactions|Recovery with Concurrent Transactions]]
> - [[DBMS U04 - Recovery Techniques#13. Cascading Rollback|Cascading Rollback Mechanisms]]

## 9. Transaction Execution in Optimistic Concurrency Control

The following state diagram shows the possible execution states of a transaction under a simplified validation-based protocol.

```mermaid
stateDiagram-v2
    [*] --> Active
    Active --> Validation: Read and computation complete
    Validation --> WritePhase: Validation successful
    Validation --> Aborted: Conflict detected
    WritePhase --> Committed: Changes applied
    Aborted --> Active: Restart transaction
    Committed --> [*]
```

**Interpretation:**

- A transaction begins in the Active state.
- It performs its read and computation operations.
- It enters Validation before committing.
- Successful validation allows the transaction to enter the Write Phase.
- Failed validation causes an abort.
- A transaction may be restarted after an abort.

## 10. Advantages of Concurrency Control

1. Maintains database consistency and correctness.
2. Prevents incorrect updates and inconsistent reads.
3. Ensures proper transaction isolation.
4. Improves transaction throughput.
5. Enables efficient sharing of database resources.
6. Supports safe concurrent access by multiple users.

## 11. Exam-Oriented Answer Structure

For a **5–8 marks question: Explain Concurrency Control**, use this order:

1. Definition of concurrency control.
2. Need and objectives.
3. Serial vs concurrent execution.
4. Problems of concurrent execution with examples.
5. Major concurrency control techniques.
6. Conclusion.

**Suggested conclusion:**

Concurrency control is an essential component of DBMS that ensures correct execution of concurrent transactions. It maintains database consistency and isolation while improving system performance through efficient transaction scheduling.

## 12. Active Recall and Self-Test

> [!question] Test Your Understanding  
> Try answering these without looking at the notes.

1. What is the difference between concurrency and parallelism?
2. Why is concurrency control required in DBMS?
3. Explain Lost Update with a transaction schedule.
4. Differentiate between Dirty Read and Non-Repeatable Read.
5. What is the difference between Non-Repeatable Read and Phantom Read?
6. What is a transaction schedule?
7. Define serializability.
8. Explain the four major concurrency control techniques.
9. What are the three phases of Validation-Based Protocol?
10. How does MVCC improve concurrent access?

### One-Minute Revision

|Keyword|Remember|
|---|---|
|Concurrency|Overlapping transaction execution|
|Concurrency Control|Coordination of concurrent transactions|
|Lost Update|One write overwrites another|
|Dirty Read|Reading uncommitted data|
|Non-Repeatable Read|Same row, different value|
|Phantom Read|Different set of matching rows|
|Serializability|Equivalent to serial execution|
|Lock-Based|Uses S and X locks|
|Timestamp-Based|Uses transaction timestamps|
|Validation-Based|Checks conflicts before commit|
|MVCC|Maintains multiple versions|
## Related Notes

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS - Transaction Processing Concepts|Transaction Processing Concepts]]
- [[DBMS U04 - Serializability]]
- [[DBMS U04 - Recovery Techniques]]
- [[DBMS U05 - Locking Techniques]]
- [[DBMS U05 - Multiple Granularity Locking]]
- [[DBMS U05 - Timestamp Ordering Protocol]]
- [[DBMS U05 - Validation-Based Protocol]]
- [[DBMS U05 - Multiversion Concurrency Control]]