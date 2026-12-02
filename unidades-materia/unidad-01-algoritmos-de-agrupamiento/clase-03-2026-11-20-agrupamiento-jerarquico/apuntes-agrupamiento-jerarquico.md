# Apuntes — Agrupamiento jerárquico

## Decisión práctica

1. Escalar las variables.
2. Elegir una métrica.
3. Comparar varios enlaces.
4. Dibujar el dendrograma completo o truncado.
5. Justificar el corte con salto de alturas, métricas y utilidad.

Ward se usa normalmente con distancia Euclidiana porque su criterio se basa en sumas de cuadrados. Para otras métricas conviene usar enlace simple, completo o promedio.

```python
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster

Z = linkage(X_escalado, method="ward")
dendrogram(Z)
etiquetas = fcluster(Z, t=3, criterion="maxclust")
```

## Comparación rápida

| Enlace | Fortaleza | Riesgo |
| --- | --- | --- |
| Simple | Detecta cadenas y formas irregulares | Encadenamiento y ruido |
| Completo | Grupos compactos | Sensible a extremos |
| Promedio | Resultado equilibrado | Puede ocultar estructura local |
| Ward | Buena separación en grupos convexos | Supuestos parecidos a k-medias |

No interpretar la cercanía horizontal de las hojas: lo importante es la altura de las fusiones. El orden de las hojas puede rotarse sin cambiar el árbol.
