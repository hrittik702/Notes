---
type: knowledge
domain: dsa
status: active
---

# Binary Search

## Definition / Purpose

Binary search is an efficient search algorithm operating on monotonically ordered search spaces that repeatedly bisects the search interval, reducing candidates by half at each step.

## Core Concepts

- **Prerequisite**: The underlying collection or monotonic search predicate must be ordered. Binary search requires a [[Arrays & Memory|sorted array]] or monotonic condition $f(x)$.
- **Complexity**:
  - Time Complexity: $\mathcal{O}(\log n)$ worst and average case.
  - Space Complexity: $\mathcal{O}(1)$ iterative.
- **Index Invariants**: Proper maintenance of `left`, `right`, and safe midpoint calculation (`mid = left + (right - left) // 2`) to avoid 32-bit integer overflow.

## Examples

```python
def binary_search(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

## Practical Use

Database B+ tree leaf searches, bisecting numerical domains in mathematical modeling, and finding thresholds in optimization problems.

## Related Concepts

- [[Arrays & Memory|Arrays & Memory]]
- [[Trees & BST|Trees & BST]]
- [[DSA MOC|DSA MOC]]
