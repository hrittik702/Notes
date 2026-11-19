---
title: Pull Request Lifecycle
type: workflow
domain: github
topic: pull-request-lifecycle
status: active
tags:
  - github
  - github/pull-request
  - github/workflow
---

# Pull Request Lifecycle

## What It Is
The Pull Request Lifecycle represents the complete state machine and process flow of a code contribution on GitHub. It tracks code from initial local branch inception through cloud submission, automated continuous integration, human peer review, iterative refinement, conflict resolution, and final trunk integration. It exists to guarantee that no unverified or unreviewed code enters production.

## Mental Model
Think of the PR lifecycle as an **airport security and boarding sequence**. First, you pack your luggage (local commits). Next, you present your ticket at the security checkpoint (automated CI tests). Then, security officers inspect your documents and luggage (peer code review). If an issue arises, you step aside to resolve it (push updates). Once cleared, you board the flight (merge into `main`).

## Architecture / Lifecycle Diagram
```mermaid
stateDiagram-v2
    [*] --> Draft : Create Branch & Open Draft PR
    Draft --> InProgress : Push Commits
    InProgress --> ReadyForReview : Mark "Ready for Review"
    
    ReadyForReview --> AutomatedChecks : Trigger GitHub Actions
    AutomatedChecks --> ChecksFailing : Test / Lint Failure
    ChecksFailing --> InProgress : Author Pushes Fix
    
    AutomatedChecks --> UnderReview : Checks Pass (Green)
    UnderReview --> ChangesRequested : Reviewer Requests Edits
    ChangesRequested --> InProgress : Author Updates Branch
    
    UnderReview --> Approved : All Approvals Granted
    Approved --> Merged : Merge Queue / Merge Button
    Merged --> Closed : Branch Deleted
    
    InProgress --> Closed : Abandoned / Superseded
    Closed --> [*]
```

## How It Works
The PR lifecycle advances through distinct operational phases:
1. **Creation**: The author pushes a topic branch to GitHub and opens a Pull Request selecting the target base branch.
2. **Automated Validation**: GitHub Actions immediately evaluates tests, security scans, and linting. If any required check fails, merging is blocked.
3. **Peer Review**: Human reviewers examine the visual diff, comment on code lines, and cast a formal decision (`Approve`, `Comment`, `Request Changes`).
4. **Iterative Refinement**: When changes are requested, the author commits locally and pushes to the same topic branch. GitHub automatically updates the PR diff and re-triggers CI checks.
5. **Merge & Deletion**: Once checks pass and required approvals are met, the PR is merged (Merge Commit, Squash, or Rebase) and the head branch is safely deleted.

## Stage Transition Matrix
| From State | Trigger | To State | Gatekeeper |
| :--- | :--- | :--- | :--- |
| **New Branch** | `git push && gh pr create` | **Open / Draft** | Developer |
| **Draft** | Author clicks "Ready for Review" | **Pending Checks** | Developer |
| **Pending Checks**| Actions workflow runs tests | **Under Review** | Automated CI |
| **Under Review** | Reviewer rejects with notes | **Changes Requested**| Peer Reviewer |
| **Under Review** | Reviewer clicks "Approve" | **Approved** | Peer Reviewer |
| **Approved** | Author/Maintainer clicks "Merge" | **Merged** | Repository Ruleset |
| **Any Open** | Author clicks "Close pull request"| **Closed (Unmerged)**| Author / Admin |

## Handling Merge Conflicts
```mermaid
flowchart TD
    A[Conflict Detected on GitHub] --> B[Local Terminal: Checkout Feature Branch]
    B --> C[Fetch Latest Base: git fetch origin]
    C --> D[Rebase or Merge: git rebase origin/main]
    D --> E[Resolve Conflicts in Code Editor]
    E --> F[Stage Fixes: git add .]
    F --> G[Continue: git rebase --continue]
    G --> H[Force Push with Lease: git push --force-with-lease]
    H --> I[GitHub Auto-Updates PR & Re-runs Checks]
```

## Realistic Example
In [[Stayly - Airbnb Clone]], while authoring a PR for host payouts, another engineer merges changes to `models/User.js`. GitHub flags "This branch has conflicts that must be resolved." The author fetches `origin/main`, rebases locally, resolves the schema conflicts, pushes with `--force-with-lease`, verified CI passes, receives approval from `@backend-leads`, and squashes into `main`.

## Common Mistakes
- **Force Pushing with `--force`**: Using blind force-pushing instead of `--force-with-lease`, risking overwriting commits made by peer contributors.
- **Ignoring Stale Reviews**: Not dismissing or re-requesting review after making major changes, leaving the PR in an ambiguous approval state.
- **Leaving Merged Branches Alive**: Failing to configure "Automatically delete head branches" in repository settings, creating hundreds of dead remote branches.

## Git vs GitHub
- **Git Lifecycle**: Unconnected local commits advancing a local ref pointer.
- **GitHub PR Lifecycle**: A complex cloud governance pipeline tying together branch diffs, CI job statuses, reviewer sign-offs, and merge queue states.

## Related Concepts
- [[Pull Requests]] — Foundational architecture of a PR.
- [[Pull Request Reviews]] — Peer inspection mechanics.
- [[GitHub Troubleshooting Guide]] — Diagnosing PR blockers and check failures.

## Practical Use
Standard team engineering: pacing work through structured checkpoints, verifying continuous deployment gates, and ensuring clean trunk branches.

## One-Minute Revision
- The PR lifecycle moves from Draft $	o$ In Progress $	o$ Under Review $	o$ Approved $	o$ Merged $	o$ Closed.
- Automated checks (CI) must pass before human review or merge can finalize.
- Pushing commits to the head branch automatically updates the PR and re-triggers CI.
- Merge conflicts must be resolved locally by rebasing or merging base into head.
- Always delete the head branch once a PR is merged into production.

## Official Reference
- [GitHub Docs: About the Pull Request Lifecycle](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
