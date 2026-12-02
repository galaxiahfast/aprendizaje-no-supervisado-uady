# Apuntes — Fundamentos, escalamiento y distancias

## Escalamiento

- Estandarización: `z = (x - media) / desviación`.
- Min-max: `x' = (x - mínimo) / (máximo - mínimo)`.
- Escala robusta: usa mediana y rango intercuartílico.
- Normalización por fila: útil cuando importa la dirección del vector, no su magnitud.

Conviene aplicar transformaciones como logaritmo, Box-Cox o Yeo-Johnson cuando hay asimetría fuerte. La transformación debe aprenderse sólo con los datos de entrenamiento en un flujo predictivo.

## Métricas rápidas

| Métrica | Cuándo usarla | Cuidado principal |
| --- | --- | --- |
| Euclidiana | Variables continuas comparables | Sensible a escala y atípicos |
| Manhattan | Alta dimensión o trayectorias por ejes | Sigue dependiendo de la escala |
| Mahalanobis | Variables correlacionadas | Requiere covarianza estable |
| Coseno | Texto y vectores dispersos | Ignora magnitud |
| Jaccard | Presencia/ausencia | No trata igual coincidencias de ceros |
| Hamming | Variables binarias/categóricas | Todos los desacuerdos pesan igual |
| Gower | Datos mixtos | Hay que definir bien tipos y pesos |

La familia de Minkowski es `d(x,y) = (sum |x_j-y_j|^p)^(1/p)`: `p=1` produce Manhattan, `p=2` Euclidiana y `p -> infinito` Chebyshev.

## Maldición de la dimensionalidad

- Las observaciones quedan lejos unas de otras.
- La diferencia relativa entre el vecino más cercano y el más lejano disminuye.
- Se necesita mucha más información para cubrir el espacio.
- Mitigación: selección de variables, PCA, regularización, métricas adecuadas y conocimiento del dominio.
