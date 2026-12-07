# IMPERATOR DAM TFG Master Plan

## Control vigente — 07/12/2026

**A-S3 BLOCKED; A-S4 PENDING; TFG-A IN PROGRESS; R-20 NO CURRENT ACCEPTANCE; AWS NOT AUTHORIZED.** Main sigue en `90a6af8`. El [parche acotado de #96](evidence/2026-12-07-security-closure/README.md) corrige minimatch/cross-spawn y los paquetes Debian PAM/Zstandard/zlib, manteniendo versiones de la pila y recuperando descargas Ubuntu con hashes idénticos. La alerta #42 permanece abierta en main hasta merge y recálculo; no se descarta manualmente.

Cuatro IDs exactos: **0 H/C corregibles y 0 secretos**; **35 CVE H/C / 40 conservadores**, con límites nativos Node y findings Medium visibles. R-20 continúa `accepted: false`, sin aprobador ni caducidad nueva asignada. No se transfieren las decisiones expiradas. Regresión del 7/12: 174 unitarios, 35 integración sobre el PostgreSQL nuevo y 44 frontend; build/lint/tipos/formato PASS; Playwright 9 PASS/6 omisiones previstas con API interceptada. El ensayo Docker completo y la defensa humana siguen pendientes.

Revisar CI del HEAD final de #96 y la [decisión aplicable](evidence/2026-12-07-security-closure/R20_REVIEW_REQUIRED.json); después, ensayo del conjunto exacto/RBAC/persistencia/recovery y cierre A-S3; A-S4 en inglés con grabación y revisión académica. AWS requiere readiness offline y sus autorizaciones operativas separadas. Los registros fechados siguientes son históricos.

## Registro histórico — 26/11/2026

**TFG-A IN PROGRESS; A-S3 BLOCKED; A-S4 PENDING; AWS NOT AUTHORIZED.** Main `90a6af8` integra #95. La [revisión vigente](evidence/2026-11-26-local-hygiene/README.md) registra 0 alertas GitHub, cuatro IDs conservados con 0 H/C corregibles / 0 secretos y limpieza acotada. Hay 40 CVE H/C / 42 conservadores, incluido el nuevo Zstandard: R-20 sigue `accepted: false`, sin nueva caducidad asignada ni renovación de la aprobación expirada. R-23 requiere disposición separada.

Siguiente: decisión aplicable, ensayo completo del conjunto exacto, cierre formal A-S3 y defensa humana A-S4 en inglés con grabación/revisión académica. Después, readiness AWS offline con R-03/R-04/R-05 y gates operativos separados. Los registros siguientes preservan sus fechas y no autorizan ejecutar el candidato actual.

## Registro histórico — 20/11/2026

**TFG-A IN PROGRESS; A-S3 actual NO-GO formal; A-S4 pendiente de ejecución humana y revisión; AWS BLOCKED.** El [candidato de seguridad](evidence/2026-11-20-minimatch-node/README.md) corrige minimatch y el runtime Node de forma acotada, sin ampliar el producto. Cuatro imágenes: 0 H/C corregibles / 0 secretos; npm completo/producción 0. Las cifras 39 H/C / 41 CVE conservadores requieren nueva decisión por el cambio PAM/zlib, aunque coincidan con el recuento anterior.

R-20 no tiene aceptación vigente: última aprobación hasta 19/10; la fecha propuesta 18/11 no fue una aprobación. La [nueva revisión](evidence/2026-11-20-minimatch-node/R20_REVIEW_REQUIRED.json) sigue `accepted: false`. No se reescriben decisiones, receipts, PDF o evidencias anteriores; las aceptaciones y estados COMPLETE fechados abajo describen únicamente sus versiones históricas. El registro de riesgos antiguo no autoriza el conjunto actual.

Ruta local: revisión/CI/merge del parche → decisión R-20 vinculada a digests → ensayo Docker completo/RBAC/Flyway/persistencia/recovery → cierre A-S3 → memoria actualizada, ensayo humano real de doce minutos en inglés, grabación narrada y revisión académica → verificar DoD de TFG-A. La práctica oral y revisión de la memoria pueden avanzar con material histórico fechado. No se añade AWS, móvil, escritorio ni otra funcionalidad para cerrar este alcance.

## Registro histórico autorizado — 16/10/2026

**R-20 ACCEPTED / TEMPORARY / LOCAL-SYNTHETIC; A-S3 cerrado; A-S4 y TFG-A IN PROGRESS; AWS BLOCKED.** Aprobación explícita de 26 CVE conservadores / 137 identidades actuales para los cuatro índices y manifiestos locales exactos, con datos sintéticos, hasta **19/10/2026 00:00 Europe/Madrid**; sin renovación ni transferencia automática. Escaneo 16/10: 0 H/C corregibles y 0 secretos. Hay 24 CVE H/C; los otros dos quedan por debajo de ese umbral, con severidad distinta por distribución. R-23 sigue OPEN independiente. [Decisión y evidencia](evidence/2026-10-16-r20-local-acceptance/README.md).

La aprobación no es un escaneo nuevo ni corrige vulnerabilidades. El ensayo técnico conserva su fecha 14/10; el PDF de memoria está congelado en ese corte y se acompaña de la decisión actual. Guion inglés actualizado; ensayo oral humano, grabación narrada y revisión académica pendientes. Las secciones fechadas siguientes son historia. No se autoriza AWS ni una ampliación del producto.


## Registro histórico del 14 de octubre de 2026

**R-20 ACCEPTED TEMPORARILY; A-S3 COMPLETE local académico; A-S4 IN PROGRESS; TFG-A IN PROGRESS; AWS BLOCKED.** Aceptación explícita para los cuatro índices/manifiestos locales y el conjunto conservador de 25 CVE del 13/10, exclusivamente datos sintéticos, hasta 16/10/2026 00:00 Europe/Madrid; sin renovación ni transferencia. Escaneo independiente 14/10: 0 H/C corregibles y 0 secretos, 23 CVE H/C más dos GnuTLS conocidas ahora LOW y sin fix. R-23 OPEN independiente. [Acta y evidencia](evidence/2026-10-14-r20-acceptance/A_S3_CLOSURE_RECORD.md). Las secciones históricas siguientes se conservan y no sustituyen esta decisión.


Preparación A-S4: [memoria PDF de 29 páginas](evidence/2026-10-14-a-s4-runtime/IMPERATOR_Memoria_TFG_Local.pdf), [guion en inglés](09_DEFENSE_SCRIPT_12_MIN.md) y [ensayo técnico real 14/10](evidence/2026-10-14-a-s4-runtime/README.md). API/UI, Flyway, RBAC, persistencia y recovery PASS; contenedores del ensayo retirados, imágenes/volumen conservados. CI main tras #72: 10/10 PASS sobre `adbe45e`. Ensayo oral humano, grabación narrada y revisión académica PENDING. La preparación de materiales no cierra A-S4 ni TFG-A.

## Registro histórico tras #68 — 13/10/2026

Main `c69f682` integrado y CI 10/10 PASS. Cuatro imágenes locales identificadas contra el runtime del 09/10. Escaneos completos del 13/10: 0 H/C corregibles, 0 secretos y 25 CVE residuales / 119 filas. La aceptación R-20 anterior caducó; [propuesta actual](evidence/2026-10-13-main-closure/R20_CURRENT_PROPOSAL.md) pendiente, `accepted: false`. R-23 OPEN independiente. A-S3 formal pendiente de decisión; A-S4 ensayo/narración/tutor pendientes; TFG-A IN PROGRESS y AWS bloqueado. [Registro verificable](evidence/2026-10-13-main-closure/README.md). Las secciones fechadas anteriores se conservan como historia, sin aceptación vigente por inferencia.

## Post-merge verification - 2026-10-13

PR64 is merged into main `0797671e06baa2b20f8ce5a842ac04140d84e591`; its tree equals the tested a931601 candidate. Fresh main CI:10/10 checks PASS. The four retained local image IDs/origins/rootfs match the runtime evidence dated 09/10; CI-built images remain separately identified.

Fresh full four-image scans:0 fixable High/Critical and0 secrets at all severities. Residuals now total25 unique CVEs/119 package rows, including two added GnuTLS CVEs. R-20's historical authorization expired 09/10; the23-CVE accepted:false proposal does not automatically cover this delta. R-23 remains OPEN independently; production npm audit 0 and full development audit 5 High. No upgrade or new functional runtime is claimed.

**A-S3 formal: PENDING applicable explicit risk decision and publication review; A-S4: PENDING; TFG-A: IN PROGRESS; AWS: BLOCKED.** The current record supersedes dated state claims below while preserving historical evidence and receipts. See [post-merge verification](evidence/2026-10-13-postmerge-certification/README.md).

## Historical Owner Decision And Sprint — 2026-10-06

**A-S2 technical GO / formal GO for the exact approved local synthetic record. TFG-A remains IN PROGRESS. A-S3 is authorized for evidence/versioning only; A-S4 is later and AWS remains blocked.** R-20 is ACCEPTED / TEMPORARY / LOCAL-SYNTHETIC for the current 23-CVE residual, not declared inexploitable. Exclusive expiry **2026-10-09T00:00:00+02:00 Europe/Madrid = 2026-10-08T22:00:00Z**; no renewal or future-image transfer. R-23 disposition is independently approved while status remains **OPEN / NO FIX AVAILABLE**; it is not closed or included in R-20. Zero fixable High/Critical and zero secrets remain mandatory. No further upgrade is authorized. See the [registered decisions](evidence/2026-10-06-a-s2-acceptance/README.md), [security gate](TFG_A_SECURITY_CLOSURE_GATE.md) and [A-S3 work order](A_S3_EVIDENCE_VERSIONING.md).

Document status: **TFG-A IN PROGRESS / A-S2 TECHNICAL AND FORMAL GO / A-S3 EVIDENCE-VERSIONING ACTIVE**

Implementation baseline for this iteration: `b602bbe1dde92a902c17272d59cd9f0c10b9efe5`
Planning review: `2026-10-06`

The founder started TFG-A and subsequently authorized correction of the three
V3 test-cleanup lists, the eight frontend formatting findings, Docker rehearsal,
recording, verified residue cleanup and a current structure guide. This bounded
maintenance does not open TFG-B, change frozen contracts or authorize live AWS
or external IdP execution. On 2026-10-02 the founder authorized only the necessary fixes for the five
R-17 image findings and the complete local rerun. Those fixes and image gates
now pass. An additional development-only audit finding is separately recorded
as R-19. On 2026-10-06 the owner independently authorized its two-entry patch
and A-S2 verification. R-19 is now CLOSED for that finding; the earlier R-21/R-22
checkpoint was NO-GO. The subsequent explicitly authorized patches now pass
the A-S2 technical criterion; the explicit current R-20 acceptance and separate open R-23 disposition
now register A-S2 formal GO for the exact local/synthetic binding, with the existing expiry.
The earlier `4dbf4fb` mapping remains historical evidence, not certification of
this implementation baseline.

## 1. Academic Positioning

Recommended title:

> Design and implementation of a secure cloud-native platform for operational
> decision traceability and analysis, deployable on AWS and integrated with
> responsible generative AI.

The academic value is not the number of technologies used. It is the ability
to justify one coherent system from requirements through architecture,
implementation, security, testing, cloud preparation, cost and limitations.

Four evidence pillars organize the defense:

1. DAM and software engineering: Java 21, Spring Boot, Next.js, PostgreSQL,
   REST, hexagonal architecture, tests and Docker.
2. AWS architecture knowledge: VPC, ALB, ECS/Fargate, RDS, ECR, IAM/OIDC,
   secrets, observability, Terraform, availability and cost trade-offs.
3. Responsible generative AI: Bedrock Converse, bounded context, output
   validation, failure isolation and human authority.
4. DevSecOps and cloud security: CodeQL, Trivy, Gitleaks, immutable images,
   provenance, least privilege and supply-chain gates.

These pillars demonstrate applied knowledge aligned with AWS certification
domains. They do not claim or replace an AWS certification.

## 2. Delivery Tracks

| Track | Purpose                                                                    | Current status   | External execution                    |
| ----- | -------------------------------------------------------------------------- | ---------------- | ------------------------------------- |
| TFG-A | Freeze scope, competencies, evidence, architecture and local demo          | `IN PROGRESS`    | Forbidden                             |
| TFG-B | Resolve delivery findings, review current pricing, then an authorized plan | `NOT AUTHORIZED` | Separate authorization required       |
| TFG-C | Deploy the synthetic AWS MVP                                               | `NOT AUTHORIZED` | Separate apply authorization required |
| TFG-D | Validate runtime, cost, rollback and teardown                              | `NOT AUTHORIZED` | Runs only after TFG-C approval        |

These labels are academic delivery tracks and must not be confused with D101
Stages A-C. D101 remains the external identity gate defined by the project
control plane.

`IN PROGRESS` and `NOT AUTHORIZED` describe academic-track workflow only. They
are not product sprint, capability or evidence statuses.

## 3. TFG-A Deliverables

- frozen academic title, problem, objective and exclusions;
- one canonical `DRC-AOA-001` value loop;
- competency and requirement traceability matrices;
- evidence register with unambiguous execution status;
- local and AWS architecture diagrams;
- local-to-AWS comparison and trade-off record;
- local demonstration and defense script;
- final-memory structure and evidence capture rules;
- explicit account of every external item that remains unexecuted;
- a risk register with evidence, owner, delivery track and exit condition; and
- a dated local verification index that distinguishes historical results,
  newly executed checks and unavailable runtime checks.

## 4. Proposed Final Memory

| Chapter                      | Target content                                               |
| ---------------------------- | ------------------------------------------------------------ |
| Abstract                     | Problem, method, implemented result and explicit limitations |
| 1. Introduction              | Motivation, context, users and academic relevance            |
| 2. Objectives and scope      | General/specific objectives, MVP and exclusions              |
| 3. Requirements and planning | RF/RNF, methodology, schedule, risks and budget              |
| 4. Analysis and architecture | Domain, data, local architecture and AWS target              |
| 5. Security and DevSecOps    | JWT/RBAC, secrets, supply chain and threat controls          |
| 6. Implementation            | Java, Next.js, PostgreSQL, Docker and provider adapters      |
| 7. Responsible AI            | Bedrock boundary, context, validation and human review       |
| 8. AWS design                | Networking, compute, data, IAM, operations and trade-offs    |
| 9. Verification              | Unit, integration, E2E, security and IaC evidence            |
| 10. Cost and operations      | Estimates, measured cost, rollback and teardown              |
| 11. Results                  | Local result and, only if executed, AWS result               |
| 12. Conclusions              | Objective assessment, limitations and future work            |

The final institution template and submission date must be confirmed with the
tutor. No date in this plan is represented as an official academic deadline.

## 5. Relative Schedule

| Cycle | Outcome                                                                  |
| ----- | ------------------------------------------------------------------------ |
| A1    | TFG-A package reviewed and scope frozen                                  |
| A2    | Memory skeleton, diagrams and RF/RNF table populated                     |
| A3    | Local demo rehearsed and final local evidence captured by SHA            |
| B1    | TFG-B delivery findings, IAM and pricing review separately authorized    |
| B2    | D101 passed; bootstrap/publication and real plan separately authorized   |
| C1    | Approved plan and cost reviewed; AWS pilot apply separately authorized   |
| C2    | Inactive infrastructure applied; migration and permission tasks passed   |
| C3    | Services activated and synthetic runtime smoke verified                  |
| D1    | E2E, Bedrock, replacement, rollback, cost and teardown evidence captured |
| Final | Release evidence frozen; memory, annexes and defense completed           |

TFG-A through the local defense can proceed while D101 is operator-deferred.
Live Pilot Readiness and AWS deployment cannot use that deferral as a bypass.

## 6. Risks And Scope Control

`FACT` records inspected source or executed evidence. `INFERENCE` records its
likely consequence. `RECOMMENDATION` identifies bounded future work. A risk is
closed only by its exit evidence, not by documenting a mitigation.

| ID   | Risk / evidence                                                                                                  | Reduction and exit condition                                                                                                                                                      | Owner / track                           | State                                                                                  |
| ---- | ---------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | -------------------------------------------------------------------------------------- |
| R-01 | Scope expansion                                                                                                  | One case, four roles, one modular monolith, existing UI and synthetic data; reject any addition without a requirement and acceptance evidence                                     | Product / all tracks                    | CONTROLLED; ongoing                                                                    |
| R-02 | Conflicting current-state claims (`FACT`)                                                                        | Synchronize current control to TFG-A and operator-deferred D101; preserve historical decisions and distinguish source from runtime                                                | Context / TFG-A                         | Documentation resolution recorded in Evidence Register                                 |
| R-03 | ECR naming mismatch (`FACT`): bootstrap uses `imperator-pilot/*`, workflows use `imperator/pilot/*`              | Resolve naming and output/workflow correspondence before publication; prove all four digests map to the created repositories                                                      | Delivery / TFG-B                        | OPEN; publication blocked                                                              |
| R-04 | Deploy IAM contains `ecs:*`, `elasticloadbalancing:*` and broad resources (`FACT`)                               | Review action/resource/condition scope and PassRole; justify required wildcards and test permitted/denied access before use                                                       | Security / TFG-B                        | OPEN                                                                                   |
| R-05 | Deploy re-plans instead of consuming a previously reviewed plan; publication has no `pilot` environment (`FACT`) | Bind approval to the plan applied and verify separate publication protection and accepted-SHA checks                                                                              | Delivery / TFG-B                        | OPEN                                                                                   |
| R-06 | Report counts belong to different revisions (`FACT`)                                                             | Record baseline SHA, worktree inputs, date, tool, result, artifact hash and limits                                                                                                | QA / TFG-A                              | Current maintenance index captured; accepted release SHA/review pending                |
| R-07 | Historical V3 runtime debt and three test-cleanup omissions (`FACT`)                                             | V3-aware cleanup in the three authorized classes; native PostgreSQL 18.6 migrate/validate/no-op, 35 integration tests and Docker append-only privilege checks pass                | QA / TFG-A                              | CLOSED for local V3 evidence; RDS remains unexecuted                                   |
| R-08 | NAT, ALB, RDS and retained resources can dominate demo cost (`INFERENCE`)                                        | Current regional Calculator estimate, approved budget, short runtime, destroy and residual-cost inventory; alerts are not a spending cap                                          | FinOps / TFG-B and TFG-D                | OPEN; no measured AWS cost                                                             |
| R-09 | External Keycloak unavailable (`FACT` in recorded control)                                                       | Keep D101 OPERATOR-DEFERRED / BLOCKED_EXTERNAL as a mandatory dependency; no pilot, external exposure or release bypass                                                           | Operator / external dependency          | BLOCKED_EXTERNAL; not a TFG sprint                                                     |
| R-10 | Small RDS and restricted HTTPS egress are untested sizing/connectivity assumptions (`INFERENCE`)                 | Verify resource availability, DB pressure, provider routes and reviewed CIDRs; resize only from evidence                                                                          | Operations / TFG-C and TFG-D            | LIVE VALIDATION PENDING                                                                |
| R-11 | Valid JSON/references do not prove faithful AI narrative (`INFERENCE`)                                           | Synthetic evaluation with human review, known references and immutable deterministic values; test failure isolation and report rejected output                                    | AI / TFG-D                              | Offline adapter evidence; live evaluation pending                                      |
| R-12 | Micrometer business metrics have no inspected automatic CloudWatch exporter; CloudTrail is regional (`FACT`)     | Use existing safe logs/internal metrics; state audit coverage and verify notifications without adding an observability platform                                                   | Operations / TFG-A and TFG-D            | Limitation documented; live checks pending                                             |
| R-13 | Image rollback does not reverse Flyway; audit bucket permits force destroy (`FACT`)                              | Forward-only schema recovery, known-good digest manifest and export of sanitized evidence before destroy                                                                          | Operations / TFG-D                      | EXECUTION PENDING                                                                      |
| R-14 | Internet/IdP/cloud failure during defense (`INFERENCE`)                                                          | Real local Docker workflow and sanitized fallback WebM captured; preserve reports after teardown                                                                                  | Student / TFG-A and final defense       | Technical rehearsal CAPTURED; full oral rehearsal and accepted-release capture pending |
| R-15 | Official deadline/template not available (`FACT` for this package)                                               | Confirm institution requirements; use relative cycles and remove optional work before core evidence                                                                               | Student and tutor / TFG-A               | OPEN                                                                                   |
| R-16 | Eight tracked frontend files failed formatting (`FACT`)                                                          | Formatting-only correction; JSON/dependency semantics unchanged; exclude Next-generated metadata from formatting                                                                  | QA / authorized maintenance             | CLOSED; final format check PASS                                                        |
| R-17 | Five original image package findings: OpenSSL/Jackson backend and Next frontend (`FACT`)                         | Jackson 3.1.7, Next 16.3.6 and checksum-pinned OpenSSL 3.0.2-0ubuntu1.30; Java/base digests unchanged; all three fixable-only image vulnerability/secret gates now zero           | Security / authorized local maintenance | CLOSED; dated rerun and hashes in R-17 evidence pack                                   |
| R-18 | Windows CRLF made Linux entrypoints fail (`FACT`)                                                                | Normalize the three existing shell entrypoints to LF and enforce `*.sh text eol=lf`; migrated Docker workflow now passes                                                          | QA / authorized maintenance             | CLOSED; no shell behavior changed                                                      |
| R-19 | Two original brace-expansion dev-transitive copies (`FACT`)                                                      | Owner-authorized 1.1.18→1.1.21 and 5.0.9→5.0.12 only; semantic lock check, installed versions, regression and finding identities verified; whole dependency gate remains separate | Security / A-S1                         | CLOSED for original finding, 2026-10-06; see R19_SECURITY_REVIEW.md                    |
| R-20 | Accepted 26 conservative residual CVEs / 137 current bindings on four exact local images; 24 current H/C CVEs | Explicit owner approval 16/10; local/synthetic only; exclusive expiry 19/10/2026 00:00 Europe/Madrid; no renewal/transfer; 0 fixable H/C and 0 secrets mandatory | Owner / local synthetic only | ACCEPTED / TEMPORARY / LOCAL-SYNTHETIC |
| R-21 | source-map-js/sharp fixable advisories (`FACT`)                                                                  | Explicitly authorized prepared patch applied; exactly28 required lock entries; complete regression and production audit0                                                          | Security / scoped patch only            | CLOSED for the two corrected advisories; braces separated as R-23                      |
| R-22 | Newly corrected PCRE2/Perl Bookworm image findings (`FACT`)                                                      | Five checksum-pinned packages; exact canonical versions/scans0fixable, D094 retry/reproducibility and complete regression PASS; base digests unchanged                            | Security / no major/base refresh        | CLOSED for authorized corrected findings; residual OS R-20 separate                    |
| R-23 | braces 3.0.3 development-tooling advisory, package absent in inspected production                                | Independent owner disposition approved; documented mitigation and review triggers; no speculative update, closure or R20 bundling                                                 | Security / development tooling          | OPEN / NO FIX AVAILABLE — DISPOSITION APPROVED                                         |

Scope reductions are explicit: no extra business case, production login,
tenant model, asynchronous queue, cache, RAG, Knowledge Base, agent, Python
service, Kubernetes, Multi-AZ RDS, autoscaling or additional AWS service is
required to close this MVP. Existing read-only connector smoke evidence remains
a pilot obligation; it does not replace the synthetic canonical case with live
billing facts. AWS deployment cost and synthetic business ROI are separate.

Detailed discrepancy dispositions and source links are maintained in
[Evidence Register](04_EVIDENCE_REGISTER.md#discrepancy-dispositions).

## 7. TFG-A Definition Of Done

TFG-A is complete only when:

- every document in this package is internally consistent;
- every claim links to repository evidence or is marked pending;
- no AWS, Terraform plan/apply, Bedrock or external IdP execution occurred;
- no frozen contract, business rule, workflow or product scope changed;
- the diff is limited to the founder-authorized maintenance and its evidence;
- current image security policy and repeated frontend audit pass, with any
  additional finding explicitly remediated or given an approved bounded disposition,
  with full residual counts visible; no blanket High/Critical waiver
  closes a risk. **Historical technical control, 26/11/2026:** main `90a6af8` includes #95;
  GitHub reports 0 open Dependabot and CodeQL alerts; the four exact retained
  local image IDs scanned on 26/11 report 0 fixable High/Critical and 0 secrets.
  The changed residual inventory requires an explicit applicable R-20 decision
  for those digests. R-20 has no current acceptance: the 20/11 proposal remains
  `accepted: false` and its proposed expiry of 27/11/2026 00:00 Europe/Madrid
  (UTC+01:00) is not approval. A-S3 remains BLOCKED and A-S4 PENDING.
  **Historical decision only:** the founder-approved R-20 B amendment covered
  the hash-bound conservative 26-CVE set approved 16/10 for four exact local
  images and synthetic TFG-A use until 2026-10-19T00:00:00+02:00 Europe/Madrid.
  That scan reported 24 H/C CVEs and two below that threshold, with GnuTLS
  severity varying by distribution. The approval expired, does not transfer,
  and never declared those CVEs repaired or inexploitable. Approval and scan
  remain separate facts. A new approved disposition is ACCEPTED TEMPORARILY,
  not CLOSED; zero fixable High/Critical and zero secrets remain mandatory.
  R-23 is independently OPEN / DISPOSITION REVIEW REQUIRED after advisory
  withdrawal; its historical OPEN / NO FIX AVAILABLE disposition does not
  close the current review. It is not included in the OS acceptance. R-19 is excluded;
- documentation validation passes;
- the final local run records PostgreSQL V3 behavior, frontend quality and
  browser acceptance; unavailable Docker/runtime checks remain explicitly
  pending until executed;
- the real local workflow, readable sanitized fallback recording and scoped
  teardown are captured; and
- a reviewer can answer what was built, why, how, what it demonstrates and
  what remains pending without inspecting implementation history.

TFG-A remains IN PROGRESS until these conditions are met. Documentation
validation alone does not certify the local runtime or close this track.
Completion does not open TFG-B, discharge D101 or authorize AWS.

## 8. Final MVP Release Boundary

The local academic MVP is demonstrable before live AWS. The AWS MVP and project
MVP Release require separate objective evidence: reviewed cost and plan,
external identity conformance, immutable published images, HTTPS, private
tasks/data, successful migrations, synthetic E2E, one audited Bedrock call,
safe telemetry, persistence after task replacement, rollback, teardown and all
required hosted checks passing on the accepted SHA.

## 9. Exact Next Action

R-07, R-16, R-17 and R-18 now have passing local exit evidence. The 2026-10-02
R-17 rerun has 174/35/41 passing tests, frontend quality/build/browser acceptance,
real Docker/RBAC, V3/privileges, readiness recovery, persistence and new fallback
capture. Backend/frontend/PostgreSQL images have zero fixable High/Critical and
zero detected secrets; final source/history Gitleaks scans are zero.

The narrow patches, complete local regression, applicability review and explicit current R-20/R-23 dispositions are registered. A-S2 is technical and formal GO for the exact local synthetic binding until its exclusive expiry. A-S3 evidence/versioning is now authorized; source, manifests, risks and traces must remain consistent. No further upgrade, PR #57–59 merge, automatic TFG-A completion or AWS execution is authorized. A-S4 narrated defense and D101 remain separate obligations.

## A-S3 / A-S4 Delivery Update — 2026-10-07

A-S3 prepares the formal evidence/version review; A-S4 prepares the academic defense.
Read the [delivery gate](10_LOCAL_MVP_RELEASE_GATE.md), [developed memory](08_LOCAL_MVP_MEMORY.md) and
[timed script](09_DEFENSE_SCRIPT_12_MIN.md). The existing Definition of Done remains authoritative.
No TFG-A completion, accepted release SHA, hosted check or narrated rehearsal is inferred from preparation.
Institutional template and whether live AWS is compulsory remain unconfirmed.
