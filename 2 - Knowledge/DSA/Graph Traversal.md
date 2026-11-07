---
type: knowledge
domain: dsa
status: active
---

# Graph Traversal

## Definition / Purpose

Graph traversal refers to systematically visiting every vertex and edge in a graph structure, discovering connectivity, shortest unweighted paths, and topological structures.

## Core Concepts

- **Breadth-First Search (BFS)**:
  - Traversal strategy: Level-by-level using a FIFO queue.
  - Guarantees shortest path in unweighted graphs.
  - Complexity: $\mathcal{O}(V + E)$ time, $\mathcal{O}(V)$ space.
- **Depth-First Search (DFS)**:
  - Traversal strategy: Deep branch exploration using recursion or explicit LIFO stack.
  - Applications: Cycle detection, topological sorting, connected components.
  - Complexity: $\mathcal{O}(V + E)$ time, $\mathcal{O}(V)$ recursion stack.

## Practical Use

Dependency resolution in build systems, network routing protocols, social network connectivity, spatial station graphs in environmental research.

## Related Concepts

- [[Trees & BST|Trees & BST]]
- [[Spatial-Temporal Modeling|Spatial-Temporal Modeling]]
- [[DSA MOC|DSA MOC]]
