---
type: knowledge
domain: dsa
status: active
---

# Trees & BST

## Definition / Purpose

A tree is a non-linear hierarchical data structure consisting of nodes connected by edges, without cycles. A Binary Search Tree (BST) enforces the invariant that all left-descendant keys are strictly less than the node key, and right-descendant keys are strictly greater.

## Core Concepts

- **BST Property**: For any node $N$:
  $$\forall L \in \text{Left}(N): \text{Key}(L) < \text{Key}(N), \quad \forall R \in \text{Right}(N): \text{Key}(R) > \text{Key}(N)$$
- **Traversals**: In-order (sorted keys for BST), Pre-order (serialization), Post-order (bottom-up cleanup/evaluation).
- **Balancing**: Unbalanced BST degenerates to linked list $\mathcal{O}(n)$. Balanced trees (AVL, Red-Black) maintain height $\mathcal{O}(\log n)$.

## Practical Use

File system directories, parsing syntax trees (ASTs), relational database indexing via B/B+ trees.

## Related Concepts

- [[Graph Traversal|Graph Traversal]]
- [[DBMS U02 - Relational Model and SQL#Indexing|Database Indexing]]
- [[DSA|DSA MOC]]
