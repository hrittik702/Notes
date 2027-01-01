---
type: unit
course: Design and Analysis of Algorithms
course_code: BCS503
credits: 4
unit: 5
priority: High
status: active
tags:
  - daa
  - bcs503
  - unit-5
aliases:
  - DAA Unit V
  - BCS503 Unit V
---

# Unit V — Advanced Algorithmic Topics

**Preparation priority: High (15% emphasis).** Unit V brings together algebraic computation, **Fast Fourier Transform (FFT)**, **string matching**, **NP-completeness**, **approximation algorithms**, and **randomized algorithms**. Mathematical prerequisites (complex roots of unity, modular rolling hashes, probability) are introduced right where needed, and all code implementations are in **Standard C (C11)**.

> [!info] Consistent notation
> $n$ = text length / polynomial size / vertices; $m$ = pattern length; $|\Sigma|$ = alphabet size; $q$ = prime modulus; $d$ = base/radix; $\omega_n = e^{+2\pi i / n}$ = principal $n$-th root of unity.

---

## Part A — Algebraic Computation and Fast Fourier Transform

### 1. Polynomials and Horner's Method

A degree-$(n-1)$ polynomial is represented by its **coefficient vector** $a = [a_0, a_1, \dots, a_{n-1}]$:
$$A(x) = a_0 + a_1 x + a_2 x^2 + \cdots + a_{n-1}x^{n-1}.$$

- **Polynomial addition:** Add corresponding coefficients → **$\Theta(n)$**.
- **Naive evaluation:** Compute each power $x^j$ from scratch → $\Theta(n^2)$ multiplications.
- **Horner's Method (nested factoring):** Evaluates $A(x)$ in **$\Theta(n)$** (exactly $n-1$ multiplications and $n-1$ additions!):
  $$A(x) = a_0 + x\big(a_1 + x(a_2 + \cdots + x a_{n-1})\big).$$
  - *Example:* $A(x) = 3 + 2x + 5x^2$ at $x = 2$: start `res = 5` → `5*2 + 2 = 12` → `12*2 + 3 =` **`27`** *(check: $3 + 4 + 20 = 27$)*.
- **Naive polynomial multiplication:** Every pair $(a_i, b_j)$ contributes $a_i b_j x^{i+j}$ → **$\Theta(n^2)$**. This quadratic bottleneck motivates FFT!

```c
// File: horner.c
#include <stdio.h>

double horner_eval(const double a[], int n, double x) {
    double res = a[n - 1];
    for (int i = n - 2; i >= 0; i--) {
        res = res * x + a[i];
    }
    return res;
}

int main(void) {
    double a[] = {3.0, 2.0, 5.0}; /* 3 + 2x + 5x^2 */
    printf("A(2) = %.1f\n", horner_eval(a, 3, 2.0));
    return 0;
}
```

### 2. Mathematical prerequisites for FFT

- **Complex number:** $z = a + bi$ where $i = \sqrt{-1}$; plotted at $(a, b)$ on the complex plane.
- **Euler's formula:** $e^{i\theta} = \cos\theta + i\sin\theta$ (a point at angle $\theta$ on the unit circle).
- **Principal $n$-th root of unity** *(consistent forward-DFT sign convention used below)*:
  $$\omega_n = e^{+2\pi i / n} = \cos\frac{2\pi}{n} + i\sin\frac{2\pi}{n}.$$
  Powers $\omega_n^0, \omega_n^1, \dots, \omega_n^{n-1}$ divide the unit circle into $n$ equal arcs. Two key identities power FFT:
  - **Cancellation:** $\omega_n^{k + n/2} = -\omega_n^k$ (opposite side of circle!).
  - **Halving:** $(\omega_n^k)^2 = \omega_{n/2}^k$.

![4th roots of unity on the complex unit circle](../../Resources/Attachments/BCS503/daa-roots-of-unity.svg)

### 3. DFT, Radix-2 FFT and Butterfly Operation

A degree-$(n-1)$ polynomial can also be represented by **$n$ distinct point-values** $\{(x_0, y_0), \dots, (x_{n-1}, y_{n-1})\}$. **Multiplying two polynomials in point-value form takes only $\Theta(n)$!**
- **DFT (Discrete Fourier Transform):** Evaluates $A(x)$ at the $n$ roots of unity: $y_k = A(\omega_n^k) = \sum_{j=0}^{n-1} a_j \omega_n^{kj}$. Doing this directly takes $\Theta(n^2)$.
- **FFT (Fast Fourier Transform):** Computes the **exact same DFT** in **$\Theta(n\log n)$** using divide-and-conquer! *(FFT is NOT a different transform — it is a faster algorithm for DFT.)*

**Radix-2 Cooley–Tukey split (requires $n$ = power of 2; zero-pad if needed):**
Split $A(x)$ into **even-indexed** and **odd-indexed** coefficients:
$$A(x) = A^{[0]}(x^2) + x \cdot A^{[1]}(x^2).$$
Using the Halving & Cancellation lemmas, compute both half-size DFTs $y^{[0]}$ and $y^{[1]}$, then combine with the **butterfly operation** ($k = 0, \dots, n/2 - 1$):
$$y_k = y_k^{[0]} + \omega_n^k\, y_k^{[1]}, \qquad y_{k + n/2} = y_k^{[0]} - \omega_n^k\, y_k^{[1]}.$$
Recurrence: $T(n) = 2T(n/2) + \Theta(n) \implies \mathbf{\Theta(n\log n)}$.

**Polynomial multiplication via FFT in $O(n\log n)$:**
1. Zero-pad both coefficient vectors to a power of 2 $N \ge 2n - 1$.
2. Forward FFT both vectors ($\Theta(N\log N)$).
3. Multiply point-values elementwise ($\Theta(N)$).
4. **Inverse FFT** (replace $\omega_N$ with $\omega_N^{-1}$ and divide each output by $N$) ($\Theta(N\log N)$).

**Complete verified 4-point FFT example:** $a = [1, 2, 3, 4]$, $n = 4$, $\omega_4 = e^{+i\pi/2} = i$:
- Even subsequence: $a^{[0]} = [1, 3]$ → 2-point DFT ($\omega_2 = -1$): $y^{[0]} = [1+3,\; 1-3] = \mathbf{[4, -2]}$.
- Odd subsequence: $a^{[1]} = [2, 4]$ → 2-point DFT: $y^{[1]} = [2+4,\; 2-4] = \mathbf{[6, -2]}$.
- Butterfly combinations:
  - $k = 0$ ($\omega_4^0 = 1$): $y_0 = 4 + 1(6) = \mathbf{10}$, $\quad y_2 = 4 - 1(6) = \mathbf{-2}$.
  - $k = 1$ ($\omega_4^1 = i$): $y_1 = -2 + i(-2) = \mathbf{-2 - 2i}$, $\quad y_3 = -2 - i(-2) = \mathbf{-2 + 2i}$.
- **Final DFT/FFT output:** **`[10, -2 - 2i, -2, -2 + 2i]`** *(matches direct DFT $y_k = \sum_{j=0}^3 a_j i^{kj}$ identically!)*.

```mermaid
flowchart LR
    accTitle: 4-point Radix-2 FFT butterfly flow
    accDescr: Even inputs [1,3] give [4,-2] and odd inputs [2,4] give [6,-2], then butterflies combine with twiddle factors 1 and i to yield [10, -2-2i, -2, -2+2i].
    E0["y0_even = 4"] -->|"+"| Y0["y0 = 10"]
    O0["y0_odd = 6 (x 1)"] -->|"+"| Y0
    E0 -->|"-"| Y2["y2 = -2"]
    O0 -->|"-"| Y2
    E1["y1_even = -2"] -->|"+"| Y1["y1 = -2 - 2i"]
    O1["y1_odd = -2 (x i)"] -->|"+"| Y1
    E1 -->|"-"| Y3["y3 = -2 + 2i"]
    O1 -->|"-"| Y3
```

**PYQ overlap:** `KCS503 2023–24, Q1(j)` (short note on FFT).

---

## Part B — String Matching

Given text $T[0..n-1]$ (length $n$) and pattern $P[0..m-1]$ (length $m \le n$), find all valid **shifts** $s \in [0, n-m]$ where $T[s..s+m-1] = P[0..m-1]$.

### 4. Naive String Matching

Tries every shift $s = 0, 1, \dots, n - m$ and compares characters left to right.
- **Complexity:** Worst case **$\Theta((n - m + 1)m) = O(nm)$** (e.g., `T = "aaaaab"`, `P = "aab"`). Space: $O(1)$.

```c
// File: naive_match.c
#include <stdio.h>
#include <string.h>

void naive_match(const char *T, const char *P) {
    int n = (int)strlen(T), m = (int)strlen(P);
    for (int s = 0; s <= n - m; s++) {
        int j = 0;
        while (j < m && T[s + j] == P[j]) j++;
        if (j == m) printf("Match at shift %d\n", s);
    }
}

int main(void) {
    naive_match("ababababa", "ababa");
    return 0;
}
```

### 5. Rabin–Karp Algorithm (Rolling Hash)

Converts each $m$-character window into an integer fingerprint mod a prime $q$ using radix $d$:
$$t_{s+1} = \Big(d\big(t_s - T[s]\cdot h\big) + T[s+m]\Big) \bmod q, \qquad h = d^{m-1} \bmod q.$$
Only when $t_s == p$ do we verify character-by-character — filtering out **spurious hits** (hash collisions where $t_s = p$ but $T[s..s+m-1] \ne P$).

**Complete verified rolling-hash trace:** `T = "2359023141526739921"`, `P = "31415"` ($d = 10, q = 13$):
- $h = 10^4 \bmod 13 = \mathbf{3}$, pattern hash $p = 31415 \bmod 13 = \mathbf{7}$.
- Selected shifts:
  - `s=0` (`"23590"`): `hash = 8` (skip)
  - `s=5` (`"23141"`): `hash = 1` (skip)
  - **`s=6` (`"31415"`): `hash = 7` → verify chars → MATCH!**
  - **`s=12` (`"67399"`): `hash = 7` → verify chars → SPURIOUS HIT!**
  - `s=14` (`"39921"`): `hash = 11` (skip).

**Worked PYQ (`2025–26, Q7(a) — 7 marks`).** Searching pattern length $m = 4$ in text length $n = 15$:
- Number of text windows = $n - m + 1 = 15 - 4 + 1 = \mathbf{12}$ (**1** initial window hash + **11** rolling updates).
- Plus **1** initial pattern hash → **$13$ total hash computations** *(state both numbers clearly!)*.

- **Complexity:** Expected **$O(n + m)$** (few collisions), worst case **$O(nm)$** (if every window collides).

```c
// File: rabin_karp.c
#include <stdio.h>
#include <string.h>

void rabin_karp(const char *T, const char *P, int d, int q) {
    int n = (int)strlen(T), m = (int)strlen(P);
    if (m == 0 || m > n) return;
    int h = 1;
    for (int i = 0; i < m - 1; i++) h = (h * d) % q;
    int p = 0, t = 0;
    for (int i = 0; i < m; i++) {
        p = (d * p + (unsigned char)P[i]) % q;
        t = (d * t + (unsigned char)T[i]) % q;
    }
    for (int s = 0; s <= n - m; s++) {
        if (p == t && strncmp(T + s, P, (size_t)m) == 0) {
            printf("Match at shift %d\n", s);
        }
        if (s < n - m) {
            t = (d * (t - (unsigned char)T[s] * h) + (unsigned char)T[s + m]) % q;
            if (t < 0) t += q;
        }
    }
}

int main(void) {
    rabin_karp("2359023141526739921", "31415", 10, 13);
    return 0;
}
```

### 6. Knuth–Morris–Pratt (KMP) Algorithm (`PYQ: 2024–25, Q7(b)`)

Naive matching throws away matched characters and rewinds the text pointer. **KMP never moves the text pointer `i` backward!** It preprocesses pattern `P` into the **LPS / prefix function array $\pi[0..m-1]$**, where `lps[q]` = length of the **longest proper prefix** of `P[0..q]` that is also a **suffix** of `P[0..q]`.

**Why $O(n + m)$?** Text index `i` increases monotonically ($n$ steps); mismatch fallback `j = lps[j - 1]` strictly decreases `j`, which can happen at most as many times as `j` was incremented ($\le n$). Preprocessing is $O(m)$ by the exact same amortized argument → **$\Theta(n + m)$ worst case!**

**Complete verified PYQ (`2024–25, Q7(b) — 7 marks`).** Compute $\pi$ (0-indexed `lps`) for **`P = "ababbabbabbababbabb"`** ($m = 19$):

| `i` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `P[i]` | `a` | `b` | `a` | `b` | `b` | `a` | `b` | `b` | `a` | `b` | `b` | `a` | `b` | `a` | `b` | `b` | `a` | `b` | `b` |
| **`lps[i]`** | **0** | **0** | **1** | **2** | **0** | **1** | **2** | **0** | **1** | **2** | **0** | **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** |

*(Key jump: at `i=13` (`'a'`), `P[11..13]="aba"` extends `P[0..2]="aba"` giving `3`, and continues matching `b,b,a,b,b` right through `lps[18] = 8`!)*

**Overlapping-match trace:** `T = "ababababa"`, `P = "ababa"` (`lps = [0, 0, 1, 2, 3]`):
- First match ends at `i=4` (**shift `0`**). Set `j = lps[4] = 3` (keeps `"aba"` matched!).
- Continue `i=5..6`: matches `'b','a'` → **shift `2`**! Reset `j = lps[4] = 3`.
- Continue `i=7..8`: matches `'b','a'` → **shift `4`**!

**Standard C11 implementation (`kmp.c`):**

```c
// File: kmp.c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void compute_lps(const char *P, int m, int lps[]) {
    lps[0] = 0;
    int len = 0;
    for (int i = 1; i < m; i++) {
        while (len > 0 && P[i] != P[len]) len = lps[len - 1];
        if (P[i] == P[len]) len++;
        lps[i] = len;
    }
}

void kmp_search(const char *T, const char *P) {
    int n = (int)strlen(T), m = (int)strlen(P);
    if (m == 0) return;
    int *lps = (int *)malloc((size_t)m * sizeof(int));
    if (!lps) return;
    compute_lps(P, m, lps);

    int j = 0;
    for (int i = 0; i < n; i++) {
        while (j > 0 && T[i] != P[j]) j = lps[j - 1];
        if (T[i] == P[j]) j++;
        if (j == m) {
            printf("Match at shift %d\n", i - m + 1);
            j = lps[j - 1]; /* allow overlapping matches */
        }
    }
    free(lps);
}

int main(void) {
    kmp_search("ababababa", "ababa");
    return 0;
}
```

### 7. Finite Automata String Matching & Boyer–Moore Note

**Finite Automaton Matcher:** Builds a DFA with states $0, 1, \dots, m$ (accepting state = $m$, equal to matched prefix length). Transition $\delta(q, c)$ is the length of the longest prefix of $P$ that is a suffix of $P[0..q-1]c$.
- **Transition table for `P = "abab"` over $\Sigma = \{a, b\}$:**

| State `q` | Prefix matched | On `'a'` | On `'b'` |
| :-: | --- | :-: | :-: |
| `0` | `""` | `1` | `0` |
| `1` | `"a"` | `1` | `2` |
| `2` | `"ab"` | `3` | `0` |
| `3` | `"aba"` | `1` | `4` *(accept!)* |
| `4` | `"abab"` | `3` | `0` |

```mermaid
stateDiagram-v2
    accTitle: Finite automaton for pattern abab
    accDescr: States 0 through 4 track matched prefix length of abab; state 4 accepts, and reading a from state 4 returns to state 3 to allow overlaps.
    [*] --> q0
    q0 --> q1: a
    q0 --> q0: b
    q1 --> q1: a
    q1 --> q2: b
    q2 --> q3: a
    q2 --> q0: b
    q3 --> q1: a
    q3 --> q4: b (MATCH)
    q4 --> q3: a
    q4 --> q0: b
```

- **Complexity:** Preprocessing $O(m|\Sigma|)$ (or $O(m^3|\Sigma|)$ naive), scan **$\Theta(n)$** (exactly 1 transition per text char!).

**Boyer–Moore heuristics (`PYQ: 2025–26, Q7(b) — 7 marks`):** Compares pattern **right-to-left** and shifts forward by the max of two heuristics on mismatch:
1. **Bad-Character heuristic:** Aligns the mismatched text char with its *last occurrence* inside the pattern (or shifts past it if absent).
2. **Good-Suffix heuristic:** Shifts the pattern to align the already-matched suffix with its previous occurrence in the pattern (or matching prefix). Sublinear average time on large alphabets!

| Algorithm | Preprocessing | Matching time | Aux. Space | Key strength / flaw |
| --- | :-: | :-: | :-: | --- |
| Naive | $O(1)$ | $O((n-m+1)m)$ | $O(1)$ | Simplest; slow on repetitive text |
| Rabin–Karp | $\Theta(m)$ | $O(n+m)$ exp., $O(nm)$ worst | $O(1)$ | Great for multi-pattern search; collisions |
| KMP | $\Theta(m)$ | **$\Theta(n)$** worst | $\Theta(m)$ | Guaranteed linear, no rewind |
| Finite Automaton | $O(m\|\Sigma\|)$ | **$\Theta(n)$** worst | $O(m\|\Sigma\|)$ | 1 op/char; large table if $\|\Sigma\|$ huge |
| Boyer–Moore | $O(m + \|\Sigma\|)$ | $O(n/m)$ best, $O(nm)$ worst* | $O(m + \|\Sigma\|)$ | Fast in practice on natural text |

*(\*With Galil rule, Boyer–Moore worst case is $O(n)$.)*

---

## Part C — Complexity Theory and NP-Completeness

### 8. Decision problems, certificates and complexity classes

- **Decision problem:** Yes/No answer (e.g., *"Does graph $G$ have a Vertex Cover of size $\le k$?"*). **Optimization problem:** Find minimum/maximum value.
- **Deterministic vs Nondeterministic:** Deterministic machines follow one unique step at each transition. *Nondeterminism* is a theoretical model that can "guess" a candidate certificate and verify it — it is **NOT** ordinary randomness!
- **Polynomial-time verifiability (`PYQ: 2025–26, Q1(g) — 2 marks`):** Given an input instance $x$ and a candidate solution (**certificate** $y$), a deterministic verifier checks in time **polynomial in $|x|$** whether $y$ proves $x$ is a **YES** instance.

| Class | Definition | Key example |
| --- | --- | --- |
| **P** | Decision problems **solvable** in polynomial time deterministically | Sorting, Shortest Path, MST, 2-SAT |
| **NP** | Decision problems whose **YES-instances have polynomial-time verifiable certificates** *(so $P \subseteq NP$!)* | SAT, Clique, Vertex Cover, Hamiltonian Cycle |
| **NP-Hard** | At least as hard as **every** problem in NP (every $L \in NP$ reduces to it in poly-time). Need **NOT** be in NP! | Optimization TSP, Halting Problem (undecidable!) |
| **NP-Complete (NPC)** | **Both in NP AND NP-Hard** (the hardest problems *inside* NP) | SAT, 3-SAT, Clique, Vertex Cover, Subset Sum |

```mermaid
flowchart TB
    accTitle: Complexity classes P, NP, NP-Hard and NP-Complete (assuming P != NP)
    accDescr: Assuming P is not equal to NP, P sits inside NP, NP-Complete is the intersection of NP and NP-Hard, and NP-Hard extends outside NP (e.g. Halting Problem).
    subgraph NPH["NP-Hard (at least as hard as all of NP)"]
        OUT["Outside NP:<br/>Halting Problem, Optimization TSP"]
        NPC["NP-Complete = NP intersect NP-Hard<br/>SAT, 3-SAT, Clique, Vertex Cover, TSP-Decision"]
    end
    subgraph NP["NP (poly-time verifiable)"]
        P["P (poly-time solvable)<br/>Sorting, Dijkstra, MST"]
        NPC2["(same NPC region)"]
    end
```

> [!warning] Five NP myths to AVOID in exams
> 1. **NP does NOT mean "Non-Polynomial"!** It stands for **Nondeterministic Polynomial** time.
> 2. **Not all NP problems are hard** — every problem in P is also in NP.
> 3. **NP-Hard problems do NOT have to be in NP** (e.g., Halting Problem is undecidable yet NP-Hard).
> 4. **NP-Complete problems are NOT proven to require exponential time** — only *believed* to!
> 5. **$P \ne NP$ is STILL AN OPEN, UNPROVEN QUESTION.** *(If anyone solves even one NPC problem in polynomial time, then $P = NP$ immediately!)*

### 9. Polynomial-time reductions and Cook–Levin Theorem

To prove a new target problem **$B$ is NP-Complete**:
1. Prove **$B \in NP$** (describe a short certificate + polynomial-time verifier).
2. Pick a **known NP-Complete problem $A$** and construct a **polynomial-time reduction $A \le_p B$** such that $x \in A \iff f(x) \in B$.

> [!important] Reduction direction matters!
> Always reduce **KNOWN-HARD $A \longrightarrow$ TARGET $B$** ($A \le_p B$). Reducing target $B$ to a known hard problem proves nothing useful (even sorting can be reduced to SAT!).

```mermaid
flowchart LR
    accTitle: Polynomial-time reduction direction
    accDescr: To prove target B is NP-Hard, transform an instance x of a known NP-Complete problem A into instance f(x) of B in polynomial time so x is YES in A iff f(x) is YES in B.
    X["Instance x of<br/>KNOWN NP-Complete A"] -->|"Poly-time transform f"| FX["Instance f(x) of<br/>TARGET B"]
    FX -->|"YES iff x is YES"| RES["Therefore B is at least as hard as A!"]
```

- **Cook–Levin Theorem:** **Boolean Satisfiability (SAT)** was the *first* problem proved NP-Complete by reducing every problem in NP directly to a Boolean formula simulating a nondeterministic Turing machine. Every subsequent NPC proof reduces from SAT or one of its descendants!

| NP-Complete Problem (Decision form) | Certificate for YES-instance | Optimization counterpart |
| --- | --- | --- |
| **SAT** | Truth assignment satisfying formula | — |
| **3-SAT** | Truth assignment (3 literals per clause) | MAX-3-SAT |
| **CLIQUE** (clique of size $\ge k$) | Subset of $k$ mutually adjacent vertices | Max Clique |
| **VERTEX-COVER** (cover of size $\le k$) | Subset of $k$ vertices touching every edge | Min Vertex Cover |
| **HAMILTONIAN-CYCLE** | Ordering of all $V$ vertices forming a cycle | — |
| **SUBSET-SUM** (subset summing to $T$) | Chosen subset of indices | — |
| **TSP-Decision** (tour of cost $\le B$) | Permutation of cities of total cost $\le B$ | Min-cost TSP |

**Complete worked reduction: $\text{CLIQUE} \le_p \text{VERTEX-COVER}$ via Graph Complement $\bar{G}$:**
Given $\langle G=(V,E),\, k\rangle$, construct the **complement graph $\bar{G}=(V,\bar{E})$** (where $(u,v) \in \bar{E} \iff (u,v) \notin E$) in $O(V^2)$ time, and ask whether $\bar{G}$ has a Vertex Cover of size **$k' = |V| - k$**.
- **Proof:** $K \subseteq V$ is a clique of size $k$ in $G$ $\iff$ no two vertices in $K$ have an edge in $\bar{G}$ $\iff$ every edge of $\bar{G}$ has at least one endpoint in **$V \setminus K$** $\iff$ $V \setminus K$ is a vertex cover of size $|V| - k$ in $\bar{G}$!
- **Example ($|V|=5, k=3$):** If `{1,2,3}` is a triangle (3-clique) in $G$, then `{1,2,3}` has zero internal edges in $\bar{G}$, so `{4, 5}` (size $5 - 3 = 2$) covers **every** edge of $\bar{G}$!

**PYQ:** 2024–25, Q7(a) — 7 marks (P, NP, NPC, NP-Hard relationships). **PYQ:** 2025–26, Q1(g) — 2 marks (poly-time verifiability).

---

## Part D — Approximation Algorithms

### 10. Approximation ratio, Vertex Cover and Metric TSP

When a problem is NP-Hard, exact solvers can take exponential time. An **approximation algorithm** runs in **polynomial time** and guarantees a solution within a proven **approximation ratio $\rho(n) \ge 1$**:
- Minimization: $C / C^* \le \rho(n)$; Maximization: $C^* / C \le \rho(n)$ *(where $C^*$ is the true optimum)*.
- **PTAS** achieves $(1+\epsilon)$ in poly-time for fixed $\epsilon > 0$; **FPTAS** is also polynomial in $1/\epsilon$.
- *(A **heuristic** may give good answers in practice but has **no proven worst-case bound**!)*

#### A. Vertex Cover 2-Approximation (`PYQ: 2024–25, Q2(e) — 7 marks`)

1. Initialize cover $C = \emptyset$.
2. While uncovered edges remain: pick **any** uncovered edge $(u, v)$, **add BOTH $u$ and $v$ to $C$**, and delete all edges incident to $u$ or $v$.

- **Proof of 2-approximation:** The picked edges form a **matching $M$** (no two share an endpoint). Any optimal cover $C^*$ must include **at least 1 endpoint** from every edge in $M$, so $|C^*| \ge |M|$. Our algorithm adds **2 endpoints** per edge in $M$:
  $$|C| = 2|M| \le \mathbf{2\,|C^*|}.$$
- **Worked example:** Edges `{(1,2), (2,3), (3,4), (4,5), (5,6)}`:
  - Pick `(1,2)` → add `1, 2` (covers `(1,2), (2,3)`).
  - Remaining `(3,4), (4,5), (5,6)` → pick `(3,4)` → add `3, 4` (covers `(3,4), (4,5)`).
  - Remaining `(5,6)` → pick `(5,6)` → add `5, 6`.
  - Cover $C = \{1,2,3,4,5,6\}$ (size **6**). Optimal cover is $\{2,4,5\}$ or $\{2,3,5\}$ (size **3**). Ratio $= 6 / 3 = \mathbf{2.0 \le 2}$!

#### B. Metric TSP 2-Approximation

**Required assumption:** Edge weights satisfy the **triangle inequality** $c(u, w) \le c(u, v) + c(v, w)$ (otherwise **no** constant-factor polynomial approximation exists unless $P = NP$!).
1. Build an **MST** $T$ of $G$ (Prim/Kruskal).
2. Perform a **preorder DFS traversal** of $T$ (visits every edge twice → cost $2c(T)$).
3. **Shortcut** repeated vertices to return to start.

- **Proof:** Dropping one edge from optimal tour $H^*$ leaves a spanning tree, so $c(T) \le c(H^*)$. Full walk $= 2c(T) \le 2c(H^*)$. By triangle inequality, shortcutting never increases cost $\implies \mathbf{c(H) \le 2\,c(H^*)}$.
- **4-city example (Euclidean square side `1`, diag `√2 ≈ 1.41`):** MST has 3 sides (`cost = 3`). Preorder `A→B→C→D→A` (`cost = 4`, optimal = `4` → ratio `1.0 ≤ 2`).

---

## Part E — Randomized Algorithms

### 11. Las Vegas vs Monte Carlo (`PYQ: 2024–25, Q1(g) — 2 marks`)

A **randomized algorithm** makes **internal random choices** during execution (distinct from average-case analysis over random *inputs*!).

```mermaid
flowchart LR
    accTitle: Randomized algorithm classification
    accDescr: Las Vegas algorithms always output the correct answer with randomized runtime (e.g., Randomized QuickSort); Monte Carlo algorithms run in bounded time with bounded error probability (e.g., Miller-Rabin).
    R["Randomized<br/>Algorithms"] --> LV["Las Vegas<br/>ALWAYS correct,<br/>random running time"]
    R --> MC["Monte Carlo<br/>Bounded running time,<br/>small error probability"]
    LV --> LVE["Randomized QuickSort<br/>E[T] = O(n log n)"]
    MC --> MCE["Repeated trial error reduction:<br/>Pr[all k fail] <= (1/2)^k"]
```

| Property | **Las Vegas** | **Monte Carlo** |
| --- | --- | --- |
| Correctness | **Always correct** upon termination | May return wrong answer with small prob. $\epsilon$ |
| Running time | Random variable (bounded *expected* time) | Typically **deterministic / bounded** |
| Example | **Randomized QuickSort** (random pivot: $O(n\log n)$ expected, $O(n^2)$ worst still possible!) | **Miller–Rabin** primality test, randomized min-cut |

**Boosting success probability (Monte Carlo):** If one run has one-sided error probability $\le 1/2$ (e.g., might falsely say "prime" for a composite, never calls a prime "composite"), running **$k$ independent trials** reduces error probability to **$\le (1/2)^k$** (for $k = 20$, error $< 10^{-6}$!). *(Caveat: randomized algorithms do not always beat the best deterministic algorithms — they often simplify design or eliminate adversarial worst-case inputs.)*

---

## End-of-Unit Revision and Practice

### Quick revision
Horner evaluates polynomials in $\Theta(n)$. Radix-2 FFT computes the DFT in $\Theta(n\log n)$ via butterfly operations on roots of unity. KMP achieves worst-case $\Theta(n+m)$ via `lps`; Rabin–Karp uses rolling hashes (check spurious hits!); Finite Automata scan in $\Theta(n)$. `P ⊆ NP`; `NPC = NP ∩ NP-Hard`; prove NPC via `A ≤p B`. Vertex Cover & Metric TSP have 2-approximations. Las Vegas = always right; Monte Carlo = bounded time, small error.

### Complexity reference
Horner $\Theta(n)$ | FFT $\Theta(n\log n)$ | Poly mult via FFT $\Theta(n\log n)$ | Naive match $O(nm)$ | Rabin–Karp $O(n+m)$ exp. | KMP $\Theta(n+m)$ | FA scan $\Theta(n)$ | Vertex Cover 2-approx $O(V+E)$ | Metric TSP 2-approx $O(V^2)$ / $O(E\log V)$ | Rand. QuickSort $O(n\log n)$ exp.

### Algorithm recognition
1. Exact linear-time substring search with zero backtracking → **KMP**.
2. Multiply two degree-100,000 polynomials quickly → **FFT**.
3. Prove a new decision problem is NP-Complete → **Show in NP + reduce known NPC → target**.

### Important comparisons
- **DFT vs FFT**, **Naive vs Rabin–Karp vs KMP vs Finite Automaton vs Boyer–Moore**, **P vs NP vs NP-Hard vs NP-Complete**, **Las Vegas vs Monte Carlo**, **Heuristic vs Approximation**.

### Short-answer questions
1. Define polynomial-time verifiability. (`PYQ: 2025–26, Q1(g)`)
2. Define randomized algorithms and name two examples. (`PYQ: 2024–25, Q1(g)`)
3. What is a spurious hit in Rabin–Karp?
4. Why does Metric TSP 2-approximation require the triangle inequality?

### Long-answer questions
1. Compute KMP prefix function $\pi$ for `ababbabbabbababbabb`. (`PYQ: 2024–25, Q7(b)`)
2. Explain P, NP, NP-Complete and NP-Hard and their relationships. (`PYQ: 2024–25, Q7(a)`)
3. Explain Vertex Cover and its 2-approximation algorithm with proof. (`PYQ: 2024–25, Q2(e)`)
4. Explain Boyer–Moore bad-character and good-suffix heuristics. (`PYQ: 2025–26, Q7(b)`)

### Numerical practice (Levels 1–3)
- **Level 1:** Evaluate $P(x) = 2 + 3x + x^2 + 4x^3$ at $x = 2$ using Horner's method.
- **Level 2:** Compute the KMP `lps` array for `P = "aabaabaaa"`.
- **Level 3:** If a Monte Carlo algorithm has independent error probability $\le 1/3$ per run, how many runs guarantee total error $\le 1/81$?

> [!tip]- Check your answers
> - Level 1: `4` → `4*2+1=9` → `9*2+3=21` → `21*2+2=` **`44`**.
> - Level 2: `P = a,a,b,a,a,b,a,a,a` → `lps =` **`[0, 1, 0, 1, 2, 3, 4, 5, 2]`**.
> - Level 3: $(1/3)^k \le 1/81 = (1/3)^4 \implies$ **$k = 4$** independent runs.

### Verified PYQs
- **2024–25 BCS503:** Q1(g), Q2(e), Q7(a,b).
- **2025–26 BCS503:** Q1(g), Q7(a,b).
- *Supporting overlap (KCS503 2023–24):* Q1(i,j), Q2(e), Q7(a,b).

### Common misconceptions
- Saying NP stands for "Non-Polynomial."
- Reducing target problem `B` to known NPC `A` instead of `A ≤p B`.
- Skipping character verification when hashes match in Rabin–Karp.
- Thinking FFT produces a *different* transform than DFT.

### Active recall
1. Draw the 4-point FFT butterfly for `[1, 2, 3, 4]` from memory.
2. Prove the Clique $\le_p$ Vertex Cover equivalence using $\bar{G}$.
3. Prove the 2-approximation guarantee for Vertex Cover using a maximal matching.

### Self-assessment checklist
- [ ] Evaluate polynomials with Horner's method and perform a 4-point FFT
- [ ] Compute Rabin–Karp rolling hashes and KMP LPS arrays by hand
- [ ] Implement Naive, Rabin–Karp, and KMP string matching in C
- [ ] Explain P, NP, NP-Hard, NP-Complete, Cook–Levin, and Clique → Vertex Cover
- [ ] Prove 2-approximation bounds for Vertex Cover and Metric TSP and distinguish Las Vegas vs Monte Carlo
