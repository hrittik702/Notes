---
title: GitHub Permissions & Access Control
type: concept
domain: github
status: active
tags:
  - github
  - github/governance
  - github/security
aliases:
  - Permissions
  - Access Control
  - Repository Roles
  - Custom Roles
  - Outside Collaborators
---

# GitHub Permissions & Access Control

## 1. What It Is
**GitHub Permissions & Access Control** is the role-based access control (RBAC) system that governs user, team, and automation capabilities across repositories and organizations. GitHub provides five standard repository permission levels: **Read**, **Triage**, **Write**, **Maintain**, and **Admin**, supplemented by **Custom Repository Roles** in GitHub Enterprise.

---

## 2. Mental Model
Think of repository permissions as **concentric security rings** of capability:
- **Read**: The museum visitor (can view artifacts and take notes).
- **Triage**: The hall usher (can categorize inquiries, label issues, and manage queues without touching artifacts).
- **Write**: The artisan (can contribute code, create branches, and push commits).
- **Maintain**: The workshop manager (can merge approved contributions, lock conversations, and manage issue workflows without touching billing or destructive settings).
- **Admin**: The vault superintendent (can change branch rules, delete the repository, modify webhooks, and add members).

---

## 3. Visual Role Hierarchy & Capability Matrix

```mermaid
flowchart TD
    subgraph Rings ["Concentric Permission Rings"]
        R_Admin["ADMIN<br/>(Delete repo, configure rulesets, manage access & webhooks)"]
        R_Maint["MAINTAIN<br/>(Merge PRs, manage releases, lock issues, branch settings)"]
        R_Write["WRITE<br/>(Push to branches, create releases, edit wiki)"]
        R_Triage["TRIAGE<br/>(Apply labels, close/reopen issues & PRs, assign milestones)"]
        R_Read["READ<br/>(Clone, pull, view code, open issues & PRs)"]
    end

    R_Read --> R_Triage
    R_Triage --> R_Write
    R_Write --> R_Maint
    R_Maint --> R_Admin
```

---

## 4. The 5 Repository Roles Detailed

| Capability | Read | Triage | Write | Maintain | Admin |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Clone / Fetch / View Code** | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| **Open Issues & Pull Requests** | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| **Apply / Edit Labels & Milestones** | :x: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| **Close / Reopen Issues & PRs** | :x: | :white_check_mark: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| **Push Commits to Non-Protected Branches** | :x: | :x: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| **Create & Edit Releases / Tags** | :x: | :x: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| **Merge Pull Requests (Subject to Rulesets)** | :x: | :x: | :white_check_mark: | :white_check_mark: | :white_check_mark: |
| **Manage Issue Templates & Actions Secrets** | :x: | :x: | :x: | :white_check_mark: | :white_check_mark: |
| **Configure Branch Protection & Rulesets** | :x: | :x: | :x: | :x: | :white_check_mark: |
| **Manage Repo Visibility & Deletion** | :x: | :x: | :x: | :x: | :white_check_mark: |
| **Manage Webhooks, Deploy Keys & Access** | :x: | :x: | :x: | :x: | :white_check_mark: |

---

## 5. Outside Collaborators vs Organization Members

```mermaid
graph LR
    User[Developer] --> IsInOrg{Organization Member?}
    IsInOrg -->|Yes| OrgMember[Org Member: Inherits Base Perms, visible across directory]
    IsInOrg -->|No| External[Outside Collaborator: Explicitly invited to 1 repo only]

    External --> Security[Cannot access internal repos, no team visibility]
```

- **Organization Members**:
  - Part of the central enterprise directory.
  - Inherit the organization's "Base Permission" (typically `Read` or `None`).
  - Can be added to nested teams.
- **Outside Collaborators**:
  - Granted access to individual repositories explicitly (e.g., third-party auditors, contract developers).
  - Do not have access to organization-wide internal repositories or internal discussion boards.
  - Organization admins can enforce 2FA and restrict outside collaborator invites.

---

## 6. Custom Repository Roles (Enterprise)
For organizations on GitHub Enterprise Cloud or Server, standard roles can be insufficient. Custom roles allow the principle of least privilege:
- **Contractor Release Manager**: `Read` access + ability to publish GitHub Releases without `Write` access to source code.
- **CI/CD Integrator**: `Read` access + ability to manage repository secrets and webhooks without granting `Admin`.
- **Compliance Reviewer**: Ability to view audit logs and security advisories without read access to private code.

---

## 7. Common Mistakes & Anti-Patterns

| Anti-Pattern | Consequence | Principle-of-Least-Privilege Fix |
| :--- | :--- | :--- |
| **Granting Write to Issue Triagers** | Triagers accidentally push experimental branches or trigger unauthorized CI runs. | Grant the **Triage** role (manages labels and issues without push rights). |
| **Granting Admin for Settings Tweaks** | Developers can delete repos or dismantle security rulesets. | Use **Maintain** role or create an Enterprise **Custom Role**. |
| **Leaving Default Base Permission as Write** | Every new hire can immediately push to every production repository. | Set Organization Base Permission to **None** or **Read**; grant Write via explicit teams. |
| **Unmonitored Outside Collaborators** | Terminated contractors retain access indefinitely. | Require Org Owner approval for outside collaborators; audit access quarterly. |

---

## 8. Git vs GitHub Separation

| Operation | Local Git Protocol | GitHub Access Layer |
| :--- | :--- | :--- |
| **Authentication** | Validates cryptographic key pair (SSH) or HTTP token string. | Validates user identity, SAML session, enterprise IP allowlist, and 2FA status. |
| **Authorization** | Binary: either the server accepts the push ref or rejects it. | Multi-tier: evaluates 5 repo roles, rulesets, CODEOWNERS approvals, and environment protections. |

---

## 9. Related Concepts & Cross-Links
- `[[GitHub Organizations & Teams]]` — Grouping users to inherit permissions cleanly.
- `[[Branch Protection & Rulesets]]` — Restricting push and merge rights even for users with Write role.
- `[[CODEOWNERS & Review Policies]]` — Requiring domain expert approvals before merging.
- `[[GitHub Repository]]` — Repository ownership and settings boundaries.

---

## 10. One-Minute Revision
- **5 Standard Roles**: Read (view), Triage (labels/issues), Write (push code), Maintain (manage workflows/merges), Admin (full control).
- **Triage Role** allows non-coders and project managers to manage tickets without push rights.
- **Maintain Role** manages issues, PRs, and releases without exposing destructive repository settings.
- **Outside Collaborators** are restricted to specific repos and isolated from organization directory.
- Always apply **Least Privilege**: keep Organization Base Permission at `Read` or `None`.
