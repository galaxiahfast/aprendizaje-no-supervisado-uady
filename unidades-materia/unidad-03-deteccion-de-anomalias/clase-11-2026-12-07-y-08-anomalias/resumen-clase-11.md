# Clase 11 — Detección de anomalías

**Fechas:** 7 y 8 de diciembre de 2026. **Material:** [presentación oficial](presentacion-anomalias.pdf), [laboratorio oficial](https://github.com/CursosFMAT/Aprendizaje_No_Supervisado/blob/main/Sesion_11/laboratorio_anomalias.ipynb) y dos grabaciones locales (excluidas de GitHub). El 8 de diciembre se dedicó aproximadamente la primera mitad a explicar *eigenfaces* y el Miniproyecto 2; después se continuó con anomalías. El profesor dejó LOF para la clase del 10 de diciembre, aunque figura en estas diapositivas.

## Qué cuenta como anomalía

Una observación llama la atención cuando parece proceder de un mecanismo distinto al que generó la mayoría. No siempre es un valor extremo en una sola columna: una persona alta y ligera puede tener estatura y peso individualmente normales, pero una **combinación** rara si esas variables suelen crecer juntas. Las anomalías pueden ser **puntuales** (un caso aislado), **contextuales** (raro sólo para una época o lugar) o **colectivas** (una secuencia inusual de valores individuales plausibles).

Un detector entrega una **puntuación** `s(x)` para ordenar observaciones. Convertir ese orden en una alarma exige un umbral y una decisión sobre cuántos casos revisar. El umbral depende de los costos y de la capacidad de revisión; no sale automáticamente del algoritmo.

## Reglas univariadas y estimadores robustos

La puntuación `z = (x - media) / desviación` expresa la distancia al promedio en unidades de desviación. La regla `|z| > 3` tiene una interpretación sencilla bajo normalidad, pero la media y la desviación cambian mucho con valores extremos. Las propias anomalías pueden inflar la desviación y **enmascararse**.

Dos alternativas resisten mejor la contaminación:

- **z robusta:** usa mediana y `MAD = mediana(|x - mediana(x)|)`, reescalada por 1.4826 bajo normalidad.
- **Cercas de Tukey:** usan `IQR = Q3 - Q1` y marcan valores fuera de `Q1 - 1.5 IQR` y `Q3 + 1.5 IQR`.

Estas reglas examinan variables por separado. Su resultado también puede ser engañoso si una variable es muy sesgada o si la rareza está en la relación entre columnas. Hay que revisar distribuciones y unidades antes de aplicar umbrales de manual.

## Distancia multivariada y covarianza robusta

La distancia de Mahalanobis usa `d²(x) = (x - μ)ᵀ Σ⁻¹ (x - μ)`. Considera la escala y las correlaciones: una observación puede estar cerca del centro en distancia euclidiana y lejos respecto de la forma elíptica de los datos. Bajo una normal multivariada ideal, `d²` se compara con una distribución chi cuadrada, pero esa calibración deja de ser fiable cuando los supuestos fallan.

Si la media y la covarianza se calculan con los datos contaminados, la elipse puede ensancharse hacia las anomalías. **MCD** estima ambas a partir de un subconjunto compacto y reduce ese enmascaramiento. Como costo, puede señalar también casos normales de colas legítimas. Una única elipse tampoco describe bien datos con varios grupos o formas no elípticas.

## Densidad global: KDE y GMM

Cuando se estima una densidad `p(x)`, una puntuación natural es `-log p(x)`: menor probabilidad, mayor rareza. **KDE** coloca un kernel sobre cada observación; su ancho de banda `h` controla el suavizado. Un `h` pequeño sigue el ruido y uno grande borra grupos. **GMM** combina gaussianas; se eligen número de componentes y covarianza, por ejemplo con BIC. Ambos pueden fallar si el conjunto de entrenamiento ya contiene muchas anomalías o si la alta dimensión hace poco informativa la densidad. Una densidad baja también puede ser normal en un grupo legítimo pero disperso.

## Densidad local: LOF (en la presentación; explicado el 10 dic)

**LOF** compara la densidad de alcanzabilidad de un punto con la de sus `k` vecinos. Un valor cercano a 1 indica densidad similar; uno mayor señala que el punto es menos denso que su entorno. Esto permite detectar rarezas cerca de un grupo denso aun cuando otro grupo normal sea globalmente disperso. Deben estandarizarse las variables porque LOF usa distancias. `k` pequeño puede hacer que un grupo de anomalías se vea normal internamente; uno grande vuelve la comparación más global. Los duplicados y el costo de buscar vecinos también importan.

## Evaluación y laboratorio

Los datos de **Thyroid** y **Cardio** tienen etiquetas para comprobar resultados, pero esas etiquetas se reservan para la evaluación; no deben guiar el ajuste presentado como no supervisado. **ROC-AUC** mide la calidad general del orden. Con anomalías raras, la **precisión promedio (AP)** y la **precisión entre los primeros `k` casos** responden mejor a la pregunta práctica de cuántas alertas útiles habrá. Siempre se comparan con la prevalencia de anomalías y la capacidad de revisión.

En la presentación, los estimadores robustos mejoran mucho en Thyroid por el enmascaramiento de las versiones clásicas. El ganador cambia en Cardio; ningún detector es universal. El laboratorio compara puntuaciones, no sólo decisiones binarias, y estudia cómo cambian KDE y LOF al variar `h` y `k`. La lección general es revisar los supuestos de distribución, escala, correlación y densidad antes de confiar en un umbral.
