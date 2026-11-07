---
type: knowledge
domain: web-development
status: active
---

# Node.js Runtime

## Definition / Purpose

Node.js is an open-source, cross-platform JavaScript runtime environment built on Chrome's V8 JavaScript engine and the Libuv abstraction library for asynchronous, non-blocking I/O.

## Core Concepts

- **V8 Engine**: Compiles JavaScript source directly into native machine code using TurboFan and Sparkplug compilers.
- **Libuv & Event Loop**: Multi-platform C library providing an abstraction over asynchronous I/O across OS kernels (epoll on Linux, kqueue on macOS, IOCP on Windows).
- **Thread Pool**: Offloads blocking CPU tasks (crypto, zlib) and synchronous filesystem operations to a worker thread pool (default 4 threads).
- **Buffer & Streams**: Memory-efficient processing of binary and streaming data without loading complete files into RAM.

## Practical Use

Backend API microservices, streaming ingestion servers, real-time websocket brokers, and build toolchains.

## Related Concepts

- [[JavaScript Core|JavaScript Core]]
- [[Async Programming|Async Programming]]
- [[Express Architecture|Express Architecture]]
