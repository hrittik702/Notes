---
title: GitHub Branches
type: concept
domain: github
topic: branches
status: active
tags:
  - github
  - github/branch
---

# GitHub Branches

## What It Is
On GitHub, branches provide isolated lines of development within the same repository. They allow developers to experiment, build features, and fix bugs without destabilizing the canonical production codebase. Branches exist to enable parallel teamwork and serve as the source and destination endpoints of Pull Requests.

## Mental Model
Think of the default branch (`main`) as the **trunk of a tree**, and feature branches as **growing limbs**. Developers work on individual limbs without shaking the trunk. When a limb is healthy and verified, it is grafted back into the trunk via a Pull Request.

## Architecture / Diagram
```mermaid
gitGraph
    commit id: "v1.0.0"
    commit id: "Initial setup"
    branch feature/auth
    checkout feature/auth
    commit id: "feat: jwt login"
    commit id: "feat: refresh tokens"
    checkout main
    branch fix/db-pool
    checkout fix/db-pool
    commit id: "fix: connection leak"
    checkout main
    merge fix/db-pool id: "PR #12: Merge fix"
    checkout feature/auth
    commit id: "test: auth integration"
    checkout main
    merge feature/auth id: "PR #14: Merge auth"
    commit id: "v1.1.0"
```

## How It Works
In Git, a branch is merely a 41-byte file storing the SHA-1/SHA-256 hash of a commit object. On GitHub, branches interface with cloud platform features:
1. **Default Branch**: Designated primary branch (typically `main`) that GitHub displays when browsing the repository. It receives clones and acts as the default target for new PRs.
2. **Branch Lifecycles**:
   - *Feature Branches* (`feature/*`): Created for new product capabilities.
   - *Bugfix Branches* (`fix/*` or `bugfix/*`): Created to patch verified defects.
   - *Release Branches* (`release/*`): Stabilized for version tagging and production rollout.
3. **Remote Tracking References**: When local Git interacts with GitHub, it maintains `refs/remotes/origin/<branch>` as cached snapshots of GitHub's branch state.
4. **Compare View**: GitHub calculates the three-dot diff (`main...feature`) to show exactly what commits and file changes diverged from the common ancestor.

## Key Components
| Branch Type | Naming Convention | Lifecycle | Intended Action |
| :--- | :--- | :--- | :--- |
| **Default / Trunk** | `main` | Permanent | Protected production source of truth |
| **Feature** | `feat/auth`, `feature/checkout` | Ephemeral | Merged via PR, then deleted |
| **Bugfix / Hotfix** | `fix/memory-leak`, `hotfix/login` | Short-lived | Fast-tracked review and merge |
| **Release** | `release/v2.4.0` | Transient | Code freeze, version bump, QA tagging |

## Workflow / Process
```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer
    participant Local as Local Git
    participant Remote as GitHub (origin)
    
    Dev->>Local: git switch -c feat/reservations
    Dev->>Local: git commit -m "feat: room booking"
    Dev->>Remote: git push -u origin feat/reservations
    Remote->>Remote: Index new branch ref & calculate diff vs main
    Dev->>Remote: Opens Pull Request targeting main
```

## Realistic Example
In [[Stayly - Airbnb Clone]], developers never commit directly to `main`. When building host listing reviews, a developer cuts `feature/reviews-crud`, commits incremental progress, pushes to GitHub, and opens a Pull Request targeting `main`. Once merged, the feature branch is deleted to maintain a tidy repository.

## Common Mistakes
- **Long-Lived Feature Branches**: Keeping a branch unmerged for weeks, resulting in painful merge conflicts as the base branch evolves.
- **Inconsistent Naming**: Mixing `feature-auth`, `feat_auth`, `AuthFeature`, making automated rules and regex filters impossible.
- **Forgetting to Prune Remote Branches**: Accumulating hundreds of stale, merged branches on GitHub.

## Git vs GitHub
- **Git Branch**: A lightweight local ref (`.git/refs/heads/<name>`) pointing to a commit object in the local DAG.
- **GitHub Branch**: A hosted Git ref that supports branch protection rules, required review gates, merge queues, and automated CI triggering.

## Related Concepts
- [[Branching & Rebasing]] — Core Git mechanics behind pointer movements.
- [[GitHub Forks]] — When branching inside the repository is replaced by forking.
- [[Branch Protection & Rulesets]] — Restricting direct pushes and deletions on branches.

## Practical Use
Day-to-day team engineering: cutting task-specific branches, keeping work isolated, publishing branches for peer feedback, and using branch comparison diffs to audit changes before opening PRs.

## One-Minute Revision
- A branch on GitHub represents an isolated development track within a single repository.
- `main` is the default root branch and should be protected against direct pushes.
- Branches are ephemeral: create, develop, open PR, merge, and delete.
- Conventional naming (`feat/*`, `fix/*`, `chore/*`) standardizes team workflows.
- Branch comparison on GitHub displays the three-dot diff from the common ancestor commit.

## Official Reference
- [GitHub Docs: About Branches](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches)
