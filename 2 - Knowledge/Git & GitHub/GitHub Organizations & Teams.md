---
title: GitHub Organizations & Teams
type: concept
domain: github
status: active
tags:
  - github
  - github/governance
  - github/organizations
aliases:
  - Organizations
  - Teams
  - Enterprise Accounts
  - Team Sync
---

# GitHub Organizations & Teams

## 1. What It Is
**GitHub Organizations** are shared administrative accounts that optimize multi-developer collaboration, centralized billing, security policy enforcement, and repository management. **GitHub Teams** are functional groups of users created within an organization to mirror an engineering hierarchy, manage access permissions across repositories in bulk, and automate pull request review assignments.

---

## 2. Mental Model
Think of an **Organization** as a secure corporate campus, and **Teams** as specialized working departments within that campus. Instead of issuing keycards (repository permissions) to every individual employee for every room, access is granted to departments. If an engineer moves to the platform department, their team membership changes once, and all relevant repository permissions automatically cascade.

```
Enterprise Account (Parent Umbrella)
 └── Organization: Acme-Corp
      ├── Team: Engineering
      │    ├── Team: Frontend  ──► [Repo: web-app] (Write)
      │    └── Team: Backend   ──► [Repo: api-gateway] (Write)
      └── Team: Security       ──► [All Repos] (Security Manager / Triage)
```

---

## 3. Structural Hierarchy & Inheritance

```mermaid
flowchart TD
    Ent["Enterprise Account<br/>(Centralized Policies, Billing, SAML/SCIM SSO)"] --> Org1["Organization: core-systems"]
    Ent --> Org2["Organization: mobile-apps"]

    Org1 --> T_Parent["Team: Engineering (Parent)"]
    T_Parent --> T_Child1["Team: Platform / Infra"]
    T_Parent --> T_Child2["Team: API Services"]

    T_Child1 -->|Grants Admin| R1["Repo: kubernetes-infra"]
    T_Child2 -->|Grants Write| R2["Repo: auth-service"]
    T_Parent -->|Inherited Read| R1
    T_Parent -->|Inherited Read| R2

    subgraph Governance ["Policy & Review Automation"]
        PR_Assign["Auto-Assignment (Round Robin / Load Balancing)"]
        CODEOWNERS["Team Mention in CODEOWNERS (@org/platform)"]
    end
    T_Child1 -.-> Governance
```

---

## 4. Key Organizational Concepts

### Organizational Account Roles
- **Owner**: Full administrative control over the organization (billing, members, repository creation, security policies, and third-party app installations).
- **Member**: Standard non-administrative user within the organization. Inherits default repository permissions set at the org level.
- **Security Manager**: Specialized role granting org-wide read permissions to all repos and write access to security alerts (Secret Scanning, Dependabot, CodeQL) without granting full Owner privileges.
- **Billing Manager**: Financial admin capable of managing subscriptions, payment methods, and invoices without accessing source code.

### Team Structures & Nested Teams
- **Parent and Child Teams**: Child teams inherit permissions from parent teams. For instance, granting `Engineering` read access to a shared library automatically cascades to all nested child teams (`Frontend`, `Backend`, `Data`).
- **Team Visibility**:
  - `Visible`: Discoverable and mentionable (`@org/team-name`) by all organization members.
  - `Secret`: Hidden from non-members; useful for external contractors, stealth initiatives, or HR/legal operations.

### Team Review Assignment Algorithms
Teams assigned as code reviewers in `[[CODEOWNERS & Review Policies]]` or PRs can automatically route reviews to individual members:
1. **Round Robin**: Evenly alternates PR review assignments cyclically among team members based on recent assignments.
2. **Load Balance**: Assigns PRs to team members with the fewest open pending reviews, accounting for out-of-office status.

---

## 5. Standard Workflow: Setting Up Team Permissions

```bash
# Using GitHub CLI to manage teams and repos
# 1. Create a child team
gh api --method POST /orgs/my-org/teams   -f name="Backend Services"   -f privacy="closed"   -F parent_team_id=123456

# 2. Add repository access to the team
gh api --method PUT /orgs/my-org/teams/backend-services/repos/my-org/auth-api   -f permission="push"

# 3. Add a user to the team
gh api --method PUT /orgs/my-org/teams/backend-services/memberships/octocat   -f role="member"
```

---

## 6. Common Mistakes & Anti-Patterns

| Anti-Pattern | Consequence | Best Practice |
| :--- | :--- | :--- |
| **Direct User Repository Grants** | Permission drift; offboarding engineers leaves orphaned access across 50 repos. | Always grant repo permissions through **Teams**, never individual users. |
| **Proliferation of Org Owners** | High risk of accidental setting overrides, credential leakage, or billing mistakes. | Limit Org Owners to 2-3 trusted admins; delegate tasks using `Security Manager` or custom roles. |
| **Flat Team Sprawl** | 100 ungrouped teams; impossible to broadcast notifications or enforce baseline access. | Use **Nested Teams** (Parent -> Sub-teams) to leverage permission cascades. |
| **Manual User Offboarding** | Revoking GitHub accounts manually misses contractor leaks. | Connect corporate Identity Providers via **SAML SSO & SCIM** for automated provisioning. |

---

## 7. Git vs GitHub Separation

| Feature | Git CLI Engine | GitHub Organizations |
| :--- | :--- | :--- |
| **Access Control** | Git protocol has no inherent organization or team concept; relies on raw SSH keys or file permissions. | Enterprise RBAC, SAML SSO, nested teams, and security manager roles. |
| **Collaboration Scope** | Decentralized; repos communicate peer-to-peer via remote URLs. | Unified governance umbrella enforcing compliance across thousands of repositories. |
| **Notification Routing** | None. | Team `@mentions`, PR team assignments, and centralized notification digests. |

---

## 8. Related Concepts & Cross-Links
- `[[GitHub Permissions & Access Control]]` — Granular breakdown of the 5 repo permission tiers.
- `[[CODEOWNERS & Review Policies]]` — Assigning pull request review duties directly to teams.
- `[[Branch Protection & Rulesets]]` — Restricting push and merge permissions to specific teams.
- `[[GitHub Repository]]` — Repositories owned and governed by organizations.

---

## 9. One-Minute Revision
- **Organizations** centralize repository ownership, billing, compliance, and SSO for multiple developers.
- **Teams** group users together and map directly to repository permissions and `@mentions`.
- **Nested Teams** cascade permissions downward from parent teams to child teams.
- **Auto-Review Assignment** dynamically routes team reviews via Round-Robin or Load-Balancing.
- **Security Managers** get org-wide security visibility without full owner privileges.
