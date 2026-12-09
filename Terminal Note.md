---
type: documentation
category: personal-workflow
title: Terminal Notes CLI - User Guide
version: 1.0.1
tags:
  - obsidian

  - terminal

  - note-taking

  - productivity
---

# Terminal Notes CLI - User Guide

> [!abstract] Overview  
> The Terminal Notes CLI is a terminal-based capture system integrated with my Obsidian vault. It allows me to quickly capture ideas, algorithms, code snippets, useful links, learning notes, tasks, and project progress without opening the Obsidian GUI.
>
> Daily Notes act as the chronological record of my activities. Project Hubs maintain a project-oriented history of important progress. Obsidian remains the primary knowledge-management workspace.

## 1. Workflow Architecture

The system has three main responsibilities.

### 1.1 Terminal: Fast Capture

The terminal is the primary interface for capturing information while studying, browsing, programming, or working on projects.

Supported captures:

- General notes and observations.
- Ideas and project concepts.
- Algorithms and programming knowledge.
- Code snippets.
- Useful websites and documentation links.
- Learning discoveries.
- Tasks.
- Project implementation progress.

### 1.2 Daily Notes: Chronological Record

All universal captures are stored in today's Daily Note under the existing `Notes` section.

Project-related progress is also recorded here, even when it is additionally linked to a Project Hub.

The original chronological record remains the primary capture.

### 1.3 Project Hubs: Project-Oriented Documentation

Important project progress is also recorded in the corresponding Project Hub.

Detailed implementation reports, bug investigations, and architecture decisions can be created explicitly when needed.

This provides two perspectives:

- Daily Notes: What did I do and learn on a particular day?
- Project Hubs: What has happened throughout the life of a particular project?

---

# 2. Basic Commands

## 2.1 General Note Capture

Capture a thought or observation:

```bash
note "Something worth remembering"
```

The note is appended to today's Daily Note with a timestamp.

Example:

```bash
note "Investigate how unordered_map handles collisions"
```

General capture does not open an editor.

## 2.2 Ideas

Capture an idea:

```bash
note idea "Build a terminal-based DSA revision tool"
```

Example output:

```markdown
- 09:15 [IDEA] Build a terminal-based DSA revision tool
```

Ideas remain in Daily Notes until I manually decide whether they deserve a permanent note or project.

## 2.3 Algorithms

Capture an algorithm or programming concept:

```bash
note algo "Binary search has O(log n) time complexity"
```

Example:

```markdown
- 10:30 [ALGO] Binary search has O(log n) time complexity
```

Algorithm captures are universal. They do not automatically create project-specific notes.

## 2.4 Save Useful Links

Syntax:

```bash
note link "URL" "Description"
```

Example:

```bash
note link "https://en.cppreference.com/" "C++ language reference"
```

The link is stored as a clickable Markdown link.

The CLI validates URL schemes and escapes descriptions for safe Markdown insertion.

Supported schemes include:
""

- `http://`
- `https://`
- `obsidian://`
- `file://`

Unsafe schemes are rejected.

## 2.5 Code Capture

The CLI supports two code-capture methods.

### Method A: Interactive Editor

Syntax:

```bash
note code cpp "Binary Search"
```

When standard input is an interactive terminal, the CLI opens the configured terminal editor.

Workflow:

1. Run the command.
2. Enter or paste the code.
3. Save the file.
4. Close the editor.
5. The code is inserted into today's Daily Note.

The editor is selected using the existing editor configuration, preferring `$VISUAL` and then `$EDITOR`.

Example:

```bash
note code cpp "Linked List Implementation"
```

Other examples:

```bash
note code python "Binary Search"
note code bash "Backup Script"
note code javascript "Array Traversal"
```

### Method B: Piped Input

When code is supplied through standard input, the CLI captures it directly without opening an editor.

Example:

```bash
cat binary_search.cpp | note code cpp "Binary Search"
```

Using a heredoc:

```markdown
note code cpp "Binary Search" <<'EOF'
int binarySearch(vector<int>& arr, int target) {
int left = 0;
int right = arr.size() - 1;

    while (left <= right) {
        int mid = left + (right - left) / 2;

        if (arr[mid] == target)
            return mid;

        if (arr[mid] < target)
            left = mid + 1;
        else
            right = mid - 1;
    }

    return -1;

}
EOF
```

Code capture preserves indentation, blank lines, and Unicode.

The CLI automatically chooses a safe Markdown fence so embedded backticks or tildes do not prematurely terminate the code block.

> [!tip] Which method should I use?  
> Use the editor when writing or pasting code interactively. Use piped input when capturing code already available in a file or command output.

Empty code input does not create a capture.

---

# 3. Task Management

Tasks are stored in the existing `Tasks` section of today's Daily Note.

## 3.1 Add Tasks

Using `note`:

```bash
note -t "Complete DSA assignment"
```

Using `todo`:

```bash
todo "Complete DSA assignment"
```

## 3.2 List Tasks

List today's tasks:

```bash
todo
```

Or explicitly:

```bash
todo list
```

Other supported listing commands:

```bash
todo today
note -tl
note --tasks
```

These commands are read-only. They do not create a daily note when today's note does not exist.

### Planning Tomorrow

Add a checkbox under **Tomorrow** in Obsidian, or run `todo tomorrow "Task description"`. Run `todo tomorrow` to review those plans today. The next day's Tasks section and `todo` list show the original checkbox. Completing the task updates the note where you planned it.

## 3.3 Complete Tasks

Complete a matching task:

```bash
todo done "Complete DSA assignment"
```

The CLI protects against ambiguous matches instead of automatically completing an unrelated task.

Both lowercase `[x]` and uppercase `[X]` completion markers are recognized.

---

# 4. Project Management

Project-aware capture is the only ordinary capture workflow that writes to an additional destination.

The original progress entry always remains in today's Daily Note.

The corresponding Project Hub receives a dated activity entry linked to the original Daily Note capture.

## 4.1 List Registered Projects

```bash
note project list
```

Displays project directories and their resolved Project Hubs.

The CLI does not arbitrarily select the first Markdown file inside a project directory.

Project Hub resolution uses:

1. Explicit durable project-Hub mapping.
2. Canonical project-named Markdown document.
3. A unique Markdown document containing the established `type: project` marker.

Ambiguous or missing Hubs require explicit user selection or creation.

## 4.2 Register a New Project

```bash
note project register "New Project"
```

Creates a project workspace with a Project Hub.

The default organization for newly registered projects is:

```bash
3 - Projects/
└── New Project/
    ├── New Project.md
    ├── Implementation/
    ├── Bugs/
    └── Decisions/
```

Detailed-document directories are populated when needed.

Existing project structures are preserved.

## 4.3 Capture Project Progress

Syntax:

```bash
note project "Project Name" "Progress description"
```

Example:

```bash
note project Mocha "Implemented service validation"
```

This performs two operations.

**Daily Note:**

The original progress entry is recorded with a timestamp, project link, and unique block ID.

**Project Hub:**

A compact dated activity entry is added with a link to the original Daily Note capture.

Conceptually:

```markdown
- 16 Nov: Implemented service validation.
  [[16 November, 2026 - Monday#^capture-id]]
```

The Project Hub does not contain an unnecessary duplicate of the complete Daily Note.

### Unknown Project Handling

When the requested project is not registered, the CLI asks whether a project workspace should be created.

If I confirm:

- The project workspace is registered.
- Its Project Hub is created when appropriate.
- The activity is added to the Hub.

If I decline:

- The original Daily Note capture is preserved.
- No project files are created.

In non-interactive execution, the CLI does not wait indefinitely for confirmation. It preserves the primary capture and explains what remains to be done.

### Existing Projects Without a Clear Hub

For an existing project containing multiple Markdown documents but no unambiguous Hub, the CLI offers explicit choices:

- Select an existing Markdown document.
- Create a canonical Project Hub.
- Cancel.

The selected association is saved persistently so subsequent commands can resolve it without asking again.

---

# 5. Detailed Project Documentation

Ordinary progress updates do not open an editor.

Detailed documentation is created only when explicitly requested.

Three documentation types are available.

## 5.1 Implementation Documentation

Command with title:

```bash
note project Mocha detail "Service Validation Implementation"
```

Without a title:

```bash
note project Mocha detail
```

When the title is omitted, enter it in the editor.

The editor starts with:

```markdown
# Implementation Title

## Objective

## Approach

## Implementation Details

## Files Changed

## Testing

## Outcome

## References
```

Destination:

```
Mocha/
└── Implementation/
    └── Service Validation Implementation.md
```

Use this for substantial features, modules, or implementation milestones.

## 5.2 Bug Documentation

Command:

```bash
note project Mocha bug "Empty Configuration Handling"
```

Without a title:

```bash
note project Mocha bug
```

Template:

```markdown
# Bug Title

## Problem

## Expected Behaviour

## Actual Behaviour

## Reproduction Steps

## Investigation

## Root Cause

## Proposed Fix

## Resolution
```

Destination:

```markdown
Mocha/
└── Bugs/
└── Empty Configuration Handling.md
```

Use this for important bugs, debugging investigations, and documented resolutions.

## 5.3 Architecture Decisions

Command:

```
note project Mocha decision "Use systemd timers"
```

Without a title:

```bash
note project Mocha decision
```

Template:

```
# Decision Title

## Context

## Problem

## Options Considered

## Decision

## Reasoning

## Consequences
```

Destination:

```bash
Mocha/
└── Decisions/
    └── Use systemd timers.md
```

Use this when an architectural or technical decision needs to be preserved for future reference.

## 5.4 How Detailed Documents Are Connected

A successfully created detailed document is connected to:

1. Today's Daily Note.
2. The Project Hub.
3. Its own project-specific folder.

The detailed document remains the authoritative source of the technical explanation. Other documents link to it.

### Collision and Cancellation Protection

- Existing documents are never silently overwritten.
- A title collision offers a safe way to open the existing document or cancel.
- Empty editor content does not create a document.
- Editor cancellation does not produce an incomplete report.
- The Project Hub receives the appropriate documentation reference.

---

# 6. Project Synchronization and Recovery

Project progress capture writes to two separate files. These writes cannot be treated as one atomic filesystem transaction.

The Daily Note is the primary capture record.

The Project Hub is the secondary project-oriented record.

If the Daily Note write succeeds but the Hub update fails, the CLI reports partial success instead of pretending both operations succeeded.

## 6.1 Synchronize All Projects

```bash
note project sync
```

## 6.2 Synchronize One Project

```bash
note project sync "Mocha"
```

Synchronization scans Daily Notes for project captures and reconciles missing Project Hub entries.

It uses unique capture IDs to prevent duplicate activity entries.

The synchronization operation is idempotent: repeating it should not create duplicate entries.

> [!important]  
> If a project capture reports that its Project Hub update failed, the original Daily Note entry remains the primary record. Use project synchronization to reconstruct missing Hub entries after the underlying issue is resolved.

---

# 7. Daily Note and Knowledge Organization

The CLI uses the existing Obsidian Daily Note template.

Universal captures are stored under:

```
## :LiPin: Notes
```

Historical notes using the legacy heading:

```
## :LiFileText: Quick Notes
```

remain supported.

The CLI does not rename historical headings or automatically migrate old captures.

New daily notes use three sections: Tasks, Notes, and Tomorrow. Existing daily notes retain their original headings.

Tasks stay in the dedicated Tasks section.

No separate daily heading is created for every capture category.

## 7.1 Recommended Daily Workflow

During studying:

```bash
note "Understand the difference between stack and heap memory"

note idea "Build an interactive memory visualizer"

note algo "Merge sort uses divide and conquer"
```

While browsing:

```bash
note link "https://en.cppreference.com/" "C++ reference"
```

While programming:

```bash
note code cpp "Binary Search"
```

While implementing a project:

```bash
note project Mocha "Finished service validation"
```

When a major milestone deserves documentation:

```bash
note project Mocha detail "Service Validation Implementation"
```

The goal is to capture information quickly without interrupting the current task.

---

# 8. Navigation, Search and Other Existing Commands

## Daily Notes

```bash
note today
note yesterday
```

Displays the corresponding daily note in the terminal.

## Open Notes

```bash
note open
note open today
note open yesterday
note open vault
```

Opens the requested target through the configured application workflow.

## Recent Notes

```
note recent
note recent -n 10
```

Lists recently modified Markdown notes.

## Search

```bash
note search "binary search"
```

Searches Markdown content across the vault.

## Inbox

```bash
note inbox
note inbox list
```

Lists unfiled notes in the existing Inbox folder.

## Help

```bash
note -h
todo -h
```

Displays command help.

---

# 9. Data Safety and Reliability

The CLI uses the existing Phase 1 storage engine for content writes.

Its safety mechanisms include:

- Exclusive advisory locking.
- Atomic temporary-file replacement.
- File synchronization using `fsync`.
- SHA-256 external-modification checks.
- Bounded retries with backoff.
- Emergency recovery buffers.
- Temporary-file cleanup.
- File-permission preservation.

These protections are intended to prevent lost writes and partial-file corruption caused by concurrent CLI operations or interrupted writes.

### External Obsidian Editing

Obsidian and the CLI are separate applications accessing the same Markdown files.

The CLI can detect many external file changes, but unsaved in-memory Obsidian buffers and asynchronous autosaves can still create conflicts.

For critical concurrent editing, save the Obsidian note before performing terminal modifications.

### Backup and Synchronization

The CLI retains the existing backup and synchronization functionality.

Existing backup behavior is independent of the new capture commands.

---

# 10. Recommended Personal Workflow

The recommended way to use this system is:

| Activity                                | Command                             |
| --------------------------------------- | ----------------------------------- |
| Capture a thought                       | `note "text"`                       |
| Capture an idea                         | `note idea "text"`                  |
| Capture an algorithm                    | `note algo "text"`                  |
| Save a useful link                      | `note link URL "description"`       |
| Capture code                            | `note code cpp "title"`             |
| Add a task                              | `todo "task"`                       |
| Record project progress                 | `note project "Project" "Progress"` |
| Document implementation                 | `note project "Project" detail`     |
| Record a bug                            | `note project "Project" bug`        |
| Record an architecture decision         | `note project "Project" decision`   |
| Review today's captures                 | `note today`                        |
| Find old information                    | `note search "keyword"`             |
| Review project history                  | Open the Project Hub                |
| Repair missing project activity entries | `note project sync`                 |

## Weekly Review

The system is designed around manual weekly review.

A suggested routine:

1. Read the past week's Daily Notes.
2. Identify useful ideas and learning discoveries.
3. Turn important algorithms and programming explanations into permanent knowledge notes.
4. Review project activity logs.
5. Update project priorities and status manually.
6. Document important technical decisions.
7. Decide which ideas deserve implementation.
8. Prepare priorities for the next week.

Automatic categorization, automatic note promotion, automatic task rollover, and automatic weekly analysis are intentionally not part of this workflow.

---

# 11. Design Principles

The Terminal Notes CLI follows these principles:

1. **Capture first:** Recording information should take minimal effort.
2. **Daily Notes are chronological:** Everything captured during the day has an original record.
3. **Project Hubs provide context:** Important project progress is accessible independently of daily chronology.
4. **Detailed documentation is on-demand:** Editors open only when explicitly requested.
5. **Obsidian remains the knowledge workspace:** The CLI complements rather than replaces it.
6. **Source code belongs in Git:** Markdown documentation is not a replacement for project repositories.
7. **No automatic organization without permission:** The user decides what deserves permanent documentation.
8. **Data safety before convenience:** Failed secondary writes must not silently discard the primary capture.

---

# 12. Version Information

| Item                        | Value                     |
| --------------------------- | ------------------------- |
| CLI                         | Terminal Notes            |
| Version                     | 1.0.1                     |
| Primary executable          | `~/.local/bin/note`       |
| Task command                | `~/.local/bin/todo`       |
| Obsidian vault              | `~/Desktop/Notes`         |
| Project directory           | `3 - Projects/`           |
| Daily Notes directory       | `Daily Notes/`            |
| Primary capture destination | Today's Daily Note        |
| Project history destination | Corresponding Project Hub |

**Version 1.0.1 status:** Accepted after implementation and verification.

The four recorded test suites reported 330 passing tests with zero failures.

---

_This CLI is intended to make capturing thoughts, learning, code, resources, and project progress effortless while keeping long-term knowledge organization under user control._
