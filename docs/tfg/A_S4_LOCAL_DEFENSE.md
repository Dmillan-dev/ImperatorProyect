# A-S4 - Memoria y defensa local

**A-S3 COMPLETE para `7cfc02e`; A-S4 PENDING; TFG-A IN PROGRESS.** La [certificación del 8/12](../operations/local-certification.json) y R-20 vigente permiten la reproducción local sintética de los digests aceptados. AWS permanece fuera de alcance.

## Material para usar

- [Memoria editable actual](08_LOCAL_MVP_MEMORY.md) y edición PDF actual en `docs/operations/IMPERATOR_Memoria_TFG_Local_Revisada.pdf`.
- [Guion inglés de doce minutos](09_DEFENSE_SCRIPT_12_MIN.md). Los 720 segundos son planificación, no una medición humana.
- [Cinco capturas y clip técnico actual](evidence/2026-12-08-local-certification/). Proceden de API/UI reales del 8/12. El clip no tiene narración y no sustituye la defensa.
- [Trazabilidad](03_TRACEABILITY_MATRIX.md), [mapa DAM](11_DAM_MEMORY_DELIVERY.md) y [formulario humano](../operations/human-defense-review.md).

El PDF del 14/10 y todos sus receipts se conservan intactos como historia. No se inventan tutor, fecha de entrega o aprobación académica.

## Ensayo operativo

Usar un checkout limpio y los prerrequisitos de la [guía operativa](../operations/README.md):

```powershell
.\scripts\imperator.ps1 -Mode Status
.\scripts\imperator.ps1 -Mode Rehearse
```

El segundo comando usa imágenes existentes, fixture HTTPS/JWKS local, datos sintéticos y secretos efímeros. Verifica roles, Flyway, privilegios, persistencia y recuperación y retira sus contenedores al terminar. No deja una aplicación viva para la exposición. Las capturas/clip resultantes se pueden mostrar como reproducción identificada del ensayo técnico. Antes de repetir, verificar la vigencia R-20; caduca el 15/12/2026 a las 00:00 de Madrid.

## Trabajo humano

1. Practicar el guion en inglés con cronómetro, registrando la duración y desviaciones reales.
2. Grabar tu pantalla y tu voz con un grabador local. Identificar cuándo se muestra material previamente registrado.
3. Reproducir el archivo completo: voz inteligible, texto legible, roles/cifras coherentes y ausencia de secretos/notificaciones.
4. Registrar archivo, SHA256, duración, idioma y QA en el formulario. Obtener revisión académica y resolver observaciones.

La narración automática no acredita un ensayo oral humano. A-S4 y TFG-A permanecen pendientes hasta verificar estos resultados. R-23 sigue abierto con disposición aprobada; la aceptación de riesgo no sustituye la revisión académica.
