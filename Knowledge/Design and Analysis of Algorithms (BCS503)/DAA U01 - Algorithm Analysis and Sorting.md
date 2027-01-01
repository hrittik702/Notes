---
type: unit
course: Design and Analysis of Algorithms
course_code: BCS503
credits: 4
unit: 1
priority: Very high
status: active
tags:
  - daa
  - bcs503
  - unit-1
aliases:
  - DAA Unit I
  - BCS503 Unit I
---

# Unit I — Algorithm Analysis and Sorting

**Preparation priority: Very high (20% emphasis).** Unit I builds the mathematical foundation used throughout BCS503 — asymptotic notation, recurrence solving, and classical + linear-time sorting. Every code implementation in this knowledge base is written in **Standard C (C11)** for direct exam reproducibility.

> [!info] Consistent notation across Units I–V
> $n$ = number of input elements; $k$ = key range or number of buckets; $d$ = number of digits; $b$ = radix/base; $T(n)$ = running-time recurrence.

---

## Part A — Introduction to Algorithms and Performance Measurement

### 1. Algorithms, characteristics and design steps

An **algorithm** is a finite, unambiguous sequence of effective steps that transforms valid input into the required output. An **algorithm** is the language-independent *logic*; a **program** is its concrete implementation in a language such as C.

| Characteristic | Meaning |
| --- | --- |
| **Input** | Zero or more well-specified inputs |
| **Output** | At least one result produced |
| **Definiteness** | Every instruction is unambiguous and precisely defined |
| **Finiteness** | Always terminates after a finite number of steps |
| **Effectiveness** | Each step is basic enough to be carried out finitely in principle |
| **Correctness** | Produces the required output for every valid input |

**Basic steps to design an algorithm:** (1) Understand the problem & constraints → (2) Decide the computational model & data structures → (3) Choose a design paradigm (brute force, divide-and-conquer, greedy, DP, backtracking, branch-and-bound) → (4) Express steps in pseudocode → (5) Prove correctness → (6) Analyze time & space complexity → (7) Implement and test in C.

**PYQ:** 2024–25, Q1(a) — 2 marks (define algorithm, design techniques); Q1(b) — 2 marks (steps to design). **PYQ:** 2025–26, Q1(a) — 2 marks (define algorithm & characteristics).

### 2. Theoretical analysis vs empirical benchmarking

```mermaid
flowchart LR
    accTitle: Algorithm analysis workflow
    accDescr: Start from the problem and input size n, identify the basic operation, count executions as T(n), simplify to asymptotic bounds, and optionally benchmark on real hardware.
    P["Problem &<br/>Input size n"] --> B["Identify basic<br/>operation"]
    B --> C["Count steps /<br/>form T(n)"]
    C --> A["Asymptotic bound<br/>O, Omega, Theta"]
    A --> E["Empirical test<br/>(timing in C)"]
```

| Aspect | Theoretical analysis | Empirical measurement (benchmarking) |
| --- | --- | --- |
| Method | Mathematical operation counting | Executing compiled code and timing it |
| Hardware dependence | Independent of CPU, RAM, compiler | Strongly depends on machine, cache, compiler flags |
| When possible | Before coding | Requires finished implementation |
| Output | Growth rate, e.g., $\Theta(n\log n)$ | Observed time, e.g., `18 ms` |

Counting fundamental operations (comparisons, swaps, multiplications) reveals **scalability** regardless of hardware. A quadratic algorithm can look faster at $n = 10$ than an $O(n\log n)$ algorithm due to smaller constants, yet lose badly at $n = 10{,}000$.

---

## Part B — Complexity Analysis and Growth of Functions

### 3. Mathematical prerequisites (quick toolkit)

Before deriving complexities, keep these identities handy:
- **Logarithms:** $\log_2 n = k \iff 2^k = n$. Rules: $\log(ab) = \log a + \log b$, $\log(a^k) = k\log a$, change of base $\log_b n = \frac{\log_2 n}{\log_2 b}$ (so $\log$ bases differ only by a constant factor inside $\Theta$).
- **Arithmetic series:** $\sum_{i=1}^{n} i = \frac{n(n+1)}{2} = \Theta(n^2)$.
- **Geometric series:** $\sum_{i=0}^{k} r^i = \frac{r^{k+1}-1}{r-1}$ ($r \ne 1$); for $0 < r < 1$, $\sum_{i=0}^{\infty} r^i = \frac{1}{1-r}$.
- **Factorials:** $n! = n(n-1)\cdots 1$. Stirling's bound gives $\log_2(n!) = \Theta(n\log n)$.
- **Mathematical induction:** (1) Prove base case $n = n_0$; (2) Assume statement holds for $k$ (or all $< n$); (3) Prove it holds for $k+1$ (or $n$).

### 4. Time, space, auxiliary space and case analysis

- **Time complexity:** How the count of basic operations grows with input size $n$.
- **Total space complexity:** $\text{Input Space} + \text{Auxiliary Space}$.
- **Auxiliary space:** *Extra* memory allocated by the algorithm (variables, temporary arrays, recursion call stack), **excluding** the input array itself.
- **Best case:** Minimum work among all inputs of size $n$ (e.g., Linear Search finding target at index 0 → $1$ comparison).
- **Worst case:** Maximum work among all inputs of size $n$ (Linear Search absent → $n$ comparisons).
- **Average case:** Expected work over inputs of size $n$ **under a stated input probability distribution** (e.g., Linear Search when target is present with uniform probability → $\frac{n+1}{2} = \Theta(n)$).
- **Expected complexity:** Expectation over an algorithm's *own internal random choices* (e.g., Randomized Quick Sort), valid for **every** input.
- **Amortized complexity:** Average cost *per operation* over a worst-case sequence of operations (e.g., dynamic-array doubling takes $O(n)$ occasionally, $O(1)$ amortized — **different** from average-case probability over inputs!).

### 5. Asymptotic notations: $O$, $\Omega$, $\Theta$, $o$, $\omega$

For nonnegative functions $f(n)$ and $g(n)$:

| Notation | Formal definition | Meaning |
| --- | --- | --- |
| **$O(g(n))$** (Big-O) | $\exists\, c>0, n_0>0:\; 0 \le f(n) \le c\,g(n)\;\forall n \ge n_0$ | Asymptotic **upper** bound ($\le$) |
| **$\Omega(g(n))$** (Big-Omega) | $\exists\, c>0, n_0>0:\; 0 \le c\,g(n) \le f(n)\;\forall n \ge n_0$ | Asymptotic **lower** bound ($\ge$) |
| **$\Theta(g(n))$** (Big-Theta) | $\exists\, c_1,c_2>0, n_0>0:\; 0 \le c_1 g(n) \le f(n) \le c_2 g(n)\;\forall n \ge n_0$ | Asymptotic **tight** bound ($=$) |
| **$o(g(n))$** (little-o) | $\forall c>0,\; \exists n_0>0:\; 0 \le f(n) < c\,g(n)\;\forall n \ge n_0$ | **Strictly** smaller growth ($<$, e.g., $n = o(n^2)$) |
| **$\omega(g(n))$** (little-omega) | $\forall c>0,\; \exists n_0>0:\; 0 \le c\,g(n) < f(n)\;\forall n \ge n_0$ | **Strictly** faster growth ($>$, e.g., $n^2 = \omega(n)$) |

> [!warning] Crucial distinction (frequent exam trap)
> **Do NOT equate $O$ with worst case or $\Omega$ with best case!**
> Best/average/worst describe *which input* produces a cost function $T(n)$. $O/\Omega/\Theta$ describe *how a function is bounded*. You can write a Big-O upper bound on a *best* case or a Big-Omega lower bound on a *worst* case (e.g., comparison sorting has a worst-case lower bound of $\Omega(n\log n)$).

**Worked proof (`PYQ: 2024–25, Q3(b) — 7 marks`).** Find upper, lower and tight bounds for $f(n) = 3n + 2$:
- **Upper bound $O(n)$:** For all $n \ge 1$, $3n + 2 \le 3n + 2n = 5n$. Choose $c = 5, n_0 = 1 \implies f(n) = O(n)$.
- **Lower bound $\Omega(n)$:** For all $n \ge 1$, $3n + 2 \ge 3n$. Choose $c = 3, n_0 = 1 \implies f(n) = \Omega(n)$.
- **Tight bound $\Theta(n)$:** Combine both with $c_1 = 3, c_2 = 5, n_0 = 1$: $3n \le 3n + 2 \le 5n \implies f(n) = \Theta(n)$.

*(Note: Why ignore constants and lower-order terms? For $4n^2 + 3n + 10$ at $n = 1000$, $4n^2 = 4{,}000{,}000$ dominates $3n = 3{,}000$ and $10$. Constants are absorbed into $c$.)*

### 6. Growth of functions

Standard growth hierarchy for sufficiently large $n$:
$$1 < \log_2 n < n < n\log_2 n < n^2 < n^3 < 2^n < n!$$

![Asymptotic growth curves comparing 1, log₂ n, n, n log₂ n, n², and 2ⁿ|700](../../Resources/Attachments/BCS503/daa-growth-curves.svg)

| $n$ | $\log_2 n$ | $n$ | $n\log_2 n$ | $n^2$ | $n^3$ | $2^n$ | $n!$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 2 | 4 | 8 | 16 | 64 | 16 | 24 |
| 8 | 3 | 8 | 24 | 64 | 512 | 256 | 40,320 |
| 16 | 4 | 16 | 64 | 256 | 4,096 | 65,536 | $2.09\times 10^{13}$ |
| 64 | 6 | 64 | 384 | 4,096 | 262,144 | $1.84\times 10^{19}$ | $1.27\times 10^{89}$ |
| 1,024 | 10 | 1,024 | 10,240 | $1.05\times 10^6$ | $1.07\times 10^9$ | $1.80\times 10^{308}$ | Astronomical |

**Worked PYQ (`2025–26, Q2(c) — 7 marks`).** Order decreasingly for a very large constant $k$:
$$f_1(n) = n^{k\log n}, \qquad f_2(n) = n^{1000}, \qquad f_3(n) = k^{n\log k}$$
Take $\log$ (monotonically increasing, preserves order):
- $\log f_2(n) = 1000\log n$ (logarithmic in $n$)
- $\log f_1(n) = k(\log n)^2$ (quadratic in $\log n$)
- $\log f_3(n) = (n\log k)\log k = n(\log k)^2$ (linear in $n$ — **dominates** any power of $\log n$ for sufficiently large $n$!)

Therefore decreasing order is **$f_3(n) > f_1(n) > f_2(n)$**.

**PYQ:** 2025–26, Q1(e) — 2 marks (define growth of functions); Q2(c) — 7 marks.

### 7. Ten core code-complexity derivations

| # | C pattern | Operation count | Complexity |
| --- | --- | --- | --- |
| 1 | `for (i = 0; i < n; i++) op;` | $n$ | $\Theta(n)$ |
| 2 | Two consecutive `0..n-1` loops | $n + n = 2n$ | $\Theta(n)$ |
| 3 | Nested `0..n-1` inside `0..n-1` | $n \times n = n^2$ | $\Theta(n^2)$ |
| 4 | Triangular nested `for (i=0;i<n;i++) for (j=0;j<=i;j++)` | $\sum_{i=0}^{n-1}(i+1) = \frac{n(n+1)}{2}$ | $\Theta(n^2)$ |
| 5 | Doubling: `for (i = 1; i < n; i *= 2)` | $2^r \ge n \implies r = \lceil\log_2 n\rceil$ | $\Theta(\log n)$ |
| 6 | Halving: `for (i = n; i > 0; i /= 2)` | $\lfloor\log_2 n\rfloor + 1$ | $\Theta(\log n)$ |
| 7 | Dependent bounds: `for (i=1;i<=n;i++) for (j=1;j<=n;j+=i)` | $n\sum_{i=1}^n \frac{1}{i} \approx n\ln n$ (harmonic series) | $\Theta(n\log n)$ |
| 8 | Recursive factorial `fact(n) = n * fact(n-1)` | $T(n)=T(n-1)+\Theta(1)$ | Time $\Theta(n)$, Stack $\Theta(n)$ |
| 9 | Recursive binary search | $T(n)=T(n/2)+\Theta(1)$ | Time $\Theta(\log n)$, Stack $\Theta(\log n)$ |
| 10 | Naive recursive Fibonacci `fib(n-1)+fib(n-2)` | $T(n)=T(n-1)+T(n-2)+\Theta(1)$ | Time $\Theta(\phi^n) = O(2^n)$, Stack $\Theta(n)$ |

---

## Part C — Recurrence Relations

### 8. Forming and solving recurrences

A **recurrence relation** defines $T(n)$ (cost for size $n$) in terms of smaller inputs plus non-recursive work $f(n)$:
$$T(n) = \text{recursive work} + f(n), \quad \text{with base case e.g. } T(1) = \Theta(1).$$

Four standard solving methods:
1. **Substitution method:** Guess the bound, then prove it rigorously by **mathematical induction** (e.g., prove $T(n) \le c n\log n$ for Merge Sort).
2. **Iteration / expansion method:** Repeatedly substitute the recurrence into itself until reaching the base case, then sum the resulting series.
3. **Recursion-tree method:** Draw levels of calls showing subproblem count, size, and work per level. **Key distinction:** *Recursion depth* (height of the tree, determines stack space) $\ne$ *total number of recursive calls* (determines time!).
4. **Master Theorem** *(for divide-and-conquer recurrences $T(n) = aT(n/b) + f(n)$ with $a \ge 1, b > 1$)*: Compute $p = \log_b a$ and compare $f(n)$ against $n^p$:
   - **Case 1 (leaves dominate):** If $f(n) = O(n^{p-\epsilon})$ for some $\epsilon > 0$, then $T(n) = \Theta(n^p)$.
   - **Case 2 (all levels equal):** If $f(n) = \Theta(n^p \log^k n)$ for $k \ge 0$, then $T(n) = \Theta(n^p \log^{k+1} n)$.
   - **Case 3 (root dominates):** If $f(n) = \Omega(n^{p+\epsilon})$ for some $\epsilon > 0$ **and** regularity $a\,f(n/b) \le c\,f(n)$ holds for some $c < 1$ and large $n$, then $T(n) = \Theta(f(n))$.

```mermaid
flowchart TD
    accTitle: Recursion tree for T(n) = 2T(n/2) + n
    accDescr: Root does work n, level 1 has two subproblems doing n/2 each (total n), level 2 has four subproblems doing n/4 each (total n), across log2(n) levels, giving Theta(n log n).
    R["Level 0: n  (work = n)"] --> L1["Level 1: n/2"]
    R --> L2["Level 1: n/2  (total = n)"]
    L1 --> A["n/4"]
    L1 --> B["n/4"]
    L2 --> C["n/4"]
    L2 --> D["n/4  (total = n)"]
    A & B & C & D --> Z["Depth = log₂ n levels  |  Leaves = n  |  Total = n log₂ n"]
```

**When Master Theorem does NOT apply:**
- Non-divide-and-conquer form: $T(n) = T(n-1) + n$ or $T(n) = 2T(n-1) + n$ (use iteration/substitution).
- Variable branching/sizes: $T(n) = T(n/3) + T(2n/3) + n$ (use recursion tree → $\Theta(n\log n)$).
- Non-polynomial gap: $T(n) = 2T(n/2) + n/\log n$ (falls between Case 1 and Case 2; gives $\Theta(n\log\log n)$).
- Negative/non-positive $f(n)$ or $a < 1$ or $b \le 1$.

### 9. Complete table of 11 solved recurrences (incl. 2025–26 PYQs)

| Recurrence | Method / Case | Solution |
| --- | --- | --- |
| $T(n) = T(n-1) + 1$ | Iteration: $1+1+\cdots+1$ ($n$ times) | $\Theta(n)$ |
| $T(n) = T(n-1) + n$ | Iteration: $n+(n-1)+\cdots+1 = n(n+1)/2$ | $\Theta(n^2)$ |
| $T(n) = T(n/2) + 1$ | Master Case 2 ($a=1,b=2,n^0=1,k=0$) | $\Theta(\log n)$ |
| $T(n) = T(n/2) + n$ | Master Case 3 ($n^0=1 < n$, reg. $\frac{n}{2}\le \frac{1}{2}n$) | $\Theta(n)$ |
| $T(n) = 2T(n/2) + n$ | Master Case 2 ($n^1=n,k=0$) | $\Theta(n\log n)$ |
| $T(n) = 2T(n/2) + 1$ | Master Case 1 ($1 = O(n^{1-\epsilon})$) | $\Theta(n)$ |
| $T(n) = 3T(n/2) + n$ | Master Case 1 ($n^{\log_2 3} \approx n^{1.585} > n$) | $\Theta(n^{\log_2 3})$ |
| $T(n) = 4T(n/2) + n^2$ | Master Case 2 ($n^{\log_2 4} = n^2, k=0$) | $\Theta(n^2\log n)$ |
| $T(n) = 7T(n/2) + n^2$ | Master Case 1 ($n^{\log_2 7} \approx n^{2.807} > n^2$, Strassen) | $\Theta(n^{\log_2 7})$ |
| $T(n) = \sqrt{n}T(\sqrt{n}) + n$ *(PYQ: 2025–26, Q1(b))* | Divide by $n$: $S(n)=S(\sqrt{n})+1$ where $S(n)=T(n)/n$; let $n=2^m \implies S(2^m)=S(2^{m/2})+1 = \Theta(\log m)$ | $\Theta(n\log\log n)$ |
| $T(n) = 2T(n-1) + n$ *(PYQ: 2025–26, Q2(a))* | Iteration: $2^{n-1}T(1) + \sum_{i=0}^{n-2} 2^i(n-i) = \Theta(2^n)$ | $\Theta(2^n)$ |

**Worked substitution proof ($T(n) = 2T(n/2) + n$):** Guess $T(n) \le c n\log_2 n$.
Inductive step: $T(n) \le 2\big(c\frac{n}{2}\log_2\frac{n}{2}\big) + n = cn(\log_2 n - 1) + n = cn\log_2 n + (1 - c)n \le cn\log_2 n$ whenever $c \ge 1$. Base $n=2$: $T(2)=2T(1)+2 \le 2c$ holds for large enough $c$. Hence $T(n) = O(n\log n)$.

---

## Part D — Sorting and Order Statistics

### 10. Classification and order statistics

- **Internal vs External:** Internal fits in RAM; external uses disk/tape (e.g., external merge sort).
- **Comparison-based vs Non-comparison:** Comparison sorts inspect only pairwise order (`<`, `>`); decision-tree lower bound proves every comparison sort requires **$\Omega(n\log n)$ comparisons in the worst case** (since $\lceil\log_2(n!)\rceil = \Omega(n\log n)$).
- **Stable:** Equal keys preserve their original relative order *(tested in `KCS503 2023–24, Q3(a)`)*.
- **In-place:** Uses only $O(1)$ (or $O(\log n)$ recursion stack, depending on convention) extra memory.
- **Adaptive:** Runs faster on already/nearly sorted input (e.g., **Insertion Sort** on sorted `{23, 32, 40, 44, 54, 63, 72, 89}` performs exactly **$n - 1 = 7$ comparisons** — `PYQ: 2025–26, Q1(c) — 2 marks`).

**Order statistics (Selection problem):** Finding the $k$-th smallest element ($k=1$ is min, $k=n$ is max, $k=\lceil n/2\rceil$ is median). Simultaneous **min & max** takes $3\lfloor n/2\rfloor$ comparisons (compare pairs first, then winners against max and losers against min). For arbitrary $k$, **Quickselect** reuses Quick Sort's partition and recurses into *only one side*: $T(n)=T(n/2)+\Theta(n) \implies \Theta(n)$ expected time, $\Theta(n^2)$ worst case.

---

## Part E — Shell Sort

### 11. Shell Sort (diminishing increment sort)

- **Problem & motivation:** Insertion Sort moves elements only 1 position at a time, taking $\Theta(n^2)$ when small values sit near the end. Shell Sort performs **gapped insertion sorts** starting with a large `gap` so far-apart elements leap quickly into place, finishing with `gap = 1` (ordinary Insertion Sort on a nearly sorted array).
- **Complexity:** **Depends on the gap sequence!** With Shell's original halving gaps ($n/2, n/4, \dots, 1$): worst-case $\Theta(n^2)$, auxiliary space $\Theta(1)$, in-place, **unstable**. (Hibbard gaps $2^k-1$ give $O(n^{3/2})$ worst case; Sedgewick gives $O(n^{4/3})$.)

**Pseudocode:**
```text
SHELL-SORT(A, n)
  for gap = floor(n/2) down to 1, halving gap each pass
      for i = gap to n - 1
          temp = A[i]; j = i
          while j >= gap and A[j - gap] > temp
              A[j] = A[j - gap]
              j = j - gap
          A[j] = temp
```

**Dry run on `A = [23, 12, 1, 8, 34, 54, 2, 3]` ($n = 8$):**

| Pass | Gap | Resulting array | What changed |
| --- | :---: | --- | --- |
| Initial | — | `[23, 12, 1, 8, 34, 54, 2, 3]` | Unsorted |
| 1 | `4` | `[23, 12, 1, 3, 34, 54, 2, 8]` | Pair `(8, 3)` swapped across distance 4 |
| 2 | `2` | `[1, 3, 2, 8, 23, 12, 34, 54]` | Even indices `[1,2,23,34]`, odd `[3,8,12,54]` sorted |
| 3 | `1` | `[1, 2, 3, 8, 12, 23, 34, 54]` | Final insertion pass moves only `2` and `12` by 1 step |

**Standard C11 implementation (`shell_sort.c`):**

```c
// File: shell_sort.c
#include <stdio.h>

void shell_sort(int a[], int n) {
    for (int gap = n / 2; gap > 0; gap /= 2) {
        for (int i = gap; i < n; i++) {
            int temp = a[i];
            int j = i;
            while (j >= gap && a[j - gap] > temp) {
                a[j] = a[j - gap];
                j -= gap;
            }
            a[j] = temp;
        }
    }
}

int main(void) {
    int a[] = {23, 12, 1, 8, 34, 54, 2, 3};
    int n = (int)(sizeof(a) / sizeof(a[0]));
    shell_sort(a, n);
    for (int i = 0; i < n; i++) printf("%d%s", a[i], i + 1 < n ? " " : "\n");
    return 0;
}
```

---

## Part F — Quick Sort

### 12. Quick Sort (consistent Lomuto partition)

- **Strategy:** Divide-and-conquer where the hard work happens **before recursion** (in `partition`). Place a chosen **pivot** at its final sorted position `p` with all elements $\le$ pivot on the left and $>$ pivot on the right, then recursively sort `[low..p-1]` and `[p+1..high]`.
- **Correctness (Lomuto loop invariant):** Before each step `j`, elements in `low..i` are $\le \text{pivot}$ and elements in `i+1..j-1` are $> \text{pivot}$. Swapping `a[i+1]` with `a[high]` at the end places the pivot at its exact final rank.
- **Lomuto vs Hoare:** Lomuto uses one forward scan `j` and places pivot at index `i+1` (easier to trace/remember). Hoare uses two inward pointers and typically makes fewer swaps, but does **not** guarantee the pivot ends at index `p` (recurse on `[low..p]` and `[p+1..high]`). Never mix the two!

**Pseudocode (Lomuto, last-element pivot):**
```text
PARTITION(A, low, high)
  pivot = A[high]; i = low - 1
  for j = low to high - 1
      if A[j] <= pivot
          i = i + 1; swap(A[i], A[j])
  swap(A[i + 1], A[high])
  return i + 1

QUICK-SORT(A, low, high)
  if low < high
      p = PARTITION(A, low, high)
      QUICK-SORT(A, low, p - 1)
      QUICK-SORT(A, p + 1, high)
```

**Dry run of `PARTITION` on `[10, 7, 8, 9, 1, 5]` (`pivot = 5`, `i = -1`):**

| `j` | `A[j]` | `A[j] <= 5`? | Action | Array after step | `i` |
| :-: | :-: | :-: | --- | --- | :-: |
| 0 | 10 | No | Skip | `[10, 7, 8, 9, 1, 5]` | -1 |
| 1 | 7 | No | Skip | `[10, 7, 8, 9, 1, 5]` | -1 |
| 2 | 8 | No | Skip | `[10, 7, 8, 9, 1, 5]` | -1 |
| 3 | 9 | No | Skip | `[10, 7, 8, 9, 1, 5]` | -1 |
| 4 | 1 | Yes | `i=0`, swap `A[0], A[4]` | `[1, 7, 8, 9, 10, 5]` | 0 |
| End | — | — | Swap `A[1], A[5]` | `[1, 5, 8, 9, 10, 7]` | return `p = 1` |

Then recurse on `[1]` (done) and `[8, 9, 10, 7]` (`pivot = 7` → `[7, 9, 10, 8]` → `[8, 9, 10]`) → **`[1, 5, 7, 8, 9, 10]`**.

- **Complexity:**
  - **Best / Balanced:** $T(n) = 2T(n/2) + \Theta(n) = \Theta(n\log n)$, recursion stack $\Theta(\log n)$.
  - **Worst (already sorted / reverse sorted with fixed endpoint pivot):** $T(n) = T(n-1) + \Theta(n) = \Theta(n^2)$, recursion stack $\Theta(n)$.
  - **Randomized pivot:** Expected $\Theta(n\log n)$ on **every** input; worst case still $\Theta(n^2)$.
  - **Stability:** **Unstable** (long-distance swaps reorder equal keys).

**Worked PYQ (`2025–26, Q2(b) — 7 marks`).** First-element pivot, Lomuto-style forward scan (`for j = l+1..r`, count each comparison `A[j] <= pivot`):
- Input `{1, 2, 3, 4, 5}` (already sorted → worst case): partitions yield lengths `4, 3, 2, 1` → $t_1 = 4 + 3 + 2 + 1 = \mathbf{10}$.
- Input `{4, 1, 5, 3, 2}`: pivot `4` takes 4 comparisons → splits into `{1, 3, 2}` (pivot `1`: 2 comparisons → `{3, 2}`: 1 comparison? Wait — trace carefully: `4` compares with `1,5,3,2` (4) → `{2,1,3}` + `4` + `{5}`; pivot `2` compares with `1,3` (2) → `{1}` + `2` + `{3}`) → $t_2 = 4 + 2 = \mathbf{6}$. *(Always state your exact partition convention when answering exam comparison-count questions!)*

**Standard C11 implementation (`quick_sort.c`):**

```c
// File: quick_sort.c
#include <stdio.h>

static void swap_int(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

static int partition(int a[], int low, int high) {
    int pivot = a[high];
    int i = low - 1;
    for (int j = low; j < high; j++) {
        if (a[j] <= pivot) {
            i++;
            swap_int(&a[i], &a[j]);
        }
    }
    swap_int(&a[i + 1], &a[high]);
    return i + 1;
}

void quick_sort(int a[], int low, int high) {
    if (low < high) {
        int p = partition(a, low, high);
        quick_sort(a, low, p - 1);
        quick_sort(a, p + 1, high);
    }
}

int main(void) {
    int a[] = {10, 7, 8, 9, 1, 5};
    int n = (int)(sizeof(a) / sizeof(a[0]));
    quick_sort(a, 0, n - 1);
    for (int i = 0; i < n; i++) printf("%d%s", a[i], i + 1 < n ? " " : "\n");
    return 0;
}
```

**PYQ:** 2024–25, Q3(a) — 7 marks (partition algorithm, best/worst derivation). **PYQ:** 2025–26, Q2(b) — 7 marks.

---

## Part G — Merge Sort

### 13. Merge Sort (`PYQ: 2024–25, Q2(a)`)

- **Strategy:** Divide-and-conquer where splitting is trivial (`mid = low + (high - low) / 2`) and the real work happens **after recursion** in `merge`.
- **Correctness (induction):** Assume `merge_sort` sorts both halves of size $\le n/2$. `merge` picks the smaller front element at each step (using `<=` on the left half to guarantee **stability**), appending the remainder → fully sorted array of size $n$.
- **Complexity:** Always $T(n) = 2T(n/2) + \Theta(n) = \mathbf{\Theta(n\log n)}$ (best, average, **and** worst!). Auxiliary space: **$\Theta(n)$** temporary array (+ $O(\log n)$ recursion stack). Not in-place, **stable**.

**Complete recursion-tree trace on `A = [38, 27, 43, 3, 9, 82, 10]` (`PYQ: 2024–25, Q2(a) — 7 marks`):**

```mermaid
flowchart TD
    accTitle: Merge Sort split and merge tree
    accDescr: Splits [38,27,43,3,9,82,10] recursively down to single elements, then merges sorted halves up to [3,9,10,27,38,43,82].
    R["[38, 27, 43, 3, 9, 82, 10]"] --> L["[38, 27, 43, 3]"]
    R --> RI["[9, 82, 10]"]
    L --> L1["[38, 27] -> [27, 38]"]
    L --> L2["[43, 3] -> [3, 43]"]
    RI --> R1["[9, 82] -> [9, 82]"]
    RI --> R2["[10]"]
    L1 & L2 --> ML["merge -> [3, 27, 38, 43]"]
    R1 & R2 --> MR["merge -> [9, 10, 82]"]
    ML & MR --> OUT["merge -> [3, 9, 10, 27, 38, 43, 82]"]
```

**Standard C11 implementation (`merge_sort.c`):**

```c
// File: merge_sort.c
#include <stdio.h>
#include <stdlib.h>

static void merge(int a[], int temp[], int low, int mid, int high) {
    int i = low, j = mid + 1, k = low;
    while (i <= mid && j <= high) {
        if (a[i] <= a[j]) temp[k++] = a[i++];
        else              temp[k++] = a[j++];
    }
    while (i <= mid)  temp[k++] = a[i++];
    while (j <= high) temp[k++] = a[j++];
    for (int idx = low; idx <= high; idx++) a[idx] = temp[idx];
}

static void merge_sort_rec(int a[], int temp[], int low, int high) {
    if (low < high) {
        int mid = low + (high - low) / 2;
        merge_sort_rec(a, temp, low, mid);
        merge_sort_rec(a, temp, mid + 1, high);
        merge(a, temp, low, mid, high);
    }
}

int merge_sort(int a[], int n) {
    if (n <= 1) return 0;
    int *temp = (int *)malloc((size_t)n * sizeof(int));
    if (!temp) return -1;
    merge_sort_rec(a, temp, 0, n - 1);
    free(temp);
    return 0;
}

int main(void) {
    int a[] = {38, 27, 43, 3, 9, 82, 10};
    int n = (int)(sizeof(a) / sizeof(a[0]));
    if (merge_sort(a, n) != 0) return 1;
    for (int i = 0; i < n; i++) printf("%d%s", a[i], i + 1 < n ? " " : "\n");
    return 0;
}
```

**Merge Sort vs Quick Sort:** Merge Sort guarantees $\Theta(n\log n)$ and stability, needs $\Theta(n)$ extra space (great for linked lists & external sort). Quick Sort is in-place, cache-friendly, faster in practice on arrays with random pivot, but unstable with $\Theta(n^2)$ worst case.

**PYQ:** 2024–25, Q2(a) — 7 marks. **PYQ:** 2025–26, Q2(d) — 7 marks. *(KCS503 2023–24, Q3(b).)*

---

## Part H — Heap Sort

### 14. Complete binary heaps and Heap Sort

A **max-heap** is a **complete binary tree** stored compactly in a 0-indexed array where every parent $\ge$ its children:
- $\text{parent}(i) = \lfloor(i - 1)/2\rfloor$, $\text{left}(i) = 2i + 1$, $\text{right}(i) = 2i + 2$.
- (A **min-heap** reverses the rule: parent $\le$ children.)

**Why bottom-up `build_max_heap` is $\Theta(n)$ (NOT $O(n\log n)$!):**
A naive upper bound multiplies $n$ nodes by $O(\log n)$ height. Tighter analysis counts nodes at height $h$: at most $\lceil n / 2^{h+1}\rceil$ nodes have height $h$, and `max_heapify` takes $O(h)$ there:
$$T_{\text{build}}(n) \le \sum_{h=0}^{\lfloor\log_2 n\rfloor} \left\lceil\frac{n}{2^{h+1}}\right\rceil O(h) = O\!\left(n \sum_{h=0}^{\infty} \frac{h}{2^h}\right) = O(n \cdot 2) = \mathbf{O(n)}.$$
*(Since $\sum_{h=0}^\infty h r^h = \frac{r}{(1-r)^2}$, plugging $r = 1/2$ gives $2$.)*

**Heap Sort steps on `A = [4, 10, 3, 5, 1]` ($n = 5$):**
1. **`build_max_heap`:** Last internal node is $\lfloor n/2\rfloor - 1 = 1$:
   - `i=1` (`10`): children `5, 1` → already valid.
   - `i=0` (`4`): largest child `10` at index 1 → swap → `[10, 4, 3, 5, 1]`; sift `4` down vs `5` → **`[10, 5, 3, 4, 1]`**.
2. **Repeated extraction** (swap root `A[0]` with end `A[end]`, shrink heap, `max_heapify(0)`):
   - Swap `10↔1`, heap size 4 → `[1, 5, 3, 4 | 10]` → heapify → `[5, 4, 3, 1 | 10]`
   - Swap `5↔1`, heap size 3 → `[1, 4, 3 | 5, 10]` → heapify → `[4, 1, 3 | 5, 10]`
   - Swap `4↔3`, heap size 2 → `[3, 1 | 4, 5, 10]` → heapify → `[3, 1 | 4, 5, 10]`
   - Swap `3↔1`, heap size 1 → **`[1, 3, 4, 5, 10]`**.

```mermaid
flowchart TB
    accTitle: Max-heap tree and array representation
    accDescr: After build_max_heap on [4,10,3,5,1], root 10 has children 5 and 3, and 5 has children 4 and 1, matching array indices 0 to 4.
    N0["idx 0: 10"] --> N1["idx 1: 5"]
    N0 --> N2["idx 2: 3"]
    N1 --> N3["idx 3: 4"]
    N1 --> N4["idx 4: 1"]
```

- **Complexity:** Build $O(n)$ + $(n-1)$ extractions $\times O(\log n) = \mathbf{\Theta(n\log n)}$ (best/avg/worst!). Auxiliary space: $\Theta(1)$ (iterative heapify). In-place, **unstable**.

**Standard C11 implementation (`heap_sort.c`):**

```c
// File: heap_sort.c
#include <stdio.h>

static void swap_int(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

static void max_heapify(int a[], int n, int i) {
    while (1) {
        int largest = i;
        int left = 2 * i + 1;
        int right = 2 * i + 2;
        if (left < n && a[left] > a[largest]) largest = left;
        if (right < n && a[right] > a[largest]) largest = right;
        if (largest == i) break;
        swap_int(&a[i], &a[largest]);
        i = largest;
    }
}

void heap_sort(int a[], int n) {
    for (int i = n / 2 - 1; i >= 0; i--) {
        max_heapify(a, n, i);
    }
    for (int end = n - 1; end > 0; end--) {
        swap_int(&a[0], &a[end]);
        max_heapify(a, end, 0);
    }
}

int main(void) {
    int a[] = {4, 10, 3, 5, 1};
    int n = (int)(sizeof(a) / sizeof(a[0]));
    heap_sort(a, n);
    for (int i = 0; i < n; i++) printf("%d%s", a[i], i + 1 < n ? " " : "\n");
    return 0;
}
```

**PYQ:** 2024–25, Q1(c) — 2 marks (derive time complexity of Heap Sort).

---

## Part I — Sorting in Linear Time

> [!note] Why these don't break the $\Omega(n\log n)$ lower bound
> The $\Omega(n\log n)$ theorem applies **only** to *comparison-based* sorting. Counting, Radix and Bucket Sort use **numeric keys / digit values / array indexing** directly instead of pure comparisons.

### 15. Counting Sort (`KCS503 2023–24, Q2(a)`)

Assumes integers in $[0, k]$. (1) Count frequencies `count[x]`; (2) Compute prefix sums so `count[x]` holds the last 1-based position of `x`; (3) Scan input **right to left** placing elements into `output` for **stability**.

**Dry run on `A = [2, 5, 3, 0, 2, 3, 0, 3]` ($n = 8, k = 5$):**

| Value $v$ | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: |
| Initial `count[v]` | 2 | 0 | 2 | 3 | 0 | 1 |
| Cumulative `count[v]` | 2 | 2 | 4 | 7 | 7 | 8 |

Right-to-left placement produces **`[0, 0, 2, 2, 3, 3, 3, 5]`**.
- **Complexity:** $\Theta(n + k)$ time, $\Theta(n + k)$ auxiliary space, **stable**, not in-place. Impractical when $k \gg n$.

```c
// File: counting_sort.c
#include <stdio.h>
#include <stdlib.h>

int counting_sort(int a[], int n, int max_val) {
    if (n <= 1) return 0;
    int *count = (int *)calloc((size_t)(max_val + 1), sizeof(int));
    int *out = (int *)malloc((size_t)n * sizeof(int));
    if (!count || !out) { free(count); free(out); return -1; }

    for (int i = 0; i < n; i++) count[a[i]]++;
    for (int v = 1; v <= max_val; v++) count[v] += count[v - 1];
    for (int i = n - 1; i >= 0; i--) {
        int v = a[i];
        count[v]--;
        out[count[v]] = v;
    }
    for (int i = 0; i < n; i++) a[i] = out[i];
    free(count);
    free(out);
    return 0;
}

int main(void) {
    int a[] = {2, 5, 3, 0, 2, 3, 0, 3};
    int n = (int)(sizeof(a) / sizeof(a[0]));
    if (counting_sort(a, n, 5) != 0) return 1;
    for (int i = 0; i < n; i++) printf("%d%s", a[i], i + 1 < n ? " " : "\n");
    return 0;
}
```

### 16. Radix Sort (LSD)

Sorts non-negative integers **digit by digit** from Least Significant Digit (LSD) to Most Significant Digit using a **stable** subroutine (Counting Sort base $b = 10$).

**Dry run on `[170, 45, 75, 90, 802, 24, 2, 66]`:**
- Pass 1 (units `exp=1`): `[170, 90, 802, 2, 24, 45, 75, 66]`
- Pass 2 (tens `exp=10`): `[802, 2, 24, 45, 66, 170, 75, 90]`
- Pass 3 (hundreds `exp=100`): **`[2, 24, 45, 66, 75, 90, 170, 802]`**

- **Complexity:** $\Theta(d(n + b))$ time, $\Theta(n + b)$ auxiliary space, **stable**.

```c
// File: radix_sort.c
#include <stdio.h>
#include <stdlib.h>

static int counting_by_digit(int a[], int n, int exp) {
    int count[10] = {0};
    int *out = (int *)malloc((size_t)n * sizeof(int));
    if (!out) return -1;
    for (int i = 0; i < n; i++) count[(a[i] / exp) % 10]++;
    for (int d = 1; d < 10; d++) count[d] += count[d - 1];
    for (int i = n - 1; i >= 0; i--) {
        int digit = (a[i] / exp) % 10;
        count[digit]--;
        out[count[digit]] = a[i];
    }
    for (int i = 0; i < n; i++) a[i] = out[i];
    free(out);
    return 0;
}

int radix_sort(int a[], int n) {
    if (n <= 1) return 0;
    int max_val = a[0];
    for (int i = 1; i < n; i++) if (a[i] > max_val) max_val = a[i];
    for (int exp = 1; max_val / exp > 0; exp *= 10) {
        if (counting_by_digit(a, n, exp) != 0) return -1;
        if (exp > max_val / 10) break; /* guard int overflow */
    }
    return 0;
}

int main(void) {
    int a[] = {170, 45, 75, 90, 802, 24, 2, 66};
    int n = (int)(sizeof(a) / sizeof(a[0]));
    if (radix_sort(a, n) != 0) return 1;
    for (int i = 0; i < n; i++) printf("%d%s", a[i], i + 1 < n ? " " : "\n");
    return 0;
}
```

### 17. Bucket Sort

Distributes floats assumed **uniformly distributed on $[0, 1)$** into $k = n$ buckets (`idx = (int)(x * k)`), sorts each bucket using Insertion Sort, and concatenates them in order.

**Dry run on `[0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51]` ($k = 7$ buckets):**
- `B[1]` (`[0.14, 0.29)`): `0.23, 0.25`
- `B[2]` (`[0.29, 0.43)`): `0.32, 0.42` *(after insertion sort)*
- `B[3]` (`[0.43, 0.57)`): `0.47, 0.51, 0.52` *(after insertion sort)*
- Concatenate → **`[0.23, 0.25, 0.32, 0.42, 0.47, 0.51, 0.52]`**

- **Complexity:** Expected $\Theta(n)$ under uniform input distribution; **worst case $\Theta(n^2)$** if all values land in one bucket. Auxiliary space $\Theta(n + k)$. Stable (when using stable bucket sort like Insertion Sort).

```c
// File: bucket_sort.c
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    double val;
    struct Node *next;
} Node;

static Node *insert_sorted(Node *head, double val) {
    Node *node = (Node *)malloc(sizeof(Node));
    if (!node) return head;
    node->val = val;
    if (!head || val < head->val) {
        node->next = head;
        return node;
    }
    Node *cur = head;
    while (cur->next && cur->next->val <= val) cur = cur->next;
    node->next = cur->next;
    cur->next = node;
    return head;
}

int bucket_sort(double a[], int n) {
    if (n <= 1) return 0;
    Node **buckets = (Node **)calloc((size_t)n, sizeof(Node *));
    if (!buckets) return -1;
    for (int i = 0; i < n; i++) {
        int idx = (int)(a[i] * n);
        if (idx >= n) idx = n - 1;
        if (idx < 0) idx = 0;
        buckets[idx] = insert_sorted(buckets[idx], a[i]);
    }
    int pos = 0;
    for (int b = 0; b < n; b++) {
        Node *cur = buckets[b];
        while (cur) {
            a[pos++] = cur->val;
            Node *tmp = cur;
            cur = cur->next;
            free(tmp);
        }
    }
    free(buckets);
    return 0;
}

int main(void) {
    double a[] = {0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51};
    int n = (int)(sizeof(a) / sizeof(a[0]));
    if (bucket_sort(a, n) != 0) return 1;
    for (int i = 0; i < n; i++) printf("%.2f%s", a[i], i + 1 < n ? " " : "\n");
    return 0;
}
```

---

## Part J — Master Sorting Comparison Table

| Algorithm | Best | Average / Expected | Worst | Aux. Space | Stable? | In-place? | Technique | Typical use |
| --- | --- | --- | --- | --- | :-: | :-: | --- | --- |
| Bubble Sort | $\Theta(n)$* | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Yes | Yes | Exchange | Teaching only |
| Selection Sort | $\Theta(n^2)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | No† | Yes | Selection | Tiny arrays, minimal writes |
| Insertion Sort | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Yes | Yes | Incremental | Small / nearly sorted arrays |
| Shell Sort | Gap-dep. | Gap-dep. | $O(n^2)$ (Shell) | $O(1)$ | No | Yes | Gapped insertion | Embedded systems, medium arrays |
| Quick Sort | $\Theta(n\log n)$ | $\Theta(n\log n)$ | $\Theta(n^2)$ | $O(\log n)$–$O(n)$ stack | No | Yes | Divide & Conquer | General in-memory arrays |
| Merge Sort | $\Theta(n\log n)$ | $\Theta(n\log n)$ | $\Theta(n\log n)$ | $\Theta(n)$ | Yes | No | Divide & Conquer | Guaranteed bound, linked lists |
| Heap Sort | $\Theta(n\log n)$ | $\Theta(n\log n)$ | $\Theta(n\log n)$ | $O(1)$ (iter.) | No | Yes | Binary Heap | Guaranteed $O(n\log n)$, $O(1)$ space |
| Counting Sort | $\Theta(n+k)$ | $\Theta(n+k)$ | $\Theta(n+k)$ | $\Theta(n+k)$ | Yes | No | Key indexing | Small integer range $k = O(n)$ |
| Radix Sort | $\Theta(d(n+b))$ | $\Theta(d(n+b))$ | $\Theta(d(n+b))$ | $\Theta(n+b)$ | Yes | No | Digit passes | Fixed-width ints / strings |
| Bucket Sort | $\Theta(n+k)$ | $\Theta(n)$ (uniform) | $\Theta(n^2)$ | $\Theta(n+k)$ | Yes† | No | Distribution | Uniform floats in $[0,1)$ |

*(\*Bubble Sort best case is $\Theta(n)$ only with an early-exit swapped flag. †Depends on implementation details — e.g., stable Selection/Bucket variants exist.)*

---

## End-of-Unit Revision and Practice

### Quick revision
Analyze algorithms by counting basic operations on size $n$. Separate **cases** (best/avg/worst) from **bounds** ($O/\Omega/\Theta$). Master Theorem handles $aT(n/b)+f(n)$ by comparing $f(n)$ to $n^{\log_b a}$. Comparison sorts hit $\Omega(n\log n)$; non-comparison sorts (Counting/Radix/Bucket) exploit key structure for linear time.

### Complexity reference
See Part J table above plus Master Theorem recurrences in §9.

### Algorithm recognition
1. Sorting 10 million exam scores in range `0..100` stably → **Counting Sort** ($\Theta(n + 101)$).
2. Sorting in-place with guaranteed $O(n\log n)$ worst case and $O(1)$ extra space → **Heap Sort**.
3. Finding the median without sorting the whole array → **Quickselect** ($O(n)$ expected).

### Important comparisons
- **Theoretical vs Empirical** (§2), **$O/\Omega/\Theta$ vs Best/Avg/Worst** (§4–5), **Lomuto vs Hoare** (§12), **Merge Sort vs Quick Sort** (§13), **Comparison vs Linear-time sorts** (§15–17).

### Short-answer questions
1. Define algorithm and list its 6 characteristics.
2. Differentiate auxiliary space and total space.
3. Why is `build_max_heap` $O(n)$ instead of $O(n\log n)$?
4. State the $\Omega(n\log n)$ comparison-sort lower bound and why Counting Sort does not violate it.

### Long-answer questions
1. Prove $f(n) = 3n + 2$ is $\Theta(n)$ from first principles. (`PYQ: 2024–25, Q3(b)`)
2. Trace Merge Sort on `[38, 27, 43, 3, 9, 82, 10]` and derive its complexity. (`PYQ: 2024–25, Q2(a)`)
3. Write Quick Sort partition in C and derive best and worst case. (`PYQ: 2024–25, Q3(a)`)
4. Explain Counting Sort and Radix Sort with full dry runs.

### Numerical practice (Levels 1–3)
- **Level 1:** Find the complexity of `for (i = 1; i < n; i *= 3)` and solve $T(n) = T(n-1) + 5$.
- **Level 2:** Sort `[5, 1, 4, 2, 8]` using Heap Sort showing array after `build_max_heap` and after each extraction.
- **Level 3:** Solve $T(n) = 2T(n/2) + n\log n$ using recursion tree (verify Master Case 2 with $k=1$).

> [!tip]- Check your answers
> - Level 1: $\Theta(\log_3 n) = \Theta(\log n)$; $T(n) = \Theta(n)$.
> - Level 2: `build_max_heap` → `[8, 5, 4, 2, 1]`; extract → `[5, 2, 4, 1 | 8]`, `[4, 2, 1 | 5, 8]`, `[2, 1 | 4, 5, 8]`, `[1, 2, 4, 5, 8]`.
> - Level 3: $a=2, b=2, p=1, f(n)=n\log n = \Theta(n^1 \log^1 n) \implies$ Case 2 with $k=1 \implies \mathbf{\Theta(n\log^2 n)}$.

### Verified PYQs
- **2024–25 BCS503:** Q1(a,b,c), Q2(a), Q3(a,b).
- **2025–26 BCS503:** Q1(a,b,c,e), Q2(a,b,c,d).
- *Supporting overlap (KCS503 2023–24, 100m):* Q1(a,b), Q2(a), Q3(a,b).

### Common misconceptions
- Confusing Big-O with "worst case" or Big-Omega with "best case."
- Thinking `build_max_heap` is $O(n\log n)$ or forgetting to scan right-to-left in Counting Sort (breaks stability).
- Mixing Lomuto and Hoare partition return-index boundaries.

### Active recall
1. State the 3 cases of Master Theorem + regularity condition from memory.
2. Why does Quick Sort take $O(n^2)$ on sorted input with a fixed first/last pivot?
3. Explain the difference between recursion depth and total recursive calls on naive Fibonacci.

### Self-assessment checklist
- [ ] Explain $O/\Omega/\Theta$ and prove bounds formally
- [ ] Solve recurrences via iteration, recursion tree, substitution, and Master Theorem
- [ ] Dry-run Shell, Quick, Merge, Heap, Counting, Radix, and Bucket Sort manually
- [ ] Write Merge, Quick, Heap, and Counting Sort in C from memory
- [ ] Derive why `build_max_heap` is $O(n)$
