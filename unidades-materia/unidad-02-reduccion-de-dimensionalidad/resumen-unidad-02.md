# Resumen de la Unidad 2 — Reducción de dimensionalidad

La unidad va de PCA lineal a variedades y modelos de variables latentes. Sus cuatro clases tienen presentación y resumen; la grabación de la clase 9 aún falta en este equipo.

- [Clase 7 — fundamentos de PCA](clase-07-2026-11-27-pca/resumen-clase-07.md)
- [Clase 8 — PCA práctico y kernel PCA](clase-08-2026-11-30-pca-practico-y-kernel/resumen-clase-08.md)
- [Clase 9 — MDS, Isomap y t-SNE](clase-09-2026-12-03-variedades/resumen-clase-09.md)
- [Clase 10 — PCA probabilístico, análisis factorial e ICA](clase-10-2026-12-04-variables-latentes/resumen-clase-10.md)

## Decisiones esenciales

1. Centrar siempre y estandarizar cuando las escalas no son comparables.
2. Elegir `k` por el propósito, no por una regla aislada.
3. Interpretar scores y cargas por separado.
4. Medir la información perdida mediante varianza y reconstrucción.
5. Usar métodos no lineales sólo cuando hay evidencia de estructura curva y el tamaño del conjunto lo permite; medir la calidad local y global de la proyección.
6. Distinguir máxima varianza (PCA), covarianza compartida y ruido por variable (análisis factorial), y fuentes independientes no gaussianas (ICA).

PCA es una representación lineal óptima en error cuadrático para un rango dado; no garantiza conservar grupos, vecindades ni variables útiles para cualquier tarea posterior. El [Miniproyecto 2](https://github.com/CursosFMAT/Aprendizaje_No_Supervisado/blob/main/Miniproyecto_2/Miniproyecto2-Eigenfaces_GMM.pdf) conecta PCA con GMM en rostros de Olivetti y figura como entrega del 15 de diciembre de 2026.
