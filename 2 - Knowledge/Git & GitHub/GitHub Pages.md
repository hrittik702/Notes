---
title: GitHub Pages
type: concept
domain: github
status: active
tags:
  - github
  - github/pages
aliases:
  - Pages
  - Static Site Hosting
  - Custom Domains
---

# GitHub Pages

## 1. What It Is
**GitHub Pages** is a static web hosting service that serves HTML, CSS, JavaScript, and asset files directly from a GitHub repository. It is designed for hosting project documentation, developer portfolios, open-source landing pages, and interactive client-side web applications.

---

## 2. Mental Model
Think of GitHub Pages as an **instant, automated CDN web server attached directly to your repository**. Whenever new commits reach your designated deployment branch or an Actions deployment workflow finishes, GitHub deploys the built static files to a globally distributed Fastly CDN edge with automatic HTTPS certificates.

```
Repository Source ──► [Actions Build / Branch] ──► [GitHub Pages Engine] ──► [Fastly CDN Edge (HTTPS)]
                                                                                     │
                                                                           https://owner.github.io/repo/
```

---

## 3. Architecture & Deployment Sources

```mermaid
flowchart TD
    subgraph Sources ["Deployment Methods"]
        S1["Classic: Deploy from Branch<br/>(gh-pages branch or /docs folder)"]
        S2["Modern: GitHub Actions Workflow<br/>(actions/deploy-pages artifact)"]
    end

    subgraph Platform ["GitHub Pages Processing"]
        Engine["Pages Pipeline<br/>(Optional Jekyll build or raw static files)"]
        Domain["Domain Router<br/>(owner.github.io/repo or custom domain)"]
        SSL["Automated Let's Encrypt SSL Provisioning"]
    end

    subgraph CDN ["Global Delivery"]
        Fastly["Fastly Edge CDN (High-speed caching & HTTPS)"]
        User["Client Browser"]
    end

    S1 --> Engine
    S2 --> Engine
    Engine --> Domain
    Domain --> SSL
    SSL --> Fastly
    Fastly --> User
```

---

## 4. Modern Workflow: Deploying via GitHub Actions
Modern web frameworks (Astro, Next.js static export, Vite, Hugo) deploy directly to GitHub Pages using GitHub Actions without needing an intermediate `gh-pages` branch:

```yaml
name: Deploy Static Web App
on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: "pages"
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
      - run: npm ci
      - run: npm run build # Outputs to ./dist
      - uses: actions/upload-pages-artifact@v3
        with:
          path: ./dist

  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

---

## 5. Custom Domains & HTTPS Architecture
1. **Repository Settings**: Add your domain (e.g. `docs.example.com`). GitHub commits a `CNAME` file to the root of your deployment.
2. **DNS Configuration**:
   - For subdomains (`docs.example.com`): Create a `CNAME` DNS record pointing to `<owner>.github.io`.
   - For apex domains (`example.com`): Configure `A` records pointing to GitHub's official IP addresses (`185.199.108.153`, etc.) and set up `_github-pages-challenge` TXT records for ownership verification.
3. **Enforce HTTPS**: GitHub automatically issues and renews a TLS certificate via Let's Encrypt. Checking "Enforce HTTPS" redirects all unencrypted HTTP requests.

---

## 6. Constraints & Boundaries

| Parameter | Limit / Policy |
| :--- | :--- |
| **Site Type** | **Static files only**. No server-side runtime (Node.js backend, Python, PHP, or databases). |
| **Bandwidth Limit** | Soft limit of 100 GB per month. |
| **Storage Limit** | Recommended published site size under 1 GB. |
| **Build Timeout** | Actions workflows subject to standard runner limits (up to 6 hours, typically 2-5 minutes). |
| **Usage Policy** | Commercial e-commerce transactions and cryptocurrency operations are prohibited. |

---

## 7. Common Mistakes & Anti-Patterns

| Anti-Pattern | Consequence | Best Practice |
| :--- | :--- | :--- |
| **Committing Build Output to `main`** | Source code history cluttered with minified JS and CSS bundles. | Use **GitHub Actions artifact deployment** (`actions/deploy-pages`) or isolated `gh-pages` branch. |
| **Absolute URL Path Errors** | Assets fail to load with 404 because path is `/bundle.js` instead of `/repo-name/bundle.js`. | Configure framework `base` path (e.g., `base: '/my-repo/'` in `vite.config.js`). |
| **Unverified Custom Domains** | Domain takeover risks if repository is renamed or deleted. | Use GitHub's **Custom Domain Verification** TXT record before pointing DNS. |
| **Jekyll Processing Static SPAs** | Folders starting with an underscore (`_next`, `_astro`) are ignored by Jekyll, breaking routes. | Place an empty `.nojekyll` file in root or switch source to GitHub Actions. |

---

## 8. Related Concepts & Cross-Links
- `[[GitHub Actions Architecture]]` — Building and deploying modern static sites to Pages.
- `[[GitHub Repository]]` — Base repository settings and custom domain configurations.
- `[[Repository Anatomy & Special Files]]` — Purpose of `.nojekyll` and `CNAME` files.

---

## 9. One-Minute Revision
- **GitHub Pages** delivers static websites directly from repositories via Fastly CDN.
- Modern deployment uses **GitHub Actions** (`actions/deploy-pages`) directly from build artifacts.
- Supports **Custom Domains** with automated Let's Encrypt SSL certificates.
- Add an empty `.nojekyll` file if your build generates directories with leading underscores (like Vite/Astro/Next).
- Static assets only; no backend servers or databases.
