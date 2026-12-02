# Apuntes — Mezclas gaussianas y EM

## Ajuste reproducible

```python
from sklearn.mixture import GaussianMixture

gmm = GaussianMixture(
    n_components=3,
    covariance_type="full",
    n_init=20,
    reg_covar=1e-6,
    random_state=42,
)
gmm.fit(X_escalado)
etiquetas = gmm.predict(X_escalado)
probabilidades = gmm.predict_proba(X_escalado)
```

## Qué revisar

- Comparar AIC/BIC para varios `k` y tipos de covarianza.
- Revisar convergencia y repetir inicializaciones.
- Usar `reg_covar` si una covarianza se vuelve casi singular.
- Inspeccionar `max(probabilidades, axis=1)` para detectar casos inciertos.
- Visualizar elipses sólo en dos dimensiones o en una proyección claramente identificada.

La distancia de Mahalanobis `sqrt((x-mu)' Sigma^-1 (x-mu))` explica por qué una gaussiana puede adaptarse a direcciones correlacionadas.

## Errores frecuentes

- Interpretar los componentes como clases verdaderas.
- Elegir `full` automáticamente sin suficiente información.
- Ignorar probabilidades bajas de pertenencia.
- Usar etiquetas reales para seleccionar el modelo y luego reportarlas como evaluación externa.
