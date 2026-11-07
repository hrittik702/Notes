---
type: concept
course: DBMS
unit: 4
aliases:
  - DBMS Unit IV - Recovery Techniques
  - Database Recovery Techniques
  - Recovery Techniques
  - Write-Ahead Logging
tags:
  - dbms
  - dbms/unit-04
---

# Database Recovery Techniques in DBMS

> [!abstract] Core Concept  
> **Database Recovery** is the process of restoring a database to a correct and consistent state after a failure.
> 
> It ensures that transactions satisfy the **Atomicity and Durability** properties of ACID.
> 
> The primary goal is to ensure that committed transactions are preserved and incomplete transactions do not leave partial changes in the database.

## 1. Introduction to Database Recovery

A DBMS stores important data permanently, but failures can occur while transactions are executing or data is being written to storage.

For example, suppose a bank transaction transfers ₹1,000 from Account A to Account B.

The transaction performs:

1. Deduct ₹1,000 from Account A.
    
2. Add ₹1,000 to Account B.
    

Suppose the system crashes after Step 1 but before Step 2.

The database is now inconsistent because money has been deducted from A but not credited to B.

**Database Recovery** helps restore the database to a consistent state by undoing incomplete operations or redoing committed operations.

### Objectives of Database Recovery

1. **Atomicity:** Ensure that either all operations of a transaction are performed or none are performed.
    
2. **Durability:** Ensure that committed changes are not lost after a system failure.
    
3. **Consistency:** Restore the database to a valid state.
    
4. **Failure Handling:** Recover data after transaction failures, system crashes and disk failures.
    
5. **Data Protection:** Prevent permanent loss of committed information.
    

> [!important] Remember
> 
> - **Atomicity → Undo incomplete transactions.**
>     
> - **Durability → Redo committed transactions when necessary.**
>     

## 2. Types of Database Failures

Database failures are generally classified into three major categories.

### 2.1 Transaction Failure

A transaction failure occurs when an individual transaction cannot complete successfully.

**Causes:**

- Logical errors in a transaction.
    
- Invalid input or constraint violation.
    
- Arithmetic errors such as division by zero.
    
- Deadlock victim selection.
    
- Explicit transaction rollback.
    

**Recovery:** The DBMS rolls back the incomplete transaction using its log records.

### 2.2 System Failure (System Crash)

A system failure occurs when the DBMS or operating system crashes, causing the loss of information stored in volatile memory.

**Causes:**

- Power failure.
    
- Operating system crash.
    
- Hardware malfunction.
    
- DBMS software failure.
    

**Recovery:** The DBMS uses the transaction log to undo incomplete transactions and redo committed transactions when required.

### 2.3 Media Failure (Disk Failure)

A media failure occurs when the secondary storage containing database files becomes damaged or inaccessible.

**Causes:**

- Hard disk failure.
    
- Storage device damage.
    
- Disk corruption.
    
- Physical damage to storage media.
    

**Recovery:** The database is restored from a backup, and available archived logs are applied to reconstruct committed changes.

### Comparison of Database Failures

|Failure Type|Cause|Recovery Method|
|---|---|---|
|Transaction Failure|Logical error, deadlock, rollback|Transaction rollback|
|System Failure|Power failure, OS crash|Log-based recovery|
|Media Failure|Disk crash or corruption|Backup and log restoration|

### Classification Diagram

```
mindmap
  root((Database Failures))
    Transaction Failure
      Logical Error
      System Error
      Deadlock
      Rollback
    System Failure
      Power Failure
      OS Crash
      Hardware Failure
    Media Failure
      Disk Crash
      Data Corruption
      Storage Damage
```

## 3. Recovery Concepts

Before understanding recovery techniques, three important concepts must be clear.

### 3.1 Transaction Log

A **Transaction Log** is a file maintained by the DBMS that records transaction activities and database modifications.

It contains sufficient information to restore the database after a failure.

A log is generally stored on stable storage so that it survives a system crash.

### Types of Log Records

|Log Record|Meaning|
|---|---|
|`<START T1>`|Transaction T1 has started.|
|`<T1, A, 1000, 900>`|T1 changes A from 1000 to 900.|
|`<COMMIT T1>`|T1 successfully commits.|
|`<ABORT T1>`|T1 is aborted.|
|`<CHECKPOINT>`|A checkpoint is recorded.|

**Example:**

```
<START T1>
<T1, A, 5000, 4500>
<T1, B, 3000, 3500>
<COMMIT T1>
```

Interpretation:

- T1 starts.
    
- A changes from 5000 to 4500.
    
- B changes from 3000 to 3500.
    
- T1 commits successfully.
    

### Before Image and After Image

A log record containing old and new values maintains two important pieces of information.

- **Before Image (BFIM):** Original value before modification.
    
- **After Image (AFIM):** Updated value after modification.
    

Example:

```
<T1, A, 5000, 4500>
```

|Image|Value|
|---|---|
|Before Image|5000|
|After Image|4500|

> [!tip] Memory Trick  
> **BFIM = Before Modification Image.**
> 
> **AFIM = After Modification Image.**

### 3.2 UNDO Operation

**UNDO** reverses the changes made by a transaction and restores the previous values.

It uses the **Before Image** recorded in the log.

Example:

```
Log:
<T1, A, 5000, 4500>
```

If T1 must be rolled back:

```
A = 5000
```

**Purpose:** Maintains Atomicity by removing incomplete transaction effects.

### 3.3 REDO Operation

**REDO** reapplies the changes made by a transaction using the **After Image** recorded in the log.

Example:

```
Log:
<T1, A, 5000, 4500>
```

If T1 committed but its update was not permanently written to the database:

```
A = 4500
```

**Purpose:** Maintains Durability by restoring committed changes.

### Comparison: UNDO vs REDO

|UNDO|REDO|
|---|---|
|Reverses database modifications.|Reapplies database modifications.|
|Uses Before Image.|Uses After Image.|
|Restores old values.|Restores new values.|
|Used for incomplete transactions.|Used for committed transactions whose changes may be missing from disk.|
|Normally performed in reverse log order.|Normally performed in forward log order.|

> [!important] Remember  
> **UNDO = Go Back to Old Value.**
> 
> **REDO = Apply New Value Again.**

## 4. Write-Ahead Logging (WAL)

### What is Write-Ahead Logging?

**Write-Ahead Logging (WAL)** is a recovery mechanism that ensures the relevant log records are written to stable storage before the corresponding modified database pages are written to disk.

It ensures that the DBMS has enough log information to recover changes after a crash.

### Rules of WAL

**Rule 1: Log Before Data**

The log record describing a modification must reach stable storage before the corresponding modified database page is written to disk.

**Rule 2: Log Before Commit Confirmation**

The commit record and all required preceding log records must be written to stable storage before the DBMS confirms the transaction's successful commit.

### WAL Working

```
sequenceDiagram
    participant T as Transaction
    participant L as Transaction Log
    participant D as Database Disk

    T->>L: Record old and new values
    L->>L: Flush log to stable storage
    Note over L: Log is safely stored
    T->>D: Write modified data page
    T->>L: Write COMMIT record
    L->>L: Flush commit record
    Note over T,L: Transaction commit acknowledged
```

### Why is WAL Important?

Suppose a system crashes after a transaction modifies a database page but before that page is permanently stored.

Because WAL ensures that the corresponding log record was stored first, the DBMS can use the log to undo or redo the operation.

> [!important] Exam Definition  
> WAL ensures that **log records reach stable storage before corresponding modified database pages are written to disk**.

## 5. Log-Based Recovery

### What is Log-Based Recovery?

**Log-Based Recovery** is a recovery technique in which the DBMS maintains a transaction log containing information about database modifications.

After a failure, the log is examined to determine which operations must be undone and which must be redone.

### Types of Log-Based Recovery

There are two major techniques:

1. Deferred Database Modification.
    
2. Immediate Database Modification.
    

```
mindmap
  root((Log-Based Recovery))
    Deferred Modification
      NO-UNDO
      REDO
    Immediate Modification
      UNDO
      REDO
```

## 6. Deferred Database Modification

### What is Deferred Database Modification?

**Deferred Database Modification** is a recovery technique in which actual database updates are postponed until the transaction successfully reaches its commit point.

During transaction execution, modifications are stored in the transaction workspace and recorded in the log.

The actual database is updated only after successful commit.

It is also called:

==NO-UNDO / REDO==

### Working Steps

1. Transaction starts and a start record is written to the log.
    
2. Modification operations are recorded in the log.
    
3. Changes are maintained in the transaction's local workspace.
    
4. When the transaction is ready to commit, the log is force-written to stable storage.
    
5. The commit record is written.
    
6. The transaction's updates are applied to the database.
    

### Working Diagram

```
sequenceDiagram
    participant T as Transaction T1
    participant L as Transaction Log
    participant W as Local Workspace
    participant DB as Database

    T->>L: Write START record
    T->>W: Calculate updated values
    T->>L: Record update information
    Note over DB: Database remains unchanged
    T->>L: Write COMMIT record
    L-->>T: Commit log secured
    T->>DB: Apply updated values
    Note over DB: Changes are now applied
```

### Example

Initial values:

```
A = 5000
B = 3000
```

Transaction T1 transfers ₹500 from A to B.

Log:

```
<START T1>
<T1, A, 5000, 4500>
<T1, B, 3000, 3500>
<COMMIT T1>
```

Before commit:

```
Database:
A = 5000
B = 3000
```

After successful commit and application of updates:

```
Database:
A = 4500
B = 3500
```

### Recovery in Deferred Modification

Two situations are possible.

**Case 1: Transaction Has Not Committed**

```
<START T1>
<T1, A, 5000, 4500>
SYSTEM CRASH
```

T1 has not committed.

- Its modifications were not applied to the database.
    
- No UNDO operation is required.
    
- The transaction's incomplete log records are ignored.
    

**Case 2: Transaction Has Committed**

```
<START T1>
<T1, A, 5000, 4500>
<COMMIT T1>
SYSTEM CRASH
```

T1 has committed.

- The updates may not have reached the database disk.
    
- REDO is performed using the log.
    
- The new value is restored.
    

### Advantages

1. No UNDO operation is required.
    
2. Recovery is simpler.
    
3. Incomplete transactions do not modify the actual database.
    
4. Prevents uncommitted modifications from reaching the database under this scheme.
    

### Disadvantages

1. Changes are applied only after commit.
    
2. Requires transaction workspace to maintain pending changes.
    
3. Large transactions may require significant temporary storage.
    
4. Applying many updates after commit can introduce overhead.
    

> [!important] Exam Point  
> Deferred modification is called **NO-UNDO/REDO** because incomplete transactions never modify the database, but committed transactions may need to be redone.

## 7. Immediate Database Modification

### What is Immediate Database Modification?

**Immediate Database Modification** is a recovery technique in which database pages may be modified before a transaction reaches its commit point.

However, the corresponding log records must be written to stable storage before the modified database pages are written to disk.

It is commonly classified as:

==UNDO / REDO==

### Working Steps

1. Transaction starts and a start record is written.
    
2. Old and new values are recorded in the log.
    
3. The log record is written to stable storage.
    
4. The updated value is applied to the database buffer.
    
5. The modified database page may be written to disk before commit.
    
6. At commit, the commit record is written and forced to stable storage.
    

### Working Diagram

```
sequenceDiagram
    participant T as Transaction T1
    participant L as Transaction Log
    participant B as Database Buffer
    participant D as Database Disk

    T->>L: Write START record
    T->>L: Record old and new values
    L-->>T: Log record stored
    T->>B: Apply update to buffer
    B->>D: Write page when required
    T->>L: Write COMMIT record
    L-->>T: Commit record stored
```

### Example

Initial value:

```
A = 5000
```

T1 updates A to 4500.

Log:

```
<START T1>
<T1, A, 5000, 4500>
```

The new value may reach the database disk before T1 commits.

Suppose the system crashes before the commit record is written.

```
Database may contain:
A = 4500
```

But T1 is incomplete.

**Recovery action:**

UNDO the transaction using the Before Image.

```
A = 5000
```

### Recovery in Immediate Modification

Two situations are possible.

**Case 1: Transaction Has Not Committed**

- Some changes may already have reached the database.
    
- The incomplete transaction must be undone.
    
- Previous values are restored using the log.
    

**Case 2: Transaction Has Committed**

- Some committed changes may not have reached the database disk.
    
- The transaction may need to be redone.
    
- The After Images are used to restore the committed values.
    

### Advantages

1. Database buffers can be updated before commit.
    
2. Provides flexibility in database page writing.
    
3. Suitable for concurrent transaction processing.
    
4. Supports both UNDO and REDO recovery.
    

### Disadvantages

1. Recovery is more complex.
    
2. Requires both Before Images and After Images in the standard UNDO/REDO scheme.
    
3. Incomplete transactions may have modified database pages.
    
4. Requires correct implementation of WAL.
    

> [!important] Exam Point  
> Immediate modification is commonly called **UNDO/REDO** because an incomplete transaction may need UNDO, while a committed transaction may need REDO.

## 8. Deferred vs Immediate Database Modification

|Deferred Modification|Immediate Modification|
|---|---|
|Updates are postponed until commit.|Updates may be applied before commit.|
|Database is not modified by incomplete transactions under this scheme.|Incomplete transactions may have modified database pages.|
|Uses NO-UNDO/REDO.|General form uses UNDO/REDO.|
|No UNDO is required.|UNDO may be required.|
|REDO may be required.|REDO may be required.|
|Simpler recovery.|More complex recovery.|

### Comparison Diagram

```
flowchart TD
    A["Database Recovery"] --> B["Deferred Modification"]
    A --> C["Immediate Modification"]

    B --> D["Changes applied after commit"]
    D --> E["NO-UNDO / REDO"]

    C --> F["Changes may be applied before commit"]
    F --> G["UNDO / REDO"]
```

## 9. Checkpointing

### What is a Checkpoint?

A **Checkpoint** is a point in the transaction log at which the DBMS records recovery information and ensures that certain modified database pages and log records are safely stored.

It reduces the amount of log information that must be examined during crash recovery.

### Why is Checkpointing Needed?

Suppose a database has been running for several days and its log contains millions of records.

If a crash occurs, scanning the entire log from the beginning would be expensive.

A checkpoint provides a recovery reference point so that the DBMS can avoid examining unnecessary older log records.

### Checkpointing Steps

In the simplified checkpointing scheme:

1. Temporarily suspend transaction execution.
    
2. Force-write relevant log records to stable storage.
    
3. Flush the modified database buffers to disk.
    
4. Write a checkpoint record to the log.
    
5. Record information about active transactions, where required.
    
6. Resume transaction execution.
    

### Checkpoint Diagram

```
sequenceDiagram
    participant TM as Transaction Manager
    participant L as Transaction Log
    participant DB as Database Disk

    TM->>TM: Temporarily suspend transactions
    TM->>L: Flush log records
    TM->>DB: Flush modified database buffers
    TM->>L: Write CHECKPOINT record
    Note over L,DB: Checkpoint established
    TM->>TM: Resume transaction execution
```

### Example

Consider the following transaction log:

```
<START T1>
<T1, A, 1000, 900>
<COMMIT T1>

<CHECKPOINT>

<START T2>
<T2, B, 2000, 1800>
<COMMIT T2>
```

Suppose the system crashes after T2 commits.

If the checkpoint guarantees that T1's committed updates are safely stored, recovery does not need to redo T1.

Only relevant transactions after the checkpoint need to be considered.

### Advantages of Checkpointing

1. Reduces recovery time.
    
2. Avoids unnecessary scanning of old log records.
    
3. Reduces the amount of redo work.
    
4. Helps organise recovery operations.
    

> [!warning] Important  
> A checkpoint does not replace transaction logging or database backups.
> 
> It reduces recovery work, but the DBMS may still need to undo or redo transactions that were active or committed after the checkpoint.

## 10. Shadow Paging

### What is Shadow Paging?

**Shadow Paging** is a database recovery technique in which the DBMS maintains an original copy of database pages and creates modified copies separately.

The original database remains unchanged until the transaction successfully commits.

At commit, the DBMS atomically switches the database pointer to the modified page structure.

Unlike log-based recovery, basic shadow paging does not require a transaction log for its page-recovery mechanism.

It is commonly classified as:

==NO-UNDO / NO-REDO==

### Basic Structure

Two page tables are maintained:

**1. Shadow Page Table**

- Contains pointers to the original database pages.
    
- Remains unchanged during the transaction.
    

**2. Current Page Table**

- Contains pointers to pages being modified.
    
- Points to modified copies when updates occur.
    

### Working of Shadow Paging

1. Initially, both page tables point to the same database pages.
    
2. When a transaction modifies a page, a new copy of that page is created.
    
3. The modified page is stored separately.
    
4. The current page table is updated to point to the modified page.
    
5. The shadow page table continues pointing to the original page.
    
6. At commit, the DBMS atomically switches the database root pointer to the current page table.
    

### Diagram: Shadow Paging

```
flowchart TD
    A["Database Root Pointer"] --> B["Shadow Page Table"]
    A -.-> C["Current Page Table"]

    B --> D["Original Page P1"]
    B --> E["Original Page P2"]

    C --> D
    C --> F["Modified Page P2'"]

    D --> G["Original Data"]
    E --> H["Old Data"]
    F --> I["Updated Data"]
```

### Example

Suppose the initial database contains:

```
Page P1 = A: 100
Page P2 = B: 200
```

A transaction updates B from 200 to 300.

**Before modification:**

```
Shadow Page Table:
P1 → Original P1
P2 → Original P2

Current Page Table:
P1 → Original P1
P2 → Original P2
```

**After modification:**

```
Shadow Page Table:
P1 → Original P1
P2 → Original P2

Current Page Table:
P1 → Original P1
P2 → Modified P2'
```

The original page remains safe.

### Recovery in Shadow Paging

Two cases are possible.

**Case 1: System Crashes Before Commit**

- The current page table contains uncommitted modifications.
    
- The shadow page table still points to the original pages.
    
- The DBMS discards the current page table.
    
- The original database is recovered.
    

**Case 2: Transaction Commits Successfully**

- The current page table is ready.
    
- The DBMS atomically switches the root pointer.
    
- The modified database becomes the active database.
    

### Advantages

1. Does not require ordinary UNDO/REDO logging for basic page recovery.
    
2. Recovery after a crash is comparatively simple.
    
3. The original database remains unchanged before commit.
    
4. Supports atomic commit through pointer switching.
    

### Disadvantages

1. Copying modified pages creates additional storage overhead.
    
2. Causes page fragmentation.
    
3. Requires management of old and new page structures.
    
4. Garbage collection is required to reclaim unused pages.
    
5. Handling concurrent transactions is more complicated.
    
6. Atomic pointer switching and storage consistency must be guaranteed.
    

## 11. Comparison of Recovery Techniques

|Technique|Basic Idea|Recovery Requirement|
|---|---|---|
|Deferred Modification|Apply changes after commit.|NO-UNDO / REDO|
|Immediate Modification|Apply changes before or after commit.|UNDO / REDO (general case)|
|Checkpointing|Save a recovery reference point.|Reduces recovery work|
|Shadow Paging|Maintain original and modified page structures.|NO-UNDO / NO-REDO|

### Memory Diagram

```
mindmap
  root((Recovery Techniques))
    Log-Based Recovery
      Deferred Modification
        NO-UNDO
        REDO
      Immediate Modification
        UNDO
        REDO
      Checkpointing
    Shadow Paging
      Shadow Page Table
      Current Page Table
      Root Pointer Switch
```

## 12. Recovery with Concurrent Transactions

### What is Recovery with Concurrent Transactions?

In a multi-user DBMS, several transactions execute simultaneously.

If a system crashes, some transactions may have committed while others may still be incomplete.

The recovery manager must identify each transaction's state and perform the required UNDO or REDO operations.

### Example

Consider the following log:

```
<START T1>
<T1, A, 1000, 900>
<COMMIT T1>

<START T2>
<T2, B, 2000, 1800>

<START T3>
<T3, C, 3000, 2500>
<COMMIT T3>

SYSTEM CRASH
```

At the time of the crash:

- T1 is committed.
    
- T2 is incomplete.
    
- T3 is committed.
    

### Recovery Actions

|Transaction|Status at Crash|Recovery Action|
|---|---|---|
|T1|Committed|REDO if required|
|T2|Not committed|UNDO|
|T3|Committed|REDO if required|

The recovery manager uses the transaction log to perform the necessary operations.

### Recovery Process

```
flowchart TD
    A(["System Crash"]) --> B["Read Transaction Log"]
    B --> C["Identify Transaction Status"]
    C --> D{"Transaction Committed?"}

    D -->|Yes| E["REDO if Required"]
    D -->|No| F["UNDO if Required"]

    E --> G["Continue Recovery"]
    F --> G

    G --> H["Restore Consistent Database"]
    H --> I(["Restart Database"])
```

> [!important] Remember  
> In the general UNDO/REDO recovery scheme:
> 
> - Committed transactions may require REDO.
>     
> - Uncommitted transactions require UNDO.
>     
> 
> The actual recovery action depends on whether their updates have reached the database pages.

### Recovery Order

**UNDO:**

- Normally performed in reverse log order.
    
- Restores the old values.
    

**REDO:**

- Normally performed in forward log order.
    
- Restores the new values.
    

## 13. Cascading Rollback

### What is Cascading Rollback?

**Cascading Rollback** occurs when the failure of one transaction forces other dependent transactions to roll back because they have read data written by the failed transaction.

### Example

Consider:

```
T1: Write(A)
T2: Read(A)
T2: Write(B)
T3: Read(B)
T1: Abort
```

T2 read uncommitted data written by T1.

T3 then read data written by T2.

When T1 aborts:

- T2 must also abort.
    
- T3 must also abort because it depends on T2.
    

### Dependency Representation

```
flowchart TD
    T1["T1 Aborts"] -->|"T2 read T1's uncommitted data"| T2["T2 Must Roll Back"]
    T2 -->|"T3 read T2's uncommitted data"| T3["T3 Must Roll Back"]
```

### How to Prevent Cascading Rollback?

Use a **Cascadeless Schedule** or a **Strict Schedule**.

- Cascadeless schedules allow a transaction to read a value only after the transaction that wrote it has committed.
    
- Strict schedules prevent other transactions from reading or writing an item written by an uncommitted transaction.
    

**Strict Two-Phase Locking** is commonly used to produce strict schedules.

> [!tip] Remember  
> **Cascading Rollback = One Transaction Fails → Dependent Transactions Also Fail.**

## 14. Database Backup and Recovery from Media Failure

Log-based recovery is useful when the database files are intact, but it cannot by itself repair physically destroyed database storage.

For catastrophic media failures, the DBMS uses backups.

### Recovery Steps

1. Restore the latest database backup.
    
2. Restore the archived transaction logs.
    
3. Replay committed changes recorded after the backup.
    
4. Bring the database to a consistent state.
    

### Backup and Log Restoration

```
flowchart TD
    A["Media Failure"] --> B["Restore Latest Database Backup"]
    B --> C["Restore Archived Logs"]
    C --> D["Replay Committed Transactions"]
    D --> E["Recover Database State"]
    E --> F(["Database Available"])
```

### Important Difference

|Transaction / System Failure|Media Failure|
|---|---|
|Database storage may remain intact.|Database storage may be damaged.|
|Uses transaction logs for recovery.|Requires database backup and archived logs.|
|Undo and redo are used as required.|Restore backup and replay logs.|

## 15. Comparison: All Major Recovery Techniques

|Feature|Deferred Modification|Immediate Modification|Shadow Paging|
|---|---|---|---|
|Database updated before commit|No|May be|No, original pages remain intact|
|Uses transaction log|Yes|Yes|Not required for basic page recovery|
|UNDO required|No|Yes, in general|No|
|REDO required|Yes|Yes, in general|No|
|Main mechanism|Delayed database update|Logged database update|Shadow and current page tables|
|Recovery complexity|Relatively simple|More complex|Relatively simple after crash|

> [!warning] Exam Confusion  
> Checkpointing is not a replacement for deferred modification, immediate modification or shadow paging. It is a technique that reduces the amount of work needed during recovery.

## 16. Exam-Oriented Answer Structure

### Question: Explain Database Recovery Techniques.

**For a 10-mark answer, write in this order:**

1. Define database recovery.
    
2. Explain the need and objectives of recovery.
    
3. Explain transaction, system and media failures.
    
4. Explain transaction log, UNDO and REDO.
    
5. Explain deferred database modification.
    
6. Explain immediate database modification.
    
7. Explain checkpointing.
    
8. Explain shadow paging.
    
9. Write a comparison of recovery techniques.
    

### Question: Differentiate Between Deferred and Immediate Modification.

Write:

1. Definition of both techniques.
    
2. Explain when the database is updated.
    
3. Explain their recovery requirements.
    
4. Draw their working diagrams.
    
5. Compare NO-UNDO/REDO with UNDO/REDO.
    

### Question: Explain Checkpointing.

Write:

1. Definition.
    
2. Need for checkpointing.
    
3. Steps involved.
    
4. Draw checkpoint diagram.
    
5. Explain how checkpoints reduce recovery time.
    

### Question: Explain Shadow Paging.

Write:

1. Definition.
    
2. Explain Shadow Page Table and Current Page Table.
    
3. Explain page modification.
    
4. Explain atomic root pointer switching.
    
5. Explain recovery after failure.
    
6. Advantages and disadvantages.
    

## 17. Key Takeaways

> [!summary] Must Remember
> 
> - **Database Recovery:** Restores the database to a correct state after failure.
>     
> - **Transaction Failure:** A transaction cannot complete.
>     
> - **System Failure:** Volatile memory contents are lost due to system crash.
>     
> - **Media Failure:** Physical storage is damaged.
>     
> - **Log:** Records transaction modifications.
>     
> - **BFIM:** Before Modification Image.
>     
> - **AFIM:** After Modification Image.
>     
> - **UNDO:** Restores old values.
>     
> - **REDO:** Reapplies new values.
>     
> - **WAL:** Log records must reach stable storage before corresponding modified database pages.
>     
> - **Deferred Modification:** NO-UNDO/REDO.
>     
> - **Immediate Modification:** General case is UNDO/REDO.
>     
> - **Checkpoint:** Reduces recovery work.
>     
> - **Shadow Paging:** Maintains original and modified page structures.
>     
> - **Cascading Rollback:** Failure of one transaction forces dependent transactions to roll back.
>     
> - **Backup and Archived Logs:** Used for media failure recovery.
>     

## 18. One-Minute Revision

|Keyword|Meaning|
|---|---|
|Recovery|Restoring database consistency|
|Log|Record of transaction activities|
|BFIM|Old value|
|AFIM|New value|
|UNDO|Restore old value|
|REDO|Apply new value|
|WAL|Log before database page|
|Deferred Modification|NO-UNDO/REDO|
|Immediate Modification|UNDO/REDO|
|Checkpoint|Recovery reference point|
|Shadow Paging|Shadow and current page tables|
|Cascading Rollback|Dependent transactions also abort|
|Media Recovery|Backup + Archived Logs|

> [!success] Final Recall  
> **Database Recovery = Log + UNDO + REDO + Checkpoint + Backup.**
> 
> - Deferred Modification → NO-UNDO/REDO.
>     
> - Immediate Modification → UNDO/REDO.
>     
> - Shadow Paging → NO-UNDO/NO-REDO.
>     
> - Checkpointing → Reduces recovery time.
>     
> - WAL → Protects against losing the information required for recovery.
>     

## 19. Active Recall and Self-Test

> [!question] Test Yourself

### Conceptual Questions

1. What is database recovery?
    
2. Explain different types of database failures.
    
3. What is a transaction log?
    
4. Differentiate between BFIM and AFIM.
    
5. Differentiate between UNDO and REDO.
    
6. What is Write-Ahead Logging?
    

### Recovery Technique Questions

7. Explain deferred database modification.
    
8. Why is deferred modification called NO-UNDO/REDO?
    
9. Explain immediate database modification.
    
10. Why does immediate modification require UNDO and REDO?
    
11. Differentiate between deferred and immediate modification.
    
12. Explain checkpointing with a diagram.
    
13. Explain shadow paging with a diagram.
    

### Advanced Exam Questions

14. Explain recovery with concurrent transactions.
    
15. What is cascading rollback?
    
16. How can cascading rollback be prevented?
    
17. Explain recovery from media failure.
    
18. Compare log-based recovery and shadow paging.
    

---

## Related Notes

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS - Transaction Processing Concepts|Transaction Processing Concepts (ACID & States)]]
- [[DBMS U04 - Serializability]]
- [[DBMS U05 - Concurrency Control]]
- [[DBMS U05 - Locking Techniques]]
- [[DBMS U05 - Multiple Granularity Locking]]
- [[DBMS U05 - Timestamp Ordering Protocol]]
- [[DBMS U05 - Validation-Based Protocol]]
- [[DBMS U05 - Multiversion Concurrency Control]]