---
title: Pull Request Reviews
type: concept
domain: github
topic: code-review
status: active
tags:
  - github
  - github/code-review
  - github/pull-request
---

# Pull Request Reviews

## What It Is
Pull Request Reviews represent GitHub's peer inspection system. Reviewers examine line-by-line diffs, provide constructive feedback, suggest direct code modifications, and cast formal verdicts that gate repository merge readiness. The review process exists to catch defects, enforce architectural patterns, share domain knowledge, and ensure collective code ownership.

## Mental Model
Think of a Pull Request Review as a **formal peer review of an academic paper**. The author submits their thesis and methodology (the PR). Selected peer reviewers read the proofs line by line, point out questionable assertions, request clarifications, and submit a verdict: accept (Approve), request minor revisions, or reject for fundamental redesign (Request Changes).

## Architecture / Diagram
```mermaid
flowchart TD
    PRDiff["Pull Request Diff (Files Changed)"]
    
    subgraph ReviewInteractions ["Review Mechanics"]
        PRDiff --> InlineComment["Inline Line-Level Comment"]
        PRDiff --> Suggestion["Suggested Change Block (```suggestion)"]
        PRDiff --> FileComment["File-Level Annotation"]
    end
    
    subgraph ReviewSession ["Review Batching"]
        InlineComment --> PendingReview["Start a Review (Pending State)"]
        Suggestion --> PendingReview
        PendingReview --> SubmitReview["Submit Review (Single Notification)"]
    end
    
    subgraph Verdicts ["Formal Decisions"]
        SubmitReview --> Approve["Approve (Clears Merge Gate)"]
        SubmitReview --> Comment["Comment (Neutral Feedback)"]
        SubmitReview --> RequestChanges["Request Changes (Blocks Merge)"]
    end
```

## How It Works
1. **Starting a Review**: When inspecting a diff, clicking the `+` icon on any code line allows the reviewer to click **"Start a review"**. Comments remain private drafts until the reviewer submits the entire batch, preventing authors from receiving 20 individual email pings.
2. **Suggested Changes**: Reviewers can embed markdown suggestion blocks:
   ```markdown
   ```suggestion
   const port = process.env.PORT || 3000;
   ```
   ```
   The PR author can commit this change directly from the GitHub UI with one click.
3. **Formal Verdicts**:
   - **Approve**: Explicit sign-off. Clears branch protection review gates.
   - **Comment**: General feedback without formal approval or blocking status.
   - **Request Changes**: Formally blocks the PR from merging until the author addresses the objections and the reviewer re-evaluates.
4. **Resolving Conversations**: Threads can be marked "Resolved" once fixes are verified, ensuring all feedback is accounted for.

## Review Decision Matrix
| Verdict | Impact on Merge Button | Intended Scenario |
| :--- | :--- | :--- |
| **Approve** | Unblocks merge (satisfies ruleset) | Code meets quality, test, and design standards |
| **Comment** | No impact on merge blockers | Non-blocking questions, praise, or minor nitpicks |
| **Request Changes**| Strictly blocks merge | Security flaws, missing tests, broken architecture |

## Workflow Sequence
```mermaid
sequenceDiagram
    actor Author as PR Author
    participant GH as GitHub Diff
    actor Reviewer as Reviewer
    
    Reviewer->>GH: Inspects files & batches inline comments
    Reviewer->>GH: Submits review with "Request Changes"
    GH-->>Author: Sends batched notification
    Author->>GH: Replies to comments & pushes fix commit
    Author->>GH: Resolves conversation threads
    Author->>Reviewer: Clicks "Re-request review"
    Reviewer->>GH: Inspects new commit diff
    Reviewer->>GH: Submits review with "Approve"
```

## Realistic Example
During development of [[Stayly - Airbnb Clone]], a junior engineer opens a PR adding user authentication. The senior reviewer notices that passwords are being logged in debug mode. The reviewer creates a pending review, adds a Suggested Change removing the log, requests a unit test for password hashing, and submits with **Request Changes**. Once the author applies the fix, the reviewer approves the PR.

## Common Mistakes
- **Submitting Piecemeal Comments**: Posting single comments one by one instead of batching them inside a review session, overwhelming author inboxes.
- **Blocking on Subjective Nitpicks**: Using "Request Changes" for stylistic preferences that should be handled by automated linters (Prettier, ESLint).
- **Ignoring Review Threads**: Pushing fixes without responding to or resolving reviewer conversation comments.

## Git vs GitHub
- **Git**: Does not have a code review mechanism. Git only records commit history and diffs.
- **GitHub**: Provides an interactive browser review engine complete with batched sessions, inline diff comments, suggestion commits, and formal gating rules.

## Related Concepts
- [[Pull Requests]] — The container under review.
- [[CODEOWNERS & Review Policies]] — Automated review assignment.
- [[Branch Protection & Rulesets]] — Enforcing required approvals before merge.

## Practical Use
Standardizing engineering team reviews, mentoring teammates, catching regressions before production deployments, and verifying security best practices.

## One-Minute Revision
- Reviews can be batched into a single session to prevent notification spam.
- Three formal review verdicts exist: Approve, Comment, and Request Changes.
- "Request Changes" explicitly blocks a Pull Request from merging under protected branches.
- Suggested Changes (```` ```suggestion ````) allow authors to commit fixes with one click.
- Conversation threads should be marked "Resolved" as fixes are pushed.

## Official Reference
- [GitHub Docs: Reviewing Changes in Pull Requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews)
