---
title: GitHub CLI
type: concept
domain: github
status: active
tags:
  - github
  - github/cli
  - github/tools
aliases:
  - gh
  - gh cli
  - GitHub Terminal
---

# GitHub CLI (`gh`)

## 1. What It Is
**GitHub CLI (`gh`)** is GitHub's official command-line tool that brings pull requests, issues, actions workflows, releases, codespaces, and repository management directly into your local terminal shell. It bridges the gap between local Git operations (`git commit`, `git checkout`) and GitHub platform operations (`gh pr create`, `gh run watch`) without switching context to a web browser.

---

## 2. Mental Model
Think of `git` as the **local engine transmission** (controlling local branches, commits, trees, and staging) and `gh` as the **cloud radio receiver and mission controller** (controlling remote PR discussions, CI runners, rulesets, and organization metadata):

$$	ext{Local Git Engine } (	exttt{git}) \quad+\quad 	ext{Cloud Platform Controller } (	exttt{gh}) \quad=\quad 	ext{Complete Terminal Workflow}$$

---

## 3. High-Velocity Terminal Workflow

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer Shell
    participant Git as Local Git CLI
    participant GH as GitHub CLI (gh)
    participant Cloud as GitHub API / Actions

    Dev->>Git: git checkout -b feat/payment-gateway
    Dev->>Git: git commit -am "feat: integrate stripe checkout"
    Dev->>GH: gh pr create --fill
    GH->>Cloud: Pushes ref & opens PR with template
    Dev->>GH: gh pr checks --watch
    Cloud-->>GH: Status checks running... Passed!
    Dev->>GH: gh pr merge --auto --squash --delete-branch
    Cloud-->>GH: Auto-merge queued; local branch cleaned up
```

---

## 4. Essential Command Groups & Cheat Sheet

### 1. Pull Requests (`gh pr`)
```bash
# Create a pull request using commit titles/messages
gh pr create --fill

# Open PR in web browser
gh pr view --web

# Check out a colleague's PR locally into a branch
gh pr checkout 142

# View diff of current PR
gh pr diff

# Review and approve a PR
gh pr review --approve -b "LGTM! Verified locally."

# Merge PR with squash and delete remote/local branches
gh pr merge --squash --delete-branch
```

### 2. Issues (`gh issue`)
```bash
# Create an issue interactively
gh issue create

# List open issues assigned to you
gh issue list --assignee "@me"

# View issue details in terminal
gh issue view 88
```

### 3. CI/CD Workflows & Runs (`gh run` & `gh workflow`)
```bash
# View recent workflow runs
gh run list

# Watch a running workflow live in the terminal
gh run watch

# Re-run failed jobs only
gh run rerun --failed

# Manually trigger a workflow_dispatch event
gh workflow run deploy.yml -f environment=staging
```

### 4. Releases & Repositories (`gh release` & `gh repo`)
```bash
# Clone a repository using SSH protocol
gh repo clone my-org/auth-service

# Create a release and attach binaries
gh release create v1.4.0 --generate-notes ./dist/*.tar.gz
```

---

## 5. Advanced Power Features

### JSON Output & JQ Filtering (`--json`)
Every `gh` command supports structured JSON output and built-in JQ formatting, making it trivial to script:
```bash
# Extract PR numbers and titles as plain text
gh pr list --json number,title --jq '.[] | "#\(.number): \(.title)"'

# Get failed check run names for a PR
gh pr checks 102 --json name,state,bucket --jq '.[] | select(.bucket=="fail") | .name'
```

### Aliases & Custom Extensions
```bash
# Create custom shortcuts
gh alias set co "pr checkout"
gh alias set mine "pr list --author @me"

# Install community extensions
gh extension install dlvhdr/gh-dash # Rich interactive terminal dashboard for PRs/issues
```

### Direct API Invocation (`gh api`)
Query any REST or GraphQL endpoint directly using your existing CLI authentication:
```bash
# REST API call with query parameter
gh api /repos/OWNER/REPO/contributors --jq '.[].login'

# GraphQL query
gh api graphql -f query='
  query {
    viewer {
      login
      company
    }
  }
'
```

---

## 6. Git CLI vs GitHub CLI Separation

| Operation | `git` (Git VCS) | `gh` (GitHub CLI) |
| :--- | :--- | :--- |
| **Target** | Local filesystem `.git/` object database. | Remote GitHub REST / GraphQL API endpoints. |
| **Authentication** | SSH keys or Git Credential Manager. | OAuth web flow or personal access token stored securely in OS keychain. |
| **Domain** | Commits, trees, blobs, local refs, merge conflict markers. | Pull requests, issues, discussions, CI runs, releases, rulesets. |

---

## 7. Related Concepts & Cross-Links
- `[[Pull Requests]]` — Managed and reviewed via `gh pr`.
- `[[GitHub Actions Architecture]]` — Monitored live via `gh run watch`.
- `[[GitHub Releases & Tags]]` — Distributed via `gh release create`.
- `[[GitHub Developer Tools]]` — Comparison with Web UI, Desktop, and Codespaces.

---

## 8. One-Minute Revision
- `gh` brings complete GitHub platform management into your terminal shell.
- Use `gh pr create --fill` to push and open a PR in one terminal command.
- Use `gh pr checks --watch` to monitor CI status checks without opening a browser.
- Supports `--json` and `--jq` flags on almost all commands for shell automation.
- Use `gh api` to execute raw REST and GraphQL queries with automatic authentication.
