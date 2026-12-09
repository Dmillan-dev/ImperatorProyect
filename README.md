# IMPERATOR

### Operational decisions, backed by evidence.

**Understand why a change was proposed, who approved it and what value it delivered.** IMPERATOR connects operational facts, deterministic recommendations, human review and a persistent Decision Ledger.

[![Java CI](https://github.com/Dmillan-dev/ImperatorProyect/actions/workflows/java-ci.yml/badge.svg)](https://github.com/Dmillan-dev/ImperatorProyect/actions/workflows/java-ci.yml)
[![Security](https://github.com/Dmillan-dev/ImperatorProyect/actions/workflows/security.yml/badge.svg)](https://github.com/Dmillan-dev/ImperatorProyect/actions/workflows/security.yml)

**[Operate locally](docs/operations/README.md) Â· [Two-page guide](docs/operations/IMPERATOR_Guia_operativa_AWS.pdf) Â· [Memory and defence](docs/tfg/A_S4_LOCAL_DEFENSE.md) Â· [Current status](docs/project/PROJECT_STATUS.md)**

> Local academic MVP with synthetic data. Java 21/Spring Boot, Next.js and PostgreSQL. AWS preparation is offline; no cloud deployment is authorized.

**Current security revalidation: NO-GO.** CI identified two fixable High Debian CVEs on 9 December; the affected package versions also exist in the retained Bookworm images. Historical cached PASS/R-20 does not clear these findings. [Evidence, proposed minimal patch and readiness](docs/operations/aws-readiness.json). The owner-authorized glibc/util-linux patch is applied to the candidate; final artifact validation and risk disposition remain pending.

## Why it is useful

| User | Result |
| --- | --- |
| Engineering | Inspect a recommendation, its evidence and assumptions; record implementation. |
| Finance | Compare expected recovery with the validated simulated outcome. |
| Decision owner | Approve, reject or defer with an assigned actor and a recorded reason. |
| Audit | Reconstruct the evidence, responsible actors and ordered decision history. |

```mermaid
flowchart LR
    E[Evidence] --> R[Deterministic recommendation]
    R --> H[Human review]
    H --> I[Implementation]
    I --> V[Validated value]
    H -.-> L[(Decision Ledger)]
    I -.-> L
    V -.-> L
```

Application code calculates recommendations and amounts. People retain approval authority. Server-side JWT/RBAC enforces four roles: ADMIN, PLATFORM_ENGINEER, FINANCE and AUDITOR. The application database role can append governance facts, but cannot update or delete Ledger history. Optional AI explains a persisted result; it cannot approve or execute a change.

## One concrete case

**DRC-AOA-001:** optimize the cost of an AI onboarding assistant. Thirty synthetic records support a lower-cost model for routine requests and a capable fallback.

| Estimated annual recovery | Validated simulated recovery | Variance |
| ---: | ---: | ---: |
| EUR19,440 | EUR18,960 | -EUR480 |

These are fixture results, not measured customer savings. [Historical local demonstration](docs/tfg/evidence/2026-10-14-a-s4-runtime/README.md).

![Decision Review Workspace](docs/tfg/evidence/2026-10-14-a-s4-runtime/capture/01-deterministic-recommendation.png)

## Start here

From the clean delivery checkout:

```powershell
.\scripts\imperator.ps1 -Mode Status
.\scripts\imperator.ps1 -Mode Offline
```

The first command checks local artifacts and the owner decision. The second scans the exact images with cached Trivy databases and runs Terraform validation/mock tests with no AWS credentials, remote backend or downloads. To rehearse the real local API/UI, follow the [single operating guide](docs/operations/README.md); the command refuses to start without valid R-20 approval.

## Current stage - 9 December 2026

- **Local version certified:** main `7cfc02e`, real API/UI rehearsal, four roles, Flyway V1-V3, append-only permissions, persistence and recovery PASS. [Exact version and artifacts](docs/operations/local-certification.json).
- **Repository publication:** #102 merged as `f04eab2`, with 10 successful main checks. The certified functional source remains `7cfc02e`; its evidence and accepted image identities are preserved.
- Four retained image identities: **0 fixable H/C and 0 secrets**, with stored 7 December databases. Residuals remain visible: 35 H/C CVEs / 40 conservative, including native-runtime and Medium limitations.
- **R-20 explicitly accepted until 15 December 2026 00:00 Europe/Madrid**, local/synthetic only; no automatic renewal or transfer. R-23 remains open with independently approved disposition.
- **A-S3 COMPLETE for that frozen version; A-S4 PENDING; TFG-A IN PROGRESS.** The human English rehearsal, narrated recording and academic review remain. AWS deployment requires separate readiness and authorization.
- **AWS preparation:** supported Fargate temporary volumes, optional providers off and separately reviewed saved plans are prepared locally. [Pilot prerequisites, costs and execution sequence](docs/runbooks/aws-pilot-deployment.md). Deployment remains **NO-GO** pending identity, IAM review, networking, current artifact certification and explicit approvals.

## Public repository safety

Private environment files, credentials, Terraform state/JSON variables/plans and database backups are excluded from Git and Docker build contexts. The publication audit checks tracked files and history, the four exact local images and removal of temporary runtime secrets. [.gitignore and security audit](docs/operations/publication-security-audit.json).

Curated synthetic evidence is deliberately public. `.gitignore` does not remove tracked files; review the staged diff and secret-scan results before publishing. The frozen A-S3 record remains unchanged; A-S4 human work is still pending.

## Architecture and AWS direction

Local: Next.js workspace, Java 21/Spring Boot modular monolith with hexagonal boundaries, PostgreSQL/JDBC/FlywayV1-V3, hardened Docker runtime.

AWS target: HTTPS ALB â†’ private ECS/Fargate tasks for frontend/backend â†’ private RDS PostgreSQL. ECR, Secrets Manager, CloudWatch and IAM/OIDC support delivery and operations. Readiness still requires IAM/approved-plan/identity/cost review. An API Gateway/Lambda/DynamoDB rewrite is not needed to finish this MVP.

## Project map

`backend-java/` application Â· `frontend/` workspace Â· `database/` SQL Â· `src/test/` active tests Â· `infra/docker/` local runtime Â· `infra/aws/` future cloud Â· `scripts/` operations.

[Backend](backend-java/README.md) Â· [Frontend](frontend/README.md) Â· [Architecture](docs/tfg/05_ARCHITECTURE.md) Â· [Requirements/traceability](docs/tfg/03_TRACEABILITY_MATRIX.md). Historical reports remain in `docs/tfg/evidence/`; generated `build/` and `output/` are local and ignored.
