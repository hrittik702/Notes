---
type: knowledge
domain: linux
status: active
---

# Linux Filesystem & Permissions

## Definition / Purpose

The Linux Filesystem organizes all system resources, disks, hardware devices, and processes into a unified single-rooted hierarchical directory tree under `/` (Filesystem Hierarchy Standard).

## Core Concepts

- **Inodes**: Data structures on storage blocks storing file metadata (permissions, ownership, size, block pointers), excluding filename.
- **POSIX Permission Bits**:
  - `r` (read = 4), `w` (write = 2), `x` (execute = 1).
  - Divided into Owner (`u`), Group (`g`), and Others (`o`).
- **Filesystem Hierarchy**:
  - `/bin`, `/usr/bin`: System executables.
  - `/etc`: System-wide host-specific configuration files.
  - `/home`: User home directories.
  - `/var`: Variable data (logs, spool, caches).
  - `/tmp`: Temporary scratch files.

## Practical Use

System hardening, configuring secure file access for daemons, managing shared environments.

## Related Concepts

- [[Process Management|Process Management]]
- [[Shell & Bash Scripting|Shell & Bash Scripting]]
- [[Linux MOC|Linux MOC]]
