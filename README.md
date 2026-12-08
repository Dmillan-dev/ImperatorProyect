# IMPERATOR

### Operational decisions, backed by evidence.

**Understand why a change was proposed, who approved it and what value it delivered.** IMPERATOR connects operational facts, deterministic recommendations, human review and a persistent Decision Ledger.

[![Java CI](https://github.com/Dmillan-dev/ImperatorProyect/actions/workflows/java-ci.yml/badge.svg)](https://github.com/Dmillan-dev/ImperatorProyect/actions/workflows/java-ci.yml)
[![Security](https://github.com/Dmillan-dev/ImperatorProyect/actions/workflows/security.yml/badge.svg)](https://github.com/Dmillan-dev/ImperatorProyect/actions/workflows/security.yml)

**[Operate locally](docs/operations/README.md) · [Two-page guide](docs/operations/IMPERATOR_Guia_operativa_AWS.pdf) · [Current status](docs/project/PROJECT_STATUS.md)**

> Local academic MVP with synthetic data. Java 21/Spring Boot, Next.js and PostgreSQL. AWS preparation is offline; no cloud deployment is authorized.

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

## Current stage - 8 December 2026

- **#96 merged** into main `4f9077a`; Dependabot #42 closed automatically as fixed. Latest GitHub query: zero open dependency alerts.
- 7 December regression: **174 unit +35 PostgreSQL integration +44 frontend tests PASS**; Playwright 9 PASS / 6 intentional skips with intercepted API.
- Four exact images rescanned offline on 8 December using the stored 7 December database: **0 fixable H/C and 0 secrets**. Residual risk remains visible: 35 unique H/C CVEs / 40 conservative. [Security evidence](docs/tfg/evidence/2026-12-07-security-closure/README.md).
- **A-S3 blocked pending applicable R-20 and full rehearsal; A-S4 pending; TFG-A in progress.** No acceptance is inferred from merge or CI.

## Architecture and AWS direction

Local: Next.js workspace, Java 21/Spring Boot modular monolith with hexagonal boundaries, PostgreSQL/JDBC/FlywayV1-V3, hardened Docker runtime.

AWS target: HTTPS ALB → private ECS/Fargate tasks for frontend/backend → private RDS PostgreSQL. ECR, Secrets Manager, CloudWatch and IAM/OIDC support delivery and operations. Readiness still requires IAM/approved-plan/identity/cost review. An API Gateway/Lambda/DynamoDB rewrite is not needed to finish this MVP.

## Project map

`backend-java/` application · `frontend/` workspace · `database/` SQL · `src/test/` active tests · `infra/docker/` local runtime · `infra/aws/` future cloud · `scripts/` operations.

[Backend](backend-java/README.md) · [Frontend](frontend/README.md) · [Architecture](docs/tfg/05_ARCHITECTURE.md) · [Requirements/traceability](docs/tfg/03_TRACEABILITY_MATRIX.md). Historical reports remain in `docs/tfg/evidence/`; generated `build/` and `output/` are local and ignored.
