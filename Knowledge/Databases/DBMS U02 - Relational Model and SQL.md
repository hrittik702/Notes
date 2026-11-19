---
type: unit
course: DBMS
unit: 2
aliases:
  - DBMS Unit 2 - Relational Data Model, Relational Languages & SQL
  - Relational Model and SQL
  - Relational Algebra
  - Relational Calculus
  - Unit 2
tags:
  - dbms
  - dbms/unit-02
---

# DBMS Unit 2 - Relational Data Model & Relational Languages 

## 1. Relational Data Model

### 1.1 What is the Relational Data Model?

The **relational data model** represents data in the form of **relations**, which we commonly visualize as tables.

A relation consists of:

- **Rows** → tuples
- **Columns** → attributes
- **Allowed values of an attribute** → domain

For example:

#### STUDENT

| Roll_No | Name  | Branch | Age | Dept_ID |
| ------: | ----- | ------ | --: | ------: |
|     101 | Amit  | IT     |  20 |      10 |
|     102 | Riya  | CSE    |  21 |      10 |
|     103 | Karan | ECE    |  20 |      20 |

Here:

- `STUDENT` = relation

- `Roll_No`, `Name`, `Branch`, `Age`, `Dept_ID` = attributes

- `(101, Amit, IT, 20, 10)` = one tuple

- Possible values of `Age` = its domain


The relational model is the basis for relational query languages including relational algebra, relational calculus and SQL. University database courses commonly treat the relational model, algebra/calculus and SQL as connected parts of the same query-language foundation. ([Oxford CS Department](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/databases/?utm_source=chatgpt.com "Databases"))

### 1.2 Relation

A **relation** is a set of tuples having the same attributes.

Example:

```text
STUDENT(Roll_No, Name, Branch, Age)
```

This is the **relation schema**.

An actual instance could be:

```text
101  Amit   IT   20
102  Riya   CSE  21
103  Karan  ECE  20
```

### 1.2 Attribute

An **attribute** is a property/characteristic of an entity.

Example:

```text
STUDENT(Roll_No, Name, Age, Branch)
```

Attributes are:

```text
Roll_No
Name
Age
Branch
```

In a table, attributes correspond to **columns**.

### 1.3 Tuple

A **tuple** represents one record in a relation.

Example:

```text
(101, 'Amit', 20, 'IT')
```

In a table, a tuple corresponds to a **row**.

#### Easy memory trick

```text
Relation  → Table
Attribute → Column
Tuple     → Row
```

### 1.4 Domain

A **domain** is the set of valid values an attribute can take.

For example:

```text
Age → integers from 17 to 30
Gender → {Male, Female, Other}
Branch → {IT, CSE, ECE, ME}
```

So:

```text
Branch = "Banana"
```

would violate the intended domain.

Domain restrictions are fundamental because a **database should not accept arbitrary garbage** simply because a human managed to type it into a keyboard. Oracle describes data types as defining the domain of values that columns can contain. ([Oracle Documentation](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Data-Types.html?source=%3Aso%3Ach%3Aor%3Aawr%3A%3A%3A%3A&utm_source=chatgpt.com "Data Types"))

---

## 2. Relation Schema vs Relation Instance

This is a common exam question.

### 2.1 Relation Schema

Describes the **structure** of a relation.

```text
STUDENT(Roll_No, Name, Branch, Age)
```

It tells us:

- relation name
    
- attribute names
    
- structure
    

The schema normally changes infrequently.


### 2.2 Relation Instance

Contains the **actual data** at a particular moment.

```text
101 | Amit  | IT  | 20
102 | Riya  | CSE | 21
```

The instance changes whenever we insert, update or delete data.

#### Remember

```text
Schema   = Design / structure
Instance = Current data
```

---

## 3. Degree and Cardinality

### 3.1 Degree

The **degree** of a relation is the number of attributes.

Example:

```text
STUDENT(Roll_No, Name, Branch, Age)
```

There are 4 attributes.

Therefore:

```text
Degree = 4
```

### 3.2 Cardinality

The **cardinality** of a relation is the number of tuples.

If:

```text
STUDENT
101 Amit
102 Riya
103 Karan
104 Neha
```

then:

```text
Cardinality = 4
```

#### Don't confuse them

```text
Degree     → Number of columns
Cardinality → Number of rows
```

---

## 4. Keys and Key Constraints

A **key** is an attribute or set of attributes used to identify tuples uniquely.

Consider:

```text
STUDENT(
    Roll_No,
    Name,
    Email,
    Phone,
    Dept_ID
)
```

### 4.1 Candidate Key

A **candidate key** is a **minimal set of attributes** that uniquely identifies a tuple.

That means:

> It uniquely identifies a tuple, and no attribute can be removed while retaining uniqueness.

Suppose:

```text
Roll_No → unique
Email   → unique
```

Then:

```text
Candidate Keys:
{Roll_No}
{Email}
```

### 4.2 Primary Key

One candidate key is selected as the **primary key**.

Example:

```sql
CREATE TABLE Student (
    Roll_No NUMBER PRIMARY KEY,
    Name VARCHAR2(50),
    Email VARCHAR2(100)
);
```

A primary key must be:

- unique
    
- non-null
    

Oracle documents a primary key as combining `NOT NULL` and uniqueness. ([Oracle Documentation](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/constraint.html?utm_source=chatgpt.com "constraint <meta property=\"og:title\" content=\"constraint</em\"> <meta name=\"application-name\" content=\"SQL Language Reference\"> <meta property=\"og:description\" content=\"Describes SQL grammar and usage.\"> <meta name=\"description\" content=\"Describes SQL grammar and usage.\"> <meta name=\"dcterms.dateCopyrighted\" content=\"2026\"> <meta name=\"dcterms.identifier\" content=\"G57157-07\"> <meta name=\"dcterms.product\" content=\"en/database/oracle/oracle-database/26\"> <meta name=\"dcterms.isVersionOf\" content=\"SQLRF\"> <meta name=\"keywords\" content> <!-- Additional metadata for Learn --> <link rel=\"first\" href=\"./index.html\" title=\"First Page\" type=\"text/html\"> <link rel=\"contents\" href=\"./toc.htm\" title=\"Table of Contents\" type=\"text/html\"> <link rel=\"stylesheet\" href=\"/sp_common/book-template/ohc-book-template/css/book.css\"> <link rel=\"shortcut icon\" href=\"/sp_common/book-template/ohc-common/img/favicon.ico\"> <meta name=\"robots\" content=\"all\"> <link rel=\"schema.dcterms\" href=\"http://purl.org/dc/terms/\"> <script> document.write('<style type=\"text/css\">'); document.write('body > .noscript, body > .noscript ~ * { opacity: 0; }'); document.write('</style>'); </script> <script data-main=\"/sp_common/book-template/ohc-book-template/js/book-config\" src=\"/sp_common/book-template/requirejs/require.js\"></script> <script> if (window.require === undefined) { document.write('<script data-main=\"./sp_common/book-template/ohc-book-template/js/book-config\" src=\"./sp_common/book-template/requirejs/require.js\"><\/script>'); document.write('<link href=\"./sp_common/book-template/ohc-book-template/css/book.css\" rel=\"stylesheet\">'); } </script>"))

### 4.3 Alternate Key

Candidate keys that are **not selected as the primary key** are called alternate keys.

Suppose:

```text
Candidate keys:
Roll_No
Email
```

If:

```text
Roll_No → Primary Key
```

then:

```text
Email → Alternate Key
```

### 4.4 Super Key

A **super key** is any set of attributes that uniquely identifies a tuple.

Possible super keys:

```text
{Roll_No}
{Email}
{Roll_No, Name}
{Roll_No, Branch}
{Email, Name}
```

The extra attributes are allowed.

For example:

```text
{Roll_No, Name}
```

can uniquely identify a student, but `Name` isn't necessary.

### 4.5 Composite Key

A key consisting of **more than one attribute** is called a composite key.

Example:

```text
ENROLLMENT(Student_ID, Course_ID, Marks)
```

A student can take many courses and a course can have many students.

So:

```text
(Student_ID, Course_ID)
```

can uniquely identify an enrollment.

```sql
PRIMARY KEY (Student_ID, Course_ID)
```

### 5.6 Foreign Key

A **foreign key** is an attribute that refers to a key in another table.

Example:
#### DEPARTMENT

|Dept_ID|Dept_Name|
|--:|---|
|10|IT|
|20|CSE|
#### STUDENT

|Roll_No|Name|Dept_ID|
|--:|---|--:|
|101|Amit|10|
|102|Riya|10|
|103|Karan|20|

Here:

```text
DEPARTMENT.Dept_ID
        ↑
        │
STUDENT.Dept_ID
```

`STUDENT.Dept_ID` is a foreign key referencing `DEPARTMENT.Dept_ID`.

Oracle defines a foreign-key constraint as requiring values in one table to match values in another table. ([Oracle Documentation](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/constraint.html?utm_source=chatgpt.com "constraint <meta property=\"og:title\" content=\"constraint</em\"> <meta name=\"application-name\" content=\"SQL Language Reference\"> <meta property=\"og:description\" content=\"Describes SQL grammar and usage.\"> <meta name=\"description\" content=\"Describes SQL grammar and usage.\"> <meta name=\"dcterms.dateCopyrighted\" content=\"2026\"> <meta name=\"dcterms.identifier\" content=\"G57157-07\"> <meta name=\"dcterms.product\" content=\"en/database/oracle/oracle-database/26\"> <meta name=\"dcterms.isVersionOf\" content=\"SQLRF\"> <meta name=\"keywords\" content> <!-- Additional metadata for Learn --> <link rel=\"first\" href=\"./index.html\" title=\"First Page\" type=\"text/html\"> <link rel=\"contents\" href=\"./toc.htm\" title=\"Table of Contents\" type=\"text/html\"> <link rel=\"stylesheet\" href=\"/sp_common/book-template/ohc-book-template/css/book.css\"> <link rel=\"shortcut icon\" href=\"/sp_common/book-template/ohc-common/img/favicon.ico\"> <meta name=\"robots\" content=\"all\"> <link rel=\"schema.dcterms\" href=\"http://purl.org/dc/terms/\"> <script> document.write('<style type=\"text/css\">'); document.write('body > .noscript, body > .noscript ~ * { opacity: 0; }'); document.write('</style>'); </script> <script data-main=\"/sp_common/book-template/ohc-book-template/js/book-config\" src=\"/sp_common/book-template/requirejs/require.js\"></script> <script> if (window.require === undefined) { document.write('<script data-main=\"./sp_common/book-template/ohc-book-template/js/book-config\" src=\"./sp_common/book-template/requirejs/require.js\"><\/script>'); document.write('<link href=\"./sp_common/book-template/ohc-book-template/css/book.css\" rel=\"stylesheet\">'); } </script>"))

### Types of Keys in DBMS

| Key Type          | Uniqueness? | NULL Allowed? | Example                        |
| ----------------- | ----------: | ------------: | ------------------------------ |
| **Candidate Key** |           ✅ |             ❌ | `{Roll_No}`, `{Email}`         |
| **Primary Key**   |           ✅ |             ❌ | `Roll_No`                      |
| **Alternate Key** |           ✅ |       Usecase | `Email`                        |
| **Super Key**     |           ✅ |       Depends | `{Roll_No}`, `{Roll_No, Name}` |
| **Foreign Key**   |           ❌ |    ✅ Possible | `Dept_ID`                      |
| **Composite Key** |           ✅ |       Depends | `{Student_ID, Course_ID}`      |
| **Simple Key**    |           ✅ |       Depends | `Roll_No`                      |
#### Example

Suppose:

```text
STUDENT
------------------------------
Roll_No   Name   Email   Dept_ID
101       Amit   a@x.com  10
102       Riya   r@x.com  20
```

Here:

```text
Roll_No → Candidate Key
Email   → Candidate Key
```

If we choose:

```text
Roll_No → Primary Key
```

then:

```text
Email → Alternate Key
```

And:

```text
Dept_ID → Foreign Key
```

if it references:

```text
DEPARTMENT(Dept_ID)
```

### The most important relationship

```text
Super Key
    ↓ remove unnecessary attributes
Candidate Key
    ↓ choose one
Primary Key
```

So remember:

> **Every candidate key is a super key, but every super key is not a candidate key.**

And:

> **Every primary key is a candidate key, but every candidate key is not the primary key.**

#### 🧠 One-line memory trick

```text
Super      → Can identify
Candidate  → Minimal identifier
Primary    → Chosen identifier
Alternate  → Candidate not chosen
Foreign    → References another table
Composite  → Multiple attributes
Simple     → Single attribute
```

The **Super Key → Candidate Key → Primary Key** hierarchy is the one you should absolutely know for the exam.

---
## 5. Integrity Constraints

An **integrity constraint** is a rule that restricts what values can be stored in a database. They exist to maintain **correctness and consistency**.

Oracle documents constraints such as `NOT NULL`, `UNIQUE`, `PRIMARY KEY`, `FOREIGN KEY`, and `CHECK`.

```text
Integrity Constraints
│
├── Domain Constraints
├── Key Constraints
├── Entity Integrity
└── Referential Integrity
```

### 5.1. Domain Constraint

A domain constraint ensures that an attribute contains values from an appropriate domain.

Example:

```sql
Age NUMBER CHECK (Age >= 17);
```

Therefore:

```text
Age = 20   ✅
Age = 25   ✅
Age = -5   ❌
```

Another example:

```sql
Gender VARCHAR2(10) CHECK (Gender IN ('Male', 'Female', 'Other'));
```

This prevents invalid values.

### 5.2 Entity Integrity

#### Rule

> **Primary key cannot be NULL.**

Why?

Because a primary key identifies a tuple. If the identifier itself is missing, the tuple cannot be reliably identified.

Example:

```text
STUDENT

Roll_No | Name
--------|------
101     | Amit
NULL    | Riya    ❌
```

The second row violates **entity integrity**.

#### Remember

```text
Entity Integrity
       ↓
Primary Key
       ↓
Cannot be NULL
```

### 5.3 Referential Integrity

Referential integrity concerns **relationships between tables**.

Suppose:

#### DEPARTMENT

```text
Dept_ID
10
20
```

#### STUDENT

```text
Roll_No | Dept_ID
101     | 10
102     | 20
103     | 50  ❌
```

`Dept_ID = 50` does not exist in the parent table.

Therefore, the foreign-key value is invalid.

#### Rule

> A foreign-key value must correspond to an appropriate referenced key value, unless the foreign key permits NULL.

This prevents **dangling references**.

### Entity vs Referential Integrity

|Entity Integrity|Referential Integrity|
|---|---|
|Deals with primary key|Deals with foreign key|
|PK cannot be NULL|FK must reference valid parent key value, subject to nullability|
|Maintains identity of tuples|Maintains relationships between tables|

#### Perfect exam line

> Entity integrity ensures that every tuple is uniquely and reliably identifiable, while referential integrity ensures that references between related relations remain valid.

---

## 6. Relational Algebra

Relational algebra is a **procedural formal query language**.

It tells us: **What operation should be performed and how the result is obtained.**

A relational algebra operation takes relation(s) as input and produces a relation as output. ([IIT Computer Science](https://cs.iit.edu/~glavic/cs425/16summer/slides/ch02-rel-model.pdf?utm_source=chatgpt.com "Chapter 1:  Introduction"))

### 6.1. Basic Relational Algebra Operators

The fundamental operators are:

1. Selection - σ
2. Projection - π
3. Union - U
4. Set Difference = -
5. Cartesian Product - x 
6. Rename - ρ
7. Intersection - ∩
8. Join - ⋈
9. Division - ÷

#### 6.1.1 Selection Operator `σ`

Selection chooses **rows** satisfying a condition.

Notation:

```text
σ condition (Relation)
```

Relation : Student

| Roll_No | Name  | Branch | Age |
| ------: | ----- | ------ | --: |
|     101 | Amit  | IT     |  20 |
|     102 | Riya  | CSE    |  21 |
|     103 | Karan | IT     |  22 |

Find students whose age is greater than 20:

```text
σ Age > 20 (STUDENT)
```

Result:

|Roll_No|Name|Branch|Age|
|--:|---|---|--:|
|102|Riya|CSE|21|
|103|Karan|IT|22|
SQL equivalent:

```sql
SELECT *
FROM Student
WHERE Age > 20;
```

#### 6.1.2 Projection Operator `π`

Projection chooses **columns**.

Notation:

```text
π attribute1, attribute2 (Relation)
```

Example:

```text
π Name, Branch (STUDENT)
```

Result:

|Name|Branch|
|---|---|
|Amit|IT|
|Riya|CSE|
|Karan|IT|

SQL:

```sql
SELECT Name, Branch
FROM Student;
```

This is extremely important.

|Operation|Works on|Symbol|
|---|---|---|
|Selection|Rows|`σ`|
|Projection|Columns|`π`|
#### 6.1.3 Union `∪`

Union combines tuples from two compatible relations.

```text
R ∪ S
```

For union to be valid, relations must be **union-compatible**, meaning their corresponding structures must be compatible.

Example:

```text
IT_STUDENTS
101
102

CSE_STUDENTS
102
103
```

Then:

```tex
IT_STUDENTS ∪ CSE_STUDENTS
```

produces:

```text
101
102
103
```

Duplicate `102` appears only once under set semantics.

#### 6.1.4 Set Difference `−`

Difference returns tuples that exist in the first relation but **not** in the second.

```text
R − S
```

Example:

```text
A = {1,2,3,4}
B = {3,4,5}
```

Then:

```text
A − B = {1,2}
```

SQL equivalent in Oracle is commonly:

```sql
SELECT ...
FROM A
MINUS
SELECT ...
FROM B;
```

Oracle defines `MINUS` as returning distinct rows from the first query that are absent from the second. ([Oracle Documentation](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Set-Operators.html?utm_source=chatgpt.com "Set Operators"))

#### 6.1.5 Intersection `∩`

Returns tuples common to both relations.

```text
R ∩ S
```

Example:

```text
A = {1,2,3,4}
B = {3,4,5}
```

Then:

```text
A ∩ B = {3,4}
```

SQL:

```sql
SELECT ID FROM A
INTERSECT
SELECT ID FROM B;
```

#### 6.1.6 Cartesian Product `×`

Cartesian product combines **every tuple of one relation with every tuple of another**.

```text
R × S
```

Suppose:
#### STUDENT

```text
101
102
```

#### COURSE

```text
DBMS
DAA
```

Then:

```text
STUDENT × COURSE
```

produces:

```text
101 DBMS
101 DAA
102 DBMS
102 DAA
```

If:

```text
|R| = m
|S| = n
```

then:

```text
|R × S| = m × n
```

Cartesian product is also the conceptual basis for understanding how joins combine relations.

#### 6.1.7 Rename Operator `ρ`

Rename is used to rename a relation or its attributes.

```text
ρ NewName (R)
```

Example:

```text
ρ S (STUDENT)
```

renames `STUDENT` to `S`.

This becomes particularly useful when the **same relation is referenced multiple times**, such as in a self-join.

#### 6.1.8 Join

A **join** combines rows from two relations based on a condition.

Conceptually:

```text
R ⋈ condition S
```

Example:

##### STUDENT

|Roll_No|Name|Dept_ID|
|--:|---|--:|
|101|Amit|10|
|102|Riya|20|

##### DEPARTMENT

|Dept_ID|Dept_Name|
|--:|---|
|10|IT|
|20|CSE|

Join:

```text
STUDENT ⋈ STUDENT.Dept_ID = DEPARTMENT.Dept_ID DEPARTMENT
```

SQL equivalent : 
```sql
select Roll_No, Name, Dept_Name from STUDENT s join departement d on s.dept_id = d.dept_id;
```

Result:

|Roll_No|Name|Dept_Name|
|--:|---|---|
|101|Amit|IT|
|102|Riya|CSE|

Oracle describes a join as a query combining rows from two or more tables, with join conditions determining which combinations qualify. ([Oracle Documentation](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Joins.html?utm_source=chatgpt.com "Joins"))

##### Types of Joins

###### 6.1.8.1 Inner Join

Returns only matching rows.

```sql
SELECT s.Name, d.Dept_Name
FROM Student s
INNER JOIN Department d
ON s.Dept_ID = d.Dept_ID;
```

###### 6.1.8.2 Equi Join

Join condition uses equality:

```sql
ON s.Dept_ID = d.Dept_ID
```

###### 6.1.8.3 Natural Join

Automatically joins columns having the same name and compatible meaning.

```sql
SELECT *
FROM Student
NATURAL JOIN Department;
```

Use carefully in real applications because automatic matching can become surprising when schemas change. Human beings have once again created a feature that behaves perfectly until someone changes a column name.
###### 6.1.8.4 Outer Joins

Outer joins preserve unmatched rows.

###### 6.1.8.4.1 LEFT OUTER JOIN

Keeps all rows from the left table.

```sql
SELECT s.Name, d.Dept_Name
FROM Student s
LEFT JOIN Department d
ON s.Dept_ID = d.Dept_ID;
```

###### 6.1.8.4.2 RIGHT OUTER JOIN

Keeps all rows from the right table.

###### 6.1.8.4.3 FULL OUTER JOIN

Keeps unmatched rows from both sides.

#### 6.1.9 Division Operator `÷`

Division is useful for queries involving **"all"**.

Example:

Suppose:

```text
STUDENT_COURSE(Student, Course)
```

contains:

```text
A → DBMS
A → DAA
A → OS
B → DBMS
B → DAA
C → DBMS
```

Question:

> Find students who have completed **all required courses**.

This is the type of query relational division is designed to express.

```text
STUDENT_COURSE ÷ REQUIRED_COURSES
```

#### Memory

> **Division → "for all" type queries**

This is an important conceptual point for exams.

---

## 7. Relational Calculus

Relational calculus is a **non-procedural/declarative** formal query language.

Instead of saying:

> "First perform this operation, then that operation..."

we describe:

> **What tuples we want.**

University database material describes relational algebra as operational/procedural and relational calculus as non-operational/declarative. ([UW Computer Sciences User Pages](https://pages.cs.wisc.edu/~zuyu/files/dbms3e.pdf?utm_source=chatgpt.com "PDF Printing 600 dpi"))

There are two types:

```text
Relational Calculus
│
├── Tuple Relational Calculus (TRC)
└── Domain Relational Calculus (DRC)
```

### 7.1 Tuple Relational Calculus (TRC)

TRC uses **tuple variables**.

General form:

```text
{ t | P(t) }
```

Meaning:

> Set of tuples `t` such that predicate `P(t)` is true.

Suppose:

```text
STUDENT(Roll_No, Name, Branch, Age)
```

Find students whose age is greater than 20.

Conceptually:

```text
{ t | STUDENT(t) AND t.Age > 20 }
```

The focus is on the **tuple**.

### 7.2 Domain Relational Calculus (DRC)

DRC uses **domain variables**, meaning individual attribute values.

General idea:

```text
{ <x1, x2, ..., xn> | P(x1, x2, ..., xn) }
```

For:

```text
STUDENT(Roll_No, Name, Branch, Age)
```

we could represent the desired result with variables such as:

```text
{ <r, n> |
  ∃b ∃a (
      STUDENT(r,n,b,a)
      AND a > 20
  )
}
```

Meaning:

> Return roll number `r` and name `n` for a student whose age `a` is greater than 20.

### TRC vs DRC

|TRC|DRC|
|---|---|
|Uses tuple variables|Uses domain/attribute variables|
|Variable represents a tuple|Variable represents an attribute value|
|Focuses on rows|Focuses on individual values|
|Form: `{t \| P(t)}`|Form: `{<x1,...,xn> \| P(...)}`|

### 27. Relational Algebra vs Relational Calculus

|Relational Algebra|Relational Calculus|
|---|---|
|Procedural|Declarative|
|Describes how to obtain result|Describes what result is required|
|Uses operators|Uses predicates/formulas|
|Selection, projection, join etc.|Tuple/domain variables|
|Useful as a formal operational representation|Provides declarative query foundation|

Relational algebra and safe relational calculus are equivalent in expressive power under the classical relational model, a result associated with **Codd's theorem**. ([IIT Computer Science](https://cs.iit.edu/~glavic/cs425/14fall/slides/ch03-formal-languages.pdf?utm_source=chatgpt.com "Relationship between Relational Algebra and Tuple (Domain) Calculus"))


## 84. High-Yield Exam Concepts

For your class test, these deserve special attention:

```text
VERY IMPORTANT
───────────────
✓ Keys
✓ Entity integrity
✓ Referential integrity
✓ Domain constraints
✓ Relational algebra operators
✓ Selection vs projection
✓ Relational algebra vs calculus
✓ Tuple vs domain calculus
✓ SQL command types
✓ SQL data types
✓ SQL operators + precedence
✓ Queries and subqueries
✓ Aggregate functions
✓ GROUP BY + HAVING
✓ Joins
✓ UNION / INTERSECT / MINUS
✓ Cursors
✓ Triggers
✓ Procedures
```

The theoretical part is not just decoration. Universities commonly teach relational algebra/calculus precisely because they form the formal foundation behind relational querying and SQL. ([Oxford CS Department](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/databases/?utm_source=chatgpt.com "Databases"))

---

## 85. 📝 Key Takeaways

```text
RELATIONAL MODEL
────────────────
Relation     = Table
Tuple        = Row
Attribute    = Column
Domain       = Allowed values
Degree       = Number of attributes
Cardinality  = Number of tuples
```

```text
KEYS
────
Super Key
   ↓
Candidate Key
   ↓
Primary Key

Foreign Key
   ↓
References another relation
```

```text
INTEGRITY
─────────
Entity Integrity
→ Primary Key cannot be NULL

Referential Integrity
→ Foreign Key must reference valid parent key

Domain Constraint
→ Values must satisfy allowed domain/rule
```

```text
RELATIONAL ALGEBRA
──────────────────
σ → Selection → Rows
π → Projection → Columns
∪ → Union
− → Difference
∩ → Intersection
× → Cartesian Product
ρ → Rename
⋈ → Join
÷ → Division / "for all"
```

```text
SQL
───
DDL → Structure
DML → Data manipulation
DQL → Retrieval
DCL → Privileges
TCL → Transactions
```

```text
PL/SQL
──────
Cursor  → Process result rows
Trigger → Automatically fires on event
Procedure → Explicitly called named program
```

---

## 86. 🧠 Memory Map for Unit 2

```text
                         DBMS UNIT 2
                              │
          ┌───────────────────┴───────────────────┐
          │                                       │
   RELATIONAL MODEL                              SQL
          │                                       │
    ┌─────┴─────┐                  ┌──────────────┴─────────────┐
    │           │                  │                            │
  Concepts   Constraints       Basic SQL                   Advanced SQL
    │           │                  │                            │
    │      ┌────┼────┐            │               ┌────────────┼─────────┐
    │      │    │    │            │               │            │         │
Relation  Key  Entity Refer.     Data Types      Queries     Joins     Set Ops
Tuple     Domain Integrity Integrity             │                       │
Attribute                             ┌───────────┼─────────┐       UNION
Domain                                │           │         │       INTERSECT
Schema                            Subquery    Aggregate     │       MINUS
Instance                          GROUP BY     Functions    │
                                                        INSERT
                                                        UPDATE
                                                        DELETE
                                                           │
                                                     PL/SQL
                                                           │
                                             ┌─────────────┼─────────────┐
                                             │             │             │
                                           Cursor       Trigger       Procedure
```

#### The single most important conceptual distinction

```text
Relational Algebra
        ↓
       HOW

Relational Calculus
        ↓
       WHAT

SQL
        ↓
Practical declarative language
```

That three-part relationship makes a large chunk of this unit much easier to organize in your head.

---

## Related Concepts

- [[DBMS - Knowledge Map|DBMS Knowledge Map]]
- [[DBMS U01 - Foundations and ER Modeling|DBMS Unit 1 - Foundations & ER Modeling]]
- [[DBMS - Structured Query Language|Structured Query Language (SQL Comprehensive Guide)]]
- [[DBMS - SQL Joins|SQL Joins (Quick Reference)]]
- [[DBMS U03 - Normalization|DBMS Unit 3 - Normalization]]
- [[DBMS - Database Indexing|Database Indexing]]

#### Research basis

The explanations above were cross-checked against Oracle's current SQL/PL-SQL documentation for constraints, SQL statements, data types, literals, queries, joins, set operators, aggregate functions, views, indexes, cursors, triggers and procedures, plus university database course material covering relational algebra/calculus. ([Oracle Documentation](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/constraint.html?utm_source=chatgpt.com "constraint <meta property=\"og:title\" content=\"constraint</em\"> <meta name=\"application-name\" content=\"SQL Language Reference\"> <meta property=\"og:description\" content=\"Describes SQL grammar and usage.\"> <meta name=\"description\" content=\"Describes SQL grammar and usage.\"> <meta name=\"dcterms.dateCopyrighted\" content=\"2026\"> <meta name=\"dcterms.identifier\" content=\"G57157-07\"> <meta name=\"dcterms.product\" content=\"en/database/oracle/oracle-database/26\"> <meta name=\"dcterms.isVersionOf\" content=\"SQLRF\"> <meta name=\"keywords\" content> <!-- Additional metadata for Learn --> <link rel=\"first\" href=\"./index.html\" title=\"First Page\" type=\"text/html\"> <link rel=\"contents\" href=\"./toc.htm\" title=\"Table of Contents\" type=\"text/html\"> <link rel=\"stylesheet\" href=\"/sp_common/book-template/ohc-book-template/css/book.css\"> <link rel=\"shortcut icon\" href=\"/sp_common/book-template/ohc-common/img/favicon.ico\"> <meta name=\"robots\" content=\"all\"> <link rel=\"schema.dcterms\" href=\"http://purl.org/dc/terms/\"> <script> document.write('<style type=\"text/css\">'); document.write('body > .noscript, body > .noscript ~ * { opacity: 0; }'); document.write('</style>'); </script> <script data-main=\"/sp_common/book-template/ohc-book-template/js/book-config\" src=\"/sp_common/book-template/requirejs/require.js\"></script> <script> if (window.require === undefined) { document.write('<script data-main=\"./sp_common/book-template/ohc-book-template/js/book-config\" src=\"./sp_common/book-template/requirejs/require.js\"><\/script>'); document.write('<link href=\"./sp_common/book-template/ohc-book-template/css/book.css\" rel=\"stylesheet\">'); } </script>"))