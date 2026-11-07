---
title: Branch Protection & Rulesets
type: concept
domain: github
status: active
tags:
  - github
  - github/governance
  - github/branches
aliases:
  - Rulesets
  - Repository Rulesets
  - Branch Protection
  - Branch Protection Rules
  - Required Status Checks
---

# Branch Protection & Rulesets

## 1. What It Is
**Branch Protection & Rulesets** are GitHub's repository governance engines that safeguard critical branches (like `main` and `production`) and Git tags from destructive actions (direct pushes, force-pushes, deletions) and enforce automated quality gates (mandatory pull requests, passing CI status checks, code owner approvals, and linear history). **GitHub Rulesets** represent the modern, multi-target evolution of classic branch protection rules.

---

## 2. Mental Model
Think of your base branch as an **automated quarantine security gatehouse**:
- A developer cannot walk directly past the gate (`git push origin main` is blocked).
- To enter, changes must be loaded onto a transport cart (`[[Pull Requests]]`).
- The gatehouse inspector validates all requirements:
  - Did two authorized senior engineers stamp the manifest? (`CODEOWNERS`).
  - Did the automated lab tests pass with zero errors? (`Required Status Checks`).
  - Is the cart aligned with the latest ground track? (`Require linear history`).
- Only when every security lock disengages does the gate open to admit the commit.

---

## 3. Enforcement Architecture & Flow

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer
    participant GH as GitHub Push/Merge Endpoint
    participant Rule as Ruleset Enforcement Engine
    participant CI as CI Runner (Actions / Checks)
    participant Base as Target Branch (main)

    Dev->>GH: git push origin main (Direct Push)
    GH->>Rule: Evaluate Ruleset
    Rule-->>GH: DENIED: Direct push prohibited. Must use PR.
    GH-->>Dev: Push rejected with remote error message

    Note over Dev, GH: Correct Flow via Pull Request
    Dev->>GH: Open Pull Request
    GH->>CI: Trigger Automated Checks
    CI-->>GH: Status Check: Passed ✅
    Dev->>GH: Click Merge (or Auto-Merge)
    GH->>Rule: Verify Review Approvals + Status Checks + Linear History
    Rule-->>GH: APPROVED: All gates cleared
    GH->>Base: Commit integrated into ref
```

---

## 4. Classic Branch Protection vs Modern Rulesets

GitHub introduced **Repository Rulesets** to solve the architectural limitations of classic branch protection rules:

| Dimension | Classic Branch Protection | Modern Repository Rulesets |
| :--- | :--- | :--- |
| **Scope** | Single repository only. | Repository-level or Organization-wide across hundreds of repos. |
| **Target Matching** | Exact branch name or single glob string. | Dynamic target matching (default branch, all branches, custom glob/fnmatch patterns, and **Git tags**). |
| **Enforcement Modes** | Binary: Active or Disabled. | **Active**, **Disabled**, or **Evaluate** (simulates and audits impacts in telemetry without blocking devs). |
| **Bypass Management** | Monolithic "Include administrators" checkbox. | Granular **Bypass Lists** specifying roles (Admin, Maintain), specific Teams, or GitHub Apps (e.g. release bots). |
| **Layering** | Multiple rules for the same branch could conflict unpredictably. | Multiple rulesets combine with strict intersection (the most restrictive rule always applies). |
| **Metadata Controls** | Limited. | Enforce commit message patterns, branch naming conventions, and author email domains. |

---

## 5. Core Protection Gates

### 1. Require a Pull Request Before Merging
- Blocks direct `git push` to protected branches.
- **Required Approvals**: Number of approving reviews required (1–10).
- **Dismiss Stale Reviews**: Invalides previous approvals whenever new commits are pushed to the PR branch.
- **Require CODEOWNERS Review**: Mandates explicit approval from owners listed in `.github/CODEOWNERS`.
- **Require Conversation Resolution**: All review comment threads must be marked resolved before merging.

### 2. Require Status Checks to Pass
- Mandates that specific GitHub Actions jobs or external CI services report `success` before merge.
- **Require branches to be up to date before merging**: Ensures the PR branch has been tested against the latest commit on `main`, preventing *semantic merge conflicts* (where two PRs compile independently but fail when combined).

### 3. Require Linear History
- Blocks merge commits (`--no-ff`). Enforces either **Squash and Merge** or **Rebase and Merge**.
- Prevents tangled git histories and enables straightforward `git bisect` debugging.

### 4. Require Signed Commits & Block Force Pushes
- **Signed Commits**: Enforces GPG, SSH, or S/MIME cryptographic commit signatures to prevent author spoofing.
- **Block Force Pushes (`--force`, `--force-with-lease`)**: Prevents rewriting history on shared branches.
- **Block Deletions**: Prevents accidental or malicious branch deletion.

---

## 6. Practical Ruleset Configuration via GitHub CLI

```bash
# View active rulesets on a repository
gh ruleset list --repo my-org/core-api

# View detailed evaluation of ruleset #42
gh ruleset view 42 --repo my-org/core-api

# Check which rules apply to a specific branch
gh ruleset check main --repo my-org/core-api
```

---

## 7. Common Mistakes & Anti-Patterns

| Anti-Pattern | Consequence | Correct Governance Pattern |
| :--- | :--- | :--- |
| **Not checking "Require branch up to date"** | Branch tests pass against 3-week-old base; breaks production when merged alongside conflicting changes. | Enable "Require branches to be up to date before merging" or configure `[[GitHub Merge Methods]]` Merge Queue. |
| **Global Admin Bypass** | Admins bypass CI and reviews out of impatience, introducing breaking bugs into trunk. | Do not bypass rulesets; use emergency break-glass procedures with automated audit alerts. |
| **Enforcing Classic Protection Repo-by-Repo** | Inconsistent compliance across 200 microservices. | Deploy **Organization Rulesets** targeting the default branch of all repositories centrally. |
| **Deploying Strict Rulesets in Production Day 1** | Developer workflows break abruptly without warning. | Launch rulesets in **Evaluate Mode** for 1 week to audit audit-log telemetry before flipping to **Active**. |

---

## 8. Git vs GitHub Separation

| Feature | Local Git Engine | GitHub Rulesets & Protection |
| :--- | :--- | :--- |
| **Direct Push Enforcement** | Local Git hook (`pre-push`) can be bypassed with `--no-verify`. | Server-side cryptographic reject at the remote ref update stage; impossible to bypass locally. |
| **Status Check Integration** | Git knows nothing about CI/CD runners or external status checks. | GitHub coordinates check runs, webhooks, and merge locks before advancing the ref. |
| **Evaluation Mode** | None. | Cloud audit telemetry that simulates rule impacts without failing developer pushes. |

---

## 9. Related Concepts & Cross-Links
- `[[GitHub Branches]]` — The Git references guarded by these policies.
- `[[Pull Requests]]` — The mandatory workflow vehicle enforced by branch protection.
- `[[GitHub Merge Methods]]` — Enforcing linear history and auto-merge behaviors.
- `[[CODEOWNERS & Review Policies]]` — Specifying mandatory approvers for specific directories.
- `[[GitHub Actions Architecture]]` — Generating the CI status checks required by rulesets.

---

## 10. One-Minute Revision
- **Rulesets** are modern, multi-target policies that guard branches and tags against direct pushes, force-pushes, and deletions.
- **Key Gates**: Require PR approval, require CODEOWNERS review, require status checks to pass, and require linear history.
- **Evaluate Mode** allows security teams to test ruleset impacts in audit logs without disrupting developers.
- **Bypass Lists** allow granular exceptions for specific CI/CD deployment bots without weakening rules for human devs.
- Always require branches to be up to date before merging to eliminate semantic merge conflicts.
