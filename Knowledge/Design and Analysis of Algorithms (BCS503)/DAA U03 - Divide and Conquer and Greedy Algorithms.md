---
type: unit
course: Design and Analysis of Algorithms
course_code: BCS503
credits: 4
unit: 3
priority: Very high
status: active
tags:
  - daa
  - bcs503
  - unit-3
aliases:
  - DAA Unit III
  - BCS503 Unit III
---

# Unit III — Divide and Conquer and Greedy Algorithms

**Preparation priority: Very high (20% emphasis).** This unit contrasts two core design paradigms: **Divide and Conquer** (split into independent subproblems, solve recursively, combine) and **Greedy Methods** (make the locally best irrevocable choice at each step). All code implementations are written in **Standard C (C11)**.

> [!info] Consistent notation
> $n$ = items / points / array length; $V$ = vertices; $E$ = edges; $W$ (or $m$ in exam wording) = knapsack capacity. *(Accuracy note: Bellman–Ford is placed under Unit III in the official AKTU syllabus alongside Dijkstra, but conceptually uses **iterative dynamic-programming edge relaxation**, not a greedy choice.)*

---

## Part A — Divide and Conquer

### 1. Paradigm, Binary Search and sorting perspective

**Three steps of Divide and Conquer:**
1. **Divide:** Split problem of size $n$ into smaller, **independent** subproblems of the same type.
2. **Conquer:** Solve each subproblem recursively (base case when small enough).
3. **Combine:** Merge subproblem solutions into the answer for size $n$.

```mermaid
flowchart LR
    accTitle: Divide and conquer workflow
    accDescr: Split a problem of size n into independent subproblems, solve each recursively down to base cases, and combine their solutions.
    P["Problem (size n)"] --> D["Divide into<br/>independent subproblems"]
    D --> C1["Conquer subproblem 1"]
    D --> C2["Conquer subproblem 2"]
    C1 & C2 --> M["Combine solutions"]
```

*(Contrast with Unit IV DP: if subproblems **overlap** repeatedly, plain D&C wastes exponential time recomputing them!)*

#### Binary Search (baseline vs Linear Search)

- **Linear Search:** Scans sequentially, works on unsorted data, $\Theta(n)$ worst case.
- **Binary Search:** Requires **sorted input**. Compares `target` against `mid = low + (high - low) / 2` *(avoids 32-bit overflow of `(low + high) / 2`)* and discards half the interval every step.
- **Loop invariant (correctness):** If `target` exists in the array, it lies inside `[low, high]`. Each iteration strictly shrinks `high - low`, guaranteeing termination.
- **Common off-by-one bugs:** Using `low < high` instead of `low <= high` (misses 1-element interval), or setting `high = mid` instead of `mid - 1` (infinite loop).
- **Complexity:** $T(n) = T(n/2) + \Theta(1) = \mathbf{\Theta(\log n)}$ worst/avg, $\Theta(1)$ best. Space: $\Theta(1)$ iterative, $\Theta(\log n)$ recursion stack.

**Dry run on `A = [2, 5, 9, 14, 21, 30, 42]`, `target = 21`:**
- `low=0, high=6 → mid=3, A[3]=14 < 21` → `low=4`
- `low=4, high=6 → mid=5, A[5]=30 > 21` → `high=4`
- `low=4, high=4 → mid=4, A[4]=21 == 21` → **return index `4`**!

**Standard C11 implementation (`binary_search.c`):**

```c
// File: binary_search.c
#include <stdio.h>

int binary_search_iter(const int a[], int n, int target) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (a[mid] == target)      return mid;
        else if (a[mid] < target)  low = mid + 1;
        else                       high = mid - 1;
    }
    return -1;
}

int binary_search_rec(const int a[], int low, int high, int target) {
    if (low > high) return -1;
    int mid = low + (high - low) / 2;
    if (a[mid] == target)      return mid;
    else if (a[mid] < target)  return binary_search_rec(a, mid + 1, high, target);
    else                       return binary_search_rec(a, low, mid - 1, target);
}

int main(void) {
    int a[] = {2, 5, 9, 14, 21, 30, 42};
    int n = (int)(sizeof(a) / sizeof(a[0]));
    printf("iter=%d rec=%d miss=%d\n",
           binary_search_iter(a, n, 21),
           binary_search_rec(a, 0, n - 1, 21),
           binary_search_iter(a, n, 17));
    return 0;
}
```

**D&C Sorting recap (see Unit I for full code & traces):**
- **Merge Sort:** Trivial divide (`mid`), heavy combine (`merge` in $\Theta(n)$). Always $T(n)=2T(n/2)+\Theta(n)=\Theta(n\log n)$.
- **Quick Sort:** Heavy divide (`partition` in $\Theta(n)$), trivial combine (none!). Balanced $\Theta(n\log n)$, unbalanced $T(n)=T(n-1)+\Theta(n)=\Theta(n^2)$.

### 2. Matrix Multiplication and Strassen's Algorithm

Multiplying two $n\times n$ matrices classically computes $C_{ij} = \sum_{k=0}^{n-1} A_{ik} B_{kj}$ in **$\Theta(n^3)$**. Splitting into four $(n/2)\times(n/2)$ blocks naively performs **8** recursive multiplications:
$$T(n) = 8T(n/2) + \Theta(n^2) = \Theta(n^{\log_2 8}) = \Theta(n^3) \quad\text{(no improvement!)}.$$

**Strassen's breakthrough:** Compute **only 7** clever recursive products $P_1 \dots P_7$ using extra additions/subtractions ($\Theta(n^2)$):
$$T(n) = 7T(n/2) + \Theta(n^2) \implies \mathbf{\Theta(n^{\log_2 7}) \approx \Theta(n^{2.807})} \quad\text{(Master Case 1)}.$$

For $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ and $B = \begin{pmatrix} e & f \\ g & h \end{pmatrix}$:
$$P_1 = a(f - h), \quad P_2 = (a+b)h, \quad P_3 = (c+d)e, \quad P_4 = d(g-e)$$
$$P_5 = (a+d)(e+h), \quad P_6 = (b-d)(g+h), \quad P_7 = (a-c)(e+f)$$
$$C = \begin{pmatrix} P_5+P_4-P_2+P_6 & P_1+P_2 \\ P_3+P_4 & P_5+P_1-P_3-P_7 \end{pmatrix}$$

**Complete verified $2\times 2$ example:** $A = \begin{pmatrix}1 & 3\\ 7 & 5\end{pmatrix}$, $B = \begin{pmatrix}6 & 8\\ 4 & 2\end{pmatrix}$:
- $P_1 = 1(8-2) = 6$, $P_2 = (1+3)2 = 8$, $P_3 = (7+5)6 = 72$, $P_4 = 5(4-6) = -10$
- $P_5 = (1+5)(6+2) = 48$, $P_6 = (3-5)(4+2) = -12$, $P_7 = (1-7)(6+8) = -84$
- $C_{11} = 48 + (-10) - 8 + (-12) = \mathbf{18}$
- $C_{12} = 6 + 8 = \mathbf{14}$
- $C_{21} = 72 + (-10) = \mathbf{62}$
- $C_{22} = 48 + 6 - 72 - (-84) = \mathbf{66}$
- **Check (classical):** $1\cdot 6+3\cdot 4 = 18$, $1\cdot 8+3\cdot 2 = 14$, $7\cdot 6+5\cdot 4 = 62$, $7\cdot 8+5\cdot 2 = 66$ — exact match!

*(Practical caveats: pad matrices to the next power of 2 when needed; switch to classical loops below a crossover threshold due to Strassen's extra memory, additions, and numerical rounding error.)*

### 3. Convex Hull (Divide and Conquer)

The **convex hull** of a set of 2D points is the smallest convex polygon enclosing all points (like stretching a rubber band around pegs).

- **Orientation test (cross product):** For points $p=(x_1,y_1), q=(x_2,y_2), r=(x_3,y_3)$:
  $$\text{orient}(p,q,r) = (x_2 - x_1)(y_3 - y_1) - (y_2 - y_1)(x_3 - x_1)$$
  $> 0$: counter-clockwise (left turn); $< 0$: clockwise (right turn); $= 0$: collinear. *(Convention: discard duplicates and interior collinear points on straight edges.)*
- **D&C algorithm:**
  1. Sort points by $x$-coordinate (tie-break by $y$): $O(n\log n)$.
  2. Recursively compute the left hull $H_L$ and right hull $H_R$.
  3. **Merge in $O(n)$:** Start at rightmost point of $H_L$ and leftmost point of $H_R$. Walk up alternatingly while segments cut inside either hull to find the **upper tangent**; walk down similarly to find the **lower tangent**. Keep outer CCW chains between the two tangents.
- **Complexity:** $T(n) = 2T(n/2) + \Theta(n) = \mathbf{\Theta(n\log n)}$ *(same asymptotic class as Graham Scan / Andrew's Monotone Chain)*.

![Divide-and-Conquer Convex Hull showing Left Hull, Right Hull, upper tangent (-2,4)-(3,4), and lower tangent (-1,-2)-(2,-3)](../../Resources/Attachments/BCS503/daa-convex-hull.svg)

**Worked example (matching plot above):**
- Left points $\{(-4,1), (-2,4), (-1,-2), (-2,1)\}$ → $H_L = [(-4,1), (-1,-2), (-2,4)]$ (`(-2,1)` interior).
- Right points $\{(1,3), (3,4), (4,0), (2,-3), (2,1)\}$ → $H_R = [(1,3), (2,-3), (4,0), (3,4)]$ (`(2,1)` interior).
- Tangents found: **Upper** $(-2,4)\text{–}(3,4)$, **Lower** $(-1,-2)\text{–}(2,-3)$. Notice **`(1,3)` drops inside** the merged polygon!
- **Final CCW Convex Hull:** $[(-4,1), (-1,-2), (2,-3), (4,0), (3,4), (-2,4)]$.

**PYQ:** 2024–25, Q1(e) — 2 marks (explain Convex-Hull problem with example).

---

## Part B — Greedy Methods

### 4. Greedy paradigm, success vs failure

A **greedy algorithm** builds a solution step by step, always selecting the **locally best feasible choice** without reconsidering earlier choices. It yields a global optimum **only** when the problem satisfies:
1. **Greedy-choice property:** Some optimal global solution contains the greedy first choice (proved via **exchange argument**).
2. **Optimal substructure:** After fixing that choice, the remaining subproblem is an optimal smaller instance.

- **Succeeds:** Fractional Knapsack, Activity Selection, Prim's/Kruskal's MST, Dijkstra (nonnegative weights).
- **Fails (counterexample — Coin Change):** Coins `{1, 3, 4}`, target `6`. Greedy picks `4 + 1 + 1` (3 coins), whereas optimal is `3 + 3` (**2 coins**)! *(Also fails on **0/1 Knapsack**, see §6.)*

### 5. Optimal Reliability Allocation (probability + greedy marginal gain)

**Probability prerequisites:** A **series system** of $n$ independent stages works only if *every* stage works: $R_{\text{sys}} = \prod_{i=1}^{n} R_i$. Placing $m_i$ identical independent redundant components (each reliability $r_i$) in **parallel** at stage $i$ fails only if *all* $m_i$ fail:
$$R_i(m_i) = 1 - (1 - r_i)^{m_i}.$$

**Problem:** Given stage unit costs $c_i$ and total budget $C$, maximize $R_{\text{sys}} = \prod R_i(m_i)$ subject to $\sum c_i m_i \le C$ and $m_i \ge 1$.
Taking logs converts the product to a sum: maximize $\sum_{i=1}^n \ln R_i(m_i)$.
**Greedy marginal-improvement heuristic:** Start with $m_i = 1$ for each stage; repeatedly add one copy to the affordable stage maximizing $\frac{\ln R_i(m_i+1) - \ln R_i(m_i)}{c_i}$.

> [!warning] Optimality caveat
> Greedy marginal allocation is a **heuristic** for general discrete cost budgets — it is **NOT** guaranteed globally optimal when unused budget slack occurs due to mismatched unit costs. For exact global optimality on discrete integer budgets, use **Dynamic Programming** (Unit IV Resource Allocation!).

**Verified numerical example:** 3 series stages, $r = [0.7, 0.8, 0.9]$, costs $c = [2, 3, 2]$, budget $C = 10$:
- Start $m = [1, 1, 1]$ (cost `7`, remaining `3`): $R_{\text{sys}} = 0.7 \times 0.8 \times 0.9 = \mathbf{0.5040}$.
- Candidate marginal gains $\Delta\ln R_i / c_i$:
  - Stage 1 ($m: 1\to 2$, $R: 0.70\to 0.91$, cost `2`): $\frac{\ln(0.91)-\ln(0.70)}{2} = \mathbf{0.13118}$ ← **BEST**
  - Stage 2 ($m: 1\to 2$, $R: 0.80\to 0.96$, cost `3`): $\frac{\ln(0.96)-\ln(0.80)}{3} = 0.06077$
  - Stage 3 ($m: 1\to 2$, $R: 0.90\to 0.99$, cost `2`): $\frac{\ln(0.99)-\ln(0.90)}{2} = 0.04766$
- Add copy to Stage 1 → $m = [2, 1, 1]$ (cost `9`, remaining `1` < min cost `2` → stop!).
- **Final reliability:** $0.91 \times 0.80 \times 0.90 = \mathbf{0.6552}$ (matches brute-force optimum here!).

### 6. Fractional Knapsack (`PYQ: 2024–25, Q5(b)`)

Items have profit $p_i$ and weight $w_i$; knapsack capacity is $W$ (items **can be split**). Sort descending by value-to-weight ratio $p_i / w_i$ and pack greedily (exchange argument proves any other packing can swap lower-ratio mass for higher-ratio mass without hurting profit). Time: **$O(n\log n)$**.

**Worked PYQ (`2024–25, Q5(b) — 7 marks`).** $n = 7$, capacity $W = 15$, $P = \{5, 10, 15, 7, 8, 9, 4\}$, $W_i = \{1, 3, 5, 4, 1, 3, 2\}$:

| Rank | Object | Profit $p_i$ | Weight $w_i$ | Ratio $p_i/w_i$ | Fraction taken | Remaining cap. | Cum. profit |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 5 | 8 | 1 | `8.00` | `1.0` | 14 | 8 |
| 2 | 1 | 5 | 1 | `5.00` | `1.0` | 13 | 13 |
| 3 | 2 | 10 | 3 | `3.33` | `1.0` | 10 | 23 |
| 4 | 3 | 15 | 5 | `3.00` | `1.0` | 5 | 38 |
| 5 | 6 | 9 | 3 | `3.00` | `1.0` | 2 | 47 |
| 6 | 7 | 4 | 2 | `2.00` | `1.0` | 0 | **51** |
| 7 | 4 | 7 | 4 | `1.75` | `0.0` | 0 | 51 |

*(Optimal total profit = **51**. Note: if capacity had been $14$ instead, Object 7 would take fraction **`1/2 = 0.5`** for profit `49`.)*

**Counterexample showing ratio-greedy FAILS for 0/1 Knapsack:** Capacity `50`, items `(w=10, p=60, r=6)`, `(w=20, p=100, r=5)`, `(w=30, p=120, r=4)`. Greedy takes items 1+2 (`w=30, p=160`), leaving 20 wasted; optimal 0/1 takes items **2+3 (`w=50, p=220`)**!

**Standard C11 implementation (`fractional_knapsack.c`):**

```c
// File: fractional_knapsack.c
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int id;
    double profit;
    double weight;
    double ratio;
} Item;

static int cmp_ratio_desc(const void *a, const void *b) {
    const Item *x = (const Item *)a;
    const Item *y = (const Item *)b;
    if (y->ratio > x->ratio) return 1;
    if (y->ratio < x->ratio) return -1;
    return 0;
}

double fractional_knapsack(Item items[], int n, double capacity) {
    for (int i = 0; i < n; i++) items[i].ratio = items[i].profit / items[i].weight;
    qsort(items, (size_t)n, sizeof(Item), cmp_ratio_desc);

    double total = 0.0, rem = capacity;
    for (int i = 0; i < n && rem > 0.0; i++) {
        double take = (items[i].weight <= rem) ? items[i].weight : rem;
        total += (take / items[i].weight) * items[i].profit;
        rem -= take;
    }
    return total;
}

int main(void) {
    Item items[] = {
        {1, 5, 1, 0}, {2, 10, 3, 0}, {3, 15, 5, 0}, {4, 7, 4, 0},
        {5, 8, 1, 0}, {6, 9, 3, 0},  {7, 4, 2, 0}
    };
    int n = (int)(sizeof(items) / sizeof(items[0]));
    printf("Max profit = %.2f\n", fractional_knapsack(items, n, 15.0));
    return 0;
}
```

---

## Part C — Graph Prerequisites, MST and Shortest Paths

### 7. Graph prerequisites and Disjoint Set Union (DSU)

- **Graph $G=(V,E)$:** Vertices $V$, edges $E$ (directed or undirected, weighted or unweighted).
- **Representations:** **Adjacency Matrix** ($\Theta(V^2)$ space, $O(1)$ edge check — good for dense graphs); **Adjacency List** ($\Theta(V+E)$ space — good for sparse graphs).
- **Traversals:** **BFS** (queue, shortest unweighted paths) and **DFS** (stack/recursion, cycles, topological sort) — both $\Theta(V+E)$.
- **Spanning tree:** Connected, acyclic subgraph spanning all $V$ vertices (exactly **$V - 1$ edges**). **MST** minimizes the sum of edge weights.
- **Disjoint Set Union (DSU / Union-Find):** Tracks connected components with `find(x)` (**path compression**: point visited nodes directly to root) and `union(a, b)` (**union by rank**: attach shorter tree under taller tree) → **$O(\alpha(V))$ amortized** per op (inverse Ackermann, effectively constant!).

### 8. Consistent weighted graph for Prim & Kruskal

```mermaid
flowchart LR
    accTitle: Weighted undirected graph for Prim and Kruskal MST
    accDescr: Six vertices A through F connected by nine weighted edges. Both Prim and Kruskal produce the same MST of total weight 13.
    A(("A")) ---|"4"| B(("B"))
    A ---|"2"| C(("C"))
    B ---|"1"| C
    B ---|"5"| D(("D"))
    C ---|"8"| D
    C ---|"10"| E(("E"))
    D ---|"2"| E
    D ---|"6"| F(("F"))
    E ---|"3"| F
```

*(**Cut Property** proves both Prim and Kruskal correct: for any partition $(S, V \setminus S)$ of vertices, a minimum-weight edge crossing the cut belongs to some MST. Note: **neither Prim nor Kruskal requires nonnegative edge weights** — both work with negative edges!)*

### 9. Prim's Algorithm (MST)

Grows **one connected tree** from a start vertex `A`, repeatedly adding the minimum-weight edge linking an in-tree vertex to an out-of-tree vertex. *(If the graph is disconnected, restarting on unvisited vertices yields a Minimum Spanning Forest.)*

**Step trace from `A` on graph above:**

| Step | Picked vertex | Chosen edge (weight) | Remaining `key[]` values | Cumulative cost |
| :-: | :-: | :-: | --- | :-: |
| 1 | `A` | start (`0`) | `B:4, C:2, D:∞, E:∞, F:∞` | `0` |
| 2 | `C` | `A–C` (`2`) | `B:1, D:8, E:10, F:∞` | `2` |
| 3 | `B` | `C–B` (`1`) | `D:5, E:10, F:∞` | `3` |
| 4 | `D` | `B–D` (`5`) | `E:2, F:6` | `8` |
| 5 | `E` | `D–E` (`2`) | `F:3` | `10` |
| 6 | `F` | `E–F` (`3`) | — | **`13`** |

- **Complexity:** $O(V^2)$ with adjacency matrix + linear scan (best for dense graphs); $O((V+E)\log V)$ with binary min-heap; $O(E + V\log V)$ with Fibonacci Heap.
- **Exam note on constrained MST (`PYQ: 2025–26, Q3(a) — 7 marks`):** If vertex `0` must be a **leaf** in the spanning tree, compute the MST on vertices `{1, 2, 3, 4}` (removing `0`) and then attach the **single cheapest edge** connecting `0` to `{1, 2, 3, 4}`!

**Standard C11 implementation (`prim_mst.c`):**

```c
// File: prim_mst.c
#include <limits.h>
#include <stdbool.h>
#include <stdio.h>

#define MAXV 10
#define INF (INT_MAX / 4)

int prim_mst(int V, int graph[MAXV][MAXV]) {
    int key[MAXV], parent[MAXV];
    bool in_mst[MAXV];
    for (int i = 0; i < V; i++) {
        key[i] = INF;
        parent[i] = -1;
        in_mst[i] = false;
    }
    key[0] = 0;
    int total = 0;

    for (int step = 0; step < V; step++) {
        int u = -1;
        for (int i = 0; i < V; i++) {
            if (!in_mst[i] && (u == -1 || key[i] < key[u])) u = i;
        }
        if (u == -1 || key[u] == INF) return -1; /* disconnected */
        in_mst[u] = true;
        total += key[u];
        if (parent[u] != -1) {
            printf("  %c - %c (w=%d)\n", 'A' + parent[u], 'A' + u, key[u]);
        }
        for (int v = 0; v < V; v++) {
            if (graph[u][v] != INF && !in_mst[v] && graph[u][v] < key[v]) {
                key[v] = graph[u][v];
                parent[v] = u;
            }
        }
    }
    return total;
}

int main(void) {
    int g[MAXV][MAXV];
    for (int i = 0; i < 6; i++)
        for (int j = 0; j < 6; j++)
            g[i][j] = (i == j) ? 0 : INF;
    int e[][3] = {{0,1,4},{0,2,2},{1,2,1},{1,3,5},{2,3,8},{2,4,10},{3,4,2},{3,5,6},{4,5,3}};
    for (int i = 0; i < 9; i++) {
        g[e[i][0]][e[i][1]] = e[i][2];
        g[e[i][1]][e[i][0]] = e[i][2];
    }
    printf("Prim MST:\n");
    printf("Total weight = %d\n", prim_mst(6, g));
    return 0;
}
```

### 10. Kruskal's Algorithm (MST)

Sorts **all edges** ascending by weight, then scans them: accept edge $(u,v)$ if `find(u) != find(v)` (different DSU components) and union them; otherwise reject (would create a cycle). Stop after $V - 1$ accepted edges.

**Trace on the exact same 6-vertex graph:**

| Edge | Weight | Action | Why / DSU components | Total |
| :-: | :-: | :-: | --- | :-: |
| `(B, C)` | 1 | **ACCEPT** | Merge `{B}` & `{C}` → `{B,C}` | 1 |
| `(A, C)` | 2 | **ACCEPT** | Merge `{A}` & `{B,C}` → `{A,B,C}` | 3 |
| `(D, E)` | 2 | **ACCEPT** | Merge `{D}` & `{E}` → `{D,E}` | 5 |
| `(E, F)` | 3 | **ACCEPT** | Merge `{D,E}` & `{F}` → `{D,E,F}` | 8 |
| `(A, B)` | 4 | **REJECT** | Both in `{A,B,C}` (cycle!) | 8 |
| `(B, D)` | 5 | **ACCEPT** | Merge `{A,B,C}` & `{D,E,F}` (5 edges = done!) | **`13`** |

Remaining edges `(D,F)=6, (C,D)=8, (C,E)=10` would all form cycles and are skipped. Same optimal MST cost **`13`** as Prim!

- **Complexity:** Sort edges $O(E\log E)$ + DSU ops $O(E\,\alpha(V)) = \mathbf{O(E\log E) = O(E\log V)}$ (best for sparse graphs!).

**Standard C11 implementation (`kruskal_mst.c`):**

```c
// File: kruskal_mst.c
#include <stdio.h>
#include <stdlib.h>

#define MAXV 10

typedef struct { int u, v, w; } Edge;

static int parent[MAXV], rnk[MAXV];

static int find_set(int x) {
    if (parent[x] != x) parent[x] = find_set(parent[x]);
    return parent[x];
}

static int cmp_edge(const void *a, const void *b) {
    return ((const Edge *)a)->w - ((const Edge *)b)->w;
}

int kruskal_mst(int V, Edge edges[], int E) {
    for (int i = 0; i < V; i++) { parent[i] = i; rnk[i] = 0; }
    qsort(edges, (size_t)E, sizeof(Edge), cmp_edge);

    int total = 0, picked = 0;
    for (int i = 0; i < E && picked < V - 1; i++) {
        int ru = find_set(edges[i].u);
        int rv = find_set(edges[i].v);
        if (ru != rv) {
            if (rnk[ru] < rnk[rv])      parent[ru] = rv;
            else if (rnk[ru] > rnk[rv]) parent[rv] = ru;
            else { parent[rv] = ru; rnk[ru]++; }
            printf("  %c - %c (w=%d)\n", 'A' + edges[i].u, 'A' + edges[i].v, edges[i].w);
            total += edges[i].w;
            picked++;
        }
    }
    return total;
}

int main(void) {
    Edge edges[] = {
        {0,1,4},{0,2,2},{1,2,1},{1,3,5},{2,3,8},{2,4,10},{3,4,2},{3,5,6},{4,5,3}
    };
    printf("Kruskal MST:\n");
    printf("Total weight = %d\n", kruskal_mst(6, edges, 9));
    return 0;
}
```

**PYQ:** 2024–25, Q5(a) — 7 marks. **PYQ:** 2025–26, Q4(b) — 7 marks.

### 11. Dijkstra's Algorithm (nonnegative single-source shortest paths)

Maintains tentative distances `dist[]` from source `s`. Repeatedly **settles** the unsettled vertex `u` with minimum `dist[u]` and **relaxes** every outgoing edge `(u, v, w)`: if `dist[u] + w < dist[v]`, update `dist[v]` and `pred[v] = u`.

```mermaid
flowchart LR
    accTitle: Directed graph for Dijkstra shortest paths from A
    accDescr: Five vertices A to E with nonnegative directed edges. Settling vertices in order A, C, E, B, D gives shortest distances [0, 7, 3, 9, 5].
    A(("A (0)")) -->|"10"| B(("B"))
    A -->|"3"| C(("C"))
    C -->|"4"| B
    C -->|"8"| D(("D"))
    C -->|"2"| E(("E"))
    B -->|"2"| D
    E -->|"5"| D
    D -->|"7"| E
```

| Settled | `dist[A..E]` | `pred[A..E]` |
| :-: | --- | --- |
| `A` (0) | `[0, 10, 3, ∞, ∞]` | `[-, A, A, -, -]` |
| `C` (3) | `[0, 7, 3, 11, 5]` | `[-, C, A, C, C]` |
| `E` (5) | `[0, 7, 3, 10, 5]` | `[-, C, A, E, C]` |
| `B` (7) | `[0, 7, 3, 9, 5]` | `[-, C, A, B, C]` |
| `D` (9) | `[0, 7, 3, 9, 5]` | `[-, C, A, B, C]` |

Shortest path `A → D` (cost **9**): follow `pred` backwards `D ← B ← C ← A` → **`A → C → B → D`**!

**Why Dijkstra FAILS with negative edges (`PYQ: 2025–26, Q5(b) — 7 marks`).**
Greedy assumes once a vertex `u` is settled, no future path through an unsettled vertex can be shorter. Consider 3 vertices with edges **`A → B (w=4)`**, **`A → C (w=5)`**, **`C → B (w=-3)`**:
1. Dijkstra settles `B` at distance **`4`** (since `4 < 5`) and **locks it permanently**.
2. It then settles `C` at distance `5` and discovers path `A → C → B` has cost $5 + (-3) = \mathbf{2} < 4$! Because `B` was already finalized, Dijkstra reports the **wrong** distance `4`!

- **Complexity:** $O(V^2)$ with array scan; $O((V+E)\log V)$ with binary min-heap; $O(E + V\log V)$ with Fibonacci Heap.

**Standard C11 implementation (`dijkstra.c`):**

```c
// File: dijkstra.c
#include <limits.h>
#include <stdbool.h>
#include <stdio.h>

#define MAXV 10
#define INF (INT_MAX / 4)

void dijkstra(int V, int g[MAXV][MAXV], int src) {
    int dist[MAXV], pred[MAXV];
    bool vis[MAXV];
    for (int i = 0; i < V; i++) { dist[i] = INF; pred[i] = -1; vis[i] = false; }
    dist[src] = 0;

    for (int step = 0; step < V; step++) {
        int u = -1;
        for (int i = 0; i < V; i++)
            if (!vis[i] && (u == -1 || dist[i] < dist[u])) u = i;
        if (u == -1 || dist[u] == INF) break;
        vis[u] = true;
        for (int v = 0; v < V; v++) {
            if (g[u][v] != INF && dist[u] + g[u][v] < dist[v]) {
                dist[v] = dist[u] + g[u][v];
                pred[v] = u;
            }
        }
    }
    for (int i = 0; i < V; i++) {
        printf("%c: dist=%d pred=%c\n", 'A' + i, dist[i], pred[i] == -1 ? '-' : 'A' + pred[i]);
    }
}

int main(void) {
    int g[MAXV][MAXV];
    for (int i = 0; i < 5; i++)
        for (int j = 0; j < 5; j++)
            g[i][j] = INF;
    int e[][3] = {{0,1,10},{0,2,3},{2,1,4},{2,3,8},{2,4,2},{1,3,2},{4,3,5},{3,4,7}};
    for (int i = 0; i < 8; i++) g[e[i][0]][e[i][1]] = e[i][2];
    dijkstra(5, g, 0);
    return 0;
}
```

**PYQ:** 2024–25, Q2(c) — 7 marks. **PYQ:** 2025–26, Q5(b) — 7 marks. *(KCS503 2023–24, Q6(a).)*

### 12. Bellman–Ford Algorithm (negative edges + cycle detection)

Because any simple shortest path in a $V$-vertex graph has **at most $V - 1$ edges**, relaxing **every** edge $V - 1$ times guarantees shortest paths even with **negative edge weights**. If an extra **$V$-th pass** can still relax any edge, a **reachable negative-weight cycle** exists!

**Worked trace ($V=4$, edges `(A,B,4), (A,C,5), (B,C,-3), (C,D,4), (D,B,2)` from `A`):**
- Start: `dist = [0, ∞, ∞, ∞]`.
- **Pass 1:** `dist = [0, 4, 1, 5]` (updated: `A→B=4`, `A→C=5`, `B→C=1`, `C→D=5`).
- **Pass 2:** No edge improves `dist` → **early stop!**
- **Negative-cycle check:** Pass over all edges finds no improvement → **no reachable negative cycle**.
- *(Negative-cycle example: change `(D, B)` from `+2` to **`-2`**. Cycle `B→C(-3)→D(4)→B(-2)` has sum **`-1 < 0`**, so the $V$-th pass still relaxes `B` and detects the cycle!)*

- **Complexity:** **$O(VE)$** time, $\Theta(V)$ auxiliary space.

**Standard C11 implementation (`bellman_ford.c`):**

```c
// File: bellman_ford.c
#include <limits.h>
#include <stdbool.h>
#include <stdio.h>

#define MAXV 10
#define INF (INT_MAX / 4)

typedef struct { int u, v, w; } Edge;

bool bellman_ford(int V, const Edge edges[], int E, int src, int dist[]) {
    for (int i = 0; i < V; i++) dist[i] = INF;
    dist[src] = 0;

    for (int pass = 1; pass <= V - 1; pass++) {
        bool changed = false;
        for (int i = 0; i < E; i++) {
            int u = edges[i].u, v = edges[i].v, w = edges[i].w;
            if (dist[u] != INF && dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                changed = true;
            }
        }
        if (!changed) break;
    }
    for (int i = 0; i < E; i++) {
        int u = edges[i].u, v = edges[i].v, w = edges[i].w;
        if (dist[u] != INF && dist[u] + w < dist[v]) return false; /* neg cycle */
    }
    return true;
}

int main(void) {
    Edge edges[] = {{0,1,4},{0,2,5},{1,2,-3},{2,3,4},{3,1,2}};
    int dist[MAXV];
    if (bellman_ford(4, edges, 5, 0, dist)) {
        for (int i = 0; i < 4; i++) printf("%c: %d\n", 'A' + i, dist[i]);
    } else {
        printf("Negative cycle detected\n");
    }
    return 0;
}
```

### 13. Graph algorithm comparison (and MST ≠ Shortest-Path Tree!)

| Algorithm | Problem solved | Paradigm | Neg. edges? | Time complexity |
| --- | --- | --- | :-: | --- |
| BFS | Unweighted SSSP / traversal | Queue | Unweighted only | $O(V + E)$ |
| Prim | Minimum Spanning Tree | Greedy (grow tree) | **Yes** | $O(V^2)$ / $O((V+E)\log V)$ |
| Kruskal | Minimum Spanning Tree | Greedy (sort + DSU) | **Yes** | $O(E\log E)$ |
| Dijkstra | Single-Source Shortest Paths | Greedy (relax) | **No** | $O(V^2)$ / $O((V+E)\log V)$ |
| Bellman–Ford | Single-Source Shortest Paths | Iterative DP relax | **Yes** + cycle detect | $O(VE)$ |

**MST ≠ Shortest-Path Tree proof:** Triangle with `A–B = 3`, `A–C = 3`, `B–C = 1`.
- **MST** picks `B–C (1)` + `A–B (3)` (total **4**); path `A→C` inside MST has length `3 + 1 = 4`!
- **Shortest-Path Tree from `A`** picks `A–B (3)` + `A–C (3)` (total **6**); shortest `A→C` has length **`3`**.

---

## End-of-Unit Revision and Practice

### Quick revision
Divide & Conquer splits into independent subproblems (Binary Search $\Theta(\log n)$, Strassen $\Theta(n^{2.807})$, D&C Convex Hull $\Theta(n\log n)$). Greedy picks locally best irrevocable steps (works for Fractional Knapsack, Prim, Kruskal, Dijkstra ≥ 0; fails for 0/1 Knapsack, Coin Change, negative-edge Dijkstra). Bellman–Ford relaxes $V-1$ passes to handle negative edges & detect cycles.

### Complexity reference
Binary Search $O(\log n)$ | Strassen $O(n^{\log_2 7})$ | D&C Convex Hull $O(n\log n)$ | Fractional Knapsack $O(n\log n)$ | Prim $O(V^2)$ / $O((V+E)\log V)$ | Kruskal $O(E\log E)$ | Dijkstra $O(V^2)$ / $O((V+E)\log V)$ | Bellman–Ford $O(VE)$.

### Algorithm recognition
1. Shortest paths from 1 source with negative edges (no neg cycle) → **Bellman–Ford**.
2. Minimum cable length linking a sparse graph of 100k nodes → **Kruskal** ($O(E\log E)$).
3. Multiply two $2048\times 2048$ matrices faster than $O(n^3)$ → **Strassen**.

### Important comparisons
- **Prim vs Kruskal** (dense vs sparse, single tree vs edge-sorted + DSU), **Dijkstra vs Bellman–Ford**, **Fractional vs 0/1 Knapsack**, **MST vs Shortest-Path Tree**.

### Short-answer questions
1. Define the Convex Hull problem with a 4-point example. (`PYQ: 2024–25, Q1(e)`)
2. Why does the greedy ratio method fail on 0/1 Knapsack?
3. State the Cut Property used in MST correctness.
4. Why can Bellman–Ford detect a negative cycle on the $V$-th pass?

### Long-answer questions
1. Solve Fractional Knapsack (`n=7, W=15`). (`PYQ: 2024–25, Q5(b)`)
2. Write Kruskal's algorithm with DSU and analyze complexity. (`PYQ: 2024–25, Q5(a)`, `2025–26, Q4(b)`)
3. Explain Dijkstra's algorithm and prove with a counterexample that negative edges break it. (`PYQ: 2025–26, Q5(b)`)
4. Explain Strassen's matrix multiplication with a $2\times 2$ example.

### Numerical practice (Levels 1–3)
- **Level 1:** Compute `orient((0,0), (4,0), (2,3))` and classify the turn.
- **Level 2:** Run Fractional Knapsack with `W = 50`, items `(w=10,p=60), (w=20,p=100), (w=30,p=120)`.
- **Level 3:** Why does replacing edge `(D,B)=2` with `(D,B)=-2` in §12 trigger Bellman–Ford's cycle detector?

> [!tip]- Check your answers
> - Level 1: $(4-0)(3-0)-(0-0)(2-0) = +12 > 0 \implies$ **counter-clockwise (left turn)**.
> - Level 2: Ratios `6, 5, 4` → take all of `(10,60)` + all of `(20,100)` + **`2/3`** of `(30,120)` → total profit **`240`**.
> - Level 3: Cycle `B→C(-3)→D(4)→B(-2)` has weight `-1 < 0`, so distances decrease forever and pass $V$ detects an improvement.

### Verified PYQs
- **2024–25 BCS503:** Q1(e), Q2(c), Q5(a,b).
- **2025–26 BCS503:** Q3(a), Q4(b), Q5(b).
- *Supporting overlap (KCS503 2023–24):* Q1(e,f,h), Q6(a).

### Common misconceptions
- Saying MST algorithms fail on negative edge weights (only standard Dijkstra does!).
- Confusing MST with a Shortest-Path Tree.
- Calling Bellman–Ford a greedy algorithm.
- Using `(low + high) / 2` in C without overflow protection.

### Active recall
1. Write the 7 Strassen products $P_1 \dots P_7$ and reconstruct $C_{11}, C_{12}, C_{21}, C_{22}$.
2. Draw a 3-vertex counterexample proving negative edges break Dijkstra.
3. Explain why `union by rank + path compression` makes Kruskal's cycle checks virtually $O(1)$.

### Self-assessment checklist
- [ ] Implement overflow-safe Binary Search in C
- [ ] Perform a $2\times 2$ Strassen multiplication and D&C Convex Hull tangent merge
- [ ] Solve Fractional Knapsack and Optimal Reliability Allocation tables
- [ ] Trace Prim, Kruskal, Dijkstra, and Bellman–Ford on weighted graphs
- [ ] Write Prim, Kruskal, Dijkstra, and Bellman–Ford in C from memory
