---
title: Git vs GitHub
type: comparison
domain: github
topic: git-vs-github
status: active
tags:
  - github
  - git
  - github/comparison
---

# Git vs GitHub

## What It Is
Git and GitHub are fundamentally different entities often conflated by beginners. **Git** is a command-line distributed version control system (VCS) created by Linus Torvalds in 2005 that runs locally on your machine. **GitHub** is a cloud-based commercial collaboration platform founded in 2008 (acquired by Microsoft in 2018) that hosts Git repositories and adds workflow, project management, and automation tooling.

## Mental Model
Think of **Git as SQL** (the core engine and language that manages data transactions) and **GitHub as Snowflake or Supabase** (a cloud platform providing hosting, access control, visual dashboards, automation, and team governance around that engine).

## Architecture / Diagram
```mermaid
flowchart LR
    subgraph LocalMachine ["Developer Machine (Offline Capable)"]
        Git["Git (CLI / Tool)"]
        Git -->|Manages| WD[Working Tree]
        Git -->|Stages| Index[Staging Index]
        Git -->|Stores| DAG[Commit Graph / Objects]
    end

    subgraph CloudPlatform ["GitHub.com (Cloud Service)"]
        GH[GitHub Platform]
        GH --> HostedRepo[Hosted Git Bare Repos]
        GH --> Collab[Pull Requests & Reviews]
        GH --> PM[Issues & Project Boards]
        GH --> CI[GitHub Actions Workflows]
        GH --> Gov[Branch Rulesets & RBAC]
    end

    Git <-->|Push / Fetch via SSH & HTTPS| HostedRepo
```

## How It Works
The two systems interface through Git remotes using network protocols (HTTPS or SSH):
- Git operates locally on the filesystem, writing compressed object blobs directly into `.git/objects/`.
- GitHub runs server clusters that host bare Git repositories and monitor push events to trigger webhooks, CI builds, and PR merge eligibility checks.

## Key Comparison Matrix
| Dimension | Git | GitHub |
| :--- | :--- | :--- |
| **Primary Nature** | Distributed version control software | Cloud-based collaboration & hosting platform |
| **Installation** | Installed locally on developer workstation | Hosted SaaS web application |
| **Network Dependency**| 100% offline-capable (commits, branches, diffs) | Requires internet connection to access |
| **User Interface** | CLI (`git`) & GUI clients | Web browser, GitHub CLI (`gh`), GitHub Desktop |
| **Core Primitives** | Blob, Tree, Commit, Tag, Branch ref, HEAD | Repository, Pull Request, Issue, Workflow, Release |
| **Merges** | Executed directly into local working tree | Validated in PRs with CI checks before trunk merge |
| **Access Control** | Filesystem permissions on local directory | Fine-grained roles (Read, Triage, Write, Admin) & SSO |
| **Licensing** | Open source (GPLv2) | Proprietary platform with free and enterprise tiers |

## Command-to-Feature Mapping
```text
Git Terminal Command              GitHub Platform Counterpart
─────────────────────────────────────────────────────────────────
git commit                   ──>  Recorded snapshot in PR commit history
git push origin feature-x    ──>  Creates/updates remote branch on GitHub
git branch -d feature-x      ──>  "Delete branch" button in merged PR
git merge feature-x          ──>  Pull Request "Merge" button (Squash/Rebase)
git fetch upstream           ──>  "Sync fork" button in web interface
git tag v1.0.0               ──>  Draft Release asset creation
```

## Realistic Example
When engineering [[Stayly - Airbnb Clone]], a developer runs `git commit -m "fix: listing price validator"` locally while disconnected on a flight. Once connected to Wi-Fi, the developer runs `git push origin fix/price`. GitHub receives the commit, evaluates branch protection rules, runs GitHub Actions automated test suites, and enables team members to review the code through a Pull Request.

## Common Mistakes
- **"Git is GitHub"**: Assuming that learning Git commands automatically teaches GitHub team governance, or that using Git requires a GitHub account.
- **Pushing Broken Commits Directly**: Attempting `git push origin main` directly when GitHub enforces branch protection requiring a Pull Request with passing CI.
- **Thinking PRs are Git Commands**: Looking for `git pull-request` in Git CLI (Pull Request is a GitHub collaboration construct, though managed via GitHub CLI `gh pr`).

## Git vs GitHub Summary
- You can use Git without ever touching GitHub (using local repos, GitLab, Bitbucket, or private bare servers).
- You cannot use GitHub effectively without understanding Git fundamentals.

## Related Concepts
- [[GitHub Foundations]] — Understanding the GitHub platform architecture.
- [[Git Architecture & Object Model]] — Deep dive into Git blobs, trees, and commits.
- [[Branching & Rebasing]] — Git mechanics behind branch pointers and linear history.

## Practical Use
Understanding this boundary determines how developers troubleshoot issues: local staging, branch creation, and conflict resolution belong to Git; failed status checks, merge button blockers, and team reviews belong to GitHub.

## One-Minute Revision
- Git is the local version control engine; GitHub is the cloud platform for team collaboration.
- Git handles files, commits, branches, and diffs locally and offline.
- GitHub handles remote hosting, Pull Requests, Code Reviews, Issues, Actions, and Security.
- Pull Requests, Issues, and Actions do not exist in standalone Git.
- Merging on GitHub integrates code through cloud gates (CI checks, reviews) rather than bare terminal execution.

## Official Reference
- [GitHub Docs: About Git and GitHub](https://docs.github.com/en/get-started/start-your-journey/about-github-and-git)
