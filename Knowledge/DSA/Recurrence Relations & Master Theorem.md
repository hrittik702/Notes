# Recurrence Relations & Master Theorem

## 1. What is a Recurrence Relation?

A **recurrence relation** is an equation that defines the running time of a problem in terms of the running time of a **smaller input size**.

It is commonly used to analyze **recursive algorithms**.

For example, consider **Merge Sort**.

Merge Sort divides an array into two halves, recursively sorts both halves, and then merges them in linear time.

So its running time can be written as:

T(n)=2T(n2)+Θ(n)T(n)=2T\left(\frac{n}{2}\right)+\Theta(n)

Here:

- `T(n)` → running time for input size `n`
    
- $2T(n/2)$ → two recursive calls, each working on half the input
    
- $\Theta(n)$ → time required to merge the two halves
    

Therefore, a recurrence relation basically describes:

> **Recursive work + work done outside recursion**

---

## 2. General Form of a Recurrence Relation

A common recurrence for divide-and-conquer algorithms is:

T(n)=aT(nb)+f(n)T(n)=aT\left(\frac{n}{b}\right)+f(n)

where:

- `a` = number of recursive subproblems
    
- `n/b` = size of each subproblem
    
- $f(n)$ = work done outside the recursive calls
    
- `T(n)` = total running time
    

#### Example

T(n)=2T(n2)+nT(n)=2T\left(\frac{n}{2}\right)+n

Here:

- $a=2$
    
- $b=2$
    
- $f(n)=n$
    

This is the recurrence of Merge Sort.

---

## 3. Why Do We Need to Solve Recurrences?

Writing the recurrence is only half the job.

Suppose:

T(n)=2T(n2)+nT(n)=2T\left(\frac{n}{2}\right)+n

We want to determine the asymptotic complexity of this recurrence.

The solution tells us how the running time grows as `n` becomes large.

For example:

T(n)=Θ(nlog⁡n)T(n)=\Theta(n\log n)

This is why recurrence relations are important in **analysis of recursive and divide-and-conquer algorithms**.

---

## 4. Master Theorem

The **Master Theorem** is a method for solving recurrences of the form:

T(n)=aT(nb)+f(n)T(n)=aT\left(\frac{n}{b}\right)+f(n)

Instead of repeatedly expanding the recurrence, we compare:

f(n)f(n)

with:

nlog⁡ban^{\log_b a}

The quantity

nlog⁡ban^{\log_b a}

represents the total contribution of the recursive part.

The Master Theorem tells us which part dominates the growth.

---

## 5. Master Theorem Formula

For:

$T(n)=aT\left(\frac{n}{b}\right)+f(n)$

calculate:

$p=\log_b a$

Then compare $f(n)$ with:

$np=nlog⁡ban^p=n^{\log_b a}$

There are **three main cases**.

---

## 6. Case 1: Recursive Work Dominates

If:

f(n)=O(nlog⁡ba−ϵ)f(n)=O\left(n^{\log_b a-\epsilon}\right)

for some constant $\epsilon>0$, then:

T(n)=Θ(nlog⁡ba)\boxed{T(n)=\Theta\left(n^{\log_b a}\right)}

#### Meaning

The recursive calls contribute more work than the non-recursive part.

---

### Example

Consider:

T(n)=8T(n2)+n2T(n)=8T\left(\frac{n}{2}\right)+n^2

#### Step 1: Identify `a`, `b`, and `f(n)`

$a=8$

$b=2$

$f(n)=n^2$

#### Step 2: Calculate

log⁡28=3\log_2 8=3

Therefore:

nlog⁡28=n3n^{\log_2 8}=n^3

#### Step 3: Compare

n2<n3n^2 < n^3

So `f(n)` grows polynomially slower than $n^3$.

This is **Case 1**.

Therefore:

T(n)=Θ(n3)\boxed{T(n)=\Theta(n^3)}

---

## 7. Case 2: Both Contributions Are Equal

If:

f(n)=Θ(nlog⁡balog⁡kn)f(n)=\Theta\left(n^{\log_b a}\log^k n\right)

where $k\geq0$, then:

T(n)=Θ(nlog⁡balog⁡k+1n)\boxed{ T(n)=\Theta\left(n^{\log_b a}\log^{k+1}n\right) }

#### Meaning

The recursive work and non-recursive work have approximately the same asymptotic growth.

This is the case that appears frequently in standard divide-and-conquer algorithms.

---

### Example: Merge Sort

Consider:

T(n)=2T(n2)+nT(n)=2T\left(\frac{n}{2}\right)+n

#### Step 1: Identify values

$a=2$

$b=2$

$f(n)=n$

#### Step 2: Calculate

log⁡22=1\log_2 2=1

Therefore:

nlog⁡22=nn^{\log_2 2}=n

#### Step 3: Compare

f(n)=nf(n)=n

and:

nlog⁡22=nn^{\log_2 2}=n

They are the same order.

Thus this is **Case 2** with:

k=0k=0

Therefore:

T(n)=Θ(nlog⁡n)T(n)=\Theta(n\log n)

Hence:

T(n)=Θ(nlog⁡n)\boxed{T(n)=\Theta(n\log n)}

---

## 8. Case 3: Non-Recursive Work Dominates

If:

f(n)=Ω(nlog⁡ba+ϵ)f(n)=\Omega\left(n^{\log_b a+\epsilon}\right)

for some constant $\epsilon>0$, and the standard regularity condition holds:

af(nb)≤cf(n)af\left(\frac{n}{b}\right)\leq cf(n)

for some constant $c<1$ and sufficiently large `n`, then:

T(n)=Θ(f(n))\boxed{T(n)=\Theta(f(n))}

#### Meaning

The work done outside the recursive calls grows faster than the recursive contribution.

---

### Example

Consider:

T(n)=2T(n2)+n2T(n)=2T\left(\frac{n}{2}\right)+n^2

#### Step 1: Identify values

$a=2$

$b=2$

$f(n)=n^2$

#### Step 2: Calculate

log⁡22=1\log_2 2=1

Therefore:

nlog⁡22=nn^{\log_2 2}=n

#### Step 3: Compare

f(n)=n2f(n)=n^2

which grows faster than:

nn

So this is **Case 3**.

Therefore:

T(n)=Θ(n2)\boxed{T(n)=\Theta(n^2)}

---

## 9. Master Theorem Summary

For:

T(n)=aT(nb)+f(n)T(n)=aT\left(\frac{n}{b}\right)+f(n)

let:

p=log⁡bap=\log_b a

Then compare $f(n)$ with $n^p$.

|Case|Condition|Result|
|---|---|---|
|**Case 1**|$f(n)=O(n^{p-\epsilon})$|$\Theta(n^p)$|
|**Case 2**|$f(n)=\Theta(n^p\log^k n)$|$\Theta(n^p\log^{k+1}n)$|
|**Case 3**|$f(n)=\Omega(n^{p+\epsilon})$ + regularity condition|$\Theta(f(n))$|

This can be remembered as:

```text
                Compare f(n) with n^(log_b a)
                              |
             ┌────────────────┼────────────────┐
             ↓                ↓                ↓
       f(n) is smaller    Same order       f(n) is larger
             |                |                |
          Case 1           Case 2           Case 3
             |                |                |
       Θ(n^log_b a)    Θ(n^log_b a log n)    Θ(f(n))
```

---

## 10. Step-by-Step Method to Solve Using Master Theorem

Whenever you see a recurrence:

T(n)=aT(nb)+f(n)T(n)=aT\left(\frac{n}{b}\right)+f(n)

follow these steps.

#### Step 1: Identify `a`

Count the number of recursive subproblems.

#### Step 2: Identify `b`

Determine how much the input size is divided by.

#### Step 3: Identify `f(n)`

Find the work performed outside the recursive calls.

#### Step 4: Calculate

nlog⁡ban^{\log_b a}

#### Step 5: Compare

Compare $f(n)$ with $n^{\log_b a}$.

#### Step 6: Select the appropriate case

Use Case 1, Case 2, or Case 3.

#### Step 7: Write the final $\Theta$ complexity

---

## 11. Example: Binary Search

Binary Search divides the problem into **one half** and performs constant work.

Therefore:

T(n)=T(n2)+Θ(1)T(n)=T\left(\frac{n}{2}\right)+\Theta(1)

Here:

$a=1$

$b=2$

$f(n)=1$

Calculate:

log⁡21=0\log_2 1=0

Therefore:

nlog⁡21=n0=1n^{\log_2 1}=n^0=1

Since:

f(n)=Θ(1)f(n)=\Theta(1)

this is **Case 2**.

Therefore:

T(n)=Θ(log⁡n)\boxed{T(n)=\Theta(\log n)}

---

## 12. Example: Merge Sort

Merge Sort:

T(n)=2T(n2)+Θ(n)T(n)=2T\left(\frac{n}{2}\right)+\Theta(n)

Here:

$a=2$

$b=2$

$f(n)=n$

Calculate:

nlog⁡22=nn^{\log_2 2}=n

Since:

f(n)=Θ(n)f(n)=\Theta(n)

we use Case 2.

Therefore:

T(n)=Θ(nlog⁡n)\boxed{T(n)=\Theta(n\log n)}

---

## 13. Example: Another Recurrence

Consider:

T(n)=4T(n2)+nT(n)=4T\left(\frac{n}{2}\right)+n

Here:

$a=4$

$b=2$

$f(n)=n$

Calculate:

log⁡24=2\log_2 4=2

Therefore:

nlog⁡24=n2n^{\log_2 4}=n^2

Compare:

n<n2n < n^2

So this is **Case 1**.

Therefore:

T(n)=Θ(n2)\boxed{T(n)=\Theta(n^2)}

---

## 14. Example: Larger Non-Recursive Work

Consider:

T(n)=3T(n2)+n2T(n)=3T\left(\frac{n}{2}\right)+n^2

Here:

$a=3$

$b=2$

$f(n)=n^2$

Calculate:

nlog⁡23≈n1.585n^{\log_2 3}\approx n^{1.585}

Compare:

n2>n1.585n^2 > n^{1.585}

Therefore, `f(n)` dominates.

This falls under **Case 3**, assuming the regularity condition is satisfied.

Hence:

T(n)=Θ(n2)\boxed{T(n)=\Theta(n^2)}

---

## 15. When Master Theorem Cannot Be Used

The Master Theorem is **not a universal recurrence solver**.

It applies specifically to recurrences of the form:

T(n)=aT(nb)+f(n)T(n)=aT\left(\frac{n}{b}\right)+f(n)

It cannot directly solve recurrences such as:

T(n)=T(n−1)+nT(n)=T(n-1)+n

or:

T(n)=T(n−2)+T(n−1)+1T(n)=T(n-2)+T(n-1)+1

because they do not have the required divide-and-conquer structure.

For such recurrences, other methods may be used, such as:

- Iteration
    
- Substitution
    
- Recursion tree
    
- Characteristic equations
    
- Other advanced recurrence techniques
    

---

## 16. The Main Idea Behind Master Theorem

The easiest way to understand the theorem is:

> **Find how much work the recursive calls generate, find how much work is done outside recursion, and determine which one grows faster.**

For:

T(n)=aT(nb)+f(n)T(n)=aT\left(\frac{n}{b}\right)+f(n)

the recursive contribution is characterized by:

nlog⁡ban^{\log_b a}

Then:

```text
f(n) smaller
      ↓
Recursive part dominates
      ↓
Case 1
      ↓
Θ(n^log_b a)


f(n) same order
      ↓
Both contribute equally
      ↓
Case 2
      ↓
Θ(n^log_b a log n)


f(n) larger
      ↓
Non-recursive part dominates
      ↓
Case 3
      ↓
Θ(f(n))
```

---

### 📝 Key Takeaways

- A **recurrence relation** expresses the running time of a problem in terms of smaller instances of the same problem.
    
- The standard Master Theorem form is:
    

T(n)=aT(nb)+f(n)T(n)=aT\left(\frac{n}{b}\right)+f(n)

- Calculate:
    

nlog⁡ban^{\log_b a}

- Compare it with $f(n)$.
    
- **Case 1:** recursive part dominates.
    
- **Case 2:** both parts have the same asymptotic order.
    
- **Case 3:** non-recursive part dominates.
    
- Binary Search gives $\Theta(\log n)$.
    
- Merge Sort gives $\Theta(n\log n)$.
    
- Master Theorem applies mainly to **divide-and-conquer recurrences**, not arbitrary recursive equations.