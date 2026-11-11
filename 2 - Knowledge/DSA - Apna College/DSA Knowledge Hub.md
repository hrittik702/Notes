> My central knowledge base for Data Structures and Algorithms using C++.
## Dashboard

| Attribute         | Details                                    |
| ----------------- | ------------------------------------------ |
| Course            | Apna College Sigma 12                      |
| Language          | C++                                        |
| Current milestone | Recursion completed                        |
| Learning mode     | Understand → Implement → Practice → Revise |
| Status            | In Progress                                |

## DSA Revision Tracker

| Module                       | Concept | Code | Practice | Revision |
| :--------------------------- | :-----: | :--: | :------: | :------: |
| 1. Flowcharts & Pseudocode   |    -    |  -   |    -     |    -     |
| 2. Variables & Data Types    |    -    |  -   |    -     |    -     |
| 3. Operators                 |    -    |  -   |    -     |    -     |
| 4. Conditional Statements    |    -    |  -   |    -     |    -     |
| 5. Loops                     |    -    |  -   |    -     |    -     |
| 6. Patterns                  |    -    |  -   |    -     |    -     |
| 7. Functions                 |    -    |  -   |    -     |    -     |
| 8. Binary Number System      |    -    |  -   |    -     |    -     |
| 9. Introduction to Pointers  |    -    |  -   |    -     |    -     |
| 10. Arrays (Part I)          |    -    |  -   |    -     |    -     |
| 11. Arrays (Part II)         |    -    |  -   |    -     |    -     |
| 12. Basic Sorting Algorithms |    -    |  -   |    -     |    -     |
| 13. 2D Arrays                |    -    |  -   |    -     |    -     |
| 14. Char Arrays & Strings    |    -    |  -   |    -     |    -     |
| 15. Vectors                  |    -    |  -   |    -     |    -     |

## Learning Roadmap

```mermaid

flowchart TB

    subgraph FOUNDATION["01 - C++ FOUNDATIONS"]
        direction TB

        subgraph R1[" "]
            direction LR
            A1["1. Practice Sessions"]
            A2["2. Course Introduction"]
            A3["3. Installation Resources"]
            A4["4. Flowcharts & Pseudocode"]
            A1 --> A2 --> A3 --> A4
        end

        subgraph R2[" "]
            direction RL
            B1["5. Variables & Data Types"]
            B2["6. Operators"]
            B3["7. Conditional Statements"]
            B4["8. Loops"]
            B1 --> B2 --> B3 --> B4
        end

        subgraph R3[" "]
            direction LR
            C1["9. Patterns"]
            C2["10. Functions"]
            C3["11. Binary Number System"]
            C4["12. Introduction to Pointers"]
            C1 --> C2 --> C3 --> C4
        end

        subgraph R4[" "]
            direction RL
            D1["13. Arrays (Part I)"]
            D2["14. Arrays (Part II)"]
            D3["15. Basic Sorting Algorithms"]
            D4["16. 2D Arrays"]
            D1 --> D2 --> D3 --> D4
        end

        subgraph R5[" "]
            direction LR
            E1["17. Char Arrays & Strings"]
            E2["18. Vectors"]
            E1 --> E2
        end

        A4 --> B1
        B4 --> C1
        C4 --> D1
        D4 --> E1
    end

    subgraph ADVANCED["02 - UPCOMING C++ & DSA TOPICS"]
        direction TB

        subgraph R6[" "]
            direction LR
            F1["Bit Manipulation"]
            F2["OOPs"]
            F3["Recursion"]
            F4["Divide & Conquer"]
            F1 --> F2 --> F3 --> F4
        end

        subgraph R7[" "]
            direction RL
            G1["Time & Space Complexity"]
            G2["Backtracking"]
            G3["ArrayLists"]
            G4["Linked Lists"]
            G1 --> G2 --> G3 --> G4
        end

        subgraph R8[" "]
            direction LR
            H1["Stacks"]
            H2["Queues"]
            H3["Greedy Algorithms"]
            H4["Binary Trees"]
            H1 --> H2 --> H3 --> H4
        end

        subgraph R9[" "]
            direction RL
            I1["Binary Search Trees"]
            I2["Heaps"]
            I3["Hashing"]
            I4["Tries"]
            I1 --> I2 --> I3 --> I4
        end

        subgraph R10[" "]
            direction LR
            J1["Graphs"]
            J2["Dynamic Programming"]
            J3["Segment Trees"]
            J1 --> J2 --> J3
        end

        F4 --> G1
        G4 --> H1
        H4 --> I1
        I4 --> J1
    end

    E2 --> F1

    classDef foundation fill:#263449,stroke:#647EAD,color:#fff,stroke-width:1.5px
    classDef advanced fill:#263D35,stroke:#65A88A,color:#fff,stroke-width:1.5px

    class A1,A2,A3,A4,B1,B2,B3,B4,C1,C2,C3,C4,D1,D2,D3,D4,E1,E2 foundation
    class F1,F2,F3,F4,G1,G2,G3,G4,H1,H2,H3,H4,I1,I2,I3,I4,J1,J2,J3 advanced

    style FOUNDATION fill:none,stroke:#647EAD,stroke-width:2px
    style ADVANCED fill:none,stroke:#65A88A,stroke-width:2px

    style R1 fill:none,stroke:none
    style R2 fill:none,stroke:none
    style R3 fill:none,stroke:none
    style R4 fill:none,stroke:none
    style R5 fill:none,stroke:none
    style R6 fill:none,stroke:none
    style R7 fill:none,stroke:none
    style R8 fill:none,stroke:none
    style R9 fill:none,stroke:none
    style R10 fill:none,stroke:none

```

---
## Topic Modules

### 01. Programming Foundations

- [[Flowcharts & Pseudocode]]
- [[2. Variables & Data Types]]
- [[3. Operators]]
- [[4. Conditional Statements]]
- [[5. Loops]]
- [[6. Functions]]
- [[7. Recursion]]

### 02. Data Structures

- Topics to be added according to the course modules.
    

### 03. Algorithms

- Topics to be added according to the course modules.
    

### 04. Problem Solving

- Pattern recognition
- Logical reasoning
- Complexity analysis
- Problem decomposition
- Edge-case analysis

---
## Topic Learning Workflow

Every topic should follow this learning cycle:

```mermaid
flowchart LR

    subgraph P1["Learning"]
        direction TD
        A["Watch Lecture"] --> B["Understand Concept"]
        B --> C["Prepare Notes"]
        C --> D["Draw Visual Representation"]
        D --> E["Implement in C++"]
    end

    subgraph P2["Practise"]
        direction TD
        F["Solve Logical Questions"] --> G["Solve DSA Problems"]
        G --> H["Active Recall"]
        H --> I{"Can I explain it?"}
        I -->|Yes| J["Mark Revised"]
    end

    E --> F
    I -->|No| B

    style P1 fill:#1e293b,stroke:#647EAD,stroke-width:2px,color:#fff
    style P2 fill:#19352b,stroke:#65A88A,stroke-width:2px,color:#fff

    classDef learning fill:#263449,stroke:#647EAD,color:#fff
    classDef mastery fill:#263D35,stroke:#65A88A,color:#fff
    classDef decision fill:#59451f,stroke:#D6A34A,color:#fff

    class A,B,C,D,E learning
    class F,G,H,J mastery
    class I decision
```

## My Problem-Solving Checklist

- Can I explain the concept without notes?
- Can I draw its working?
- Can I implement it from scratch?
- Can I dry-run the code?
- Can I identify edge cases?
- Can I analyse time and space complexity?
- Can I solve unfamiliar problems using this concept?

## Important Revision Links

- [[DSA Revision Log]]
- [[DSA Problem Tracker]]
- [[DSA Mistake Book]]
- [[DSA Patterns & Techniques]]

_The goal is not to finish the syllabus. The goal is to develop the ability to solve unfamiliar problems independently._