---
type: knowledge
domain: programming
status: active
---

# Async Programming

## Definition / Purpose

Asynchronous programming enables a program to initiate long-running operations (I/O, network requests, disk reads) without blocking the main execution thread.

## Core Concepts

- **Synchronous vs Asynchronous Execution**: Synchronous calls block execution until completion; asynchronous calls register a continuation callback or promise resolution and return immediately.
- **Promises**: Represents the eventual completion (or failure) of an asynchronous operation and its resulting value (`pending`, `fulfilled`, `rejected`).
- **Async/Await Syntax**: Syntactic sugar over Promises enabling sequential reading of asynchronous logic without callback hell.
- **Error Handling**: Using `try...catch` blocks with `await` and `.catch()` handlers with Promises.

## Examples

```javascript
async function fetchStationData(stationId) {
  try {
    const response = await fetch(`/api/stations/${stationId}`);
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    return await response.json();
  } catch (error) {
    console.error("Failed to load station telemetry:", error);
    throw error;
  }
}
```

## Practical Use

Handling database queries, external API integrations, real-time socket events, and filesystem streaming.

## Related Concepts

- [[JavaScript Core|JavaScript Core]]
- [[Node.js Runtime|Node.js Runtime]]
- [[REST API Design|REST API Design]]
