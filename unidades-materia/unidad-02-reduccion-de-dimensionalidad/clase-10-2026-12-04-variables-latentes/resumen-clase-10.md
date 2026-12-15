# Clase 10 — Modelos de variables latentes

**Fecha:** 4 de diciembre de 2026. **Material:** [presentación oficial](presentacion-variables-latentes.pdf), [laboratorio oficial](https://github.com/CursosFMAT/Aprendizaje_No_Supervisado/blob/main/Sesion_10/laboratorio_variables_latentes.ipynb) y grabación local (1 h 56 min, excluida de GitHub).

## La pregunta de la sesión

Se observan muchas variables, pero quizá unas pocas causas ocultas explican su variación conjunta. El modelo lineal general es `x = Wz + μ + ε`: `z` contiene las variables latentes, `W` indica cómo se mezclan para producir las observaciones y `ε` representa el ruido. El ejemplo de tres voces captadas por tres micrófonos ayuda a distinguir métodos: PCA encuentra direcciones de máxima varianza, pero no necesariamente las voces originales.

## PCA probabilístico

Supone `z ~ N(0, I)` y ruido isotrópico `ε ~ N(0, σ²I)`. Por tanto, `Cov(x) = WWᵀ + σ²I`: una parte de rango bajo más el mismo nivel de ruido en todas las variables. El espacio generado por `W` coincide con el subespacio principal de PCA, aunque sus ejes latentes pueden rotarse. En el ajuste de máxima verosimilitud, `σ²` es el promedio de los eigenvalores descartados. A diferencia de una proyección sin modelo de probabilidad, aquí puede calcularse la verosimilitud de datos nuevos y elegir el número de componentes `k` con validación.

Su límite principal es el supuesto de ruido igual en todas las variables. Si unas mediciones son mucho más ruidosas que otras, puede atribuir ese ruido a componentes adicionales y elegir un `k` demasiado alto.

## Análisis factorial

Mantiene `x = Wz + μ + ε`, pero permite una varianza de ruido distinta por variable: `Cov(x) = WWᵀ + Ψ`, donde `Ψ` es diagonal. Los factores explican la **covarianza compartida**; la diagonal de `Ψ` expresa la **unicidad**, la parte propia de cada variable. En datos estandarizados, la varianza de una variable se divide entre comunalidad y unicidad.

La solución no es única: `W` y `WR`, para una rotación `R`, producen la misma covarianza. Una rotación como **varimax** aprovecha esa libertad para obtener cargas más fáciles de interpretar, sin convertir los nombres asignados a los factores en hechos demostrados. En el ejemplo Wine, el profesor interpreta grupos de variables químicas mediante sus cargas y revisa cuáles conservan alta unicidad.

## ICA: componentes independientes

ICA busca recuperar fuentes independientes `s` a partir de mezclas `x = As`. Independencia es una condición más fuerte que ausencia de correlación. Tras centrar y blanquear los datos, ICA aprovecha la **no gaussianidad** para determinar la rotación que separa las fuentes. Si todas fueran gaussianas, esa rotación no sería identificable. El orden, el signo y la escala de las fuentes recuperadas son ambiguos; no son errores del algoritmo.

En el laboratorio de la «fiesta de cóctel», PCA blanqueado sólo decorrelaciona las mezclas, mientras FastICA recupera casi perfectamente las señales simuladas, hasta permutación y signo. Este ejemplo ilustra por qué el objetivo científico debe guiar la elección del método: máxima varianza, estructura compartida o fuentes independientes son metas diferentes.

## Comparación y práctica

- **PCA:** compresión, eliminación de ruido y preprocesamiento rápido; admite transformación inversa.
- **PCA probabilístico:** lo anterior con densidad y selección de `k` por verosimilitud, si el ruido isotrópico es plausible.
- **Análisis factorial:** factores interpretables y ruido específico por variable; el ajuste es iterativo.
- **ICA:** separación de fuentes independientes no gaussianas; no ordena sus componentes por varianza.
- **Métodos no lineales:** kernel PCA, Isomap o t-SNE pueden mostrar estructuras que los lineales no captan, pero su visualización e interpretación tienen otros límites.

El laboratorio elige `k` con log-verosimilitud de validación cruzada, interpreta factores de Wine y compara proyecciones de dígitos con métricas, no sólo con figuras. En la grabación del 4 de diciembre el Miniproyecto 2 aún estaba por definirse; el [enunciado vigente](https://github.com/CursosFMAT/Aprendizaje_No_Supervisado/blob/main/Miniproyecto_2/Miniproyecto2-Eigenfaces_GMM.pdf) se publicó después. La fecha de entrega debe consultarse allí y no deducirse de un comentario antiguo de la clase.
