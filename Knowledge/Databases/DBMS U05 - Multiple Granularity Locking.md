---
type: concept
course: DBMS
unit: 5
aliases:
  - DBMS Unit V - Multiple Granularity
  - Multiple Granularity Locking
  - MGL
  - Intention Locks
tags:
  - dbms
  - dbms/unit-05
---

# Multiple Granularity Locking (MGL)

> [!abstract] Core Concept  
> **Multiple Granularity Locking (MGL)** is a concurrency control technique that allows transactions to lock database objects at different levels of a hierarchy, such as database, table, page and row.
> 
> It uses **Intention Locks (IS, IX)** to indicate that a transaction intends to acquire locks on lower-level objects.
> 
> Its main purpose is to balance **concurrency and locking overhead**.

## 1. What is Lock Granularity?

**Lock Granularity** refers to the ==size or level of a database object on which a lock is applied.==

A DBMS can lock:

- An entire database.
- An individual table.
- A page containing multiple records.
- An individual row.
- A field within a row.

==The size of the locked object determines the granularity of locking.==

### Database Locking Hierarchy

Database objects are organised in a tree-like structure. A higher-level object contains lower-level objects.

```mermaid
mindmap
  root((Database))
    Table
      Page
        Row
          Field
```

**Example:**

A Student database contains multiple tables. Each table contains pages, each page contains rows, and each row contains fields.

> [!note] Important  
> A lock on a higher-level object affects access to its descendants. For example, an exclusive lock on a table prevents conflicting access to its rows.

## 2. Types of Lock Granularity

There are two major approaches:

### A. Coarse-Grained Locking

In coarse-grained locking, a lock is applied to a large database object, such as an entire database or table.

**Example:** Locking the complete Student table to update one student's record.

**Advantages:**

- Requires fewer locks.
    
- Less lock management overhead.
    
- Easier to manage.
    

**Disadvantages:**

- Reduces concurrency.
    
- Other transactions may wait even when accessing unrelated rows.
    

### B. Fine-Grained Locking

In fine-grained locking, locks are applied to smaller objects, such as individual rows or fields.

**Example:** Locking only Rahul's row instead of the entire Student table.

**Advantages:**

- Higher concurrency.
    
- Different transactions can access different rows simultaneously.
    
- Fewer unnecessary transaction conflicts.
    

**Disadvantages:**

- Requires more locks.
    
- Increases lock management overhead.
    
- Requires more memory to maintain lock information.
    

### Comparison

|Coarse-Grained|Fine-Grained|
|---|---|
|Locks large objects.|Locks small objects.|
|Fewer locks required.|More locks required.|
|Lower management overhead.|Higher management overhead.|
|Lower concurrency.|Higher concurrency.|
|Suitable for large operations.|Suitable for targeted operations.|

> [!important] Trade-off  
> **Coarse granularity = Less overhead, less concurrency.**
> 
> **Fine granularity = More overhead, more concurrency.**

## 3. Why Multiple Granularity Locking is Needed

Consider a Student table containing 10,000 records.

- T1 wants to read the complete table.
    
- T2 wants to update Rahul's record.
    
- T3 wants to update Amit's record.
    

Using only table-level locking, T1 may prevent T2 and T3 from accessing the table.

Using only row-level locking, the DBMS may need to manage thousands of individual locks when a transaction wants to access the entire table.

**Multiple Granularity Locking solves this problem** by allowing locks at different levels while coordinating them through intention locks.

### Basic Idea

```mermaid
mindmap
  root((Multiple Granularity))
    Database Level
    Table Level
    Page Level
    Row Level
    Field Level
```

It allows transactions to choose an appropriate locking level according to their operations.

## 4. Intention Locks

### What are Intention Locks?

**Intention Locks** are special lock modes that indicate a transaction's intention to acquire locks on lower-level objects in the database hierarchy.

They are placed on the ancestors of the object before locking the lower-level object.

**Why are they required?**

Suppose T1 locks a particular row using an exclusive lock. Now T2 wants to acquire a shared lock on the entire table.

Without intention locks, the DBMS may have to inspect every row to determine whether an incompatible lock exists.

Intention locks solve this problem by announcing lower-level locking activity at higher levels.

> [!tip] Remember  
> Intention locks do not directly grant permission to read or write the target row. They announce the type of locking planned at lower levels.

### Types of Intention Locks

There are three important intention lock modes:

#### 4.1 Intention Shared (IS)

**IS** indicates that a transaction intends to acquire one or more **Shared (S) locks** on lower-level objects.

**Example:**

T1 wants to read Rahul's row.

```
T1:
IS(Database)
    ↓
IS(Student_Table)
    ↓
IS(Page_1)
    ↓
S(Rahul_Row)
```

The IS locks announce that T1 intends to read a lower-level object.

#### 4.2 Intention Exclusive (IX)

**IX** indicates that a transaction intends to acquire one or more **Exclusive (X) locks** on lower-level objects.

**Example:**

T1 wants to update Rahul's row.

```
T1:
IX(Database)
    ↓
IX(Student_Table)
    ↓
IX(Page_1)
    ↓
X(Rahul_Row)
```

The IX locks announce that T1 intends to modify a lower-level object.

#### 4.3 Shared + Intention Exclusive (SIX)

**SIX** is a combination of:

- **S-lock:** Shared lock on the current object.
    
- **IX-lock:** Intention to acquire exclusive locks on selected lower-level objects.
    

It is used when a transaction needs to read the entire current object and modify selected descendants.

**Example:**

T1 wants to read the entire Student table and update Rahul's record.

```
T1:
IX(Database)
    ↓
SIX(Student_Table)
    ↓
IX(Page_1)
    ↓
X(Rahul_Row)
```

The SIX lock allows T1 to read the table while announcing its intention to modify selected lower-level objects.

### Comparison of Intention Locks

|Lock|Meaning|Purpose|
|---|---|---|
|**IS**|Intention Shared|Intends to read descendants.|
|**IX**|Intention Exclusive|Intends to modify descendants.|
|**SIX**|Shared + Intention Exclusive|Reads the entire object and modifies selected descendants.|

> [!warning] Common Exam Confusion  
> **IX and SIX are different.**
> 
> - IX does not hold an S-lock on the entire current object.
>     
> - SIX holds an S-lock on the entire current object and also permits planned exclusive locking of selected descendants.
>     

## 5. Lock Compatibility Matrix

### What is a Lock Compatibility Matrix?

A **Lock Compatibility Matrix** determines whether two transactions can hold particular lock modes on the same database object simultaneously.

Five lock modes are considered in Multiple Granularity Locking:

1. IS
    
2. IX
    
3. S
    
4. SIX
    
5. X
    

### Compatibility Matrix

|T1 Holds ↓ / T2 Requests →|IS|IX|S|SIX|X|
|---|---|---|---|---|---|
|**IS**|✓|✓|✓|✓|✗|
|**IX**|✓|✓|✗|✗|✗|
|**S**|✓|✗|✓|✗|✗|
|**SIX**|✓|✗|✗|✗|✗|
|**X**|✗|✗|✗|✗|✗|

- ✓ = Compatible
    
- ✗ = Incompatible
    

### How to Understand the Matrix?

**Rule:** If two lock modes are compatible, both transactions can hold those locks on the same object simultaneously.

If they are incompatible, the requesting transaction must wait.

#### Example 1: IS + IX = Compatible

- T1 holds IS on Student_Table.
    
- T2 holds IX on Student_Table.
    

Both transactions can proceed because one announces shared access to descendants and the other announces exclusive access to descendants.

Their actual read/write conflicts will be checked at the lower levels.

#### Example 2: IX + IX = Compatible

- T1 holds IX on Student_Table and X on Rahul's row.
    
- T2 holds IX on Student_Table and X on Amit's row.
    

Both transactions can proceed because their table-level intention locks are compatible and their row-level X-locks refer to different rows.

#### Example 3: S + IX = Incompatible

- T1 holds S on Student_Table.
    
- T2 requests IX on Student_Table.
    

T1 has shared access to the entire table. T2 announces that it intends to modify a descendant.

These requests conflict, so T2 must wait.

#### Example 4: SIX + IX = Incompatible

- T1 holds SIX on Student_Table.
    
- T2 requests IX on Student_Table.
    

T1 has a shared lock on the entire table, while T2 intends to obtain exclusive locks on descendants.

Therefore, T2 cannot obtain IX on the same table, even when both transactions intend to update different rows.

### Important Compatibility Rules

- IS is compatible with every lock except X.
    
- IX is compatible with IS and IX.
    
- S is compatible with IS and S.
    
- SIX is compatible only with IS.
    
- X is incompatible with every other lock.
    

> [!important] Exam Memory Trick  
> **X conflicts with everything.**
> 
> **SIX is compatible only with IS.**
> 
> **IX + IX is compatible because transactions may modify different descendants.**

## 6. Multiple Granularity Locking Protocol

### What is the MGL Protocol?

The **Multiple Granularity Locking Protocol** defines the rules that transactions must follow while acquiring and releasing locks at different hierarchy levels.

It ensures correct locking and supports conflict-serializable execution.

### Rules of Multiple Granularity Locking

**Rule 1: Lock the Root First**

A transaction must acquire a lock on the root of the hierarchy before locking any lower-level object. The root can be locked in any mode.

**Rule 2: Parent Lock for S or IS**

A transaction can acquire S or IS on a node only if it already holds IS or IX on its parent.

**Rule 3: Parent Lock for X, IX or SIX**

A transaction can acquire X, IX or SIX on a node only if it already holds IX or SIX on its parent.

**Rule 4: Two-Phase Locking**

A transaction cannot acquire a new lock after releasing its first lock.

This maintains the two-phase locking discipline.

**Rule 5: Bottom-Up Unlocking**

A transaction can unlock a node only if none of its children are currently locked by that transaction.

This means locks must be released from lower levels toward higher levels.

### Visual Representation of Lock Acquisition and Release

```mermaid
sequenceDiagram
    participant T as Transaction
    participant D as Database
    participant TB as Table
    participant R as Row

    Note over T,R: Lock acquisition: Top to Bottom
    T->>D: Acquire IX
    D-->>T: Granted
    T->>TB: Acquire IX
    TB-->>T: Granted
    T->>R: Acquire X
    R-->>T: Granted

    Note over T,R: Lock release: Bottom to Top
    T->>R: Unlock X
    T->>TB: Unlock IX
    T->>D: Unlock IX
```

> [!important] Two Important Rules
> 
> - **Lock acquisition:** Top-down (Root → Leaf).
>     
> - **Lock release:** Bottom-up (Leaf → Root).
>     

## 7. Practical Examples of Multiple Granularity Locking

Consider the following database structure:

```mermaid
mindmap
  root((Database))
    Student Table
      Page 1
        Rahul Row
        Amit Row
      Page 2
        Priya Row
        Neha Row
    Faculty Table
      Page 1
        Faculty Row 1
        Faculty Row 2
```

### Example 1: Reading One Student Record

T1 wants to read Rahul's record.

Required locks:

```
IS(Database)
    ↓
IS(Student_Table)
    ↓
IS(Page_1)
    ↓
S(Rahul_Row)
```

**Explanation:** T1 announces shared access at higher levels and acquires an actual shared lock on Rahul's row.

### Example 2: Updating One Student Record

T2 wants to update Amit's record.

Required locks:

```
IX(Database)
    ↓
IX(Student_Table)
    ↓
IX(Page_1)
    ↓
X(Amit_Row)
```

**Explanation:** T2 announces exclusive locking intentions along the hierarchy and obtains an X-lock on Amit's row.

### Example 3: Reading the Entire Student Table

T3 wants to read all student records.

Required locks:

```
IS(Database)
    ↓
S(Student_Table)
```

**Explanation:** An S-lock on Student_Table provides shared access to the entire table. T3 does not need separate S-locks on every row.

### Example 4: Reading the Entire Table and Updating Selected Rows

T4 wants to read all student records and update Rahul's record.

Required locks:

```
IX(Database)
    ↓
SIX(Student_Table)
    ↓
IX(Page_1)
    ↓
X(Rahul_Row)
```

**Explanation:**

- SIX allows T4 to read the entire Student table.
    
- IX on Page_1 announces the intention to modify a lower-level row.
    
- X on Rahul's row allows the actual update.
    

## 8. Advantages of Multiple Granularity Locking

1. **Improved Concurrency:** Different transactions can access different rows or pages simultaneously.
    
2. **Reduced Locking Overhead:** Large operations can use higher-level locks instead of acquiring many individual locks.
    
3. **Flexibility:** Supports locking at database, table, page and row levels.
    
4. **Efficient Lock Management:** Intention locks announce lower-level locking activity without requiring a full inspection of every descendant.
    
5. **Conflict Control:** Compatibility rules prevent conflicting transactions from acquiring incompatible locks.
    

## 9. Limitations of Multiple Granularity Locking

1. **Lock Management Complexity:** More lock modes and hierarchy rules must be maintained.
    
2. **Additional Overhead:** Intention locks also consume resources.
    
3. **Deadlocks:** MGL does not eliminate deadlocks.
    
4. **Reduced Concurrency at Higher Levels:** Coarse-grained locks can block multiple transactions unnecessarily.
    
5. **Locking Rules:** Transactions must obey top-down acquisition and bottom-up release.
    

## 10. Lock Escalation

**Lock Escalation** is the process of replacing multiple fine-grained locks with a single coarse-grained lock.

**Example:**

Suppose a transaction holds X-locks on 1,000 individual rows of a table.

Instead of maintaining 1,000 row locks, the DBMS may replace them with one X-lock on the entire table, provided it can safely acquire that lock.

```mermaid
sequenceDiagram
    participant T as Transaction
    participant LM as Lock Manager
    participant DB as Database

    T->>LM: Request X locks on many rows
    LM->>DB: Manage individual row locks
    Note over T,DB: Lock count becomes high
    LM->>LM: Consider lock escalation
    LM->>DB: Request table-level X lock
    DB-->>LM: Grant when compatible
    LM-->>T: Replace row locks with table lock
```

**Advantages:**

- Reduces the total number of locks.
    
- Reduces lock table management overhead.
    
- Can reduce memory consumption.
    

**Disadvantage:**

- May reduce concurrency because a larger database object is now locked.
    

## 11. Comparison of Locking Techniques

|Technique|Basic Idea|
|---|---|
|Basic Locking|Acquire S or X locks before data access.|
|Two-Phase Locking|Use growing and shrinking phases.|
|Multiple Granularity|Lock objects at different hierarchy levels.|
|Intention Locking|Announce planned locks on descendants.|
|Lock Escalation|Replace many smaller locks with a larger lock.|

## 12. Exam-Oriented Answer Structure

### Question: Explain Multiple Granularity Locking Protocol.

**For a 5–10 marks answer, write in this order:**

1. Define Multiple Granularity Locking.
    
2. Explain lock granularity and database hierarchy.
    
3. Explain IS, IX and SIX.
    
4. Draw the compatibility matrix.
    
5. Explain the protocol rules.
    
6. Give a practical example.
    
7. Write advantages and limitations.
    

### Question: Explain Intention Locks.

**Answer structure:**

1. Define intention locks.
    
2. Explain why they are needed.
    
3. Explain IS, IX and SIX.
    
4. Give examples.
    
5. Draw the compatibility matrix.
    
6. Explain the difference between IX and SIX.
    

## 13. Key Takeaways

> [!summary] Must Remember
> 
> - **Granularity:** Size or level of a locked database object.
>     
> - **Coarse-Grained:** Fewer locks, lower concurrency.
>     
> - **Fine-Grained:** More locks, higher concurrency.
>     
> - **IS:** Intention to acquire shared locks on descendants.
>     
> - **IX:** Intention to acquire exclusive locks on descendants.
>     
> - **SIX:** Shared lock on current object + intention exclusive on descendants.
>     
> - **Compatibility Matrix:** Determines whether two lock modes can coexist on the same object.
>     
> - **Top-Down:** Lock acquisition order.
>     
> - **Bottom-Up:** Lock release order.
>     
> - **Lock Escalation:** Converts many small locks into a larger lock.
>     
> - **MGL does not eliminate deadlocks.**
>     

## 14. Active Recall and Self-Test

> [!question] Test Yourself  
> Attempt these questions without looking at the notes.

### Conceptual Questions

1. What is lock granularity?
    
2. Differentiate between coarse-grained and fine-grained locking.
    
3. Why is Multiple Granularity Locking required?
    
4. What are intention locks?
    
5. Explain IS, IX and SIX with examples.
    

### Protocol Questions

6. Explain the Multiple Granularity Locking protocol.
    
7. Why must locks be acquired from top to bottom?
    
8. Why must locks be released from bottom to top?
    
9. Explain the lock compatibility matrix.
    
10. Why are IX and IX compatible?
    
11. Why are SIX and IX incompatible?
    

### Application Questions

12. Which locks are required to read one row?
    
13. Which locks are required to update one row?
    
14. Which lock is suitable for reading an entire table?
    
15. Which lock is suitable for reading an entire table while updating selected rows?
    
16. What is lock escalation?
    
17. Does Multiple Granularity Locking prevent deadlocks?
    

## 15. One-Minute Revision

|Keyword|Meaning|
|---|---|
|Granularity|Size of locked object|
|Coarse Locking|Database/Table-level locking|
|Fine Locking|Row/Field-level locking|
|IS|Intention Shared|
|IX|Intention Exclusive|
|SIX|Shared + Intention Exclusive|
|S|Shared Lock|
|X|Exclusive Lock|
|Lock Hierarchy|Database → Table → Page → Row → Field|
|Lock Acquisition|Top-down|
|Lock Release|Bottom-up|
|Lock Escalation|Many small locks → One large lock|

> [!success] Final Recall  
> **Multiple Granularity Locking = Hierarchical Locking + Intention Locks + Compatibility Rules.**
> 
> Its objective is to balance **concurrency, correctness and locking overhead**.

---

## Related Notes

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS U05 - Locking Techniques]]
- [[DBMS U05 - Concurrency Control]]
- [[DBMS U05 - Timestamp Ordering Protocol]]
- [[DBMS U05 - Validation-Based Protocol]]
- [[DBMS U05 - Multiversion Concurrency Control]]
- [[DBMS U04 - Serializability]]
- [[DBMS U04 - Recovery Techniques]]