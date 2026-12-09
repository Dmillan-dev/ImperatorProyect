# IMPERATOR AWS pilot: prepare, review, operate

**9 December 2026 — OFFLINE PREPARATION / DEPLOYMENT NO-GO.**
The [readiness record](../operations/aws-readiness.json) distinguishes local
checks from live proof. No AWS account operation was executed. Local R-20
expires 15 December 2026 00:00 Europe/Madrid and excludes AWS and new images.

The owner-authorized Bookworm glibc/util-linux patch and the three installed
Ubuntu glibc packages in backend/migration are verified. Backend Jammy now has
libc-bin/libc6/locales 2.35-0ubuntu3.19; migration Noble has 2.39-0ubuntu8.13.
Only those three packages changed in each Ubuntu image; base digests and the
rest of the stack are unchanged. Signed Ubuntu metadata authenticates the
SHA-256-pinned artifacts. [Ubuntu advisory](https://ubuntu.com/security/CVE-2026-136270).

All four exact local candidate images have zero fixable H/C and zero secrets
with the 9 December database. The Ubuntu code commit `f1554c8` has 12/12 CI
checks PASS, including application scanning and independent no-cache D094
reproducibility. Hosted CI images are separate artifacts from local builds;
no digest equality is assumed. The final documentation HEAD needs its own CI.

Repeated regression: 174 backend unit and 35 integration tests against the
exact scanned PostgreSQL image. Unchanged frontend had 44 tests plus
lint/types/format/build PASS. A new isolated synthetic smoke passes exact-image
Flyway migrate/validate, append-only grants, non-root/read-only backend startup,
HTTP 401 without a token and readiness 200 -> 503 -> 200 during DB stop/start.
Its internal network, temporary database volume, containers and private files
were removed. No host ports were published; no external identity/provider was used.

Trivy still reports 34 unique non-fixable H/C CVEs / 92 package occurrences.
These are component findings, not a declaration of exploitability or safety;
native/Medium/conservative review remains separate. Historical R-20 does not
cover these new images. A new exact-artifact decision and complete four-role
API/UI rehearsal are pending; the old retained images remain held.

## Architecture and services

Browser -> Route 53 / ACM / public ALB -> private ECS/Fargate frontend and
backend -> private Single-AZ RDS PostgreSQL 18.6. Four ECR repositories hold
two service images and two one-shot job images. The PostgreSQL image supplies
the permissions job; it does not host the database in AWS.

The design also uses VPC/subnets/security groups/one NAT, IAM/OIDC, Secrets
Manager, KMS, S3 state/audit storage, CloudWatch, CloudTrail, SNS and AWS Budgets.
It is a disposable synthetic pilot, not production HA. Bedrock and AWS evidence
default to **off**, including IAM policies. Enabling them requires separate
approval in both bootstrap boundary and pilot.

## Open prerequisites

- Account/region approval, approved pricing and separate execution authority.
- D095/D101: approved external Keycloak hosting, HTTPS issuer/JWKS, TLS trust,
  audience `imperator-api` and positive/negative tests for all four roles.
  Terraform does not provision Keycloak. Never substitute the local fixture.
- Public hosted zone/domain and validated same-region ACM certificate.
- Confirm RDS 18.6/db.t4g.micro availability, quotas and service-linked roles
  through separately authorized account checks. No automatic version fallback.
- R-04: ECS/ALB wildcards and self-management paths are removed; six runtime
  roles are bounded and PassRole is ECS-tasks-only. Existing EC2/KMS/RDS and
  other infrastructure operations still contain global resource scopes.
  Review each exception, policy sizes and Access Analyzer findings before
  granting the role. RDS secret creation is scoped to regional RDS-managed
  owner secrets, without GetSecretValue for the deploy role; Budgets uses
  ModifyBudget/ViewBudget IAM actions. Mock tests do not close this gate.
- R-05: configure `pilot` required reviewers, prevent self-review and allow
  only `main`. Publish/deploy verify these settings before OIDC credentials.
  Hosted publication/approved-plan proof remains pending.
- Reviewed egress CIDRs must cover ECR API/DKR, S3 image layers, CloudWatch Logs,
  Secrets Manager, JWKS and frontend HTTPS calls back through the ALB. NAT
  alone does not permit traffic through security groups. ALB/provider IPs can
  change; example `203.0.113.10/32` is deliberately not operational. Validate
  DNS/routes/renewal before each plan; do not bypass with `0.0.0.0/0`.

## Offline checks and storage difference

Use cached Terraform 1.16.3/provider 6.65.0 through guarded `terraform_offline`
in `scripts/operations.py`: backend disabled, credentials removed, metadata
API disabled, local mirror, mock plan only. Tests cover opt-out defaults,
missing Bedrock inputs, all four read-only/non-root task definitions and role
boundaries. IAM JSON fixtures test schema/inputs, not effective permissions.

`python -m unittest discover -s scripts/tests -p 'test_*.py' -v` checks plan
substitution/expiry, exact image/scan binding, secrets at every severity and
publication exclusions. `python scripts/verify-fargate-storage.py` uses only
retained local images, no pull/network, and removes temporary derivatives and
containers. These are storage probes, not complete candidate builds or Fargate
acceptance. New full builds and complete regression/security remain required.
The operator status/rehearsal command checks known findings before it can
create private keys or containers; an older cached PASS cannot override them.

Fargate does not support `linuxParameters.tmpfs`. Tasks now mount task-scoped
ephemeral volumes at `/tmp`. Dockerfiles declare `VOLUME /tmp`, owned by each
non-root runtime UID with mode 0700. Root filesystems remain read-only. This
is disk-backed storage sharing task ephemeral capacity: the previous RAM limits
and `noexec/nosuid/nodev` options are **not** reproduced. Review this difference
before cloud acceptance. [AWS volume semantics](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/bind-mounts.html).

## Later execution — separate authorization required

1. Finish A-S4, review PR/CI and authorize sandbox identity, budget, publication
   and planning. A plan does not authorize applying it.
2. An authorized administrator creates the app password secret. Supply only
   its ARN to both roots: bootstrap now needs it before creating the boundary.
   Never store passwords in Git, tfvars, workflow variables or command history.
3. Review/apply bootstrap once using a separate authorized principal. Retain
   state securely. Record ECR URLs, state bucket/KMS key and role/boundary ARNs.
   Reuse an existing GitHub OIDC provider rather than creating a duplicate.
4. Configure protected `pilot` variables: AWS_ACCOUNT_ID, AWS_REGION,
   AWS_BUILD_ROLE_ARN, AWS_DEPLOY_ROLE_ARN, TERRAFORM_STATE_BUCKET,
   TERRAFORM_STATE_KMS_KEY_ARN, RUNTIME_PERMISSIONS_BOUNDARY_ARN,
   APPLICATION_DATABASE_SECRET_ARN, ALLOWED_HTTPS_EGRESS_CIDRS_JSON,
   IMPERATOR_DOMAIN_NAME, ROUTE53_ZONE_ID, ACM_CERTIFICATE_ARN, JWT_ISSUER_URI,
   JWT_JWK_SET_URI, MONTHLY_BUDGET_USD and BUDGET_ALERT_EMAIL. No password values.
5. Run **AWS Pilot Image Publish** for accepted current main. It scans the
   four actual builds at all severities before publishing: zero fixable H/C
   and zero secrets. Preserve full inventories and the digest manifest.
   New images need current security/runtime review; local R-20 never transfers.
   Residual CVEs remain visible and are not accepted by CI.
6. Run **AWS Pilot Reviewed Plan and Deploy**, `plan` mode, to inspect an
   inactive plan. It applies nothing. Binary plans stay in the private,
   versioned, KMS-encrypted state bucket; GitHub receives only receipts.
7. After explicit apply authority and a cloud-specific risk decision for those
   digests, dispatch `deploy`. Its first job prepares a **new** inactive plan.
   Review that exact plan before approving `provision`; a previous plan-only
   run is not reused or silently treated as approved.
8. Provision fetches exact S3 VersionId and checks receipt/plan SHA, application
   and workflow revisions, lock/variables hashes, images, bucket/region/key,
   run ID/attempt and six-hour exclusive expiry. It applies the saved binary,
   runs Flyway then append-only provisioning and prepares an activation plan
   **without applying it**.
9. Review activation and approve `activate` independently. It retrieves that
   saved plan without replanning. Failure, stale state, changed inputs or
   expiry stops progress. Re-runs change attempt binding and require replanning.

Reviewers retrieve the receipt's private S3 `key`/`versionId` with an approved
read-only identity and inspect it with pinned Terraform `show` locally. Compare
the producer summary's receipt SHA, account, changes/destroys, roles, secrets
references, digests and cost. Plans can contain secrets: never attach binaries,
state or unredacted plan output to public GitHub. Private objects expire after
seven days; approval lasts six hours, independently of any risk acceptance.

## Acceptance, rollback and retirement

Test real HTTPS/API/UI, four roles including denied actions, Flyway V1-V3,
append-only grants, synthetic business flow, task replacement, persistence,
recovery, log redaction, CloudTrail and SNS. Optional calls stay off. Record
exact revisions/digests, scans, results and measured cost; mocks are not PASS.

Rollback selects a prior accepted image source/digests through a new reviewed
deployment. IaC/workflow always come from current main; image source must be in
main history. Both plans need fresh review. Never reverse Flyway: an approved
corrective migration or separate restore procedure is required. Rollback is
prepared, not proven until exercised.

Retirement needs an approved inactive/destroy plan. Check NAT/EIPs, ALB/IPs,
RDS/snapshots, logs, audit objects, secrets and ECR storage for residual costs.
Bootstrap/state and certified local images need separate disposition; no prune.

## Cost model — USD, Ireland, checked 9 December 2026

Assume one 0.5-vCPU/1-GiB backend, one 0.25-vCPU/0.5-GiB frontend, one
db.t4g.micro, 20-GiB gp3, one NAT, one ALB at one LCU and at least three public
IPv4 addresses. No Free Tier, credits, discounts or tax are assumed.

| Item | Model rate |
| --- | ---: |
| Both Fargate services | 0.75 x $0.04048 + 1.5 x $0.004445 = $0.0370275/hour |
| RDS instance | $0.017/hour |
| RDS gp3 | 20 x $0.127 = $2.54/month |
| ALB + one used LCU | $0.0252 + $0.008/hour |
| Three public IPv4 addresses | 3 x $0.005/hour |
| NAT planning assumption | $0.048/hour + processing; reconfirm in Calculator |

First five rates come from regional AWS public lists retained in the readiness
record. NAT is a planning assumption cross-checked against
[regional reference pricing](https://natiffy.com/nat-gateway-pricing/), not an
approved quotation. Public pricing was read without AWS credentials.

| Duration | Principal subtotal | Working budget envelope |
| --- | ---: | ---: |
| 4 hours | $0.61 | $2-5 |
| 24 hours | $3.69 | $6-12 |
| 730 hours | $112.21 | $125-160 |

Subtotals prorate storage with 730 hours. Envelopes add an unmeasured allowance
for logs/Container Insights, two KMS keys, two database secrets, Route 53, small
ECR/S3 storage, task jobs and low traffic. They exclude domain registration,
Keycloak hosting, support/tax, high traffic/cross-AZ processing, RDS surplus CPU
credits and retained resources. Identity hosting/actual traffic must be costed
before approval. Budgets alerts do not cap spend. Stopping ECS leaves NAT, ALB
and RDS billable. Use the [AWS Pricing Calculator](https://calculator.aws/).
