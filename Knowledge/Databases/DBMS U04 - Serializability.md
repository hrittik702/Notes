---
type: concept
course: DBMS
unit: 4
aliases:
  - DBMS Unit IV - Serializability
  - Serializability
  - Conflict Serializability
  - View Serializability
tags:
  - dbms
  - dbms/unit-04
---

# Serializability in DBMS

> [!abstract] Core Concept  
> **Serializability** is a correctness property of concurrent transaction schedules. A schedule is serializable if its execution is equivalent to some serial execution of the same transactions.
> 
> Its purpose is to ensure that concurrent transaction execution produces a correct result without requiring transactions to execute strictly one after another.

## 1. Introduction to Serializability

When multiple transactions execute concurrently, their operations may be interleaved.

This improves resource utilisation and transaction throughput, but an incorrect ordering of operations can produce inconsistent results.

**Serializability** ensures that concurrent execution behaves equivalently to a valid serial execution.

### Why is Serializability Needed?

Consider two transactions:

- **T1:** Transfers ₹1,000 from Account A to Account B.
    
- **T2:** Calculates the total balance of both accounts.
    

If T2 reads the balance of A before the transfer and the balance of B after the transfer, it may calculate an incorrect total.

Serializability ensures that the concurrent execution is equivalent to a valid serial order, preventing incorrect interleavings of conflicting operations.

> [!important] Remember  
> **Serializability does not require transactions to execute one after another.** It requires their concurrent execution to be equivalent to some serial execution.

## 2. Schedule and Types of Schedules

### What is a Schedule?

A **Schedule** is the chronological sequence in which operations of multiple transactions are executed while preserving the original order of operations within each individual transaction.

### Common Notations

|Notation|Meaning|
|---|---|
|`R1(A)`|T1 reads data item A.|
|`W1(A)`|T1 writes data item A.|
|`R2(B)`|T2 reads data item B.|
|`W2(B)`|T2 writes data item B.|
|`C1`|T1 commits.|
|`A1`|T1 aborts.|

### 2.1 Serial Schedule

A **Serial Schedule** is one in which all operations of one transaction execute completely before another transaction begins.

**Example:**

```
T1: R(A) → W(A) → Commit
T2: R(B) → W(B) → Commit
```

```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant T2 as Transaction T2

    T1->>T1: Read(A)
    T1->>T1: Write(A)
    T1->>T1: Commit
    Note over T1,T2: T1 completes first
    T2->>T2: Read(B)
    T2->>T2: Write(B)
    T2->>T2: Commit
```

**Characteristics:**

- Transactions execute one after another.
    
- No interleaving of operations.
    
- Easy to maintain correctness.
    
- Provides less concurrency.
    

### 2.2 Non-Serial Schedule

A **Non-Serial Schedule** is one in which operations of different transactions are interleaved.

**Example:**

```
R1(A), R2(B), W1(A), W2(B), C1, C2
```

```
sequenceDiagram
    participant T1 as Transaction T1
    participant T2 as Transaction T2

    T1->>T1: Read(A)
    T2->>T2: Read(B)
    T1->>T1: Write(A)
    T2->>T2: Write(B)
    T1->>T1: Commit
    T2->>T2: Commit
```

**Characteristics:**

- Operations of different transactions are interleaved.
    
- Improves concurrency and resource utilisation.
    
- May produce incorrect results if conflicting operations are not properly ordered.
    

### 2.3 Serializable Schedule

A **Serializable Schedule** is a non-serial schedule whose execution is equivalent to some serial schedule.

It provides the benefits of concurrent execution while maintaining correctness.

### Comparison

|Serial Schedule|Non-Serial Schedule|Serializable Schedule|
|---|---|---|
|Transactions execute sequentially.|Operations are interleaved.|Concurrent operations are equivalent to a serial order.|
|No interleaving.|Interleaving occurs.|Interleaving may occur.|
|Lower concurrency.|Higher concurrency.|Higher concurrency with serial-equivalent execution.|
|Inherently serializable.|May or may not be serializable.|Always equivalent to a serial schedule.|

## 3. Types of Serializability

There are two major types:

1. **Conflict Serializability**
    
2. **View Serializability**
    

```mermaid
mindmap
  root((Serializability))
    Conflict Serializability
      Conflicting Operations
      Conflict Equivalence
      Precedence Graph
      Acyclic Graph
    View Serializability
      Initial Read
      Read From
      Final Write
      Blind Writes
```

## 4. Conflict Serializability

### 4.1 What is a Conflict?

Two operations are said to be **conflicting operations** when all three conditions are satisfied:

1. They belong to different transactions.
    
2. They access the same data item.
    
3. At least one of the operations is a write operation.
    

### Types of Conflicting Operations

|Operation 1|Operation 2|Conflict?|
|---|---|---|
|R1(A)|R2(A)|No|
|R1(A)|W2(A)|Yes|
|W1(A)|R2(A)|Yes|
|W1(A)|W2(A)|Yes|
|R1(A)|W2(B)|No|

**Why does R-R not conflict?**

Both operations only read the same value. Changing their order does not affect the result.

**Why do operations involving writes conflict?**

A write can modify the value read by another transaction or overwrite a value written by another transaction. Therefore, their execution order matters.

> [!tip] Memory Trick  
> **Read-Read = No Conflict.**
> 
> **Read-Write, Write-Read and Write-Write = Conflict.**

### 4.2 Conflict Equivalence

Two schedules are called **Conflict Equivalent** if:

- They contain the same operations.
    
- The relative order of every pair of conflicting operations is identical in both schedules.
    

In simple words, conflicting operations must appear in the same order in both schedules.

Non-conflicting operations can be swapped without affecting conflict equivalence.

### Example

Consider:

```
S1: R1(A), W1(A), R2(B), W2(B)
```

Operations on A belong to T1, and operations on B belong to T2. Since the data items are different, the operations do not conflict.

We can rearrange them:

```
S2: R2(B), W2(B), R1(A), W1(A)
```

S1 and S2 are conflict equivalent because no conflicting operation order has changed.

### 4.3 Conflict Serializable Schedule

A schedule is **Conflict Serializable** if it is conflict equivalent to some serial schedule.

In other words, a schedule is conflict serializable if it can be transformed into a serial schedule by swapping adjacent non-conflicting operations.

> [!important] Key Point  
> Conflict serializability is tested using a **Precedence Graph**, also called a **Serialization Graph**.

## 5. Precedence Graph

### What is a Precedence Graph?

A **Precedence Graph** is a directed graph used to determine whether a schedule is conflict serializable.

It represents the ordering constraints between transactions caused by conflicting operations.

### Components

- **Nodes:** Each node represents a transaction.
    
- **Directed Edges:** An edge from Ti to Tj indicates that Ti must execute before Tj in an equivalent serial schedule.
    

### Rules for Constructing a Precedence Graph

Create an edge from Ti to Tj if any of the following conditions occurs:

|Condition|Conflicting Operations|Edge|
|---|---|---|
|1|Ti performs R(A) before Tj performs W(A).|Ti → Tj|
|2|Ti performs W(A) before Tj performs R(A).|Ti → Tj|
|3|Ti performs W(A) before Tj performs W(A).|Ti → Tj|

**Important:** Both operations must belong to different transactions and access the same data item.

### Steps to Construct a Precedence Graph

1. Create a node for every transaction.
    
2. Scan the schedule from left to right.
    
3. Identify conflicting operations.
    
4. Add a directed edge from the earlier transaction to the later transaction.
    
5. Repeat for all data items.
    
6. Check whether the graph contains a cycle.
    

### Decision Rule

|Precedence Graph|Result|
|---|---|
|Acyclic (No Cycle)|Conflict Serializable|
|Cyclic (Contains Cycle)|Not Conflict Serializable|

A cycle indicates contradictory ordering requirements between transactions.

### Important Formula

$$  
\boxed{  
\text{Acyclic Graph}  
\iff  
\text{Conflict Serializable}  
}  
$$

## 6. Solved Example: Conflict Serializable

Consider the schedule:

```
S1:
R1(A), W1(A), R2(A), W2(A),
R1(B), W1(B), R2(B), W2(B)
```

### Step 1: Identify Transactions

The schedule contains two transactions:

- T1
    
- T2
    

Create two nodes:

```mermaid
flowchart LR
    T1["T1"]
    T2["T2"]

T1 -->T2
```

### Step 2: Check Conflicts on A

Operations:

```
R1(A), W1(A), R2(A), W2(A)
```

Conflicting pairs include:

- W1(A) before R2(A)
    
- R1(A) before W2(A)
    
- W1(A) before W2(A)
    

All these conflicts require:

$$  
T_1 \rightarrow T_2  
$$

### Step 3: Check Conflicts on B

Operations:

```
R1(B), W1(B), R2(B), W2(B)
```

All conflicting pairs require:

$$  
T_1 \rightarrow T_2  
$$

### Step 4: Construct the Final Graph

```mermaid
flowchart LR
    T1["Transaction T1"] --> T2["Transaction T2"]
```

### Step 5: Check the Cycle

There is no cycle in the graph.

<badge color="success">Conflict Serializable</badge>

### Step 6: Find the Equivalent Serial Order

The edge indicates that T1 must execute before T2.

Therefore:

$$  
\boxed{T_1 \rightarrow T_2}  
$$

**Conclusion:** S1 is conflict serializable and equivalent to the serial schedule T1 followed by T2.

## 7. Solved Example: Not Conflict Serializable

Consider the schedule:

```
S2:
R1(A), W1(A), R2(A), W2(A),
R2(B), W2(B), R1(B), W1(B)
```

### Step 1: Identify Transactions

The schedule contains T1 and T2.

### Step 2: Check Conflicts on A

Operations:

```
R1(A), W1(A), R2(A), W2(A)
```

Conflicts require:

$$  
T_1 \rightarrow T_2  
$$

### Step 3: Check Conflicts on B

Operations:

```
R2(B), W2(B), R1(B), W1(B)
```

Conflicts require:

$$  
T_2 \rightarrow T_1  
$$

### Step 4: Construct Precedence Graph

```mermaid
flowchart LR
    T1["Transaction T1"] --> T2["Transaction T2"]
    T2 --> T1
```

### Step 5: Check the Cycle

The graph contains the cycle:

$$  
T_1 \rightarrow T_2 \rightarrow T_1  
$$

<badge color="danger">Not Conflict Serializable</badge>

**Conclusion:** T1 must execute before T2 because of conflicts on A, but T2 must execute before T1 because of conflicts on B. Both conditions cannot be satisfied in a single serial execution.

## 8. Topological Sorting

**Topological Sorting** is a linear ordering of the vertices of a directed acyclic graph (DAG), such that every directed edge points from an earlier vertex to a later vertex.

It is used to find the equivalent serial order of a conflict-serializable schedule.

### Example

Consider the precedence graph:

```mermaid
flowchart LR
    T1["T1"] --> T2["T2"]
    T1 --> T3["T3"]
    T2 --> T3
```

One valid topological ordering is:

$$  
T_1 \rightarrow T_2 \rightarrow T_3  
$$

Therefore, the equivalent serial execution is T1, followed by T2, followed by T3.

> [!note] Important  
> A DAG can have multiple valid topological orderings. Each valid ordering represents an equivalent serial order.

## 9. View Serializability

### 9.1 What is View Serializability?

**View Serializability** is a broader form of serializability in which a schedule is considered valid if it is view equivalent to some serial schedule.

It focuses on preserving:

1. Initial reads.
    
2. Read-from relationships. ==(Update Read)==
    
3. Final writes.
    

Unlike conflict serializability, view serializability can allow certain schedules containing cycles in their precedence graphs.

### 9.2 View Equivalence

Two schedules S1 and S2 are **View Equivalent** if all three conditions are satisfied for every data item.

#### Condition 1: Initial Read

If a transaction reads the initial value of data item A in S1, it must also read the initial value of A in S2.

**Meaning:** The transaction must get the original database value in both schedules.

#### Condition 2: Read-From Relationship

If transaction Ti reads a value of A written by transaction Tj in S1, then Ti must read the value of A written by the same transaction Tj in S2.

**Meaning:** The transaction from which a value is read must remain the same.

#### Condition 3: Final Write

If transaction Ti performs the final write on A in S1, then Ti must also perform the final write on A in S2.

**Meaning:** The transaction responsible for the final database value must remain the same.

### Visual Representation

```mermaid
mindmap
  root((View Equivalence))
    Initial Read
      Reads original value
    Read From
      Same writer transaction
    Final Write
      Same final writer
```

> [!tip] Memory Trick  
> **View Equivalence = Initial Read + Read From + Final Write.**

### 9.3 View Serializable Schedule

A schedule is **View Serializable** if it is view equivalent to at least one serial schedule.

Every conflict-serializable schedule is also view serializable.

However, every view-serializable schedule is not necessarily conflict serializable.

## 10. Blind Write

### What is a Blind Write?

A **Blind Write** occurs when a transaction writes a data item without first reading that data item within the transaction.

**Example:**

```
T1:
R(A)
A = A + 100
W(A)

T2:
W(A)
```

T2 writes A directly without reading its previous value. Therefore, W2(A) is a blind write.

### Why are Blind Writes Important?

Blind writes can make a schedule view serializable even when its precedence graph contains a cycle.

This is the major reason why view serializability is more general than conflict serializability.

## 11. Solved Example: View Serializable but Not Conflict Serializable

Consider the following schedule:

```
S3:
R1(X), W2(X), W1(X), W3(X)
```

### Step 1: Check Conflict Serializability

Conflicting operations:

- R1(X) before W2(X) gives T1 → T2.
    
- W2(X) before W1(X) gives T2 → T1.
    
- W1(X) before W3(X) gives T1 → T3.
    
- W2(X) before W3(X) gives T2 → T3.
    

Precedence graph:

```mermaid
flowchart LR
    T1["T1"] --> T2["T2"]
    T2 --> T1
    T1 --> T3["T3"]
    T2 --> T3
```

The graph contains a cycle:

$$  
T_1 \rightarrow T_2 \rightarrow T_1  
$$

Therefore, the schedule is **not conflict serializable**.

### Step 2: Check Blind Writes

- T2 writes X without reading X.
    
- T3 writes X without reading X.
    

Both are blind writes.

### Step 3: Check View Equivalence

Consider the serial schedule:

```
T1 → T2 → T3
```

Now check all three conditions:

|View Equivalence Condition|Original Schedule S3|Serial Schedule|Result|
|---|---|---|---|
|Initial Read|T1 reads initial X.|T1 reads initial X.|Satisfied|
|Read From|No transaction reads a written value.|No transaction reads a written value.|Satisfied|
|Final Write|T3 performs final write on X.|T3 performs final write on X.|Satisfied|

All three conditions are satisfied.

<badge color="success">View Serializable</badge>

**Conclusion:** S3 is view serializable but not conflict serializable.

> [!important] Exam Point  
> Blind writes allow certain schedules to be view serializable even when their precedence graphs contain cycles.

## 12. Relationship Between Different Schedules

The following hierarchy shows the relationship between the major schedule types.

```mermaid
flowchart LR
    A["All Possible Schedules"]
    B["View Serializable Schedules"]
    C["Conflict Serializable Schedules"]
    D["Serial Schedules"]

    A --> B
    B --> C
    C --> D
```

Read the hierarchy from bottom to top:

- Every serial schedule is conflict serializable.
    
- Every conflict-serializable schedule is view serializable.
    
- Every view-serializable schedule is serializable.
    

The reverse implications are not always true.

### Important Relationship

$$  
\text{Serial}  
\subset  
\text{Conflict Serializable}  
\subset  
\text{View Serializable}  
$$

This is a hierarchy of proper subsets.

## 13. Conflict Serializability vs View Serializability

|Conflict Serializability|View Serializability|
|---|---|
|Based on conflicting operation order.|Based on view equivalence.|
|Uses conflict equivalence.|Uses initial reads, read-from relationships and final writes.|
|Tested using a precedence graph.|Generally requires checking view equivalence against serial schedules.|
|Acyclic graph guarantees conflict serializability.|A cyclic precedence graph does not necessarily rule out view serializability.|
|Easier to test.|Computationally harder to test.|
|Does not include every view-serializable schedule.|Includes every conflict-serializable schedule.|
|Certain blind-write schedules are excluded.|Can include blind-write schedules.|

> [!warning] Common Exam Confusion
> 
> - Acyclic precedence graph means **conflict serializable**.
>     
> - Cyclic precedence graph means **not conflict serializable**.
>     
> - A cyclic graph does not automatically mean **not view serializable**.
>     

## 14. Practical Importance of Serializability

Serializability is the theoretical foundation of several concurrency control techniques.

|Concurrency Control Technique|Connection to Serializability|
|---|---|
|Two-Phase Locking|Guarantees conflict serializability.|
|Timestamp Ordering|Enforces timestamp-based serial ordering.|
|Validation-Based Protocol|Uses validation to ensure conflict serializability.|
|Multiversion Timestamp Ordering|Enforces serial execution according to timestamps.|

**Why is Conflict Serializability widely used?**

It can be checked efficiently using a precedence graph. View serializability is more general but computationally harder to test.

## 15. Serializability vs Recoverability

These two concepts are related to transaction correctness, but they solve different problems.

- **Serializability:** Determines whether concurrent execution is equivalent to a serial execution.
    
- **Recoverability:** Determines whether transaction commit ordering is safe when one transaction reads data written by another.
    

A serializable schedule is not automatically recoverable.

### Example of a Recoverability Problem

```
W1(A), R2(A), C2, A1
```

- T1 writes A.
    
- T2 reads the value written by T1.
    
- T2 commits.
    
- T1 aborts.
    

T2 committed using data written by an aborted transaction. This is a non-recoverable schedule.

> [!important] Remember  
> **Serializability and Recoverability are different correctness properties.**
> 
> A DBMS must handle both concerns.

## 16. Advantages of Serializability

1. Maintains correctness during concurrent transaction execution.
    
2. Prevents incorrect interleavings of conflicting operations.
    
3. Provides equivalence to a serial transaction order.
    
4. Forms the theoretical foundation of concurrency control protocols.
    
5. Allows concurrency while preserving the required execution order.
    

## 17. Exam-Oriented Answer Structure

### Question: Explain Serializability and its Types.

**For a 5–10 marks answer, write in this order:**

1. Define serializability.
    
2. Explain serial and non-serial schedules.
    
3. Explain conflict operations.
    
4. Explain conflict serializability.
    
5. Explain the precedence graph and acyclic rule.
    
6. Explain view serializability.
    
7. Write the three view-equivalence conditions.
    
8. Give the relationship between conflict and view serializability.
    

### Question: Explain Precedence Graph with an Example.

1. Define precedence graph.
    
2. Explain vertices and directed edges.
    
3. Write the three conflict conditions.
    
4. Draw nodes for all transactions.
    
5. Identify conflicting operations.
    
6. Add directed edges.
    
7. Check for cycles.
    
8. State whether the schedule is conflict serializable.
    
9. Find an equivalent serial order using topological sorting if the graph is acyclic.
    

### Question: Differentiate Between Conflict and View Serializability.

Write the comparison table from Section 13 and include a blind-write example.

## 18. Key Takeaways

> [!summary] Must Remember
> 
> - **Schedule:** Chronological order of transaction operations.
>     
> - **Serial Schedule:** One transaction completes before another starts.
>     
> - **Non-Serial Schedule:** Operations of transactions are interleaved.
>     
> - **Serializable Schedule:** Equivalent to a serial schedule.
>     
> - **Conflict:** Different transactions, same data item, at least one write.
>     
> - **Conflict Equivalence:** Same order of every conflicting pair.
>     
> - **Conflict Serializability:** Conflict equivalent to a serial schedule.
>     
> - **Precedence Graph:** Directed graph used to test conflict serializability.
>     
> - **Acyclic Graph:** Conflict serializable.
>     
> - **Cyclic Graph:** Not conflict serializable.
>     
> - **Topological Sorting:** Finds an equivalent serial order.
>     
> - **View Serializability:** Based on initial reads, read-from relationships and final writes.
>     
> - **Blind Write:** Writing without first reading the same data item.
>     
> - **Recoverability:** Safe commit ordering after read-from dependencies.
>     

## 19. Active Recall and Self-Test

> [!question] Test Yourself

### Conceptual Questions

1. Define serializability.
    
2. Differentiate between serial and non-serial schedules.
    
3. What is a transaction schedule?
    
4. What are conflicting operations?
    
5. Why do read-read operations not conflict?
    

### Conflict Serializability

6. Define conflict equivalence.
    
7. What is conflict serializability?
    
8. Explain the precedence graph.
    
9. What are the three conditions for creating directed edges?
    
10. Why does a cycle mean that a schedule is not conflict serializable?
    
11. How is an equivalent serial order obtained from a precedence graph?
    

### View Serializability

12. Define view equivalence.
    
13. Explain its three conditions.
    
14. What is a blind write?
    
15. Why can a view-serializable schedule have a cyclic precedence graph?
    
16. Differentiate between conflict and view serializability.
    

### Application Questions

17. Construct a precedence graph for a given schedule.
    
18. Determine whether the schedule is conflict serializable.
    
19. Find an equivalent serial order using topological sorting.
    
20. Determine whether a schedule with blind writes is view serializable.
    

## 20. One-Minute Revision

|Keyword|Meaning|
|---|---|
|Serial Schedule|Transactions execute sequentially|
|Non-Serial Schedule|Operations are interleaved|
|Serializable|Equivalent to a serial schedule|
|Conflict|Same item, different transactions, at least one write|
|Conflict Equivalent|Same order of conflicting operations|
|Conflict Serializable|Equivalent under conflict equivalence|
|Precedence Graph|Tests conflict serializability|
|Acyclic|Conflict serializable|
|Cyclic|Not conflict serializable|
|Topological Sort|Determines equivalent serial order|
|View Serializable|Equivalent under view equivalence|
|Initial Read|Reads original data value|
|Read From|Reads value written by same transaction|
|Final Write|Same transaction performs final write|
|Blind Write|Write without reading that item first|

> [!success] Final Recall  
> **Serializability = Correct ordering of concurrent transactions.**
> 
> - Conflict Serializability → Check the precedence graph.
>     
> - View Serializability → Check initial read, read-from and final write.
>     
> - Blind Writes → Can make view serializability possible even when conflict serializability fails.
>     

---

## Related Notes

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS - Transaction Processing Concepts|Transaction Processing Concepts (ACID & States)]]
- [[DBMS U04 - Recovery Techniques]]
- [[DBMS U05 - Concurrency Control]]
- [[DBMS U05 - Locking Techniques]]
- [[DBMS U05 - Multiple Granularity Locking]]
- [[DBMS U05 - Timestamp Ordering Protocol]]
- [[DBMS U05 - Validation-Based Protocol]]
- [[DBMS U05 - Multiversion Concurrency Control]]