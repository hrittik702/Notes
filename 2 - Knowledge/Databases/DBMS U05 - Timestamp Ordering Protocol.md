---
type: concept
course: DBMS
unit: 5
aliases:
  - DBMS Unit V - Timestamp Ordering Protocol
  - Timestamp-Based Ordering Protocol
  - Timestamp Ordering Protocol
  - TO Protocol
  - Thomas's Write Rule
tags:
  - dbms
  - dbms/unit-05
---

# Timestamp-Based Ordering Protocol

> [!abstract] Core Concept  
> **Timestamp-Based Ordering Protocol** is a concurrency control technique in which every transaction receives a unique timestamp. The DBMS uses these timestamps to determine the order in which conflicting operations should execute.
> 
> It ensures that concurrent transactions produce a **conflict-serializable schedule** equivalent to the serial order determined by their timestamps.

## 1. Introduction

In locking protocols, transactions acquire locks before accessing data items.

In timestamp-based protocols, transactions are assigned timestamps when they enter the system. These timestamps determine their logical execution order.

**Basic idea:**

- Older transaction = Smaller timestamp.
    
- Younger transaction = Larger timestamp.
    
- Conflicting operations must follow timestamp order.
    
- If an operation violates the timestamp order, the transaction is rolled back.
    

### Example

Suppose two transactions enter the DBMS:

|Transaction|Timestamp|Age|
|---|---|---|
|T1|10|Older|
|T2|20|Younger|
|T3|30|Youngest|

The required serial order is: 

```mermaid
flowchart LR
    A["T1<br/>TS = 10"] --> B["T2<br/>TS = 20"]
    B --> C["T3<br/>TS = 30"]
```

The DBMS must ensure that conflicting operations are consistent with this order, even when the transactions execute concurrently.

## 2. Timestamp Assignment

A **Timestamp (TS)** is a unique identifier assigned to each transaction when it starts.

It determines the transaction's logical position in the serial execution order.

### Methods of Timestamp Assignment

**1. System Clock**

The DBMS uses the current system time when a transaction starts.

**2. Logical Counter**

The DBMS maintains a counter and increments it whenever a new transaction receives a timestamp.

Example:

```
T1 starts → TS(T1) = 101
T2 starts → TS(T2) = 102
T3 starts → TS(T3) = 103
```

The logical counter provides a unique ordering without depending directly on wall-clock time.

> [!important] Remember  
> A smaller timestamp represents an older transaction, while a larger timestamp represents a younger transaction.

## 3. Timestamp Values Maintained by DBMS

For every data item X, the DBMS maintains two timestamp values:

### 3.1 Read Timestamp [R_TS(X)]

**R_TS(X)** represents the largest timestamp among all transactions that have successfully read data item X.

In simple words, it identifies the youngest transaction that has successfully read X.

**Example:**

- T1 with timestamp 10 reads X.
    
- T2 with timestamp 20 reads X.
    
- T3 with timestamp 30 reads X.
    

Therefore:

```
R_TS(X) = 30
```

### 3.2 Write Timestamp [W_TS(X)]

**W_TS(X)** represents the largest timestamp among all transactions that have successfully written data item X.

In simple words, it identifies the youngest transaction that has successfully written X.

**Example:**

- T1 with timestamp 10 writes X.
    
- T2 with timestamp 20 writes X.
    
- T3 with timestamp 30 writes X.
    

Therefore:

```
W_TS(X) = 30
```

### Initial Values

When a data item has not been read or written by any transaction:

```
R_TS(X) = 0
W_TS(X) = 0
```

### Summary

|Timestamp|Meaning|
|---|---|
|TS(Ti)|Timestamp of transaction Ti.|
|R_TS(X)|Largest timestamp of a transaction that successfully read X.|
|W_TS(X)|Largest timestamp of a transaction that successfully wrote X.|

> [!tip] Memory Trick
> 
> - **R_TS = Last successful Read**
>     
> - **W_TS = Last successful Write**
>     
> - Both maintain the largest transaction timestamp, not the number of reads or writes.
>     

## 4. Basic Timestamp Ordering Protocol

The protocol checks every read and write operation against the timestamps associated with the data item.

There are two major cases:

1. Read Operation
    
2. Write Operation
    

### 4.1 Read Operation: read(X)

Suppose transaction Ti requests:

```
read(X)
```

The DBMS checks:

**Condition 1:**

If:

121294
TS(T_i) < W_TS(X)  
121294

Then:

- The transaction is older than the transaction that last wrote X.
    
- It is attempting to read a value that has already been overwritten.
    
- The read operation is rejected.
    
- Transaction Ti is aborted and rolled back.
    

**Condition 2:**

Otherwise, if:

121294
TS(T_i) \geq W_TS(X)  
121294

Then:

- The read operation is allowed.
    
- The transaction reads X.
    
- Update the read timestamp:
    

121294
R_TS(X)=\max(R_TS(X),TS(T_i))  
121294

### Read Operation Decision Diagram

```mermaid
flowchart TD
    A["Transaction Ti requests read(X)"] --> B{"TS(Ti) < W_TS(X)?"}
    B -->|Yes| C["Reject Read"]
    C --> D["Abort / Rollback Ti"]
    B -->|No| E["Execute read(X)"]
    E --> F["R_TS(X) = max(R_TS(X), TS(Ti))"]
    F --> G(["Continue Transaction"])
```

### Example: Read Operation Allowed

Assume:

```
TS(T1) = 20
W_TS(X) = 10
R_TS(X) = 0
```

T1 requests `read(X)`.

Check:

121294
20 < 10 \quad \text{False}  
121294

Therefore:

- Read operation is allowed.
    
- T1 reads X.
    
- Update:
    

121294
R_TS(X)=\max(0,20)=20  
121294

**Final values:**

```
R_TS(X) = 20
W_TS(X) = 10
```

### Example: Read Operation Rejected

Assume:

```
TS(T1) = 10
W_TS(X) = 20
```

T1 requests `read(X)`.

Check:

121294
10 < 20 \quad \text{True}  
121294

Therefore:

- The read operation is rejected.
    
- T1 is aborted.
    

**Reason:** A younger transaction has already written X. An older transaction cannot now read that newer value without violating the timestamp order.

## 5. Write Operation: write(X)

Suppose transaction Ti requests:

```
write(X)
```

The DBMS checks two conditions.

### Condition 1: Read Timestamp Check

If:

121294
TS(T_i) < R_TS(X)  
121294

Then:

- A younger transaction has already read X.
    
- The older transaction cannot now write X because that would violate the required timestamp order.
    
- The write operation is rejected.
    
- Transaction Ti is aborted and rolled back.
    

### Condition 2: Write Timestamp Check

If:

121294
TS(T_i) < W_TS(X)  
121294

Then:

- A younger transaction has already written X.
    
- Ti is attempting to write an obsolete value.
    
- The write operation is rejected.
    
- Transaction Ti is aborted and rolled back.
    

### Condition 3: Both Conditions Are False

If:

121294
TS(T_i) \geq R_TS(X)  
121294

and

121294
TS(T_i) \geq W_TS(X)  
121294

Then:

- The write operation is allowed.
    
- Update:
    

121294
W_TS(X)=TS(T_i)  
121294

### Write Operation Decision Diagram

```mermaid
flowchart TD
    A["Transaction Ti requests write(X)"] --> B{"TS(Ti) < R_TS(X)?"}
    B -->|Yes| E["Reject Write"]
    B -->|No| C{"TS(Ti) < W_TS(X)?"}
    C -->|Yes| E
    C -->|No| D["Execute write(X)"]
    D --> F["W_TS(X) = TS(Ti)"]
    F --> G(["Continue Transaction"])
    E --> H["Abort / Rollback Ti"]
```

### Example 1: Write Operation Rejected Due to R_TS

Assume:

```
TS(T1) = 10
R_TS(X) = 20
W_TS(X) = 0
```

T1 requests `write(X)`.

Check:

121294
10 < 20 \quad \text{True}  
121294

Therefore, T1 is aborted.

**Reason:** A younger transaction has already read X. Allowing T1 to write X afterward would violate the timestamp order.

### Example 2: Write Operation Rejected Due to W_TS

Assume:

```
TS(T1) = 10
R_TS(X) = 0
W_TS(X) = 20
```

T1 requests `write(X)`.

First condition:

121294
10 < 0 \quad \text{False}  
121294

Second condition:

121294
10 < 20 \quad \text{True}  
121294

Therefore, T1 is aborted.

**Reason:** A younger transaction has already written X. The older transaction cannot overwrite that newer value.

### Example 3: Write Operation Allowed

Assume:

```
TS(T1) = 30
R_TS(X) = 20
W_TS(X) = 10
```

T1 requests `write(X)`.

First condition:

121294
30 < 20 \quad \text{False}  
121294

Second condition:

121294
30 < 10 \quad \text{False}  
121294

Therefore, the write operation is allowed.

Update:

121294
W_TS(X)=30  
121294

## 6. Complete Example of Timestamp Ordering

Consider two transactions:

```
TS(T1) = 10     (Older)
TS(T2) = 20     (Younger)

Initially:
R_TS(X) = 0
W_TS(X) = 0
```

### Schedule

|Step|Transaction|Operation|Result|
|---|---|---|---|
|1|T1|Read(X)|Allowed, R_TS(X) = 10|
|2|T2|Write(X)|Allowed, W_TS(X) = 20|
|3|T1|Write(X)|Rejected, T1 aborted|

**Explanation:**

At Step 1:

121294
10 \geq W_TS(X)=0  
121294

T1 reads X successfully.

121294
R_TS(X)=10  
121294

At Step 2:

121294
20 \geq R_TS(X)=10  
121294

and

121294
20 \geq W_TS(X)=0  
121294

T2 writes X successfully.

121294
W_TS(X)=20  
121294

At Step 3, T1 requests `write(X)`:

121294
10 < R_TS(X)=10  
121294

False.

However:

121294
10 < W_TS(X)=20  
121294

True.

Therefore, T1 is aborted.

> [!important] Conclusion  
> The protocol prevents T1, an older transaction, from performing a write that violates the predetermined timestamp order.

## 7. How Does Timestamp Ordering Guarantee Serializability?

The protocol ensures that conflicting operations execute in the order determined by transaction timestamps.

If:

121294
TS(T_i)<TS(T_j)  
121294

Then every precedence-graph edge between these transactions must point:

121294
T_i \rightarrow T_j  
121294

Therefore, all edges point from older to younger transactions.

A directed cycle cannot exist because timestamps cannot continuously increase and return to their starting value.

```mermaid
flowchart LR
    A["Older Transaction<br/>TS = 10"] --> B["Transaction<br/>TS = 20"]
    B --> C["Younger Transaction<br/>TS = 30"]
    A --> C
```

**Therefore, timestamp ordering guarantees conflict serializability.**

## 8. Thomas's Write Rule

### What is Thomas's Write Rule?

**Thomas's Write Rule** is a modification of the basic timestamp ordering protocol that allows certain obsolete write operations to be ignored instead of aborting the entire transaction.

It improves concurrency by avoiding unnecessary rollbacks.

### Rules of Thomas's Write Rule

For `read(X)`, the rules remain the same as Basic Timestamp Ordering.

For `write(X)`, three conditions are checked:

**Condition 1:**

If:

121294
TS(T_i)<R_TS(X)  
121294

Then:

- Reject the write.
    
- Abort and roll back the transaction.
    

**Condition 2:**

Otherwise, if:

121294
TS(T_i)<W_TS(X)  
121294

Then:

- The write is obsolete.
    
- Ignore the write operation.
    
- The transaction continues.
    

**Condition 3:**

Otherwise:

- Execute the write.
    
- Update:
    

121294
W_TS(X)=TS(T_i)  
121294

### Flow Diagram

```mermaid
flowchart TD
    A["Transaction Ti requests write(X)"] --> B{"TS(Ti) < R_TS(X)?"}
    B -->|Yes| C["Abort Transaction"]
    B -->|No| D{"TS(Ti) < W_TS(X)?"}
    D -->|Yes| E["Ignore Obsolete Write"]
    D -->|No| F["Execute Write"]
    F --> G["Update W_TS(X)"]
    E --> H["Continue Transaction"]
    G --> H
```

### Example

Assume:

```
TS(T1) = 10
TS(T2) = 20

Initially:
R_TS(X) = 0
W_TS(X) = 0
```

Consider this schedule:

```
W1(X)
W2(X)
W1(X)
```

**Step 1: T1 performs W1(X)**

- 10 < 0? No.
    
- 10 < 0? No.
    
- Write is executed.
    

Now:

```
W_TS(X) = 10
```

**Step 2: T2 performs W2(X)**

- 20 < 0? No.
    
- 20 < 10? No.
    
- Write is executed.
    

Now:

```
W_TS(X) = 20
```

**Step 3: T1 performs W1(X) again**

- 10 < 0? No.
    
- 10 < 20? Yes.
    

Under Basic Timestamp Ordering:

- T1 is aborted.
    

Under Thomas's Write Rule:

- The obsolete write is ignored.
    
- T1 is not aborted because of this write operation.
    

### Difference Between Basic TO and Thomas's Write Rule

|Basic Timestamp Ordering|Thomas's Write Rule|
|---|---|
|Obsolete write causes transaction rollback.|Obsolete write is ignored in the applicable case.|
|Lower concurrency.|Higher concurrency.|
|Produces conflict-serializable schedules.|Can allow schedules that are view-serializable but not conflict-serializable.|
|More unnecessary rollbacks may occur.|Reduces unnecessary rollbacks.|

> [!important] Exam Point  
> Thomas's Write Rule is based on the observation that an obsolete write may never be visible to any valid later transaction. Ignoring it can therefore preserve the final effect while avoiding an unnecessary rollback.

## 9. Strict Timestamp Ordering Protocol

### What is Strict Timestamp Ordering?

**Strict Timestamp Ordering** is a variation of basic timestamp ordering that prevents transactions from reading or overwriting uncommitted values written by other transactions.

It ensures **strict schedules**, making transaction recovery easier.

### Working

Suppose T1 has written data item X but has not yet committed.

Now T2 wants to read or write X.

Under strict timestamp ordering:

- T2 must wait until T1 commits or aborts.
    
- If T1 commits, T2 can proceed subject to timestamp-ordering rules.
    
- If T1 aborts, T2 must not use the uncommitted value.
    

### Example

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant DB as Database
    participant T2 as Transaction T2

    T1->>DB: Write X = 500
    Note over T1,DB: T1 has not committed
    T2->>DB: Request Read(X)
    Note over T2: Operation delayed
    T1->>DB: COMMIT
    DB-->>T2: Read permitted
    T2->>DB: Read(X)
    DB-->>T2: Return X = 500
```

### Advantages

1. Prevents dirty reads caused by uncommitted writes.
    
2. Prevents cascading rollbacks.
    
3. Ensures strict and conflict-serializable schedules.
    
4. Makes recovery easier.
    

### Basic TO vs Strict TO

|Basic Timestamp Ordering|Strict Timestamp Ordering|
|---|---|
|Conflicting operations violating timestamp order are rejected.|Some operations are delayed until the previous writer commits or aborts.|
|May allow reading uncommitted data.|Prevents access to uncommitted written values.|
|Cascading rollback may occur.|Prevents cascading rollback.|
|May produce unrecoverable schedules.|Produces strict, recoverable schedules.|
|Does not require waiting for conflicting locks.|May require waiting for transaction completion.|

## 10. Advantages of Timestamp Ordering

1. **Deadlock-Free:** Basic timestamp ordering does not make transactions wait for locks. Conflicting operations are rejected instead.
    
2. **Conflict Serializability:** It guarantees schedules equivalent to the predetermined timestamp order.
    
3. **No Lock Management:** It does not require shared or exclusive locks.
    
4. **Suitable for Some High-Concurrency Workloads:** Transactions can proceed without waiting for locks when their operations respect timestamp order.
    
5. **Simple Ordering Rule:** Transactions are ordered using unique timestamps.
    

## 11. Disadvantages of Timestamp Ordering

1. **Frequent Rollbacks:** Transactions may be aborted when their operations violate timestamp order.
    
2. **Starvation:** A transaction may repeatedly abort and restart.
    
3. **Cascading Rollbacks:** Basic timestamp ordering may allow transactions to read uncommitted values.
    
4. **Timestamp Management Overhead:** The system maintains read and write timestamps for data items.
    
5. **Limited Flexibility:** Transactions must follow the predetermined timestamp order even when a different safe execution order might be possible.
    

## 12. Comparison of Timestamp Ordering and 2PL

|Timestamp Ordering|Two-Phase Locking|
|---|---|
|Uses transaction timestamps.|Uses shared and exclusive locks.|
|Serial order is determined in advance.|Serialization order is determined by lock acquisition.|
|Basic protocol aborts conflicting out-of-order operations.|Transactions may wait for incompatible locks.|
|Basic protocol is deadlock-free.|Deadlocks may occur.|
|May cause frequent rollbacks.|May cause lock waiting.|
|May permit cascading rollback.|Basic 2PL may permit cascading rollback.|

## 13. Exam-Oriented Answer Structure

### Question: Explain Timestamp Ordering Protocol with an example.

**For a 5–10 marks answer, write in this order:**

1. Definition of timestamp ordering.
    
2. Explain timestamp assignment.
    
3. Explain R_TS(X) and W_TS(X).
    
4. Write the read operation rules.
    
5. Write the write operation rules.
    
6. Solve one numerical or transaction example.
    
7. Explain how it guarantees conflict serializability.
    
8. Mention advantages and limitations.
    

### Question: Explain Thomas's Write Rule.

1. Define Thomas's Write Rule.
    
2. Explain why obsolete writes can be ignored.
    
3. Write its three write operation conditions.
    
4. Give the `W1(X), W2(X), W1(X)` example.
    
5. Differentiate it from Basic Timestamp Ordering.
    

### Question: Explain Strict Timestamp Ordering.

1. Define Strict Timestamp Ordering.
    
2. Explain why basic TO can cause cascading rollback.
    
3. Explain waiting for the previous writer to commit or abort.
    
4. Draw the sequence diagram.
    
5. Write its advantages.
    

## 14. Key Takeaways

> [!summary] Must Remember
> 
> - **Timestamp:** Unique identifier assigned to a transaction.
>     
> - **Older Transaction:** Smaller timestamp.
>     
> - **Younger Transaction:** Larger timestamp.
>     
> - **R_TS(X):** Largest timestamp of a successful reader of X.
>     
> - **W_TS(X):** Largest timestamp of a successful writer of X.
>     
> - **Read Rule:** Abort if TS(Ti) < W_TS(X).
>     
> - **Write Rule:** Abort if TS(Ti) < R_TS(X) or TS(Ti) < W_TS(X).
>     
> - **Thomas's Write Rule:** Ignore an obsolete write when TS(Ti) < W_TS(X), provided the R_TS check does not require abort.
>     
> - **Strict TO:** Delays access to an item written by an uncommitted transaction.
>     
> - **Basic TO:** Guarantees conflict serializability and is deadlock-free, but may cause cascading rollback.
>     

## 15. Active Recall and Self-Test

> [!question] Test Yourself

### Conceptual Questions

1. What is timestamp ordering protocol?
    
2. How are timestamps assigned to transactions?
    
3. What is the difference between R_TS(X) and W_TS(X)?
    
4. Why are timestamps used in concurrency control?
    
5. Why is timestamp ordering considered deadlock-free?
    

### Rule-Based Questions

6. Explain the read operation rules with conditions.
    
7. Explain the write operation rules with conditions.
    
8. What happens when TS(Ti) < W_TS(X)?
    
9. What happens when TS(Ti) < R_TS(X)?
    
10. Why is a transaction aborted when timestamp ordering is violated?
    

### Protocol Comparison Questions

11. Explain Thomas's Write Rule.
    
12. Differentiate between Basic TO and Thomas's Write Rule.
    
13. Explain Strict Timestamp Ordering.
    
14. Differentiate between Basic TO and Strict TO.
    
15. Compare Timestamp Ordering with Two-Phase Locking.
    

---

## 16. One-Minute Revision

|Operation / Condition|Action|
|---|---|
|`read(X)` and TS(Ti) < W_TS(X)|Abort|
|`read(X)` and TS(Ti) ≥ W_TS(X)|Read, update R_TS|
|`write(X)` and TS(Ti) < R_TS(X)|Abort|
|`write(X)` and TS(Ti) < W_TS(X)|Abort under Basic TO|
|`write(X)` and both checks pass|Write, update W_TS|
|Obsolete write under Thomas's Rule|Ignore|
|Access to uncommitted written value under Strict TO|Wait|

> [!success] Final Recall  
> **Timestamp Ordering = Fixed Transaction Order + Read/Write Timestamp Checks + Rollback on Violation.**
> 
> Remember the three protocols separately:
> 
> - **Basic TO:** Rejects invalid operations.
>     
> - **Thomas's Write Rule:** Ignores certain obsolete writes.
>     
> - **Strict TO:** Delays access until the previous writer finishes.
>     

---

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS U05 - Concurrency Control|DBMS U05 - Concurrency Control Overview]]
- [[DBMS U05 - Locking Techniques|DBMS U05 - Locking Techniques & 2PL]]
- [[DBMS U05 - Multiple Granularity Locking|DBMS U05 - Multiple Granularity Locking]]
- [[DBMS U05 - Validation-Based Protocol|DBMS U05 - Validation-Based Protocol (OCC)]]
- [[DBMS U05 - Multiversion Concurrency Control|DBMS U05 - Multiversion Concurrency Control (MVCC)]]
- [[DBMS U04 - Serializability|DBMS U04 - Serializability Theory]]
- [[DBMS U04 - Recovery Techniques|DBMS U04 - Recovery Techniques]]