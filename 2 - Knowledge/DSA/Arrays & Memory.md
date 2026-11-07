---
type: knowledge
domain: dsa
status: active
---

# Arrays & Memory

## Definition / Purpose

An array is a linear data structure storing elements of homogeneous type in contiguous physical memory addresses, allowing $\mathcal{O}(1)$ random access by index calculation.

## Core Concepts

- **Memory Addressing Formula**: For base address $B$ and element byte size $S$:
  $$\text{Address}(A[i]) = B + i \times S$$
- **Cache Locality**: Contiguous storage leverages CPU L1/L2 cache prefetching, making array scans dramatically faster than pointer-chasing structures.
- **Static vs Dynamic Arrays**: Static arrays have fixed bounds; dynamic arrays (e.g., `std::vector`, Python `list`) double capacity upon exhaustion, yielding amortized $\mathcal{O}(1)$ append.

## Practical Use

Foundation for matrix computation, image buffers, database table row scans, and tensor representations in deep learning.

## Related Concepts

- [[Binary Search|Binary Search]]
- [[C++|C++ Memory Model]]
- [[DSA MOC|DSA MOC]]
