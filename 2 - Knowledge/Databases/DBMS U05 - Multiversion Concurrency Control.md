---
type: concept
course: DBMS
unit: 5
aliases:
  - DBMS Unit V - Multiversion Concurrency Control
  - Multiversion Concurrency Control
  - MVCC
  - MVTO
tags:
  - dbms
  - dbms/unit-05
---

# Multiversion Concurrency Control (MVCC)

> [!abstract] Core Concept  
> **Multiversion Concurrency Control (MVCC)** is a concurrency control technique in which the DBMS maintains multiple versions of a data item instead of immediately replacing its previous value.
> 
> Transactions can read an appropriate version of the data while other transactions create newer versions. This improves **concurrency, read consistency and transaction isolation**.

## 1. Introduction to MVCC

In traditional locking-based protocols, a transaction may have to wait when another transaction holds an incompatible lock on a data item.

MVCC reduces this problem by maintaining multiple versions of data.

Instead of forcing every transaction to access only the latest value, the DBMS can provide a version suitable for that transaction.

### Why is MVCC Needed?

Consider two transactions:

- **T1:** Reads the balance of Account A.
    
- **T2:** Updates the balance of Account A.
    

In a traditional locking approach, T1 and T2 may have to wait for each other because of conflicting locks.

With MVCC:

- T1 can continue reading an older consistent version.
    
- T2 can create a newer version.
    
- Both transactions can make progress without unnecessary read-write blocking.
    

### Basic Idea

Suppose Account A has the following versions:

```
A = ₹5,000  → Version 1
A = ₹6,000  → Version 2
A = ₹7,000  → Version 3
```

Instead of immediately destroying the old value, the DBMS maintains different versions.

A transaction reads the version appropriate to its execution timestamp or snapshot.

### Version History

```mermaid
timeline
    title Account A Version History
    section Initial
        Version 1 : ₹5,000
    section First Update
        Version 2 : ₹6,000
    section Second Update
        Version 3 : ₹7,000
```

> [!important] Remember  
> **Traditional approach:** Update the existing data value.
> 
> **MVCC approach:** Maintain multiple versions so that different transactions can access suitable versions.

## 2. How MVCC Works

The DBMS maintains a history of versions for each data item.

Whenever a successful update creates a new version, the previous version is retained for transactions that may still need it.

### Working Steps

1. A transaction starts and receives a timestamp or snapshot.
    
2. It reads an appropriate version of the required data item.
    
3. When a transaction updates an item, a new version is created.
    
4. Other transactions can continue reading suitable older versions.
    
5. The DBMS manages and eventually removes versions that are no longer required.
    

### Basic Working Diagram

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant DB as Database
    participant T2 as Transaction T2

    T1->>DB: Read Account A
    DB-->>T1: Return Version 1 = 5000

    T2->>DB: Update Account A
    DB->>DB: Create Version 2 = 6000
    DB-->>T2: Update completed

    T1->>DB: Read Account A again
    DB-->>T1: Return its consistent version

    Note over T1,DB: Older version is retained
    Note over T2,DB: Newer version is maintained
```

**Important:** The exact version seen by a transaction depends on the MVCC protocol and isolation level used by the DBMS.

## 3. Important Concepts in MVCC

### 3.1 Data Versions

A **Data Version** is a historical representation of a data item at a particular point in its modification history.

For example:

|Version|Account A|Created By|
|---|---|---|
|Q0|₹5,000|Initial database value|
|Q1|₹6,000|T1|
|Q2|₹7,000|T2|

Each version represents a different value of the same data item.

### 3.2 Version Timestamp

A timestamp identifies the transaction that created a particular version.

In Multiversion Timestamp Ordering, two timestamps are maintained for every version:

- **W-timestamp:** Timestamp of the transaction that created the version.
    
- **R-timestamp:** Largest timestamp of a transaction that successfully read that version.
    

### 3.3 Snapshot

A **Snapshot** is a consistent view of database contents at a particular point in time.

A transaction reads data according to its snapshot rather than necessarily reading the latest value available in the database.

> [!tip] Easy Understanding  
> Think of MVCC as maintaining a history of database values. A transaction reads the appropriate historical version rather than being forced to wait for every update to finish.

## 4. Multiversion Timestamp Ordering (MVTO)

### What is MVTO?

**Multiversion Timestamp Ordering (MVTO)** is a multiversion concurrency control protocol that uses transaction timestamps to determine which version of a data item should be read or modified.

It maintains multiple versions and uses timestamp ordering to ensure **serializability**.

### Version Structure

Each data item Q can have several versions:

$$  
Q_1,\ Q_2,\ Q_3,\ \ldots,\ Q_m  
$$

Each version contains three important fields:

|Field|Meaning|
|---|---|
|Content|Actual value stored in the version.|
|W-timestamp(Qk)|Timestamp of the transaction that created version Qk.|
|R-timestamp(Qk)|Largest timestamp of a transaction that successfully read version Qk.|

### Example

Consider the following versions of data item Q:

|Version|Content|W-timestamp|R-timestamp|
|---|---|---|---|
|Q0|100|0|10|
|Q1|200|20|25|
|Q2|300|30|30|

**Interpretation:**

- Q0 was initially created at timestamp 0.
    
- Q1 was created by a transaction with timestamp 20.
    
- Q2 was created by a transaction with timestamp 30.
    
- A transaction with timestamp 25 has successfully read Q1.
    

### Initialisation Rule

When transaction Ti creates a new version Qk:

$$  
W_TS(Q_k)=TS(T_i)  
$$

$$  
R_TS(Q_k)=TS(T_i)  
$$

The read timestamp is updated whenever a transaction successfully reads that version and has a larger timestamp.

$$  
R_TS(Q_k)=\max(R_TS(Q_k),TS(T_j))  
$$

> [!important] Two Values to Remember
> 
> - **W-TS:** Who created the version?
>     
> - **R-TS:** What is the largest timestamp of a transaction that has read this version?
>     

## 5. Rules of Multiversion Timestamp Ordering

This is the most important part of MVTO.

Suppose transaction Ti performs either:

- `read(Q)`
    
- `write(Q)`
    

The DBMS first selects an appropriate version of Q.

### Version Selection Rule

Select version Qk whose write timestamp is the largest value that does not exceed the timestamp of Ti.

$$  
W_TS(Q_k)=  
\max{W_TS(Q_j)\mid W_TS(Q_j)\leq TS(T_i)}  
$$

In simple words, select the **latest version available according to the transaction's timestamp**.

There are two main operations.

### 5.1 Read Operation

When transaction Ti requests `read(Q)`:

**Step 1:** Select version Qk using the version selection rule.

**Step 2:** Return the content of Qk.

**Step 3:** Update its read timestamp if required.

$$  
R_TS(Q_k)=  
\max(R_TS(Q_k),TS(T_i))  
$$

**Result:** The read operation is allowed and the transaction receives the appropriate version.

### Read Operation Example

Assume the following versions:

|Version|Value|W-TS|R-TS|
|---|---|---|---|
|Q0|100|0|0|
|Q1|200|20|20|

Two transactions request to read Q:

```
T1: TS = 10
T2: TS = 30
```

**T1 requests read(Q):**

The latest version whose W-TS is less than or equal to 10 is Q0.

T1 reads:

```
Q0 = 100
```

**T2 requests read(Q):**

The latest version whose W-TS is less than or equal to 30 is Q1.

T2 reads:

```
Q1 = 200
```

Both transactions successfully read different versions of the same data item.

### Visual Representation

```mermaid
sequenceDiagram
    participant T1 as T1 (TS 10)
    participant DB as Version Manager
    participant T2 as T2 (TS 30)

    Note over DB: Q0 = 100, W-TS = 0
    Note over DB: Q1 = 200, W-TS = 20

    T1->>DB: Request read(Q)
    DB-->>T1: Return Q0 = 100

    T2->>DB: Request read(Q)
    DB-->>T2: Return Q1 = 200

    Note over T1,T2: Both reads succeed
```

> [!important] Exam Point  
> Under basic MVTO, read operations always succeed because the DBMS selects an appropriate existing version instead of forcing the transaction to wait for a newer version.

### 5.2 Write Operation

When transaction Ti requests `write(Q)`:

**Step 1:** Select version Qk whose W-TS is the largest value less than or equal to TS(Ti).

**Step 2:** Check the read timestamp of that version.

**Condition 1:**

If:

$$  
TS(T_i)<R_TS(Q_k)  
$$

Then:

- A younger transaction has already read this version.
    
- Allowing the older transaction to create its write would violate timestamp ordering.
    
- The write operation is rejected.
    
- Transaction Ti is rolled back.
    

**Condition 2:**

Otherwise, if:

$$  
TS(T_i)=W_TS(Q_k)  
$$

Then:

- The selected version was created by the same transaction.
    
- Its contents are overwritten instead of creating another version.
    

**Condition 3:**

Otherwise:

- A new version Qnew is created.
    
- Its write and read timestamps are initialised with TS(Ti).
    

$$  
W_TS(Q_{new})=TS(T_i)  
$$

$$  
R_TS(Q_{new})=TS(T_i)  
$$

### Write Operation Decision Diagram

```mermaid
flowchart TD
    A["Transaction Ti requests write(Q)"] --> B["Select Qk: Latest version with W-TS ≤ TS(Ti)"]
    B --> C{"TS(Ti) < R-TS(Qk)?"}
    C -->|Yes| D["Abort / Rollback Ti"]
    C -->|No| E{"TS(Ti) = W-TS(Qk)?"}
    E -->|Yes| F["Overwrite Existing Version Qk"]
    E -->|No| G["Create New Version Qnew"]
    G --> H["Initialise W-TS and R-TS"]
    F --> I(["Continue Transaction"])
    H --> I
```

## 6. Worked Example: Write Operation Allowed

Assume the initial version:

```
Q0:
Content = 100
W-TS = 0
R-TS = 0
```

Transaction T1 has:

```
TS(T1) = 10
```

T1 requests:

```
write(Q = 150)
```

**Step 1: Select the version**

The latest available version with W-TS less than or equal to 10 is Q0.

**Step 2: Check the read timestamp**

$$  
TS(T_1)<R_TS(Q_0)  
$$

$$  
10<0 \quad \text{False}  
$$

The transaction is not aborted.

**Step 3: Check whether it is the same writer**

$$  
TS(T_1)=W_TS(Q_0)  
$$

$$  
10=0 \quad \text{False}  
$$

Therefore, a new version is created.

**Final version history:**

|Version|Content|W-TS|R-TS|
|---|---|---|---|
|Q0|100|0|0|
|Q1|150|10|10|

<mark>Write Operation Successful</mark>

The previous version is retained, and the updated value is stored as a new version.

## 7. Worked Example: Write Operation Rejected

This example explains why the read timestamp check is important.

Assume:

```
Q0:
Content = 100
W-TS = 0
R-TS = 0
```

Two transactions:

```
T1: TS = 10
T2: TS = 20
```

### Step 1: T2 Reads Q

T2 selects Q0 because its W-TS is the largest value less than or equal to 20.

T2 reads:

```
Q = 100
```

Update:

$$  
R_TS(Q_0)=\max(0,20)=20  
$$

Now:

```
Q0:
Content = 100
W-TS = 0
R-TS = 20
```

### Step 2: T1 Attempts to Write Q

T1 requests:

```
write(Q = 150)
```

T1 selects Q0 because:

$$  
W_TS(Q_0)\leq TS(T_1)  
$$

$$  
0\leq10  
$$

Now check the write condition:

$$  
TS(T_1)<R_TS(Q_0)  
$$

$$  
10<20 \quad \text{True}  
$$

Therefore, T1 is aborted.

<mark>Write Operation Rejected</mark>

**Reason:**

T2 has already read the old version Q0.

According to timestamp order, T1 is older than T2. Therefore, T1 should have created its version before T2 read Q.

Allowing T1 to create the version now would violate the required serial order.

> [!important] Remember  
> In MVTO, the read timestamp check prevents an older transaction from creating a new version after a younger transaction has already read an older version that should have been replaced.

## 8. Why Does MVTO Guarantee Serializability?

MVTO assigns a logical timestamp order to all transactions.

Each transaction reads the latest version whose write timestamp does not exceed its own timestamp.

When a transaction writes, the protocol checks whether a younger transaction has already read the selected version.

- If no such conflicting read exists, the new version is created.
    
- If such a read exists, the transaction is aborted.
    

Therefore, successful reads and writes remain consistent with the predetermined timestamp order.

**Result:** MVTO guarantees serializability.

## 9. Multiversion Two-Phase Locking (MV2PL)

Another multiversion scheme is **Multiversion Two-Phase Locking (MV2PL)**.

It combines multiversion storage with two-phase locking.

### Working

1. It distinguishes between read-only transactions and update transactions.
    
2. Update transactions acquire shared and exclusive locks.
    
3. Update transactions hold their locks until commit or abort, following **Rigorous 2PL**.
    
4. Each successful write creates a new version of the data item.
    
5. Read-only transactions receive a timestamp and use multiversion timestamp ordering to select versions for reading.
    

### Main Idea

- Read-only transactions can read suitable versions without waiting for update transactions to release their write locks.
    
- Update transactions use locking to coordinate modifications.
    
- Multiple versions preserve earlier values for readers.
    

> [!note] Exam Point  
> **MVTO:** Uses timestamp ordering to coordinate both reads and writes.
> 
> **MV2PL:** Combines multiversion storage with rigorous locking for update transactions.

## 10. Advantages of MVCC

1. **Higher Read Concurrency:** Readers can access older versions while writers create newer versions.
    
2. **Reduced Read-Write Blocking:** Reading an older version generally does not require waiting for an active writer.
    
3. **Consistent Snapshots:** Transactions can read data from a consistent point in time.
    
4. **Improved Performance:** Particularly useful in read-heavy database workloads.
    
5. **Isolation:** Helps prevent dirty reads by exposing appropriate committed versions.
    

## 11. Disadvantages of MVCC

1. **Additional Storage:** Multiple versions require extra storage space.
    
2. **Version Management:** The DBMS must track and maintain multiple versions.
    
3. **Garbage Collection:** Old versions must be removed when no active transaction needs them.
    
4. **Write Conflicts:** Concurrent updates to the same data may still require waiting or transaction rollback.
    
5. **Implementation Complexity:** Maintaining snapshots and version history requires additional mechanisms.
    

## 12. MVCC in Real Database Systems

MVCC is used in practical database systems, although their internal implementations differ.

### PostgreSQL

PostgreSQL uses MVCC to provide consistent snapshots of database data.

- Each SQL statement sees a snapshot appropriate to its isolation level.
    
- Readers generally do not block writers, and writers generally do not block ordinary readers.
    
- Old row versions are eventually cleaned up by vacuum processes.
    

### Oracle Database

Oracle uses multiversion read consistency.

- It maintains older data information using **UNDO data**.
    
- Queries can reconstruct a consistent version of data from an earlier point in time.
    
- Readers can access consistent data while other transactions modify the database.
    

> [!important] Practical Understanding  
> MVCC does not mean that a DBMS never uses locks. Systems such as PostgreSQL and Oracle still use locks for certain operations and conflicting updates.
> 
> Its main benefit is reducing unnecessary blocking between readers and writers.

## 13. Comparison of MVCC and Traditional Locking

|MVCC|Traditional Locking|
|---|---|
|Maintains multiple versions of data.|Normally accesses the currently protected data item.|
|Readers can access suitable older versions.|Readers may wait for conflicting write locks.|
|Reduces read-write blocking.|May experience read-write blocking.|
|Requires additional version storage.|Requires lock management.|
|Requires version cleanup.|Requires lock release and management.|
|Suitable for read-heavy workloads.|Useful for controlling conflicting operations.|

## 14. Comparison of Multiversion Schemes

|MVTO|MV2PL|
|---|---|
|Uses timestamp ordering.|Combines locking and multiversion storage.|
|Uses W-TS and R-TS for every version.|Uses locks for update transactions and version timestamps.|
|Reads select versions according to transaction timestamps.|Read-only transactions use timestamp-based version selection.|
|Writes may cause transaction rollback.|Update transactions follow rigorous 2PL.|
|Does not require conventional locking for its basic operations.|Uses shared and exclusive locks for update transactions.|

## 15. Exam-Oriented Answer Structure

### Question: Explain Multiversion Concurrency Control.

**For a 5–10 marks answer, write in this order:**

1. Define MVCC.
    
2. Explain why multiple versions are maintained.
    
3. Explain how transactions read suitable versions.
    
4. Explain the benefits of multiple versions.
    
5. Give an example of two transactions reading different versions.
    
6. Write advantages and disadvantages.
    

### Question: Explain Multiversion Timestamp Ordering Protocol.

**For a 5–10 marks answer, write in this order:**

1. Define MVTO.
    
2. Explain the version structure.
    
3. Explain W-TS and R-TS.
    
4. Write the version selection rule.
    
5. Explain the read operation.
    
6. Explain the write operation and its conditions.
    
7. Solve a worked example.
    
8. Explain how it guarantees serializability.
    

### Most Important Formulas

**Version Selection Rule:**

$$  
W_TS(Q_k)=  
\max{W_TS(Q_j)\mid W_TS(Q_j)\leq TS(T_i)}  
$$

**Read Timestamp Update:**

$$  
R_TS(Q_k)=  
\max(R_TS(Q_k),TS(T_i))  
$$

**Write Rejection Condition:**

$$  
TS(T_i)<R_TS(Q_k)  
$$

**New Version Initialisation:**

$$  
W_TS(Q_{new})=TS(T_i)  
$$

$$  
R_TS(Q_{new})=TS(T_i)  
$$

## 16. Key Takeaways

> [!summary] Must Remember
> 
> - **MVCC:** Maintains multiple versions of data.
>     
> - **Version:** Historical value of a data item.
>     
> - **Snapshot:** Consistent view of database contents at a point in time.
>     
> - **MVTO:** Uses transaction timestamps to select and manage versions.
>     
> - **W-TS:** Timestamp of the transaction that created a version.
>     
> - **R-TS:** Largest timestamp of a transaction that read a version.
>     
> - **Read Operation:** Select the latest version with W-TS less than or equal to the transaction timestamp.
>     
> - **Write Operation:** Create a new version unless the read timestamp check requires rollback or the same transaction is updating its own version.
>     
> - **MV2PL:** Combines multiversion storage and rigorous locking.
>     
> - **Version Cleanup:** Removes old versions that are no longer needed.
>     

## 17. Active Recall and Self-Test

> [!question] Test Yourself

### Conceptual Questions

1. What is MVCC?
    
2. Why does MVCC maintain multiple versions?
    
3. Differentiate between MVCC and traditional locking.
    
4. What is a snapshot?
    
5. What is the difference between MVTO and MV2PL?
    

### Protocol Questions

6. Define Multiversion Timestamp Ordering.
    
7. Explain the fields maintained for each version.
    
8. How does the version selection rule work?
    
9. Explain the read operation in MVTO.
    
10. Explain the write operation in MVTO.
    
11. Why can a transaction be aborted during a write operation?
    
12. How does MVTO guarantee serializability?
    

### Application Questions

13. Given several versions of Q with different W-TS values, determine which version is read by a transaction.
    
14. Given W-TS, R-TS and transaction timestamps, determine whether a write is allowed.
    
15. Explain how two transactions with different timestamps can read different versions of the same data item.
    

---

## 18. One-Minute Revision

|Keyword|Meaning|
|---|---|
|MVCC|Multiple versions of data|
|MVTO|Multiversion Timestamp Ordering|
|MV2PL|Multiversion Two-Phase Locking|
|Snapshot|Consistent database view|
|Content|Value of a version|
|W-TS|Timestamp of version creator|
|R-TS|Largest timestamp of successful reader|
|Version Selection|Largest W-TS not exceeding transaction TS|
|Read Operation|Select and return suitable version|
|Write Rejection|TS(Ti) < R-TS(Qk)|
|New Version|Created after successful write|
|Version Cleanup|Removal of unnecessary old versions|

> [!success] Final Recall  
> **MVCC = Multiple Versions + Suitable Version Selection + Consistent Reads.**
> 
> **MVTO = Version Selection + Read Timestamp + Write Timestamp + Timestamp Ordering.**

---

## Related Notes

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS U05 - Concurrency Control]]
- [[DBMS U05 - Locking Techniques]]
- [[DBMS U05 - Multiple Granularity Locking]]
- [[DBMS U05 - Timestamp Ordering Protocol]]
- [[DBMS U05 - Validation-Based Protocol]]
- [[DBMS U04 - Serializability]]
- [[DBMS U04 - Recovery Techniques]]