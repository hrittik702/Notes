---
title: GitHub Forks
type: concept
domain: github
topic: forks
status: active
tags:
  - github
  - github/fork
---

# GitHub Forks

## What It Is
A fork is a complete server-side copy of a repository hosted under your own personal or organization account on GitHub. It preserves a distinct parent link to the original "upstream" repository. Forks exist to solve the trust boundary problem in open-source software, allowing contributors without write access to propose changes via cross-repository Pull Requests.

## Mental Model
Think of an upstream repository as a **public library book** that you are not allowed to write in. A fork is your own **photocopied copy** kept at home. You can scribble in the margins, highlight, and write new chapters in your copy freely. When you finish a great chapter, you submit it back to the original author as a Pull Request for them to consider printing in the next edition.

## Architecture / Diagram
```mermaid
flowchart LR
    Upstream["Upstream Repository (owner/repo)"]
    Fork["Your Fork (your-username/repo)"]
    LocalRepo["Local Clone on Workstation"]
    
    Upstream -->|1. Fork on GitHub| Fork
    Fork -->|2. git clone| LocalRepo
    LocalRepo -->|3. git push origin feature| Fork
    Fork -->|4. Cross-Repo Pull Request| Upstream
    Upstream -.->|5. Periodic git fetch upstream| LocalRepo
```

## How It Works
When you click "Fork" on GitHub:
1. **Server-Side Clone**: GitHub creates a new bare Git repository under your account containing all objects, commits, and default branches from the parent.
2. **Upstream Linkage**: GitHub stores metadata linking your fork to the original repository (termed `upstream`).
3. **Permission Decoupling**: You hold full Administrator rights over your fork, but zero write permissions on upstream.
4. **Synchronization**: As upstream moves forward, your fork falls behind. You sync either through GitHub's "Sync fork" button or locally via `git fetch upstream && git merge upstream/main`.

## Key Components
| Remote Name | Target URL | Ownership | Purpose |
| :--- | :--- | :--- | :--- |
| **`origin`** | `github.com/your-username/repo` | Your personal account | Your writeable remote for pushing feature branches |
| **`upstream`** | `github.com/original-owner/repo` | Original project owner | Read-only remote for fetching latest upstream updates |

## Open-Source Contribution Workflow
```mermaid
flowchart TD
    A[Fork upstream repo on GitHub] --> B[Clone fork locally: origin]
    B --> C[Configure upstream remote: git remote add upstream]
    C --> D[Create feature branch: feat/perf-fix]
    D --> E[Commit changes & test locally]
    E --> F[Push branch to your fork: origin]
    F --> G[Open cross-repository PR to upstream/main]
    G --> H[Upstream maintainers review & run CI]
    H --> I[PR merged into upstream/main]
```

## Realistic Example
A developer wants to add a precipitation validation feature to [[CTDI Air Pollution]] hosted under the university organization. Since the developer is an external collaborator without write access, they fork the repository to `dev-user/CTDI-Air-Pollution`, push their feature branch to their fork, and open a Pull Request against `university/CTDI-Air-Pollution:main`.

## Common Mistakes
- **Cloning Upstream Directly**: Trying to clone the original repo and push branches without having write access, resulting in `403 Permission Denied`.
- **Committing on Fork's `main`**: Developing features directly on the fork's `main` branch instead of a topic branch, making future upstream synchronizations prone to messy merge conflicts.
- **Forgetting Upstream Remote**: Neglecting `git remote add upstream <url>`, leaving the developer unable to fetch new commits pushed by other contributors.

## Git vs GitHub
- **Git**: Does not have a native concept called "fork". In Git terms, a fork is simply another remote repository with a common ancestor history.
- **GitHub**: Implements forks as a platform primitive with automated parent-child tracking, cross-repository PR routing, and one-click web synchronization.

## Related Concepts
- [[Branch vs Fork]] — Side-by-side comparison of internal vs external collaboration.
- [[Pull Requests]] — Submitting work from a fork back to upstream.
- [[GitHub Troubleshooting Guide]] — Resolving out-of-sync fork branches.

## Practical Use
Contributing to open-source software (Linux kernel, React, Python libraries), experimenting with alternative project architectures, or maintaining long-term custom patches of third-party software.

## One-Minute Revision
- A fork is a server-side copy of a repository under your account with a link to upstream.
- Forks exist primarily as security boundaries for developers without write access.
- `origin` points to your fork; `upstream` points to the canonical parent repository.
- Always create a feature branch on your fork before opening a Pull Request.
- Forks can be synchronized directly in GitHub UI using the "Sync fork" button.

## Official Reference
- [GitHub Docs: Working with Forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks)
