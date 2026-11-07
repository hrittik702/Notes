---
title: GitHub Packages
type: concept
domain: github
status: active
tags:
  - github
  - github/packages
  - github/cicd
aliases:
  - Packages
  - GHCR
  - GitHub Container Registry
  - Package Registry
---

# GitHub Packages

## 1. What It Is
**GitHub Packages** is a cloud software artifact hosting service that integrates package management directly with GitHub repository governance, permissions, and CI/CD pipelines. It includes the **GitHub Container Registry (GHCR)** for OCI Docker containers as well as native registries for language ecosystems: **npm** (JavaScript), **Maven / Gradle** (Java), **NuGet** (.NET), and **RubyGems** (Ruby).

---

## 2. Mental Model
Think of GitHub Packages as an **in-house package warehouse sitting on the same campus as your source code**. Instead of managing separate external accounts and API tokens across Docker Hub, npmjs.com, and NuGet.org, your dependencies and containers inherit the exact same organizational teams, access policies, and audit logs as your GitHub source repositories.

```
Source Code: [github.com/my-org/auth-service]
                    │
                    ▼ (Actions Pipeline Build)
Package Registry:   [ghcr.io/my-org/auth-service:v1.2.0]
                    ├── Scoped to 'my-org'
                    ├── Role-based access matching repo permissions
                    └── Zero external credentials needed in CI
```

---

## 3. Architecture & Ecosystem Flow

```mermaid
flowchart TD
    subgraph CI ["GitHub Actions Runner"]
        Build["Docker Build / Package Compile"] --> Auth["Authenticate via ${{ secrets.GITHUB_TOKEN }}"]
        Auth --> Push["Push to Registry"]
    end

    subgraph GHCR ["GitHub Packages & GHCR"]
        Push --> Reg{"Target Registry"}
        Reg -->|Docker / OCI| OCI["ghcr.io (Container Registry)"]
        Reg -->|Node.js| NPM["npm.pkg.github.com"]
        Reg -->|Java| MAVEN["maven.pkg.github.com"]
        Reg -->|.NET| NUGET["nuget.pkg.github.com"]
    end

    subgraph Consumers ["Deployment & Client Consumption"]
        OCI --> K8s["Kubernetes Production Cluster"]
        NPM --> Devs["Internal Developer Dependencies"]
    end
```

---

## 4. Key Registries & Authentication

### 1. GitHub Container Registry (`ghcr.io`)
- Designed for standard OCI and Docker images.
- Hosted under `ghcr.io/OWNER/IMAGE_NAME`.
- Offers standalone package permissions (an image can be public even if its source repository is private).
- Fast, global CDN distribution integrated with GitHub's global edge.

### 2. Language-Specific Ecosystem Registries
All language registries require packages to be scoped to the repository owner:
- **npm**: `@my-org/shared-ui` pointing to registry `https://npm.pkg.github.com`.
- **NuGet**: Package sources registered to `https://nuget.pkg.github.com/my-org/index.json`.
- **Maven**: Maven settings configured with server ID matching GitHub credentials.

### Authentication via GitHub Actions
Within GitHub Actions workflows, publishing to GitHub Packages requires zero external secrets. Use the built-in `GITHUB_TOKEN`:
```yaml
jobs:
  publish-container:
    runs-on: ubuntu-latest
    permissions:
      packages: write
      contents: read
    steps:
      - uses: actions/checkout@v4
      - name: Log in to GHCR
        uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      - name: Build and Push
        uses: docker/build-push-action@v5
        with:
          push: true
          tags: ghcr.io/${{ github.repository }}:latest
```

---

## 5. Common Mistakes & Anti-Patterns

| Anti-Pattern | Consequence | Correct Pattern |
| :--- | :--- | :--- |
| **Using Personal Access Tokens in CI** | CI pipelines break when the author leaves the company or expires their PAT. | Always authenticate using the native `secrets.GITHUB_TOKEN` in GitHub Actions. |
| **Publishing Unscoped npm Packages** | GitHub npm registry rejects publishing unscoped packages. | Always prefix package names with organization scope: `@my-org/package-name`. |
| **Leaving Packages Public on Private Repos** | Proprietary internal container layers accidentally exposed to the internet. | Verify GHCR visibility settings match repository sensitivity requirements. |
| **No Container Retention / Pruning Policy** | Gigabytes of historical intermediate PR test images inflate billing. | Configure GitHub Packages automated retention policies to delete untagged PR containers. |

---

## 6. Git vs GitHub Separation

| Feature | Git Version Control | GitHub Packages |
| :--- | :--- | :--- |
| **Data Tracked** | Source code text, diffs, commits, branches. | Compiled binary containers (OCI layers), compressed tarballs, `.nupkg`. |
| **Storage Protocol** | Smart HTTP / Git wire protocol over SSH. | Docker Registry HTTP API V2, npm Registry API, OCI distribution spec. |
| **Performance** | Optimized for small, incremental text diffs. | Optimized for high-throughput binary blob distribution via edge CDN. |

---

## 7. Related Concepts & Cross-Links
- `[[GitHub Actions Architecture]]` — Building and pushing packages automatically.
- `[[GitHub Releases & Tags]]` — Comparing release assets with package registries.
- `[[GitHub Permissions & Access Control]]` — Managing read/write rights for packages and registries.

---

## 8. One-Minute Revision
- **GitHub Packages** hosts container images (GHCR) and language packages (npm, Maven, NuGet).
- Built-in authentication: Use `${{ secrets.GITHUB_TOKEN }}` with `permissions: packages: write` in CI.
- **GHCR** (`ghcr.io`) hosts Docker images with independent visibility controls.
- Language packages must always be scoped with the organization name (e.g. `@my-org/my-pkg`).
- Keeps package distribution within the same RBAC and audit boundary as source code.
