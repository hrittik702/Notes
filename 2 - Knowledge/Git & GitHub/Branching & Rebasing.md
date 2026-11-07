---
title: Branching & Rebasing
type: knowledge
domain: git-github
status: active
---

# Branching & Rebasing

## Definition / Purpose

Branching in Git provides lightweight moveable pointers to commit objects. Rebasing is the process of moving or combining a sequence of commits to a new base commit, creating a linear history.

## Core Concepts

- **Merge vs Rebase**:
  - *Merge*: Creates a two-parent merge commit preserving exact chronological branch history.
  - *Rebase*: Re-applies individual commits sequentially on top of the target branch tip, avoiding merge bubbles.
- **Golden Rule of Rebasing**: Never rebase commits that have been pushed to a shared public branch.
- **Merge Conflicts**: Occur when changes affect identical lines across diverging branches; resolved by manually selecting target diffs and continuing the rebase.

## Examples

```bash
git checkout feature/api-auth
git fetch origin
git rebase origin/main
# If conflicts: edit files -> git add <file> -> git rebase --continue
git push origin feature/api-auth --force-with-lease
```

## Practical Use

Maintaining clean, linear Git history, preparing PRs for review, and squashing intermediate commits.

## Related Concepts

- [[Git Architecture & Object Model|Git Architecture]]
- [[Git & GitHub MOC|Git & GitHub MOC]]
