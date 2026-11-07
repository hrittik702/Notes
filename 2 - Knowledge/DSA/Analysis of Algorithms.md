# Analysis of Algorithms

## 1. Complexity of Algorithms

**Algorithmic complexity** describes how the resource requirements of an algorithm depend on input size.

The major forms are:

#### 1.1. Time Complexity

**Time complexity** describes how the amount of computation performed by an algorithm grows with `n`. It does **not necessarily mean actual execution time in seconds**.

For example: T(n)=5n+20T(n)=5n+20

has linear growth: T(n)=Θ(n)T(n)=Θ(n)

The actual runtime can differ because of:

- CPU
- Programming language
- Compiler
- Hardware
- Memory hierarchy
- Implementation details

#### 1.2.Space Complexity

**Space complexity** describes the memory required by an algorithm as a function of input size.

```cpp
int sum = 0;

for (int i = 0; i < n; i++) {
    sum += A[i];
}
```

The algorithm uses only a fixed number of extra variables:

- sum
- i

Therefore : Auxiliary Space = Θ(1)

Measures the growth of memory usage.

> Complexity = Time + Space

More precisely, we analyze each resource separately rather than literally adding their units together.

##### Input Space vs Auxiliary Space

1. Input Space - Memory needed to store the input itself.
2. Auxiliary Space - Extra memory required by the algorithm apart from the input.

Thus: Total Space = Input Space + Auxiliary Space

> [!important] Exam Point  
> When a question asks for **auxiliary space**, do not automatically count the memory occupied by the input array.

## 2. Sequential vs Nested Loops

This is one of the fastest ways to analyze basic programs.
#### 2.1. Sequential loops

```cpp
for (int i = 0; i < n; i++)
    ...

for (int j = 0; j < n; j++)
    ...
```

Total work: n+n = 2n

Therefore: Θ(2n)=Θ(n)

> Rule - **Sequential sections usually add.**
#### 2.2. Nested loops

```cpp
for (int i = 0; i < n; i++) {
    for (int j = 0; j < n; j++) {
        ...
    }
}
```

The inner loop runs `n` times for each of the `n` outer iterations: n × n = n^2

Therefore: T(n)=Θ(n^2)

> Rule - **Nested loops often multiply.**

## 3. Best, Worst and Average Case

For the same input size `n`, different inputs can cause an algorithm to perform different amounts of work.

1. Best Case
    - The **best-case running time** of an algorithm is the **minimum running time among all inputs of size `n`**.
    - For linear search, the best case occurs when the required element is the first element.
    
$$
T_{\text{best}}(n)=1=\Theta(1)
$$
 2. Worst Case
    - The **worst-case running time** of an algorithm is the **maximum running time among all inputs of size `n`**.
    - For linear search, the worst case occurs when the element is at the last position or is absent.

$$
T_{\text{worst}}(n)=n=\Theta(n)
$$
3. Average Case
    - The **average-case running time** of an algorithm is the **expected running time over inputs of size `n` under a specified probability distribution of inputs**.
    - For linear search, if the element is guaranteed to be present and is equally likely to occur at any position:
    
$$
T_{\text{avg}}(n)=\frac{n+1}{2}=\Theta(n)
$$

> [!important]
> **Average-case analysis requires a specified probability distribution of inputs.**
> Therefore, saying only "average case" without stating the assumptions about the input distribution is incomplete.

| Case             | Actual Definition                                                      | Linear Search          | Complexity  |
| ---------------- | ---------------------------------------------------------------------- | ---------------------- | ----------- |
| **Best Case**    | Minimum running time among all inputs of size `n`                      | `1` comparison         | $\Theta(1)$ |
| **Worst Case**   | Maximum running time among all inputs of size `n`                      | `n` comparisons        | $\Theta(n)$ |
| **Average Case** | Expected running time under a specified input probability distribution | `(n+1)/2` comparisons* | $\Theta(n)$ |

## 4. Asymptotic Analysis

**Asymptotic analysis** is a method for analyzing the growth of an algorithm's time or space requirement as the input size `n` becomes very large.

It focuses on the **rate of growth** rather than the exact running time.

#### Why do we ignore constants and lower-order terms?

When `n` becomes very large, the **dominant term** determines the overall growth of the function.

Consider:

$$
T(n)=4n^2+3n+10
$$

For large `n`:

- `4n²` is the dominant term.
- `3n` grows more slowly than `n²`.
- `10` is a constant and does not grow with `n`.

Therefore : $T(n)=\Theta(n^2)$

So, asymptotic analysis ignores **constant factors** and **lower-order terms** when describing the growth rate.

### 4.1. Big-O Notation - $O$

**Big-O notation represents an asymptotic upper bound on the growth of a function.**

Formally, a function $f(n)$ is $O(g(n))$ if there exist positive constants `c` and `n₀` such that:

$$
0\leq f(n)\leq c *\,g(n)
$$

for all : $n\geq n_0$

In simple terms, for sufficiently large `n`, $f(n)$ grows **no faster than a constant multiple of** $g(n)$.

#### Example

Consider : $f(n)=3n^2+5n+10$

For sufficiently large `n`, the `n²` term dominates.Therefore: $f(n)=O(n^2)$

It is also true that: $f(n)=O(n^3)$, because `n³` is also an asymptotic upper bound for `f(n)`.

Therefore, **Big-O does not necessarily represent the tightest bound**.

> [!note]
> Big-O answers the question:
>
> **"What is an asymptotic upper bound on the growth of this function?"**

### 4.2. Big-Omega - $\Omega$

**Big-Omega notation represents an asymptotic lower bound on the growth of a function.**

Formally, a function $f(n)$ is $\Omega(g(n))$ if there exist positive constants `c` and `n₀` such that:

$$
0\leq c *\,g(n)\leq f(n)
$$

for all: $n\geq n_0$

In simple terms, for sufficiently large `n`, $f(n)$ grows **at least as fast as a constant multiple of** $g(n)$.

#### Example

Consider: $f(n)=3n^2+5n+10$

For sufficiently large `n`: $f(n)\geq 3n^2$, Therefore: $f(n)=\Omega(n^2)$

It is also true that: $f(n)=\Omega(n)$, because `n²` grows at least as fast as `n` for sufficiently large `n`.

> [!note]
> Big-Omega answers the question:
>
> **"What is an asymptotic lower bound on the growth of this function?"**

### 4.3. Big-Theta — $\Theta$

**Big-Theta notation represents a tight asymptotic bound on the growth of a function.**

A function $f(n)$ is $\Theta(g(n))$ if there exist positive constants `c₁`, `c₂`, and `n₀` such that:

$$
0\leq c_1 * g(n)\leq f(n)\leq c_2 * g(n)
$$

for all: $n\geq n_0$

In simple terms, $g(n)$ provides **both an asymptotic upper bound and an asymptotic lower bound** for $f(n)$.

#### Example

Consider : $f(n)=3n^2+5n+10$

The dominant term is `n²`, so the function grows proportionally to `n²`. Therefore: $f(n)=\Theta(n^2)$

This means: $f(n)=O(n^2)$ and $f(n)=\Omega(n^2)$ 

together imply: $f(n)=\Theta(n^2)$

> [!note]
> Big-Theta answers the question:
>
> **"What is the tight asymptotic growth rate of this function?"**

### O vs Ω vs Θ

| Notation | Proper Definition | Easy Interpretation |
|---|---|---|
| **$O(g(n))$** | Asymptotic **upper bound** | $f(n)$ grows no faster than $g(n)$ up to a constant factor |
| **$\Omega(g(n))$** | Asymptotic **lower bound** | $f(n)$ grows at least as fast as $g(n)$ up to a constant factor |
| **$\Theta(g(n))$** | Asymptotic **tight bound** | $f(n)$ is bounded above and below by constant multiples of $g(n)$ |
### Important Distinction

Do **not** confuse **Best/Worst/Average Case** with **$O$, $\Omega$, and $\Theta$**.

| Concept          | What it describes                                          |
| ---------------- | ---------------------------------------------------------- |
| **Best Case**    | Minimum running time over inputs of size `n`               |
| **Worst Case**   | Maximum running time over inputs of size `n`               |
| **Average Case** | Expected running time under a specified input distribution |
| **Big-O**        | Asymptotic upper bound                                     |
| **Big-Omega**    | Asymptotic lower bound                                     |
| **Big-Theta**    | Asymptotic tight bound                                     |

## 5. Growth of Functions

The **growth rate** of a function tells us how rapidly its value increases as `n` increases.

For sufficiently large `n`, the common growth functions follow this ordering:

$$1<log⁡n<n<nlog⁡n<n2<n3<2n<n!1 < \log n < n < n\log n < n^2 < n^3 < 2^n < n!$$

This ordering is fundamental for comparing algorithm scalability. Logarithmic and polynomial functions generally grow much more slowly than exponential and factorial functions.

### Common Growth Functions

|Complexity|Name|Typical Example|
|---|---|---|
|$\Theta(1)$|Constant|Array access|
|$\Theta(\log n)$|Logarithmic|Binary search|
|$\Theta(n)$|Linear|Linear search|
|$\Theta(n\log n)$|Linearithmic|Merge sort|
|$\Theta(n^2)$|Quadratic|Simple nested-loop algorithms|
|$\Theta(n^3)$|Cubic|Some basic matrix algorithms|
|$\Theta(2^n)$|Exponential|Brute-force subset generation|
|$\Theta(n!)$|Factorial|Brute-force permutation generation|
#### 5.1. $\Theta(\log n)$ — Logarithmic

A logarithmic algorithm repeatedly reduces the problem size by a constant factor.

Example: Binary Search -> The search space is repeatedly divided by 2:

$$n \rightarrow \frac{n}{2} \rightarrow \frac{n}{4} \rightarrow \frac{n}{8} \rightarrow \cdots \rightarrow 1$$

After `k` reductions: $\frac{n}{2^k} \approx 1$

Therefore: $2^k \approx n$

Taking logarithm on both sides: $k \approx \log_2 n$

Hence: $T(n)=\Theta(\log n)$

#### 5.2. $\Theta(n\log n)$ — Linearithmic

Linearithmic growth commonly appears in efficient sorting algorithms.

- **Merge Sort** → $\Theta(n\log n)$
- **Heap Sort** → $\Theta(n\log n)$
- **Quick Sort** → Average $\Theta(n\log n)$, Worst $\Theta(n^2)$

The important idea is that $n\log n$ grows more slowly than $n^2$, making it more scalable for large inputs.

#### 5.3. $\Theta(n^2)$ — Quadratic

Quadratic complexity is often produced by two nested loops.

```cpp
for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)
        ...
```

The outer loop runs `n` times and the inner loop also runs `n` times.

Therefore: $T(n)=\Theta(n^2)$

If `n` doubles: $(2n)^2 = 4n^2$

So the amount of work can become approximately **four times larger**.

#### 5.4. $\Theta(n^3)$ — Cubic

Cubic complexity commonly appears when three loops depend linearly on `n`.

```cpp
for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)
        for (int k = 0; k < n; k++)
            ...
```

Each loop executes approximately `n` times: $n \times n \times n = n^3$

Therefore: $T(n)=\Theta(n^3)$

#### 5.5. $\Theta(2^n)$ — Exponential

The work grows exponentially with `n`.

A common example is the brute-force generation of all subsets.

The number of subsets of a set containing `n` elements is: $2^n$

The sequence grows as: $1, 2, 4, 8, 16, 32, \ldots$

Every additional element approximately doubles the number of possibilities.

Therefore, exponential algorithms become impractical very quickly as `n` increases.

#### 5.6. $\Theta(n!)$ — Factorial

Factorial growth is even faster than exponential growth.

A classic example is trying every possible permutation of `n` elements.

The number of permutations is: $n!$

Some values are:
$$  
5! = 120  
$$

$$  
10! = 3,628,800  
$$

$$  
20! = 2,432,902,008,176,640,000  
$$

This explosive growth makes brute-force permutation approaches infeasible for relatively small values of `n`.

## 6. Dominant Term Rule

Consider the function: $T(n)=7n^3+2n^2+15n+100$

The highest-order term is: $n^3$

Therefore: $T(n)=\Theta(n^3)$

> Rule -  **Keep the highest-order growing term and ignore constant factors and lower-order terms for asymptotic analysis.**

## 7. Performance Measurements

Algorithm performance can be studied in two complementary ways:

### 7.1. Theoretical Analysis

The algorithm is analyzed mathematically to determine how its resource requirements grow with input size.

> Example : $T(n)=\Theta(n\log n)$

### 7.2. Empirical Measurement

The actual implementation is executed and its observed behavior is measured.

Typical measurements include:

- Execution time
- Memory usage
- CPU utilization
- Number of operations
- I/O
- Throughput

Theoretical analysis explains **how an algorithm scales**, while empirical measurement tells us **how a particular implementation behaves in a particular environment**.

Theoretical vs Empirical Analysis

|Theoretical Analysis|Empirical Measurement|
|---|---|
|Mathematical|Experimental|
|Usually independent of specific hardware|Depends on hardware and software environment|
|Can be performed before implementation|Requires an implementation|
|Studies growth and scalability|Measures actual observed behavior|
|Example: $\Theta(n^2)$|Example: `18 ms`|

A measured runtime such as `18 ms` describes one implementation under one specific environment. It does not replace asymptotic complexity analysis.

## 8. Why Execution Time Alone Is Not Enough

Suppose an experiment produces the following result:

|Algorithm|Runtime for Current Test|
|---|--:|
|A|`10 ms`|
|B|`20 ms`|

This does **not automatically mean** that Algorithm A scales better.

Suppose: $A=\Theta(n^2)$ and: $B=\Theta(n\log n)$

For a small input, Algorithm A may be faster because of implementation constants and lower overhead.

However, as `n` becomes sufficiently large, the difference in growth rates becomes increasingly important.

This is why algorithm analysis focuses on **growth rate**, not only on a single stopwatch measurement.

### 8.1. Factors Affecting Actual Performance

Actual execution time can depend on many factors:

- Input size
- Input characteristics
- CPU
- RAM and cache
- Programming language
- Compiler
- Operating system
- Implementation details
- I/O
- Runtime environment

Therefore : $\text{Measured Runtime} \neq \text{Algorithmic Complexity}$

They are related, but they are not identical.

**Algorithmic complexity** describes how resource usage grows with input size, while **measured runtime** is an observation from a particular implementation and environment.

### 8.2. Example: Complete Complexity Analysis

Consider:

```cpp
for (int i = 0; i < n; i++) {
    cout << A[i];
}

for (int i = 0; i < n; i++) {
    for (int j = 0; j < n; j++) {
        cout << A[i] + A[j];
    }
}
```

1. First Part - The first loop executes `n` times: $T_1(n)=\Theta(n)$
2. Second Part - The outer loop executes `n` times and the inner loop executes `n` times for each outer iteration $T_2(n)=\Theta(n^2)$

> Total Complexity = $T(n)=\Theta(n)+\Theta(n^2)$ = $\boxed{T(n)=\Theta(n^2)}$

### 8.3. Example: Logarithmic Complexity

Consider:

```cpp
for (int i = 1; i < n; i *= 2) {
    cout << i;
}
```

The values of `i` are:

```text
1, 2, 4, 8, 16, ...
```

After `k` iterations: $i=2^k$

The loop stops when: $2^k \geq n$

Taking logarithm: $k \geq \log_2 n$

Therefore: $T(n)=\Theta(\log n)$

### 8.4. Complexity Shortcut Table

|Code Pattern|Complexity|
|---|---|
|One simple statement|$\Theta(1)$|
|One loop from `0` to `n`|$\Theta(n)$|
|Two sequential `n` loops|$\Theta(n)$|
|Two nested `n` loops|$\Theta(n^2)$|
|Three nested `n` loops|$\Theta(n^3)$|
|`i *= 2` or `i /= 2` loop|$\Theta(\log n)$|
|Loop + nested loop|Dominated by the larger term|
|Divide input by 2 repeatedly|$\Theta(\log n)$|
