---
title: Git Architecture & Object Model
type: knowledge
domain: git-github
status: active
---

# Git Architecture & Object Model

## Definition / Purpose

Git is a distributed content-addressable version control system that tracks filesystem states as directed acyclic graphs (DAG) of cryptographically hashed objects.

## Core Concepts

- **Content-Addressable Storage**: Every object in `.git/objects` is identified by the SHA-1/SHA-256 hash of its header and content.
- **The Four Object Primitives**:
  - **Blob**: Unadorned file content without metadata or filename.
  - **Tree**: Directory listing mapping names and mode bits to blob/tree SHA hashes.
  - **Commit**: Commit message, author, committer, timestamp, and root tree SHA hash.
  - **Annotated Tag**: Persistent pointer to a specific commit object with a signed message.
- **Three Trees of Git**: Working Directory $\leftrightarrow$ Staging Area (Index) $\leftrightarrow$ Commit History (Repository).

## Practical Use

Repository version management, deterministic disaster recovery, and audit tracking.

## Related Concepts

- [[Branching & Rebasing|Branching & Rebasing]]
- [[Git & GitHub MOC|Git & GitHub MOC]]
