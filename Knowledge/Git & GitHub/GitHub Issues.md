---
title: GitHub Issues
type: concept
domain: github
status: active
tags:
  - github
  - github/project-management
  - github/issues
aliases:
  - Issues
  - Issue Templates
  - Issue Forms
  - Closing Keywords
---

# GitHub Issues

## 1. What It Is
**GitHub Issues** is a tracking and discussion system embedded directly within a GitHub repository. It allows development teams and open-source communities to track bugs, feature enhancements, documentation tasks, and technical debt alongside code, commits, and pull requests.

---

## 2. Mental Model
Think of GitHub Issues as a **living digital ticket registry linked directly to the repository's version control DAG**. Unlike detached Jira or Trello boards, an issue can be cross-referenced by commit SHAs, assigned to specific lines of code, and automatically resolved when a commit containing a closing keyword lands on the default branch.

```
[Issue #101: "Memory Leak in Parser"]
           ▲
           │ linked by "Fixes #101"
           │
[Pull Request #102: "Optimize Buffer"] ──► [Merged to main] ──► [Issue #101: Auto-Closed]
```

---

## 3. Visual Lifecycle & States

```mermaid
stateDiagram-v2
    [*] --> Open: Created (User / Form / CLI / API)
    Open --> InProgress: Assigned to Dev / Added to Project
    InProgress --> Review: Linked to Open PR ("Fixes #N")
    
    Review --> ClosedCompleted: PR Merged to Default Branch
    Review --> Open: PR Closed without Merging
    
    Open --> ClosedCompleted: Manually Closed as Completed
    Open --> ClosedNotPlanned: Manually Closed as Not Planned (Duplicate / Won't Fix)
    
    ClosedCompleted --> Open: Reopened (Regression / Incomplete)
    ClosedNotPlanned --> Open: Reopened (New Relevance)
```

---

## 4. Key Components & Metadata

### Core Metadata Attributes
- **Title & Description**: Markdown-formatted problem statement, reproduction steps, and logs.
- **Assignees**: Up to 10 users responsible for driving the issue to completion.
- **Labels**: Color-coded taxonomy tags (e.g., `bug`, `enhancement`, `priority: high`, `good first issue`).
- **Milestones**: Time-boxed target releases grouping issues and PRs with an overall progress bar.
- **Projects**: Linking the issue into `[[GitHub Projects]]` boards and roadmaps.
- **Issue States**:
  - `Open`: Unresolved, active work.
  - `Closed (Completed)`: Successfully resolved via fix, feature release, or documentation.
  - `Closed (Not Planned)`: Intentionally rejected, duplicate, stale, or out of scope.

---

## 5. Issue Templates & Modern Issue Forms
GitHub supports two configuration formats stored in `.github/ISSUE_TEMPLATE/`:

### Legacy Markdown Templates vs Modern YAML Issue Forms
| Feature | Markdown Template (`.md`) | Modern Issue Form (`.yml`) |
| :--- | :--- | :--- |
| **Input Structure** | Freeform text with markdown comments. | Structured schema with form inputs, dropdowns, and checkboxes. |
| **Validation** | None (users can delete headers and submit blank text). | Required fields enforced by GitHub UI. |
| **Availability** | All repositories (public and private). | Public repositories (and private on Enterprise plans). |
| **Rendering** | Standard markdown editor. | Dynamic interactive web form. |

### Example: Modern Bug Report Issue Form (`.github/ISSUE_TEMPLATE/bug_report.yml`)
```yaml
name: Bug Report
description: File a reproducible bug report to help us improve.
title: "[Bug]: "
labels: ["type: bug", "triage"]
body:
  - type: markdown
    attributes:
      value: |
        Thanks for taking the time to report this issue!
  - type: input
    id: version
    attributes:
      label: Software Version
      description: What version/commit are you running?
      placeholder: "v2.4.1"
    validations:
      required: true
  - type: textarea
    id: reproduction
    attributes:
      label: Steps to Reproduce
      description: Detailed, minimal steps to reproduce the behavior.
      placeholder: |
        1. Run '...'
        2. Click on '...'
        3. See error
    validations:
      required: true
  - type: dropdown
    id: severity
    attributes:
      label: Severity
      options:
        - Critical (Blocks production)
        - Major (Feature impaired)
        - Minor (Cosmetic / workaround available)
    validations:
      required: true
```

---

## 6. Closing Keywords & Automation

When a pull request or commit message includes a closing keyword followed by an issue reference, GitHub automatically closes the issue once the commit reaches the **default branch** (`main`).

### Supported Closing Keywords:
- `close`, `closes`, `closed`
- `fix`, `fixes`, `fixed`
- `resolve`, `resolves`, `resolved`

### Syntax Examples:
```text
# Single issue
git commit -m "fix(auth): prevent session timeout loop, Fixes #104"

# Multiple issues
git commit -m "feat(ui): update navbar styles, Closes #12, Resolves #15"

# Cross-repository closing
git commit -m "docs: correct installation command, Fixes owner/repo#88"
```
*(Note: Closing keywords in a branch or PR do not close the issue until the PR is successfully merged into default branch).*

---

## 7. Common Mistakes & Anti-Patterns

| Anti-Pattern | Consequence | Best Practice |
| :--- | :--- | :--- |
| **Using Issues for Code Review** | Code discussions become detached from diffs and commits. | Use `[[Pull Requests]]` inline comments for code review. |
| **No Issue Forms / Freeform Chaos** | Bug reports lack logs, environment versions, and reproduction steps. | Deploy `.github/ISSUE_TEMPLATE/*.yml` issue forms with mandatory validation. |
| **Unbounded Issue Triage Debt** | Repositories accumulate 1,000+ open stale issues. | Use clear milestone scoping, GitHub Actions auto-close rules, or `Closed (Not Planned)`. |
| **Closing without Explaining** | Community frustration when issues are silently closed without explanation. | Always leave a closing comment explaining why an issue is `Closed as Not Planned`. |

---

## 8. Git vs GitHub Separation

| Dimension | Local Git CLI | GitHub Platform Layer |
| :--- | :--- | :--- |
| **Issue Storage** | No concept of issues; Git only tracks trees, blobs, commits, and tags. | Hosted metadata database linked to the repository. |
| **Linking Engine** | Git allows arbitrary text in commit logs. | GitHub parses commit logs and PR descriptions for `#123` links and closing keywords. |
| **Form Validation** | N/A | GitHub renders YAML issue forms and validates mandatory form inputs in the browser. |

---

## 9. Related Concepts & Cross-Links
- `[[GitHub Projects]]` — Planning boards, tables, and roadmaps powered by issues.
- `[[Pull Requests]]` — Code changes that address and automatically close issues.
- `[[Repository Anatomy & Special Files]]` — Storing issue templates in `.github/ISSUE_TEMPLATE/`.
- `[[GitHub CLI]]` — Creating and triaging issues via `gh issue` commands.

---

## 10. One-Minute Revision
- **Issues** are collaborative tickets for bugs, features, and tasks linked directly to repo code.
- **States**: Can be `Open`, `Closed (Completed)`, or `Closed (Not Planned)`.
- **Closing Keywords**: Strings like `Fixes #123` in commit messages or PR descriptions auto-close the issue on merge.
- **Issue Forms**: YAML configurations in `.github/ISSUE_TEMPLATE/` provide structured input forms with required validation.
- **Labels & Milestones**: Provide categorized filtering and release deadline tracking.
