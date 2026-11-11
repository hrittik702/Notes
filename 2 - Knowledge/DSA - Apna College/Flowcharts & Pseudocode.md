---
title: Flowcharts & Pseudocode
aliases:
  - Flowcharts
  - pseudocode
tags:
  - dsa
  - cpp
  - flowchart
  - pseudocode
course: Apna College Sigma 12
Status:
  - Revision
---
## 1. Introduction to Problem Solving

Before writing a program, we need to understand the problem and determine the sequence of steps required to solve it.

```mermaid

flowchart TB
    subgraph THINK["UNDERSTAND"]
        direction LR
        A["🔍 Understand<br/>the Problem"]
        B["📥 Identify<br/>Input & Output"]
        C["⚙️ Determine<br/>Required Operations"]
        A --> B --> C
    end

    subgraph DESIGN["DESIGN"]
        direction LR
        D["🧩 Design<br/>the Algorithm"]
        E["📝 Write<br/>Pseudocode"]
        F["📊 Draw<br/>Flowchart"]
        D --> E --> F
    end

    subgraph BUILD["IMPLEMENT"]
        direction LR
        G["⌨️ Write<br/>Code"]
        H["🧪 Test<br/>the Solution"]
        I["🐛 Debug<br/>Errors"]
        G --> H --> I
    end

    J(["SOLUTION VERIFIED"])

    START --> A
    C --> D
    F --> G
    I --> J

    I -. "If incorrect" .-> D

    style THINK fill:#172D46,stroke:#4C91D9,color:#fff
    style DESIGN fill:#302748,stroke:#A78BFA,color:#fff
    style BUILD fill:#19392F,stroke:#50B88A,color:#fff

    classDef start fill:#334155,stroke:#94A3B8,color:#fff
    classDef think fill:#254568,stroke:#4C91D9,color:#fff
    classDef design fill:#49366D,stroke:#A78BFA,color:#fff
    classDef build fill:#24523F,stroke:#50B88A,color:#fff
    classDef finish fill:#166534,stroke:#4ADE80,color:#fff

    class START start
    class A,B,C think
    class D,E,F design
    class G,H,I build
    class J finish

```

### What is an Algorithm?

An **algorithm** is a ==finite sequence of well-defined instructions== used to solve a particular problem.

Example: Algorithm to add two numbers.

1. Start.
2. Read two numbers `a` and `b`.
3. Calculate `sum = a + b`.
4. Display `sum`.
5. Stop.

### Characteristics of an Algorithm

|Characteristic|Explanation|
|---|---|
|Input|Accepts zero or more inputs.|
|Output|Produces at least one result.|
|Definiteness|Every instruction must be clear and unambiguous.|
|Finiteness|Must terminate after a finite number of steps.|
|Effectiveness|Each operation must be simple and executable.|
|Generality|Should solve all valid instances of the intended problem.|

---

## 2. What is a Flowchart?

A **flowchart** is a *==graphical representation of an algorithm==* or process using standard symbols connected by arrows to show the sequence of execution.

```mermaid
flowchart LR
    A([Start]) --> B[/Input/]
    B --> C[Process]
    C --> D[/Output/]
    D --> E([End])
```
### Why do we use Flowcharts?

- Visualise the complete logic of a problem.
- Understand the sequence of operations.
- Identify decisions and alternative paths.
- Understand repetitive operations (loops).
- Communicate program logic clearly.
- Detect logical errors before implementation.

### Types of Flow of Control

Most basic programming flowcharts use three fundamental control structures:

**1. Sequence** - Instructions execute one after another.

```mermaid
flowchart TD
    A([Start]) --> B[/Input A and B/]
    B --> C[Sum = A + B]
    C --> D[/Print Sum/]
    D --> E([End])
```

**2. Selection (Decision)** - A condition determines which path will execute.

```mermaid
flowchart TD
    A([Start]) --> B[/Input N/]
    B --> C{N % 2 == 0?}
    C -->|Yes| D[/Print Even/]
    C -->|No| E[/Print Odd/]
    D --> F([End])
    E --> F
```

**3. Iteration (Looping)** - A sequence of instructions executes repeatedly while a condition is satisfied.

```mermaid
flowchart TD
    A([Start]) --> B[i = 1]
    B --> C{i <= 5?}
    C -->|Yes| D[/Print i/]
    D --> E[i = i + 1]
    E --> C
    C -->|No| F([End])
```

---

## 3. Components of a Flowchart

Flowcharts use standard graphical symbols to represent different operations.

```mermaid
flowchart TB
    A(["Terminator<br/>Start or End"])
    B["Process<br/>Computation or Instruction"]
    C[/"Input / Output<br/>Read or Display Data"/]

    classDef terminator fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A,stroke-width:2px
    classDef process fill:#E0F2FE,stroke:#0284C7,color:#0C4A6E,stroke-width:2px
    classDef io fill:#DCFCE7,stroke:#16A34A,color:#14532D,stroke-width:2px
    class A terminator
    class B process
    class C io
```

```mermaid
flowchart TB
    D{"Decision<br/>Check a Condition"}
    E["Flowline<br/>Execution Direction"]
    F(("Connector<br/>Connect Separate Sections"))
    
    class D decision
    class E flowline
    class F connector
    
    classDef decision fill:#FEF3C7,stroke:#D97706,color:#78350F,stroke-width:2px
    classDef flowline fill:#F1F5F9,stroke:#64748B,color:#334155,stroke-width:2px
    classDef connector fill:#F3E8FF,stroke:#9333EA,color:#581C87,stroke-width:2px
```
### Explanation of Important Symbols

**1. Terminator**

- Represents the beginning or ending of a flowchart.
- Usually represented by an oval or rounded rectangle.
- Every basic program flowchart should have a start and an appropriate termination point.

**2. Process**

- Represents calculations, assignments and processing operations.
- Represented by a rectangle.
- Example: `area = length * breadth`.

**3. Input/Output**

- Represents reading input or displaying output.
- Represented by a parallelogram.
- Example: `Read A`, `Print Result`.

**4. Decision**

- Represents a condition that determines the next execution path.
- Represented by a diamond.
- Usually has Yes/No or True/False outgoing branches.
- Example: `number > 0?`

**5. Flowline**

- Represents the direction of execution.
- Connects different flowchart symbols using arrows.

**6. Connector**

- Connects different parts of a flowchart.
- Useful when a flowchart is large or when connecting lines would become confusing.

---

## 4. Rules for Drawing Flowcharts

1. Every flowchart should have a clear Start and End.
2. Generally follow top-to-bottom or left-to-right execution.
3. Use standard symbols for their intended operations.
4. Connect symbols using flowlines.
5. Label decision branches clearly (Yes/No or True/False).
6. Avoid unnecessary crossing of flowlines.
7. Keep instructions inside symbols short and meaningful.
8. Ensure every possible execution path is understandable.
9. Avoid infinite loops unless they are intentionally required.
10. Keep the flowchart simple and readable.

---

## 5. What is Pseudocode?

**Pseudocode** is an informal, language-independent representation of an algorithm written using simple English statements and programming-like constructs.

It describes the logic of a program without following the strict syntax of a particular programming language.

Pseudocode is written to help programmers focus on problem-solving rather than programming-language syntax.

### Why do we use Pseudocode?

- Design program logic before coding.
- Avoid language-specific syntax.
- Make algorithms easier to understand.
- Communicate logic between programmers.
- Convert an algorithm into an actual program more easily.
- Identify logical errors before implementation.

### Common Pseudocode Keywords

|Keyword|Purpose|Example|
|---|---|---|
|START|Begin algorithm|START|
|END|Terminate algorithm|END|
|INPUT / READ|Accept input|READ A|
|OUTPUT / PRINT / WRITE|Display output|PRINT SUM|
|SET / Assignment|Assign a value|SET X = 10|
|IF|Check a condition|IF A > B|
|ELSE|Alternative execution|ELSE|
|END IF|End conditional block|END IF|
|FOR|Counter-controlled loop|FOR i = 1 TO N|
|WHILE|Condition-controlled loop|WHILE i <= N|
|END FOR|End FOR loop|END FOR|
|END WHILE|End WHILE loop|END WHILE|

**Note:** Pseudocode does not have one universally enforced syntax. Different textbooks and instructors may use slightly different keywords and conventions. Maintain consistency within an algorithm.

### General Structure of Pseudocode

```
START

    INPUT required_data

    PERFORM operations

    DISPLAY result

END
```

### Example: Add Two Numbers

```
START

    READ A, B
    SUM = A + B
    PRINT SUM

END
```

---

## 6. Flowchart vs Pseudocode

|Basis|Flowchart|Pseudocode|
|---|---|---|
|Representation|Graphical|Textual|
|Symbols|Uses standard symbols|Uses keywords and statements|
|Understanding|Visual understanding|Logical reading|
|Modification|Can require redrawing|Usually easier to edit|
|Complexity|Large diagrams can become cluttered|Large algorithms can become lengthy|
|Purpose|Visualise execution flow|Describe algorithm logic|

**Remember:** Both represent the same underlying algorithm. They differ in how the logic is communicated.

---

# 7. Important Lecture Examples

## Example 1: Sum of Two Numbers

**Problem:** Read two numbers and calculate their sum.

**Logic:**

1. Take two numbers as input.
    
2. Add both numbers.
    
3. Display the result.
    

### Pseudocode

```
START

    READ A, B
    SUM = A + B
    PRINT SUM

END
```

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Input A, B/]
    B --> C[SUM = A + B]
    C --> D[/Print SUM/]
    D --> E([End])
```

### C++ Implementation

```cpp
#include <iostream>
using namespace std;

int main() {
    int a, b, sum;

    cin >> a >> b;
    sum = a + b;

    cout << sum;

    return 0;
}
```

**Dry Run:**

|A|B|SUM = A + B|
|---|---|---|
|10|20|30|
|5|7|12|

---

## Example 2: Calculate Simple Interest

**Problem:** Calculate simple interest using Principal, Rate and Time.

### Formula

[  
SI = \frac{P \times R \times T}{100}  
]

Where:

- P = Principal amount
    
- R = Annual rate of interest (%)
    
- T = Time (years)
    
- SI = Simple Interest
    

Total Amount:

[  
Amount = P + SI  
]

### Pseudocode

```
START

    READ P, R, T

    SI = (P * R * T) / 100
    AMOUNT = P + SI

    PRINT SI
    PRINT AMOUNT

END
```

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Input P, R, T/]
    B --> C[SI = P * R * T / 100]
    C --> D[AMOUNT = P + SI]
    D --> E[/Print SI and AMOUNT/]
    E --> F([End])
```

**Example:**

Given:

- P = 10000
    
- R = 5%
    
- T = 2 years
    

[  
SI = \frac{10000 \times 5 \times 2}{100} = 1000  
]

Total Amount = ₹11,000.

---

## Example 3: Maximum of Two Numbers

**Problem:** Find the maximum of two numbers.

### Pseudocode

```
START

    READ A, B

    IF A >= B THEN
        PRINT A
    ELSE
        PRINT B
    END IF

END
```

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Input A, B/]
    B --> C{A >= B?}
    C -->|Yes| D[/Print A/]
    C -->|No| E[/Print B/]
    D --> F([End])
    E --> F
```

**Dry Run:**

|A|B|Condition|Output|
|---|---|---|---|
|10|20|False|20|
|30|15|True|30|
|10|10|True|10|

**Important:** Using `>=` handles equal numbers correctly. If you use only `>`, the ELSE branch handles equality and still prints B, which is also a maximum.

---

## Example 4: Print N Natural Numbers

**Problem:** Print natural numbers from 1 to N.

### Logic

- Initialize a counter `i = 1`.
    
- Check whether `i <= N`.
    
- Print `i`.
    
- Increment `i`.
    
- Repeat until the condition becomes false.
    

### Pseudocode

```
START

    READ N
    i = 1

    WHILE i <= N DO

        PRINT i
        i = i + 1

    END WHILE

END
```

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Input N/]
    B --> C[i = 1]
    C --> D{i <= N?}
    D -->|Yes| E[/Print i/]
    E --> F[i = i + 1]
    F --> D
    D -->|No| G([End])
```

**Dry Run: N = 5**

|Iteration|i|Condition|Output|
|---|---|---|---|
|1|1|True|1|
|2|2|True|2|
|3|3|True|3|
|4|4|True|4|
|5|5|True|5|
|6|6|False|Stop|

Output: `1 2 3 4 5`

---

## Example 5: Sum of N Natural Numbers

**Problem:** Calculate the sum of the first N natural numbers.

### Logic

- Initialize `sum = 0`.
    
- Initialize `i = 1`.
    
- Add `i` to `sum`.
    
- Increment `i`.
    
- Repeat until `i > N`.
    

### Pseudocode

```
START

    READ N

    SUM = 0
    i = 1

    WHILE i <= N DO

        SUM = SUM + i
        i = i + 1

    END WHILE

    PRINT SUM

END
```

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Input N/]
    B --> C[SUM = 0, i = 1]
    C --> D{i <= N?}
    D -->|Yes| E[SUM = SUM + i]
    E --> F[i = i + 1]
    F --> D
    D -->|No| G[/Print SUM/]
    G --> H([End])
```

**Dry Run: N = 5**

|Iteration|i|SUM before|SUM after|
|---|---|---|---|
|1|1|0|1|
|2|2|1|3|
|3|3|3|6|
|4|4|6|10|
|5|5|10|15|

Output: `15`

### Alternative Mathematical Formula

The sum of the first N natural numbers is:

[  
S = \frac{N(N+1)}{2}  
]

This formula provides the result directly without an iterative loop.

For this example, the loop takes O(N) time, while the formula takes O(1) time.

---

# 8. Important Loop Concepts in Flowcharts

Loops are represented by connecting the flowline back to a previous decision or operation.

### Entry-Controlled Loop

The condition is checked before executing the loop body.

Examples:

- WHILE loop
    
- FOR loop
    

```mermaid
flowchart TD
    A([Start]) --> B[Initialize]
    B --> C{Condition?}
    C -->|True| D[Execute loop body]
    D --> E[Update]
    E --> C
    C -->|False| F([End])
```

### Difference Between FOR and WHILE

|FOR Loop|WHILE Loop|
|---|---|
|Usually used when iteration count is known|Usually used when repetition depends on a condition|
|Initialization, condition and update are commonly grouped|These operations are written separately|
|Convenient for counter-based repetition|Convenient for condition-based repetition|

Both are entry-controlled loops in their usual forms.

---

# 9. Common Mistakes

|Mistake|Why it is wrong|
|---|---|
|Using rectangle for input|Input/output should use a parallelogram|
|Missing Start or End|Makes flowchart boundaries unclear|
|Missing arrows|Execution sequence becomes ambiguous|
|Unlabelled decision branches|Cannot identify the selected path|
|Forgetting counter increment|Can cause an infinite loop|
|Incorrect initial value|May produce incorrect results|
|Wrong loop condition|Can skip or repeat iterations|
|Initializing sum with 1|Incorrect for summing natural numbers from 1 to N|
|Printing outside the loop accidentally|May produce only one output instead of repeated output|

---

# 10. Logical Reasoning & Practice Questions

Do not immediately write code. First determine the inputs, outputs, conditions, and sequence of operations.

## Level 1: Conceptual Understanding

1. Why is a decision represented by a diamond instead of a rectangle?
    
2. Can a flowchart contain multiple End symbols?
    
3. What happens if a loop's condition never becomes false?
    
4. Why do we initialize `SUM = 0` instead of `SUM = 1` when calculating a sum?
    
5. What is the difference between an algorithm and a flowchart?
    
6. Can two different flowcharts represent the same algorithm?
    
7. Why is pseudocode called language-independent?
    

## Level 2: Logic Building

1. Draw a flowchart to check whether a number is positive, negative or zero.
    
2. Write pseudocode to find the largest of three numbers.
    
3. Write pseudocode to check whether a number is even or odd.
    
4. Draw a flowchart to calculate the average of three numbers.
    
5. Write pseudocode to calculate the factorial of N.
    
6. Draw a flowchart to print all even numbers between 1 and N.
    
7. Write pseudocode to calculate the sum of even numbers from 1 to N.
    
8. Design an algorithm to swap two numbers.
    

## Level 3: Logical Challenges

1. What happens if the condition in the natural-number printing loop is `i < N` instead of `i <= N`?
    
2. Can you calculate the sum of N natural numbers without using a loop?
    
3. What changes are needed to print natural numbers in reverse order?
    
4. How would you modify the maximum-of-two-numbers algorithm to find the minimum?
    
5. What happens if `i = i + 1` is placed before the print statement?
    
6. How can you modify the simple-interest algorithm to calculate compound interest?
    
7. Can a flowchart represent an infinite loop?
    
8. How would you design a program that accepts numbers until the user enters zero and then prints their sum?
    

## Level 4: Dry Run Challenges

Predict the output without executing the code.

**Question 1**

```
A = 5
B = 10
A = A + B
B = A - B
A = A - B
PRINT A, B
```

**Question 2**

```
SUM = 0

FOR i = 1 TO 4
    SUM = SUM + i * 2
END FOR

PRINT SUM
```

**Question 3**

```
i = 1

WHILE i <= 10
    IF i % 2 == 0
        PRINT i
    END IF

    i = i + 1
END WHILE
```

---

# 11. Quick Revision Sheet

|Concept|Remember|
|---|---|
|Algorithm|Finite sequence of well-defined steps|
|Flowchart|Graphical representation of an algorithm|
|Pseudocode|Textual representation of an algorithm|
|Terminator|Start / End|
|Process|Rectangle|
|Input / Output|Parallelogram|
|Decision|Diamond|
|Flowline|Arrow|
|Connector|Connects separated flowchart sections|
|Sequence|Steps execute in order|
|Selection|Choose between alternative paths|
|Iteration|Repeat instructions|
|WHILE|Condition-controlled repetition|
|FOR|Counter-oriented repetition|

## Important Formulas

**Simple Interest**

[  
SI = \frac{P \times R \times T}{100}  
]

**Total Amount**

[  
A = P + SI  
]

**Sum of N Natural Numbers**

[  
S = \frac{N(N+1)}{2}  
]

---

# 12. Revision Checklist

- Explain what an algorithm is.
    
- Explain what a flowchart is and why it is used.
    
- Identify all important flowchart symbols.
    
- Explain sequence, selection and iteration.
    
- Write pseudocode using standard conventions.
    
- Differentiate flowcharts and pseudocode.
    
- Draw a flowchart for basic arithmetic problems.
    
- Design conditional flowcharts.
    
- Design iterative flowcharts.
    
- Dry-run algorithms manually.
    
- Solve the logical reasoning questions.
    
- Implement the examples in C++ without referring to notes.
    

---

_End of Module 04: Flowcharts & Pseudocode_

**Next:** [[Variables & Data Types]]