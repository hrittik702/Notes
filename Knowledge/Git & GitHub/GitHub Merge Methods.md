---
title: GitHub Merge Methods
type: concept
domain: github
status: active
tags:
  - github
  - github/merging
  - github/pull-requests
aliases:
  - Merge Methods
  - Squash and Merge
  - Rebase and Merge
  - Merge Queue
  - Auto-Merge
---

# GitHub Merge Methods

## 1. What It Is
**GitHub Merge Methods** represent the three integration strategies exposed by the GitHub UI and API for incorporating pull request branches into a base branch: **Create a merge commit** (`--no-ff`), **Squash and merge** (`git merge --squash`), and **Rebase and merge** (`git rebase` + fast-forward). GitHub also provides **Auto-merge** and **Merge Queues** to orchestrate concurrency and continuous integration at scale.

---

## 2. Mental Model
Think of the base branch as an active transit line and the feature branch as a construction detour:
- **Merge Commit**: Builds a two-way junction switch. The train traverses the detour, keeping every maintenance log, and joins back with an explicit junction stamp.
- **Squash and Merge**: Compresses the entire detour into a single unified stretch of track with one comprehensive log entry. All intermediate test commits vanish into the single final block.
- **Rebase and Merge**: Physically unbolts each piece of the detour track and lays them directly at the current end of the main transit line in single file, creating an uninterrupted straight line.

```
Merge Commit:     ---A---B---M  (M has two parents: B and C2)
                       \    /
                        C1-C2

Squash & Merge:   ---A---B---S  (S is 1 commit containing all C1+C2 diffs)

Rebase & Merge:   ---A---B---C1'---C2' (Linear replay, brand-new commit SHAs)
```

---

## 3. Visual Workflow & Mechanism

```mermaid
flowchart TD
    PR[Pull Request Approved & Checks Passing] --> Choice{Repository Merge Policy}

    Choice -->|Create a Merge Commit| MC["git merge --no-ff feature<br/>Preserves all commits + creates merge commit"]
    Choice -->|Squash and Merge| SQ["git merge --squash feature<br/>Collapses N commits into 1 single commit"]
    Choice -->|Rebase and Merge| RB["git rebase base + fast-forward<br/>Replays commits linearly with new SHAs"]

    MC --> Target["Base Branch (main)"]
    SQ --> Target
    RB --> Target

    subgraph Governance ["Advanced Merge Controls"]
        AM[Auto-Merge: Automatically merges when checks pass]
        MQ[Merge Queue: Speculatively merges batches against latest main]
    end
    AM -.-> Choice
    MQ -.-> Target
```

---

## 4. How It Works

### The Three Native Merge Strategies
When clicking the merge button or triggering via API/CLI, GitHub executes equivalent Git operations on its server infrastructure:

| Strategy | Git Equivalent | History Shape | Commit Count on Base | Revert Simplicity | Best Suited For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Create a merge commit** | `git merge --no-ff <branch>` | Non-linear (2 parent graph) | N + 1 commits | Difficult (`git revert -m 1 <SHA>`) | Long-lived release branches, preserving full context |
| **Squash and merge** | `git merge --squash <branch>` | Strict linear | Exactly 1 commit | Trivial (`git revert <SHA>`) | Short-lived feature branches, messy local WIP histories |
| **Rebase and merge** | `git rebase base` + fast-forward | Strict linear | N new commits (new SHAs) | Moderate (must revert individual commits) | Curated multi-commit PRs where each commit is atomic and bisectable |

### Commit Metadata in GitHub Merges
- **Author**: The GitHub user who authored the changes (preserved in all 3 methods).
- **Committer**: When GitHub performs a squash or merge on the web, GitHub's system identity (`GitHub <noreply@github.com>`) is recorded as the committer, while your personal account is preserved as the author.
- **Co-authored-by**: Supported in PR descriptions and squash commit messages using trailers:
  ```text
  Co-authored-by: Name <name@example.com>
  ```

### Advanced Merge Features
1. **Auto-Merge**:
   - Allows an engineer to queue an approved PR for merging before long-running CI suites finish.
   - Merges immediately once all required status checks in `[[Branch Protection & Rulesets]]` pass without manual monitoring.
2. **Merge Queue**:
   - Eliminates the *semantic conflict / stale branch* problem on high-throughput repositories.
   - GitHub builds temporary speculative branches testing PRs in batches against the latest `main` branch before updating the ref. If a test fails, GitHub isolates the offending PR and merges the passing ones.

---

## 5. Comparison: Which Method to Enforce?

```mermaid
graph TD
    Start{What is your team's history priority?}
    Start -->|Linearity & Simple Reverts| Q1{Are PR commits curated atomically?}
    Start -->|True Historical Topography| MC[Enforce Merge Commits]

    Q1 -->|No, developers make WIP/fixup commits| SQ[Enforce Squash and Merge]
    Q1 -->|Yes, each commit passes CI and compiles| RB[Enforce Rebase and Merge]
```

- **Squash and Merge** is the industry default for standard feature-branch workflows. It isolates every PR as a single bisectable node on `main`.
- **Rebase and Merge** requires disciplined engineers who run interactive rebases locally (`git rebase -i`) before merging. If developers have broken intermediate commits, `git bisect` will fail on `main`.

---

## 6. Standard Workflow & CLI Execution

### Using GitHub CLI (`gh`)
```bash
# Merge with a merge commit
gh pr merge 42 --merge --delete-branch

# Squash and merge with custom commit title/body
gh pr merge 42 --squash --subject "feat(auth): implement OAuth2 token refresh" --delete-branch

# Rebase and merge
gh pr merge 42 --rebase --delete-branch

# Enable auto-merge ahead of CI completion
gh pr merge 42 --auto --squash
```

---

## 7. Common Mistakes & Anti-Patterns

| Mistake | Consequence | Correct Pattern |
| :--- | :--- | :--- |
| **Rebasing uncurated PRs** | "WIP", "fix typo", and broken intermediate commits enter `main`, destroying `git bisect`. | Use **Squash and merge** unless commits are explicitly groomed. |
| **Using Squash on stacked PRs** | Subsequent branches in the stack lose their base commit ancestry, creating massive false merge conflicts. | Keep stacked PRs on branch commits or use specialized stacking tooling (`[[Stacked Pull Requests]]`). |
| **Reverting merge commits naively** | `git revert <merge-commit>` fails without `-m 1` flag, and later re-merging that branch ignores previously reverted commits. | Understand 2-parent revert semantics or prefer squash for simple 1-commit reverts. |
| **Merging without checking base freshness** | Feature branch tests passed against old `main`, but runtime conflicts exist with recently merged code. | Enable "Require branches to be up to date before merging" or enable **Merge Queue**. |

---

## 8. Git vs GitHub Separation

| Feature | Git CLI Engine | GitHub Platform Layer |
| :--- | :--- | :--- |
| **Merge Execution** | `git merge`, `git rebase` executed in local working tree. | Executed remotely on GitHub servers without local checkout. |
| **Squash Operation** | Requires `git merge --squash` followed by manual `git commit`. | Automates message formatting, issue linking, and branch deletion in one click. |
| **Merge Queue** | Does not exist natively in Git; requires external CI coordination scripts. | Native cloud orchestration engine testing speculative branch combinations. |
| **Auto-Merge** | Not supported natively. | Server-side condition watcher waiting for GitHub Status Checks. |

---

## 9. Related Concepts & Cross-Links
- `[[Pull Requests]]` — The collaboration vehicle merged via these methods.
- `[[Pull Request Lifecycle]]` — Step-by-step transition from Draft to Merged.
- `[[Branch Protection & Rulesets]]` — Restricting repository merge methods and enforcing linear history.
- `[[Branching & Rebasing]]` — Core Git DAG mechanics of rebasing vs merging.
- `[[Git Architecture & Object Model]]` — Internal tree, commit, and parent pointer mechanics.

---

## 10. One-Minute Revision
- **Merge Commit**: Creates a 2-parent commit, preserving all branch commits and non-linear topology.
- **Squash and Merge**: Condenses N commits into 1 single commit on base; ideal for clean, bisectable history.
- **Rebase and Merge**: Replays N commits linearly onto base with new commit SHAs; requires atomic commits.
- **Auto-merge**: Queues PR to merge automatically as soon as required checks pass.
- **Merge Queue**: Cloud queue that tests batches of PRs against latest target branch to prevent semantic broken builds.
