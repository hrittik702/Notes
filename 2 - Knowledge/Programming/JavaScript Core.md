---
type: knowledge
domain: programming
status: active
---

# JavaScript Core

## Definition / Purpose

JavaScript is a high-level, single-threaded, garbage-collected, dynamic language executing via a just-in-time (JIT) compiler with an event-driven concurrency model.

## Core Concepts

- **Execution Context & Call Stack**: Each function execution generates an execution context containing variable environment, scope chain, and `this` binding.
- **Closures**: Functions retain lexical references to their parent scope even after the parent function has completed execution.
- **Prototypal Inheritance**: Objects inherit properties and methods directly from prototype objects via internal ``prototype chain (`Object.getPrototypeOf`)`` links.
- **Event Loop & Concurrency**:
  - Call Stack -> Microtask Queue (Promises, `queueMicrotask`) -> Macrotask Queue (`setTimeout`, `setInterval`, I/O).

## Examples

```javascript
function createCounter(initial = 0) {
  let count = initial; // lexical scope enclosed
  return {
    increment: () => ++count,
    getValue: () => count
  };
}

const counter = createCounter(10);
console.log(counter.increment()); // 11
```

## Practical Use

Web client scripting, full-stack application development via Node.js, and serverless compute functions.

## Related Concepts

- [[Async Programming|Async Programming]]
- [[Node.js Runtime|Node.js Runtime]]
- [[Web Development MOC|Web Development MOC]]
