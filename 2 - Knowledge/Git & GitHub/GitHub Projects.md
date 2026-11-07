---
title: GitHub Projects
type: concept
domain: github
status: active
tags:
  - github
  - github/project-management
aliases:
  - Projects v2
  - GitHub Project Boards
  - Issue Roadmaps
---

# GitHub Projects

## 1. What It Is
**GitHub Projects** (often referred to as **Projects v2**) is GitHub's native spreadsheet-style project management and planning platform. Built directly into GitHub organizations and user accounts, it aggregates issues, pull requests, and draft tasks across multiple repositories into dynamic **Tables**, **Kanban Boards**, and timeline **Roadmaps**.

---

## 2. Mental Model
Think of GitHub Projects as an **active database spreadsheet layered on top of your Git ecosystem**. Instead of keeping tasks in external silos (Jira, Linear, Asana), Projects treats your repository Issues and Pull Requests as live records. When a PR merges or an issue label updates, the project board updates in real time without brittle third-party sync integrations.

```
Repositories: [Repo A]    [Repo B]    [Repo C]
                 │           │           │
                 ▼           ▼           ▼
        ┌─────────────────────────────────────────┐
        │        GitHub Projects Database         │
        │  (Custom Fields: Sprint, Priority, Est) │
        └─────────────────────────────────────────┘
              │                  │              │
              ▼                  ▼              ▼
         [Table View]      [Board View]   [Roadmap View]
```

---

## 3. Architecture & Views

```mermaid
flowchart TD
    subgraph DataSources ["Data Layer"]
        I1["Repo A: Issues"]
        I2["Repo B: Issues"]
        PR1["Repo A: Pull Requests"]
        Draft["Draft Items (Quick Notes)"]
    end

    DataSources --> Engine["Projects v2 Engine<br/>(Custom Fields: Status, Priority, Iteration, Size)"]

    Engine --> V1["Table View (Spreadsheet / Bulk Editing)"]
    Engine --> V2["Board View (Kanban / State Transitions)"]
    Engine --> V3["Roadmap View (Gantt Timeline / Date Dependencies)"]

    subgraph Auto ["Built-in Workflows"]
        W1["Auto-add items via query/label"]
        W2["Auto-set status to 'Done' on PR merge"]
        W3["Auto-archive closed items"]
    end
    Auto -.-> Engine
```

---

## 4. Key Features & Data Types

### Views
1. **Table View**: High-density grid view modeled after modern spreadsheets. Supports inline keyboard navigation, sorting, multi-level grouping (e.g., grouped by *Sprint* then by *Assignee*), and aggregate calculations (sum of points, count of items).
2. **Board View**: Classical Kanban board layout. Cards are organized into columns based on single-select fields (e.g., *Todo*, *In Progress*, *In Review*, *Done*). Dragging cards updates the field instantly.
3. **Roadmap View**: Gantt-chart timeline visualizing items against start and end dates or sprint iterations. Useful for milestone and quarterly release planning.

### Custom Fields
Projects allows teams to attach structured metadata to issues and PRs without polluting repo labels:
- **Text**: Custom strings, design links, brief notes.
- **Number**: Story points, story weights, monetary values.
- **Date**: Deadlines, target deployment dates.
- **Single Select**: Stage, priority (`P0`, `P1`, `P2`), component tags.
- **Iteration**: Time-boxed cadences (e.g., 2-week agile sprints) with automated date roll-overs.

---

## 5. Built-in Workflows & Automation
GitHub Projects includes native low-code automations:
- **Auto-add items**: Automatically enroll issues or pull requests matching a repository label or search filter into the project.
- **Item closed**: Set status to `Done` when an issue or PR is closed.
- **Code review changes**: Move item to `In Review` when a PR opens, or `Changes Requested` when a reviewer requests updates.
- **Auto-archive**: Automatically archive cards 14 or 30 days after completion to keep project views performant and uncluttered.

---

## 6. Comparison: Classic Projects vs Modern Projects (v2)

| Feature | Classic Projects (Deprecated) | Modern Projects v2 |
| :--- | :--- | :--- |
| **Scope** | Restricted to a single repository or single organization. | Organization-wide, cross-repository, or personal user account scope. |
| **View Modes** | Kanban boards only. | Tables, Kanban Boards, Roadmaps, and Slice charts. |
| **Custom Fields** | Basic column names only. | Numbers, Dates, Single Select, Text, Iterations (Sprints). |
| **API & Extensibility** | Legacy REST API endpoints. | Modern GraphQL API (`ProjectV2` node) and full `gh` CLI support. |
| **Filtering & Grouping** | Basic text search. | Fast interactive query bar (`is:open assignee:@me sprint:@current`). |

---

## 7. Practical CLI Commands (`gh project`)

```bash
# List projects in organization
gh project list --owner my-org

# View project fields and views
gh project view 1 --owner my-org

# Add an issue or PR to project #1
gh project item-add 1 --owner my-org --url https://github.com/my-org/core-api/issues/42

# Create a draft project card
gh project item-create 1 --owner my-org --title "Investigate Redis cache invalidation spikes"
```

---

## 8. Common Mistakes & Anti-Patterns

| Anti-Pattern | Consequence | Best Practice |
| :--- | :--- | :--- |
| **Creating an Issue for Every Thought** | Clutters repository issues with low-confidence ideas. | Use **Draft items** directly in Projects; convert to repo issues only when prioritized. |
| **Over-labeling Instead of Custom Fields** | Repositories get overwhelmed with 50+ labels (`sprint-24`, `size-m`, `p1`). | Keep labels for universal taxonomy; use Project **Custom Fields** for sprint/iteration metadata. |
| **Single Monolithic Unfiltered View** | Boards with 500+ cards become slow and unusable. | Create filtered views: "Active Sprint", "My Tasks (`assignee:@me`)", and "Triage Backlog". |

---

## 9. Related Concepts & Cross-Links
- `[[GitHub Issues]]` — The primary trackable unit placed onto Project boards.
- `[[Pull Requests]]` — Code changes tracked and automatically updated across Project columns.
- `[[GitHub Organizations & Teams]]` — Managing organization-wide projects and team access rights.
- `[[GitHub CLI]]` — Automating project item additions via scripts and actions.

---

## 10. One-Minute Revision
- **Projects v2** is GitHub's integrated planning tool supporting **Table**, **Board**, and **Roadmap** views.
- Supports **cross-repository aggregation**: pull issues and PRs across 100+ repos into one unified sprint view.
- Provides **Custom Fields**: numbers (story points), dates, single-selects, and iterations (sprints).
- Native **Automations** auto-add issues by label and advance status to `Done` upon PR merge.
- Use **Draft Items** for early-stage backlog grooming before creating real repository issues.
