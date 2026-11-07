---
type: knowledge
domain: programming
status: active
---

# C++

## Definition / Purpose

C++ is a statically typed, compiled, multi-paradigm systems programming language offering fine-grained memory management, zero-cost abstractions, and direct hardware mapping.

## Core Concepts

- **Resource Acquisition Is Initialization (RAII)**: Resource lifecycle (memory, file handles, sockets) is bound to object lifetime via constructors and destructors.
- **Memory Model**:
  - *Stack*: Fast deterministic allocation for local variables with automatic scope-based cleanup.
  - *Heap*: Dynamic memory allocated via `new`/`delete` or smart pointers (`std::unique_ptr`, `std::shared_ptr`).
- **Standard Template Library (STL)**:
  - Sequence containers: `std::vector`, `std::deque`, `std::list`.
  - Associative containers: `std::set`, `std::map` (Red-Black Trees).
  - Unordered containers: `std::unordered_map`, `std::unordered_set` (Hash tables).

## Examples

```cpp
#include <iostream>
#include <vector>
#include <memory>

class SafeBuffer {
    std::unique_ptr<int[]> data;
    size_t size;
public:
    SafeBuffer(size_t n) : size(n), data(std::make_unique<int[]>(n)) {}
    int& operator[](size_t i) { return data[i]; }
};
```

## Practical Use

High-performance computing, operating systems kernels, game engines, and low-latency financial systems.

## Related Concepts

- [[Arrays & Memory|Arrays & Memory]]
- [[Binary Search|Binary Search]]
- [[Programming MOC|Programming MOC]]
