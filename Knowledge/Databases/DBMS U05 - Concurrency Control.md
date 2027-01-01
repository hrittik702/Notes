---
type: unit
course: Database Management System
course_code: BCS501
unit: 5
priority: High
status: active
tags:
  - dbms
  - bcs501
  - unit-5
aliases:
  - Unit V
  - DBMS U05 - Locking Techniques
  - DBMS U05 - Timestamp Ordering Protocol
  - DBMS U05 - Validation-Based Protocol
  - DBMS U05 - Multiple Granularity and Multiversion Schemes
  - DBMS U05 - Multiple Granularity Locking
  - DBMS U05 - Multiversion Concurrency Control
  - Oracle Database Case Study
---

# Unit V — Concurrency Control Techniques

**Preparation priority: High (15% suggested study share).** Concurrency control regulates how overlapping transactions interact to prevent the anomalies demonstrated in Unit IV (lost update, dirty read, non-repeatable read, phantom, write skew). Expect protocol comparisons, lock/2PL rules, **Timestamp Ordering**, **Validation (OCC)**, **Multiple Granularity**, **MVCC**, **concurrent recovery**, and the **Oracle Database case study**.

> [!info] Syllabus scope (AKTU BCS501, printed p. 4, 3-1-0)
> Concurrency Control, Locking Techniques for Concurrency Control, Time Stamping Protocols for Concurrency Control, Validation Based Protocol, Multiple Granularity, Multi Version Schemes, Recovery with Concurrent Transaction, Case Study of Oracle.

---

## 1. Concurrency control foundations

| Strategy | Philosophy | Conflict Handling | Best Workload |
| --- | --- | --- | --- |
| **Pessimistic (Locking / 2PL)** | Assume conflicts happen often | Block conflicting requests *before* access | High-contention OLTP writes |
| **Optimistic (Validation / OCC)** | Assume conflicts are rare | Execute privately; abort/retry at commit if conflicted | Read-heavy, low-contention workloads |
| **Multiversion (MVCC / MVTO)** | Avoid blocking readers on writers | Maintain version history so readers pick a snapshot | Mixed OLTP reads + concurrent writes |

*(Core trade-off: stricter isolation prevents more anomalies but increases waiting, lock overhead, or abort/retry rates.)*

**Verified PYQs:** `[Verified PYQ: 2025–26 BCS501, Q7(b) — 7m]` (*Concurrency problems & role of locks*); `[Verified PYQ: 2023–24 KCS501, Q1(i–j) — 2m]` (*Concurrency control & exclusive lock*).

---

## 2. Lock-based protocols, lock conversion & 2PL

### 2.1 Lock types, lock manager & compatibility matrix

- **Binary lock:** Only `LOCKED` / `UNLOCKED` (too restrictive — blocks concurrent readers!).
- **Shared lock (`S`):** Read-only; multiple transactions may hold `S(X)` simultaneously.
- **Exclusive lock (`X`):** Read + write; excludes **all** other `S` or `X` locks on `X`.
- **Lock manager:** Maintains an in-memory **hash table (lock table)** mapping each data item to granted locks + a FIFO **waiting queue** of blocked requests.

| Held \ Requested | `S` (Shared) | `X` (Exclusive) |
| --- | :---: | :---: |
| **`S`** | **Compatible (✓)** | Conflict (× — must wait) |
| **`X`** | Conflict (× — must wait) | Conflict (× — must wait) |

```mermaid
flowchart LR
    accTitle: Lock manager, hash lock table, and waiting queue
    accDescr: Transactions request locks from the Lock Manager. The lock table tracks granted holders on items A and B and queues blocked requests FIFO.
    TX["Transactions T1, T2, T3"] --> LM["Lock Manager"]
    LM --> HT["Lock Table:<br/>Item A → [T1: X] | Queue: [T2: S]<br/>Item B → [T1: S, T3: S] | Queue: []"]
```

### 2.2 Lock conversion

- **Upgrade (`S → X`):** Convert a read lock to a write lock (allowed **only in the growing phase** of 2PL; fails/waits if another reader holds `S` on the same item — common source of deadlocks!).
- **Downgrade (`X → S`):** Release write exclusivity while keeping read access (allowed **only in the shrinking phase** of 2PL).

### 2.3 Two-Phase Locking (2PL) and its four variants

**Two-Phase Locking (2PL):** Every transaction divides its lock actions into two strict phases:
1. **Growing phase:** May **acquire or upgrade** locks; may **NOT** release/downgrade any lock.
2. **Shrinking phase:** May **release or downgrade** locks; may **NOT** acquire/upgrade any lock.
*(The **lock point** is the transaction's final acquisition/upgrade — ordering transactions by lock point yields a conflict-equivalent serial order!)*

| 2PL Variant | Lock Acquire Rule | Lock Release Rule | CSR? | Strict / Cascadeless? | Deadlock-Free? |
| --- | --- | --- | :---: | :---: | :---: |
| **Basic 2PL** | Growing phase | Any time in shrinking phase | **Yes** | **No** (dirty reads possible!) | **No** |
| **Conservative (Static) 2PL** | Preclaim **ALL** locks before execution | Any time in shrinking phase | **Yes** | No (unless combined w/ strict) | **Yes!** |
| **Strict 2PL** | Growing phase | Release **`X`-locks ONLY at commit/abort** (`S` may release early) | **Yes** | **Yes (Strict!)** | **No** |
| **Rigorous 2PL** | Growing phase | Release **BOTH `S` AND `X` ONLY at commit/abort** | **Yes** *(commit order!)* | **Yes (Strict!)** | **No** |

*(Guardrail: **Strict 2PL ≠ Rigorous 2PL** — Strict 2PL allows releasing `S` locks early in the shrinking phase; Rigorous 2PL holds **both** `S` and `X` until commit/abort, guaranteeing serializability in exact commit order!)*

```mermaid
sequenceDiagram
    accTitle: Strict 2PL execution trace with waiting reader
    accDescr: T1 acquires X on A and S on B during growing phase. T2 requests S on A and blocks. T1 enters shrinking phase, releases S on B early, then holds X on A until commit, unblocking T2 cleanly with committed data.
    participant T1 as T1
    participant LM as Lock Manager
    participant T2 as T2
    Note over T1,LM: Growing Phase
    T1->>LM: lock-X(A) [granted]
    Note over T1: w1(A)
    T1->>LM: lock-S(B) [granted — Lock Point]
    Note over T1: r1(B)
    T2->>LM: lock-S(A)
    LM-->>T2: WAIT (conflicts w/ T1's X(A))
    Note over T1,LM: Shrinking Phase
    T1->>LM: unlock(B) [S released early OK in Strict 2PL!]
    Note over T1: COMMIT T1
    T1->>LM: unlock(A) [X released after commit]
    LM-->>T2: GRANT lock-S(A)
    Note over T2: r2(A) reads committed value
```

**Why Basic 2PL can deadlock:** `T1` holds `X(A)` and requests `X(B)`; `T2` holds `X(B)` and requests `X(A)`. Neither has released any lock (both still in growing phase!) → **deadlock!**

### 2.4 Graph-based (Tree) locking protocol *(verified `2023–24 KCS501, Q2(e) — 10m`)*

With data items organized as a rooted tree and **exclusive (`X`) locks only**:
1. A transaction's first lock may be on **any** node.
2. Any subsequent lock on node `Q` may be acquired **only if the transaction currently holds `X` on `Parent(Q)`**.
3. Data items may be unlocked at **any** time, **but once unlocked, a node can NEVER be relocked** by the same transaction.
- **Guarantees:** **Conflict-serializable** AND **deadlock-free** *(no cycles possible in a tree!)*, higher concurrency via early unlocking, **but** requires extra mechanisms for strictness/recoverability.

**Verified PYQ:** `[Verified PYQ: 2025–26 BCS501, Q1(g) — 2m]` (*Define Shared lock*); `[Verified PYQ: 2023–24 KCS501, Q2(e) — 10m]` (*Graph-based locking protocol*).

---

## 3. Deadlock prevention, detection and recovery

### 3.1 Wait-Die vs. Wound-Wait (timestamp-based prevention!)

Assign unique startup timestamps (smaller = **older**). **Retain the original timestamp on restart** so repeated victims eventually become the oldest transaction and **never starve**!

| Scenario | **Wait-Die** *(Non-preemptive)* | **Wound-Wait** *(Preemptive)* |
| --- | --- | --- |
| **Older requester (`TS_req < TS_hold`)** | **Waits** for younger holder | **Wounds (aborts)** younger holder, takes lock |
| **Younger requester (`TS_req > TS_hold`)** | **Dies (aborts itself)** and restarts | **Waits** for older holder |
| Allowed wait direction | Older → Younger only *(acyclic!)* | Younger → Older only *(acyclic!)* |

**Worked 3-transaction trace:** `TS(T1) = 10` (oldest), `TS(T2) = 20`, `TS(T3) = 30` (youngest).
- `T2` holds `X(A)`; `T1` requests `A`:
  - *Wait-Die:* `10 < 20` (`T1` older) → **`T1` waits**.
  - *Wound-Wait:* `10 < 20` (`T1` older) → **`T2` is wounded (aborted)**; `T1` gets `A`!
- `T2` holds `X(B)`; `T3` requests `B`:
  - *Wait-Die:* `30 > 20` (`T3` younger) → **`T3` dies (aborts)** & restarts w/ `TS = 30`.
  - *Wound-Wait:* `30 > 20` (`T3` younger) → **`T3` waits** for `T2`.

### 3.2 Deadlock detection & recovery
- Maintain a **Wait-For Graph (WFG)** and run periodic cycle detection. On a cycle, abort the cheapest **victim** (least work done, fewest locks held, most remaining work).
- **Timeout-based detection:** Abort any transaction waiting longer than $\Delta t$. Simple, **but** causes unnecessary false aborts during heavy contention or long legitimate queries.

**Verified PYQs:** `[Verified PYQ: 2024–25 BCS501, Q7(b) — 7m]`, `[Verified PYQ: 2023–24 KCS501, Q2(d) — 10m]`.

---

## 4. Timestamp ordering (TO) and Thomas Write Rule

Every transaction gets a unique timestamp **`TS(T)`**. Every data item `X` stores:
- **`RTS(X)`:** Largest timestamp of any transaction that successfully **read** `X`.
- **`WTS(X)`:** Largest timestamp of any transaction that successfully **wrote** `X`.

### 4.1 Basic Timestamp Ordering (BTO) vs. Thomas Write Rule

| Operation by `T` (`t = TS(T)`) | Check Order | Action if Violated | Action if OK |
| --- | --- | --- | --- |
| **`read(X)`** | Check **`t < WTS(X)`** | **ABORT** & restart with new TS | Read `X`; `RTS(X) = max(RTS(X), t)` |
| **`write(X)`** | 1st: **`t < RTS(X)`** | **ABORT** *(both BTO & Thomas!)* | Proceed to check #2 |
| *(continued)* | 2nd: **`t < WTS(X)`** | **Basic TO:** **ABORT** · **Thomas Write Rule:** **IGNORE obsolete write** | Write `X`; `WTS(X) = t` |

```mermaid
flowchart TD
    accTitle: Timestamp Ordering and Thomas Write Rule decision flow
    accDescr: Read checks t < WTS and aborts if true. Write checks t < RTS first (always aborts if true), then checks t < WTS where Basic TO aborts and Thomas Write Rule safely ignores the obsolete write.
    R["read(X) at t"] --> RC{"t < WTS(X)?"}
    RC -->|Yes| AB["ABORT & Restart"]
    RC -->|No| RO["Read X<br/>RTS(X) = max(RTS, t)"]
    W["write(X) at t"] --> WR{"t < RTS(X)?"}
    WR -->|Yes| AB
    WR -->|No| WW{"t < WTS(X)?"}
    WW -->|Yes| TH["Basic TO: ABORT<br/>Thomas: IGNORE obsolete write"]
    WW -->|No| WO["Write X<br/>WTS(X) = t"]
```

### 4.2 Python-verified 3-transaction, 2-item trace

`T1 (TS=10)`, `T2 (TS=20)`, `T3 (TS=30)`. Initial: `X: (0,0)`, `Y: (0,0)` formatted as `(RTS, WTS)`.

| # | Operation | Before `(RTS, WTS)` | Basic TO Decision | Thomas Rule Decision | After |
| --- | --- | :---: | --- | --- | :---: |
| 1 | `T2(20) W(X)` | `X:(0,0)` | **ACCEPT** | **ACCEPT** | `X:(0,20)` |
| 2 | `T1(10) W(X)` | `X:(0,20)` | **ABORT** *(10<20)* | **IGNORE** *(obsolete!)* | `X:(0,20)` |
| 3 | `T3(30) R(X)` | `X:(0,20)` | **ACCEPT** | **ACCEPT** | `X:(30,20)` |
| 4 | `T1(10) W(Y)` | `Y:(0,0)` | **ACCEPT** | **ACCEPT** | `Y:(0,10)` |
| 5 | `T2(20) R(Y)` | `Y:(0,10)` | **ACCEPT** | **ACCEPT** | `Y:(20,10)` |
| 6 | `T1(10) W(X)` | `X:(30,20)` | **ABORT** *(10<30!)* | **ABORT** *(10<30 — cannot ignore!)* | `X:(30,20)` |
| 7 | `T2(20) W(Y)` | `Y:(20,10)` | **ACCEPT** | **ACCEPT** | `Y:(20,20)` |
| 8 | `T1(10) R(X)` | `X:(30,20)` | **ABORT** *(10<20)* | **ABORT** *(10<20)* | `X:(30,20)` |

- **Trade-offs:** **Deadlock-free** (no waiting!), **but** suffers repeated restarts (**starvation** risk for long transactions). Basic TO enforces **conflict serializability** in timestamp order (but is **NOT automatically recoverable** — add commit-wait or use **Strict TO** which delays conflicting ops on uncommitted writes!). Thomas Write Rule admits **view-serializable** schedules that fail CSR.

**Verified PYQs:** `[Verified PYQ: 2024–25 BCS501, Q2(e) — 7m]`, `[Verified PYQ: 2023–24 KCS501, Q7(a–b) — 10m]`.

---

## 5. Validation-based (Optimistic Concurrency Control) protocol

Every transaction executes through **three phases**: (1) **Read** (compute in private local workspace), (2) **Validation** (check read/write sets against overlapping predecessors), (3) **Write** (apply local updates to DB if valid; else discard & restart).

```mermaid
flowchart LR
    accTitle: Optimistic concurrency control three phases
    accDescr: Transactions execute Read and compute in a private workspace, enter Validation to test read/write set intersections, and either publish updates in Write phase or abort and restart.
    R["1. Read Phase<br/>(private workspace)"] --> V{"2. Validation Phase<br/>(set intersection tests)"}
    V -->|PASS| W["3. Write Phase<br/>(publish & commit)"]
    V -->|FAIL| A["Abort & Restart"]
```

Timestamps: $S_i$ (start), $V_i$ (validation — also defines serial order!), $F_i$ (finish). For every **earlier** $T_i$ with $V_i < V_j$, **at least one** condition must hold:

1. **$F_i < S_j$:** `T_i` finished completely *before* `T_j` even started → **PASS**.
2. **$S_j < F_i < V_j$ AND $WS_i \cap RS_j = \varnothing$:** `T_i` finished before `T_j` validated, and wrote nothing `T_j` read → **PASS**.
3. *(If write phases overlap, $V_j < F_i$):* **$WS_i \cap (RS_j \cup WS_j) = \varnothing$** → **PASS**. *(Not needed if validation+write run as one atomic critical section.)*

**Four worked validation cases (`T1` has `WS_1 = {A, B}`, `T2` validates after `T1`):**

| Case | Timing | `RS_2` / `WS_2` | Intersection Check | Verdict |
| --- | --- | --- | --- | --- |
| **1. Disjoint** | `F1=5 < S2=6` | Any | Condition 1 holds! | **PASS** |
| **2. Overlap, no conflict** | `S2=2 < F1=6 < V2=8` | `RS2 = {C, D}` | `{A,B} ∩ {C,D} = ∅` | **PASS** |
| **3. Overlap, conflict** | `S2=2 < F1=6 < V2=8` | `RS2 = {B, D}` | `{A,B} ∩ {B,D} = {B} ≠ ∅` | **FAIL (abort T2!)** |
| **4. Overlapping writes** | `V2=7 < F1=9` | `RS2={C}, WS2={B}` | `{A,B} ∩ {C,B} = {B} ≠ ∅` | **FAIL (abort T2!)** |

**Verified PYQs:** `[Verified PYQ: 2025–26 BCS501, Q2(e) — 7m]`, `[Verified PYQ: 2024–25 BCS501, Q7(a) — 7m]`, `[Verified PYQ: 2023–24 KCS501, Q7(a) — 10m]` (*OCC vs. 2PC*).

---

## 6. Multiple granularity locking (MGL)

Coarse locks (whole table) have low overhead but crush concurrency. Fine locks (row-level) maximize concurrency but create huge lock-table overhead. **Multiple Granularity Locking** organizes resources into a tree (`Database → Table → Page → Row`) and adds **three intention locks** so the lock manager checks ancestor nodes in $O(1)$ without scanning thousands of child row locks:

- **`IS` (Intention-Shared):** Will request `S` lock on descendant(s).
- **`IX` (Intention-Exclusive):** Will request `X` (or `S`) lock on descendant(s).
- **`SIX` (Shared + Intention-Exclusive):** Holds `S` on entire current node **AND** plans `X` on selected descendant(s) *(e.g., scan whole table, update a few rows!)*.

### Verified 5×5 compatibility matrix

| Held \ Requested | `IS` | `IX` | `S` | `SIX` | `X` |
| --- | :---: | :---: | :---: | :---: | :---: |
| **`IS`** | ✓ | ✓ | ✓ | ✓ | × |
| **`IX`** | ✓ | ✓ | × | × | × |
| **`S`** | ✓ | × | ✓ | × | × |
| **`SIX`** | ✓ | × | × | × | × |
| **`X`** | × | × | × | × | × |

**Rules:** Acquire **top-down (root → leaf)**; release **bottom-up (leaf → root)**. To lock a node in `S`/`IS`, hold `IS` or `IX` on parent. To lock a node in `X`/`IX`/`SIX`, hold `IX` or `SIX` on parent. *(MGL alone doesn't prevent deadlock — pair with 2PL!)*

```mermaid
flowchart TB
    accTitle: Multiple granularity locking hierarchy with intention locks
    accDescr: T1 and T2 both hold IX on Database, Student table, and Page so they can concurrently lock distinct rows 7 and 8 exclusively.
    DB["Database · IX (T1, T2)"] --> TB["Student Table · IX (T1, T2)"]
    TB --> PG["Page 4 · IX (T1, T2)"]
    PG --> R7["Row 7 · X (T1)"]
    PG --> R8["Row 8 · X (T2)"]
```

- *Concurrent row updates:* `T1` and `T2` share `IX` on ancestors and lock distinct rows (`✓`).
- *Table-wide reader:* `T3` requests `S(Student)` → **conflicts with `IX(Student)` → `T3` waits!**
- *Lock escalation (implementation optimization):* When one transaction accumulates thousands of row locks, the DBMS may upgrade them into a single table lock to save RAM (reduces concurrency).

**Verified PYQ:** `[Verified PYQ: 2024–25 BCS501, Q1(g) — 2m]` (*Define multiple granularity*).

---

## 7. Multiversion schemes (MVTO, MVCC, MV2PL & Snapshot Isolation)

Instead of overwriting values in place, **multiversion schemes** keep historical versions $X_0, X_1, X_2, \dots$ so **readers do not block writers and writers do not block readers**. *(Note: MVCC still uses row locks for concurrent writers — it does **NOT** eliminate all locking or anomalies!)*

### 7.1 Multiversion Timestamp Ordering (MVTO)

Each version $X_k$ stores `(value, WTS(X_k), RTS(X_k))`. For arriving transaction timestamp **`t`**:
- Find the version with largest write timestamp $\le t$:
  $$W_{TS}(X_k) = \max\big\{ W_{TS}(X_\ell) \mid W_{TS}(X_\ell) \le t \big\}$$
- **`read(X)`:** Always succeeds! Read $X_k$ and set `RTS(X_k) = max(RTS(X_k), t)`.
- **`write(X)`:**
  - If `t < RTS(X_k)` → **ABORT** *(would invalidate a newer reader that already chose $X_k$!)*.
  - Else if `t == WTS(X_k)` → overwrite own version $X_k$.
  - Else → create a **new version** `(val, WTS = t, RTS = t)`.

**Python-verified trace** *(existing versions: `v0: (W=0, R=0)` and `v20: (W=20, R=20)`)*:

| Operation | Chosen Version (`max W ≤ t`) | Decision | Resulting Version Chain |
| --- | --- | --- | --- |
| `R(10)` | `v0 (W=0, R=0)` | Read `v0`, raise `R(v0) := 10` | `v0(0,10) → v20(20,20)` |
| `W(8)` | `v0 (W=0, R=10)` | **`8 < 10` → ABORT!** | unchanged |
| `W(15)` | `v0 (W=0, R=10)` | `15 ≥ 10` → **CREATE `v15(15,15)`** | `v0(0,10) → v15(15,15) → v20(20,20)` |
| `R(25)` | `v20 (W=20, R=20)` | Read `v20`, raise `R(v20) := 25` | `... → v20(20,25)` |
| `W(20)` | `v20 (W=20, R=25)` | **`20 < 25` → ABORT!** | unchanged |

```mermaid
flowchart LR
    accTitle: MVTO version chain selection
    accDescr: Versions 0, 15, and 20 sit in timestamp order. Reader t=10 selects Version 0 while Reader t=25 selects Version 20 without blocking writers.
    V0["v0 (W=0, R=10)"] --> V15["v15 (W=15, R=15)"] --> V20["v20 (W=20, R=25)"]
    R10["Reader t=10"] -.->|selects| V0
    R25["Reader t=25"] -.->|selects| V20
```

- **MV2PL:** Read-only transactions read consistent committed snapshots lock-free; update transactions use Rigorous 2PL on current versions.

### 7.2 Snapshot Isolation & Write Skew (`SI ≠ Serializable!`)

Under **Snapshot Isolation (SI)**, each transaction reads from a consistent snapshot taken at start time; two writers touching the *same* row trigger a **first-committer-wins** abort. **However**, two doctors can both see *"2 doctors on call"* in their snapshot: `T1` sets `Dr.A = off`, `T2` sets `Dr.B = off` — disjoint rows, so **both commit** → **`0` doctors on call!** That is **Write Skew** — proving SI alone is **not** fully serializable!

**Verified PYQs:** `[Verified PYQ: 2024–25 BCS501, Q7(a) — 7m]`, `[Verified PYQ: 2023–24 KCS501, Q7(b) — 10m]`.

---

## 8. SQL transaction isolation levels & engine behavior

**Standard SQL 4-level anomaly matrix:**

| Isolation Level | Dirty Read | Non-Repeatable Read | Phantom Read |
| --- | :---: | :---: | :---: |
| **`READ UNCOMMITTED`** | Possible | Possible | Possible |
| **`READ COMMITTED`** | Prevented | Possible | Possible |
| **`REPEATABLE READ`** | Prevented | Prevented | Possible *(in SQL standard)* |
| **`SERIALIZABLE`** | Prevented | Prevented | Prevented |

**Real-world engine differences *(never assume identical implementations!)*:**
- **MySQL 8.4 (InnoDB):** Default is **`REPEATABLE READ`**. Ordinary `SELECT` uses **consistent nonlocking MVCC snapshots**; locking reads (`FOR UPDATE`) and writes use **record locks, gap locks, and next-key locks** (which also prevent most phantoms!). Under **`SERIALIZABLE`** with `autocommit = 0`, InnoDB converts plain `SELECT` into `SELECT ... FOR SHARE`.
- **PostgreSQL:** Default is **`READ COMMITTED`** (MVCC). `REPEATABLE READ` actually implements Snapshot Isolation (no phantoms, **write skew still possible**!). **`SERIALIZABLE`** uses **Serializable Snapshot Isolation (SSI)** — detects dangerous rw-antidependency cycles and aborts one tx with serialization failure (`40001`).
- **Oracle:** Default is **`READ COMMITTED`** (statement-level undo read consistency). Oracle does **not** offer `READ UNCOMMITTED` or `REPEATABLE READ`; its `SERIALIZABLE` uses transaction-level snapshot + raises **`ORA-08177`** on write-write conflicts.

---

## 9. Recovery with concurrent transactions

With interleaved execution, one shared log mixes records from active, committed, and aborted transactions. **Strict 2PL** prevents dirty reads/writes, making recovery clean and avoiding cascading rollbacks.

**Worked 3-transaction concurrent crash trace** *(Immediate Update, Steal/No-Force, WAL; initial **`A=100, B=50, C=200`**)*:

```text
<START T1>
<T1, A, 100, 120>
<START T2>
<T2, B, 50, 80>
<CHECKPOINT {T1, T2}>
<COMMIT T1>
<START T3>
<T3, C, 200, 250>
<T2, A, 120, 140>         <-- T2 overwrites A after T1 committed!
<CRASH>
```
1. **Classify transactions:** **Winner (committed):** `{T1}`. **Losers (uncommitted):** `{T2, T3}`.
2. **REDO forward** *(winners, after checkpoint/relevant records)*: `A := 120` (for `T1`).
3. **UNDO backward** *(losers, reverse log order!)*:
   - Undo `<T2, A, 120, 140>` → **`A := 120`** *(restores `T1`'s committed value!)*.
   - Undo `<T3, C, 200, 250>` → **`C := 200`**.
   - Undo `<T2, B, 50, 80>` → **`B := 50`**.
4. **Final recovered state:** **`A = 120, B = 50, C = 200`**.

**Verified PYQ:** `[Verified PYQ: 2025–26 BCS501, Q7(a) — 7m]` (*Concurrent recovery complexities & checkpoints*).

---

## 10. Oracle Database case study

*(Explicit syllabus topic. Architecture & SQL examples **manually reviewed against official Oracle Database 23ai documentation — NOT locally executed**, as no Oracle instance is installed.)*

### 10.1 Oracle instance vs. database architecture

- **Oracle Database:** The persistent **physical files** on disk (**Data files**, **Control files** recording structure, **Online Redo Log files** recording changes).
- **Oracle Instance:** The **RAM + background processes** managing those files (one database can even have multiple instances in RAC!).
  - **SGA (System Global Area — shared):** *Buffer Cache* (cached data blocks), *Shared Pool* (parsed SQL/data dictionary), *Redo Log Buffer*.
  - **PGA (Program Global Area — per-session private):** Sorting, hash joins, cursor state.
  - **Key background processes** *(responsibilities/threads vary by Oracle version & configuration)*:
    - **`DBWn`** (Database Writer): writes dirty blocks asynchronously from Buffer Cache to Data files.
    - **`LGWR`** (Log Writer): flushes Redo Log Buffer to Online Redo Logs (at `COMMIT`, every 3s, 1/3 full).
    - **`CKPT`** (Checkpoint): signals `DBWn` and stamps checkpoint SCN in control/data file headers.
    - **`SMON`** (System Monitor): performs automatic **instance recovery** on restart after a crash.

```mermaid
flowchart TB
    accTitle: Oracle instance and database architecture
    accDescr: SGA holds Buffer Cache, Shared Pool, and Redo Log Buffer. Background processes DBWn, LGWR, CKPT, and SMON manage Data files, Control files, and Online Redo Log files.
    subgraph INST["Oracle Instance (Memory + Processes)"]
        SGA["SGA (Shared)<br/>Buffer Cache · Shared Pool · Redo Buffer"]
        PGA["PGA (Per Session)"]
        BG["DBWn · LGWR · CKPT · SMON"]
        SGA --- BG
    end
    subgraph DBF["Oracle Database (Persistent Disk Files)"]
        DATA[("Data Files<br/>(incl. Undo tablespace)")]
        CTL[("Control Files")]
        REDO[("Online Redo Logs")]
    end
    BG -->|"DBWn"| DATA
    BG -->|"CKPT"| CTL
    BG -->|"LGWR"| REDO
```

### 10.2 Logical storage hierarchy & Undo vs. Redo vs. SCN

- **Storage hierarchy (top → bottom):** `Tablespace → Segment (table/index) → Extent (contiguous blocks) → Data Block (smallest I/O unit)`.
- **Undo vs. Redo (NOT the same!):**
  - **Undo data** (stored in undo tablespace): stores **before-images** to **roll back** uncommitted work AND reconstruct older block versions for **multiversion read consistency**!
  - **Redo data** (online redo log): stores **change vectors** to **roll forward (REDO)** committed changes after instance crash!
- **SCN (System Change Number):** Monotonically increasing logical clock timestamping every commit/snapshot.

### 10.3 Practical Oracle SQL transaction & read-consistency example

```sql
-- Oracle SQL (manually reviewed against Oracle 23ai docs — NOT locally executed)
-- Session A: DML starts transaction automatically (no explicit BEGIN required!)
UPDATE accounts SET balance = 120 WHERE acct_id = 1;  -- holds row X-lock until commit/rollback
SAVEPOINT sp_after_update;
UPDATE accounts SET balance = 999 WHERE acct_id = 2;
ROLLBACK TO sp_after_update;                          -- keeps acct_id=1 update, reverts acct_id=2
COMMIT;                                               -- LGWR flushes redo; releases locks

-- Session B (Read Committed default) while Session A holds uncommitted update on acct_id=1:
-- Ordinary SELECT sees 100 (reconstructed via UNDO — zero read lock!).
-- Explicit locking read waits until Session A commits/rolls back:
SELECT balance FROM accounts WHERE acct_id = 1 FOR UPDATE;
```

---

## End-of-Unit Revision & Exam Preparation

### Quick revision
- **2PL:** Growing (acquire/upgrade) → Shrinking (release/downgrade). **Strict** holds `X` to commit; **Rigorous** holds `S+X` to commit; **Conservative** preclaims all (deadlock-free).
- **Wait-Die** (older waits, younger dies); **Wound-Wait** (older wounds younger, younger waits). Keep original TS!
- **TO:** Read checks `t < WTS`. Write checks `t < RTS` first (both abort), then `t < WTS` (BTO aborts; Thomas ignores).
- **OCC:** Read → Validate (`WS_i ∩ RS_j = ∅`) → Write/Restart.
- **MGL:** `IS, IX, SIX, S, X` top-down acquire, bottom-up release.
- **MVTO:** Pick largest `WTS ≤ t`; abort write if `t < RTS`.
- **Oracle:** **Undo** = rollback + read consistency; **Redo** = crash recovery (`LGWR`, `DBWn`, `CKPT`, `SMON`).

### Key Unit V comparisons
- Shared vs. Exclusive *(§2.1)* · Basic vs. Conservative vs. Strict vs. Rigorous 2PL *(§2.3)* · Wait-Die vs. Wound-Wait *(§3.1)* · Locking vs. Timestamp Ordering *(§1, §4.2)* · Basic TO vs. Thomas Write Rule *(§4.1)* · Pessimistic vs. Optimistic *(§1, §5)* · Fine vs. Coarse Granularity & `IS/IX/SIX` *(§6)* · Single-version vs. MVCC *(§7)* · Snapshot Isolation vs. Serializability *(§7.2)* · `2PL` vs. `2PC` *(Unit IV §7.2 vs. Unit V §2.3)* · Oracle Undo vs. Redo *(§10.2)*.

### Two-mark questions
1. **[Verified PYQ: 2025–26, Q1(g)]** Define Shared lock.
2. **[Verified PYQ: 2023–24 KCS501, Q1(j)]** Define Exclusive lock.
3. **[Verified PYQ: 2024–25, Q1(g)]** Define multiple granularity.
4. **[Practice]** Distinguish Strict 2PL from Rigorous 2PL in one sentence.

### Seven-mark questions
1. **[Verified PYQ: 2025–26, Q7(b)]** Describe major concurrency problems with examples and the role of locks.
2. **[Verified PYQ: 2024–25, Q2(e)]** Discuss concurrency control and explain timestamp-based ordering.
3. **[Verified PYQ: 2025–26, Q2(e)]** Explain the Validation-Based (OCC) protocol.
4. **[Verified PYQ: 2024–25, Q7(a) / 2023–24, Q7(b)]** Explain multiversion schemes and validation/timestamp protocols.
5. **[Verified PYQ: 2023–24 KCS501, Q2(e)]** Explain the graph-based (tree) locking protocol with its guarantees.
6. **[Practice]** Describe Oracle Database architecture (SGA, PGA, DBWn, LGWR, CKPT, SMON, Undo vs. Redo).

### Independent practice (Levels 1–3)
- **Level 1:** Using Wait-Die and Wound-Wait, `T1 (TS=5)` holds `X(A)` and `T2 (TS=15)` requests `A`. What happens under each protocol?
- **Level 2:** Initial `X:(RTS=15, WTS=10)`. Transaction `T` with `TS = 12` executes `write(X)`. What happens under **Basic TO**, AND under **Thomas Write Rule**?
- **Level 3:** `T1` (`S=1, V=5, F=8, WS={P, Q}`) and `T2` (`S=3, V=10, RS={R, P}`). Check if `T2` passes Validation-Based (OCC) protocol.

> [!tip]- Check your answers
> - **Level 1:** `T2` is younger (`15 > 5`). Under **Wait-Die:** `T2` **dies (aborts)**. Under **Wound-Wait:** `T2` **waits**.
> - **Level 2:** Check #1: Is `TS < RTS(X)`? `12 < 15` is **TRUE!** **BOTH Basic TO AND Thomas Write Rule ABORT `T`!** *(Thomas only ignores when `TS ≥ RTS` AND `TS < WTS`!)*
> - **Level 3:** `S2 = 3 < F1 = 8 < V2 = 10` (Condition 2 applies). Compute `WS_1 ∩ RS_2 = {P, Q} ∩ {R, P} = {P} ≠ ∅` → **FAIL! `T2` aborts and restarts.**

### Common misconceptions
- *"Basic 2PL prevents deadlocks."* → False; Basic/Strict/Rigorous 2PL can deadlock (only Conservative 2PL preclaims all locks).
- *"Wait-Die and Wound-Wait reverse which one aborts."* → Double check: Wait-**Die** lets *younger* die; **Wound**-Wait lets *older* wound younger!
- *"Thomas Write Rule ignores every invalid write."* → False; it **still aborts** when `TS < RTS(X)`.
- *"MVCC eliminates all locking and anomalies."* → False; writers lock rows, and Snapshot Isolation still suffers **Write Skew**.
- *"Oracle Undo and Redo do the same job."* → False; Undo = rollback & read consistency; Redo = crash roll-forward.

### Active recall prompts
1. Reproduce the 5×5 MGL intention lock matrix (`IS, IX, S, SIX, X`) from memory.
2. State all 3 OCC validation timing cases and their exact set-intersection rules.
3. Explain why `DBWn` and `LGWR` exist separately in Oracle.

### Self-assessment checklist
- [ ] I can compare all 4 variants of 2PL and the tree locking protocol cleanly.
- [ ] I can trace Wait-Die, Wound-Wait, Basic TO, Thomas Write Rule, and OCC accurately.
- [ ] I can fill the 5×5 MGL matrix and trace MVTO version selection & Write Skew.
- [ ] I can compare SQL isolation levels across MySQL 8.4, PostgreSQL, and Oracle.
- [ ] I can draw Oracle's SGA/PGA/background-process architecture and distinguish Undo from Redo.
