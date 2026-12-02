"""Genera y ejecuta el notebook final del Miniproyecto 1."""

from pathlib import Path

import nbformat as nbf
from nbclient import NotebookClient


RAIZ = Path(__file__).resolve().parents[2]
CARPETA = RAIZ / "proyectos-materia" / "miniproyecto-01-agrupamiento"
SALIDA = CARPETA / "MP1_Ortiz_Rivero_Julian_Emiliano.ipynb"

nb = nbf.v4.new_notebook()
nb.metadata["kernelspec"] = {
    "display_name": "Python 3",
    "language": "python",
    "name": "python3",
}
nb.metadata["language_info"] = {"name": "python", "version": "3.12"}


def md(texto: str) -> None:
    nb.cells.append(nbf.v4.new_markdown_cell(texto.strip()))


def code(texto: str) -> None:
    nb.cells.append(nbf.v4.new_code_cell(texto.strip()))


md(r"""
# Miniproyecto 1: comparación de algoritmos de agrupamiento

**Estudiante:** Julian Emiliano Ortiz Rivero

**Materia:** Aprendizaje No Supervisado

**Programa:** Maestría en Inteligencia Artificial, FMAT-UADY

## 1. Introducción

En este trabajo comparo varios algoritmos de agrupamiento sobre el conjunto **Seeds**. Cada fila representa un grano de trigo y contiene siete medidas geométricas obtenidas de imágenes de rayos X. El objetivo es encontrar una partición útil sin utilizar la variedad del trigo durante el ajuste.

La comparación incluye k-medias, cuatro variantes de agrupamiento jerárquico, mezclas gaussianas, DBSCAN y HDBSCAN. Primero reviso y escalo los datos; después elijo el número de grupos con criterios internos, ajusto los modelos, estudio su estabilidad y sólo al final utilizo la variedad para una validación externa.

Fuente de los datos: [UCI Machine Learning Repository, Seeds](https://archive.ics.uci.edu/dataset/236/seeds), DOI `10.24432/C5H30K`.
""")

code(r"""
from pathlib import Path
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from IPython.display import display
from pandas.plotting import scatter_matrix
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.cluster import KMeans, AgglomerativeClustering, DBSCAN, HDBSCAN
from sklearn.decomposition import PCA
from sklearn.metrics import (
    adjusted_rand_score,
    calinski_harabasz_score,
    davies_bouldin_score,
    normalized_mutual_info_score,
    silhouette_score,
)
from sklearn.mixture import GaussianMixture
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, plot_tree

warnings.filterwarnings("ignore", category=FutureWarning)
pd.set_option("display.max_columns", 20)
pd.set_option("display.precision", 3)
plt.rcParams.update({"figure.figsize": (8, 5), "axes.grid": True, "grid.alpha": 0.2})

SEMILLA = 42
COLUMNAS = [
    "area", "perimetro", "compacidad", "largo",
    "ancho", "asimetria", "largo_surco", "variedad",
]
RUTA = Path("seeds_dataset.txt")

# El archivo original usa espacios y tabuladores; sep=r"\\s+" acepta ambos.
datos_completos = pd.read_csv(RUTA, sep=r"\s+", header=None, names=COLUMNAS)
variedad = datos_completos.pop("variedad")
datos = datos_completos.copy()

print(f"Dimensiones de X: {datos.shape}")
print(f"Valores faltantes: {int(datos.isna().sum().sum())}")
display(datos.head())
""")

md(r"""
La variable `variedad` se separa desde el inicio para evitar usarla por accidente. No interviene en el escalamiento, en la selección de parámetros ni en el ajuste. La retomo únicamente en la sección de validación externa.

## 2. Exploración y preprocesamiento
""")

code(r"""
display(datos.describe().T)

fig, ejes = plt.subplots(2, 4, figsize=(14, 7))
for ax, columna in zip(ejes.ravel(), datos.columns):
    ax.hist(datos[columna], bins=18, color="#37699b", edgecolor="white")
    ax.set_title(columna.replace("_", " ").title())
    ax.set_xlabel("Valor")
    ax.set_ylabel("Frecuencia")
ejes.ravel()[-1].axis("off")
fig.suptitle("Distribución de las variables", fontsize=14)
fig.tight_layout()
plt.show()
""")

code(r"""
correlaciones = datos.corr()
fig, ax = plt.subplots(figsize=(8, 6))
imagen = ax.imshow(correlaciones, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(len(datos.columns)), datos.columns, rotation=45, ha="right")
ax.set_yticks(range(len(datos.columns)), datos.columns)
for i in range(len(datos.columns)):
    for j in range(len(datos.columns)):
        ax.text(j, i, f"{correlaciones.iloc[i, j]:.2f}", ha="center", va="center", fontsize=8)
ax.set_title("Matriz de correlaciones")
fig.colorbar(imagen, ax=ax, label="Correlación de Pearson")
fig.tight_layout()
plt.show()

columnas_dispersion = ["area", "perimetro", "largo", "ancho", "asimetria"]
scatter_matrix(datos[columnas_dispersion], figsize=(11, 11), diagonal="hist", alpha=0.55)
plt.suptitle("Relaciones entre las principales medidas", y=0.91)
plt.show()

compacidad_calculada = 4 * np.pi * datos["area"] / datos["perimetro"] ** 2
error_compacidad = (datos["compacidad"] - compacidad_calculada).abs()
print(f"Diferencia máxima por redondeo en compacidad: {error_compacidad.max():.6f}")
""")

md(r"""
Área, perímetro, largo y ancho están fuertemente correlacionados porque describen el tamaño del mismo objeto. Además, la compacidad no es una medición independiente: se calcula a partir del área y el perímetro, con pequeñas diferencias por redondeo. Decidí conservarla porque resume la forma del grano, pero esta dependencia debe tomarse en cuenta al interpretar las covarianzas de GMM.

Las escalas también son muy distintas: el área ronda las decenas, mientras que la compacidad está cerca de uno. Como los métodos utilizan distancias, estandarizo cada variable a media cero y desviación estándar uno.
""")

code(r"""
escalador = StandardScaler()
X_escalado = escalador.fit_transform(datos)

# Comparo k-medias antes y después del escalamiento sin consultar la variedad.
etiquetas_crudas = KMeans(n_clusters=3, n_init=30, random_state=SEMILLA).fit_predict(datos)
etiquetas_escaladas = KMeans(n_clusters=3, n_init=30, random_state=SEMILLA).fit_predict(X_escalado)

comparacion_escala = pd.DataFrame({
    "versión": ["sin escalar", "estandarizada"],
    "silueta_en_su_espacio": [
        silhouette_score(datos, etiquetas_crudas),
        silhouette_score(X_escalado, etiquetas_escaladas),
    ],
    "tamaños": [
        str(np.bincount(etiquetas_crudas).tolist()),
        str(np.bincount(etiquetas_escaladas).tolist()),
    ],
})
display(comparacion_escala)
print(
    "ARI entre las dos particiones (sólo para medir cuánto cambian):",
    f"{adjusted_rand_score(etiquetas_crudas, etiquetas_escaladas):.3f}",
)
""")

md(r"""
El cambio en las asignaciones confirma que el resultado depende de la escala. En adelante utilizo únicamente la versión estandarizada. El ARI de esta celda no usa la variedad: sólo compara las dos particiones producidas por k-medias.

## 3. Elección del número de grupos sin usar etiquetas

Comparo cuatro criterios para k-medias entre 2 y 8 grupos: inercia, silueta, Davies-Bouldin y Calinski-Harabasz. Después reviso el dendrograma de Ward y el BIC de mezclas gaussianas.
""")

code(r"""
filas_k = []
for k in range(2, 9):
    modelo = KMeans(n_clusters=k, n_init=30, random_state=SEMILLA)
    etiquetas = modelo.fit_predict(X_escalado)
    filas_k.append({
        "k": k,
        "inercia": modelo.inertia_,
        "silueta": silhouette_score(X_escalado, etiquetas),
        "Davies-Bouldin": davies_bouldin_score(X_escalado, etiquetas),
        "Calinski-Harabasz": calinski_harabasz_score(X_escalado, etiquetas),
    })

criterios_k = pd.DataFrame(filas_k).set_index("k")
display(criterios_k)

fig, ejes = plt.subplots(2, 2, figsize=(11, 8))
configuracion = [
    ("inercia", "Inercia (menor)"),
    ("silueta", "Silueta (mayor)"),
    ("Davies-Bouldin", "Davies-Bouldin (menor)"),
    ("Calinski-Harabasz", "Calinski-Harabasz (mayor)"),
]
for ax, (columna, titulo) in zip(ejes.ravel(), configuracion):
    ax.plot(criterios_k.index, criterios_k[columna], marker="o", color="#37699b")
    ax.axvline(3, color="#c54f3f", linestyle="--", label="k = 3")
    ax.set_title(titulo)
    ax.set_xlabel("Número de grupos")
    ax.legend()
fig.suptitle("Criterios internos para elegir k", fontsize=14)
fig.tight_layout()
plt.show()
""")

code(r"""
Z = linkage(X_escalado, method="ward")
fig, ax = plt.subplots(figsize=(12, 6))
dendrogram(Z, ax=ax, truncate_mode="lastp", p=30, leaf_rotation=90, show_contracted=True)
ax.set_title("Dendrograma de Ward (últimas 30 fusiones)")
ax.set_xlabel("Grupo o tamaño del grupo contraído")
ax.set_ylabel("Distancia de fusión")
plt.show()

ultimas_fusiones = pd.DataFrame({
    "fusión": np.arange(1, 11),
    "altura": Z[-10:, 2][::-1],
})
display(ultimas_fusiones)
""")

code(r"""
tipos_covarianza = ["spherical", "diag", "tied", "full"]
filas_bic = []
modelos_gmm = {}
for covarianza in tipos_covarianza:
    for k in range(2, 7):
        modelo = GaussianMixture(
            n_components=k,
            covariance_type=covarianza,
            n_init=10,
            reg_covar=1e-6,
            random_state=SEMILLA,
        ).fit(X_escalado)
        filas_bic.append({"covarianza": covarianza, "k": k, "BIC": modelo.bic(X_escalado)})
        modelos_gmm[(covarianza, k)] = modelo

bic = pd.DataFrame(filas_bic)
display(bic.pivot(index="k", columns="covarianza", values="BIC"))

fig, ax = plt.subplots(figsize=(9, 5))
for covarianza in tipos_covarianza:
    parte = bic[bic["covarianza"] == covarianza]
    ax.plot(parte["k"], parte["BIC"], marker="o", label=covarianza)
ax.set_title("BIC de mezclas gaussianas")
ax.set_xlabel("Número de componentes")
ax.set_ylabel("BIC (menor es mejor)")
ax.legend(title="Covarianza")
plt.show()

mejor_bic = bic.loc[bic["BIC"].idxmin()]
print("Mejor configuración según BIC:", mejor_bic.to_dict())
""")

md(r"""
Los criterios no coinciden por completo. Silueta, Davies-Bouldin y Calinski-Harabasz favorecen `k=2`, mientras que la inercia presenta una reducción importante hasta `k=3` y el dendrograma de Ward permite un corte natural en tres ramas. Elegí **tres grupos** para k-medias y los métodos jerárquicos: es un compromiso que conserva una estructura adicional sin fragmentar demasiado los datos.

Para GMM mantuve una selección separada porque el BIC también compara la complejidad de la covarianza. Su mínimo corresponde a cuatro componentes y covarianza completa. Esto no contradice necesariamente el corte de Ward: una mezcla puede usar dos componentes para describir una región que un método de partición representa como un solo grupo.

## 4. Aplicación de los métodos
""")

code(r"""
resultados = {}

# k-medias con inicialización robusta y varias repeticiones.
kmedias = KMeans(n_clusters=3, init="k-means++", n_init=30, random_state=SEMILLA)
resultados["K-medias (3)"] = kmedias.fit_predict(X_escalado)

# Comparo los cuatro enlaces solicitados con el mismo corte de tres grupos.
for enlace in ["ward", "single", "complete", "average"]:
    modelo = AgglomerativeClustering(n_clusters=3, linkage=enlace)
    resultados[f"Jerárquico {enlace}"] = modelo.fit_predict(X_escalado)

# El BIC anterior seleccionó cuatro componentes y covarianza completa.
gmm = modelos_gmm[("full", 4)]
resultados["GMM full (4)"] = gmm.predict(X_escalado)

resumen_tamanos = []
for nombre, etiquetas in resultados.items():
    valores, conteos = np.unique(etiquetas, return_counts=True)
    resumen_tamanos.append({
        "método": nombre,
        "n_grupos": len(valores),
        "tamaños": dict(zip(valores, conteos)),
    })
display(pd.DataFrame(resumen_tamanos).set_index("método"))
""")

md(r"""
El enlace simple produce el efecto de encadenamiento: concentra casi todos los puntos en un grupo y deja grupos diminutos. Ward, completo y promedio dan particiones más equilibradas. Esta diferencia era esperable por los supuestos revisados en clase.

### 4.1. DBSCAN

Uso `min_samples=10`, un valor cercano a dos veces la dimensión. El radio se obtiene del codo de la distancia al décimo vecino. El codo se estima como la mayor separación entre la curva normalizada y la diagonal; además muestro la gráfica para no tratar la estimación como una regla automática.
""")

code(r"""
min_samples_db = 10
vecinos = NearestNeighbors(n_neighbors=min_samples_db).fit(X_escalado)
distancias = np.sort(vecinos.kneighbors(X_escalado)[0][:, -1])
x_normalizada = np.linspace(0, 1, len(distancias))
y_normalizada = (distancias - distancias.min()) / (distancias.max() - distancias.min())
indice_codo = int(np.argmax(x_normalizada - y_normalizada))
epsilon = float(distancias[indice_codo])

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(np.arange(len(distancias)), distancias, color="#37699b")
ax.axhline(epsilon, color="#c54f3f", linestyle="--", label=f"eps = {epsilon:.2f}")
ax.scatter([indice_codo], [epsilon], color="#c54f3f", zorder=3)
ax.set_title("Distancia al décimo vecino")
ax.set_xlabel("Observaciones ordenadas")
ax.set_ylabel("Distancia")
ax.legend()
plt.show()

dbscan = DBSCAN(eps=epsilon, min_samples=min_samples_db)
resultados["DBSCAN"] = dbscan.fit_predict(X_escalado)

valores, conteos = np.unique(resultados["DBSCAN"], return_counts=True)
print(f"eps elegido: {epsilon:.3f}")
print("Tamaños (-1 significa ruido):", dict(zip(valores, conteos)))
""")

md(r"""
Con el codo global, DBSCAN conecta prácticamente toda la nube en un solo grupo y sólo separa algunos puntos como ruido. Probé valores cercanos para revisar sensibilidad, pero no usé la variedad para escogerlos. El resultado sugiere que las densidades se conectan gradualmente y que un único radio no representa bien la estructura.

### 4.2. HDBSCAN

Fijo `min_cluster_size=10`, aproximadamente 5 % de la muestra, y `min_samples=5`. Reviso varios tamaños mínimos para comprobar si la estructura cambia de manera abrupta.
""")

code(r"""
filas_hdb = []
for minimo in [5, 8, 10, 12, 15, 20, 25]:
    etiquetas = HDBSCAN(min_cluster_size=minimo, min_samples=5, copy=True).fit_predict(X_escalado)
    grupos = len(set(etiquetas) - {-1})
    filas_hdb.append({
        "min_cluster_size": minimo,
        "grupos": grupos,
        "ruido_%": 100 * np.mean(etiquetas == -1),
    })
display(pd.DataFrame(filas_hdb).set_index("min_cluster_size"))

hdbscan = HDBSCAN(min_cluster_size=10, min_samples=5, copy=True)
resultados["HDBSCAN"] = hdbscan.fit_predict(X_escalado)
valores, conteos = np.unique(resultados["HDBSCAN"], return_counts=True)
print("Tamaños (-1 significa ruido):", dict(zip(valores, conteos)))
""")

code(r"""
# La proyección PCA se usa sólo para visualizar; los modelos se ajustaron en siete dimensiones.
proyeccion = PCA(n_components=2).fit_transform(X_escalado)
orden_metodos = [
    "K-medias (3)", "Jerárquico ward", "Jerárquico single", "Jerárquico complete",
    "Jerárquico average", "GMM full (4)", "DBSCAN", "HDBSCAN",
]

fig, ejes = plt.subplots(2, 4, figsize=(16, 8), sharex=True, sharey=True)
for ax, nombre in zip(ejes.ravel(), orden_metodos):
    etiquetas = resultados[nombre]
    for grupo in np.unique(etiquetas):
        mascara = etiquetas == grupo
        color = "black" if grupo == -1 else plt.cm.tab10(int(grupo) % 10)
        etiqueta = "ruido" if grupo == -1 else f"grupo {grupo}"
        ax.scatter(proyeccion[mascara, 0], proyeccion[mascara, 1], s=24, alpha=0.75,
                   color=color, label=etiqueta)
    ax.set_title(nombre)
    ax.set_xlabel("CP1")
    ax.set_ylabel("CP2")
    ax.legend(fontsize=7, frameon=False)
fig.suptitle("Agrupamientos proyectados en las dos primeras componentes", fontsize=14)
fig.tight_layout()
plt.show()
""")

md(r"""
## 5. Validación interna y estabilidad

Para los métodos con ruido, calculo los índices internos únicamente sobre los puntos asignados a un grupo y reporto el porcentaje excluido. Si queda menos de dos grupos, la métrica no está definida y se muestra como `NaN` en lugar de forzar un valor engañoso.
""")

code(r"""
def metricas_internas(nombre, etiquetas):
    mascara = etiquetas != -1
    etiquetas_validas = etiquetas[mascara]
    n_grupos = len(np.unique(etiquetas_validas))
    fila = {
        "método": nombre,
        "grupos": n_grupos,
        "ruido_%": 100 * np.mean(~mascara),
        "silueta": np.nan,
        "Davies-Bouldin": np.nan,
        "Calinski-Harabasz": np.nan,
    }
    if n_grupos >= 2 and mascara.sum() > n_grupos:
        fila["silueta"] = silhouette_score(X_escalado[mascara], etiquetas_validas)
        fila["Davies-Bouldin"] = davies_bouldin_score(X_escalado[mascara], etiquetas_validas)
        fila["Calinski-Harabasz"] = calinski_harabasz_score(X_escalado[mascara], etiquetas_validas)
    return fila

tabla_interna = pd.DataFrame([
    metricas_internas(nombre, etiquetas) for nombre, etiquetas in resultados.items()
]).set_index("método").sort_values("silueta", ascending=False)
display(tabla_interna)
""")

md(r"""
Los índices internos premian grupos compactos. Por eso HDBSCAN obtiene una silueta alta después de excluir una proporción importante de ruido, mientras que esa ventaja no significa que represente mejor a toda la muestra. DBSCAN no recibe índices porque produjo un solo grupo válido.

Para la estabilidad hago 30 repeticiones. En cada una tomo dos submuestras independientes del 80 %, ajusto el método en cada submuestra y calculo ARI sobre las observaciones que aparecen en ambas. La comparación no requiere alinear los números de las etiquetas.
""")

code(r"""
constructores_estabilidad = {
    "K-medias (3)": lambda semilla: KMeans(n_clusters=3, n_init=20, random_state=semilla),
    "Jerárquico Ward (3)": lambda semilla: AgglomerativeClustering(n_clusters=3, linkage="ward"),
    "GMM full (4)": lambda semilla: GaussianMixture(
        n_components=4, covariance_type="full", n_init=5,
        reg_covar=1e-6, random_state=semilla,
    ),
}

rng = np.random.default_rng(SEMILLA)
n = len(X_escalado)
tamano = int(0.80 * n)
filas_estabilidad = []

for nombre, constructor in constructores_estabilidad.items():
    valores_ari = []
    for repeticion in range(30):
        muestra_a = np.sort(rng.choice(n, tamano, replace=False))
        muestra_b = np.sort(rng.choice(n, tamano, replace=False))
        comunes = np.intersect1d(muestra_a, muestra_b)
        pos_a = np.searchsorted(muestra_a, comunes)
        pos_b = np.searchsorted(muestra_b, comunes)

        etiquetas_a = constructor(100 + repeticion).fit_predict(X_escalado[muestra_a])
        etiquetas_b = constructor(1000 + repeticion).fit_predict(X_escalado[muestra_b])
        valores_ari.append(adjusted_rand_score(etiquetas_a[pos_a], etiquetas_b[pos_b]))

    filas_estabilidad.append({
        "método": nombre,
        "ARI medio": np.mean(valores_ari),
        "desviación": np.std(valores_ari, ddof=1),
        "mínimo": np.min(valores_ari),
        "máximo": np.max(valores_ari),
    })

tabla_estabilidad = pd.DataFrame(filas_estabilidad).set_index("método")
display(tabla_estabilidad)
""")

md(r"""
K-medias fue el método más estable en las submuestras (`ARI = 0.896 ± 0.060`). GMM también conservó una estructura bastante consistente (`0.804 ± 0.127`), aunque tuvo más variación. Ward fue el más sensible de los tres al cambio de muestra (`0.721 ± 0.110`), pero mantuvo un acuerdo claramente superior al azar en todas las repeticiones.

## 6. Validación externa

Hasta este punto no se ha utilizado la variedad. Ahora calculo ARI y NMI contra esa referencia. Estos índices sirven para entender la relación con las tres variedades conocidas, no para volver atrás y reajustar parámetros.
""")

code(r"""
filas_externas = []
for nombre, etiquetas in resultados.items():
    filas_externas.append({
        "método": nombre,
        "ARI": adjusted_rand_score(variedad, etiquetas),
        "NMI": normalized_mutual_info_score(variedad, etiquetas),
    })

tabla_externa = pd.DataFrame(filas_externas).set_index("método").sort_values("ARI", ascending=False)
display(tabla_externa)

etiquetas_recomendadas = resultados["Jerárquico ward"]
nombres_variedad = variedad.map({1: "Kama", 2: "Rosa", 3: "Canadian"})
contingencia = pd.crosstab(
    nombres_variedad,
    pd.Series(etiquetas_recomendadas, name="grupo Ward"),
    margins=True,
)
display(contingencia)
""")

md(r"""
Ward presenta la mayor coincidencia con la variedad, seguido de k-medias. El resultado es coherente con grupos relativamente compactos, aunque hay traslape entre variedades. GMM con cuatro componentes divide parte de la estructura y por eso su concordancia externa baja. HDBSCAN y DBSCAN dejan muchos puntos sin asignar o conectan regiones, lo cual también reduce ARI y NMI.

La validación externa respalda a Ward, pero la recomendación no depende sólo de ella: Ward también produce tamaños equilibrados, buen desempeño interno y una partición estable.

## 7. Interpretación de los grupos
""")

code(r"""
datos_perfil = datos.copy()
datos_perfil["grupo"] = etiquetas_recomendadas

tamanos = datos_perfil["grupo"].value_counts().sort_index().rename("n")
medias_originales = datos_perfil.groupby("grupo").mean()
medias_estandarizadas = pd.DataFrame(X_escalado, columns=datos.columns).assign(
    grupo=etiquetas_recomendadas
).groupby("grupo").mean()

print("Tamaños por grupo")
display(tamanos.to_frame())
print("Medias en unidades originales")
display(medias_originales)
print("Medias estandarizadas")
display(medias_estandarizadas)

# Proporción de variación explicada por el grupo para cada variable.
eta_cuadrada = {}
for columna in datos.columns:
    media_global = datos[columna].mean()
    ss_total = ((datos[columna] - media_global) ** 2).sum()
    ss_entre = sum(
        len(parte) * (parte[columna].mean() - media_global) ** 2
        for _, parte in datos_perfil.groupby("grupo")
    )
    eta_cuadrada[columna] = ss_entre / ss_total

importancias = pd.Series(eta_cuadrada, name="eta²").sort_values(ascending=False)
display(importancias.to_frame())
""")

code(r"""
variables_clave = importancias.head(4).index.tolist()
fig, ejes = plt.subplots(2, 2, figsize=(11, 8))
for ax, columna in zip(ejes.ravel(), variables_clave):
    valores = [datos_perfil.loc[datos_perfil["grupo"] == g, columna] for g in sorted(tamanos.index)]
    ax.boxplot(valores, tick_labels=[f"Grupo {g}" for g in sorted(tamanos.index)], patch_artist=True)
    ax.set_title(columna.replace("_", " ").title())
    ax.set_ylabel("Valor original")
fig.suptitle("Variables que más distinguen los grupos de Ward", fontsize=14)
fig.tight_layout()
plt.show()

# Árbol pequeño usado sólo como resumen descriptivo de las reglas del agrupamiento.
arbol = DecisionTreeClassifier(max_depth=3, min_samples_leaf=8, random_state=SEMILLA)
arbol.fit(datos, etiquetas_recomendadas)
print(f"Exactitud descriptiva del árbol sobre estos datos: {arbol.score(datos, etiquetas_recomendadas):.3f}")

fig, ax = plt.subplots(figsize=(15, 7))
plot_tree(
    arbol,
    feature_names=datos.columns,
    class_names=[f"grupo {g}" for g in sorted(np.unique(etiquetas_recomendadas))],
    filled=True,
    rounded=True,
    impurity=False,
    ax=ax,
)
ax.set_title("Reglas aproximadas que describen los grupos de Ward")
plt.show()
""")

md(r"""
Los perfiles muestran que la separación principal está relacionada con el tamaño del grano: área, perímetro, ancho y largo cambian de forma clara entre grupos. La asimetría aporta una separación adicional, mientras que la compacidad presenta diferencias más pequeñas. En términos generales:

- un grupo reúne granos grandes y anchos;
- otro concentra granos pequeños, con menor área y perímetro;
- el tercero ocupa una zona intermedia y se distingue también por forma y asimetría.

El árbol no reemplaza al agrupamiento ni implica causalidad. Sólo resume con reglas cortas qué variables permiten reproducir aproximadamente las etiquetas de Ward.

## 8. Conclusiones

Me quedo con el **agrupamiento jerárquico de Ward con tres grupos**. No fue el ganador absoluto en todos los índices internos, pero produjo grupos equilibrados, tuvo buena estabilidad por remuestreo y fue la partición con mayor acuerdo externo. Además, sus perfiles se pueden explicar con medidas físicas del grano.

K-medias llegó a un resultado cercano porque comparte con Ward la preferencia por grupos compactos. Los enlaces completo y promedio fueron razonables, mientras que el enlace simple sufrió encadenamiento. GMM representó mejor la correlación y la forma elíptica, pero el BIC eligió cuatro componentes y terminó subdividiendo parte de la estructura. DBSCAN mostró que un solo radio conecta casi toda la nube; HDBSCAN recuperó regiones densas, aunque marcó demasiados puntos como ruido.

La principal limitación es que sólo hay 210 observaciones y varias variables contienen información redundante. También se evaluó estabilidad por submuestreo dentro del mismo conjunto, no con nuevas cosechas. Con más tiempo compararía mediciones de otros lotes, revisaría la sensibilidad a la variable de compacidad y estudiaría una validación de estabilidad con más repeticiones. La variedad se utilizó únicamente al final, por lo que no influyó en la selección de parámetros.

### Referencias

- Charytanowicz, M. et al. (2010). *Complete Gradient Clustering Algorithm for Features Analysis of X-Ray Images*.
- UCI Machine Learning Repository. *Seeds*. DOI: `10.24432/C5H30K`.
- Material de las sesiones 1 a 8 de Aprendizaje No Supervisado, FMAT-UADY.
""")


CARPETA.mkdir(parents=True, exist_ok=True)
nbf.write(nb, SALIDA)

cliente = NotebookClient(
    nb,
    timeout=600,
    kernel_name="python3",
    resources={"metadata": {"path": str(CARPETA)}},
)
cliente.execute()
nbf.write(nb, SALIDA)

print(SALIDA)
print(f"Celdas: {len(nb.cells)}")
