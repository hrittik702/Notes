---
title: CODEOWNERS & Review Policies
type: concept
domain: github
topic: codeowners-policies
status: active
tags:
  - github
  - github/code-review
  - github/governance
---

# CODEOWNERS & Review Policies

## What It Is
`CODEOWNERS` is a specialized configuration file that defines which individuals or engineering teams own specific directories, files, or extensions within a repository. When a Pull Request modifies files covered by the `CODEOWNERS` file, GitHub automatically assigns the designated owners as review requests. It exists to guarantee that domain experts review changes to critical systems without relying on manual tagging.

## Mental Model
Think of `CODEOWNERS` as the **automated routing switchboard of a hospital**. When a patient arrives with a cardiac issue (a PR touching `/billing/`), the switchboard automatically pages the cardiology department (`@org/finance-team`), ensuring that only qualified specialists evaluate and sign off on that specific domain.

## Architecture / Diagram
```mermaid
flowchart TD
    PR["Pull Request Touches Files"]
    PR --> FileA["src/api/auth.js"]
    PR --> FileB["infra/terraform/db.tf"]
    
    RuleFile[".github/CODEOWNERS"]
    RuleFile --> Rule1["src/api/*  ──>  @org/backend-team"]
    RuleFile --> Rule2["infra/**    ──>  @org/devops-team"]
    
    FileA -.->|Matches Rule 1| Auto1["Assign Review: @org/backend-team"]
    FileB -.->|Matches Rule 2| Auto2["Assign Review: @org/devops-team"]
    
    Auto1 --> Gate["Branch Ruleset: Require Code Owner Approval"]
    Auto2 --> Gate
    Gate --> Merge["Merge Unlocked"]
```

## How It Works
GitHub searches for a `CODEOWNERS` file in three locations (evaluating precedence in this order):
1. `.github/CODEOWNERS` (Recommended convention)
2. Repository root: `CODEOWNERS`
3. `docs/CODEOWNERS`

### Syntax Rules
The syntax mirrors `.gitignore` pattern matching:
- **Last Matching Pattern Wins**: Rules are evaluated top-to-bottom; later rules override earlier rules for overlapping paths.
- **Owners**: Can be a `@username`, an organization `@org/team-name`, or an email address associated with a GitHub account.
- **Wildcards**: `*` matches within a single directory; `/**` matches recursively across all nested subdirectories.

### Example Configuration
```text
# Default fallback owner for everything in repository
*                   @org/core-maintainers

# JavaScript frontend files owned by frontend team
*.js                @org/frontend-team
/src/components/    @org/frontend-team

# Backend API owned by backend leads
/src/api/           @backend-lead @org/api-team

# Infrastructure code strictly requires DevOps review
/infra/             @org/devops-team
```

## Review Policy Enforcement
When paired with **Branch Protection or Repository Rulesets**, `CODEOWNERS` becomes an enforced compliance gate:
- Setting **"Require review from Code Owners"** prevents a PR from merging—even if other engineers approved it—until an assigned Code Owner explicitly signs off.

## Key Components
| Component | Function | Significance |
| :--- | :--- | :--- |
| **Path Pattern** | Target file, extension, or directory glob | Determines scope of ownership |
| **Owner Identifier**| `@user` or `@org/team` | Designates assigned reviewers |
| **Location** | `.github/CODEOWNERS` | Required location for GitHub parser |
| **Ruleset Gate** | "Require review from Code Owners" | Upgrades recommendation to blocking requirement |

## Realistic Example
In [[Stayly - Airbnb Clone]], payments and user credentials represent high-risk attack surfaces. The team configures `.github/CODEOWNERS`:
```text
/models/User.js         @security-lead
/controllers/checkout/  @org/billing-team
```
Any PR modifying database models or payment workflows automatically assigns `@security-lead`. Branch protection forbids merging until `@security-lead` grants approval.

## Common Mistakes
- **Putting Teams Without Write Access**: Assigning `@org/team-name` when that team only has Read permissions (teams must have Write access to be valid code owners).
- **Misunderstanding Precedence**: Writing a broad rule at the bottom of the file that accidentally overrides specific directory rules above it.
- **Syntax Errors with Spaces**: Writing unescaped spaces in paths (`/my folder/` instead of `/my\ folder/`).

## Git vs GitHub
- **Git**: Does not recognize `CODEOWNERS` (treats it as plain text).
- **GitHub**: Natively parses `CODEOWNERS` on every commit push and Pull Request event to automate reviewer assignment and enforce merge gating rules.

## Related Concepts
- [[Pull Request Reviews]] — Conducting code reviews once assigned.
- [[Branch Protection & Rulesets]] — Enforcing code owner approvals as mandatory merge blocks.
- [[GitHub Organizations & Teams]] — Structuring team handles referenced in `CODEOWNERS`.

## Practical Use
Monorepos with multiple engineering squads, regulatory compliance (SOC2 / PCI-DSS) requiring security team sign-off, and open-source projects routing domain reviews automatically.

## One-Minute Revision
- `CODEOWNERS` automatically assigns PR reviewers based on changed file paths.
- Store the file at `.github/CODEOWNERS`.
- Rules evaluate top-to-bottom: later matching rules override earlier ones.
- Owners can be individual `@usernames` or organization `@org/teams`.
- Branch protection rules can make Code Owner approvals strictly mandatory for merge.

## Official Reference
- [GitHub Docs: About Code Owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)
