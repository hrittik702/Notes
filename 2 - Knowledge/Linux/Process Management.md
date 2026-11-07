---
type: knowledge
domain: linux
status: active
---

# Process Management

## Definition / Purpose

Process management is the operating system discipline of allocating CPU cycles, memory pages, file descriptors, and IPC channels to running instances of computer programs.

## Core Concepts

- **Process Lifecycle**: Created via `fork()` followed by `exec()`. Process termination notifies parent via `wait()`; uncollected children become zombies until reaped.
- **Process States**: Running (`R`), Interruptible Sleep (`S`), Uninterruptible Sleep (`D`), Stopped (`T`), Zombie (`Z`).
- **Signals**:
  - `SIGINT` (2): Terminal interrupt (`Ctrl+C`).
  - `SIGTERM` (15): Graceful termination request.
  - `SIGKILL` (9): Immediate kernel-level kill; cannot be caught or ignored.
- **Systemd & Daemons**: Modern Linux service supervision and unit dependency management.

## Practical Use

Monitoring system resources (`top`, `htop`, `ps`), running persistent background servers, and graceful termination.

## Related Concepts

- [[Linux Filesystem & Permissions|Filesystem & Permissions]]
- [[Operating Systems Overview|Operating Systems Course Overview]]
