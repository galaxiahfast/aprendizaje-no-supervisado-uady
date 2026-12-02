# Resumen de la clase 6 — Validación de agrupamientos

No existe una métrica única que certifique un agrupamiento. La evaluación combina evidencia interna, externa, relativa, estabilidad e interpretación.

## Índices internos

- Silueta: mayor es mejor; combina cohesión y separación.
- Davies-Bouldin: menor es mejor; compara dispersión con separación.
- Calinski-Harabasz: mayor es mejor; razón entre dispersión entre grupos y dentro de ellos.

Estos índices suelen favorecer grupos compactos y convexos, por lo que pueden castigar resultados válidos de DBSCAN o formas curvas.

## Validación externa y estabilidad

ARI compara dos particiones y corrige coincidencias por azar. NMI mide información compartida; AMI también corrige el azar. Las etiquetas externas sólo deben usarse al final si el análisis pretende ser realmente no supervisado.

La estabilidad se estima repitiendo el ajuste en submuestras y comparando particiones con ARI. Un resultado estable no es necesariamente correcto, pero uno muy inestable exige cautela.

## Interpretación

Un informe útil muestra tamaños, medias originales y estandarizadas, distribuciones, variables discriminantes y ejemplos representativos. Un árbol superficial puede resumir reglas, sin convertir el agrupamiento en una verdad causal.
