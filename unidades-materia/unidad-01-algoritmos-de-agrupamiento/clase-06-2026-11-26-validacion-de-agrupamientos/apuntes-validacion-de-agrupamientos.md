# Apuntes — Validación, estabilidad e interpretación

## Fórmula de silueta

Para una observación, `a` es la distancia media a su propio grupo y `b` la menor distancia media a otro grupo. Entonces `s = (b-a) / max(a,b)`, con rango de `-1` a `1`.

```python
from sklearn.metrics import (
    silhouette_score, davies_bouldin_score,
    calinski_harabasz_score, adjusted_rand_score,
    normalized_mutual_info_score,
)
```

## Comparación rigurosa

1. Definir una tabla común para todos los métodos.
2. Declarar el tratamiento del ruido antes de calcular índices.
3. Repetir el ajuste en al menos 30 submuestras cuando se evalúe estabilidad.
4. Comparar media y dispersión del ARI, no sólo el mejor resultado.
5. Mantener las etiquetas reales fuera de la selección de parámetros.

## Perfil de grupos

- Tamaño y proporción.
- Media/mediana en unidades originales.
- Media estandarizada para comparar variables.
- Diagramas de caja y distribuciones.
- Variables que más distinguen los grupos.
- Descripción en lenguaje del problema.

Un buen reporte concluye qué método se recomienda, por qué coincide con la geometría de los datos, qué limitaciones persisten y qué decisión práctica permite tomar.
