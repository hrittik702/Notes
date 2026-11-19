---
title: Branch vs Fork
type: comparison
domain: github
topic: branch-vs-fork
status: active
tags:
  - github
  - github/comparison
  - github/branch
  - github/fork
---

# Branch vs Fork

## What It Is
Branches and forks are the two primary mechanisms for isolating code changes on GitHub. A **branch** is an internal, lightweight development pointer inside a single repository. A **fork** is an external, completely separate repository clone hosted under a different user or organization account, retaining a metadata link to the parent upstream.

## Mental Model
Think of a **branch as a separate room inside the same company office** (accessible to trusted team members with a company badge). A **fork is a completely separate workshop across town** (used by contractors or public contributors who do not have a badge to enter the main office).

## Architecture / Diagram
```mermaid
flowchart TD
    subgraph SingleRepoModel ["Branch Model (Internal Team / Trusted)"]
        Repo["Central Repository (company/app)"]
        Repo --> B1["main branch"]
        Repo --> B2["feat/auth branch"]
        B2 -->|Internal PR| B1
    end

    subgraph ForkModel ["Fork Model (Open Source / Untrusted)"]
        Upstream["Upstream Repo (org/project)"]
        MyFork["Your Fork (user/project)"]
        Upstream -->|Fork| MyFork
        MyFork --> FBranch["feat/fix branch"]
        FBranch -->|Cross-Repo PR| Upstream
    end
```

## How It Works
The choice between a branch and a fork is fundamentally a decision about **trust boundaries, permissions, and repository governance**:
- **Team / Organization Development**: When all engineers share write permissions, branches within the central repository are preferred. They simplify branch visibility, keep CI runs consolidated, and avoid synchronization overhead.
- **Open Source / External Contribution**: When the repository owner cannot grant write access to arbitrary internet users, forks isolate untrusted code and restrict access to repository secrets.

## Key Comparison Matrix
| Dimension | Branch | Fork |
| :--- | :--- | :--- |
| **Location** | Inside the same repository | In a separate account's repository |
| **Permissions Required** | Write access to the repository | No permissions needed on upstream (Read only) |
| **Ownership** | Owned by repository owner | Owned by the forking user/organization |
| **CI & Actions Secrets** | Shares repo secrets (subject to branch rules) | Completely isolated from upstream secrets |
| **Storage Overhead** | Zero (just a 41-byte ref in `.git/refs/`) | Separate repo container on GitHub |
| **Synchronization** | Automatic upon `git fetch origin` | Manual sync required from upstream |
| **Ideal For** | Trusted core team members & private projects | Open-source contributors & external contractors |

## Decision Tree: Branch or Fork?
```mermaid
flowchart TD
    Start{Do you have Write Access to the Repository?}
    Start -->|Yes| Trusted{Are you a trusted team member?}
    Start -->|No| MustFork[Must Fork Repository]
    
    Trusted -->|Yes| SharedRepo[Create Feature Branch in Shared Repo]
    Trusted -->|No / Contractor| ForkRepo[Fork Repository for Isolated Security]
```

## Realistic Example
- In [[Stayly - Airbnb Clone]], the internal team members have Write access. They create feature branches (`feature/checkout-flow`) directly within the repo, opening internal PRs to `main`.
- When an external open-source contributor discovers a typo or bug in a public documentation repository, they must fork the repository to their personal account, push the fix to their fork, and submit an external PR.

## Common Mistakes
- **Forking Internal Team Repositories**: Team members forking private company repositories unnecessarily, creating sprawling out-of-sync copies and complicating CI pipeline approvals.
- **Granting Write Access to External Contributors**: Giving write access to strangers so they can create branches, bypassing the security containment that forks provide.
- **Assuming Forks Automatically Sync**: Believing that updating upstream automatically updates your fork (forks require explicit synchronization).

## Git vs GitHub
- In Git, both branches and forks are just Git repositories and ref pointers.
- On GitHub, forks provide an essential permission firewall, protecting secrets and restricting who can trigger cloud infrastructure.

## Related Concepts
- [[GitHub Branches]] — Working with internal repository branches.
- [[GitHub Forks]] — Understanding upstream remotes and fork mechanics.
- [[Pull Requests]] — Merging changes from either branches or forks.

## Practical Use
Deciding repository security architectures for software organizations, configuring open-source contribution guidelines, and structuring agency/client vendor collaboration models.

## One-Minute Revision
- Branches live inside the same repository; forks live in separate user accounts.
- Branches require write access; forks require zero upstream permissions.
- Teams with shared access should use branches (`main` $	o$ `feature/*`).
- Open-source and external contributors must use the fork & pull model.
- Forks protect repository secrets and maintain clear security boundaries.

## Official Reference
- [GitHub Docs: Proposing changes to your work with pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches)
