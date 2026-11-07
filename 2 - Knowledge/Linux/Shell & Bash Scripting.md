---
type: knowledge
domain: linux
status: active
---

# Shell & Bash Scripting

## Definition / Purpose

The Bash shell is a command-language interpreter executing POSIX utilities, pipelines, and structured shell scripts to automate system operations and developer toolchains.

## Core Concepts

- **Standard Streams**: `stdin` (0), `stdout` (1), `stderr` (2). Redirected via `>`, `>>`, `2>`, and combined with `2>&1`.
- **Pipelines (`|`)**: Connects `stdout` of the upstream process directly to `stdin` of the downstream process without intermediate disk files.
- **Defensive Scripting**:
  ```bash
  set -euo pipefail
  IFS=$
	
  ```
  Fails early on errors, unbound variables, or broken pipeline elements.

## Examples

```bash
#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="/home/mocha/Desktop/Notes"
if [ -d "$TARGET_DIR" ]; then
  echo "Target directory confirmed: $TARGET_DIR"
fi
```

## Practical Use

CI/CD automation, build scripts, deployment runners, and repository backups.

## Related Concepts

- [[Process Management|Process Management]]
- [[Linux MOC|Linux MOC]]
