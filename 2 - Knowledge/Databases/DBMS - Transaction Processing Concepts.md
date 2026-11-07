---
type: concept
course: DBMS
unit: 4
aliases:
  - Transaction Processing Concepts
  - Transaction Management
  - ACID Properties
tags:
  - dbms
  - dbms/unit-04
---

# Transaction Processing Concepts

> [!abstract] Core Concept  
> **Transaction Management** is the core database subsystem that guarantees data integrity and consistency during concurrent access and system failures. A transaction is treated as an atomic unit of execution that transforms the database from one consistent state to another.

## 1. Transaction

===A **Transaction** is a *logical unit of database operations* that performs a particular task. It must execute completely or have no permanent effect.===

### Example: Bank Transfer

Transfer ₹1,000 from Account A to Account B:

```sql
START TRANSACTION;

UPDATE Accounts
SET balance = balance - 1000
WHERE account_id = 'A';

UPDATE Accounts
SET balance = balance + 1000
WHERE account_id = 'B';

COMMIT;
```

If an error or system crash occurs mid-flight:

```sql
ROLLBACK;
```

### Transaction Commands

| Command | Purpose |
| :--- | :--- |
| `BEGIN` / `START TRANSACTION` | Starts transaction execution |
| `COMMIT` | Permanently writes changes to database |
| `ROLLBACK` | Undoes uncommitted changes, restoring previous consistent state |
| `SAVEPOINT` | Creates a selective rollback checkpoint within a transaction |

---

## 2. ACID Properties

The **ACID** properties are four fundamental guarantees that every DBMS must provide to ensure transaction reliability and database integrity.

| Property | Definition | Practical Mechanism | Exam Example |
| :--- | :--- | :--- | :--- |
| **Atomicity** | *All-or-Nothing*: All operations of a transaction succeed or all roll back completely. | Enforced by Recovery Management via **UNDO logs** and Write-Ahead Logging (WAL). | Debit from A and credit to B both succeed, or neither takes effect. |
| **Consistency** | *Integrity Preservation*: A transaction transforms the database from one valid state satisfying all integrity constraints to another valid state. | Maintained by application logic and DBMS integrity constraints (Primary Keys, Foreign Keys, CHECK constraints). | Total sum of balances ($A + B$) remains constant across a transfer. |
| **Isolation** | *Mutual Non-Interference*: Concurrent execution of transactions yields results as if they executed serially. | Enforced by **Concurrency Control Protocols** (Locking, Timestamps, Validation, MVCC). | Two simultaneous transfers do not observe intermediate uncommitted account balances. |
| **Durability** | *Permanence*: Once a transaction commits, its updates persist permanently, even across sudden power failures or system crashes. | Enforced by Recovery Management via **REDO logs**, checkpoints, and non-volatile storage. | Committed bank deposit survives immediate database server reboot. |

### Summary & Memory Trick

- **A**tomicity = All or Nothing (Recovery Manager / UNDO)
- **C**onsistency = Valid State Transition (Integrity Constraints)
- **I**solation = Concurrency Protection (Concurrency Control Manager)
- **D**urability = Permanent Persistence (Recovery Manager / REDO)

> [!important] Exam Key Point  
> - **Atomicity** and **Durability** are managed by the **DBMS Recovery Subsystem** (see [[DBMS U04 - Recovery Techniques]]).  
> - **Isolation** is managed by the **DBMS Concurrency Control Subsystem** (see [[DBMS U05 - Concurrency Control]]).  
> - **Consistency** is a combined responsibility of the application programmer and DBMS integrity constraint enforcement.

---

## 3. Transaction States

A transaction transitions through several distinct states from inception to completion or failure:

| State | Meaning |
| :--- | :--- |
| **Active** | Initial state; transaction is actively executing its read and write operations. |
| **Partially Committed** | The final read/write statement has executed, but updates are still in main-memory buffers (commit is not yet written to stable storage). |
| **Committed** | Transaction has successfully executed and its commit record is permanently logged to stable storage. Changes are permanent. |
| **Failed** | Normal execution can no longer proceed due to hardware error, software bug, or logical violation. |
| **Aborted** | Transaction has been rolled back, database is restored to the pre-transaction state, and locks/resources are released. |
| **Terminated** | Transaction record is purged and execution context leaves the DBMS entirely. |

### State Transition Diagram

```mermaid
stateDiagram-v2
    [*] --> Active
    Active --> Partially_Committed : Final statement executed
    Active --> Failed : Execution failure / Constraint violation
    Partially_Committed --> Committed : Commit log record flushed to disk
    Partially_Committed --> Failed : System crash before commit flush
    Failed --> Aborted : Database rolled back (UNDO applied)
    Committed --> Terminated : Resources released
    Aborted --> Terminated : Restart or kill transaction
    Terminated --> [*]
```

![[Pasted image 20261031032502.png]]

### Important State Distinctions for Exams

- **Failed vs Aborted:**  
  - *Failed* indicates the detection of an error or crash during active/partially committed execution.  
  - *Aborted* indicates that the recovery manager has finished rolling back the database state via UNDO operations and cleared intermediate changes.
- **Partially Committed vs Committed:**  
  - *Partially Committed* means operations finished in RAM, but data is not yet durable. A crash here requires an **abort/rollback**.  
  - *Committed* means the `COMMIT` record has reached non-volatile stable storage (WAL). A crash after this point guarantees **REDO** recovery without loss.

---

## 4. Transaction Schedules

===A **Schedule** (or history) is an ***ordering of operations from multiple transactions*** that preserves the original sequential order of operations within each individual transaction.===

### Notation

| Symbol | Meaning |
| :--- | :--- |
| $R_i(A)$ | Transaction $T_i$ reads data item $A$ |
| $W_i(A)$ | Transaction $T_i$ writes data item $A$ |
| $C_i$ | Transaction $T_i$ commits |
| $A_i$ | Transaction $T_i$ aborts |

### 4.1 Serial Schedule

In a **Serial Schedule**, transactions execute strictly sequentially: all operations of one transaction complete before any operation of another transaction begins.

```mermaid
flowchart LR
    subgraph T1["Transaction T1"]
        A["R1(A)"] --> B["W1(A)"]
    end

    subgraph T2["Transaction T2"]
        C["R2(A)"] --> D["W2(A)"]
    end

    B --> C
```

- **Execution order:** $T_1 \rightarrow T_2$ (or $T_2 \rightarrow T_1$).
- **Advantage:** Always consistent; zero concurrency anomalies.
- **Disadvantage:** Low CPU and disk utilisation; long transactions starve short transactions.

### 4.2 Non-Serial Schedule

In a **Non-Serial Schedule**, operations from different transactions are interleaved.

```mermaid
flowchart LR
    subgraph T1["Transaction T1"]
        A["R1(A)"]
        B["W1(A)"]
    end

    subgraph T2["Transaction T2"]
        C["R2(A)"]
        D["W2(A)"]
    end

    A --> C --> B --> D
```

- **Advantage:** Maximizes hardware utilisation and increases transaction throughput.
- **Risk:** Uncontrolled interleaving can lead to concurrency anomalies (Lost Updates, Dirty Reads, Unrepeatable Reads). Requires serializability enforcement.

### Serial vs Non-Serial Schedule Comparison

| Dimension | Serial Schedule | Non-Serial Schedule |
| :--- | :--- | :--- |
| **Interleaving** | No interleaving; sequential execution. | Operations of multiple transactions are interleaved. |
| **System Throughput** | Low (CPU idle during disk I/O of active transaction). | High (CPU executes other transactions while one awaits disk I/O). |
| **Response Time** | High for transactions queued behind large jobs. | Low average response time. |
| **Correctness** | Intrinsically consistent and safe. | Must satisfy **Serializability** to ensure correctness. |

---

## 5. Serializability as a Correctness Criterion

**Serializability** is the fundamental correctness criterion for concurrent execution: a non-serial schedule is considered correct **if and only if** its overall effect on the database is equivalent to some serial execution of the same transactions.

> [!abstract] Relationship to Concurrency Control  
> Serializability defines **what** a correct schedule is, while concurrency control protocols (such as 2PL, Timestamp Ordering, and MVCC) provide the **mechanisms** to enforce it dynamically.

For the formal classification and taxonomy of serializable schedules, refer to the authoritative breakdown below:

![[DBMS U04 - Serializability#3. Types of Serializability]]

### Navigation to Authoritative Serializability Topics

For exhaustive coverage of serializability theory, algorithms, and solved numerical problems:
- **Conflict Equivalence & Precedence Graphs:** See [[DBMS U04 - Serializability#4. Conflict Serializability|Conflict Serializability & Conflict Operations]] and [[DBMS U04 - Serializability#5. Precedence Graph|Precedence Graph Algorithm & Cycle Detection]].
- **View Equivalence & Blind Writes:** See [[DBMS U04 - Serializability#9. View Serializability|View Serializability]] and [[DBMS U04 - Serializability#10. Blind Write|Blind Writes]].
- **Comparison & Recoverability:** See [[DBMS U04 - Serializability#13. Conflict Serializability vs View Serializability|Conflict vs View Serializability]] and [[DBMS U04 - Serializability#15. Serializability vs Recoverability|Serializability vs Recoverability]].

---

## 6. Quick Revision Sheet: Transaction Management

| Concept | Key Exam Takeaway | Authoritative Note |
| :--- | :--- | :--- |
| **Transaction** | Logical unit of database operations; atomic boundary. | [[DBMS - Transaction Processing Concepts]] |
| **Atomicity** | All-or-nothing execution; maintained by UNDO log. | [[DBMS U04 - Recovery Techniques]] |
| **Consistency** | Database moves from one valid schema state to another. | [[DBMS U01 - Foundations and ER Modeling]] |
| **Isolation** | Concurrent transactions execute without mutual interference. | [[DBMS U05 - Concurrency Control]] |
| **Durability** | Committed updates persist across hardware/system failures. | [[DBMS U04 - Recovery Techniques]] |
| **Partially Committed** | Operations completed in RAM; commit log record pending flush. | [[DBMS - Transaction Processing Concepts]] |
| **Aborted** | Failed transaction completely undone; locks released. | [[DBMS - Transaction Processing Concepts]] |
| **Serial Schedule** | Strictly sequential execution; zero concurrency anomalies. | [[DBMS U04 - Serializability]] |
| **Serializable Schedule** | Interleaved schedule equivalent to a serial execution. | [[DBMS U04 - Serializability]] |

---

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS U04 - Serializability|DBMS Unit IV - Serializability]]
- [[DBMS U04 - Recovery Techniques|DBMS Unit IV - Recovery Techniques]]
- [[DBMS U05 - Concurrency Control|DBMS Unit V - Concurrency Control]]
- [[DBMS - Fundamentals|DBMS Fundamentals]]
