---
type: unit
course: Design and Analysis of Algorithms
course_code: BCS503
credits: 4
unit: 4
priority: Critical
status: active
tags:
  - daa
  - bcs503
  - unit-4
aliases:
  - DAA Unit IV
  - BCS503 Unit IV
---

# Unit IV — Dynamic Programming, Backtracking and Branch and Bound

**Preparation priority: Critical (25% emphasis).** This unit carries the highest problem-solving weight in BCS503. Rather than presenting disconnected formulas, every section teaches a **reusable design pattern** with complete tables, state-space trees, intermediate matrices, verified optimal answers and **Standard C (C11)** code.

> [!info] Consistent notation
> $n$ = items / queens / cities; $W$ (or $m$) = knapsack capacity; $V$ = vertices; $E$ = edges; $m$ = number of colors (in $m$-coloring); $R$ = total resource units.

---

## Part A — Dynamic Programming

### 1. Foundations, misconceptions and the 8-step DP design recipe

> [!warning] Correcting a common personal-note misconception
> Dynamic Programming is **NOT** merely "Divide and Conquer + Memoization."
> - **Divide & Conquer** splits into **independent** subproblems (e.g., Merge Sort's left and right halves never overlap).
> - **Dynamic Programming (DP)** applies when a problem has **two** properties:
>   1. **Optimal substructure:** An optimal solution contains optimal solutions to smaller subproblems.
>   2. **Overlapping subproblems:** Naive recursion solves the **same** subproblem repeatedly (e.g., `fib(2)` computed 3 times when finding `fib(5)`).
> - Also, **Greedy** does *not* unconditionally guarantee optimal solutions — only when the *greedy-choice property* holds (Unit III §4).

**Introductory example — Fibonacci progression:**

```mermaid
flowchart TD
    accTitle: Overlapping subproblems in naive Fibonacci(5)
    accDescr: Computing fib(5) calls fib(3) twice and fib(2) three times, causing exponential redundant work eliminated by memoization or tabulation.
    F5["fib(5)"] --> F4["fib(4)"]
    F5 --> F3a["fib(3) *"]
    F4 --> F3b["fib(3) *"]
    F4 --> F2a["fib(2) **"]
    F3b --> F2b["fib(2) **"]
    F3b --> F1a["fib(1)"]
    F3a --> F2c["fib(2) **"]
    F3a --> F1b["fib(1)"]
```

| Approach                   | Strategy                           |           Time            |      Aux. Space      |
| -------------------------- | ---------------------------------- | :-----------------------: | :------------------: |
| Naive recursion            | Recompute everything               | $\Theta(\phi^n) = O(2^n)$ |     $O(n)$ stack     |
| **Memoization** (top-down) | Recursion + cache array `dp[n]`    |        $\Theta(n)$        | $O(n)$ table + stack |
| **Tabulation** (bottom-up) | Iterative loops filling `dp[0..n]` |        $\Theta(n)$        |     $O(n)$ table     |
| **Space-optimized**        | Keep only `prev2, prev1`           |        $\Theta(n)$        |      **$O(1)$**      |

**8-step reusable DP design recipe:**
1. Identify the **decision** made at each stage.
2. Define the **state** (what uniquely identifies a subproblem).
3. Write the **transition recurrence** linking larger states to smaller ones.
4. Set **base cases**.
5. Pick **evaluation order** (so dependencies are ready before use).
6. Locate the **final answer** cell.
7. Derive **time & space complexity**.
8. **Reconstruct** the chosen items/path when asked.

---

### 2. 0/1 Knapsack (`PYQ: 2024–25, Q6(b)` & `2025–26, Q5(a)`)

- **Problem:** Given $n$ items with profits $p_1\dots p_n$, weights $w_1\dots w_n$, and capacity $W$, pick a subset (each item either **taken = 1** or **skipped = 0**, no splitting!) maximizing total profit with total weight $\le W$.
- **DP state:** `dp[i][w]` = max profit using first `i` items within capacity `w`.
- **Recurrence (include vs exclude item `i`):**
  $$dp[i][w] = \begin{cases} dp[i-1][w] & \text{if } w_i > w \\ \max\big(dp[i-1][w],\; p_i + dp[i-1][w - w_i]\big) & \text{if } w_i \le w \end{cases}$$
- **Base cases:** `dp[0][w] = 0` and `dp[i][0] = 0`.
- **Complexity:** $\Theta(nW)$ time, $\Theta(nW)$ table space (reducible to **$\Theta(W)$** using a 1D array iterated **right-to-left** `w = W down to w_i` so each item is used at most once!).
  - **Pseudo-polynomial note:** $W$ is a number encoded in $O(\log W)$ bits, so $\Theta(nW)$ is **exponential in the bit-length of $W$**, hence *pseudo-polynomial*, NOT truly polynomial!

**Complete worked PYQ (`2024–25, Q6(b) — 7 marks`).**
$n = 4$, $W = 8$, profits $P = \{1, 2, 5, 6\}$, weights $W_i = \{2, 3, 4, 5\}$:

| `i` (item: `p,w`) | `w=0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `0` (none) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `1` (`p=1, w=2`) | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| `2` (`p=2, w=3`) | 0 | 0 | 1 | 2 | 2 | 3 | 3 | 3 | 3 |
| `3` (`p=5, w=4`) | 0 | 0 | 1 | 2 | 5 | 5 | 6 | 7 | 7 |
| `4` (`p=6, w=5`) | 0 | 0 | 1 | 2 | 5 | 6 | 6 | 7 | **8** |

- **Representative cell:** `dp[4][8] = max(dp[3][8]=7, 6 + dp[3][8-5]=6+2) = max(7, 8) = 8`.
- **Backward reconstruction:** Start at `(i=4, w=8)`:
  - `dp[4][8]=8 != dp[3][8]=7` → **TAKE item 4** (`p=6, w=5`), move to `(i=3, w=3)`.
  - `dp[3][3]=2 == dp[2][3]=2` → skip item 3.
  - `dp[2][3]=2 != dp[1][3]=1` → **TAKE item 2** (`p=2, w=3`), move to `(i=1, w=0)` → stop!
- **Final answer:** Optimal profit = **`8`**, selected items = **`{2, 4}`** (weight `3+5=8`, profit `2+6=8`).

| Variant | Can split? | Item reuse? | Technique & time |
| --- | :-: | :-: | --- |
| Fractional Knapsack | Yes | No | Greedy ratio sort, $O(n\log n)$ |
| **0/1 Knapsack** | No | No | DP, $\Theta(nW)$ |
| Unbounded Knapsack | No | Yes (unlimited) | DP (1D loop left-to-right), $\Theta(nW)$ |

**Standard C11 implementation (`knapsack_01.c`):**

```c
// File: knapsack_01.c
#include <stdio.h>

#define MAXN 20
#define MAXW 100

static int max_int(int a, int b) { return a > b ? a : b; }

int knapsack_01(int n, const int p[], const int wt[], int W, int selected[]) {
    int dp[MAXN + 1][MAXW + 1];
    for (int i = 0; i <= n; i++) {
        for (int w = 0; w <= W; w++) {
            if (i == 0 || w == 0) {
                dp[i][w] = 0;
            } else if (wt[i - 1] <= w) {
                dp[i][w] = max_int(dp[i - 1][w], p[i - 1] + dp[i - 1][w - wt[i - 1]]);
            } else {
                dp[i][w] = dp[i - 1][w];
            }
        }
    }
    int w = W;
    for (int i = n; i >= 1; i--) {
        if (dp[i][w] != dp[i - 1][w]) {
            selected[i - 1] = 1;
            w -= wt[i - 1];
        } else {
            selected[i - 1] = 0;
        }
    }
    return dp[n][W];
}

int main(void) {
    int p[] = {1, 2, 5, 6};
    int wt[] = {2, 3, 4, 5};
    int sel[4] = {0};
    int ans = knapsack_01(4, p, wt, 8, sel);
    printf("Max profit = %d, items:", ans);
    for (int i = 0; i < 4; i++) if (sel[i]) printf(" %d", i + 1);
    printf("\n");
    return 0;
}
```

---

### 3. Warshall's Algorithm (Transitive Closure — Reachability)

Computes a boolean matrix $R$ where $R[i][j] = 1$ iff a directed path of length $\ge 1$ exists from $i$ to $j$. *(Not shortest paths! State diagonal convention explicitly: below $R^{(0)}$ has `0` on diagonal for **non-reflexive** reachability of length $\ge 1$.)*

**Recurrence (allowing intermediate vertices from $\{0, \dots, k\}$):**
$$R^{(k)}[i][j] = R^{(k-1)}[i][j] \;\lor\; \big(R^{(k-1)}[i][k] \land R^{(k-1)}[k][j]\big)$$

**Trace on 4-vertex cycle `0→1→2→3→0`:**
- $R^{(0)} = \begin{pmatrix}0&1&0&0\\0&0&1&0\\0&0&0&1\\1&0&0&0\end{pmatrix}$
- $R^{(1)}$ (via `0`): `3→1` added → `[[0,1,0,0],[0,0,1,0],[0,0,0,1],[1,1,0,0]]`
- $R^{(2)}$ (via `1`): `0→2, 3→2` added → `[[0,1,1,0],[0,0,1,0],[0,0,0,1],[1,1,1,0]]`
- $R^{(3)}$ (via `2`): `0→3, 1→3, 3→3` added → `[[0,1,1,1],[0,0,1,1],[0,0,0,1],[1,1,1,1]]`
- $R^{(4)}$ (via `3`): **all `1`s** (every vertex reaches every vertex!).

- **Complexity:** $\Theta(V^3)$ time, $\Theta(V^2)$ space.

```c
// File: warshall.c
#include <stdio.h>

#define MAXV 10

void warshall(int V, int R[MAXV][MAXV]) {
    for (int k = 0; k < V; k++)
        for (int i = 0; i < V; i++)
            for (int j = 0; j < V; j++)
                R[i][j] = R[i][j] || (R[i][k] && R[k][j]);
}

int main(void) {
    int R[MAXV][MAXV] = {
        {0, 1, 0, 0},
        {0, 0, 1, 0},
        {0, 0, 0, 1},
        {1, 0, 0, 0}
    };
    warshall(4, R);
    for (int i = 0; i < 4; i++) {
        for (int j = 0; j < 4; j++) printf("%d ", R[i][j]);
        printf("\n");
    }
    return 0;
}
```

---

### 4. Floyd–Warshall Algorithm (All-Pairs Shortest Paths)

Finds shortest-path distances between **every pair** $(i, j)$ in a weighted directed graph (allows **negative edge weights**, detects negative cycles via `D[i][i] < 0`).

$$D^{(k)}[i][j] = \min\Big(D^{(k-1)}[i][j],\; D^{(k-1)}[i][k] + D^{(k-1)}[k][j]\Big)$$

> [!important] Why the `k` loop MUST be outermost
> When updating `D[i][j]` using `k` as intermediate vertex, `D[i][k]` and `D[k][j]` must already incorporate all optimal paths through `{0..k-1}`. Putting `k` innermost violates this DP dependency order and produces wrong distances!

**Complete trace on 4-vertex graph with negative edge (`3→2` weight `-1`, no negative cycle since `3→2→1→3 = -1+1+4 = +4`):**
- $D^{(0)}$: `[[0, 3, ∞, 5], [2, 0, ∞, 4], [∞, 1, 0, ∞], [∞, ∞, -1, 0]]`
- $D^{(1)}$ (via `0`): unchanged (`[[0, 3, ∞, 5], [2, 0, ∞, 4], [∞, 1, 0, ∞], [∞, ∞, -1, 0]]`)
- $D^{(2)}$ (via `1`): `2→0 = 3`, `2→3 = 5` → `[[0, 3, ∞, 5], [2, 0, ∞, 4], [3, 1, 0, 5], [∞, ∞, -1, 0]]`
- $D^{(3)}$ (via `2`): `3→0 = 2`, `3→1 = 0` → `[[0, 3, ∞, 5], [2, 0, ∞, 4], [3, 1, 0, 5], [2, 0, -1, 0]]`
- $D^{(4)}$ (via `3`): `0→2 = 4`, `1→2 = 3` → **`[[0, 3, 4, 5], [2, 0, 3, 4], [3, 1, 0, 5], [2, 0, -1, 0]]`**

**Floyd vs Warshall:** Warshall uses boolean OR/AND for **reachability**; Floyd uses `min`/`+` for **shortest-path weights**. Both run in **$\Theta(V^3)$ time, $\Theta(V^2)$ space**.

**Standard C11 implementation (`floyd_warshall.c`):**

```c
// File: floyd_warshall.c
#include <limits.h>
#include <stdbool.h>
#include <stdio.h>

#define MAXV 10
#define INF (INT_MAX / 4)

bool floyd_warshall(int V, int D[MAXV][MAXV]) {
    for (int k = 0; k < V; k++) {
        for (int i = 0; i < V; i++) {
            for (int j = 0; j < V; j++) {
                if (D[i][k] != INF && D[k][j] != INF && D[i][k] + D[k][j] < D[i][j]) {
                    D[i][j] = D[i][k] + D[k][j];
                }
            }
        }
    }
    for (int i = 0; i < V; i++) if (D[i][i] < 0) return false; /* neg cycle */
    return true;
}

int main(void) {
    int D[MAXV][MAXV] = {
        {0,   3,   INF, 5},
        {2,   0,   INF, 4},
        {INF, 1,   0,   INF},
        {INF, INF, -1,  0}
    };
    if (!floyd_warshall(4, D)) { printf("Negative cycle\n"); return 0; }
    for (int i = 0; i < 4; i++) {
        for (int j = 0; j < 4; j++) printf("%3d ", D[i][j]);
        printf("\n");
    }
    return 0;
}
```

**PYQ:** 2024–25, Q2(d) — 7 marks. *(KCS503 2023–24, Q2(d).)*

---

### 5. Resource Allocation Problem (DP)

**Problem:** Distribute $R$ discrete resource units across $m$ projects. Allocating $x$ units to project $i$ yields return $g_i(x)$. Maximize $\sum_{i=1}^m g_i(x_i)$ subject to $\sum x_i \le R$.
- **State & recurrence:** $F[i][r] = \max_{0 \le x \le r}\big\{g_i(x) + F[i-1][r - x]\big\}$, base $F[0][r] = 0$.
- **Complexity:** $\Theta(m R^2)$ time, $\Theta(m R)$ space.

**Worked example (3 projects, $R = 4$ units):**
- Returns $g_i(x)$ for $x = 0,1,2,3,4$:
  - Project 1: `[0, 3, 5, 7, 8]`
  - Project 2: `[0, 2, 6, 8, 9]`
  - Project 3: `[0, 4, 5, 7, 8]`

| Stage | `r=0` | `r=1` | `r=2` | `r=3` | `r=4` |
| --- | :-: | :-: | :-: | :-: | :-: |
| `F[1]` (P1) | `0 (x=0)` | `3 (x=1)` | `5 (x=2)` | `7 (x=3)` | `8 (x=4)` |
| `F[2]` (P1–P2) | `0 (x=0)` | `3 (x=0)` | `6 (x=2)` | `9 (x=2)` | `11 (x=2)` |
| `F[3]` (P1–P3) | `0 (x=0)` | `4 (x=1)` | `7 (x=1)` | `10 (x=1)` | **`13 (x=1)`** |

- **Reconstruction:** `F[3][4]=13` picks $x_3 = 1$ (rem `3`) → `F[2][3]=9` picks $x_2 = 2$ (rem `1`) → `F[1][1]=3` picks $x_1 = 1$.
- **Optimal allocation:** **`(1, 2, 1)`**, profit $= 3 + 6 + 4 = \mathbf{13}$ (matches brute-force optimum!).

> [!note] Bonus recurring DP PYQ extensions
> **Matrix Chain Multiplication (`PYQ: 2025–26, Q3(b) — 7 marks`):** For chain $F_1(2\times 25), F_2(25\times 3), F_3(3\times 16), F_4(16\times 1), F_5(1\times 1000)$, interval DP $m[i][j] = \min_{i\le k < j}(m[i][k]+m[k+1][j]+d_{i-1}d_kd_j)$ yields optimal parenthesization **`((F1·(F2·(F3·F4)))·F5)`** with **`2,173` scalar multiplications**. *(Note: `KCS503 2023–24, Q5(a)` also asks LCS — another classic 2D DP table.)*

---

## Part B — Backtracking

### 6. Backtracking pattern: Choose → Explore → Undo

Backtracking systematically searches a **state-space tree** via DFS, checking a **feasibility predicate** at every partial solution. If a partial node violates a constraint (**non-promising**), **prune** its entire subtree immediately rather than exploring invalid leaves!

```text
BACKTRACK(state):
  if state is a complete valid solution: record/output it; return
  for each choice c from state:
      if c is feasible (promising):
          CHOOSE c   (apply to state)
          EXPLORE    (BACKTRACK(state))
          UNDO c     (restore state for next branch)
```

---

### 7. N-Queens Problem (`PYQ: 2024–25, Q6(a) — 7 marks`)

Place $N$ queens on an $N\times N$ chessboard so no two share the same **row**, **column**, or **diagonal** (`|r1 - r2| == |c1 - c2|`). Place one queen per row (`row = 0..N-1`).

**4-Queens pruned state-space tree (1-based column choices):**

```mermaid
flowchart TD
    accTitle: 4-Queens backtracking state-space tree
    accDescr: Trying col 1 in row 0 leads to dead ends after row 1 col 3 or col 4. Trying col 2 yields solution [2,4,1,3]. Symmetrically col 3 yields [3,1,4,2].
    R["Start (row 0)"] --> C1["col 1"]
    R --> C2["col 2"]
    R --> C3["col 3 -> [3,1,4,2] SOL 2"]
    R --> C4["col 4 (mirror dead ends)"]
    C1 --> C13["row1: col 3 -> row2: NONE (prune!)"]
    C1 --> C14["row1: col 4 -> row2: col 2 -> row3: NONE (prune!)"]
    C2 --> C24["row1: col 4 -> row2: col 1 -> row3: col 3 SOL 1"]
```

**Both distinct 4-Queens solutions:**

```text
Solution 1: [2, 4, 1, 3]          Solution 2: [3, 1, 4, 2]
  . Q . .                           . . Q .
  . . . Q                           Q . . .
  Q . . .                           . . . Q
  . . Q .                           . Q . .
```

- **Complexity:** Upper bound **$O(N!)$** (pruning cuts far fewer than $N^N$ brute-force states); auxiliary space $O(N)$.

**Standard C11 implementation (`n_queens.c`):**

```c
// File: n_queens.c
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

static bool is_safe(const int col[], int row, int c) {
    for (int r = 0; r < row; r++) {
        if (col[r] == c || abs(col[r] - c) == row - r) return false;
    }
    return true;
}

static void solve_n_queens(int n, int row, int col[], int *count) {
    if (row == n) {
        (*count)++;
        printf("Sol %d:", *count);
        for (int r = 0; r < n; r++) printf(" %d", col[r] + 1);
        printf("\n");
        return;
    }
    for (int c = 0; c < n; c++) {
        if (is_safe(col, row, c)) {
            col[row] = c;
            solve_n_queens(n, row + 1, col, count);
        }
    }
}

int main(void) {
    int col[12] = {0}, count = 0;
    solve_n_queens(4, 0, col, &count);
    printf("Total = %d\n", count);
    return 0;
}
```

---

### 8. Graph Coloring ($m$-Coloring)

Assign one of $m$ colors `{1..m}` to each vertex so **no two adjacent vertices share the same color**. *(Distinguish: **$m$-coloring** asks whether $m$ colors suffice; finding the **minimum** $m$ is the **chromatic number** $\chi(G)$.)*

- **Trace on 4-cycle with diagonal (`0–1, 1–2, 2–3, 3–0, 0–2`), $m = 3$:**
  - `0→color 1`, `1→color 2` (diff from 0), `2→color 3` (diff from 0 & 1), `3→color 2` (diff from 0 & 2) → valid coloring **`[1, 2, 3, 2]`**!
- **Complexity:** Worst case **$O(m^V)$** time, $\Theta(V)$ stack.

**Standard C11 implementation (`graph_coloring.c`):**

```c
// File: graph_coloring.c
#include <stdbool.h>
#include <stdio.h>

#define MAXV 10

static bool safe_color(int V, int g[MAXV][MAXV], const int color[], int v, int c) {
    for (int u = 0; u < V; u++) {
        if (g[v][u] && color[u] == c) return false;
    }
    return true;
}

static bool color_graph(int V, int g[MAXV][MAXV], int m, int color[], int v) {
    if (v == V) return true;
    for (int c = 1; c <= m; c++) {
        if (safe_color(V, g, color, v, c)) {
            color[v] = c;
            if (color_graph(V, g, m, color, v + 1)) return true;
            color[v] = 0; /* undo */
        }
    }
    return false;
}

int main(void) {
    int g[MAXV][MAXV] = {
        {0, 1, 1, 1},
        {1, 0, 1, 0},
        {1, 1, 0, 1},
        {1, 0, 1, 0}
    };
    int color[MAXV] = {0};
    if (color_graph(4, g, 3, color, 0)) {
        for (int i = 0; i < 4; i++) printf("v%d=c%d ", i, color[i]);
        printf("\n");
    }
    return 0;
}
```

---

### 9. Hamiltonian Cycles (vs Eulerian Cycles)

A **Hamiltonian cycle** visits **every vertex** exactly once and returns to the start vertex. *(A Hamiltonian *path* drops the return-to-start edge.)*

| Feature | Hamiltonian Cycle | Eulerian Cycle |
| --- | --- | --- |
| Constraint | Visit every **vertex** once | Traverse every **edge** once |
| Complexity | **NP-complete** ($O(V!)$ backtracking) | **Polynomial $O(V + E)$** (even-degree check!) |

**Standard C11 implementation (`hamiltonian_cycle.c`):**

```c
// File: hamiltonian_cycle.c
#include <stdbool.h>
#include <stdio.h>

#define MAXV 10

static bool safe_next(int g[MAXV][MAXV], const int path[], int pos, int v) {
    if (!g[path[pos - 1]][v]) return false;
    for (int i = 0; i < pos; i++) if (path[i] == v) return false;
    return true;
}

static bool ham_rec(int V, int g[MAXV][MAXV], int path[], int pos) {
    if (pos == V) return g[path[pos - 1]][path[0]] != 0;
    for (int v = 1; v < V; v++) {
        if (safe_next(g, path, pos, v)) {
            path[pos] = v;
            if (ham_rec(V, g, path, pos + 1)) return true;
            path[pos] = -1; /* undo */
        }
    }
    return false;
}

int main(void) {
    int g[MAXV][MAXV] = {
        {0, 1, 0, 1, 0},
        {1, 0, 1, 1, 1},
        {0, 1, 0, 0, 1},
        {1, 1, 0, 0, 1},
        {0, 1, 1, 1, 0}
    };
    int path[MAXV];
    for (int i = 0; i < 5; i++) path[i] = -1;
    path[0] = 0;
    if (ham_rec(5, g, path, 1)) {
        for (int i = 0; i < 5; i++) printf("%d -> ", path[i]);
        printf("%d\n", path[0]);
    } else {
        printf("No Hamiltonian cycle\n");
    }
    return 0;
}
```

Output: **`0 -> 1 -> 2 -> 4 -> 3 -> 0`**. Complexity: $O(V!)$ worst case.

---

### 10. Sum of Subsets (`KCS503 2023–24, Q5(b)`)

Find all subsets of non-negative integers $S$ summing exactly to target $T$.
- **Include/exclude pruning rules** *(valid ONLY when **all elements are non-negative**! If negatives exist, do NOT prune on `sum > target`.)*:
  1. `cur_sum + S[idx] > target` → prune include branch.
  2. `cur_sum + remaining < target` → prune entire node (cannot reach target even if taking everything left).

**Worked trace on `S = {1, 3, 4, 5}`, `target = 8` (`total = 13`):**
- Include `1, 3, 4` → `sum = 8` → **Solution 1: `{1, 3, 4}`**.
- Include `1, 3`, skip `4`, include `5` → `sum = 9 > 8` → **PRUNE**.
- Include `1`, skip `3`, include `4`, include `5` → `10 > 8` → **PRUNE**.
- Include `1`, skip `3, 4` (`sum=1, rem=5`) → `1 + 5 = 6 < 8` → **PRUNE**.
- Skip `1`, include `3, 4`, include `5` → `12 > 8` → **PRUNE**.
- Skip `1`, include `3`, skip `4`, include `5` → `sum = 8` → **Solution 2: `{3, 5}`**.
- Skip `1, 3`, include `4`, include `5` → `9 > 8` → **PRUNE**.
- Skip `1, 3, 4` (`sum=0, rem=5`) → `0 + 5 = 5 < 8` → **PRUNE**.

- **Complexity:** Worst case **$O(2^n)$** time, $\Theta(n)$ stack.

**Standard C11 implementation (`sum_of_subsets.c`):**

```c
// File: sum_of_subsets.c
#include <stdio.h>

static void sos(const int s[], int n, int target, int idx, int csum, int rem,
                int chosen[], int clen) {
    if (csum == target) {
        printf("{");
        for (int i = 0; i < clen; i++) printf("%d%s", chosen[i], i + 1 < clen ? ", " : "");
        printf("}\n");
        return;
    }
    if (idx == n || csum + rem < target) return;
    if (csum + s[idx] <= target) {
        chosen[clen] = s[idx];
        sos(s, n, target, idx + 1, csum + s[idx], rem - s[idx], chosen, clen + 1);
    }
    sos(s, n, target, idx + 1, csum, rem - s[idx], chosen, clen);
}

int main(void) {
    int s[] = {1, 3, 4, 5}, chosen[4];
    int total = 1 + 3 + 4 + 5;
    sos(s, 4, 8, 0, 0, total, chosen, 0);
    return 0;
}
```

---

## Part C — Branch and Bound

### 11. Branch and Bound foundations (`PYQ: 2024–25, Q1(f) — 2 marks`)

**Branch and Bound (B&B)** solves **optimization problems** by exploring a state-space tree with an **optimistic bound**:
- For **minimization**, compute a valid **lower bound ($LB$)** on any completion from a node. If $LB \ge \text{best feasible cost (incumbent)}$, **prune** the node safely!
- For **maximization**, compute a valid **upper bound ($UB$)**. Prune if $UB \le \text{incumbent}$.
- **Terminology:** **Live node** (generated, children not yet expanded), **E-node** (currently expanding), **Dead node** (fully expanded or pruned).
- **Three search strategies:**
  - **FIFO B&B:** Queue (breadth-first).
  - **LIFO B&B:** Stack (depth-first).
  - **Least-Cost (LC) / Best-First B&B:** Priority queue picking the live node with the best (lowest $LB$ / highest $UB$) bound!

*(Important: A lower bound is an **optimistic estimate**, NOT necessarily an achievable tour cost!)*

---

### 12. Travelling Salesman Problem — Reduced Cost Matrix B&B (`PYQ: 2025–26, Q6(a,b)`)

**Method:** Every tour leaves each city once (one entry per row) and enters each city once (one entry per column). Subtracting each row's minimum and then each column's minimum guarantees **at least one `0` in every row and column**. The sum of subtracted constants is a **valid lower bound**!

**Initial 4-city asymmetric cost matrix $M_0$:**
$$M_0 = \begin{pmatrix}\infty & 10 & 15 & 20\\ 5 & \infty & 9 & 10\\ 6 & 13 & \infty & 12\\ 8 & 8 & 9 & \infty\end{pmatrix}$$

1. **Row reduction:** Subtract row mins `[10, 5, 6, 8]` → sum = **`29`**:
   $$\begin{pmatrix}\infty & 0 & 5 & 10\\ 0 & \infty & 4 & 5\\ 0 & 7 & \infty & 6\\ 0 & 0 & 1 & \infty\end{pmatrix}$$
2. **Column reduction:** Subtract column mins `[0, 0, 1, 5]` → sum = **`6`**:
   $$R_0 = \begin{pmatrix}\infty & 0 & 4 & 5\\ 0 & \infty & 3 & 0\\ 0 & 7 & \infty & 1\\ 0 & 0 & 0 & \infty\end{pmatrix}, \qquad \mathbf{LB_0 = 29 + 6 = 35.}$$

**Branching rule from city $u \to v$:** Set row $u = \infty$, column $v = \infty$, and $M[v][0] = \infty$ (forbid premature return to start city `1`). Re-reduce to get extra cost `rc`:
$$LB(\text{child}) = LB(\text{parent}) + R_{\text{parent}}[u][v] + rc.$$

```mermaid
flowchart TD
    accTitle: TSP Reduced Cost Matrix Branch and Bound tree
    accDescr: Root LB=35 branches to 1-2 (LB=35), 1-3 (LB=40), 1-4 (LB=40). Expanding 1-2 gives 1-2-4 (LB=35) and 1-2-3 (LB=39). Complete tour 1-2-4-3-1 costs 35, pruning all remaining nodes.
    R["Start: city 1<br/>LB = 35"] --> A["1 -> 2<br/>(edge=0, red=0)<br/>LB = 35"]
    R --> B["1 -> 3<br/>(edge=4, red=1)<br/>LB = 40 [PRUNED >= 35]"]
    R --> C["1 -> 4<br/>(edge=5, red=0)<br/>LB = 40 [PRUNED >= 35]"]
    A --> D["1 -> 2 -> 3<br/>(edge=3, red=1)<br/>LB = 39 [PRUNED >= 35]"]
    A --> E["1 -> 2 -> 4<br/>(edge=0, red=0)<br/>LB = 35"]
    E --> F["Tour: 1 -> 2 -> 4 -> 3 -> 1<br/>Actual Cost = 10+10+9+6 = 35 OPTIMAL"]
```

**Independent brute-force check of all $3! = 6$ tours:**
`1-2-4-3-1 = 35` ✓ | `1-2-3-4-1 = 39` | `1-3-4-2-1 = 40` | `1-4-2-3-1 = 43` | `1-3-2-4-1 = 46` | `1-4-3-2-1 = 47`.

*(Contrast: **Held–Karp DP** solves exact TSP in $O(n^2 2^n)$ worst-case time; Reduced-Cost B&B is worst-case $O(n!)$ but prunes heavily in practice on small/structured instances.)*

---

### 13. 0/1 Knapsack using Branch and Bound (supporting example)

Sort items **descending by $p_i / w_i$**. At each node `(idx, profit, weight)`, compute the **fractional-knapsack upper bound `UB`**. Branch include/exclude on item `idx`, pruning whenever `UB <= bestProfit`.

**Example:** `P = [40, 30, 50, 10]`, `W = [2, 5, 10, 5]`, `cap = 16` (ratios: `20, 6, 5, 2`):
- Root: `UB = 40 + 30 + 50*(9/10) = 115`.
- Include item 1 (`w=2, p=40, UB=115`) vs Exclude item 1 (`UB = 30 + 50 + 10 = 82`).
- From Include 1:
  - Include 2 (`w=7, p=70, UB=115`) → Include 3 (`w=17 > 16`, **infeasible!**) vs Exclude 3 (`w=7, p=70, UB=80`) → Include 4 gives feasible **`best = 80`**.
  - Exclude 2 (`w=2, p=40, UB=98`) → Include 3 (`w=12, p=90, UB=98`) → Exclude 4 gives **`best = 90`!** (Include 4 gives `w=17 > 16`).
- Now Exclude 1 (`UB = 82 <= 90`) → **PRUNED!** Optimal profit = **`90`** (items `{1, 3}`).

---

## Part D — Master Algorithm Design Technique Comparison

| Paradigm | Core idea | Subproblems | Optimality | Typical problems |
| --- | --- | --- | --- | --- |
| Brute Force | Try every candidate | None | Always (slow) | Tiny $n$ verification |
| Divide & Conquer | Split, recurse, combine | **Independent** | Always | Merge/Quick Sort, Strassen, Convex Hull |
| Greedy | Locally best irrevocable choice | One subproblem | Needs greedy-choice property | Fractional Knapsack, Prim, Kruskal, Dijkstra ≥ 0 |
| Dynamic Programming | Store & reuse overlapping states | **Overlapping** | Optimal substructure | 0/1 Knapsack, Floyd–Warshall, Resource Alloc. |
| Backtracking | DFS + feasibility pruning | State-space tree | Finds all / valid solutions | N-Queens, Graph Coloring, Hamiltonian, SoS |
| Branch & Bound | Optimization + optimistic bound | State-space tree | Always optimal (valid bound) | TSP, 0/1 Knapsack optimization |

```mermaid
flowchart TD
    accTitle: Algorithm design technique decision guide
    accDescr: Heuristic guide helping identify which paradigm fits a problem based on optimality, subproblem independence vs overlap, greedy choice, and pruning/bounding.
    S["Problem"] --> Q1{"Can split into<br/>independent parts?"}
    Q1 -->|"Yes"| DC["Divide & Conquer"]
    Q1 -->|"No"| Q2{"Local best choice<br/>provably optimal?"}
    Q2 -->|"Yes"| GR["Greedy"]
    Q2 -->|"No"| Q3{"Overlapping subproblems<br/>+ optimal substructure?"}
    Q3 -->|"Yes"| DP["Dynamic Programming"]
    Q3 -->|"No"| Q4{"Constraint satisfaction<br/>or optimization?"}
    Q4 -->|"Constraints"| BT["Backtracking"]
    Q4 -->|"Optimization"| BB["Branch & Bound"]
```

*(Note: This flowchart is a practical heuristic guide, not a formal proof — some problems like 0/1 Knapsack can be solved by either DP or Branch & Bound!)*

---

## End-of-Unit Revision and Practice

### Quick revision
DP reuses **overlapping subproblems** (0/1 Knapsack $\Theta(nW)$, Warshall/Floyd $\Theta(V^3)$, Resource Allocation $\Theta(mR^2)$). Backtracking uses DFS **Choose–Explore–Undo** with feasibility pruning (N-Queens, $m$-Coloring, Hamiltonian, Sum of Subsets). Branch & Bound adds **optimistic bounds** (`LB` for min, `UB` for max) to prune suboptimal optimization branches (TSP Reduced Cost Matrix).

### Complexity reference
0/1 Knapsack $\Theta(nW)$ | Warshall $\Theta(V^3)$ | Floyd–Warshall $\Theta(V^3)$ | Resource Alloc $\Theta(mR^2)$ | N-Queens $O(N!)$ | $m$-Coloring $O(m^V)$ | Hamiltonian $O(V!)$ | Sum of Subsets $O(2^n)$ | TSP B&B $O(n!)$ worst (pruned).

### Algorithm recognition
1. All-pairs shortest paths with negative edge weights → **Floyd–Warshall**.
2. Find if a valid 3-coloring exists → **Backtracking ($m$-Coloring)**.
3. Find minimum-cost tour visiting every city once using matrix reduction → **TSP Branch & Bound**.

### Important comparisons
- **Greedy vs DP**, **Warshall vs Floyd**, **Backtracking vs Branch & Bound**, **Hamiltonian vs Eulerian cycle**, **Fractional vs 0/1 vs Unbounded Knapsack**.

### Short-answer questions
1. Define Branch and Bound with an example. (`PYQ: 2024–25, Q1(f)`)
2. Why is 0/1 Knapsack called *pseudo-polynomial*?
3. Why must the `k` loop be outermost in Floyd–Warshall?
4. Distinguish live node, dead node, and E-node.

### Long-answer questions
1. Solve 0/1 Knapsack (`n=4, W=8, P={1,2,5,6}, W={2,3,4,5}`) with full DP table. (`PYQ: 2024–25, Q6(b)`)
2. Write Floyd–Warshall and Warshall algorithms with complexity. (`PYQ: 2024–25, Q2(d)`)
3. Draw the 4-Queens state-space tree. (`PYQ: 2024–25, Q6(a)`)
4. Explain TSP using Reduced Cost Matrix Branch and Bound. (`PYQ: 2025–26, Q6(a)`)

### Numerical practice (Levels 1–3)
- **Level 1:** Compute the row-reduction lower bound of `[[∞, 4, 7], [6, ∞, 2], [3, 5, ∞]]` (`PYQ: 2025–26, Q6(b)` style!).
- **Level 2:** Solve 0/1 Knapsack from `PYQ: 2025–26, Q5(a)`: `P=[60,100,120,90,75,45], W=[5,10,15,20,35,40], cap=50`.
- **Level 3:** Why does Sum-of-Subsets pruning `cur_sum + s[idx] > target` fail if `S = {-3, 5, 6}` and `target = 3`?

> [!tip]- Check your answers
> - Level 1: Row mins `4, 2, 3` → sum **`9`**. After subtracting rows: `[[∞,0,3],[4,∞,0],[0,2,∞]]` (col mins all `0`, so total `LB = 9`).
> - Level 2: Take items **`{1, 2, 3, 4}`** (`w = 5+10+15+20 = 50`, profit = `60+100+120+90 =` **`370`**!).
> - Level 3: Adding `5` then `6` gives `11 > 3`, yet adding `-3` later drops it; even worse, starting with `6 > 3` would falsely prune the valid subset **`{6, -3}`**!

### Verified PYQs
- **2024–25 BCS503:** Q1(f), Q2(d), Q6(a,b).
- **2025–26 BCS503:** Q3(b) *(MCM bonus)*, Q5(a), Q6(a,b).
- *Supporting overlap (KCS503 2023–24):* Q1(g), Q2(d), Q5(a,b), Q6(b).

### Common misconceptions
- Defining DP as just "recursion with an array" or calling $\Theta(nW)$ truly polynomial.
- Putting `k` innermost in Floyd–Warshall, or adding `INF + INF` causing integer overflow.
- Treating a B&B lower bound as the actual tour cost.
- Pruning negative-number Sum-of-Subsets branches when `sum > target`.

### Active recall
1. Reconstruct the 0/1 Knapsack recurrence and trace how to recover selected items from the table.
2. Explain all 3 B&B search orders (FIFO, LIFO, Least-Cost).
3. List both distinct solutions to 4-Queens.

### Self-assessment checklist
- [ ] Build & trace a full 0/1 Knapsack DP table and reconstruct items
- [ ] Execute Warshall and Floyd–Warshall matrix by matrix
- [ ] Draw 4-Queens state-space tree and Sum-of-Subsets pruned tree
- [ ] Reduce a TSP cost matrix and compute child lower bounds + pruning
- [ ] Write 0/1 Knapsack, Warshall, Floyd–Warshall, N-Queens, Graph Coloring, Hamiltonian, and SoS in C
