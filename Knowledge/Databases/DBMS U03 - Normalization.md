---
type: unit
course: DBMS
unit: 3
aliases:
  - DBMS Unit 3 - Normalization
  - Database Design and Normalization
  - Normalization
  - Unit 3
tags:
  - dbms
  - dbms/unit-03
---

# DBMS: Database Design & Normalization

> **Syllabus covered:** Functional Dependencies, Normalization, 1NF, 2NF, 3NF, BCNF, Inclusion Dependency, Lossless-Join Decomposition.
> 
> **Note:** I am treating “first, second, 8 third normal forms” in your syllabus as **First Normal Form, Second Normal Form, Third Normal Form (3NF)**.
> 
> These notes use standard relational-database theory and have been cross-checked against university database material and database-design references. ([BCcampus Open Publishing](https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/?utm_source=chatgpt.com "Chapter 12 Normalization – Database Design – 2nd Edition"))

---

## 1. Why Do We Need Database Design?

Suppose we store everything about students, departments and courses in one giant table:

STUDENT_COURSE

| Student_ID | Student_Name | Course_ID | Course_Name | Dept_ID | Dept_Name | Grade |
| ---------: | ------------ | --------- | ----------- | ------: | --------- | ----- |
|    ==101== | Amit         | C01       | DBMS        |      10 | IT        | A     |
|    ==101== | Amit         | C02       | DAA         |      10 | IT        | B     |
|        102 | Riya         | C01       | DBMS        |      10 | IT        | A     |
|        103 | Karan        | C03       | OS          |      20 | CSE       | B     |

Immediately, we have repetition:

```text
Amit → repeated
IT → repeated
DBMS → repeated
```

This creates **redundancy**.

Redundancy can lead to problems called **anomalies**.

#### 1.1 Insertion Anomaly

Suppose a new course `CN` is introduced, but no student has enrolled yet.

Where do we store it?

We may be forced to put incomplete data into the giant table.

#### 1.2 Update Anomaly

Suppose:

```text
IT → Information Technology
```

If the department name appears in 500 rows, changing it means updating many rows.

If some rows are updated and others aren't:

```text
10 → Information Technology
10 → Information Tech.
```

Now the database contains inconsistent information.

#### 1.3 Deletion Anomaly

Suppose the last student enrolled in a particular course is deleted.

We might accidentally lose the only record containing that course's information.

#### Main goal of normalization

> **Normalization is a systematic process of organizing relations to reduce unnecessary redundancy and prevent anomalies while preserving the meaning of the data.** ([BCcampus Open Publishing](https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/?utm_source=chatgpt.com "Chapter 12 Normalization – Database Design – 2nd Edition"))

Think:

```text
Bad Design
    ↓
Redundancy
    ↓
Anomalies
    ↓
Normalization
    ↓
Better-designed relations
```

---

## 2. Functional Dependency

Functional dependency is the **foundation of normalization**. Normalization theory relies heavily on functional dependencies. ([BCcampus Open Publishing](https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/?utm_source=chatgpt.com "Chapter 12 Normalization – Database Design – 2nd Edition"))

### 2.1 Definition

A functional dependency is written as:

```text
for FD : X → Y, if t1.x = t2.x then t1.y = t2.y
```

Read it as:

> **X determines Y** or If two tuples have the same value of X, they must have the same value of Y.

### 2.2 Real-life Example

Consider: STUDENT

| Roll_No | Name  | Branch |
| ------: | ----- | ------ |
|     101 | Amit  | IT     |
|     102 | Riya  | CSE    |
|     103 | Karan | IT     |

A `Roll_No` uniquely identifies a student.

Therefore:

```text
Roll_No → Name
Roll_No → Branch
```

## 3. What Does `X → Y` Actually Mean?

Suppose:

```text
Student_ID → Student_Name
```

It **does not** mean:

> Every different Student_ID has a different Student_Name.

Two different students could theoretically have the same name:

```text
101 → Rahul
102 → Rahul
```

That's perfectly possible.

The FD means:

> The same `Student_ID` cannot correspond to two different student names.

This is the important direction.

Valid:

```text
101 → Rahul
102 → Rahul
```

Invalid:

```text
101 → Rahul
101 → Amit
```

because the same determinant `101` gives two different values.

---

## 4. Functional Dependency Example

Consider:

```text
EMPLOYEE(Emp_ID, Emp_Name, Dept_ID, Dept_Name)
```

Suppose:

```text
Emp_ID → Emp_Name
Emp_ID → Dept_ID
Dept_ID → Dept_Name
```

From these dependencies:

```text
Emp_ID → Dept_ID
Dept_ID → Dept_Name
```

we can infer:

```text
Emp_ID → Dept_Name
```

This is called a **transitive dependency**, which becomes important when checking 3NF.

---

## 5. Types of Functional Dependencies

These are useful because they directly connect to 2NF and 3NF.

---

### 5.1 Trivial Functional Dependency

An FD is **trivial** if the right-hand side is already part of the left-hand side.

Formally:

```text
X → Y
```

is trivial if:

```text
Y ⊆ X
```

Example:

```text
{Roll_No, Name} → Name
```

`Name` is already contained in the left side.

Therefore it is trivial.

---

### 5.2 Non-Trivial Functional Dependency

If:

```text
Y ⊄ X
```

then it is non-trivial.

Example:

```text
Roll_No → Name
```

`Name` is not part of `Roll_No`.

Therefore:

```text
Roll_No → Name
```

is non-trivial.

---

## 6. Full Functional Dependency

This becomes important for **2NF**.

A functional dependency:

```text
X → Y
```

is a **full functional dependency** if no attribute can be removed from `X` while still determining `Y`. ([University of Wollongong](https://documents.uow.edu.au/~jrg/235/slides/03databasenormalization/03databasenormalization.html?utm_source=chatgpt.com "03DatabaseNormalization"))

Example:

```text
(Student_ID, Course_ID) → Grade
```

Suppose:

```text
Student_ID alone    → cannot determine Grade
Course_ID alone     → cannot determine Grade
```

Therefore both attributes are needed.

```text
(Student_ID, Course_ID) → Grade
```

is a **full functional dependency**.

---

## 7. Partial Functional Dependency

A **partial dependency** occurs when a non-key attribute depends on only **part of a composite candidate key**, rather than the whole key.

Example:

```text
ENROLLMENT(
    Student_ID,
    Course_ID,
    Student_Name,
    Course_Name,
    Grade
)
```

Suppose the candidate key is:

```text
(Student_ID, Course_ID)
```

and the FDs are:

```text
Student_ID → Student_Name
Course_ID  → Course_Name
(Student_ID, Course_ID) → Grade
```

Now:

```text
Student_ID → Student_Name
```

uses only part of the composite key.

Similarly:

```text
Course_ID → Course_Name
```

uses only part of the composite key.

Therefore these are **partial dependencies**.

This is exactly the problem that **2NF removes**. ([BCcampus Open Publishing](https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/?utm_source=chatgpt.com "Chapter 12 Normalization – Database Design – 2nd Edition"))

---

## 8. Transitive Dependency

Suppose:

```text
A → B
B → C
```

Then:

```text
A → C
```

may be inferred through `B`.

This is called a **transitive dependency**.

#### Real example

```text
Emp_ID → Dept_ID
Dept_ID → Dept_Name
```

Therefore:

```text
Emp_ID → Dept_Name
```

The dependency chain is:

```text
Emp_ID
   ↓
Dept_ID
   ↓
Dept_Name
```

The problem is that `Dept_Name` doesn't really belong directly to the employee's identifying information. It belongs to the department.

**3NF is designed to remove this kind of transitive dependency.** ([BCcampus Open Publishing](https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/?utm_source=chatgpt.com "Chapter 12 Normalization – Database Design – 2nd Edition"))

---

## 9. Functional Dependency and Keys

Functional dependencies help us identify keys.

Suppose:

```text
STUDENT(
    Roll_No,
    Name,
    Email,
    Branch
)
```

and:

```text
Roll_No → Name, Email, Branch
Email → Roll_No, Name, Branch
```

Then both:

```text
Roll_No
Email
```

can determine all attributes.

Therefore both may be candidate keys, assuming the stated uniqueness constraints hold.

A candidate key is a **minimal set of attributes that determines the whole relation**. ([Wikipedia](https://en.wikipedia.org/wiki/Functional_dependency?utm_source=chatgpt.com "Functional dependency"))

---

## 10. Attribute Closure

This is not explicitly written in your syllabus, but it is extremely useful when solving normalization problems.

The **closure of X**, written:

```text
X+
```

means:

> All attributes that can be functionally determined by X using the given FDs.

---

### Example

Suppose:

```text
R(A, B, C, D)
```

FDs:

```text
A → B
B → C
C → D
```

Find:

```text
A+
```

Start:

```text
A+ = {A}
```

Using:

```text
A → B
```

we get:

```text
A+ = {A, B}
```

Using:

```text
B → C
```

we get:

```text
A+ = {A, B, C}
```

Using:

```text
C → D
```

we get:

```text
A+ = {A, B, C, D}
```

Therefore:

```text
A+ = {A, B, C, D}
```

Since `A+` contains **all attributes of R**, `A` is a **superkey**.

If no smaller subset exists, then `A` is a **candidate key**.

---

## 11. Armstrong's Axioms

Armstrong's axioms are inference rules used to derive additional functional dependencies from a given set of FDs.

There are three basic rules.

---

### 11.1 Reflexivity

If:

```text
Y ⊆ X
```

then:

```text
X → Y
```

Example:

```text
{A, B} → A
```

Obviously true because `A` is already known.

---

### 11.2 Augmentation

If:

```text
X → Y
```

then:

```text
XZ → YZ
```

Example:

```text
A → B
```

Therefore:

```text
AC → BC
```

---

### 11.3 Transitivity

If:

```text
X → Y
Y → Z
```

then:

```text
X → Z
```

Example:

```text
Student_ID → Dept_ID
Dept_ID → Dept_Name

Therefore:

Student_ID → Dept_Name
```

#### Memory

```text
Reflexivity
    ↓
Augmentation
    ↓
Transitivity
```

For your test, knowing the three names + examples is usually more useful than memorizing a page of formal prose.

---

### 11.4 Canonical Cover (Minimal Cover)

> [!abstract] Core Concept  
> A **Canonical Cover** (also called a **Minimal Cover**) $ of a set of functional dependencies $ is a simplified, non-redundant set of dependencies that is functionally equivalent to $ ( \equiv F$).

A set of functional dependencies $ is a canonical cover for $ if:
1. Every dependency in $ has a **single attribute** on its right-hand side ( 
ightarrow A$).
2. $ contains **no extraneous attributes** (an attribute is extraneous if removing it from the LHS or RHS does not alter the closure ^+$).
3. $ contains **no redundant functional dependencies** (no dependency  
ightarrow A \in F_c$ can be derived from the remaining dependencies  - \{X 
ightarrow A\}$).

#### Three-Step Algorithm to Find a Canonical Cover

1. **Step 1: Singleton Right-Hand Side (Decomposition Rule)**  
   Decompose every dependency with multiple RHS attributes into separate dependencies with single attributes:
   122493X 
ightarrow \{A_1, A_2, \dots, A_k\} \implies X 
ightarrow A_1, \; X 
ightarrow A_2, \; \dots, \; X 
ightarrow A_k122493

2. **Step 2: Eliminate Extraneous Left-Hand Side Attributes**  
   For each dependency  
ightarrow A$ where $ has multiple attributes, test if any attribute  \in X$ is extraneous:
   - Compute the attribute closure of $ using the current set of dependencies.
   - If  \in (X - \{B\})^+$, then $ is extraneous and can be removed from $, replacing  
ightarrow A$ with  
ightarrow A$.

3. **Step 3: Eliminate Redundant Functional Dependencies**  
   For each remaining functional dependency : X 
ightarrow A$:
   - Temporarily remove $ from the set: ' = F_c - \{f\}$.
   - Compute the closure ^+$ using the remaining set '$.
   - If  \in X^+$, then $ is redundant and can be permanently removed from $.

#### Solved Example: Finding Minimal Cover

Given relation (A, B, C)$ and functional dependency set:
122493F = \{A 
ightarrow BC, \quad B 
ightarrow C, \quad A 
ightarrow B, \quad AB 
ightarrow C\}122493

- **Step 1 (Singleton RHS):**
  122493F_1 = \{A 
ightarrow B, \quad A 
ightarrow C, \quad B 
ightarrow C, \quad AB 
ightarrow C\}122493

- **Step 2 (Eliminate Extraneous LHS Attributes):**
  - Check  
ightarrow C$: Test if $ is extraneous in $. Compute ^+$ using $: ^+ = \{A, B, C\}$. Since  \in A^+$, $ is extraneous in  
ightarrow C$.
  - The dependency  
ightarrow C$ simplifies to  
ightarrow C$.
  - Current set: $\{A 
ightarrow B, \quad A 
ightarrow C, \quad B 
ightarrow C\}$.

- **Step 3 (Eliminate Redundant Dependencies):**
  - Test  
ightarrow C$: Remove  
ightarrow C$ and test with remaining set $\{A 
ightarrow B, B 
ightarrow C\}$.
  - Compute ^+$ using remaining dependencies:
    122493A^+ = \{A\} 
ightarrow \{A, B\} 	ext{ (via } A 
ightarrow B 	ext{)} 
ightarrow \{A, B, C\} 	ext{ (via } B 
ightarrow C 	ext{)}122493
  - Since  \in A^+$,  
ightarrow C$ is redundant via transitivity ( 
ightarrow B$ and  
ightarrow C$). Remove  
ightarrow C$.
  - Test  
ightarrow B$: Remaining $\{B 
ightarrow C\} \implies A^+ = \{A\}$ ( 
otin A^+$). Keep  
ightarrow B$.
  - Test  
ightarrow C$: Remaining $\{A 
ightarrow B\} \implies B^+ = \{B\}$ ( 
otin B^+$). Keep  
ightarrow C$.

**Final Canonical Cover:**
122493F_c = \{A 
ightarrow B, \quad B 
ightarrow C\}122493

---

## 12. Normalization

### Definition

**Normalization** is the process of organizing a relational database by decomposing relations according to their dependencies and constraints so as to reduce redundancy and update anomalies. ([BCcampus Open Publishing](https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/?utm_source=chatgpt.com "Chapter 12 Normalization – Database Design – 2nd Edition"))

The progression is:

```text
Unnormalized / poorly designed
             ↓
            1NF
             ↓
            2NF
             ↓
            3NF
             ↓
            BCNF
```

Each stage imposes stronger conditions.

---

## 13. First Normal Form (1NF)

### Definition

A relation is in **First Normal Form** when every attribute contains **atomic, indivisible values**, with no repeating groups or multi-valued cells. ([BCcampus Open Publishing](https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/?utm_source=chatgpt.com "Chapter 12 Normalization – Database Design – 2nd Edition"))

In simple words:

> **One cell = one value**

---

### Example: Not in 1NF

#### `STUDENT`

|Student_ID|Name|Phone_Numbers|
|--:|---|---|
|101|Amit|9876543210, 8765432109|
|102|Riya|9123456789|

Problem:

```text
Phone_Numbers
      ↓
multiple values in one cell
```

This violates the conventional 1NF requirement.

---

### Convert to 1NF

Create a separate relation:

#### `STUDENT`

|Student_ID|Name|
|--:|---|
|101|Amit|
|102|Riya|

#### `STUDENT_PHONE`

|Student_ID|Phone|
|--:|---|
|101|9876543210|
|101|8765432109|
|102|9123456789|

Now every cell contains one value.

```text
One cell
   ↓
One atomic value
   ↓
1NF
```

---

## 14. Important Points of 1NF

A table in 1NF should have:

```text
✓ Atomic values
✓ No repeating groups
✓ No multi-valued attributes in a cell
✓ Each row represents a tuple
```

#### Easy memory

> **1NF = Atomicity**

## 15. Second Normal Form (2NF)

Before understanding 2NF, remember one thing:

> **2NF deals primarily with partial dependency.**

---

### Definition

A relation is in **2NF** if:

1. It is already in **1NF**, and
    
2. No **non-prime attribute** is partially dependent on a candidate key.
    

Equivalently:

> Every non-prime attribute must be fully functionally dependent on every candidate key. ([BCcampus Open Publishing](https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/?utm_source=chatgpt.com "Chapter 12 Normalization – Database Design – 2nd Edition"))

---

## 16. What Is a Prime Attribute?

A **prime attribute** is an attribute that belongs to at least one candidate key. ([RPI Computer Science](https://www.cs.rpi.edu/academics/courses/fall24/csci4380/fall2024/course_notes/normalization.html?utm_source=chatgpt.com "Normalization — CSCI 4380 Database Systems 1 documentation"))

Suppose:

```text
Candidate key = (Student_ID, Course_ID)
```

Then:

```text
Student_ID → Prime
Course_ID  → Prime
```

If:

```text
Grade
```

is not part of any candidate key:

```text
Grade → Non-prime
```

---

## 17. 2NF Example

Consider:

#### `ENROLLMENT`

|Student_ID|Course_ID|Student_Name|Course_Name|Grade|
|--:|---|---|---|---|
|101|C01|Amit|DBMS|A|
|101|C02|Amit|DAA|B|
|102|C01|Riya|DBMS|A|

Candidate key:

```text
(Student_ID, Course_ID)
```

Functional dependencies:

```text
Student_ID → Student_Name

Course_ID → Course_Name

(Student_ID, Course_ID) → Grade
```

Now inspect them.

#### Student name

```text
Student_ID → Student_Name
```

But `Student_ID` is only **part** of:

```text
(Student_ID, Course_ID)
```

Therefore:

```text
Partial dependency ❌
```

#### Course name

```text
Course_ID → Course_Name
```

Again, only part of the composite key.

```text
Partial dependency ❌
```

#### Grade

```text
(Student_ID, Course_ID) → Grade
```

The entire key is required.

```text
Full dependency ✅
```

Therefore the table is **not in 2NF**.

---

## 18. Convert the Table to 2NF

Break it into:

#### `STUDENT`

```text
Student_ID → Student_Name
```

|Student_ID|Student_Name|
|--:|---|
|101|Amit|
|102|Riya|

#### `COURSE`

```text
Course_ID → Course_Name
```

|Course_ID|Course_Name|
|---|---|
|C01|DBMS|
|C02|DAA|

#### `ENROLLMENT`

```text
(Student_ID, Course_ID) → Grade
```

|Student_ID|Course_ID|Grade|
|--:|---|---|
|101|C01|A|
|101|C02|B|
|102|C01|A|

Now every non-prime attribute depends on the **whole key** of its relation.

Therefore:

```text
2NF ✅
```

---

## 19. Important Shortcut for 2NF

If a table has a **single-attribute candidate key**, then it is automatically in 2NF once it is in 1NF, because there is no proper subset of a single attribute key on which a partial dependency can occur. ([BCcampus Open Publishing](https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/?utm_source=chatgpt.com "Chapter 12 Normalization – Database Design – 2nd Edition"))

For example:

```text
Student_ID → Student_Name
```

If `Student_ID` itself is the only candidate key, there's no "part" of that key to create a partial dependency.

---

## 20. Third Normal Form (3NF)

3NF is where **transitive dependency** becomes the major issue.

---

### Simple definition

A relation is in 3NF if:

1. It is already in **2NF**, and
    
2. There is no problematic **transitive dependency of a non-prime attribute on a candidate key through another non-key attribute**.
    

This is the intuitive version.

The formal definition is:

For every non-trivial FD:

```text
X → A
```

at least one must be true:

```text
1. X is a superkey
OR
2. A is a prime attribute
```

This formal definition is the safest one for normalization problems. ([RPI Computer Science](https://www.cs.rpi.edu/academics/courses/fall24/csci4380/fall2024/course_notes/normalization.html?utm_source=chatgpt.com "Normalization — CSCI 4380 Database Systems 1 documentation"))

---

## 21. 3NF Example

Consider:

#### `EMPLOYEE`

|Emp_ID|Emp_Name|Dept_ID|Dept_Name|
|--:|---|--:|---|
|101|Amit|10|IT|
|102|Riya|20|CSE|
|103|Karan|10|IT|

Functional dependencies:

```text
Emp_ID → Emp_Name
Emp_ID → Dept_ID
Dept_ID → Dept_Name
```

Candidate key:

```text
Emp_ID
```

Now look at:

```text
Emp_ID → Dept_ID
Dept_ID → Dept_Name
```

Therefore:

```text
Emp_ID → Dept_Name
```

indirectly.

Diagram:

```text
Emp_ID
   ↓
Dept_ID
   ↓
Dept_Name
```

This is a **transitive dependency**.

So the table is not in 3NF.

---

## 22. Convert to 3NF

Split it into:

#### `EMPLOYEE`

|Emp_ID|Emp_Name|Dept_ID|
|--:|---|--:|
|101|Amit|10|
|102|Riya|20|
|103|Karan|10|

#### `DEPARTMENT`

|Dept_ID|Dept_Name|
|--:|---|
|10|IT|
|20|CSE|

Now:

```text
EMPLOYEE:
Emp_ID → Emp_Name, Dept_ID

DEPARTMENT:
Dept_ID → Dept_Name
```

The transitive dependency has been removed from the employee relation.

Therefore:

```text
3NF ✅
```

---

## 23. 2NF vs 3NF

This is one of the most important comparisons.

|2NF|3NF|
|---|---|
|Requires 1NF|Requires 2NF|
|Removes **partial dependency**|Removes problematic **transitive dependency**|
|Important when candidate key is composite|Applies regardless of whether key is composite|
|Main question: "Does an attribute depend on only part of the key?"|Main question: "Does a non-key attribute determine another non-key attribute?"|

#### Memory

```text
1NF → Atomic
2NF → No Partial Dependency
3NF → No Transitive Dependency
```

---

## 24. Formal 3NF Example

Suppose:

```text
R(A, B, C)
```

FDs:

```text
A → B
B → C
```

Candidate key:

```text
A
```

Consider:

```text
B → C
```

`B` is not a superkey.

`C` is not a prime attribute.

Therefore:

```text
B → C
```

violates 3NF.

So:

```text
R(A,B,C) ❌ 3NF
```

Decompose:

```text
R1(A,B)
R2(B,C)
```

Now:

```text
R1:
A → B

R2:
B → C
```

Each relation is properly organized.

---

## 25. Boyce-Codd Normal Form (BCNF)

BCNF is a stronger normal form than 3NF.

#### Definition

A relation is in **BCNF** if for every non-trivial functional dependency:

```text
X → Y
```

`X` must be a **superkey**.

In short:

> **Every determinant must be a superkey.** ([RPI Computer Science](https://cs.rpi.edu/~sibel/csci4380/fall2026/lecture_notes/lecture6.html?utm_source=chatgpt.com "Lecture 6 - Normalization continued — CSCI 4380 Database Systems 1 documentation"))

---

## 26. 3NF vs BCNF

This difference is very important.

#### 3NF allows:

```text
X is a superkey
OR
Y is a prime attribute
```

#### BCNF allows only:

```text
X is a superkey
```

Therefore:

```text
BCNF is stricter than 3NF
```

Every BCNF relation is in 3NF, but a relation in 3NF need not be in BCNF. ([RPI Computer Science](https://cs.rpi.edu/~sibel/csci4380/fall2026/course_notes/normalization.html?utm_source=chatgpt.com "Normalization — CSCI 4380 Database Systems 1 documentation"))

---

## 27. Example: 3NF but NOT BCNF

Consider:

```text
STUDENT_COURSE(
    Student,
    Course,
    Instructor
)
```

Suppose:

```text
(Student, Course) → Instructor
Instructor → Course
```

Interpretation:

- A particular student taking a particular course has one instructor.
    
- Each instructor teaches only one course.
    

---

### Find candidate keys

First:

```text
(Student, Course)+
```

gives:

```text
Student
Course
Instructor
```

So:

```text
(Student, Course)
```

is a candidate key.

Now:

```text
(Student, Instructor)+
```

Because:

```text
Instructor → Course
```

we get:

```text
Student
Instructor
Course
```

So:

```text
(Student, Instructor)
```

is also a candidate key.

Therefore prime attributes are:

```text
Student
Course
Instructor
```

All three are prime.

---

### Check BCNF

Consider:

```text
Instructor → Course
```

Is `Instructor` a superkey?

No.

Because `Instructor` alone doesn't determine `Student`.

Therefore:

```text
Instructor → Course
```

violates BCNF.

So:

```text
NOT BCNF ❌
```

---

### Check 3NF

For:

```text
Instructor → Course
```

the determinant `Instructor` isn't a superkey.

But:

```text
Course
```

is a **prime attribute**.

Therefore the FD satisfies 3NF.

So:

```text
3NF ✅
BCNF ❌
```

This is the classic distinction.

---

## 28. 3NF vs BCNF: The Rule to Memorize

```text
3NF:
X → Y

X is superkey
        OR
Y is prime
```

```text
BCNF:
X → Y

X MUST be superkey
```

#### One-line memory

> **3NF gives the RHS a second chance. BCNF doesn't.**

---
## 29. Normalization Summary

|Normal Form|Main Requirement|Main Problem Removed|
|---|---|---|
|**1NF**|Atomic values|Repeating/multi-valued groups|
|**2NF**|1NF + no partial dependency|Partial dependency|
|**3NF**|2NF + no problematic transitive dependency|Transitive dependency|
|**BCNF**|Every determinant is a superkey|Stronger FD-based redundancy|

---

## 30. Complete Normalization Example

Let's normalize one realistic table all the way.

Suppose:

```text
ENROLLMENT(
    Student_ID,
    Student_Name,
    Course_ID,
    Course_Name,
    Instructor_ID,
    Instructor_Name,
    Grade
)
```

Functional dependencies:

```text
Student_ID → Student_Name

Course_ID → Course_Name, Instructor_ID

Instructor_ID → Instructor_Name

(Student_ID, Course_ID) → Grade
```

Candidate key:

```text
(Student_ID, Course_ID)
```

---

### Step 1: 1NF

Assume all values are atomic.

So:

```text
1NF ✅
```

---

### Step 2: Check 2NF

We have a composite key:

```text
(Student_ID, Course_ID)
```

But:

```text
Student_ID → Student_Name
```

and:

```text
Course_ID → Course_Name, Instructor_ID
```

These depend on only part of the key.

Therefore:

```text
2NF ❌
```

#### Decompose

```text
STUDENT(
    Student_ID,
    Student_Name
)
```

```text
COURSE(
    Course_ID,
    Course_Name,
    Instructor_ID,
    Instructor_Name
)
```

```text
ENROLLMENT(
    Student_ID,
    Course_ID,
    Grade
)
```

---

### Step 3: Check 3NF

Look at:

```text
COURSE
```

We have:

```text
Course_ID → Instructor_ID
Instructor_ID → Instructor_Name
```

Therefore:

```text
Course_ID → Instructor_Name
```

transitively.

So:

```text
COURSE ❌ 3NF
```

---

### Step 4: Decompose Further

Create:

#### `COURSE`

```text
Course_ID
Course_Name
Instructor_ID
```

#### `INSTRUCTOR`

```text
Instructor_ID
Instructor_Name
```

Now:

```text
COURSE
Course_ID → Course_Name, Instructor_ID

INSTRUCTOR
Instructor_ID → Instructor_Name

STUDENT
Student_ID → Student_Name

ENROLLMENT
(Student_ID, Course_ID) → Grade
```

The design is now in 3NF under these dependencies, and these decompositions can be constructed losslessly with standard normalization procedures. ([RPI Computer Science](https://www.cs.rpi.edu/~sibel/csci4380/fall2026/lecture_notes/lecture7.html?utm_source=chatgpt.com "Lecture 7 - BCNF & 3NF Decompositions AND ER Models — CSCI 4380 Database Systems 1 documentation"))

---

## 31. Final Normalized Design

```text
STUDENT
──────────────
Student_ID PK
Student_Name


COURSE
──────────────
Course_ID PK
Course_Name
Instructor_ID FK


INSTRUCTOR
──────────────
Instructor_ID PK
Instructor_Name


ENROLLMENT
──────────────
Student_ID PK/FK
Course_ID  PK/FK
Grade
```

Relationship:

```text
STUDENT
   │
   │ Student_ID
   ↓
ENROLLMENT
   ↑
   │ Course_ID
   │
COURSE
   │
   │ Instructor_ID
   ↓
INSTRUCTOR
```

This is what normalization is trying to achieve: place facts where they naturally belong instead of repeating them everywhere.

---

## 32. Inclusion Dependency

Your syllabus specifically mentions **inclusion dependence**, usually called **inclusion dependency**.

### Definition

An inclusion dependency says that the values appearing in one attribute set must also appear in another attribute set.

Notation:

```text
R[X] ⊆ S[Y]
```

Meaning:

> Every value of `X` in relation `R` must appear as a corresponding value of `Y` in relation `S`. ([Springer](https://link.springer.com/article/10.1007/s00778-021-00676-3?utm_source=chatgpt.com "Data dependencies for query optimization: a survey | The VLDB Journal | Springer Nature Link"))

---

## 33. Real-Life Example of Inclusion Dependency

Consider:

#### `DEPARTMENT`

|Dept_ID|Dept_Name|
|--:|---|
|10|IT|
|20|CSE|
|30|ECE|

#### `STUDENT`

|Student_ID|Name|Dept_ID|
|--:|---|--:|
|101|Amit|10|
|102|Riya|20|
|103|Karan|10|

The department IDs used by students are:

```text
{10, 20}
```

Department IDs defined in the department table are:

```text
{10, 20, 30}
```

Therefore:

```text
STUDENT[Dept_ID] ⊆ DEPARTMENT[Dept_ID]
```

This means:

```text
Every Dept_ID used in STUDENT
must exist in DEPARTMENT
```

---

## 34. Inclusion Dependency vs Functional Dependency

These are different ideas.

#### Functional Dependency

```text
Dept_ID → Dept_Name
```

Means:

> Knowing `Dept_ID` determines `Dept_Name`.

#### Inclusion Dependency

```text
STUDENT[Dept_ID] ⊆ DEPARTMENT[Dept_ID]
```

Means:

> Values used in `STUDENT.Dept_ID` must exist in `DEPARTMENT.Dept_ID`.

So:

```text
FD
↓
Relationship between attributes

Inclusion Dependency
↓
Relationship between attribute sets across relations
```

A foreign-key constraint is a common practical example of an inclusion-style constraint between relations. ([Springer](https://link.springer.com/article/10.1007/s00778-021-00676-3?utm_source=chatgpt.com "Data dependencies for query optimization: a survey | The VLDB Journal | Springer Nature Link"))

---

## 35. Inclusion Dependency and Foreign Key

Think:

```text
DEPARTMENT
    │
    │ Dept_ID
    ↓
STUDENT.Dept_ID
```

SQL:

```sql
CREATE TABLE Department (
    Dept_ID INT PRIMARY KEY,
    Dept_Name VARCHAR(50)
);
```

```sql
CREATE TABLE Student (
    Student_ID INT PRIMARY KEY,
    Name VARCHAR(50),
    Dept_ID INT,
    FOREIGN KEY (Dept_ID)
        REFERENCES Department(Dept_ID)
);
```

The foreign key ensures that a non-null department ID used by a student corresponds to a valid department key.

Conceptually:

```text
STUDENT.Dept_ID ⊆ DEPARTMENT.Dept_ID
```

---

## 36. What Is Decomposition?

**Decomposition** means splitting one large relation into smaller relations.

Suppose:

```text
R(A, B, C, D)
```

We decompose it into:

```text
R1(A, B)
R2(A, C, D)
```

The purpose is usually:

```text
Large relation
      ↓
Remove redundancy
      ↓
Smaller relations
```

But there is a major requirement:

> We must not lose information while decomposing.

This leads to **lossless-join decomposition**.

---

## 37. Lossless-Join Decomposition

### Intuitive Definition

A decomposition is **lossless** when, after splitting the original relation and then joining the resulting relations, we get **exactly the original relation** back.

Formally, for a decomposition:

```text
R → R1, R2
```

we want:

```text
R = R1 ⋈ R2
```

for every valid relation instance satisfying the relevant dependencies. ([Wikipedia](https://en.wikipedia.org/wiki/Lossless_join_decomposition?utm_source=chatgpt.com "Lossless join decomposition"))

---

## 38. Why "Lossless"?

Because:

```text
Original
   ↓
Decompose
   ↓
R1 + R2
   ↓
Join
   ↓
Original again
```

Nothing is lost.

```text
No missing tuples
No fake tuples
```

9￼            ￼Remove partial dep
The opposite is called a **lossy decomposition**, where joining the decomposed relations may produce tuples that were never present in the original relation. ([CSCI 3030U](https://csci3030u.science.ontariotechu.ca/chapter_3/chapter_3_section_4.html?utm_source=chatgpt.com "Decomposition: The Good, Bad, and Ugly – Database Systems & Concepts"))

9￼            ￼Remove partial dep
---

## 39. Simple Lossless Example

Consider:

```text
EMPLOYEE(
    Emp_ID,
    Emp_Name,
    Dept_ID,
    Dept_Name
)
```

FDs:

```text
Emp_ID → Emp_Name, Dept_ID
Dept_ID → Dept_Name
```

Decompose into:

#### `EMPLOYEE`

```text
(Emp_ID, Emp_Name, Dept_ID)
```

#### `DEPARTMENT`
9￼            ￼Remove partial dep

```text
(Dept_ID, Dept_Name)
```

The common attribute is:

```text
Dept_ID
```

And:

```text
Dept_ID → Dept_Name
9￼            ￼Remove partial dep
```

Therefore:

```text
Dept_ID
```

is a key of the `DEPARTMENT` relation.

So when we join:

```text
EMPLOYEE ⋈ DEPARTMENT
```

we can reconstruct the original information without generating incorrect combinations.

This decomposition is **lossless**. The standard two-relation lossless condition is that the common attributes functionally determine all attributes of at least one of the two decomposed relations. ([Wikipedia](https://en.wikipedia.org/wiki/Lossless_join_decomposition?utm_source=chatgpt.com "Lossless join decomposition"))

---

## 40. Formal Test for Binary Lossless Decomposition

Suppose:

```text
R → R1, R2
```

Then the decomposition is lossless with respect to FD set `F` when at least one of these holds:

```text
(R1 ∩ R2) → R1
```

or:

```text
(R1 ∩ R2) → R2
```

with the dependency implied by `F`. ([Wikipedia](https://en.wikipedia.org/wiki/Lossless_join_decomposition?utm_source=chatgpt.com "Lossless join decomposition"))

#### In plain English

> The attributes shared by the two relations must be sufficient to determine one entire side.

Another useful phrasing:

> **The common attributes must act as a superkey of at least one resulting relation.**

---

## 41. Lossless Example Using the Formula

Suppose:

```text
R(A, B, C)
```

FD:
#### `DEPARTMENT`

|Dept_ID|Dept_Name|
|--:|---|
|10|IT|
|20|CSE|
|30|ECE|

#### `STUDENT`

| Student_ID | Name  | Dept_ID |
| ---------: | ----- | ------: |
|        101 | Amit  |      10 |
|        102 | Riya  |      20 |
|        103 | Karan |      10 |
```text
A → B
```

Decompose:

```text
R1(A, B)
R2(A, C)
```

Common attributes:

```text
R1 ∩ R2 = {A}
```

Now:

```text
A → B
```

and therefore:

```text
A → AB
```

So:

```text
A → R1
```

Therefore:

```text
LOSSLESS ✅
```

This is the standard form of the binary lossless-decomposition test. ([Wikipedia](https://en.wikipedia.org/wiki/Lossless_join_decomposition?utm_source=chatgpt.com "Lossless join decomposition"))

---

## 42. Lossy Decomposition Example

Now consider:

```text
R(A, B, C)
```

Suppose:

```text
A → B
```

Decompose into:

```text
R1(A, B)
R2(B, C)
```

Common attribute:

```text
B
```

But we do **not** have:

```text
B → A
```

or:

```text
B → C
```

Therefore the lossless condition fails.

Let's see what happens.

Original relation:

|A|B|C|
|---|---|---|
|A1|B1|C1|
|A2|B1|C2|

Projection onto `R1(A,B)`:

|A|B|
|---|---|
|A1|B1|
|A2|B1|

Projection onto `R2(B,C)`:

|B|C|
|---|---|
|B1|C1|
|B1|C2|

Now join them:

|A|B|C|
|---|---|---|
|A1|B1|C1|
|A1|B1|C2|
|A2|B1|C1|
|A2|B1|C2|

But the original had only:

```text
A1 B1 C1
A2 B1 C2
```

The extra tuples:

```text
A1 B1 C2
A2 B1 C1
```

are **spurious tuples**.

Therefore:

```text
LOSSY ❌
```

This is exactly why lossless decomposition matters. A lossy join can create combinations that were never present in the original relation. ([CSCI 3030U](https://csci3030u.science.ontariotechu.ca/chapter_3/chapter_3_section_4.html?utm_source=chatgpt.com "Decomposition: The Good, Bad, and Ugly – Database Systems & Concepts"))

---

## 43. Lossless vs Lossy

|Lossless Decomposition|Lossy Decomposition|
|---|---|
|Original relation can be reconstructed exactly|Cannot reconstruct exactly|
|No spurious tuples|May create spurious tuples|
|Desired|Undesirable|
|`R = ⋈ projections`|Join may produce a superset of original tuples|

#### Memory

> **Lossless = Split → Join → Same data**

---

## 44. Normalization + Lossless Join

This is the complete picture:

```text
Functional Dependencies
          ↓
   Identify redundancy
          ↓
      Normalize
          ↓
      Decompose
          ↓
   Smaller relations
          ↓
    Lossless Join
          ↓
Original information preserved
```

This is why functional dependencies, normal forms and decomposition are taught together rather than as unrelated topics.

---

## 45. How to Solve Normalization Problems in Exams

This is probably the most useful section for numerical questions.

Suppose the question gives:

```text
R(A, B, C, D, E)
```

and:

```text
F = {
    A → B,
    B → C,
    CD → E
}
```

Don't randomly stare at the table and hope normalization reveals itself.

Use this process.

---

### Step 1: Write all Functional Dependencies

Example:

```text
A → B
B → C
CD → E
```

---

### Step 2: Find Candidate Key(s)

Use attribute closure.

For example:

```text
A+
```

Start:

```text
A
```

Then:

```text
A → B
```

so:

```text
A+ = {A,B}
```

Then:

```text
B → C
```

so:

```text
A+ = {A,B,C}
```

If some attributes are still missing, `A` isn't a key.

Try combinations when necessary.

---

## 46. Step 3: Check 1NF

Ask:

```text
Are all values atomic?
```

If yes:

```text
1NF ✅
```

---

## 47. Step 4: Check 2NF

Ask:

```text
Is the candidate key composite?
```

If no:

```text
No partial dependency possible
```

If yes:

Look for:

```text
Part of key → Non-prime attribute
```

If found:

```text
2NF ❌
```

Decompose.

---

## 48. Step 5: Check 3NF

For each FD:

```text
X → Y
```

check:

```text
Is X a superkey?
```

or:

```text
Is Y prime?
```

If neither:

```text
3NF ❌
```

Then look for transitive dependency.

---

## 49. Step 6: Check BCNF

For every non-trivial FD:

```text
X → Y
```

ask only:

```text
Is X a superkey?
```

If no:

```text
BCNF ❌
```

Unlike 3NF, **BCNF does not give you the "RHS is prime" escape clause**. ([RPI Computer Science](https://cs.rpi.edu/~sibel/csci4380/fall2026/lecture_notes/lecture6.html?utm_source=chatgpt.com "Lecture 6 - Normalization continued — CSCI 4380 Database Systems 1 documentation"))

---

## 50. Normalization Decision Tree

```text
                 Relation R
                     │
                     ↓
              Are values atomic?
                /          \
              No            Yes
              ↓              ↓
         Not in 1NF         1NF
                              │
                              ↓
                   Is there a composite key?
                        /            \
                      No              Yes
                      ↓                ↓
                  2NF automatically    Check partial dependency
                                      /       \
                                    Yes        No
                                    ↓           ↓
                                  Not 2NF      2NF
                                                 │
                                                 ↓
                                      Check every FD X → Y
                                                 │
                              ┌──────────────────┴──────────────────┐
                              ↓                                     ↓
                       X is superkey?                     Y is prime?
                              │                                     │
                             Yes                                   Yes
                              ↓                                     ↓
                           Allowed                              Allowed
                              │                                     │
                              └──────────────────┬──────────────────┘
                                                 ↓
                                            Otherwise
                                                 ↓
                                              Not 3NF
                                                 │
                                                 ↓
                                     Check BCNF: X must be
                                      a superkey for EVERY
                                      non-trivial FD
                                                 │
                                                 ↓
                                            BCNF / Not BCNF
```

---

## 51. 1NF, 2NF, 3NF, BCNF in One Example

Take:

```text
R(
    Student_ID,
    Course_ID,
    Student_Name,
    Course_Name,
    Dept_ID,
    Dept_Name
)
```

Suppose:

```text
Student_ID → Student_Name, Dept_ID

Course_ID → Course_Name, Dept_ID

Dept_ID → Dept_Name

(Student_ID, Course_ID) → everything relevant
```

#### 1NF

Assume every cell contains one value:

```text
1NF ✅
```

#### 2NF

Because:

```text
Student_ID → Student_Name
Course_ID → Course_Name
```

and the key is:

```text
(Student_ID, Course_ID)
```

there are partial dependencies.

```text
2NF ❌
```

#### Decompose

```text
STUDENT
(Student_ID, Student_Name, Dept_ID)

COURSE
(Course_ID, Course_Name, Dept_ID)

ENROLLMENT
(Student_ID, Course_ID)
```

Then inspect `STUDENT` and `COURSE`.

If:

```text
Dept_ID → Dept_Name
```

and `Dept_Name` is stored with `Dept_ID`, we'd split department information out to remove transitive dependency:

```text
DEPARTMENT
(Dept_ID, Dept_Name)
```

Thus:

```text
3NF ✅
```

Then check every determinant to see whether it is a superkey in its respective relation.

---

## 52. Common Mistakes in Normalization

### Mistake 1: Thinking every FD must have a primary key on the left

Wrong.

Example:

```text
Dept_ID → Dept_Name
```

`Dept_ID` could be a candidate key of the `DEPARTMENT` relation, while it isn't the primary key of some larger relation containing department information.

Functional dependencies are about **what determines what**, not just about primary keys.

---

### Mistake 2: Thinking 2NF simply means "no partial dependency anywhere"

More precisely, 2NF concerns **non-prime attributes** depending on a proper subset of a candidate key.

A partial dependency involving only prime attributes doesn't by itself violate the standard 2NF definition.

---

### Mistake 3: Thinking 3NF simply means "no transitive dependency"

That's a useful shortcut for understanding, but the **formal test** is:

```text
For every non-trivial X → A:

X is superkey
OR
A is prime
```

Use the formal test when solving questions. ([RPI Computer Science](https://www.cs.rpi.edu/academics/courses/fall24/csci4380/fall2024/course_notes/normalization.html?utm_source=chatgpt.com "Normalization — CSCI 4380 Database Systems 1 documentation"))

---

### Mistake 4: Thinking BCNF and 3NF are the same

They aren't.

```text
BCNF ⟹ 3NF
3NF ⇏ BCNF
```

There are relations that satisfy 3NF but fail BCNF. ([RPI Computer Science](https://cs.rpi.edu/~sibel/csci4380/fall2026/course_notes/normalization.html?utm_source=chatgpt.com "Normalization — CSCI 4380 Database Systems 1 documentation"))

---

### Mistake 5: Decomposing without checking lossless join

Normalization isn't:

```text
"Split the table as much as possible."
```

The decomposition must preserve the information.

A bad decomposition can create spurious tuples when the relations are joined back together. ([CSCI 3030U](https://csci3030u.science.ontariotechu.ca/chapter_3/chapter_3_section_4.html?utm_source=chatgpt.com "Decomposition: The Good, Bad, and Ugly – Database Systems & Concepts"))

---

## 53. 🧠 High-Yield Definitions

#### Functional Dependency

> A functional dependency `X → Y` means that the value of X determines the value of Y.

#### 1NF

> Every attribute contains atomic values and there are no repeating or multi-valued groups.

#### 2NF

> A relation is in 1NF and every non-prime attribute is fully functionally dependent on every candidate key.

#### 3NF

> For every non-trivial FD `X → A`, X is a superkey or A is a prime attribute.

#### BCNF

> For every non-trivial FD `X → Y`, X must be a superkey.

#### Inclusion Dependency

> Values in one attribute set must also occur in another attribute set.

#### Lossless Decomposition

> After decomposition and natural join, the original relation can be reconstructed exactly.

These formulations align with standard database theory references used in university database courses. ([RPI Computer Science](https://www.cs.rpi.edu/~sibel/csci4380/fall2026/lecture_notes/lecture7.html?utm_source=chatgpt.com "Lecture 7 - BCNF & 3NF Decompositions AND ER Models — CSCI 4380 Database Systems 1 documentation"))

---

## 54. 📝 Ultimate Revision Sheet

```text
FUNCTIONAL DEPENDENCY
─────────────────────
X → Y
X = determinant
Y = dependent
```

```text
TRIVIAL FD
──────────
X → Y
where Y ⊆ X
```

```text
FULL FD
───────
Whole X is required to determine Y
```

```text
PARTIAL FD
──────────
Part of composite key → non-prime attribute
```

```text
TRANSITIVE DEPENDENCY
─────────────────────
A → B
B → C
therefore A → C
```

```text
NORMALIZATION
─────────────
Reduce redundancy
Prevent anomalies
Organize relations
```

```text
1NF
───
Atomic values
```

```text
2NF
───
1NF
+
No partial dependency
```

```text
3NF
───
2NF
+
For every X → A:
X is superkey OR A is prime
```

```text
BCNF
────
For every X → Y:
X MUST be superkey
```

```text
RELATIONSHIP
────────────
BCNF → 3NF → 2NF → 1NF
```

```text
INCLUSION DEPENDENCY
────────────────────
R[X] ⊆ S[Y]

Every X value in R
must occur in Y of S
```

```text
LOSSLESS JOIN
─────────────
Decompose
    ↓
Join back
    ↓
Exactly original relation
```

For binary decomposition:

```text
(R1 ∩ R2) → R1
        OR
(R1 ∩ R2) → R2
```

---

## 55. The Most Important Mental Model

Don't memorize normalization as four isolated definitions. Think of it as **four levels of removing bad dependency patterns**:

```text
                NORMALIZATION
                      │
                      ↓
             Remove repeating values
                      │
                     1NF
                      │
                      ↓
            Remove partial dependency
                      │
                     2NF
                      │
                      ↓
           Remove transitive problems
                      │
                     3NF
                      │
                      ↓
       Every determinant must be a key
                      │
                     BCNF
```

Or the brutally compact version:

```text
1NF  → Atomic
2NF  → No Partial
3NF  → No Transitive
BCNF → Determinant = Superkey
```

That four-line chain is worth memorizing **before** attempting normalization numericals.

---

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS U02 - Relational Model and SQL|DBMS Unit 2 - Relational Data Model & Languages]]
- [[DBMS - Relational Normalization|Relational Normalization (Summary Reference)]]
- [[DBMS - Functional Dependency Verification|Functional Dependency Verification via SQL]]
- [[DBMS - Transaction Processing Concepts|Transaction Processing Concepts]]
- [[DBMS - Database Indexing|Database Indexing]]

#### Research basis

The definitions and decomposition principles were cross-checked with database-design texts and university course material from BCcampus, Rensselaer Polytechnic Institute, University of Wollongong, University of Ontario Institute of Technology, and research literature on inclusion dependencies. ([BCcampus Open Publishing](https://opentextbc.ca/dbdesign01/chapter/chapter-12-normalization/?utm_source=chatgpt.com "Chapter 12 Normalization – Database Design – 2nd Edition"))