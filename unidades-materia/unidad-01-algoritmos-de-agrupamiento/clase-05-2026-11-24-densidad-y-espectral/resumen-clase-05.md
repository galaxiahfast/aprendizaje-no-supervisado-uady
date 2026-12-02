# Resumen de la clase 5 — Densidad y agrupamiento espectral

Los métodos de densidad buscan regiones con muchas observaciones separadas por zonas poco pobladas. Pueden encontrar formas no convexas y marcar ruido.

## DBSCAN, OPTICS y HDBSCAN

- DBSCAN usa `eps` y `min_samples`; distingue puntos núcleo, frontera y ruido.
- La gráfica de k-distancias ayuda a proponer `eps`, pero el resultado depende de la escala.
- OPTICS ordena puntos por alcanzabilidad y permite observar estructura a diferentes densidades.
- HDBSCAN construye una jerarquía basada en densidad y selecciona grupos estables; `min_cluster_size` controla el tamaño mínimo.

## Agrupamiento espectral

Construye un grafo de similitud `W`, calcula su matriz de grado `D` y un Laplaciano como `L = D - W` o su versión normalizada. Los eigenvectores asociados a eigenvalores pequeños dan una representación donde se aplica k-medias.

Es potente para grupos no convexos, pero exige elegir la afinidad y suele tener costos altos de memoria y eigendescomposición.

## Elección de método

K-medias/GMM son adecuados para grupos compactos; densidad funciona mejor con formas irregulares y ruido; espectral ayuda cuando la estructura está definida por conectividad del grafo.
