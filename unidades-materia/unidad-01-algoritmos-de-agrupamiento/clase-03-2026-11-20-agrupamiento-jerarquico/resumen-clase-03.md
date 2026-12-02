# Resumen de la clase 3 — Agrupamiento jerárquico

El agrupamiento aglomerativo empieza con una observación por grupo y fusiona sucesivamente los dos grupos más cercanos. El resultado completo se representa con un dendrograma.

## Criterios de enlace

- Simple: menor distancia entre pares; puede recuperar formas alargadas, pero sufre encadenamiento.
- Completo: mayor distancia entre pares; favorece grupos compactos.
- Promedio: promedio de distancias; compromiso entre simple y completo.
- Ward: fusiona lo que menos aumenta la inercia; suele producir grupos compactos y de tamaño parecido.

## Lectura del dendrograma

La altura de una unión representa la disimilitud a la que se fusionan los grupos. Un corte horizontal produce una partición; saltos verticales grandes sugieren cortes plausibles, no una verdad automática.

## Ventajas y límites

No exige fijar `k` antes de construir el árbol y permite explorar estructuras a varias escalas. Sin embargo, las fusiones son irreversibles y la matriz de distancias requiere memoria cuadrática, por lo que no escala bien a conjuntos grandes.

La correlación cofenética sirve para medir qué tan bien conserva el dendrograma las distancias originales.
