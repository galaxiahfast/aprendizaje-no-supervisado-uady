# Unidad 3 — Detección de anomalías e integración

- [Clase 11 — métodos estadísticos y de densidad](clase-11-2026-12-07-y-08-anomalias/resumen-clase-11.md): dos encuentros, el 7 y el 8 de diciembre; LOF quedó pendiente.
- [Clase 12 — LOF, flujo integrador y cierre](clase-12-2026-12-10-flujo-integrador/resumen-clase-12.md): 10 de diciembre.

## Hilo conductor

La rareza puede depender de una variable, de una combinación de variables, de una región local, del contexto o de una secuencia. Por eso conviene distinguir el tipo de anomalía antes de elegir entre z robusta, IQR, Mahalanobis, KDE, GMM o LOF. Los detectores producen puntuaciones; el umbral y la acción requieren costos, capacidad de revisión y conocimiento del problema.

La clase de cierre muestra que preparar, reducir, agrupar y detectar son decisiones relacionadas. Una etapa adicional puede ayudar o perjudicar. Cuando existen etiquetas de prueba, se reservan para evaluar el orden de las puntuaciones mediante ROC-AUC, precisión promedio y precisión@`k`. Las alertas deben auditarse entre grupos: un grupo legítimo poco representado puede parecer anómalo sólo por su menor densidad.

La evaluación final vigente es un **examen teórico sobre agrupamiento y reducción de dimensionalidad**, que sustituyó al Miniproyecto 3. Su PDF se conserva sólo localmente y no se ha resuelto.
