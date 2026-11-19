---
type: concept
course: DBMS
unit: 5
aliases:
  - DBMS Unit V - Locking Techniques
  - Locking Techniques
  - Two-Phase Locking
  - 2PL
tags:
  - dbms
  - dbms/unit-05
---

# Locking Techniques for Concurrency Control

> [!abstract] Core Concept  
> **Locking** is a concurrency control technique in which a transaction must acquire a lock on a data item before accessing it.
> 
> Locks coordinate concurrent transactions and prevent conflicting operations from executing in an unsafe manner.

## 1. Introduction to Locking

### What is a Lock?

A **Lock** is a mechanism used by a DBMS to control access to a database item by multiple transactions.

Before reading or writing a data item, a transaction requests an appropriate lock from the **Lock Manager**.

- If the requested lock is compatible with existing locks, it is granted.
- If it conflicts with an existing lock, the transaction must wait.

### Why are Locks Required?

Consider two transactions:

- T1 wants to update Account A.
- T2 wants to read Account A.

Without locking, T2 might read an intermediate or uncommitted value while T1 is modifying the account.

Locking controls access and helps maintain **isolation and database consistency**.

### Basic Working of Locking

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant LM as Lock Manager
    participant DB as Database

    T1->>LM: Request lock on A
    LM->>LM: Check compatibility
    LM-->>T1: Lock granted
    T1->>DB: Read / Write A
    T1->>LM: Release lock on A
    LM-->>T1: Lock released
```

> [!important] Key Idea  
> A transaction must obtain permission through a suitable lock before performing the corresponding database operation.

## 2. Types of Locks

The two fundamental lock types are:

### 2.1 Shared Lock (S-Lock)

A **Shared Lock** is also called a _Read Lock_.

- Used when a transaction wants to read a data item.
- Multiple transactions can hold shared locks on the same item.
- A transaction holding an S-lock cannot write that item.

**Example:**

```
T1: S(A) → Read A
T2: S(A) → Read A

Both transactions can read A simultaneously.
```

**Reason:** Reading does not modify the data, so multiple transactions can safely read the same item.

### 2.2 Exclusive Lock (X-Lock)

An **Exclusive Lock** is also called a _Write Lock_.

- Used when a transaction wants to modify a data item.
- Only one transaction can hold an X-lock on an item.
- Other transactions cannot obtain either S or X locks on that item while the X-lock is held.

**Example:**

```
T1: X(A) → Read / Write A
T2: S(A) → Not allowed
T3: X(A) → Not allowed
```

**Reason:** An exclusive lock prevents other transactions from accessing the item in conflicting ways while it is being modified.

### Comparison Between Shared and Exclusive Locks

|Feature|Shared Lock (S)|Exclusive Lock (X)|
|---|---|---|
|Purpose|Reading|Writing|
|Read operation|Allowed|Allowed|
|Write operation|Not allowed|Allowed|
|Multiple transactions|Yes, if all hold S|No|
|Other S-lock|Compatible|Incompatible|
|Other X-lock|Incompatible|Incompatible|

## 3. Lock Compatibility Matrix

A **Lock Compatibility Matrix** determines whether two transactions can hold locks on the same data item simultaneously.

### Basic S-X Compatibility Matrix

|Held Lock ↓ / Requested Lock →|S|X|
|---|---|---|
|**S**|✓|✗|
|**X**|✗|✗|

**Interpretation:**

- S + S = Compatible: Both transactions can read the same item.

- S + X = Incompatible: Reading and writing cannot hold conflicting locks simultaneously.

- X + S = Incompatible: An exclusive lock prevents another transaction from reading the item.

- X + X = Incompatible: Only one transaction can hold exclusive access.

> [!tip] Memory Trick  
> **Shared + Shared = Allowed. Exclusive = No other lock allowed.**

### Example: Lock Compatibility

Suppose T1 and T2 want to read Account A, while T3 wants to update it.

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant LM as Lock Manager
    participant T2 as Transaction T2
    participant T3 as Transaction T3

    T1->>LM: Request S(A)
    LM-->>T1: Granted
    T2->>LM: Request S(A)
    LM-->>T2: Granted
    T3->>LM: Request X(A)
    Note over LM,T3: T3 must wait
    T1->>LM: Release S(A)
    T2->>LM: Release S(A)
    LM-->>T3: Grant X(A)
```

## 4. Lock Manager

The **Lock Manager** is a DBMS component responsible for managing lock requests and releases.

### Functions of Lock Manager

1. Receives lock and unlock requests from transactions.
2. Checks whether the requested lock is compatible with existing locks.
3. Grants compatible lock requests.
4. Places incompatible requests in a waiting queue.
5. Releases locks and processes waiting requests when resources become available.
### Internal Structure

A lock manager typically maintains a **Lock Table** containing:

| Component     | Purpose                                       |
| ------------- | --------------------------------------------- |
| Data Item     | Identifies the locked resource.               |
| Granted Locks | Records transactions currently holding locks. |
| Lock Mode     | Identifies S, X or another lock mode.         |
| Waiting Queue | Stores transactions waiting for locks.        |

```mermaid
sequenceDiagram
    participant T as Transaction
    participant LM as Lock Manager
    participant DB as Database
    participant T2 as Existing Transaction

    T->>LM: Request Lock
    LM->>LM: Check Compatibility

    alt Lock Compatible
        LM-->>T: Grant Lock
        T->>DB: Access Data
        DB-->>T: Return Result
    else Lock Incompatible
        LM->>LM: Add Request to Waiting Queue
        LM-->>T: Lock Request Pending
        Note over T,LM: Transaction waits
        T2->>LM: Release Conflicting Lock
        LM->>LM: Recheck Compatibility
        LM-->>T: Grant Lock
        T->>DB: Access Data
        DB-->>T: Return Result
    end
```

## 5. Lock Conversion

Lock conversion means changing an already-held lock from one mode to another.

There are two types:

### 5.1 Lock Upgrade

Changing a **Shared Lock (S) to an Exclusive Lock (X)**.

It is required when a transaction initially reads a data item but later decides to modify it.

**Example:**

```
T1: S(A) → Read A → X(A) → Write A
```

The upgrade is granted only when the X-lock becomes compatible with all other existing locks.

### 5.2 Lock Downgrade

Changing an **Exclusive Lock (X) to a Shared Lock (S)**.

It is useful when a transaction has finished modifying an item but still needs to read it.

**Example:**

```
T1: X(A) → Write A → S(A) → Read A
```

### Comparison

|Upgrade|Downgrade|
|---|---|
|S → X|X → S|
|Increases access restriction.|Reduces access restriction.|
|Acquires exclusive access.|Converts to shared access.|
|Allowed in the growing phase of basic 2PL.|Marks entry into the shrinking phase.|

> [!warning] Important 2PL Rule  
> After a transaction enters the shrinking phase, it cannot acquire new locks.
> 
> Strict 2PL also requires exclusive locks to remain held until commit or abort, so an X-lock cannot be released early under that protocol.

## 6. Two-Phase Locking Protocol (2PL)

### What is Two-Phase Locking?

**Two-Phase Locking (2PL)** is a locking protocol that divides transaction execution into two phases to ensure **conflict serializability**.

Under 2PL, a transaction cannot acquire any new lock after it has released its first lock.

### Two Phases of 2PL

#### A. Growing Phase

- Transaction can acquire new locks.
- Transaction can upgrade S-locks to X-locks.
- It cannot release any lock.

#### B. Shrinking Phase

- Transaction can release locks.
- It can downgrade X-locks to S-locks.
- It cannot acquire any new locks.

### Diagram of Two-Phase Locking

```mermaid
stateDiagram-v2
    [*] --> Growing
    Growing --> Growing: Acquire lock / Upgrade S to X
    Growing --> Shrinking: First unlock
    Shrinking --> Shrinking: Release lock / Downgrade X to S
    Shrinking --> [*]: Transaction finishes
```

**Remember:** Once a transaction releases its first lock, it enters the shrinking phase and cannot obtain any new lock.

### Example of 2PL
 
Consider transaction T1:

```
T1:
1. Lock-S(A)
2. Read(A)
3. Lock-X(B)
4. Write(B)
5. Unlock(A)
6. Unlock(B)
7. Commit
```

| Operation | Phase     |
| --------- | --------- |
| Lock-S(A) | Growing   |
| Read(A)   | Growing   |
| Lock-X(B) | Growing   |
| Write(B)  | Growing   |
| Unlock(A) | Shrinking |
| Unlock(B) | Shrinking |
| Commit    | End       |

The transaction follows 2PL because all locks are acquired before the first lock is released.

### Lock Point

**Lock Point** is the instant when a transaction acquires its last lock, marking the end of the growing phase.

The order of lock points determines an equivalent serial order for transactions executing under 2PL.

### Properties of 2PL

1. Guarantees **conflict serializability**.
    
2. Divides execution into growing and shrinking phases.
    
3. Prevents a transaction from acquiring new locks after releasing its first lock.
    
4. Does not guarantee freedom from deadlocks.
    
5. Basic 2PL does not necessarily prevent cascading rollbacks.
    

> [!important] Exam Highlight  
> 2PL guarantees conflict serializability, but it does not by itself guarantee recoverability or prevent deadlocks.

## 7. Variants of Two-Phase Locking

Different variants of 2PL provide different levels of protection and concurrency.

### 7.1 Basic Two-Phase Locking

- Follows growing and shrinking phases.
- Locks can be released before transaction commit.
- Guarantees conflict serializability.
- May cause cascading rollbacks and deadlocks.

### 7.2 Strict Two-Phase Locking

In **Strict 2PL**, a transaction must hold all its **exclusive (X) locks** until it commits or aborts.

- Prevents other transactions from reading uncommitted modifications.
- Prevents dirty reads caused by early release of write locks.
- Produces recoverable and strict schedules.
- Prevents cascading rollbacks.
- May reduce concurrency because locks are held longer.

**Example:**

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant DB as Database
    participant T2 as Transaction T2

    T1->>DB: Acquire X(A)
    T1->>DB: Write A
    T2->>DB: Request S(A)
    Note over T2: Must wait
    T1->>DB: COMMIT
    T1->>DB: Release X(A)
    DB-->>T2: Grant S(A)
    T2->>DB: Read committed A
```

### 7.3 Rigorous Two-Phase Locking

In **Rigorous 2PL**, a transaction holds both its **shared (S) and exclusive (X) locks** until commit or abort.

Characteristics:

- Holds all locks until transaction completion.
    
- Provides serializability.
    
- Prevents dirty reads and cascading rollbacks.
    
- Transaction serialization order follows commit order.
    

### 7.4 Conservative Two-Phase Locking

Also called **Static Two-Phase Locking**.

A transaction must acquire all the locks it will need before it starts execution.

- If all required locks are available, they are acquired together.
    
- Otherwise, the transaction waits without acquiring a partial set of locks.
    
- Prevents deadlocks.
    
- Requires knowing all required data items in advance.
    
- May reduce concurrency and resource utilisation.
    

### Comparison of 2PL Variants

|Feature|Basic 2PL|Strict 2PL|Rigorous 2PL|Conservative 2PL|
|---|---|---|---|---|
|Growing and shrinking phases|Yes|Yes|Yes|Two-phase discipline|
|Holds X locks until completion|Not necessary|Yes|Yes|Depends on its completion policy; strictness is not its defining rule|
|Holds S locks until completion|Not necessary|Not necessary|Yes|Depends on its completion policy|
|Conflict serializability|Yes|Yes|Yes|Yes|
|Prevents cascading rollback|Not guaranteed|Yes|Yes|Not guaranteed by the conservative rule alone|
|Deadlock-free|No|No|No|Yes|
|Main feature|Basic locking rule|Holds write locks|Holds all locks|Preclaims all locks|

> [!warning] Common Exam Confusion  
> **Strict 2PL and Rigorous 2PL are not the same.**
> 
> - Strict 2PL: Holds all X-locks until completion.
>     
> - Rigorous 2PL: Holds all S-locks and X-locks until completion.
>     
> - Conservative 2PL: Acquires all required locks before execution to prevent deadlocks.
>     

## 8. Deadlock in Locking Protocols

### What is Deadlock?

A **Deadlock** occurs when two or more transactions wait indefinitely for locks held by one another, so none of them can proceed.

### Example

Consider two transactions:

- T1 holds an X-lock on A and requests an X-lock on B.
    
- T2 holds an X-lock on B and requests an X-lock on A.
    

|Transaction|Holds|Requests|
|---|---|---|
|T1|X(A)|X(B)|
|T2|X(B)|X(A)|

T1 waits for T2, while T2 waits for T1. Neither can continue.

### Wait-For Graph

A **Wait-For Graph** is a directed graph used to detect deadlocks.

- Each node represents a transaction.
    
- An edge Ti → Tj means Ti is waiting for a lock held by Tj.
    
- A cycle in the graph indicates a deadlock (for the standard single-instance lock model).
    

**Example Diagram:**

```mermaid
flowchart LR
    T1["Transaction T1"] -->|"Waiting for B"| T2["Transaction T2"]
    T2 -->|"Waiting for A"| T1
```

The cycle T1 → T2 → T1 represents a deadlock.

### Necessary Conditions for Deadlock

The classical four necessary conditions are:

1. **Mutual Exclusion:** At least one resource cannot be shared simultaneously.
    
2. **Hold and Wait:** A transaction holds one resource while waiting for another.
    
3. **No Preemption:** Resources cannot be forcibly taken away; they are released voluntarily or through transaction rollback.
    
4. **Circular Wait:** A circular chain of transactions exists, with each waiting for a resource held by the next.
    

## 9. Deadlock Handling Techniques

Deadlocks can be handled through prevention, detection and recovery.

### 9.1 Deadlock Prevention

Deadlock prevention ensures that at least one necessary deadlock condition cannot arise.

Common methods:

**A. Conservative 2PL**

All required locks are acquired before execution. A transaction does not hold a partial set while waiting for the remaining locks.

**B. Resource Ordering**

Assign a fixed ordering to data items and require every transaction to request locks in that order.

This prevents circular wait.

**C. Timestamp-Based Schemes**

Transactions receive timestamps. Older transactions have smaller timestamps.

Two important techniques:

#### Wait-Die Scheme

A non-preemptive technique.

- Older transaction requests a lock held by a younger transaction → Older transaction waits.
    
- Younger transaction requests a lock held by an older transaction → Younger transaction aborts (dies).
    

**==Memory trick:** Older waits, younger dies.==

#### Wound-Wait Scheme

A preemptive technique.

- Older transaction requests a lock held by a younger transaction → Younger transaction is aborted.
    
- Younger transaction requests a lock held by an older transaction → Younger transaction waits.
    

==**Memory trick:** Older wounds, younger waits.==

### Wait-Die vs Wound-Wait

|Wait-Die|Wound-Wait|
|---|---|
|Non-preemptive|Preemptive|
|Older transaction waits.|Older transaction aborts younger holder.|
|Younger transaction aborts.|Younger transaction waits.|
|Uses transaction timestamps.|Uses transaction timestamps.|

### 9.2 Deadlock Detection

In this approach, the DBMS allows waiting transactions and periodically checks whether a deadlock exists.

The **Wait-For Graph** is used to detect cycles.

- No cycle: No deadlock in the standard model.
    
- Cycle: Deadlock detected.
    

### 9.3 Deadlock Recovery

After detecting a deadlock, the DBMS selects one transaction as a **Victim**.

```mermaid
flowchart TD
    A(["Start Deadlock Detection"]) --> B{"Deadlock Cycle Found?"}

    B -->|No| C["Continue Transaction Execution"]
    C --> Z(["End"])

    B -->|Yes| D["Select Victim Transaction"]
    D --> E["Abort / Roll Back Victim"]
    E --> F["Release Victim's Locks"]
    F --> G["Allow Waiting Transactions to Continue"]
    G --> H{"Restart Victim?"}

    H -->|Yes| I["Restart Aborted Transaction"]
    I --> J["Resume Transaction Execution"]
    J --> A

    H -->|No| K["Discard Aborted Transaction"]
    K --> Z
```
    

**Victim Selection Factors:**

- Amount of work completed.
    
- Number of locks held.
    
- Cost of rollback.
    
- Transaction priority.
    
- Number of previous aborts.
    

> [!warning] Starvation  
> Starvation occurs when a transaction repeatedly waits or is repeatedly selected as a deadlock victim and never gets a fair opportunity to complete.
> 
> It can be reduced using fair lock queues, priorities or victim-selection policies that account for previous aborts.

## 10. Multiple Granularity Locking

### What is Lock Granularity?

**Lock Granularity** refers to the size or level of the database object on which a lock is applied.

Locks can be applied hierarchically at different levels:
- **Database level** (coarsest)
- **Table level**
- **Page / Block level**
- **Row / Record level** (finest)

```mermaid
flowchart TD
    A["Database"] --> B["Table"]
    B --> C["Page 1"]
    B --> D["Page 2"]
    C --> E["Row 1"]
    C --> F["Row 2"]
    D --> G["Row 3"]
    D --> H["Row 4"]
```

### Coarse-Grained vs Fine-Grained Locking

| Trade-off Dimension | Coarse-Grained (e.g., Table Lock) | Fine-Grained (e.g., Row Lock) |
| :--- | :--- | :--- |
| **Lock Count** | Low (few locks to track). | High (many locks to maintain). |
| **Lock Overhead** | Minimal memory and management cost. | Substantial CPU and memory overhead. |
| **Concurrency** | Low (blocks non-conflicting row access). | High (concurrent access to distinct rows). |
| **Best For** | Bulk analytics, table reorganizations. | High-throughput OLTP transactions. |

### Intention Locks in Multiple Granularity

In a tree hierarchy, locking a low-level node (e.g., a row) requires checking whether ancestor nodes are already locked. Searching every ancestor and descendant would be prohibitively slow ($O(N)$ tree traversal).

To solve this, DBMS uses **Intention Locks** ($IS$, $IX$, $SIX$) at ancestor levels to signal that explicit locks are held or will be acquired lower down in the tree hierarchy:

![[DBMS U05 - Multiple Granularity Locking#4. Intention Locks]]

> [!important] Authoritative Reference  
> For the complete 5×5 compatibility matrix, detailed IX vs SIX conflict analysis, formal locking rules, lock escalation, and worked exam examples, refer directly to the authoritative guide:
> - [[DBMS U05 - Multiple Granularity Locking#5. Lock Compatibility Matrix|Intention Lock Compatibility Matrix]]
> - [[DBMS U05 - Multiple Granularity Locking#6. Multiple Granularity Locking Protocol|Rules of Multiple Granularity Locking Protocol]]
> - [[DBMS U05 - Multiple Granularity Locking#10. Lock Escalation|Lock Escalation Mechanisms]]

## 11. Advantages and Disadvantages of Locking

### Advantages

1. Prevents conflicting read and write operations.
    
2. Helps maintain database consistency.
    
3. Supports conflict-serializable schedules through 2PL.
    
4. Supports safe concurrent access to shared data.
    
5. Different lock granularities provide flexibility.
    

### Disadvantages

1. May cause deadlocks.
    
2. Transactions may have to wait for locks.
    
3. Lock management introduces processing and memory overhead.
    
4. Excessive locking can reduce concurrency.
    
5. Basic 2PL may permit cascading rollbacks.
    

## 12. Comparison of Major Locking Techniques

|Technique|Main Rule|Main Benefit|
|---|---|---|
|Shared Lock|Multiple readers allowed.|Concurrent reading.|
|Exclusive Lock|Exclusive access for writing.|Safe modification.|
|Basic 2PL|Growing and shrinking phases.|Conflict serializability.|
|Strict 2PL|Hold X-locks until completion.|Recoverability and no cascading rollback.|
|Rigorous 2PL|Hold all locks until completion.|Stronger lock retention.|
|Conservative 2PL|Acquire all required locks first.|Deadlock prevention.|
|Multiple Granularity|Lock at different hierarchy levels.|Balances overhead and concurrency.|

## 13. Exam-Oriented Answer Structure

### Question: Explain Two-Phase Locking Protocol with its types.

**Answer structure:**

1. Definition of 2PL.
    
2. Explain Growing Phase.
    
3. Explain Shrinking Phase.
    
4. Draw the 2PL state diagram.
    
5. Explain Basic, Strict, Rigorous and Conservative 2PL.
    
6. Write advantages and limitations.
    
7. Conclude with its role in ensuring conflict serializability.
    

### Question: Explain Deadlock and its handling techniques.

**Answer structure:**

1. Define deadlock.
    
2. Explain using a two-transaction example.
    
3. Draw the Wait-For Graph.
    
4. Explain four necessary conditions.
    
5. Explain prevention, detection and recovery.
    
6. Include Wait-Die and Wound-Wait.
    

### Question: Explain Multiple Granularity Locking.

**Answer structure:**

1. Define lock granularity.
    
2. Draw database hierarchy.
    
3. Explain coarse and fine granularity.
    
4. Explain IS, IX and SIX.
    
5. Draw the compatibility matrix.
    
6. Explain locking protocol rules.
    

## 14. Key Takeaways

> [!summary] Must Remember
> 
> - **S-Lock:** Allows concurrent reading.
>     
> - **X-Lock:** Allows exclusive read/write access.
>     
> - **Lock Manager:** Controls lock requests and releases.
>     
> - **2PL:** Growing phase followed by shrinking phase.
>     
> - **Lock Point:** Acquisition of the final lock.
>     
> - **Strict 2PL:** Holds all X-locks until commit or abort.
>     
> - **Rigorous 2PL:** Holds all S and X locks until completion.
>     
> - **Conservative 2PL:** Acquires all required locks before execution.
>     
> - **Deadlock:** Transactions wait indefinitely for one another.
>     
> - **Wait-For Graph:** A cycle indicates deadlock.
>     
> - **Multiple Granularity:** Locks can be applied at database, table, page and row levels.
>     
> - **SIX:** Shared lock on the current object plus intention to obtain exclusive locks on descendants.
>     

## 15. Active Recall and Self-Test

> [!question] Test Yourself  
> Attempt these questions without looking at the answers.

**Conceptual Questions**

1. What is a lock, and why is it required?
    
2. Differentiate between Shared and Exclusive locks.
    
3. What is a lock compatibility matrix?
    
4. What is the difference between lock upgrade and downgrade?
    
5. Why does locking alone not guarantee serializability?
    

**Protocol Questions**

6. Explain the growing and shrinking phases of 2PL.
    
7. What is a lock point?
    
8. Differentiate between Basic, Strict, Rigorous and Conservative 2PL.
    
9. Why does Strict 2PL prevent cascading rollbacks?
    
10. Does 2PL prevent deadlocks? Explain.
    

**Deadlock Questions**

11. Define deadlock and explain its four necessary conditions.
    
12. What is a Wait-For Graph?
    
13. Differentiate between Wait-Die and Wound-Wait.
    

**Multiple Granularity Questions**

14. What is lock granularity?
    
15. Explain IS, IX and SIX.
    
16. Why are IX and IX compatible?
    
17. Why are SIX and IX incompatible?
    
18. Explain the rules of Multiple Granularity Locking.
    

## 16. One-Minute Revision

|Keyword|Meaning|
|---|---|
|S-Lock|Read lock|
|X-Lock|Write lock|
|Lock Manager|Manages locks|
|Lock Upgrade|S → X|
|Lock Downgrade|X → S|
|Growing Phase|Only acquire locks|
|Shrinking Phase|Only release locks|
|Basic 2PL|Ensures conflict serializability|
|Strict 2PL|Hold X-locks until completion|
|Rigorous 2PL|Hold all locks until completion|
|Conservative 2PL|Acquire all locks before execution|
|Deadlock|Circular waiting|
|Wait-For Graph|Detects deadlocks|
|Wait-Die|Older waits, younger dies|
|Wound-Wait|Older wounds, younger waits|
|IS|Intention Shared|
|IX|Intention Exclusive|
|SIX|Shared + Intention Exclusive|

---

## Related Notes

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS - Transaction Processing Concepts|Transaction Processing Concepts]]
- [[DBMS U05 - Concurrency Control]]
- [[DBMS U05 - Multiple Granularity Locking]]
- [[DBMS U05 - Timestamp Ordering Protocol]]
- [[DBMS U05 - Validation-Based Protocol]]
- [[DBMS U05 - Multiversion Concurrency Control]]
- [[DBMS U04 - Serializability]]
- [[DBMS U04 - Recovery Techniques]]