# Apuntes — Selección de componentes y kernel PCA

## Selección reproducible

```python
from sklearn.decomposition import PCA

pca = PCA().fit(X_escalado)
acumulada = pca.explained_variance_ratio_.cumsum()
k_90 = (acumulada >= 0.90).argmax() + 1
```

Registrar el umbral, el número obtenido y el propósito. Para reconstrucción, comparar error contra `k`; para un modelo posterior, validar el rendimiento de la tarea.

## Kernel PCA

```python
from sklearn.decomposition import KernelPCA

kpca = KernelPCA(
    n_components=2,
    kernel="rbf",
    gamma=0.05,
    fit_inverse_transform=True,
)
Z = kpca.fit_transform(X_escalado)
```

`gamma` muy grande produce vecindades demasiado locales; muy pequeño aproxima una transformación casi lineal. Debe estudiarse su sensibilidad sin usar etiquetas si el objetivo es no supervisado.

## Biplot y cargas

- Flechas largas: variables bien representadas en el plano.
- Ángulo pequeño: correlación positiva; cercano a 180°, negativa; 90°, débil.
- No comparar visualmente flechas y puntos sin considerar la escala aplicada.

## Para datos grandes

- `PCA(svd_solver="randomized")` para pocas componentes.
- `IncrementalPCA` cuando la matriz no cabe en memoria.
- `TruncatedSVD` para texto o matrices dispersas.
