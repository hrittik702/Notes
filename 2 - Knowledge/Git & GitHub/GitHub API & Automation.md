---
title: GitHub API & Automation
type: concept
domain: github
status: active
tags:
  - github
  - github/api
  - github/automation
aliases:
  - GitHub API
  - REST API
  - GraphQL API
  - Webhooks
  - GitHub Apps
  - Personal Access Tokens
---

# GitHub API & Automation

## 1. What It Is
The **GitHub API & Automation** platform provides programmatic interfaces, webhook notification streams, and identity frameworks that enable developers to build custom internal developer platforms, automated bots, CI/CD integrations, and enterprise compliance tools. It encompasses the **REST API (v3)**, the **GraphQL API (v4)**, **Webhooks**, and authentication identities (**GitHub Apps**, **OAuth Apps**, and **Personal Access Tokens**).

---

## 2. Mental Model
Think of the API platform as the **nervous system and circulatory system of GitHub**:
- **Webhooks (Nerves / Event Listeners)**: Push reactive notifications outward when events occur (e.g., "A PR was opened!", "A commit was pushed!").
- **REST & GraphQL APIs (Hands / Actuators)**: Pull data or execute remote actions (e.g., "Post a review comment", "Merge this branch", "Block this deployment").
- **GitHub Apps (Identity / Keycards)**: Distinct service accounts that grant fine-grained permissions without relying on human employee credentials.

---

## 3. Automation Architecture & Webhook Flow

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer
    participant GH as GitHub Platform
    participant Hook as Webhook Endpoint (Your Server / AWS Lambda)
    participant App as GitHub App Bot Engine

    Dev->>GH: Opens Pull Request #55
    GH->>Hook: POST /webhook (Payload + X-Hub-Signature-256)
    Hook->>Hook: Verify HMAC-SHA256 signature
    Hook->>App: Process PR payload
    App->>GH: Authenticate as GitHub App (Short-lived JWT -> Installation Token)
    App->>GH: POST /repos/org/repo/issues/55/comments ("Linting passed ✅")
    GH-->>Dev: Bot comment renders on PR
```

---

## 4. REST API (v3) vs GraphQL API (v4)

| Dimension | REST API (v3) | GraphQL API (v4) |
| :--- | :--- | :--- |
| **Endpoint Architecture** | Hundreds of resource endpoints (`/repos/:owner/:repo/pulls`). | Single unified endpoint (`https://api.github.com/graphql`). |
| **Over/Under-fetching** | High. Fetches full JSON blobs even if only 1 field is needed. | Zero. Request precisely the fields required. |
| **Nested Data Retrieval** | Requires N+1 HTTP calls (e.g. repo -> PR -> commits -> reviews). | Single query retrieves deep nested relationships in one roundtrip. |
| **Rate Limit Model** | 5,000 requests per hour (per user/app). | Point-based calculation based on query complexity (5,000 points/hr). |
| **Best Used For** | Binary downloads, raw diffs, simple CRUD scripts. | High-scale dashboards, complex cross-repo queries, modern SPAs. |

---

## 5. Webhooks Architecture & Cryptographic Verification
Webhooks deliver real-time JSON payloads whenever repository events fire.
- **Payload Verification**: GitHub signs every webhook payload using a shared secret via an HMAC-SHA256 hash passed in the `X-Hub-Signature-256` header.
- **Verification Rule**: Never process a webhook without verifying the signature against your raw request body:
  ```python
  import hmac, hashlib

  def verify_signature(payload_body, secret_token, signature_header):
      expected = "sha256=" + hmac.new(
          secret_token.encode(), payload_body, hashlib.sha256
      ).hexdigest()
      return hmac.compare_digest(expected, signature_header)
  ```

---

## 6. Authentication Identity Comparison

| Identity Type | Scope Granularity | Token Lifespan | Rate Limit | Best Suited For |
| :--- | :--- | :--- | :--- | :--- |
| **Classic PAT** | Broad, coarse-grained (`repo`, `admin:org`). | Static until revoked or expired. | 5,000 req/hr | Legacy scripts (Avoid for production). |
| **Fine-Grained PAT** | Highly granular (specific repos + specific permissions). | Enforced expiration (max 1 year). | 5,000 req/hr | Personal developer scripts on personal workstations. |
| **OAuth App** | Acts on behalf of a human user; inherits all user permissions. | Static or refreshable. | 5,000 req/hr | User-facing desktop/web integrations (e.g. IDE plugins). |
| **GitHub App** | **First-class independent bot identity**; granular repo permissions. | Short-lived installation tokens (1 hour). | Up to **15,000 req/hr** (scales with org size). | **Production enterprise bots, CI integrations, and automations.** |

---

## 7. Common Mistakes & Anti-Patterns

| Anti-Pattern | Consequence | Correct Architecture |
| :--- | :--- | :--- |
| **Using Personal PATs for Production Bots** | Bot dies when employee leaves company; token possesses excessive personal permissions. | Deploy a dedicated **GitHub App** with scoped installation permissions. |
| **Skipping Webhook Signature Validation** | Attackers forge POST requests to your webhook receiver, triggering malicious actions. | Validate `X-Hub-Signature-256` using constant-time `hmac.compare_digest`. |
| **N+1 REST Queries in Loops** | Exhausts the 5,000/hr REST rate limit within minutes on large repositories. | Consolidate into a single **GraphQL** query. |
| **Synchronous Long Processing in Webhooks** | GitHub times out webhook deliveries after 10 seconds. | Acknowledge webhook immediately (`HTTP 202 Accepted`) and process job on async background queue. |

---

## 8. Related Concepts & Cross-Links
- `[[GitHub CLI]]` — Using `gh api` to run REST and GraphQL operations.
- `[[GitHub Actions Architecture]]` — Workflow execution triggered by repository events.
- `[[GitHub Permissions & Access Control]]` — Scoping permissions for tokens and GitHub Apps.

---

## 9. One-Minute Revision
- Use **GraphQL API** to avoid N+1 queries and fetch deeply nested data in one request.
- Use **REST API** for straightforward CRUD scripts and asset downloads.
- Always verify webhook payloads using `X-Hub-Signature-256` and HMAC SHA256.
- Build production automations using **GitHub Apps**, not personal user PATs.
- GitHub Apps provide independent bot identities, granular permissions, and higher rate limits (up to 15,000 req/hr).
