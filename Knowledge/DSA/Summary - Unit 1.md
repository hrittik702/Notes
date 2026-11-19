# Unit 1 — Quick Revision

## 1. Complete Unit Concept Map

```mermaid
flowchart TD

    A["Algorithm"] --> B["Algorithm Analysis"]

    B --> C["Input Size n"]
    B --> D["Basic Operation"]
    D --> E["Count Operations"]
    E --> F["T(n)"]

    F --> G["Complexity Analysis"]
    G --> H["Time Complexity"]
    G --> I["Space Complexity"]

    F --> J["Asymptotic Analysis"]
    J --> K["Big O - O"]
    J --> L["Big Omega - Ω"]
    J --> M["Big Theta - Θ"]

    J --> N["Growth of Functions"]
    N --> O["Constant - Θ(1)"]
    N --> P["Logarithmic - Θ(log n)"]
    N --> Q["Linear - Θ(n)"]
    N --> R["Linearithmic - Θ(n log n)"]
    N --> S["Quadratic - Θ(n²)"]
    N --> T["Exponential - Θ(2ⁿ)"]
    N --> U["Factorial - Θ(n!)"]

    B --> V["Performance Analysis"]
    V --> W["Theoretical Analysis"]
    V --> X["Empirical Measurement"]
```

## 2. Exam Cheat Sheet

1. Algorithm - A finite sequence of well-defined steps used to solve a problem.
2. Algorithm Analysis - Study of the resources required by an algorithm as a function of input size.
3. Time Complexity - Growth of computational work with input size.
4. Space Complexity - Growth of memory requirement with input size.
5. Best Case - Minimum work for input size `n`.
6. Average Case - Expected work under a specified input distribution/model.
7. Worst Case - Maximum work for input size `n`. 
8. Big-O - Asymptotic upper bound.
9. Big-Ω - Asymptotic lower bound. 
10. Big-Θ - Asymptotically tight bound. 
11. Growth Rate - How rapidly algorithmic cost increases as `n` increases. 
12. Theoretical Analysis - Mathematical analysis of the algorithm.
13. Empirical Measurement - Actual measurement of an implementation.

## 3. Growth Rate to Memorize

$$\boxed{ 1 < \log n < n < n\log n < n^2 < n^3 < 2^n < n! }$$

Memory: **Constant → Log → Linear → Linearithmic → Quadratic → Cubic → Exponential → Factorial**

## 4. Revision Questions

 3. What is algorithm analysis?
   - The study of the resources required by an algorithm as a function of input size.

4. What are the two major types of complexity?
   - **Time complexity** and **space complexity**.

5. What is a basic operation?
   - The operation selected as the main unit for counting computational work.

6. What is the difference between best, average, and worst case?
   - **Best = minimum**, **average = expected**, **worst = maximum** work.

7. What is Big-O?
   - An asymptotic upper bound.

8. What is Big-Ω?
   - An asymptotic lower bound.

9. What is Big-Θ?
   - A tight asymptotic bound.

10. What is growth of a function?
    - The rate at which a function increases as its input becomes large.

11. What is the complexity of a loop from `1` to `n`?
    - $\Theta(n)$

12. What is the complexity of two nested loops of size `n`?
    - $\Theta(n^2)$

13. What is the complexity of:
    ```cpp
    for (int i = 1; i < n; i *= 2)
    ```
    - $\Theta(\log n)$

14. Difference between theoretical and empirical analysis?
    - **Theoretical = mathematical**, **empirical = measured by execution**.

## 5. Final Mental Model

The whole unit is basically this:

> **Problem → Algorithm → Analyze Input Size → Count Work → Obtain `T(n)` → Determine Complexity → Study Growth → Measure Performance**

And the most important formulas/concepts are:
$${\text{Sequential} \approx \text{Add}}$$  $${\text{Nested} \approx \text{Multiply}}$$ $${1<\log n<n<n\log n<n^2<n^3<2^n<n!}$$ $${O=\text{Upper},\quad \Omega=\text{Lower},\quad \Theta=\text{Tight}}$$

