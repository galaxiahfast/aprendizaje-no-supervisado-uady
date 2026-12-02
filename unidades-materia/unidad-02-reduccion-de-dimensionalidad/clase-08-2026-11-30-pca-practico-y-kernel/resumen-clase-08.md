# Resumen de la clase 8 — PCA práctico y kernel PCA

La sesión profundiza en la elección del número de componentes, la interpretación de cargas y las variantes de PCA para relaciones no lineales o conjuntos grandes.

## Elección de componentes

- Varianza acumulada: conservar un umbral justificado, por ejemplo 80 %, 90 % o 95 %.
- Gráfica scree/codo: buscar dónde los eigenvalores dejan de caer con rapidez.
- Criterio de Kaiser: conservar eigenvalores mayores que 1 cuando se usa la matriz de correlación.
- Análisis paralelo: comparar eigenvalores reales con los obtenidos en datos aleatorios.

La elección final depende del uso: visualización, compresión, reconstrucción o entrada a otro modelo.

## Kernel PCA

Aplica PCA en un espacio de características implícito mediante un kernel. El kernel RBF puede desplegar estructuras curvas; `gamma` controla la escala de vecindad. Sus costos de memoria son aproximadamente cuadráticos y la reconstrucción/interpretación es menos directa.

## Escalabilidad

Randomized SVD aproxima componentes dominantes; IncrementalPCA procesa lotes; TruncatedSVD trabaja bien con matrices dispersas y no exige centrar explícitamente.

Una buena práctica compara varianza, reconstrucción, tiempo y utilidad posterior, no sólo una imagen atractiva en dos dimensiones.

## Aclaraciones de la sesión

- Cambiar de base no pierde información si se conservan todas las componentes; la pérdida aparece al descartar componentes.
- Cada componente es una combinación lineal de las variables originales.
- Una proyección llamativa puede inducir a encontrar patrones inexistentes; conviene evitar la apofenia y respaldar la lectura con métricas.
- Correlación y cargas compartidas no implican causalidad.
- Kernel PCA facilita estructuras no lineales, pero reduce la interpretación directa que sí ofrecen las cargas de PCA lineal.
