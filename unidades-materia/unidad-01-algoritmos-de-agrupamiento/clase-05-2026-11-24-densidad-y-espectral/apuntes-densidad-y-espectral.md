# Apuntes — DBSCAN, HDBSCAN y espectral

## DBSCAN

Un punto es núcleo si su vecindario de radio `eps` contiene al menos `min_samples` puntos. Un punto frontera está cerca de un núcleo, pero no cumple el mínimo. Lo demás se etiqueta como ruido (`-1`).

```python
from sklearn.cluster import DBSCAN, HDBSCAN

db = DBSCAN(eps=0.45, min_samples=5).fit_predict(X_escalado)
hdb = HDBSCAN(min_cluster_size=10).fit_predict(X_escalado)
```

Para una gráfica k-distancia, ordenar la distancia al `k`-ésimo vecino y buscar un cambio de pendiente. No usar ese cambio como regla mecánica.

## Espectral

```python
from sklearn.cluster import SpectralClustering

labels = SpectralClustering(
    n_clusters=2,
    affinity="nearest_neighbors",
    n_neighbors=10,
    assign_labels="kmeans",
    random_state=42,
).fit_predict(X_escalado)
```

## Lista de comprobación

- Estandarizar antes de medir vecindades.
- Reportar número de grupos, tamaños y porcentaje de ruido.
- Explicar cómo se excluye o incluye el ruido en las métricas.
- Probar sensibilidad a `eps`, `min_samples`, `min_cluster_size`, `gamma` o número de vecinos.
- No concluir que todo punto marcado como ruido es un error de datos.
