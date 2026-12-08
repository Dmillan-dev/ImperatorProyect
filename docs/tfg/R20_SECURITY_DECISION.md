# R-20 - Decisión de seguridad local

**ACCEPTED / TEMPORARY / LOCAL-SYNTHETIC**, por aprobación explícita de Daniel Millan Perez el 08/12/2026. [Registro vigente](../operations/r20-decision.json).

| Condición | Valor |
| --- | --- |
| Artefactos | Exclusivamente los cuatro índices/manifiestos de plataforma enumerados en el registro |
| Alcance | Local, datos sintéticos, sin exposición pública |
| Residual | 35 CVE H/C / 108 asociaciones; conjunto conservador 40 CVE / 193 asociaciones |
| Gates | 0 H/C corregibles y 0 secretos en el escaneo de alcance documentado |
| Caducidad exclusiva | **15/12/2026 00:00 Europe/Madrid (UTC+01:00)**; 14/12/2026 23:00 UTC |
| Renovación/transferencia | No automáticas; excluye imágenes futuras y de CI |
| Excluido | AWS, producción y datos reales |

El escaneo offline del 8/12 usa bases del 7/12; la aprobación no implica un nuevo escaneo, corrección de los residuales ni inexplotabilidad. Permanecen explícitos los Medium y el límite nativo Zstandard/Node. Los cambios de configuración, entradas, imágenes, fixes/findings o caducidad invalidan el uso y exigen revisión.

[Ensayo completo y cierre A-S3](../operations/local-certification.json). [R-23](../operations/r23-disposition.json) permanece OPEN / DISPOSITION REVIEWED por aprobación independiente. A-S4 humana y la revisión académica siguen pendientes.

La [propuesta previa](evidence/2026-12-07-security-closure/R20_REVIEW_REQUIRED.json) conserva `accepted:false` como evidencia histórica. No se reescriben decisiones o receipts anteriores. El fallo de descarga CI se investigó y el reintento pasó sin cambiar hashes; no se incorporó a la aceptación residual.
