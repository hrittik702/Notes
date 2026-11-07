---
title: GitHub Professional Workflows
type: workflow
domain: github
status: active
tags:
  - github
  - github/workflows
aliases:
  - Professional Workflows
  - GitHub Workflow Patterns
  - Trunk-Based Development
  - Forking Workflow
  - Feature Branch Workflow
---

# GitHub Professional Workflows

## 1. What It Is
**GitHub Professional Workflows** are standardized end-to-end collaboration architectures that define how developers create branches, write commits, open pull requests, undergo automated and human review, and merge code into production. Choosing the right workflow balances deployment velocity, code quality, security posture, and organizational scale.

---

## 2. Mental Model: The 4 Industry Archetypes
Every software project fits into one of four primary collaboration archetypes depending on team size and trust boundaries:

```
Trust Level: High / Internal ──────────────────────────────────────► Low / External Untrusted

1. Solo / Small Team:       2. Standard Team:           3. Open Source:            4. Enterprise Trunk:
   Trunk + Fast PR             Feature-Branch + Review     Fork & Pull Request        Merge Queue + CD
   (Velocity First)            (Quality Balanced)          (Zero-Trust Boundary)      (High-Concurrency Scale)
```

---

## 3. Workflow Comparison & Flowchart

```mermaid
flowchart TD
    subgraph Flow1 ["1. Solo / Micro Team (Trunk + Fast PR)"]
        F1_B["Short Feature Branch"] --> F1_CI["Automated CI Check"]
        F1_CI -->|Auto-Merge| F1_Main["main (Trunk)"]
    end

    subgraph Flow2 ["2. Standard Team (Feature-Branch)"]
        F2_B["feat/branch-name"] --> F2_PR["Draft PR -> Ready for Review"]
        F2_PR --> F2_Peer["Peer Approval + CODEOWNERS"]
        F2_Peer --> F2_SQ["Squash & Merge -> Delete Branch"]
    end

    subgraph Flow3 ["3. Open-Source Ecosystem (Fork & PR)"]
        F3_Fork["Fork: user/repo"] --> F3_Upstream["Sync upstream main"]
        F3_Upstream --> F3_PR["PR to upstream:main"]
        F3_PR --> F3_Gate["Maintainer Approves CI Run -> Triage -> Merge"]
    end

    subgraph Flow4 ["4. High-Scale Enterprise (Continuous Delivery)"]
        F4_B["Micro Branch (<24h)"] --> F4_Gate["Strict Ruleset + E2E Tests"]
        F4_Gate --> F4_MQ["Merge Queue (Speculative Batch Testing)"]
        F4_MQ --> F4_Deploy["Auto-Deploy to Staging -> Prod via OIDC"]
    end
```

---

## 4. Deep Dive: The 4 Workflow Archetypes

### Archetype 1: Solo / Micro Team (Trunk + Fast PR)
- **Context**: 1–3 high-trust engineers building early-stage products.
- **Workflow**:
  1. Create a branch: `git checkout -b fix/issue-42`.
  2. Push and open PR with auto-merge: `gh pr create --fill --auto --squash`.
  3. CI tests pass -> GitHub merges automatically -> local branch pruned.
- **Guards**: 1 required status check (lint + unit tests); no mandatory human approvals.

### Archetype 2: Standard Team Feature-Branch Workflow
- **Context**: 5–50 engineers working across microservices or shared monorepos.
- **Workflow**:
  1. Branch naming standard: `feat/team/short-desc` or `fix/ticket-101`.
  2. Open as a **Draft PR** early to share design direction with teammates.
  3. Mark **Ready for Review**: triggers automated `[[CODEOWNERS & Review Policies]]` assignments.
  4. Address review comments using follow-up commits.
  5. Merge method: **Squash and Merge** to maintain a clean, bisectable history on `main`.

### Archetype 3: Open-Source Fork & PR Workflow
- **Context**: Public repositories accepting contributions from untrusted external strangers.
- **Workflow**:
  1. Contributor forks repository to personal account (`[[GitHub Forks]]`).
  2. Contributor creates branch in fork and opens PR upstream.
  3. **Security Gate**: GitHub Actions workflows do not run automatically for first-time contributors until a maintainer with `Write` access manually approves the run.
  4. Maintainers request changes or merge via rebase or squash.

### Archetype 4: High-Scale Enterprise Trunk-Based Delivery
- **Context**: 100+ engineers merging tens of PRs per hour into a single repository.
- **Workflow**:
  1. PR lifespans strictly limited to **< 24 hours** (< 300 lines of diff).
  2. Long-running features hidden behind **Feature Flags** (LaunchDarkly, Unleash) rather than long-lived branches.
  3. Developers enroll approved PRs into **GitHub Merge Queue** (`[[GitHub Merge Methods]]`).
  4. The merge queue tests batches of PRs against continuous trunk updates, guaranteeing `main` is never broken.
  5. Upon merge, Actions uses **OIDC** to trigger zero-downtime continuous deployment.

---

## 5. Golden Rules for High-Velocity Teams

| Metric | High-Performing Standard | Anti-Pattern to Avoid |
| :--- | :--- | :--- |
| **Branch Lifespan** | **< 24–48 hours** | Multi-week branches resulting in catastrophic merge conflicts. |
| **Pull Request Size** | **< 300 lines of diff** | 2,000-line PRs that reviewers skim and blindly approve ("LGTM!"). |
| **Review Turnaround** | **< 4 working hours** | PRs idling for 4 days, losing context and going stale. |
| **Branch Deletion** | **Immediate upon merge** | 300 stale abandoned branches cluttering repository autocomplete. |

---

## 6. Related Concepts & Cross-Links
- `[[Pull Requests]]` & `[[Pull Request Lifecycle]]` — Core stages of PR progression.
- `[[Branch vs Fork]]` — Deciding between internal branches and external forks.
- `[[Branch Protection & Rulesets]]` — Enforcing workflow compliance at the platform layer.
- `[[GitHub Merge Methods]]` — History strategies (Squash vs Rebase vs Merge Commit).

---

## 7. One-Minute Revision
- Match your workflow to your team size and trust boundary.
- **Trunk-Based Development** with short-lived branches (<24h) delivers the highest deployment frequency and lowest conflict rate.
- Use **Draft PRs** early for design consensus; switch to **Ready for Review** for final sign-off.
- Keep PRs small (<300 lines); small PRs receive deeper reviews and merge 5x faster.
- Use **Merge Queues** on high-throughput repositories to prevent semantic merge regressions.
