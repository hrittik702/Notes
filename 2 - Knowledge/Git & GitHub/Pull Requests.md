---
title: Pull Requests
type: concept
domain: github
topic: pull-requests
status: active
tags:
  - github
  - github/pull-request
---

# Pull Requests

## What It Is
A Pull Request (PR) is GitHub's central collaboration primitive for proposing, inspecting, discussing, testing, and merging code changes. Rather than pushing commits directly into a production branch, a developer asks team maintainers to "pull" commits from a topic branch into the target base branch. It exists to guarantee code quality, peer alignment, and automated verification before changes enter the canonical codebase.

## Mental Model
Think of a Pull Request as an **architectural permit application**. You draw the blueprints in your private office (your feature branch), compile the documentation (commits and diff), and submit the package to city inspectors (peer reviewers) and automated structural safety sensors (CI checks). Only after all inspections pass is the permit approved and construction merged into the city grid (base branch).

## Architecture / Diagram
```mermaid
flowchart TD
    PR["Pull Request Container (#42)"]
    
    subgraph Branches ["Branch Coordinates"]
        PR --> Base["Base Branch (Target: main)"]
        PR --> Head["Head Branch (Source: feat/auth)"]
    end
    
    subgraph Inspection ["Core Tabs & Artifacts"]
        PR --> Conversation["Conversation (Comments & Timeline)"]
        PR --> Commits["Commits Tab (Ordered Snapshots)"]
        PR --> Checks["Checks Tab (CI/CD Pipeline Status)"]
        PR --> FilesChanged["Files Changed (Unified / Split Diff)"]
    end
    
    subgraph Metadata ["Metadata & Gates"]
        PR --> Reviewers["Assigned Reviewers & CODEOWNERS"]
        PR --> Labels["Labels & Milestones"]
        PR --> MergeStatus["Merge Readiness (Conflicts & Rules)"]
    end
```

## How It Works
When a PR is created between two branches:
1. **Coordinate Comparison**: GitHub designates the **Base Branch** (the destination, e.g., `main`) and the **Head Branch** (the source containing new commits, e.g., `feature/login`).
2. **Three-Dot Diff Evaluation**: GitHub calculates `base...head` (the diff from their common ancestor commit).
3. **Automated Status Triggers**: Webhooks immediately fire `pull_request` events, running automated CI suites via GitHub Actions.
4. **Draft Mode**: PRs can open as a **Draft PR**, disabling review requests and preventing accidental merges while work is still in progress.
5. **Review Engine**: Peers leave line-level comments, propose suggested changes, and cast formal verdicts (Approve, Comment, Request Changes).

## Key Components
| Component | Function | Significance |
| :--- | :--- | :--- |
| **Base Branch** | Destination branch receiving changes | Usually protected `main` or `release/*` |
| **Head Branch** | Feature branch containing proposed commits | Ephemeral working branch |
| **Conversation Tab** | Chronological log of discussions, checks, and force-pushes | Context history for future debugging |
| **Files Changed** | Side-by-side or unified visual code diff | Primary workspace for peer code inspection |
| **Checks Tab** | Aggregated results from CI workflows and linters | Automated gatekeeping criteria |
| **Draft State** | Flags work as "in progress" | Suppresses merge button and notifications |

## Workflow / Process
```mermaid
sequenceDiagram
    autonumber
    actor Author as PR Author
    participant GH as GitHub Platform
    actor Reviewer as Peer Reviewer
    participant CI as Actions CI
    
    Author->>GH: Open PR (feat/jwt -> main)
    GH->>CI: Trigger pull_request event
    CI-->>GH: Tests pass (Green Checkmark)
    Author->>GH: Mark "Ready for Review"
    GH->>Reviewer: Request code review
    Reviewer->>GH: Inspect diff & Approve
    GH-->>Author: Merge Requirements Satisfied
    Author->>GH: Click Merge (Squash / Rebase)
```

## Realistic Example
In [[Stayly - Airbnb Clone]], a developer implements image uploads via Cloudinary. The developer pushes `feat/cloudinary-upload` and opens PR #34 targeting `main`. The PR description links `Fixes #12`, the automated test workflow runs in 45 seconds, a senior developer requests one modification regarding file size validation, the author pushes a fix commit, the reviewer approves, and the PR is squash-merged into `main`.

## Common Mistakes
- **Giant Monolithic PRs**: Submitting 2,500 lines across 40 files in a single PR, causing review fatigue, delayed feedback, and high conflict risk.
- **Inverted Base and Head**: Selecting `head` as `main` and `base` as `feature`, attempting to merge the entire production codebase into a local branch.
- **Ignoring Merge Conflicts**: Waiting days to resolve base branch divergences, letting conflicts compound over time.

## Git vs GitHub
- **Git**: Does not know what a "Pull Request" is. Git only knows `git merge` and `git rebase` executed directly on local references.
- **GitHub**: Pull Requests are a proprietary cloud collaboration layer wrapping Git branch comparisons with review policies, CI statuses, and conversation history.

## Related Concepts
- [[Pull Request Lifecycle]] — The detailed stage-by-stage progression of a PR.
- [[Pull Request Reviews]] — Conducting rigorous peer code inspections.
- [[Stacked Pull Requests]] — Breaking large features into dependent PR chains.

## Practical Use
Core day-to-day engineering: opening feature PRs, discussing implementation trade-offs with teammates, reviewing architectural changes, and tracking continuous integration results.

## One-Minute Revision
- A Pull Request is a formal proposal to merge a head branch into a base branch.
- Base branch is the destination (e.g. `main`); head branch is the source of commits.
- PRs contain four primary tabs: Conversation, Commits, Checks, and Files Changed.
- Draft PRs allow early team visibility without triggering review demands or merges.
- Merging is blocked until all required status checks pass and approvals are granted.

## Official Reference
- [GitHub Docs: About Pull Requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
