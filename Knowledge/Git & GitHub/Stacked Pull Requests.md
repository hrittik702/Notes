---
title: Stacked Pull Requests
type: concept
domain: github
topic: stacked-prs
status: active
tags:
  - github
  - github/pull-request
  - github/advanced
---

# Stacked Pull Requests

## What It Is
Stacked Pull Requests (Stacked PRs) is an advanced development practice where a large feature is decomposed into a series of smaller, dependent Pull Requests that build sequentially on top of each other. Rather than waiting for PR 1 to merge before starting PR 2, the developer branches PR 2 directly from PR 1. It exists to avoid blocking developer velocity while maintaining small, reviewable diffs.

## Mental Model
Think of stacked PRs as **building a multistory skyscraper floor by floor**. You submit blueprints for Floor 1 (PR 1). While the inspectors review Floor 1, you don't sit idle on the construction site; you begin framing Floor 2 on top of Floor 1 (PR 2). When Floor 1 is approved, you inspect Floor 2 without ever pausing construction.

## Architecture / Diagram
```mermaid
gitGraph
    commit id: "main base"
    branch feat/layer-1-db
    checkout feat/layer-1-db
    commit id: "PR #1: DB Migrations"
    branch feat/layer-2-api
    checkout feat/layer-2-api
    commit id: "PR #2: REST Endpoints"
    branch feat/layer-3-ui
    checkout feat/layer-3-ui
    commit id: "PR #3: Frontend UI"
    checkout main
```

```text
Stacked PR Relationships:
─────────────────────────────────────────────────────────────────────────────
PR 1 (feat/layer-1-db)   ─── Target: main                 (Small, ~150 lines)
PR 2 (feat/layer-2-api)  ─── Target: feat/layer-1-db      (Small, ~200 lines)
PR 3 (feat/layer-3-ui)   ─── Target: feat/layer-2-api     (Small, ~180 lines)
```

## How It Works
1. **Branch Chaining**: The developer cuts `branch-1` from `main` and creates commits. Then, without waiting, cuts `branch-2` from `branch-1`.
2. **Base Branch Targeting**:
   - PR 1 sets Base: `main`, Head: `branch-1`.
   - PR 2 sets Base: `branch-1`, Head: `branch-2` (ensuring PR 2's diff shows *only* the changes introduced in layer 2).
3. **Cascading Merges & Retargeting**:
   - When PR 1 merges into `main`, GitHub automatically prompts or retargets PR 2's base to `main`.
   - The developer locally runs `git rebase --onto main branch-1 branch-2` to synchronize history.

## Benefits vs Monolithic PRs
| Metric | Monolithic Giant PR | Stacked PR Series |
| :--- | :--- | :--- |
| **Review Speed** | Days/weeks (review fatigue) | Hours (bite-sized, atomic diffs) |
| **Review Quality** | Superficial ("looks good to me") | Deep, focused on architectural layers |
| **Rollback Risk** | High (all-or-nothing rollback) | Low (can revert individual layers) |
| **Merge Blockers**| Blocked if any sub-feature fails | Layer 1 & 2 can merge while 3 iterates |

## Retargeting Workflow
```mermaid
flowchart TD
    A[PR 1 Merged into main] --> B[PR 2 Base Retargeted to main on GitHub]
    B --> C[Local CLI: git fetch origin]
    C --> D[Local Rebase: git rebase --onto origin/main branch-1 branch-2]
    D --> E[Force Push: git push --force-with-lease origin branch-2]
    E --> F[PR 2 Diff Now Compares Cleanly Against main]
```

## Realistic Example
When building full-text search for [[Stayly - Airbnb Clone]]:
- **PR 1**: Database indexing & MongoDB atlas search schema (Base: `main`, Diff: 80 lines).
- **PR 2**: Backend Express search controller & query sanitation (Base: `feat/search-db`, Diff: 140 lines).
- **PR 3**: Frontend search bar autocomplete component (Base: `feat/search-api`, Diff: 160 lines).
Reviewers quickly approve each atomic layer without having to understand 400 lines of disparate stack code at once.

## Common Mistakes
- **Targeting `main` for PR 2 Immediately**: Setting PR 2's base to `main` while PR 1 is unmerged, causing PR 2's diff to show all of PR 1's commits redundantly.
- **Editing Layer 1 Without Rebasing Layer 2**: Making changes to PR 1 based on reviewer feedback without rebasing the downstream branches (`branch-2`, `branch-3`), creating conflicting duplicate commits.
- **Using Blind Force-Push**: Accidentally blowing away changes in downstream branches.

## Git vs GitHub
- **Git**: Branching off another branch is native Git behavior (`git switch -c b2 b1`).
- **GitHub**: Requires explicit base-branch configuration in the PR web interface and retargeting as upstream branches merge.

## Related Concepts
- [[Pull Requests]] — Core PR anatomy and coordinates.
- [[GitHub Merge Methods]] — Understanding squash merge impacts on stacked branch history.
- [[Branching & Rebasing]] — The underlying `git rebase --onto` mechanics.

## Practical Use
Employed extensively in high-velocity tech teams (Meta, Google, Uber) and supported by tooling like Graphite, Aviator, and `gh-stack` to ship complex features continuously without review bottlenecks.

## One-Minute Revision
- Stacked PRs break a large feature into a sequence of small, dependent Pull Requests.
- Each branch targets the branch directly beneath it rather than `main`.
- Stacked PRs eliminate review fatigue and accelerate team velocity.
- When PR 1 merges into `main`, PR 2's base must be retargeted to `main`.
- Requires disciplined rebasing (`git rebase --onto`) when lower branches change.

## Official Reference
- [GitHub Docs: About Stacked Pull Requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-stacked-prs)
