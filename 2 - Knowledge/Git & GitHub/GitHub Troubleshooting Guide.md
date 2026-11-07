---
title: GitHub Troubleshooting Guide
type: troubleshooting
domain: github
status: active
tags:
  - github
  - github/troubleshooting
aliases:
  - Troubleshooting Guide
  - Common Errors
  - PR Merge Blocked
  - Push Rejected
  - GitHub Fixes
---

# GitHub Troubleshooting Guide

## 1. What It Is
The **GitHub Troubleshooting Guide** is a structured diagnostic playbook for diagnosing and resolving the most frequent friction points, push rejections, authentication failures, and pull request merge blocks encountered by engineers.

---

## 2. Mental Model: Systematic Fault Isolation
Think of GitHub operations as an **assembly line with automated quality switches**. When a push or merge fails, the failure occurs at an exact boundary:
1. **Local Authentication Boundary**: SSH / credential identity failing before reaching GitHub.
2. **Push Wire Boundary**: Direct push blocked by branch protection, secret scanner, or file size quotas.
3. **Pull Request Evaluation Boundary**: CI status checks failing, merge conflicts, or missing CODEOWNERS sign-offs.

Isolate the exact boundary using the diagnostic tree below before applying fixes.

---

## 3. Master Diagnostic Decision Tree

```mermaid
flowchart TD
    Start([Encountered GitHub Error]) --> Kind{Where did the failure happen?}

    Kind -->|git push rejected| PushErr{What is the remote error string?}
    Kind -->|PR Merge Blocked| PRErr{What does GitHub UI banner say?}
    Kind -->|Git Authentication| AuthErr{What is the terminal error?}

    PushErr -->|protected branch hook declined| P1["Fix: Direct push to protected branch blocked.<br/>Create a branch & open a PR."]
    PushErr -->|secret scanning push protection| P2["Fix: Credential detected in commit.<br/>Revoke secret, remove with git reset, or bypass."]
    PushErr -->|GH001: Large files detected| P3["Fix: File >100MB detected in history.<br/>Use Git LFS or bfg/git-filter-repo to rewrite."]

    PRErr -->|Required status check failing| R1["Fix: Inspect CI logs via 'gh run watch'.<br/>Fix locally & push update."]
    PRErr -->|Review required by CODEOWNERS| R2["Fix: Request review from specific team/user.<br/>Ping reviewer on Slack/Teams."]
    PRErr -->|Branch is out-of-date| R3["Fix: Update branch from base.<br/>git fetch origin && git rebase origin/main"]
    PRErr -->|Merge conflicts exist| R4["Fix: Rebase or merge base locally,<br/>resolve conflict markers, test, and push."]

    AuthErr -->|Permission denied publickey| A1["Fix: SSH key not in ssh-agent or GitHub.<br/>ssh-add ~/.ssh/id_ed25519 && gh auth refresh"]
    AuthErr -->|Authentication failed HTTP 403| A2["Fix: Expired PAT or SAML SSO unapproved.<br/>gh auth login --web or authorize SSO token."]
```

---

## 4. High-Frequency Scenarios & Step-by-Step Fixes

### Scenario 1: `remote: error: GH006: Protected branch hook declined`
- **Symptom**: Running `git push origin main` returns `[remote rejected] (protected branch hook declined)`.
- **Root Cause**: `[[Branch Protection & Rulesets]]` prevents direct pushes to `main`.
- **Fix**:
  ```bash
  # 1. Create and switch to a new feature branch containing your commits
  git checkout -b fix/my-emergency-patch

  # 2. Push the feature branch to origin
  git push -u origin fix/my-emergency-patch

  # 3. Reset your local main branch back to match remote origin/main
  git checkout main
  git reset --hard origin/main

  # 4. Open a pull request
  gh pr create --fill
  ```

---

### Scenario 2: Secret Scanning Push Protection Blocked the Push
- **Symptom**: `remote: error: GH009: Secrets detected in commit <SHA>! Push protection active.`
- **Root Cause**: A live API key, private token, or RSA key was committed into Git history.
- **Fix**:
  ```bash
  # Step 1: NEVER assume bypassing is safe. IMMEDIATELY REVOKE the secret on the provider!
  
  # Step 2: Uncommit the file without losing local edits
  git reset HEAD~1

  # Step 3: Add the secret file to .gitignore
  echo ".env" >> .gitignore

  # Step 4: Re-commit only the clean files
  git add .gitignore src/
  git commit -m "feat: use environment variable for API key"
  git push origin feat/branch-name
  ```

---

### Scenario 3: "This branch is out-of-date with the base branch"
- **Symptom**: PR merge button is disabled with message: *"Update branch before merging"*.
- **Root Cause**: Repository ruleset enforces "Require branches to be up to date before merging", and `main` has moved forward since this PR was branched.
- **Fix (Rebase Pattern - Preferred)**:
  ```bash
  # Fetch latest changes from origin
  git fetch origin main

  # Rebase your feature branch on top of latest main
  git rebase origin/main

  # If conflicts occur, resolve them in files, then:
  git add <resolved-files>
  git rebase --continue

  # Force push safely with lease to update PR
  git push --force-with-lease origin HEAD
  ```

---

### Scenario 4: "Permission denied (publickey)" / SSH Authentication Failure
- **Symptom**: `git@github.com: Permission denied (publickey). fatal: Could not read from remote repository.`
- **Root Cause**: Your local SSH agent has not loaded your SSH key, or the key is not registered in your GitHub account settings.
- **Diagnostic & Fix**:
  ```bash
  # Test connection to GitHub SSH servers
  ssh -vT git@github.com

  # Verify your key exists locally
  ls -la ~/.ssh/id_ed25519

  # Add key to ssh-agent
  eval "$(ssh-agent -s)"
  ssh-add ~/.ssh/id_ed25519

  # If key is missing from GitHub, copy public key and upload:
  cat ~/.ssh/id_ed25519.pub
  # Upload via CLI:
  gh ssh-key add ~/.ssh/id_ed25519.pub --title "Dev Laptop"
  ```

---

### Scenario 5: Large File Rejection (`GH001: Large files detected > 100 MB`)
- **Symptom**: `remote: error: GH001: Large files detected. File data/weights.bin is 142.00 MB; this exceeds GitHub's file size limit of 100.00 MB`.
- **Root Cause**: Even if you delete the file in a subsequent commit, it remains in Git's object history.
- **Fix using `git-filter-repo`**:
  ```bash
  # 1. Install git-filter-repo
  pip install git-filter-repo

  # 2. Completely purge the large file from all commits and history
  git filter-repo --path data/weights.bin --invert-paths

  # 3. Install and track with Git LFS instead
  git lfs install
  git lfs track "data/weights.bin"
  git add .gitattributes data/weights.bin
  git commit -m "chore: track large model weights with Git LFS"
  git push --force-with-lease origin HEAD
  ```

---

## 5. Emergency Troubleshooting Checklist

| Check | Quick Terminal Command | What to Look For |
| :--- | :--- | :--- |
| **Verify GitHub Service Health** | `gh status` | Verify incident status of GitHub Actions, Pull Requests, and Git Operations. |
| **Check Active Rulesets** | `gh ruleset check <branch>` | See exactly which rules block your branch or push. |
| **Watch Stuck CI Checks** | `gh run watch` | View live terminal logs of failing step in real-time. |
| **Check CLI / Token Identity** | `gh auth status` | Ensure logged into correct organization with SAML SSO authorized. |

---

## 6. Related Concepts & Cross-Links
- `[[Branch Protection & Rulesets]]` — Rules driving merge blocks and push restrictions.
- `[[GitHub Merge Methods]]` — Resolving conflicts and merge queue issues.
- `[[GitHub Security Ecosystem]]` — Secret scanning push protection policies.
- `[[GitHub CLI]]` — Essential diagnostics commands (`gh auth`, `gh pr checks`, `gh run watch`).

---

## 7. One-Minute Revision
- Never bypass **Push Protection**; revoke the leaked secret immediately and reset Git history.
- When `main` rejects direct push, create a feature branch (`git checkout -b fix`) and open a PR.
- Use `git rebase origin/main` followed by `git push --force-with-lease` to resolve stale branch blocks.
- If files exceed 100 MB, use `git-filter-repo` to purge them from past history and adopt **Git LFS**.
- Test SSH keys instantly using `ssh -T git@github.com`.
