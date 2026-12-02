# Resumen de la clase 1 — Introducción

La materia estudia cómo descubrir estructura en datos **sin una variable objetivo**. Los tres bloques principales son agrupamiento, reducción de dimensionalidad y detección de anomalías.

## Ideas centrales

- En aprendizaje supervisado se aprende una relación `X -> y`; en no supervisado sólo se dispone de `X`.
- El preprocesamiento forma parte del modelo: cambiar la escala o la métrica puede cambiar por completo los grupos encontrados.
- `StandardScaler` es una primera opción cuando las variables tienen unidades distintas; `RobustScaler` resiste mejor valores atípicos y `MinMaxScaler` conserva un intervalo fijo.
- Distancias principales: Euclidiana, Manhattan, Mahalanobis, coseno, Jaccard, Hamming y Gower.
- La distancia de Mahalanobis considera la correlación y la escala mediante la matriz de covarianza.
- Gower es útil para datos mixtos porque combina variables numéricas y categóricas.
- En muchas dimensiones las distancias se concentran y los datos se vuelven dispersos: es la maldición de la dimensionalidad.

## Flujo recomendado

1. Revisar tipos, faltantes, distribuciones y valores extremos.
2. Elegir una transformación y una escala justificadas.
3. Escoger una métrica coherente con el significado de los atributos.
4. Ajustar el método no supervisado.
5. Validar estabilidad, utilidad e interpretación; no confiar sólo en una gráfica.

## Para estudiar

Explicar por qué no existe una única distancia correcta, cuándo conviene estandarizar y por qué una estructura aparente puede desaparecer al aumentar la dimensión.
