# Resumen de la Unidad 2 — Reducción de dimensionalidad

Hasta la sesión 8, la unidad se concentra en PCA y sus variantes.

- [Clase 7 — fundamentos de PCA](clase-07-2026-11-27-pca/resumen-clase-07.md)
- [Clase 8 — PCA práctico y kernel PCA](clase-08-2026-11-30-pca-practico-y-kernel/resumen-clase-08.md)

## Decisiones esenciales

1. Centrar siempre y estandarizar cuando las escalas no son comparables.
2. Elegir `k` por el propósito, no por una regla aislada.
3. Interpretar scores y cargas por separado.
4. Medir la información perdida mediante varianza y reconstrucción.
5. Usar kernel PCA sólo cuando hay evidencia de estructura no lineal y el tamaño del conjunto lo permite.

PCA es una representación lineal óptima en error cuadrático para un rango dado; no garantiza conservar grupos, vecindades ni variables útiles para cualquier tarea posterior.
