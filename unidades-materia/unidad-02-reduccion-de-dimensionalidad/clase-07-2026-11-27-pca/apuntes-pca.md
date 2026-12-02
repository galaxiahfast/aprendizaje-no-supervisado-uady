# Apuntes — PCA, eigendescomposición y SVD

## Ecuaciones clave

- Covarianza: `S = X_centrada' X_centrada / (n-1)`.
- Primera componente: maximiza `w' S w` sujeto a `||w||=1`.
- Scores: `Z = X_centrada W_k`.
- Reconstrucción: `X_aprox = Z W_k' + media`.

```python
from sklearn.decomposition import PCA
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

modelo = make_pipeline(StandardScaler(), PCA(n_components=0.90))
Z = modelo.fit_transform(X)
```

`n_components=0.90` conserva el menor número de componentes que alcanza 90 % de varianza acumulada.

## Interpretación

- El signo de una componente puede invertirse sin cambiar el resultado.
- Una carga grande en valor absoluto indica asociación fuerte con la componente.
- Variables que apuntan en direcciones parecidas están positivamente correlacionadas.
- Scores describen observaciones; cargas describen variables.

## Riesgos

- No estandarizar variables con escalas muy diferentes.
- Interpretar PCA como causalidad.
- Elegir dos componentes sólo porque se pueden graficar.
- Confundir varianza con relevancia para una tarea específica.
