---
title: GitHub Actions Architecture
type: concept
domain: github
status: active
tags:
  - github
  - github/actions
  - github/cicd
aliases:
  - GitHub Actions
  - Actions Architecture
  - CI/CD Workflows
  - Runners
  - Workflow Syntax
---

# GitHub Actions Architecture

## 1. What It Is
**GitHub Actions** is GitHub's event-driven workflow automation and continuous integration / continuous deployment (CI/CD) platform. It allows engineers to automatically build, test, package, release, and deploy applications, as well as automate repository operations (issue labeling, PR triage, and scheduled maintenance), triggered by any GitHub repository event.

---

## 2. Mental Model: The 5-Tier Execution Model
GitHub Actions operates on an exact five-tier execution hierarchy:

$$	ext{Event} \longrightarrow 	ext{Workflow} \longrightarrow 	ext{Job} \longrightarrow 	ext{Runner} \longrightarrow 	ext{Step}$$

1. **Event**: The catalyst that fires (e.g., `push`, `pull_request`, cron `schedule`, or manual `workflow_dispatch`).
2. **Workflow**: The top-level YAML configuration file located in `.github/workflows/`.
3. **Job**: An isolated set of steps executed inside an individual compute environment. Jobs run **in parallel** by default unless chained with `needs:`.
4. **Runner**: The dedicated virtual machine or container executing the job (GitHub-hosted Linux/macOS/Windows or Self-hosted).
5. **Step**: An individual operational task within a job. Runs sequentially as either a shell command (`run:`) or a reusable action (`uses:`).

---

## 3. Structural & Architectural Diagram

```mermaid
flowchart TD
    subgraph Triggers ["1. Events (Triggers)"]
        E1["push: branches: [main]"]
        E2["pull_request: [opened, synchronize]"]
        E3["schedule: cron: '0 0 * * *'"]
        E4["workflow_dispatch (Manual)"]
    end

    subgraph Workflow ["2. Workflow (.github/workflows/ci.yml)"]
        direction TB

        subgraph JobA ["3. Job: Lint & Typecheck (Runner: ubuntu-latest)"]
            S1["Step 1: actions/checkout@v4"]
            S2["Step 2: actions/setup-node@v4"]
            S3["Step 3: npm run lint"]
        end

        subgraph JobB ["3. Job: Test Suite (Runner: ubuntu-latest)"]
            S4["Step 1: actions/checkout@v4"]
            S5["Step 2: npm test"]
        end

        subgraph JobC ["3. Job: Build & Deploy (Runner: ubuntu-latest)"]
            S6["Step 1: Download Artifacts"]
            S7["Step 2: Deploy to Production"]
        end
    end

    Triggers --> Workflow
    JobA -.->|needs: lint| JobB
    JobB -.->|needs: test| JobC
```

---

## 4. Key Execution Primitives

### Job Coordination via `needs:` (DAG Pipeline)
By default, all jobs in a workflow execute concurrently. Specifying `needs:` establishes a Directed Acyclic Graph (DAG) dependency:
```yaml
jobs:
  lint:
    runs-on: ubuntu-latest
    steps: ...
  test:
    needs: lint
    runs-on: ubuntu-latest
    steps: ...
  deploy:
    needs: [lint, test]
    runs-on: ubuntu-latest
    steps: ...
```

### Matrix Builds (`strategy.matrix`)
Run a single job across multiple operating systems, language versions, or database engines simultaneously:
```yaml
jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, macos-latest, windows-latest]
        node-version: [18.x, 20.x, 22.x]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: ${{ matrix.node-version }}
      - run: npm test
```

### State Sharing: Cache vs Artifacts
Because each job runs on a fresh, isolated virtual machine, state does not persist across jobs or workflow runs automatically:
- **`actions/cache`**: Optimizes build performance by saving and restoring external dependencies (e.g., `~/.npm`, `~/.cache/pip`, Go module caches). Restored only if the cache key matches.
- **`actions/upload-artifact` & `actions/download-artifact`**: Passes build outputs (e.g., compiled binaries, test coverage reports, Docker images) between jobs within the same workflow run or preserves them for 90 days.

---

## 5. Action Types (Reusable Components)
Steps using `uses:` invoke one of three action types:
1. **JavaScript Actions**: Pure Node.js packages executed directly on the runner host. Fastest startup time, multi-platform.
2. **Docker Container Actions**: Run inside a bespoke Docker container. Guarantees 100% environment reproducibility, but limited to Linux runners.
3. **Composite Actions**: Workflows packaged as actions that combine multiple `run:` shell steps and other `uses:` actions into a single reusable unit without compilation.

---

## 6. Common Mistakes & Anti-Patterns

| Anti-Pattern | Consequence | Correct Architecture |
| :--- | :--- | :--- |
| **Monolithic Single-Job Workflow** | If lint fails after 20 minutes of tests, developer feedback is delayed; no parallelism. | Break workflows into parallel jobs (`lint`, `test`, `build`) coordinated via `needs:`. |
| **Re-installing Dependencies in Every Job** | Massive CI billable minute consumption and slow pipeline execution. | Use `actions/setup-*` built-in caching (e.g. `cache: 'npm'`) or `actions/cache`. |
| **Assuming Persistent Disk Between Jobs** | Step in `Job 2` cannot find file created in `Job 1` because they run on different VMs. | Use `actions/upload-artifact` in Job 1 and `actions/download-artifact` in Job 2. |
| **Unconstrained Concurrency on PR Updates** | Rapid pushes queue 10 redundant workflow runs, consuming all runner slots. | Use `concurrency: group: ${{ github.ref }}, cancel-in-progress: true`. |

---

## 7. Git vs GitHub Separation

| Dimension | Git VCS Engine | GitHub Actions Automation |
| :--- | :--- | :--- |
| **Execution Trigger** | Local git hooks (`pre-commit`, `post-commit`) executed on client laptop. | Cloud event broker listening to remote webhooks, pushes, and PR actions. |
| **Compute Environment** | Local workstation shell. | Ephemeral cloud VMs (Azure hypervisors) spun up on demand and destroyed after job completion. |
| **Artifact Storage** | Git only stores Git object database (commits, trees, blobs). | Cloud storage endpoints hosting compiled binaries, test reports, and runner logs. |

---

## 8. Related Concepts & Cross-Links
- `[[GitHub Actions Security]]` — Hardening permissions, secret hygiene, and OIDC auth.
- `[[Branch Protection & Rulesets]]` — Requiring GitHub Actions workflow jobs as status checks before merge.
- `[[GitHub Releases & Tags]]` — Automated binary compilation and packaging via Actions.
- `[[GitHub Packages]]` — Publishing container images and npm packages from Actions runners.

---

## 9. One-Minute Revision
- **Execution Hierarchy**: Event -> Workflow -> Job -> Runner -> Step.
- **Jobs run in parallel** by default; use `needs:` to construct sequential DAG pipelines.
- **Matrix Builds** test multiple OS and language versions concurrently.
- **Cache** speeds up dependency downloads; **Artifacts** pass compiled assets between jobs.
- Use `concurrency` cancellation to kill obsolete CI runs when developers push new commits.
