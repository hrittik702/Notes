---
type: unit
course: Design and Analysis of Algorithms
course_code: BCS503
credits: 4
unit: 2
priority: Very high
status: active
tags:
  - daa
  - bcs503
  - unit-2
aliases:
  - DAA Unit II
  - BCS503 Unit II
---

# Unit II — Advanced Data Structures

**Preparation priority: Very high (20% emphasis).** This unit moves from basic Binary Search Trees to **self-balancing trees, disk-friendly multiway trees, mergeable priority queues, prefix trees and randomized search lists**. Every Red-Black Tree and B-Tree trace below is verified invariant-by-invariant, and the Trie implementation is written in **Standard C (C11)**.

---

## Part A — Tree Fundamentals and Rotations

### 1. Concise BST revision, AVL note and persistent data structures

- **Tree terminology:** **Root** (top node, no parent), **parent/child**, **leaf** (no children), **depth** (edges from root down to node), **height** (longest downward path from node to a leaf; empty = $-1$, leaf = $0$).
- **Binary Search Tree (BST):** For every node $x$, all keys in `left(x)` $< x.\text{key} <$ all keys in `right(x)`.
  - Traversals: **In-order** (sorted output), **Pre-order** (root first), **Post-order** (root last).
  - Deletion has 3 cases: leaf (remove), 1 child (bypass), 2 children (replace with in-order successor/predecessor, then delete that node).
  - **Problem:** Inserting sorted keys produces a **skewed chain** of height $n-1 \implies$ Search/Insert/Delete degrade from $O(\log n)$ to **$O(n)$**!
- **AVL Tree (concise comparison):** Strictly balances every node so $|\text{height}(L) - \text{height}(R)| \le 1$. Guarantees slightly tighter height ($\approx 1.44\log_2 n$) than Red-Black Trees ($\le 2\log_2(n+1)$), so searches are marginally faster, at the cost of more rotations on updates.
- **Persistent Data Structure (`PYQ: 2025–26, Q1(d) — 2 marks`):** A data structure that **preserves previous versions** of itself whenever modified (via path copying instead of mutating nodes in place). *Partially persistent*: old versions read-only, latest modifiable; *fully persistent*: any version modifiable.

### 2. Left and right rotations

Rotations restructure parent-child links in **$O(1)$ time** while **preserving the BST in-order sequence** $(\alpha, x, \beta, y, \gamma)$:

```mermaid
flowchart LR
    accTitle: Left and right BST rotations
    accDescr: Left rotation at x lifts right child y above x and moves y's left subtree beta to x's right. Right rotation at y reverses the transformation while preserving in-order sequence alpha, x, beta, y, gamma.
    subgraph L["Before Left-Rotate(x) / After Right-Rotate(y)"]
        X1["x"] --> A1["alpha"]
        X1 --> Y1["y"]
        Y1 --> B1["beta"]
        Y1 --> C1["gamma"]
    end
    subgraph R["After Left-Rotate(x) / Before Right-Rotate(y)"]
        Y2["y"] --> X2["x"]
        Y2 --> C2["gamma"]
        X2 --> A2["alpha"]
        X2 --> B2["beta"]
    end
    L -->|"Left-Rotate(x)"| R
    R -->|"Right-Rotate(y)"| L
```

---

## Part B — Red-Black Trees

### 3. Red-Black Tree properties and black height

A **Red-Black Tree (RBT)** is a self-balancing BST where each node carries a color bit (**Red `(R)`** or **Black `(B)`**) and missing child pointers point to shared black sentinel **NIL** leaves. *(Both text labels `(R)`/`(B)` and visual styling are used below.)*

**Five Red-Black properties (CLRS):**
1. Every node is either **Red `(R)`** or **Black `(B)`**.
2. The **root** is **Black `(B)`**.
3. Every leaf (**NIL**) is **Black `(B)`**.
4. **No red–red violation:** If a node is Red, both of its children are **Black** (equivalently, no red node has a red parent).
5. **Equal black-height:** Every simple path from any node $x$ down to a descendant NIL leaf contains the **same number of Black nodes**, called the **black height $bh(x)$** (excluding $x$ itself, counting NIL as Black).

**Black-height exam question (`PYQ: 2025–26, Q1(f) — 2 marks`).** If a Red-Black Tree has **black height $bh = 3$** at the root (CLRS convention: excluding root, counting NIL leaf), every root-to-NIL path contains **$3$ black nodes below the root**, or **$4$ black nodes counting the black root** *(state explicitly whether NIL and root are counted in your exam answer!)*.

**Height bound proof:** By induction, a subtree rooted at $x$ contains at least $2^{bh(x)} - 1$ internal nodes. Since at most half the nodes on any root-to-NIL path can be red (Property 4), $bh(\text{root}) \ge h/2$. Therefore:
$$n \ge 2^{h/2} - 1 \implies \mathbf{h \le 2\log_2(n + 1) = O(\log n)}.$$

### 4. Red-Black insertion fix-up (all cases + complete trace)

Insert node `z` using standard BST insertion and color **`z` Red `(R)`** (preserves Property 5 immediately; may violate Property 2 if root, or Property 4 if `parent(z)` is Red). Let `p = parent(z)`, `g = grandparent(z)`, `u = uncle(z)` (sibling of `p`).

**Fix-up cases (while `p` is Red; symmetric when `p` is right child of `g`):**
- **Case 0 (`p` is Black):** Done! No violation.
- **Case 1 (Uncle `u` is Red):** **Recolor** `p` and `u` to **Black**, `g` to **Red**, then move `z = g` upward and repeat. *(No rotation!)*
- **Case 2 (Uncle `u` is Black, Triangle — `z` is *inner* child, e.g. `g→L→p→R→z`):** Rotate at `p` to convert triangle into a straight line, setting `z = p`, then fall directly into Case 3.
- **Case 3 (Uncle `u` is Black, Line — `z` is *outer* child, e.g. `g→L→p→L→z`):** **Recolor** `p` to **Black**, `g` to **Red**, and **rotate at `g`** (right rotation if left-left). Terminates immediately!
- Always force **`root.color = BLACK`** at the end.

```mermaid
flowchart LR
    accTitle: Red-Black Tree Case 2 and Case 3 insertion fix-up
    accDescr: When uncle u is black and z forms a triangle g-left-p-right-z, left-rotate at p produces a line, then recolor p black and g red and right-rotate at g.
    subgraph C2["Case 2: Triangle (u = B)"]
        G1["g(B)"] --> P1["p(R)"]
        G1 --> U1["u(B)"]
        P1 --> Z1["z(R)"]
    end
    subgraph C3["Case 3: Line (u = B)"]
        G2["g(B)"] --> Z2["z(R)"]
        G2 --> U2["u(B)"]
        Z2 --> P2["p(R)"]
    end
    subgraph FIN["Fixed (balanced)"]
        Z3["z(B)"] --> P3["p(R)"]
        Z3 --> G3["g(R)"]
        G3 --> U3["u(B)"]
    end
    C2 -->|"Left-Rotate(p)"| C3
    C3 -->|"Recolor + Right-Rotate(g)"| FIN
```

**Complete verified insertion sequence (`KCS503 2023–24, Q4(a)`): `61, 58, 51, 32, 39, 29`**

| Step | Insert | Fix-up triggered | Resulting tree (parent → `[left, right]`) | `bh` (incl. NIL) |
| :-: | :-: | --- | --- | :-: |
| 1 | `61` | Root colored Black | `61(B)` | 2 |
| 2 | `58` | Parent `61(B)` → OK | `61(B)[58(R), NIL]` | 2 |
| 3 | `51` | `u=NIL(B)`, Line → **Case 3: RR(61)** + recolor | `58(B)[51(R), 61(R)]` | 2 |
| 4 | `32` | `u=61(R)` → **Case 1: recolor** `51,61→B`, `58→R→B` | `58(B)[51(B)[32(R), NIL], 61(B)]` | 3 |
| 5 | `39` | `u=NIL(B)`, Triangle → **Case 2: LR(32)**, **Case 3: RR(51)** | `58(B)[39(B)[32(R), 51(R)], 61(B)]` | 3 |
| 6 | `29` | `u=51(R)` → **Case 1: recolor** `32,51→B`, `39→R` | `58(B)[39(R)[32(B)[29(R), NIL], 51(B)], 61(B)]` | 3 |

```mermaid
flowchart TD
    accTitle: Final Red-Black Tree after inserting 61, 58, 51, 32, 39, 29
    accDescr: Root 58(B) has left child 39(R) and right child 61(B). 39(R) has children 32(B) and 51(B). 32(B) has left child 29(R). Every root-to-NIL path has 3 black nodes including NIL.
    N58["58 (B)"] --> N39["39 (R)"]
    N58 --> N61["61 (B)"]
    N39 --> N32["32 (B)"]
    N39 --> N51["51 (B)"]
    N32 --> N29["29 (R)"]
```

### 5. Red-Black deletion (double-black intuition)

Standard BST deletion removes a node `y` (either the target or its in-order successor) and splices in its single child `x`.
- If **`y` was Red**, removing it changes **no black height** → done!
- If **`y` was Black**, every path through `x` is now **short by 1 black node**. Think of `x` as carrying an extra **"double-black" (DB)** weight that must be discharged or pushed up to the root.

**Four fix-up cases** (when DB node `x` is left child of `p`, sibling is `s = right(p)`; symmetric otherwise):
1. **Case 1 (`s` is Red):** Recolor `s→B`, `p→R`, `Left-Rotate(p)`. Now `x` has a **Black** sibling → falls into Case 2, 3, or 4.
2. **Case 2 (`s` is Black, both children of `s` are Black):** Recolor `s→R`, push DB up to `p` (`x = p`). If `p` was Red, turn `p→B` and terminate!
3. **Case 3 (`s` is Black, near child Red, far child Black):** Recolor `near→B`, `s→R`, `Right-Rotate(s)`. Converts to Case 4.
4. **Case 4 (`s` is Black, far child Red):** Set `s.color = p.color`, `p→B`, `far→B`, `Left-Rotate(p)`. **DB eliminated — terminates!**

**Worked deletion example:** From the final tree above `58(B)[39(R)[32(B)[29(R), NIL], 51(B)], 61(B)]`, delete **`61(B)`**:
- `x = NIL` replaces `61(B)` → `x` is **DB** (right child of `58(B)`), sibling is `s = 39(R)`.
- **Case 1 (red sibling `39(R)`):** Recolor `39→B`, `58→R`, `Right-Rotate(58)` → `39(B)[32(B)[29(R), NIL], 58(R)[51(B), DB]]`. Now sibling of `DB` is `51(B)` (both children NIL Black).
- **Case 2 (`51(B)` with black children):** Recolor `51→R`, push DB up to `58(R)`. Since `58` is Red, absorb DB by coloring `58→B`!
- **Final valid RBT:** `39(B)[32(B)[29(R), NIL], 58(B)[51(R), NIL]]` (check: every path to NIL has 2 black internal + 1 NIL = 3 black nodes; no red–red!).

**Complexities:** Search, Insert, Delete all **$O(\log n)$ worst-case** (Insert $\le 2$ rotations, Delete $\le 3$ rotations!). **Applications:** Linux `epoll`/CFS scheduler, C++ `std::map`/`std::set`, Java `TreeMap`/`TreeSet`.

---

## Part C — B-Trees

### 6. Multiway search trees, disk I/O and conventions

Binary trees have huge height when storing millions of database rows on disk — each pointer hop risks a slow **disk block read**. A **B-Tree** is a **fat, balanced multiway search tree** designed so each node fits one disk page (thousands of keys/children), keeping height $O(\log_t n)$ — typically only 3–4 disk reads for billions of keys!

> [!info] Order vs minimum degree convention (always state yours!)
> Textbooks differ on "order $m$". Below we use **CLRS minimum degree $t \ge 2$** because it makes every split/merge condition exact:
> - Every **non-root** node has **at least $t - 1$** and **at most $2t - 1$** keys.
> - Every internal node with $k$ keys has **$k + 1$** children (so non-root internal nodes have $[t, 2t]$ children).
> - Root has at least $1$ key (if tree non-empty) and at most $2t - 1$ keys.
> - **All leaves sit at the exact same depth.**
> - *(Exam mapping: if a problem says "order $m$" meaning max $m$ children, then max keys $= m - 1$ and min non-root children $= \lceil m/2\rceil$, so for even $m$, $t = m/2$.)*

**Height bound:** $h \le \log_t\!\left(\frac{n + 1}{2}\right) = O(\log_t n)$.

### 7. B-Tree search, insertion (splitting) and deletion (borrow/merge)

**Worked B-Tree construction ($t = 2$: min 1 key, max 3 keys per non-root node):**
Insert **`10, 20, 30, 40, 50, 25, 5, 35`** (CLRS proactive splitting: split any full 3-key child **on the way down** before inserting into it):

| Insert | Split action | Resulting B-Tree |
| :-: | --- | --- |
| `10, 20, 30` | None | `[10, 20, 30]` |
| `40` | Root `[10,20,30]` is full! **Root split:** median `20` promoted, new children `[10]` and `[30]` → insert `40` right | `[20]` → `([10], [30, 40])` |
| `50` | None | `[20]` → `([10], [30, 40, 50])` |
| `25` | Right child `[30,40,50]` is full! **Split:** median `40` promoted into root → insert `25` into `[30]` | `[20, 40]` → `([10], [25, 30], [50])` |
| `5` | None | `[20, 40]` → `([5, 10], [25, 30], [50])` |
| `35` | None | `[20, 40]` → `([5, 10], [25, 30, 35], [50])` |

```mermaid
flowchart TD
    accTitle: B-Tree with minimum degree t=2 after inserting 8 keys
    accDescr: Root [20, 40] splits three leaves: [5, 10], [25, 30, 35], and [50]. All leaves are at depth 1 and hold between 1 and 3 keys.
    R["[20 | 40]"] --> L1["[5 | 10]"]
    R --> L2["[25 | 30 | 35]"]
    R --> L3["[50]"]
```

**B-Tree deletion (borrow & merge) — continuing from above ($t = 2$, min 1 key):**
1. **Simple leaf delete:** Delete `35` from `[25, 30, 35]` → leaf stays `[25, 30]` ($\ge 1$ key). Done!
2. **Borrow from sibling (redistribute):** Delete `50` from `[50]`. Leaving it empty would underflow ($< 1$ key)! Left sibling `[25, 30]` has **2 keys ($> 1$)**, so **borrow through parent**: pull separator `40` down into right leaf → `[40]`, push `30` up into parent → `[20, 30]` → `([5, 10], [25], [40])`.
3. **Merge siblings:** Now delete `40` from `[40]`. Left sibling `[25]` has only **1 key** (cannot lend!). **Merge** `[25]` + separator `30` + empty `[]` → **`[25, 30]`**, giving `[20]` → `([5, 10], [25, 30])`. *(If the root becomes empty after a merge, the merged child becomes the new root — shrinking tree height by 1!)*

```mermaid
flowchart LR
    accTitle: B-Tree borrow vs merge during deletion
    accDescr: Borrow moves a key from a rich sibling through the parent separator; merge combines two minimum-key siblings with the parent separator into one node.
    B1["Borrow:<br/>parent [20, 40]<br/>sib [25,30], target []"] --> B2["Result:<br/>parent [20, 30]<br/>sib [25], target [40]"]
    M1["Merge:<br/>parent [20, 30]<br/>sib [25], target []"] --> M2["Result:<br/>parent [20]<br/>merged [25, 30]"]
```

*(If deleting from an **internal** node, replace it with its in-order predecessor/successor from a subtree with $\ge t$ keys, or merge both surrounding children first and delete recursively.)*

**B-Tree vs B+ Tree:**

| Feature | B-Tree | B+ Tree |
| --- | --- | --- |
| Where data records/pointers live | Both internal nodes and leaves | **Leaves only** (internal nodes store routing keys only) |
| Range scans | Requires tree traversal | Fast sequential scan via **linked leaf nodes** |
| Fan-out | Lower | Higher (smaller internal entries → shorter tree) |

**Complexity:** Search, Insert, Delete all **$O(\log_t n)$ disk accesses** ($O(t\log_t n)$ CPU). **PYQ overlap:** `KCS503 2023–24, Q4(b)`.

---

## Part D — Binomial Heaps

### 8. Binomial trees $B_k$ and proofs of all 4 properties

An ordinary binary heap makes `UNION` (merging two heaps) take **$\Theta(n)$**. A **Binomial Heap** supports `UNION` in **$O(\log n)$** by storing a collection of **binomial trees** $B_k$.

**Recursive definition:** $B_0$ is a single node. $B_k$ is formed by linking **two copies of $B_{k-1}$**, making one root the **leftmost child** of the other.

```mermaid
flowchart TD
    accTitle: Binomial trees B0, B1, B2, and B3
    accDescr: B0 has 1 node, B1 links two B0 trees (2 nodes), B2 links two B1 trees (4 nodes), and B3 links two B2 trees (8 nodes) showing recursive structure.
    subgraph B0["B0 (1 node, h=0)"]
        a0((0))
    end
    subgraph B1["B1 (2 nodes, h=1)"]
        b0((0)) --> b1((1))
    end
    subgraph B2["B2 (4 nodes, h=2)"]
        c0((0)) --> c1((1))
        c0 --> c2((2))
        c1 --> c3((3))
    end
    subgraph B3["B3 (8 nodes, h=3)"]
        d0((0)) --> d1((1))
        d0 --> d2((2))
        d0 --> d4((4))
        d1 --> d3((3))
        d1 --> d5((5))
        d2 --> d6((6))
        d3 --> d7((7))
    end
```

**Proofs of all 4 binomial-tree properties (`KCS503 2023–24, Q2(b) — 10 marks`):**
1. **Nodes $= 2^k$:** Base $B_0$: $2^0 = 1$. Inductive step: $B_k$ joins two $B_{k-1}$ trees $\implies 2^{k-1} + 2^{k-1} = 2^k$.
2. **Height $= k$:** Base $B_0$: $0$. Linking one $B_{k-1}$ under the root of another adds 1 edge to the deeper child: $\max(k-1, (k-1)+1) = k$.
3. **Nodes at depth $i$ $= \binom{k}{i}$:** Base $B_0$: $\binom{0}{0}=1$. At depth $i$ in $B_k$, nodes come from depth $i$ of the top $B_{k-1}$ plus depth $i-1$ of the attached $B_{k-1}$: $\binom{k-1}{i} + \binom{k-1}{i-1} = \binom{k}{i}$ (Pascal's identity).
4. **Root degree $= k$ (strictly largest), children left-to-right are $B_{k-1}, B_{k-2}, \dots, B_0$:** Attaching $B_{k-1}$ as the new leftmost child increases root degree from $k-1$ to $k$ and prepends $B_{k-1}$ before $B_{k-2},\dots,B_0$.

### 9. Binomial Heap structure, binary-addition Union and operations

A **Binomial Heap** $H$ is a list of min-heap-ordered binomial trees in **strictly increasing degree order**, with **at most one $B_k$ of each degree $k$**. Because $n$ written in binary uniquely expresses $n$ as a sum of distinct powers of 2, an $n$-node binomial heap contains **at most $\lfloor\log_2 n\rfloor + 1$ trees**! *(Example: $n = 11 = (1011)_2 = 8 + 2 + 1 \implies \{B_0, B_1, B_3\}$.)*

**Union = Binary Addition with Carry!**
1. Merge the two root lists sorted by ascending degree (like aligning bits).
2. Walk the merged list: if two adjacent trees have equal degree $k$ (and no third tree also has degree $k$), **link** them into a single $B_{k+1}$ (smaller root becomes parent — **carry bit!**). If three trees share degree $k$, keep the first and link the last two.

**Worked Union example:** Merge $H_1$ ($n_1 = 5$: $B_0$ root `7`, $B_2$ root `4`) with $H_2$ ($n_2 = 6$: $B_1$ root `2`, $B_2$ root `8`).
- Binary analogy: $5 + 6 = (0101)_2 + (0110)_2 = (1011)_2 = 11$.
- Merged degree list: `[B0(7), B1(2), B2(4), B2(8)]`.
- `B0(7)` unique → keep. `B1(2)` unique → keep.
- Two `B2` trees (`4` and `8`) → link (`4 < 8`, so `8` becomes leftmost child of `4`) → carry **`B3(4)`**.
- **Result ($n = 11$):** **`[B0(7), B1(2), B3(4)]`**!

**Operations & complexities:**
- `find-min`: **$O(\log n)$** by scanning the root list *(or **$O(1)$** if the implementation caches a direct minimum pointer — always state this assumption!)*.
- `union(H1, H2)`: **$O(\log n)$** worst-case.
- `insert(x)`: Wrap `x` in $B_0$ and call `union` → **$O(\log n)$** worst-case ($O(1)$ amortized).
- `extract-min`: Remove min root $B_k$, reverse its children list into a new heap $H'$, call `union` → **$O(\log n)$**.
- `decrease-key`: Lower key and bubble up swapping keys → **$O(\log n)$**.
- `delete`: `decrease-key` to $-\infty$, then `extract-min` → **$O(\log n)$**.

**PYQ:** 2024–25, Q1(d) — 2 marks (properties); Q2(b) — 7 marks (union algorithm + example); Q4(b) — 7 marks (design Binomial Heap for `{7, 2, 4, 17, 1, 11, 6, 8, 15, 10, 20}`: insert each as $B_0$ and union → final $n=11 = 8+2+1$ gives `{B0, B1, B3}`!). *(KCS503 2023–24, Q2(b).)*

---

## Part E — Fibonacci Heaps

### 10. Structure, lazy merging and potential-function intuition

A **Fibonacci Heap** improves upon Binomial Heaps by **being lazy**: `insert` and `union` simply splice roots into a **circular doubly linked root list** in **$O(1)$** without linking equal-degree trees right away. Consolidation is deferred until `extract-min`.

- Each node stores: `key`, `degree`, `parent`, `child` (circular doubly linked child list), and boolean **`mark`** (`true` if it has lost **one** child since becoming a non-root child).
- Heap maintains **`min`** pointer and node count **`n`**.

```mermaid
flowchart LR
    accTitle: Fibonacci Heap circular root list structure
    accDescr: Root list links trees of arbitrary degrees lazily with a direct min pointer to key 3. Marked nodes indicate one previously cut child.
    MP["min pointer"] -.-> N3["3 (deg 1)"]
    N3 <--> N18["18 (deg 2, marked)"]
    N18 <--> N7["7 (deg 0)"]
    N7 <--> N3
    N3 --> C10["10"]
    N18 --> C24["24"]
    N18 --> C39["39"]
```

**Intuitive amortized analysis (Potential Function):**
Think of each root tree and marked node as pre-paid "credit coins" stored in a bank account:
$$\Phi(H) = t(H) + 2\,m(H)$$
where $t(H)$ = number of trees in the root list and $m(H)$ = number of **marked** nodes.
- **Amortized cost** = $\text{actual cost} + \Delta\Phi$.
- `insert` adds 1 tree: actual $O(1)$, $\Delta\Phi = +1 \implies$ amortized **$O(1)$**.
- `union` concatenates two lists: actual $O(1)$, $\Delta\Phi = 0 \implies$ amortized **$O(1)$**.
- **Critical distinction:** Amortized $O(1)$ does **NOT** mean every single call takes $O(1)$! One `extract-min` can take **$O(n)$ worst-case actual time** while paying for all the deferred work with saved coins, yielding **$O(\log n)$ amortized**.

### 11. Consolidation and cascading cuts

1. **`extract-min` + `CONSOLIDATE`:** Remove `min`, promote all its children to the root list, then scan roots using an array `A[0..D(n)]` indexed by degree. Whenever two roots share degree `d`, link the larger key under the smaller key into degree `d+1` and continue until all roots have **distinct degrees**. Update `min` pointer.
2. **`decrease-key(x, k)` + `CASCADING-CUT`:** If lowering `x.key` violates heap order with `parent p`, **cut** `x` out, move `x` to the root list (`x.mark = false`), and run `CASCADING-CUT(p)`:
   - If `p` is not a root and **`p.mark == false`**: set `p.mark = true` and stop! *(It gets one free loss.)*
   - If `p` is not a root and **`p.mark == true`**: **cut `p` too**, move it to the root list, clear `p.mark = false`, and recurse on `parent(p)`. *(Each cascading cut removes 1 marked node, dropping $\Phi$ by 2 to pay for the cut → **$O(1)$ amortized**!)*

```mermaid
flowchart LR
    accTitle: Fibonacci Heap cascading cut
    accDescr: Decreasing key 26 below parent 24 cuts 26 to root list. Because 24 was already marked, 24 is also cut and promoted, stopping at unmarked root 7.
    subgraph BEFORE["Before decrease-key(26 -> 5)"]
        R1["7 (root)"] --> P1["24 (marked)"]
        P1 --> X1["26 -> 5"]
    end
    subgraph AFTER["After Cut & Cascading Cut"]
        R2["7 (root)"]
        P2["24 (unmarked root)"]
        X2["5 (new min root)"]
        R2 <--> P2 <--> X2
    end
    BEFORE -->|"Cut 5, then cascade 24"| AFTER
```

**Theoretical vs practical note:** Fibonacci Heaps give Dijkstra's algorithm $O(E + V\log V)$ theoretical bound, but due to heavy pointer overhead and poor CPU cache locality, **binary heaps or $d$-ary heaps are usually faster in practice**.

**PYQ:** 2025–26, Q2(e) — 7 marks (explain Fibonacci Heap with suitable example). *(KCS503 2023–24, Q1(c).)*

---

## Part F — Tries (Prefix Trees)

### 12. Standard Trie and Compressed Trie

A **Trie** (prefix tree) stores strings character-by-character along edges from a root. Shared prefixes share the same path, and each node carries an **`is_end`** flag marking complete words.

```mermaid
flowchart TD
    accTitle: Trie for cat, car, cart, and dog
    accDescr: Root branches on c and d. c-a splits into t (end: cat) and r (end: car) extending to t (end: cart). d-o-g ends dog.
    R["root"] -->|"c"| C["c"]
    R -->|"d"| D["d"]
    C -->|"a"| CA["ca"]
    CA -->|"t"| CAT["cat *"]
    CA -->|"r"| CAR["car *"]
    CAR -->|"t"| CART["cart *"]
    D -->|"o"| DO["do"]
    DO -->|"g"| DOG["dog *"]
```

*(`*` marks `is_end = true`.)*

- **Operations:** `insert`, `search`, `startsWith` (prefix search for autocomplete), `delete` (clear `is_end`, prune unused leaf path).
- **Complexity:** **$O(L)$** per operation where $L$ is word length — **independent of the number of words $n$!**
- **Memory trade-off:** Fixed 26-pointer arrays per node waste memory on sparse alphabets; hash/child lists save space at slightly higher lookup overhead.
- **Compressed Trie / Radix Tree (`PYQ: 2024–25, Q4(a) — 7 marks`):** Compresses chains of single-child nodes into single multi-character edges! For `DOG, DONE, CAT, CAN, RIGHT, DO, JUG, DAA, CA, CAME`:
  - Branch `DO` (end) splits into `G` (end) and `NE` (end); `D` also branches to `AA` (end).
  - Branch `CA` (end) splits into `T`, `N`, `ME` (all end).
  - Single-branch words collapse to single edges: `RIGHT`, `JUG`!

**Verified Standard C11 implementation (`trie.c`):**

```c
// File: trie.c
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

#define ALPHA 26

typedef struct TrieNode {
    struct TrieNode *child[ALPHA];
    bool is_end;
} TrieNode;

static TrieNode *create_node(void) {
    TrieNode *node = (TrieNode *)calloc(1, sizeof(TrieNode));
    return node;
}

static void trie_insert(TrieNode *root, const char *word) {
    TrieNode *cur = root;
    for (int i = 0; word[i] != '\0'; i++) {
        int idx = word[i] - 'a';
        if (idx < 0 || idx >= ALPHA) continue;
        if (!cur->child[idx]) cur->child[idx] = create_node();
        cur = cur->child[idx];
    }
    cur->is_end = true;
}

static bool trie_search(const TrieNode *root, const char *word) {
    const TrieNode *cur = root;
    for (int i = 0; word[i] != '\0'; i++) {
        int idx = word[i] - 'a';
        if (idx < 0 || idx >= ALPHA || !cur->child[idx]) return false;
        cur = cur->child[idx];
    }
    return cur->is_end;
}

static bool trie_starts_with(const TrieNode *root, const char *prefix) {
    const TrieNode *cur = root;
    for (int i = 0; prefix[i] != '\0'; i++) {
        int idx = prefix[i] - 'a';
        if (idx < 0 || idx >= ALPHA || !cur->child[idx]) return false;
        cur = cur->child[idx];
    }
    return true;
}

static void free_trie(TrieNode *root) {
    if (!root) return;
    for (int i = 0; i < ALPHA; i++) free_trie(root->child[i]);
    free(root);
}

int main(void) {
    TrieNode *root = create_node();
    if (!root) return 1;
    const char *words[] = {"cat", "car", "cart", "dog"};
    for (int i = 0; i < 4; i++) trie_insert(root, words[i]);
    printf("search(car)=%d search(ca)=%d prefix(ca)=%d search(cart)=%d search(bat)=%d\n",
           trie_search(root, "car"), trie_search(root, "ca"),
           trie_starts_with(root, "ca"), trie_search(root, "cart"),
           trie_search(root, "bat"));
    free_trie(root);
    return 0;
}
```

---

## Part G — Skip Lists

### 13. Probabilistic express lanes

A **Skip List** layers sorted singly linked lists into **express lanes** above a base level containing all $n$ keys. When inserting a node, flip a fair coin (probability $p = 1/2$): keep promoting it up one level while heads occur.

```mermaid
flowchart LR
    accTitle: Skip list multi-level search path
    accDescr: Searching for key 19 starts at Level 2 (HEAD to 6 to 19), avoiding scanning Level 0 nodes 3, 7, 9, 12, and 17.
    subgraph L2["Level 2 (express)"]
        H2["HEAD"] --> A2["6"] --> B2["19"] --> N2["NIL"]
    end
    subgraph L1["Level 1"]
        H1["HEAD"] --> A1["6"] --> C1["9"] --> B1["19"] --> N1["NIL"]
    end
    subgraph L0["Level 0 (all keys)"]
        H0["HEAD"] --> D0["3"] --> A0["6"] --> E0["7"] --> C0["9"] --> F0["12"] --> G0["17"] --> B0["19"] --> N0["NIL"]
    end
```

- **Search trace for `19`:** Start top-left `HEAD` at Level 2 → jump right to `6` ($6 < 19$) → jump right to `19` (**found in 2 steps!**). To search for `17`: stop at `6` (next `19 > 17`), drop to Level 1 → move to `9` (next `19 > 17`), drop to Level 0 → `12` → `17`!
- **Insert / Delete:** Search down while recording `update[level]` predecessors at each level, then splice node in/out with coin-flipped tower height.
- **Expected vs worst-case complexity:**
  - Expected height: $\log_{1/p} n = \mathbf{O(\log n)}$ (for $p=1/2$: $\log_2 n$).
  - Expected Search / Insert / Delete: **$O(\log n)$**.
  - **Worst case** (all coin flips unlucky): **$O(n)$**.
  - Expected Space: $n\sum_{i=0}^\infty p^i = \frac{n}{1-p} = \mathbf{O(n)}$ (average $2n$ node-pointers for $p=1/2$).

**Worked PYQ (`2025–26, Q4(a) — 7 marks`).** *With $p = 1/2$ and $100$ nodes at base level, what is the expected number of nodes at the "second level"?*
- **If levels are 1-indexed** (`Level 1` = base with 100 nodes → `Level 2` = next level up): expected nodes $= 100 \times (1/2) = \mathbf{50}$.
- **If levels are 0-indexed** (`Level 0` = base with 100 nodes → `Level 1` = 50 → `Level 2` = two levels up): expected nodes $= 100 \times (1/2)^2 = \mathbf{25}$.
*(Always state your indexing assumption clearly in the exam answer!)*

---

## Part H — Advanced Data Structure Comparison Tables

**Table 1 — Search Structures (ordered & dynamic)**

| Structure | Search | Insert | Delete | Worst Height | Space | Best Use Case |
| --- | :-: | :-: | :-: | :-: | :-: | --- |
| BST (unbalanced) | $O(n)$ worst | $O(n)$ worst | $O(n)$ worst | $n - 1$ | $O(n)$ | Random static teaching |
| AVL Tree | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | $\le 1.44\log_2 n$ | $O(n)$ | Lookup-heavy in-memory |
| Red-Black Tree | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | $\le 2\log_2(n+1)$ | $O(n)$ | Balanced maps/sets, OS schedulers |
| B-Tree (min deg $t$) | $O(\log_t n)$ I/O | $O(\log_t n)$ I/O | $O(\log_t n)$ I/O | $\le \log_t((n+1)/2)$ | $O(n)$ | Databases, filesystems |
| Skip List | $O(\log n)$ exp. | $O(\log n)$ exp. | $O(\log n)$ exp. | $O(n)$ worst | $O(n)$ exp. | Concurrent/simple ordered sets |

**Table 2 — Priority Queues / Mergeable Heaps**

| Heap | `find-min` | `insert` | `extract-min` | `decrease-key` | `union` |
| --- | :-: | :-: | :-: | :-: | :-: |
| Binary Heap | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | $\Theta(n)$ |
| Binomial Heap | $O(\log n)$* | $O(\log n)$ ($O(1)$ am.) | $O(\log n)$ | $O(\log n)$ | **$O(\log n)$** |
| Fibonacci Heap | $O(1)$ | **$O(1)$ am.** | $O(\log n)$ am. | **$O(1)$ am.** | **$O(1)$ am.** |

*(\*$O(1)$ if a cached min pointer is maintained.)*

---

## End-of-Unit Revision and Practice

### Quick revision
RB Trees guarantee $O(\log n)$ via 5 properties + recolor/rotate. B-Trees minimize disk I/O with fat nodes splitting/borrowing/merging around minimum degree $t$. Binomial Heaps mirror binary addition for $O(\log n)$ union. Fibonacci Heaps defer linking + use cascading cuts for $O(1)$ amortized insert/union/decrease-key. Tries search prefixes in $O(L)$. Skip Lists use coin-flip express lanes for $O(\log n)$ expected search.

### Complexity reference
See Tables 1 & 2 above; Trie `insert`/`search`/`prefix` = $O(L)$.

### Algorithm recognition
1. Database table index on SSD minimizing disk page reads → **B-Tree / B+ Tree**.
2. Autocomplete prefix matching over a dictionary → **Trie / Compressed Trie**.
3. Merging two priority queues frequently in $O(\log n)$ worst-case → **Binomial Heap**.

### Important comparisons
- **AVL vs Red-Black**, **B-Tree vs B+ Tree**, **Binary vs Binomial vs Fibonacci Heap**, **Standard Trie vs Compressed Trie**.

### Short-answer questions
1. Define black height and compute black nodes on a root-to-NIL path if $bh = 3$. (`PYQ: 2025–26, Q1(f)`)
2. What is a persistent data structure? (`PYQ: 2025–26, Q1(d)`)
3. State all 4 properties of a binomial tree $B_k$.
4. Why is `decrease-key` $O(1)$ amortized in a Fibonacci Heap?

### Long-answer questions
1. Insert `61, 58, 51, 32, 39, 29` into an empty Red-Black Tree showing every fix-up. (`KCS503 2023–24, Q4(a)`)
2. Write the Binomial Heap union algorithm and merge two heaps of sizes 5 and 6. (`PYQ: 2024–25, Q2(b)`)
3. Explain Fibonacci Heap structure, consolidation and cascading cuts with an example. (`PYQ: 2025–26, Q2(e)`)
4. Insert `DOG, DONE, CAT, CAN, RIGHT, DO, JUG, DAA, CA, CAME` into a Trie and compress it. (`PYQ: 2024–25, Q4(a)`)

### Numerical practice (Levels 1–3)
- **Level 1:** How many trees exist in a Binomial Heap with $n = 25$ nodes, and what are their degrees?
- **Level 2:** Insert `10, 20, 30, 5, 15` into a B-Tree of minimum degree $t = 2$.
- **Level 3:** In a Skip List with $p = 1/4$ and $1024$ base nodes, what is the expected number of nodes one level above the base?

> [!tip]- Check your answers
> - Level 1: $25 = 16 + 8 + 1 = (11001)_2 \implies$ **3 trees**: $B_0, B_3, B_4$.
> - Level 2: `10,20,30` → split on `5` → `[20]([5,10], [30])` → insert `15` → `[20]([5,10,15], [30])`.
> - Level 3: $1024 \times (1/4) = \mathbf{256}$ nodes.

### Verified PYQs
- **2024–25 BCS503:** Q1(d), Q2(b), Q4(a,b).
- **2025–26 BCS503:** Q1(d,f), Q2(e), Q4(a).
- *Supporting overlap (KCS503 2023–24):* Q1(c,d), Q2(b), Q4(a,b).

### Common misconceptions
- Recoloring a black uncle in an RBT without rotating (must rotate!).
- Saying Fibonacci Heap `extract-min` is $O(1)$ worst-case (it is $O(\log n)$ **amortized**, $O(n)$ worst-case!).
- Confusing B-Tree minimum degree $t$ with order $m$ without defining the convention.

### Active recall
1. List all 5 Red-Black Tree properties without looking.
2. Prove $B_k$ has $\binom{k}{i}$ nodes at depth $i$.
3. Sketch the potential function $\Phi(H)$ of a Fibonacci Heap and explain what each term counts.

### Self-assessment checklist
- [ ] Trace Red-Black insertion (Cases 1–3) and deletion (double-black) with valid invariants
- [ ] Perform B-Tree split, borrow, and merge for minimum degree $t$
- [ ] Prove all 4 Binomial Tree properties and perform Binomial Heap union
- [ ] Explain Fibonacci Heap consolidation and cascading cuts
- [ ] Implement a Trie in C and trace Skip List search
