# Resumen de la Unidad 1 — Algoritmos de agrupamiento

## Mapa de métodos

| Método | Estructura favorecida | Parámetros principales | Fortaleza |
| --- | --- | --- | --- |
| k-medias | Compacta y esférica | `k`, inicialización | Rápido y fácil de interpretar |
| Jerárquico | Depende del enlace | enlace, métrica, corte | Explora varias escalas |
| GMM | Elíptica y probabilística | componentes, covarianza | Pertenencia suave e incertidumbre |
| DBSCAN/HDBSCAN | Regiones densas, formas libres | vecindad y tamaño mínimo | Ruido y grupos no convexos |
| Espectral | Conectividad en un grafo | afinidad, vecinos, `k` | Estructura no convexa compleja |

## Sesiones

- [Clase 2 — k-medias](clase-02-2026-11-19-k-medias/resumen-clase-02.md)
- [Clase 3 — agrupamiento jerárquico](clase-03-2026-11-20-agrupamiento-jerarquico/resumen-clase-03.md)
- [Clase 4 — mezclas gaussianas](clase-04-2026-11-23-mezclas-gaussianas/resumen-clase-04.md)
- [Clase 5 — densidad y espectral](clase-05-2026-11-24-densidad-y-espectral/resumen-clase-05.md)
- [Clase 6 — validación e interpretación](clase-06-2026-11-26-validacion-de-agrupamientos/resumen-clase-06.md)

## Estrategia de comparación

Preprocesar una vez de manera justificada, ajustar varios métodos sin consultar etiquetas reales, seleccionar parámetros con evidencia interna y estabilidad, y sólo al final realizar validación externa. La recomendación debe relacionar resultados con los supuestos geométricos del método.
