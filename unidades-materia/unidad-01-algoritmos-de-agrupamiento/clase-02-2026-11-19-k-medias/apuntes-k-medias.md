# Apuntes — k-medias

## Fórmulas

Objetivo: `J = sum_i ||x_i - mu_(c_i)||²`.

La dispersión total se descompone en dispersión dentro de los grupos más dispersión entre grupos. Reducir la inercia aumenta la separación explicada, pero la inercia siempre disminuye al crecer `k`; por sí sola no selecciona el número de grupos.

## Plantilla en scikit-learn

```python
from sklearn.cluster import KMeans
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

modelo = make_pipeline(
    StandardScaler(),
    KMeans(n_clusters=3, init="k-means++", n_init=20, random_state=42),
)
etiquetas = modelo.fit_predict(X)
```

## Diagnóstico mínimo

- Graficar inercia para varios valores de `k`.
- Calcular silueta y revisar siluetas por grupo.
- Comparar tamaños; un grupo minúsculo puede señalar atípicos.
- Visualizar en variables originales o en PCA, aclarando que la proyección puede distorsionar.
- Repetir con varias semillas y revisar estabilidad.

## Errores frecuentes

- Ajustar con variables sin escalar.
- Elegir `k` sólo porque coincide con etiquetas conocidas.
- Interpretar el orden numérico de las etiquetas como jerarquía.
- Creer que un buen codo prueba que los grupos son reales.
