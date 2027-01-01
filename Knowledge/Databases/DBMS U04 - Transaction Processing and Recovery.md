---
type: unit
course: Database Management System
course_code: BCS501
unit: 4
priority: Critical
status: active
tags:
  - dbms
  - bcs501
  - unit-4
aliases:
  - Unit IV
  - DBMS - Transaction Processing Concepts
  - Transaction Processing Concepts
  - DBMS U04 - Serializability
  - DBMS U04 - Recovery Techniques
  - DBMS U04 - Distributed Databases
  - Serializability and Recoverability
  - Database Recovery Techniques
---

# Unit IV — Transaction Processing and Recovery

**Preparation priority: Critical (20% suggested study share — #2 revision unit!).** Serializability (`Q6a` — **3/3 years**), Recoverability (`Q6b`), Log-based Recovery & Checkpoints (`Q2d/Q6b/Q7a` — **3/3 years**), ACID (`2/3`), Deadlocks (`2/3`), and Distributed Databases/2PC (`KCS501`) form the core of Unit IV. Every schedule, edge set, topological order, view-equivalence check, and recoverability classification below was **independently verified by Python exhaustive search**.

> [!info] Syllabus scope (AKTU BCS501, printed p. 4, 3-1-0)
> **Transaction Processing Concept:** Transaction System, Testing of Serializability, Serializability of Schedules, Conflict & View Serializable Schedule, Recoverability, Recovery from Transaction Failures, Log Based Recovery, Checkpoints, Deadlock Handling. **Distributed Database:** Distributed Data Storage, Concurrency Control, Directory System.

---

## 1. Transactions, ACID properties and states

### 1.1 Logical unit of work — bank transfer trace

Transfer **₹20** from account `A` (initial `100`) to account `B` (initial `50`):

```text
T1: START
    r1(A)              -- read A = 100
    A := A - 20        -- compute 80 in memory
    w1(A)              -- write A = 80
    --- [CRASH HERE leaves A = 80, B = 50 -> ₹20 VANISHED!] ---
    r1(B)              -- read B = 50
    B := B + 20        -- compute 70 in memory
    w1(B)              -- write B = 70
    COMMIT             -- final durable state: A = 80, B = 70 (total still ₹150!)
```

A single SQL `UPDATE` cannot update both rows atomically unless wrapped in a **transaction** ending in **`COMMIT`** (accept all effects durably) or **`ABORT`/`ROLLBACK`** (undo all effects cleanly).

### 1.2 ACID properties & DBMS mechanisms

| Property | Exact Meaning | Transfer Example | DBMS Mechanism |
| --- | --- | --- | --- |
| **Atomicity** | *All-or-nothing* execution | Crash between debit & credit → `A` rolls back to `100` | Undo log / shadow paging |
| **Consistency** | Preserves declared invariants & business rules from one valid state to another | `A + B = 150` before and after *(note: **≠** distributed CAP consistency!)* | Constraints (`CHECK`, `FK`), triggers, correct app logic |
| **Isolation** | Concurrent transactions do not expose harmful intermediate states | Another user checking `A + B` never sees `80 + 50 = 130` | Locking, 2PL, timestamps, MVCC, isolation levels |
| **Durability** | Committed effects survive covered failures (power loss, crash) | Once `COMMIT` returns OK, `A=80, B=70` persists after reboot | Write-Ahead Logging (WAL) + durable storage |

### 1.3 Transaction state transition diagram

```mermaid
stateDiagram-v2
    accTitle: Transaction lifecycle state machine
    accDescr: Transactions start Active, move to Partially Committed after the last statement, then to Committed and Terminated. Errors in Active or Partially Committed move to Failed, then Aborted after rollback, then Terminated (or restarted).
    [*] --> Active
    Active --> PartiallyCommitted: Final operation executed
    PartiallyCommitted --> Committed: Commit log persisted durably
    Active --> Failed: Runtime / integrity / deadlock error
    PartiallyCommitted --> Failed: Disk / log flush failure
    Failed --> Aborted: Rollback complete
    Committed --> Terminated
    Aborted --> Terminated
    Terminated --> [*]
```

*(Distinction: **Partially Committed** means the final statement ran in memory, **NOT** yet safely on durable log disk. Only **Committed** guarantees durability.)*

**Verified PYQs:** `[Verified PYQ: 2024–25 BCS501, Q1(f) — 2m]`, `[Verified PYQ: 2025–26 BCS501, Q2(d) — 7m & Q6(b) — 7m]` (*Transaction & ACID*).

---

## 2. Concurrent execution and concurrency anomalies

Running transactions strictly **serially** wastes CPU/disk wait time. **Interleaving** concurrent operations raises throughput and lowers response time — but introduces **seven classic anomalies** if left uncontrolled.

*(Initial values for numeric traces below: `A = 100`, `B = 50`.)*

| Anomaly | Parallel Execution Trace | Wrong Outcome & Prevention |
| --- | --- | --- |
| **1. Lost Update** | `T1: r(A=100)` → `T2: r(A=100)` → `T1: w(A=120)` → `T2: w(A=90)` | `T1`'s `+20` disappears! Final `A = 90` instead of `110`. *Fix:* `X`-lock / strict 2PL. |
| **2. Dirty Read (WR)** | `T1: w(A=80)` → `T2: r(A=80)` → `T1: ABORT` (`A→100`) → `T2: COMMIT` | `T2` used phantom rolled-back value `80`. *Fix:* `READ COMMITTED`+ / strict 2PL. |
| **3. Dirty Write (WW)** | `T1: w(A=80), w(B=70)` interleaved with `T2: w(A=200), w(B=300)` → `T1: w(B=70), T2: w(A=200)` | Mixed state `A=200, B=70` matches *neither* serial order! *Fix:* Hold `X`-locks until commit. |
| **4. Non-Repeatable Read** | `T1: r(A=100)` → `T2: w(A=120), COMMIT` → `T1: r(A=120)` | Re-reading the **same row** returns a different value. *Fix:* `REPEATABLE READ` / `S`-lock held. |
| **5. Phantom Read** | `T1: SELECT WHERE bal>50` (2 rows) → `T2: INSERT bal=80, COMMIT` → `T1:` re-runs query (3 rows!) | **New/deleted rows** change the result-set membership *(distinct from non-repeatable read!)*. *Fix:* Range/gap/next-key locks or `SERIALIZABLE`. |
| **6. Incorrect Summary** | `T1: r(A=100)` → `T2: A:=80, B:=70, COMMIT` → `T1: r(B=70)` | `T1`'s sum reads `100 + 70 = 170` instead of `150`! *Fix:* Consistent snapshot / `SERIALIZABLE`. |
| **7. Write Skew** *(supporting)* | `T1, T2` both read *"2 doctors on call"* → `T1` sets Doc1 off, `T2` sets Doc2 off → both commit! | `0` doctors on call! Allowed under Snapshot Isolation; *fix:* `SERIALIZABLE` / explicit locking. |

---

## 3. Schedules, conflict serializability and view serializability

A **schedule** interleaves actions of transactions $T_1, \dots, T_n$ while preserving each transaction's internal program order. Notation: `r1(X)`, `w1(X)`, `c1` (commit), `a1` (abort).
- **Serial schedule:** One transaction finishes completely before the next begins.
- **Serializable schedule:** A *non-serial* interleaved schedule guaranteed equivalent to *some* serial schedule. *(**Serial ≠ Serializable!**)*

### 3.1 Conflicting operations matrix

Two operations **conflict** iff all three hold: (1) **different transactions**, (2) **same data item**, and (3) **at least one is a write**.

| Op 1 \ Op 2 | `r(X)` | `w(X)` |
| --- | :---: | :---: |
| **`r(X)`** | **No conflict** *(never add graph edge!)* | **Conflict (RW)** |
| **`w(X)`** | **Conflict (WR)** | **Conflict (WW)** |

### 3.2 Conflict serializability & precedence graph algorithm

Two schedules are **conflict-equivalent** if every conflicting pair appears in the same relative order. A schedule is **conflict-serializable (CSR)** iff its **precedence graph** is **acyclic**:

1. Create one vertex per transaction $T_i$.
2. For every conflicting pair where $T_i$'s operation precedes $T_j$'s, add directed edge $T_i \to T_j$.
3. **Cycle?** → **NOT CSR**. **Acyclic?** → **CSR**, and every topological sort gives an equivalent serial order!

### 3.3 Four verified worked schedules

1. **`[Verified PYQ: 2025–26 BCS501, Q6(a) — 7m]` — `S1` vs. `S2`:**
   - `S1: r1(X) r2(Z) r1(Z) r3(X) r3(Y) w1(X) w3(Y) r2(Y) w2(Z) w2(Y)`
     - On `X`: `r3(X)` before `w1(X)` → **`T3 → T1`**.
     - On `Z`: `r1(Z)` before `w2(Z)` → **`T1 → T2`**.
     - On `Y`: `w3(Y)` before `r2(Y)` → **`T3 → T2`**.
     - **Acyclic!** Unique topological serial order: **`T3 → T1 → T2`**. (Also VSR!)
   - `S2: r1(X) r2(Z) r3(X) r1(Z) r2(Y) r3(Y) w1(X) w2(Z) w3(Y) w2(Y)`
     - Keeps `T3 → T1`, `T1 → T2`, `T3 → T2`, **AND** now `r2(Y)` precedes `w3(Y)` → adds **`T2 → T3`**!
     - **Cycle `T2 ↔ T3` → NOT CSR!** *(Python exhaustive check also confirms **`NOT VSR`**!)*

```mermaid
flowchart LR
    accTitle: Precedence graphs for 2025-26 Q6a schedules S1 and S2
    accDescr: S1 has directed edges T3 to T1, T1 to T2, and T3 to T2 (acyclic, unique serial order T3-T1-T2). S2 adds T2 to T3 creating a cycle between T2 and T3 so it is not conflict serializable.
    subgraph G1["S1 — Acyclic (CSR: T3 → T1 → T2)"]
        A3["T3"] --> A1["T1"] --> A2["T2"]
        A3 --> A2
    end
    subgraph G2["S2 — Cycle T2 ↔ T3 (NOT CSR)"]
        B3["T3"] --> B1["T1"] --> B2["T2"]
        B3 --> B2
        B2 --> B3
    end
```

2. **`[Verified PYQ: 2024–25 BCS501, Q6(a) — 7m]` — `S1: R1(X), R2(X), R2(Y), W2(Y), R1(Y), W1(X)`:**
   - On `X`: `R2(X)` before `W1(X)` → `T2 → T1`.
   - On `Y`: `W2(Y)` before `R1(Y)` → `T2 → T1`.
   - **Edges:** `{(T2, T1)}` → **Acyclic → CSR** (`T2 → T1`). Also **VSR** (`T2 → T1`: initial reads `R1(X), R2(X), R2(Y)` preserved, `R1(Y)` reads `W2(Y)`, final writers `X:T1, Y:T2`).
3. **Multiple equivalent serial orders:** `S3: r1(X) w1(X) r2(Y) w2(Y) r3(Z) w3(Z)` has **0 edges** → all **$3! = 6$** serial orders are equivalent!

### 3.4 View serializability & blind writes

Two schedules over the same transactions are **view-equivalent** iff, for **every** data item `X`:
1. **Initial read:** Every read seeing the initial DB value in $S$ also sees the initial value in $S'$.
2. **Reads-from:** Every read of a write `w_i(X)` in $S$ reads the **exact same `w_i(X)`** in $S'$.
3. **Final write:** The **last writer** of `X` is identical in $S$ and $S'$.

**Important theorem:** Every CSR schedule is VSR ($\text{CSR} \subset \text{VSR}$), **but NOT vice versa!**
*(A precedence graph **alone** cannot decide view serializability!)*

- **VSR but NOT CSR (blind write example):** `S: r1(X), w2(X), w1(X), w3(X)`.
  - Precedence edges include `T1 → T2` (`r1(X)` before `w2(X)`) AND `T2 → T1` (`w2(X)` before `w1(X)`) → **Cycle! NOT CSR.**
  - Check serial order **`T1 → T2 → T3`**: initial read `r1(X)` = `INIT` (matches!), no other reads, final writer `w3(X)` (matches!) → **IS VIEW-SERIALIZABLE!**
- **Neither CSR nor VSR:** `r1(X), r2(X), w1(X), w2(X)`. Both reads see `INIT`, so any serial order fails because the 1st transaction's write overwrites `INIT` before the 2nd reads!

| Feature | Conflict Serializability | View Serializability |
| --- | --- | --- |
| Test method | Precedence graph (acyclic?) | Compare initial reads, reads-from, final writes against serial orders |
| Testing complexity | **Polynomial** ($O(V + E)$) | **NP-complete** in general |
| Handles blind writes? | Often rejects valid ones | Yes (admits `r1(X) w2(X) w1(X) w3(X)`) |
| Practical DBMS usage | Used via 2PL / TO protocols | Mainly theoretical benchmark |

**Verified PYQs:** `[Verified PYQ: 2025–26 Q1(f) — 2m]`, `[Verified PYQ: 2025–26 Q6(a) — 7m]`, `[Verified PYQ: 2024–25 Q6(a) — 7m]`, `[Verified PYQ: 2023–24 KCS501, Q1(g) — 2m & Q6(a) — 10m]`.

---

## 4. Recoverability hierarchy

**Serializability ≠ Recoverability!** A schedule can be completely conflict-serializable and still violate durability/atomicity when transactions abort.

```mermaid
flowchart LR
    accTitle: Schedule recoverability hierarchy
    accDescr: Strict schedules are a subset of Cascadeless schedules, which are a subset of Recoverable schedules. Reverse implications do not hold.
    S["Strict<br/>(no read OR write on<br/>uncommitted item)"] -->|"implies"| C["Cascadeless<br/>(no dirty reads)"] -->|"implies"| R["Recoverable<br/>(commit only after<br/>all writers read from)"]
```

| Class | Exact Condition | Worked Schedule | Verdict |
| --- | --- | --- | --- |
| **Non-recoverable** | `T2` reads `T1`'s write and commits **before** `T1` commits | `w1(X) r2(X) c2 c1` | **Unrecoverable!** If `T1` aborts after `c2`, `T2` cannot be undone. |
| **Recoverable (NOT cascadeless)** | `T2` commits after `T1`, even though it read uncommitted `X` | `w1(X) r2(X) c1 c2` | Recoverable, **but** if `T1` aborts before `c1`, `T2` must also abort (**cascading rollback**!). |
| **Cascadeless (NOT strict)** | Zero dirty reads, **but** contains a **dirty write** (`w2` before `c1`) | `w1(X) w2(X) c1 c2` | No cascading reads, **yet** aborting `T1` complicates restoring `X` cleanly (non-strict!). |
| **Strict** | No `r` OR `w` by another tx on `X` until writer commits/aborts | `w1(X) c1 r2(X) w2(X) c2` | **Safest:** simple before-image undo, zero cascading aborts! |

**Cascading rollback chain:** `T1: w(X)` → `T2: r(X), w(Y)` → `T3: r(Y)` → **`T1` aborts!** Forces `T2` AND `T3` to abort too — wasting huge completed work.

**Verified PYQ:** `[Verified PYQ: 2024–25 BCS501, Q6(b) — 7m]` (*Recoverable, cascadeless, and strict schedules*).

---

## 5. Failures, log-based recovery, buffer policies & checkpoints

### 5.1 Failure & storage types

- **Logical error:** Invalid input, division by zero, constraint failure (aborts one tx).
- **System error:** Deadlock abort or OS kill (aborts one tx).
- **System crash:** Power loss / kernel panic — loses **volatile RAM**, keeps **nonvolatile disk**.
- **Media (disk) failure:** Damaged disk platter — requires **full backup + archived logs**.
- **Stable storage:** Theoretical abstraction approximating zero data loss via mirrored/replicated media + checksums.

### 5.2 Write-Ahead Logging (WAL) & Buffer Management Policies

**WAL Protocol (two golden rules):**
1. **Undo rule:** Log record for an update (containing before-image) must reach **durable log disk** *before* the modified dirty data page is flushed to disk.
2. **Redo rule:** `<COMMIT T>` (and all `T`'s update records) must reach **durable log disk** *before* `COMMIT` is acknowledged to the client.

```mermaid
sequenceDiagram
    accTitle: Write-Ahead Logging (WAL) persistence sequence
    accDescr: The DBMS flushes the update log record to durable storage before allowing dirty data pages to reach disk, and flushes the COMMIT log record before acknowledging success to the client.
    participant C as Client
    participant DB as DBMS
    participant L as Durable Log
    participant D as Data File
    DB->>L: Flush <T1, A, 100, 80>
    L-->>DB: Log durable
    opt Dirty page evicted (STEAL)
        DB->>D: Write dirty page A=80
    end
    DB->>L: Flush <COMMIT T1>
    L-->>DB: Commit durable
    DB-->>C: Acknowledge COMMIT
```

| Buffer Policy | Meaning | Recovery Implication |
| --- | --- | --- |
| **STEAL** | Buffer manager *may* flush uncommitted dirty pages to disk | **UNDO needed** on crash |
| **NO-STEAL** | Uncommitted dirty pages pinned in RAM until commit | No disk UNDO needed (risks running out of RAM!) |
| **FORCE** | *All* pages updated by `T` flushed to disk at commit | No REDO needed (slow commit latency!) |
| **NO-FORCE** | Dirty committed pages may stay in RAM after commit | **REDO needed** on crash (fast commits!) |

*(Most modern OLTP DBMSs use **STEAL + NO-FORCE** with WAL → fastest runtime, needs **UNDO + REDO** on crash!)*

### 5.3 Deferred vs. Immediate update — complete crash traces

Initial disk state: **`A = 100, B = 50`**.

- **Deferred Update (NO-UNDO / REDO — no-steal / no-force):** Database files are **never** touched before `COMMIT`; log stores `<T, X, new_val>`.
  ```text
  <START T1> <T1, A, 80> <START T2> <T2, B, 60> <COMMIT T1> <CRASH>
  ```
  - `T1` committed → **REDO** `A := 80`.
  - `T2` uncommitted → **ignore** (never wrote to disk!).
  - **Final recovered state:** **`A = 80, B = 50`**.

- **Immediate Update (UNDO / REDO — steal / no-force):** Uncommitted writes *may* reach disk; log stores `<T, X, old_val, new_val>`.
  ```text
  <START T1> <T1, A, 100, 80> <START T2> <T2, B, 50, 60> <COMMIT T1> <CRASH>
  ```
  Suppose disk at crash holds **`A = 100`** (not yet flushed) and **`B = 60`** (stolen early!).
  - Winners (committed): `{T1}` → **REDO forward** `A := 80`.
  - Losers (uncommitted): `{T2}` → **UNDO backward** `B := 50` (using before-image!).
  - **Final recovered state:** **`A = 80, B = 50`**.

### 5.4 Checkpoints (Quiescent vs. Fuzzy) & complete trace

Scanning from the beginning of a year-old log takes hours! A **checkpoint** `<CHECKPOINT L>` records active transactions `L` and reduces recovery scan work. *(A **quiescent** checkpoint pauses new work and flushes dirty pages; a **fuzzy** checkpoint allows concurrent work while recording active-tx + dirty-page tables — **it does NOT eliminate all pre-checkpoint log scanning!**)*

```text
<START T1> <T1, A, 10, 20> <COMMIT T1>
<START T2> <T2, B, 30, 40>
<CHECKPOINT {T2}>               <-- T1 already durable! T2 still active.
<START T3> <T3, C, 50, 60>
<COMMIT T2>
<CRASH>
```
- **T1:** Committed *before* checkpoint → **SKIP** (already flushed under quiescent checkpoint!).
- **T2:** Active at checkpoint, committed *before* crash → **REDO** `B := 40`!
- **T3:** Started after checkpoint, uncommitted at crash → **UNDO** `C := 50`!

### 5.5 Shadow paging & ARIES *(concise supporting recovery schemes)*

- **Shadow paging:** Maintains a **shadow page table** (old committed state) and a **current page table** (writes go to fresh copy-on-write pages). Commit atomically flips one durable root pointer → no UNDO/REDO logs needed, **but** suffers data fragmentation & garbage-collection overhead.
- **ARIES (modern industrial WAL algorithm — 3 passes):** (1) **Analysis** (find dirty pages + loser txs from last checkpoint), (2) **Redo** (repeat *all* history forward using LSNs), (3) **Undo** (roll back losers backward while writing **CLRs — Compensation Log Records** so crashes *during* recovery never repeat undos!).

**Verified PYQs:** `[Verified PYQ: 2024–25 BCS501, Q2(d) — 7m]`, `[Verified PYQ: 2025–26 BCS501, Q7(a) — 7m]`, `[Verified PYQ: 2023–24 KCS501, Q6(b) — 10m]`.

---

## 6. Deadlock handling

A **deadlock** occurs when two or more transactions wait forever in a cycle for locks held by one another.
**Four necessary conditions:** (1) **Mutual exclusion**, (2) **Hold and wait**, (3) **No preemption**, (4) **Circular wait**.

```mermaid
flowchart LR
    accTitle: Wait-for graph showing deadlock cycle
    accDescr: T1 holds lock on A and waits for B held by T2. T2 holds B and waits for C held by T3. T3 holds C and waits for A held by T1, forming a deadlock cycle.
    T1["T1 (holds A)"] -->|"waits for B"| T2["T2 (holds B)"]
    T2 -->|"waits for C"| T3["T3 (holds C)"]
    T3 -->|"waits for A"| T1
```

- **Detection & recovery:** Periodically build the **Wait-For Graph (WFG)** (`requester → holder`). Any cycle = deadlock → pick a **victim** (least work done, fewest locks, lowest rollback cost), abort/roll back it, release locks, and restart. **Starvation fix:** track rollback count and boost victim immunity!
- **Prevention preview *(full traces in Unit V)*:** Global resource ordering, Conservative 2PL, Wait-Die, Wound-Wait.

| Graph | Vertices | Edge `Ti → Tj` Meaning | Cycle Means |
| --- | --- | --- | --- |
| **Precedence Graph** | Transactions | `Ti` precedes `Tj` in a **R/W conflict** | Schedule is **NOT conflict-serializable** |
| **Wait-For Graph (WFG)** | Transactions | `Ti` is **currently blocked waiting** for a lock held by `Tj` | **Deadlock!** |

**Verified PYQs:** `[Verified PYQ: 2024–25 BCS501, Q7(b) — 7m]`, `[Verified PYQ: 2023–24 KCS501, Q2(d) — 10m]`.

---

## 7. Distributed databases

A **Distributed DBMS (DDBMS)** manages logically integrated data stored across **multiple networked sites** — distinct from a simple client–server system (which holds the database at *one* site!).

- **Distribution transparencies:** **Location transparency** (users don't specify *which site*), **Fragmentation transparency** (users query the logical table, not fragments), **Replication transparency** (users ignore how many copies exist).
- **Pros:** Higher availability/fault tolerance, local read speed, horizontal scaling. **Cons:** Network latency, partial failures, harder global concurrency/recovery, higher management cost.

### 7.1 Fragmentation & replication

Consider `Accounts(AcctID, Region, Balance, OwnerPIN)`:

- **Horizontal fragmentation (row split by predicate):** `Acct_East = σ_{Region='East'}(Accounts)`, `Acct_West = σ_{Region='West'}(Accounts)`. *Reconstruct via **UNION (`∪`)**.*
- **Vertical fragmentation (column split carrying PK!):** `Acct_Public(AcctID, Region, Balance)` and `Acct_Secret(AcctID, OwnerPIN)`. *Reconstruct via **JOIN (`⋈`) on `AcctID`**.*
- **Mixed (hybrid) fragmentation:** Combine both (e.g., horizontal by region, then vertical to isolate `OwnerPIN`).
- **Three correctness rules:** **Completeness** (no lost data), **Reconstruction** (exact original recoverable), **Disjointness** (disjoint rows for horizontal; non-key cols disjoint for vertical).
- **Replication:** **Full** (every site holds full copy — fast reads, expensive writes) vs. **Partial** (selective copies). **Synchronous** (commit waits for replicas) vs. **Asynchronous** (replicas may lag slightly).

### 7.2 Distributed concurrency & Two-Phase Commit (2PC)

Global serializability can fail even if every site is locally serializable (`Site A: T1→T2`, `Site B: T2→T1` = global cycle!). Use distributed locking/timestamping/deadlock detection.

**Two-Phase Commit (2PC)** enforces **atomic commit** across sites (**NOT** serializability — **do NOT confuse 2PC with Two-Phase Locking (2PL)!**):

```mermaid
sequenceDiagram
    accTitle: Two-Phase Commit (2PC) protocol sequence
    accDescr: Coordinator sends PREPARE to Site E and Site W. Both durably log and return VOTE_COMMIT or VOTE_ABORT. If all vote YES, coordinator durably writes COMMIT and broadcasts COMMIT, otherwise broadcasts ABORT.
    participant CO as Coordinator
    participant SE as Site E (Debit)
    participant SW as Site W (Credit)
    CO->>SE: PREPARE
    CO->>SW: PREPARE
    SE-->>CO: VOTE_COMMIT (durable prepare)
    SW-->>CO: VOTE_COMMIT (durable prepare)
    alt All sites voted YES
        CO->>CO: Log COMMIT durably
        CO->>SE: GLOBAL_COMMIT
        CO->>SW: GLOBAL_COMMIT
    else Any NO or timeout
        CO->>CO: Log ABORT durably
        CO->>SE: GLOBAL_ABORT
        CO->>SW: GLOBAL_ABORT
    end
```

*(**2PC blocking flaw:** If the Coordinator crashes *after* participants durably vote `YES` and before broadcasting the decision, participants must stay **blocked holding locks** until the coordinator recovers!)*

### 7.3 Distributed directory system

The **distributed catalog/directory** stores metadata mapping logical tables → fragments → site addresses → replica locations:
- **Centralized directory:** One site holds all metadata (simple, single point of failure).
- **Fully replicated directory:** Every site holds full metadata (fast local routing, update cost on schema moves).
- **Distributed (local) directory:** Each site knows only its local fragments + global links.

*Multi-site routing trace:* Query `SELECT * FROM Accounts WHERE Region = 'West'` hits the directory → sees `Acct_West` lives at `Site W` (and replica at `Site E`) → routes query straight to `Site W` without touching `Acct_East`!

**Verified PYQs:** `[Verified PYQ: 2023–24 KCS501, Q1(h) — 2m]` (*Replication*); `[Verified PYQ: 2023–24 KCS501, Q7(a) — 10m]` (*2PC*).

---

## End-of-Unit Revision & Exam Preparation

### Quick revision
- **ACID:** Atomicity (undo), Consistency (invariants), Isolation (concurrency), Durability (WAL/redo).
- **CSR** = acyclic precedence graph; **VSR** = initial read + read-from + final write ($\text{CSR} \subset \text{VSR}$).
- **Recoverability:** `Strict → Cascadeless → Recoverable` (distinct from serializability!).
- **WAL:** Log before dirty page write; commit log before client ACK. `STEAL` → UNDO; `NO-FORCE` → REDO.
- **2PC** = distributed atomic commit (blocks on coordinator crash); **2PL** = locking serializability.

### Key Unit IV comparisons
- Serial vs. Concurrent vs. Serializable *(§3)* · Conflict vs. View Serializability *(§3.4)* · Recoverable vs. Cascadeless vs. Strict *(§4)* · Dirty Read vs. Non-Repeatable vs. Phantom *(§2)* · UNDO vs. REDO & Deferred vs. Immediate *(§5.3)* · STEAL vs. NO-STEAL & FORCE vs. NO-FORCE *(§5.2)* · Precedence Graph vs. Wait-For Graph *(§6)* · Horizontal vs. Vertical Fragmentation *(§7.1)* · Centralized vs. Distributed DB *(§7)* · 2PC vs. 2PL *(§7.2)*.

### Two-mark questions
1. **[Verified PYQ: 2024–25, Q1(f)]** Explain properties of a Transaction (ACID).
2. **[Verified PYQ: 2025–26, Q1(f)]** What is serializability?
3. **[Verified PYQ: 2023–24 KCS501, Q1(g)]** What is meant by testing of serializability?
4. **[Verified PYQ: 2023–24 KCS501, Q1(h)]** Define replication in distributed databases.

### Seven-mark questions
1. **[Verified PYQ: 2025–26, Q6(a)]** Draw precedence graphs for `S1` and `S2` and find equivalent serial orders.
2. **[Verified PYQ: 2024–25, Q6(a)]** Test `S1: R1(X), R2(X), R2(Y), W2(Y), R1(Y), W1(X)` for conflict & view serializability.
3. **[Verified PYQ: 2024–25, Q6(b)]** Define and compare recoverable, cascadeless, and strict schedules.
4. **[Verified PYQ: 2024–25, Q2(d) / 2023–24, Q6(b)]** Explain failure types and deferred vs. immediate log-based recovery with example.
5. **[Verified PYQ: 2024–25, Q7(b) / 2025–26, Q7(a)]** Explain deadlock detection/recovery, concurrent recovery, and checkpoints.

### Independent practice (Levels 1–3)
- **Level 1:** Classify `S: w1(X), r2(X), c2, c1` and `S': w1(X), c1, r2(X), c2` as non-recoverable / recoverable / cascadeless / strict.
- **Level 2:** Draw the precedence graph for `r1(A) w2(A) r2(B) w1(B) c1 c2`. Is it CSR?
- **Level 3:** Initial `A=50, B=100, C=20`. Immediate-update log (steal/no-force): `<START T1> <T1,A,50,70> <START T2> <T2,B,100,80> <CHECKPOINT {T1,T2}> <COMMIT T1> <START T3> <T3,C,20,35> <CRASH>`. State every UNDO/REDO action and final recovered values.

> [!tip]- Check your answers
> - **Level 1:** `S` is **non-recoverable** (`T2` reads dirty `X` from `T1` and commits before `T1`). `S'` is **strict** (no read/write before `c1`).
> - **Level 2:** `r1(A)` before `w2(A)` → `T1 → T2`. `r2(B)` before `w1(B)` → `T2 → T1`. **Cycle `T1 ↔ T2` → NOT CSR!**
> - **Level 3:** `T1` committed → **REDO** `A := 70`. `T2` and `T3` uncommitted → **UNDO** `C := 20`, then **UNDO** `B := 100` (reverse log order). Final state: **`A=70, B=100, C=20`**.

### Common misconceptions
- *"Read–read operations on the same item conflict."* → False; never add a precedence edge for `R-R`!
- *"An acyclic precedence graph tests view serializability."* → False; it tests **conflict** serializability only.
- *"A serializable schedule is automatically recoverable."* → False; recoverability is a separate commit-order property.
- *"ACID Consistency = distributed CAP Consistency."* → False; ACID means schema/invariant validity.
- *"A fuzzy checkpoint lets recovery ignore all earlier log records."* → False; active transactions & dirty pages may still need older records.

### Active recall prompts
1. Draw the transaction state machine (6 states) from memory.
2. Contrast Non-Repeatable Read vs. Phantom Read with one tiny SQL example each.
3. Prove why `r1(X), w2(X), w1(X), w3(X)` is VSR but not CSR.
4. Trace 2PC messages when Site W votes `NO`.

### Self-assessment checklist
- [ ] I can explain ACID, transaction states, and all 7 concurrency anomalies with traces.
- [ ] I can build precedence graphs, check CSR, find topological orders, and run view-equivalence checks.
- [ ] I can classify schedules as non-recoverable / recoverable / cascadeless / strict.
- [ ] I can trace deferred/immediate WAL recovery with checkpoints and detect deadlocks via WFG.
- [ ] I can design horizontal/vertical/mixed fragmentation, trace 2PC, and explain distributed directories.
