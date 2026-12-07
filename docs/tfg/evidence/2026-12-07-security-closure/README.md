# Parche local de seguridad — 7 diciembre 2026

Main sigue en **`90a6af8`** (#95). La [PR #96](https://github.com/Dmillan-dev/ImperatorProyect/pull/96) incorpora el parche acotado y la higiene revisada en noviembre. Las imágenes nuevas se construyen desde **`78dc5831a3a7723da570464c767eab9c4aeff711`**; `2b6ae56` recupera únicamente URLs de descarga de Flyway, con versiones y hashes idénticos. [Correspondencia de publicación](PUBLICATION_INPUT_CORRESPONDENCE.json).

**Gate técnico de las cuatro imágenes: PASS. A-S3: BLOCKED. A-S4: PENDING. TFG-A: IN PROGRESS. R-20: NO CURRENT ACCEPTANCE. AWS: NOT AUTHORIZED.** El merge de código no acepta riesgos ni certifica una defensa.

## Qué se corrige

| Hallazgo | Corrección acotada |
| --- | --- |
| Dependabot #42, CVE-2026-140008 / GHSA-cf2h-pxjq-68xw | `minimatch` 11.0.1 → 11.0.10 dentro del rango existente. No quedarse en 11.0.7: otras regresiones publicadas afectan a los parches intermedios; 11.0.10 corrige también el advisory de caché. Su dependencia obligatoria `@isaacs/nonrecursive-glob-match` pasa 1.0.1 → 1.1.0. |
| npm audit: cross-spawn Critical/High | `cross-spawn` 7.0.6 → 7.1.1, compatible con sus rangos actuales, para los tres advisories registrados. |
| Debian PAM CVE-2025-6020 | Los cuatro paquetes PAM instalados pasan a 1.5.2-6+deb12u3, respetando la predependencia configurada de modules-bin. |
| Debian Zstandard CVE-2026-124851 | `libzstd1` y `zstd`, donde estaban instalados, pasan a 1.5.4+dfsg2-5+deb12u1. |
| Debian zlib CVE-2026-85091 | `zlib1g` pasa a 1:1.2.13.dfsg-1+deb12u1. |
| Construcciones Ubuntu 404/hash incorrecto | Backend/Flyway recuperan los mismos cuatro paquetes OpenSSL desde el snapshot oficial Ubuntu del 20/11. Versiones y SHA256 no cambian. |

[Lockfile: exactamente tres registros transitivos](npm-lock-patch.json); `package.json`, dependencias directas y overrides intactos. [Paquetes Debian](bookworm-security-packages.json): índice HTTPS oficial, SHA256 de cada paquete comprobado; no se afirma validación independiente de firma InRelease. [Backend snapshot](ubuntu-snapshot-recovery.json), [Flyway snapshot](migration-snapshot-recovery.json). No se relajan checksums, enforcer ni escaneos.

Se conservan Node 24.22.3, Java 21, Spring, Maven 3.9.16, PostgreSQL 18.6, Go/gosu y Bookworm. No hay cambios funcionales, de esquema, Terraform, workflows o arquitectura.

Fuentes primarias: [minimatch High](https://github.com/advisories/GHSA-cf2h-pxjq-68xw), [caché corregida en 11.0.10](https://github.com/isaacs/minimatch/security/advisories/GHSA-3924-r96c-gp9w), [cross-spawn](https://github.com/advisories/GHSA-ghv9-86vm-4v8m), [segundo límite cross-spawn 7.1.1](https://github.com/advisories/GHSA-w3gc-668g-rf8f), [PAM Debian](https://security-tracker.debian.org/tracker/CVE-2025-6020), [Zstd Debian](https://security-tracker.debian.org/tracker/CVE-2026-124851), [zlib Debian](https://security-tracker.debian.org/tracker/CVE-2026-85091).

## Validación y límites

[Resumen](VALIDATION_SUMMARY.json): **174 unitarios + 35 integración + 44 frontend PASS**; formato/lint/tipos y build configurado PASS. [La integración se vincula al PostgreSQL nuevo](EXACT_POSTGRES_REGRESSION.json), con puerto solo loopback, datos sintéticos, secretos efímeros y tmpfs sin volumen persistente. El contenedor se detuvo y retiró al terminar. [Log](maven-exact-postgres.log).

[Playwright](playwright.log): **9 PASS / 6 omisiones previstas**, API interceptada. No acredita el ensayo completo de cuatro servicios ni la defensa humana. Se preservan las advertencias CSP/eval del servidor de desarrollo; no se debilita la política de producción. [Npm audit completo](npm-audit-final.json) y [producción](npm-audit-production-final.json): **0 vulnerabilidades**.

El primer intento de construcción encontró la predependencia PAM; se corrigió el orden sin forzar dpkg. El build local inicial de Next encontró permisos de configuración del host; el [build configurado autorizado](frontend-build-authorized.log) pasó. Los archivos Next generados se restituyeron a su blob Git, sin publicarlos como código nuevo. Las construcciones usan archivos Git inmutables, no el checkout antiguo con modificaciones.

## Cuatro imágenes exactas

[Índices, manifiestos, RootFS, fuentes y comandos](candidate-images.json). Frontend y PostgreSQL son nuevos; backend y migration se conservan con [correspondencia de entradas](RETAINED_INPUT_CORRESPONDENCE.json). Un cambio de URL verificada no se presenta como una construcción nueva ni demuestra identidad con CI.

| Componente | ID local abreviado | H/C corregibles | Secretos | Filas H/C residuales |
| --- | --- | ---: | ---: | ---: |
| Backend retenido | `1de68d8ccd59` | 0 | 0 | 0 |
| Frontend nuevo | `3f2894adcc13` | 0 | 0 | 17 |
| Migration retenida | `cb87d9906327` | 0 | 0 | 0 |
| PostgreSQL nuevo | `41d22b6262bd` | 0 | 0 | 91 |

Informes completos de todas las severidades: [backend](scan/candidate-backend.json), [frontend](scan/candidate-frontend.json), [migration](scan/candidate-migration.json), [PostgreSQL](scan/candidate-postgres.json). [Base Trivy del 7/12](scan/database-metadata.json), [comandos](scan-commands.json), [antes](summary-baseline.json) y [después](summary-candidate.json). Los informes baseline completos se conservan localmente con [hashes](BASELINE_REPORT_HASHES.json). No se excluyen CVE para alcanzar el gate.

Dos construcciones PostgreSQL sin caché producen el mismo manifiesto runtime **`sha256:78a1ddc5ac4c3a20f98c6b03c6eb312aa1bfd4d9930cd0785b6226d500c380b3`**. Sus índices pueden diferir por procedencia. [Repetibilidad](POSTGRES_REPRODUCIBILITY.json). El script D094 valida hashes, familias completas, versiones instaladas y CVE corregidos; su CI del SHA final debe revisarse por separado.

## Decisión residual pendiente

[Revisión actual](residual-delta-review.json): **35 CVE H/C únicos / 108 asociaciones**, conjunto conservador **40 CVE / 193 asociaciones**. Inventario completo: **264 CVE y 19 identificadores adicionales**. No son métricas intercambiables.

Respecto al conjunto anterior de 42, PAM desaparece tras su parche. CVE-2026-78410 desaparece por [corrección de metadatos Debian](https://security-tracker.debian.org/tracker/CVE-2026-78410): Bookworm no contiene el código vulnerable; util-linux no se ha actualizado. No se atribuye esa retirada a una reparación del producto.

Hay límites explícitos: en migration, zlib conserva un finding **Medium corregible** y Zstandard un **Medium sin fix Ubuntu publicado**. Se registran tal cual; 0 H/C corregibles no equivale a 0 vulnerabilidades ni 0 fixes de cualquier severidad. [Revisión nativa Node](node-native-zstd-review.json): tanto 24.22.3 como 24.23.0 muestran cabeceras Zstd 1.5.7; no se establecen aquí el estado de backport ni la alcanzabilidad. El parche Debian no acredita la corrección de la copia nativa Node. Se conserva esa cuestión en la revisión y no se adopta #99 por inferencia.

[R-20](R20_REVIEW_REQUIRED.json) permanece **`accepted: false`**, sin aprobador ni caducidad nueva asignada. La aprobación anterior caducó el 19/10; ninguna propuesta posterior fue autorización. Se necesita decisión explícita para los cuatro digests y el inventario presente, con mitigaciones, límite local/sintético y timestamp exclusivo. No hay renovación automática, transferencia a futuras imágenes/CI ni autorización AWS/producción/datos reales. R-23 sigue independiente **OPEN / DISPOSITION REVIEW REQUIRED**.

## PR y limpieza

[Revisión de PR](PR_REVIEW.json): no fusionar lotes #92/#97 para resolver estos findings; diferir #98/#99. #96 reúne la corrección mínima y su evidencia: solo integrar tras revisar CI del HEAD final. La alerta #42 seguirá visible en main hasta merge y recálculo de Dependabot; no se descarta manualmente.

Docker conserva **las 23 imágenes anteriores protegidas** y las dos nuevas del candidato: **25 IDs**. No había más imágenes anteriores cuya eliminación pudiera demostrarse segura. Se retiró exclusivamente la imagen redundante de repetición por ID completo, con copia OCI verificada, sin fuerza ni poda. [Recibo](DOCKER_CLEANUP_RECEIPT.json), [inventario](docker-image-ls-after.jsonl). No se eliminaron volúmenes ni cachés de construcción, herramientas o imágenes de defensa.

[Limpieza de generados](GENERATED_FILES_CLEANUP.json): cuatro directorios de contextos extraídos/cachés creados por esta revisión, **381,940,104 bytes**. Se conservan archivos fuente Git/tar, informes, receipts y evidencias históricas. El checkout antiguo no se incorpora en bloque; sus modificaciones se preservan. Docker Desktop ya estaba iniciado y se deja así. Solo permanece el BuildKit previamente detenido; el contenedor temporal de integración se retiró.

## Publicación

Gitleaks de la copia exacta del staging: **0 secretos** ([reporte](gitleaks-publication.json)). [1.289 evidencias históricas](HISTORICAL_EVIDENCE_PRESERVED.json) mantienen sus bytes Git; los [268 enlaces locales](DOCUMENT_LINK_VALIDATION.json) resuelven. El check de whitespace completo de la PR devuelve Exit 2 solo en evidencias preservadas; documentos y archivos técnicos ordinarios devuelven Exit 0. [Validación](PUBLICATION_VALIDATION.json). La copia temporal usada para ese escaneo también se [retiró](PUBLICATION_SNAPSHOT_CLEANUP.json), conservando el índice/fuentes/originales.

## Camino al MVP y AWS

1. Revisar CI final e integrar #96; comprobar recálculo de #42. Decidir R-20 para estos artefactos, con R-23 separado.
2. Con preflight y decisión vigentes: ensayo completo DRC-AOA-001 sobre los mismos cuatro IDs, cuatro roles/RBAC, Flyway, persistencia y readiness/recovery; congelar evidencia y cerrar A-S3.
3. A-S4: memoria trazable, doce minutos humanos en inglés, grabación íntegra con voz/QA y revisión académica. Solo entonces verificar TFG-A COMPLETE.
4. [AWS readiness offline](../../06_LOCAL_VS_AWS.md): resolver R-03 ECR, R-04 IAM, R-05 aprobación del plan, D101/D095 y coste vigente. La propuesta móvil/API Gateway/Lambda/DynamoDB no es el repositorio actual; se recomienda conservar web/ALB/ECS-Fargate/RDS para evitar una reescritura.
5. Autorización acotada para preparación/bootstrap/publicación/plan y autorización separada para el piloto sobre el plan exacto y coste revisados. Esta operación no llama a AWS ni crea recursos.
