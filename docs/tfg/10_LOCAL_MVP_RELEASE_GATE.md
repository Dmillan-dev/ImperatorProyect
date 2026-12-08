# Entrega local de IMPERATOR

**A-S3 COMPLETE para la fuente funcional `7cfc02e` y los cuatro digests aceptados. A-S4 PENDING. TFG-A IN PROGRESS. AWS NOT AUTHORIZED.** Revisión 08/12/2026.

La [certificación actual](../operations/local-certification.json) enlaza fuente, imágenes, CI, decisiones y ensayo real. El primer fallo de descargas Jackson y su reintento correcto se conservan; no se cambiaron versiones ni checksums.

| Criterio A-S3 | Evidencia actual |
| --- | --- |
| Fuente revisada | Main `7cfc02eb1af903450eb42d073026ee9804ce027e`, checkout limpio durante el ensayo |
| CI | 11 checks finales PASS; [recibo](evidence/2026-12-08-local-certification/ci-main.json) |
| Seguridad de imágenes | 0 H/C corregibles y 0 secretos; base almacenada del 7/12; límites visibles |
| R-20 | [Aprobado explícitamente](../operations/r20-decision.json), hasta 15/12/2026 00:00 Europe/Madrid; local/sintético |
| R-23 | [OPEN / DISPOSITION REVIEWED](../operations/r23-disposition.json), sin cierre ni cambio de braces |
| API/UI y roles | [Recorrido real](evidence/2026-12-08-local-certification/browser.json), sin interceptores |
| Flyway y datos | V1-V3, 30 Evidence y tres Ledger; permisos append-only |
| Persistencia/recovery | [PASS](evidence/2026-12-08-local-certification/rehearsal.json) tras recreación y caída de PostgreSQL |
| Limpieza del ensayo | Contenedores y material privado retirados; volumen sintético conservado |

La publicación documental tiene su propio CI y revisión. Las imágenes reconstruidas por CI y futuras imágenes no heredan la aceptación ni el ensayo. La fuente original de construcción de cada imagen queda en los registros del 7/12.

## Lo que falta para TFG-A

1. Revisar la memoria actual y la trazabilidad académica.
2. Medir un ensayo humano de doce minutos en inglés.
3. Grabar pantalla con voz y revisar íntegramente audio, imagen, cifras y ausencia de secretos.
4. Registrar duración/hash/QA y obtener revisión académica en el [formulario actual](../operations/human-defense-review.md).
5. Verificar los criterios de terminado antes de declarar TFG-A COMPLETE.

La aceptación caduca sin renovación. Un cambio de imágenes, configuración, alcance o inventario obliga a revisión antes de ejecutar. AWS requiere R-04/R-05, identidad, costes y autorizaciones separadas. [Registros históricos](evidence/2026-10-14-r20-acceptance/README.md).
