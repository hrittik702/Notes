# Introduction to Algorithms

## 1. Algorithms

An **algorithm** is a finite sequence of **well-defined, unambiguous, and effective steps** that solves a problem or produces a result.

For example, to find the largest element in an array:

1. Assume the first element is the maximum.
2. Compare it with the remaining elements.
3. Replace the maximum whenever a larger element is found.
4. Return the maximum.

An algorithm describes the **logic of solving a problem**, while a program is an implementation of that logic in a programming language.

> [!important] Remember  
> **Algorithm = solution procedure**  
> **Program = implementation of that procedure**

## 2. Characteristics of an Algorithm

A good algorithm generally has the following characteristics:

| Characteristic    | Meaning                                       |
| ----------------- | --------------------------------------------- |
| **Input**         | Accepts zero or more input values             |
| **Output**        | Produces at least one result                  |
| **Definiteness**  | Every step is precisely defined               |
| **Finiteness**    | Terminates after a finite number of steps     |
| **Effectiveness** | Every operation can actually be performed     |
| **Correctness**   | Produces the required result for valid inputs |

Consider:

```cpp
max = A[0];
for (int i = 1; i < n; i++) {
    if (A[i] > max)
        max = A[i];
}
```

Each step is definite, executable, and the algorithm terminates after examining the array.

## 3. Example: Linear Search

**Problem:** Find an element `x` in an array.
#### Algorithm

```text
LINEAR-SEARCH(A, n, x)

for i = 0 to n - 1
    if A[i] == x
        return i

return -1
```

For: A = [10, 20, 30, 40, 50] and x = 40

the algorithm checks 10, 20, 30, and finally `40`. So the result is **index 3**. But it is most understanding thing is that **how much work was required to get it.**

## 4. Analyzing Algorithms

**Algorithm analysis** is the study of the resources required by an algorithm as a function of input size.

The two primary resources are:  **Time** + **Space**

We usually represent input size by `n`.

Examples:

- Array → n = number of elements
- String → n = number of characters
- Graph → commonly n = number of vertices and m = number of edges

The central question is:

> **How does the cost of the algorithm grow when the input becomes larger?**

## 5. Why Do We Analyze Algorithms?

Suppose two algorithms solve the same problem:

|Algorithm|Work|
|---|--:|
|A|`100n`|
|B|`n²`|

For `n = 10`:

- A → `1,000`

- B → `100`

But for `n = 10,000`:

- A → `1,000,000`

- B → `100,000,000`

The second algorithm grows much faster.

So algorithm analysis helps us understand:

- **Scalability**
- **Efficiency**
- **Resource requirements**
- **Behavior for large inputs**

## 6. Basic Steps of Algorithm Analysis

A useful exam procedure is:

1. Identify the input size `n`.
2. Identify the **basic operation**.
3. Count how many times it executes.
4. Express the cost as a function `T(n)`.
5. Simplify the function.
6. Express its asymptotic growth using `O`, `Ω`, or `Θ`

For example:

```cpp
for (int i = 0; i < n; i++) {
    cout << A[i];
}
```

The main operation executes `n` times.

Therefore: T(n)=cn+dT(n) = cn + d

For asymptotic analysis: T(n)=Θ(n)T(n) = Θ(n)
