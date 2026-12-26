# Operar IMPERATOR

**Una entrada: `scripts/imperator.ps1`.** El producto conecta evidencia, recomendación determinista, revisión humana y un Ledger append-only. El caso DRC-AOA-001 permite explicar quién decidió, con qué pruebas y qué valor simulado se validó. No añade una app móvil ni otro backend.

## Estado actual - 26/12/2026

[PR #110](https://github.com/Dmillan-dev/ImperatorProyect/pull/110) prepara el candidato de seguridad: cuatro imágenes exactas con 0 H/C corregibles y 0 secretos, 176 unitarios + 35 integración + 44 frontend PASS. La CI del código está en 11/11 PASS; el commit final documental requiere sus propios checks. [Inventario y recorrido MVP](security-update-20261226.json).

**R-20 caducó el 15/12/2026.** El receipt conserva la decisión histórica y el operador seguirá rechazando su uso caducado o transferido. Las 41 CVE residuales actuales no quedan aceptadas por esta actualización. Antes del ensayo completo hay que revisar aplicabilidad y aprobar explícitamente una decisión para estos digests y su caducidad. A-S4 y las autorizaciones AWS siguen pendientes. Las pruebas sintéticas aisladas del parche no constituyen una nueva certificación de cuatro roles.

## Certificación histórica del 08/12/2026

- Fuente funcional congelada: main `7cfc02e`; #96 y #100 integradas. CI final 11/11 PASS tras repetir el run de seguridad, sin cambiar versiones ni checksums Jackson.
- Ensayo real PASS: API/UI, cuatro roles, Flyway V1-V3, permisos, persistencia y recuperación. Contenedores/material privado retirados; volumen sintético conservado. [Certificación](local-certification.json).
- Cuatro imágenes exactas: 0 H/C corregibles y 0 secretos con base almacenada del 7/12. Residual condicionado: 35 CVE H/C / 40 conservadores, no declarados corregidos o inexplotables.
- [R-20 aprobado](r20-decision.json) hasta **15/12/2026 00:00 Europe/Madrid (UTC+01:00)**, exclusivamente local/sintético. R-23 sigue [OPEN / DISPOSITION REVIEWED](r23-disposition.json) por decisión independiente.
- **A-S3 COMPLETE para esa versión; A-S4 PENDING; TFG-A IN PROGRESS.** [Memoria y defensa](../tfg/A_S4_LOCAL_DEFENSE.md). R-04/R-05, identidad y coste todavía impiden AWS.

La ruta del usuario `D:/01_Development/ImperatorProyect` enlaza físicamente a `D:/Imperator`; ambas pueden aparecer en Git/logs. Usar un checkout limpio de la versión certificada; el directorio antiguo conserva 24 modificaciones y dos entradas sin seguimiento.

## Tres comandos

Desde el checkout limpio de entrega:

```powershell
.\scripts\imperator.ps1 -Mode Status
.\scripts\imperator.ps1 -Mode Offline
.\scripts\imperator.ps1 -Mode Rehearse
```

`Status` lee las imágenes y la decisión: no arranca servicios. `Offline` reescanea las cuatro imágenes con Trivy sin red y su base almacenada; después comprueba formato, esquema y planes mock de Terraform con el proveedor ya almacenado, sin backend remoto, credenciales ni descargas. Un PASS de esas pruebas no autoriza desplegar.

`Rehearse` exige R-20 aceptado, aprobador/fecha, caducidad exclusiva con zona y los cuatro índices/manifiestos exactos. Rechaza una aceptación caducada o transferida. Después verifica DRC-AOA-001 con API/UI reales y cuatro roles, Flyway V1-V3, permisos append-only, persistencia tras recreación y readiness/recovery. Usa imágenes existentes, `--no-build --pull never`, secretos efímeros y proveedores desactivados. Al terminar retira sus contenedores/fixture y material privado, conservando el volumen sintético y resultados públicos en `build/imperator-local-*/`.

El runner tiene una ejecución positiva registrada del 8/12. Lee la decisión aprobada `r20-decision.json` por defecto. Un ensayo posterior volverá a comprobar la caducidad y los digests; las imágenes futuras no heredan la aceptación. El clip técnico sin voz es material de apoyo, no una defensa humana de doce minutos.

Prerrequisitos locales: Docker Desktop, Python 3.10+; para el ensayo, `cryptography`, Node 24 y herramientas Playwright de frontend. Si no están instaladas, solo se permite usar una caché existente:

```powershell
cd frontend
npm ci --offline --ignore-scripts --no-audit --fund=false
```

No descargar paquetes, imágenes o proveedores al ejecutar estas operaciones offline. Terraform requiere 1.16.3 y el mirror local de AWS 6.65.0. Puede indicarse con `IMPERATOR_TF_PROVIDER_MIRROR`. Trivy necesita su imagen fijada y base ya locales (`IMPERATOR_TRIVY_CACHE` si no se autodetecta). El operador no configura una cuenta AWS.

## Qué carpeta usar

| Ruta | Utilidad |
| --- | --- |
| `backend-java/` | Dominio, casos de uso y adaptadores Java existentes. |
| `frontend/` | Workspace de revisión de decisiones. |
| `database/migrations/` | Esquema PostgreSQL/Flyway. |
| `src/test/` | Tests activos; no son código duplicado para borrar. |
| `infra/docker/` | Runtime local. |
| `infra/aws/terraform/` | Infraestructura futura y pruebas offline. |
| `scripts/imperator.ps1` | Puerta operativa única. |
| `docs/tfg/evidence/` | Historia y receipts; se conservan. |
| `build/`, `output/`, `tmp/` | Generados/locales ignorados; no añadir en bloque. |

## AWS cuando corresponda

Destino existente: HTTPS ALB/ACM, ECS/Fargate para Next.js y Spring Boot, RDS PostgreSQL privado, ECR por digest, Secrets Manager, CloudWatch e IAM/OIDC. Conserva SQL, reglas de negocio y autorización. Lambda/DynamoDB supondrían una migración distinta.

1. Conservar la certificación A-S3 y vigencia R-20 para cualquier nueva ejecución; resolver un cambio antes de usarlo.
2. Memoria/defensa A-S4: doce minutos humanos en inglés, grabación con voz/QA y revisión académica.
3. Antes de AWS: reducir/verificar IAM (R-04), aprobar exactamente el plan que se aplicará y proteger publicación (R-05), validar identidad D101/D095, cuenta/región/DNS/TLS, presupuesto y teardown.
4. Autorizar preparación/publicación/plan de manera acotada; revisar el plan real y autorizar el piloto por separado. Esta guía no ejecuta esos pasos.

[Guía breve PDF](IMPERATOR_Guia_operativa_AWS.pdf) · [Estado autorizado](../project/PROJECT_STATUS.md) · [Artefactos y límites de seguridad](../tfg/evidence/2026-12-07-security-closure/README.md).

`validation.json` conserva el control anterior a estas aprobaciones. El registro actual es `local-certification.json`; los resultados y decisiones anteriores no se reescriben.

## Publicación segura antes de pasar de fase

[Auditoría actual](publication-security-audit.json): se revisan archivos versionados, historial, cuatro imágenes exactas y retirada del último runtime. Las reglas cubren `*.env`, credenciales, variables Terraform JSON, planes y copias de base de datos. Se mantienen visibles `.env.example`, migraciones SQL, lockfiles, código y documentos públicos.

Hay logs sintéticos versionados como evidencia histórica: su presencia es deliberada y se verifica con el scanner; `.gitignore` no los retira automáticamente. Los generados y secretos locales pertenecen a `build/`, `output/tfg/` o directorios privados ignorados. No añadirlos en bloque ni usar `--force` para introducir material privado.

Verificaciones reproducibles: `python -m unittest discover -s scripts/tests -v` y `python scripts/verify-publication-contexts.py`. El segundo exporta archivos desde scratch sin red, prueba canarios inertes, no construye imágenes del MVP y conserva el inventario Docker. Ningún check autoriza AWS o sustituye la defensa humana.
