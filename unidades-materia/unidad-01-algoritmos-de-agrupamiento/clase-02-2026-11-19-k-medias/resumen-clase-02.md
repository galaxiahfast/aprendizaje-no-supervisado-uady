# Resumen de la clase 2 — k-medias

K-medias divide los datos en `k` grupos y minimiza la **inercia**, es decir, la suma de distancias cuadradas de cada punto al centroide de su grupo.

## Algoritmo de Lloyd

1. Inicializar `k` centroides.
2. Asignar cada observación al centroide más cercano.
3. Recalcular cada centroide como la media de su grupo.
4. Repetir hasta que las asignaciones o la inercia dejen de cambiar.

El objetivo disminuye en cada iteración, pero el resultado puede ser un mínimo local. Por eso se recomienda `init="k-means++"`, varias inicializaciones (`n_init`) y una semilla reproducible.

## Elección de k

- Codo: buscar el punto donde la reducción de inercia deja de ser sustancial.
- Silueta: comparar cohesión interna y separación; valores cercanos a 1 son mejores.
- Interpretación: el número elegido también debe producir grupos útiles y explicables.

## Limitaciones

Funciona mejor con grupos compactos, aproximadamente esféricos y de tamaño/densidad semejantes. Es sensible a escala, atípicos, inicialización y grupos no convexos.

## Qué recordar

K-medias crea regiones de Voronoi, necesita `k` por adelantado y no descubre ruido. Antes de aceptarlo hay que comparar escalado, inicializaciones y al menos un criterio adicional al codo.
