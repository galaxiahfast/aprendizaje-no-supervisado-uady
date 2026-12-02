# Resumen de la clase 4 — Mezclas gaussianas

Un modelo de mezclas gaussianas (GMM) supone que los datos provienen de varias distribuciones normales multivariadas. A diferencia de k-medias, produce pertenencias probabilísticas y permite grupos elípticos.

## Componentes del modelo

- `pi_k`: peso o probabilidad previa del componente.
- `mu_k`: vector de medias.
- `Sigma_k`: matriz de covarianza.
- Responsabilidad: probabilidad posterior de que una observación pertenezca al componente `k`.

## Algoritmo EM

En el paso E se calculan las responsabilidades con los parámetros actuales. En el paso M se actualizan pesos, medias y covarianzas usando esas responsabilidades. La verosimilitud no disminuye, pero puede converger a un óptimo local.

## Covarianzas

`spherical` impone una varianza por componente; `diag` permite una por variable; `tied` comparte una matriz; `full` aprende una matriz completa por componente. Más flexibilidad implica más parámetros y riesgo de sobreajuste.

AIC y BIC comparan ajuste y complejidad; valores menores son preferibles. BIC penaliza más la complejidad y suele usarse para elegir número de componentes y tipo de covarianza.

K-medias aparece como un caso límite de GMM con covarianzas esféricas iguales y asignaciones duras.
