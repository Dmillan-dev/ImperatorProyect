# TFG-A Security Closure Gate — Explicit Owner Decision 2026-10-06

## Control vigente — 07/12/2026

**A-S3 BLOCKED; A-S4 PENDING; TFG-A IN PROGRESS; R-20 NO CURRENT ACCEPTANCE; AWS NOT AUTHORIZED.** Main sigue en `90a6af8`. El [parche acotado de #96](evidence/2026-12-07-security-closure/README.md) corrige minimatch/cross-spawn y los paquetes Debian PAM/Zstandard/zlib, manteniendo versiones de la pila y recuperando descargas Ubuntu con hashes idénticos. La alerta #42 permanece abierta en main hasta merge y recálculo; no se descarta manualmente.

Cuatro IDs exactos: **0 H/C corregibles y 0 secretos**; **35 CVE H/C / 40 conservadores**, con límites nativos Node y findings Medium visibles. R-20 continúa `accepted: false`, sin aprobador ni caducidad nueva asignada. No se transfieren las decisiones expiradas. Regresión del 7/12: 174 unitarios, 35 integración sobre el PostgreSQL nuevo y 44 frontend; build/lint/tipos/formato PASS; Playwright 9 PASS/6 omisiones previstas con API interceptada. El ensayo Docker completo y la defensa humana siguen pendientes.

Revisar CI del HEAD final de #96 y la [decisión aplicable](evidence/2026-12-07-security-closure/R20_REVIEW_REQUIRED.json); después, ensayo del conjunto exacto/RBAC/persistencia/recovery y cierre A-S3; A-S4 en inglés con grabación y revisión académica. AWS requiere readiness offline y sus autorizaciones operativas separadas. Los registros fechados siguientes son históricos.

## Registro histórico — 26/11/2026

**PASS técnico de seguridad; NO-GO formal.** Main `90a6af8` integra #95. La [revisión y limpieza del 26/11](evidence/2026-11-26-local-hygiene/README.md) confirma cuatro IDs conservados con **0 H/C corregibles y 0 secretos**, GitHub con 0 Dependabot / 0 CodeQL abiertos y limpieza acotada de imágenes/cachés. No se reconstruyó el runtime ni se ejecutó un ensayo funcional nuevo.

El nuevo inventario contiene **40 CVE H/C / 42 CVE conservadores**: se añade Zstandard CVE-2026-124851, corregido upstream pero sin paquete corregido publicado en Bookworm. [R-20 actual](evidence/2026-11-26-local-hygiene/R20_REVIEW_REQUIRED.json) sigue `accepted: false`, sin nueva caducidad asignada ni aceptación transferida. R-23 es independiente. Los lotes #92/#93 se recomiendan diferir/cerrar sin fusionar; los checks y el riesgo se valoran sobre sus HEAD actuales.

La regresión previa conserva su fecha: 174 unitarios y 44 frontend el 20/11, 35 integración el 11/11; Playwright con API interceptada no sustituye el ensayo Docker. Faltan decisión explícita, ensayo completo del conjunto exacto y cierre formal A-S3; después defensa humana A-S4. **A-S3 BLOCKED; A-S4 PENDING; TFG-A IN PROGRESS; AWS NOT AUTHORIZED.** La nueva publicación requiere CI propio, sin trasladar identidad de imágenes locales a las construidas por CI.

## Registro histórico — 20/11/2026

**PASS técnico de imágenes; NO-GO formal.** [Cuatro IDs actuales y escaneos](evidence/2026-11-20-minimatch-node/README.md), fuente nueva de frontend `b8bfe9a`, tres IDs retenidos: 0 H/C corregibles / 0 secretos; npm completo y producción 0. Regresión actual 174 unitarios + 44 frontend, controles de frontend PASS y Playwright 9 PASS / 6 omisiones previstas. Integración 35 PASS fechada 11/11 sobre el mismo PostgreSQL; ensayo Docker completo actual pendiente.

[R-20](evidence/2026-11-20-minimatch-node/R20_REVIEW_REQUIRED.json) permanece `accepted: false`, 41 CVE conservadores / 39 H/C, con cambio de inventario PAM/zlib documentado. Nueva fecha propuesta 27/11/2026 00:00 Europe/Madrid, sin autorización implícita. Faltan CI/revisión final, aprobación explícita aplicable y ensayo completo. R-23 separado; A-S3 actual NO-GO formal; TFG-A IN PROGRESS; AWS bloqueado.

## Registro histórico — 11/11/2026

**PASS técnico de imágenes; NO-GO formal.** El [candidato Next/APT](evidence/2026-11-11-d094-reproducibility/README.md), fuente `49c8b67`, registra cuatro IDs definitivos construidos desde archivo Git inmutable, 0 H/C corregibles / 0 secretos, regresión 174 unitarios + 35 integración + 44 frontend PASS y controles de frontend PASS. Playwright: 9 PASS / 6 omisiones intencionales con API interceptada; no acredita el ensayo Docker completo.

La [revisión R-20](evidence/2026-11-11-d094-reproducibility/R20_REVIEW_REQUIRED.json) sigue `accepted: false`: 39 CVE H/C residuales, conjunto conservador de 41 CVE, 18 adiciones contrastadas con Debian. Caducidad propuesta 18/11/2026 00:00 Europe/Madrid, sin aceptación automática. Faltan CI/revisión de publicación, decisión explícita sobre estos artefactos y ensayo Docker completo. R-23 separado, A-S3 actual NO-GO formal, TFG-A IN PROGRESS; AWS bloqueado.

## Registro histórico — 02/11/2026

**Imágenes: PASS técnico; cierre formal NO-GO.** Candidato `2539635`: nueve alertas GitHub cubiertas en las versiones corregidas, 174 unitarios + 35 integración + 44 frontend PASS, lint/tipos/build PASS con Node24.22.2, Playwright 9 PASS / 6 omisiones previstas. Cuatro imágenes exactas: 0 H/C corregibles y 0 secretos. Auditoría npm producción: 0; completa: 0 H/C y 16 entradas Moderate del mismo advisory minimatch.

[R-20 propuesto](evidence/2026-11-02-security-alerts/R20_PROPOSED_DECISION.json), `accepted: false`: 23 CVE conservadores / 21 H/C, nueva SQLite High sin fix Bookworm. Caducidad propuesta 09/11/2026 00:00 Europe/Madrid; sin renovación o transferencia automática. R-23: advisory retirado, disposición independiente pendiente. Faltan CI/revisión del reemplazo, aprobación residual vigente, ensayo conjunto Docker/persistencia/recovery y A-S4 humana. A-S3 actual NO-GO, TFG-A IN PROGRESS y AWS BLOCKED. [Evidencias y límites](evidence/2026-11-02-security-alerts/README.md).

## Registro histórico — 27/10/2026

**Gate de imágenes técnico PASS; gate formal NO-GO.** El candidato `64c38c2` corrige Next/Zod/Vitest, incorpora el cambio Node de #82 y fija OpenSSL Bookworm sin modificar Maven/Spring. Cuatro imágenes exactas: 0 H/C corregibles y 0 secretos; D094 y reproducibilidad PASS. Unitarios 174, integración 35, frontend 44, lint/tipos/build PASS; Playwright 9 PASS / 6 omisiones previstas con API interceptada.

[R-20 propuesto](evidence/2026-10-27-local-security/R20_PROPOSED_DECISION.json), `accepted: false`: 25 CVE conservadores (23 H/C) / 137 asociaciones, dos asociaciones Medium GnuTLS nuevas, caducidad propuesta 03/11/2026 00:00 Europe/Madrid, sin aceptación heredada. Quedan decisión independiente sobre undici de desarrollo, CI de publicación, aceptación explícita de R-20 y ensayo Docker completo/persistencia/recovery del conjunto exacto. R-23 OPEN independiente; A-S3 actual NO-GO; A-S4/TFG-A IN PROGRESS; AWS BLOCKED. [Resultados y límites](evidence/2026-10-27-local-security/README.md).

## Registro histórico — 22/10/2026

**R-20 EXPIRED; nueva ejecución local NO-GO hasta decisión explícita y preflight.** El candidato `641c09e` corrige Go/gosu y Vite; cuatro IDs exactos dan 0 H/C corregibles y 0 secretos, D094 y su repetición PASS. Se mantienen 26 CVE conservadores / 137 identidades, sin nuevas filas H/C respecto al corte 16/10. [Propuesta y evidencia](evidence/2026-10-22-security-go-vite/README.md), `accepted: false`. La integración completa y el ensayo Docker/RBAC/Flyway/persistencia/recovery del nuevo conjunto siguen pendientes. A-S3 conserva su cierre histórico; no se declara certificado formalmente este candidato. A-S4/TFG-A IN PROGRESS, R-23 OPEN y AWS BLOCKED.

## Registro histórico — 16/10/2026

**R-20 ACCEPTED / TEMPORARY / LOCAL-SYNTHETIC; A-S3 cerrado; A-S4 y TFG-A IN PROGRESS; AWS BLOCKED.** Aprobación explícita de 26 CVE conservadores / 137 identidades actuales para los cuatro índices y manifiestos locales exactos, con datos sintéticos, hasta **19/10/2026 00:00 Europe/Madrid**; sin renovación ni transferencia automática. Escaneo 16/10: 0 H/C corregibles y 0 secretos. Hay 24 CVE H/C; los otros dos quedan por debajo de ese umbral, con severidad distinta por distribución. R-23 sigue OPEN independiente. [Decisión y evidencia](evidence/2026-10-16-r20-local-acceptance/README.md).

La aprobación no es un escaneo nuevo ni corrige vulnerabilidades. El ensayo técnico conserva su fecha 14/10; el PDF de memoria está congelado en ese corte y se acompaña de la decisión actual. Guion inglés actualizado; ensayo oral humano, grabación narrada y revisión académica pendientes. Las secciones fechadas siguientes son historia. No se autoriza AWS ni una ampliación del producto.


## Registro histórico del 14 de octubre de 2026

**R-20 ACCEPTED TEMPORARILY; A-S3 COMPLETE local académico; A-S4 IN PROGRESS; TFG-A IN PROGRESS; AWS BLOCKED.** Aceptación explícita para los cuatro índices/manifiestos locales y el conjunto conservador de 25 CVE del 13/10, exclusivamente datos sintéticos, hasta 16/10/2026 00:00 Europe/Madrid; sin renovación ni transferencia. Escaneo independiente 14/10:0H/C corregibles y 0 secretos, 23 CVE H/C más dos GnuTLS conocidas ahora LOW y sin fix. R-23 OPEN independiente. [Acta y evidencia](evidence/2026-10-14-r20-acceptance/A_S3_CLOSURE_RECORD.md). Las secciones anteriores fechadas se conservan como historia y no sustituyen esta decisión.

## Registro histórico tras #68 — 13/10/2026

Main `c69f682` integrado y CI 10/10 PASS. Cuatro imágenes locales identificadas contra el runtime del 09/10. Escaneos completos del 13/10: 0 H/C corregibles, 0 secretos y 25 CVE residuales / 119 filas. La aceptación R-20 anterior caducó; [propuesta actual](evidence/2026-10-13-main-closure/R20_CURRENT_PROPOSAL.md) pendiente, `accepted: false`. R-23 OPEN independiente. A-S3 formal pendiente de decisión; A-S4 ensayo/narración/tutor pendientes; TFG-A IN PROGRESS y AWS bloqueado. [Registro verificable](evidence/2026-10-13-main-closure/README.md). Las secciones fechadas anteriores se conservan como historia, sin aceptación vigente por inferencia.

## Post-merge verification - 2026-10-13

PR64 is merged into main `0797671e06baa2b20f8ce5a842ac04140d84e591`; its tree equals the tested a931601 candidate. Fresh main CI:10/10 checks PASS. The four retained local image IDs/origins/rootfs match the runtime evidence dated 09/10; CI-built images remain separately identified.

Fresh full four-image scans:0 fixable High/Critical and0 secrets at all severities. Residuals now total25 unique CVEs/119 package rows, including two added GnuTLS CVEs. R-20's historical authorization expired 09/10; the23-CVE accepted:false proposal does not automatically cover this delta. R-23 remains OPEN independently; production npm audit 0 and full development audit 5 High. No upgrade or new functional runtime is claimed.

**A-S3 formal: PENDING applicable explicit risk decision and publication review; A-S4: PENDING; TFG-A: IN PROGRESS; AWS: BLOCKED.** The current record supersedes dated state claims below while preserving historical evidence and receipts. See [post-merge verification](evidence/2026-10-13-postmerge-certification/README.md).

**A-S2 technical GO / formal GO for the exact local synthetic security record. TFG-A IN PROGRESS. A-S3 authorized for evidence/versioning only.**

| Control                                               | Result                                                                         |
| ----------------------------------------------------- | ------------------------------------------------------------------------------ |
| Backend / frontend / PostgreSQL fixable High/Critical | 0 / 0 / 0, exact frozen images                                                 |
| Secrets                                               | 0 source/history/images; new publication separately verified at all severities |
| Backend unit / integration / frontend                 | 174 / 35 / 41 PASS in bound prior regression                                   |
| Docker/RBAC/Flyway/V3/persistence/readiness/recovery  | PASS in bound exact-image regression                                           |
| Playwright                                            | 9 PASS / 6 intentional skips                                                   |
| R17 / R19 / authorized corrected R21 / R22            | CLOSED                                                                         |
| R20                                                   | ACCEPTED / TEMPORARY / LOCAL-SYNTHETIC — 23 conditional OS CVEs                |
| R23                                                   | OPEN / NO FIX AVAILABLE — independent disposition APPROVED; not closed         |
| A-S2 technical / formal                               | GO / GO                                                                        |
| A-S3                                                  | ACTIVE — documentation, versioning, evidence, PR/CI preparation only           |
| A-S4 / TFG-A COMPLETE / AWS                           | Later / false / blocked                                                        |

The [owner authorization](evidence/2026-10-06-a-s2-acceptance/owner-authorization.json), [R20 acceptance](evidence/2026-10-06-a-s2-acceptance/r20-current-acceptance.json), [R23 disposition](evidence/2026-10-06-a-s2-acceptance/r23-approved-open-disposition.json) and [closure index](evidence/TFG_A_SECURITY_CLOSURE_GATE_ACCEPTED_2026-10-06.json) bind this gate. The earlier [R21/R22 pack](evidence/2026-10-06-r21-r22/README.md) supplies runtime/scanner evidence; [applicability](R20_APPLICABILITY_REVIEW.md) supplies the individual residual assessment. No new regression or image rebuild is claimed in this documentation-only closure.

Exclusive expiry **2026-10-09T00:00:00+02:00 Europe/Madrid = 2026-10-08T22:00:00Z**; no renewal, extension or future-image transfer. Local synthetic only; no AWS, production, real data or public/pilot exposure. Zero fixable H/C and zero secrets plus the registered early-invalidation conditions remain mandatory. GO ceases to support operation at expiry/invalidation; the historical decision record remains preserved.

Full scans stay visible: frontend48High/1Critical, PostgreSQL63High/3Critical, source braces1High and full npm5High affected-package aggregates/one advisory. Formal GO is a bounded explicit decision, not absolute zero, universal non-exploitability, TFG-A completion, accepted release commit, hosted CI pass or institutional certification. No further upgrade or PR57–59 merge is authorized. [A-S3](A_S3_EVIDENCE_VERSIONING.md) records the next version/evidence boundary.
