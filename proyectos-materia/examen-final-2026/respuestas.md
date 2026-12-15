# Examen final de Aprendizaje No Supervisado

**Julián Emiliano Ortiz Rivero** · 15 de diciembre de 2026

Transcripción de las respuestas del documento editable entregado. El PDF archivado es la versión de referencia.

## Parte I. Verdadero o falso

I.1. Falso. Aunque no haya etiquetas, el resultado cambia si el analista modifica la escala, la distancia, las variables o los parámetros del método.

I.2. Verdadero. Para vectores no nulos, multiplicar uno por una constante positiva no cambia el ángulo ni la distancia coseno.

I.3. Falso. Cada paso de Lloyd deja igual o disminuye la inercia, pero el resultado puede ser un mínimo local; no se garantiza el global.

I.4. Verdadero. Con covarianzas iguales de la forma σ²I, cuando σ² tiende a cero cada punto queda asignado casi por completo al centro más cercano, como en k-medias.

I.5. Verdadero. Ward elige la fusión que produce el menor aumento de la suma de cuadrados dentro de los grupos.

I.6. Falso. DBSCAN puede encontrar formas irregulares, pero un único valor de ε suele fallar cuando las densidades de los grupos son muy distintas.

I.7. Verdadero. Se usan eigenvectores de los eigenvalores más pequeños del laplaciano; en la práctica se evita tomar sólo la solución trivial.

I.8. Verdadero. Un ARI cercano a cero indica un acuerdo similar al esperado por azar respecto a la partición de referencia.

I.9. Falso. Estandarizar cambia las escalas de las variables. Eso modifica la matriz que analiza PCA y puede cambiar las direcciones.

I.10. Falso. PCA con kernel usa productos internos calculados con el kernel. No hace falta construir explícitamente las coordenadas del espacio de características.

I.11. Verdadero. Con distancias euclidianas, el MDS clásico recupera la configuración centrada de PCA, salvo rotaciones o reflexiones.

I.12. Falso. En ICA estándar puede haber a lo sumo una fuente gaussiana si se quiere identificar las fuentes; varias admiten rotaciones indistinguibles.

## Parte II. Respuestas breves

II.1. La maldición de la dimensionalidad aparece cuando el número de variables crece mucho frente al de observaciones. Los puntos quedan dispersos y las distancias entre vecinos se parecen cada vez más, por lo que cuesta definir qué es cercano. Además, estimar densidades o formas de grupos requiere más datos: un umbral o una covarianza ajustados con pocas observaciones pueden ser inestables.

II.2. k-medias minimiza J = Σᵢ ||xᵢ − μc(i)||², la suma de distancias cuadradas de cada punto al centro asignado. En Lloyd, asignar cada punto al centro más cercano no aumenta J. Reemplazar cada centro por la media de sus puntos tampoco la aumenta. Se repiten los dos pasos hasta que la mejora es mínima. k-means++ favorece centros iniciales alejados de los ya elegidos; suele evitar malos comienzos, aunque no asegura el mínimo global.

II.3. Enlace simple usa la menor distancia entre un punto de cada grupo. Un pequeño puente de puntos puede hacer que se unan grupos cuyas partes centrales están lejos. Enlace completo usa la mayor distancia entre pares y favorece grupos compactos. Enlace promedio usa la media de todas las distancias entre pares. Por eso suele evitar las cadenas largas del enlace simple sin exigir grupos tan compactos como el completo.

II.4. En el paso E, EM calcula para cada observación la responsabilidad de cada gaussiana: una probabilidad posterior basada en su peso y en qué tan bien explica el punto. En el paso M actualiza pesos, medias y covarianzas con esas responsabilidades. Se repiten ambos pasos mientras la verosimilitud siga mejorando. La asignación es suave porque un punto puede aportar a varios componentes; k-medias le asigna un único grupo.

II.5. Con K componentes y d variables hay K−1 pesos libres y Kd coordenadas de medias. Las covarianzas añaden K parámetros en spherical, Kd en diag, d(d+1)/2 en tied y Kd(d+1)/2 en full. BIC = −2 log L + p log n; AIC = −2 log L + 2p, donde p es el total de parámetros. Se comparan modelos sobre los mismos datos y se prefiere un valor menor; BIC castiga más la complejidad cuando n es suficientemente grande.

II.6. Un punto núcleo tiene al menos min_samples observaciones en su vecindad de radio ε, contándose a sí mismo. Un punto frontera está dentro de ε de un núcleo, pero no reúne suficientes vecinos para ser núcleo. Un punto que no cumple ninguna condición queda como ruido. ε fija la escala de cercanía; min_samples fija cuánta evidencia de densidad se exige. DBSCAN usa una sola escala y puede fallar con densidades diferentes; HDBSCAN considera varias escalas.

II.7. Primero se construye un grafo: cada observación es un nodo y las conexiones representan similitud. De ese grafo se obtiene un laplaciano, por ejemplo L = D − W. Los eigenvectores de eigenvalores pequeños dan nuevas coordenadas que respetan las conexiones; luego se agrupan esas coordenadas. Así, dos medias lunas pueden quedar separadas aunque k-medias las corte mal al fijarse en la distancia a los centros.

II.8. Para un punto, a es su distancia media a su propio grupo y b la menor distancia media a otro grupo. Su silueta es (b−a)/max(a,b); si es negativa, parece más próximo a otro grupo. La silueta y la inercia son internas: no necesitan etiquetas. ARI y NMI son externos: comparan con una partición de referencia. Para medir estabilidad repetiría el ajuste con otras semillas o muestras y compararía las particiones, por ejemplo con ARI.

II.9. Si Xc es la matriz centrada y Xc = U S Vᵀ, entonces C = XcᵀXc/(n−1) = V[S²/(n−1)]Vᵀ. Las columnas de V son las direcciones principales, sⱼ²/(n−1) son sus varianzas y U S da las coordenadas de las observaciones. La SVD obtiene todo esto sin construir una matriz de covarianza enorme. También evita multiplicar XcᵀXc de forma explícita, lo que puede aumentar los errores de redondeo.

II.10. PCA probabilístico escribe x = μ + Wz + ε, con z normal estándar y ruido ε normal de covarianza σ²I: todas las variables tienen la misma varianza residual. Análisis factorial usa también factores latentes, pero permite una covarianza residual diagonal Ψ, distinta para cada variable. Frente al PCA clásico, ambos ofrecen una distribución explícita: se pueden estimar probabilidades, tratar incertidumbre y comparar modelos mediante verosimilitud.

## Parte III. Desarrollo

### III.1. Análisis de componentes principales

III.1(a). Con datos centrados, sea C = XcᵀXc/(n−1). La varianza de la proyección sobre una dirección unitaria w es wᵀCw. Se maximiza esa cantidad con la restricción wᵀw = 1. El lagrangiano es ℒ(w, λ) = wᵀCw − λ(wᵀw − 1). Al derivar respecto de w: 2Cw − 2λw = 0, de donde Cw = λw. Las soluciones estacionarias son eigenvectores de C. Como wᵀCw = λ para un eigenvector unitario, se escoge el del mayor eigenvalor: es la dirección de mayor varianza.

III.1(b). La reconstrucción ortogonal de una observación centrada es wwᵀx. El residuo x − wwᵀx es perpendicular a la proyección; por Pitágoras, ||x||² = ||wwᵀx||² + ||x − wwᵀx||². Al sumar sobre las observaciones, el error de reconstrucción es la variación total menos la variación conservada en w. Por ello maximizar wᵀCw minimiza el error cuadrático. Para q componentes ocurre lo mismo con la proyección sobre el subespacio que forman.

III.1(c). Dos criterios son elegir el menor q que alcance un porcentaje fijado de varianza acumulada y buscar un codo en el gráfico de sedimentación. El porcentaje es fácil de aplicar, pero el umbral es una decisión arbitraria y puede conservar ruido. El codo muestra dónde disminuye la ganancia de cada componente, pero puede ser ambiguo o no aparecer. Estandarizaría antes de PCA si las variables tienen unidades o escalas muy distintas y quiero que ninguna domine sólo por su magnitud. Si todas comparten escala y sus diferencias de variación son relevantes, bastaría centrar.

### III.2. Métodos no lineales de reducción de dimensionalidad

III.2(a). PCA con kernel busca componentes principales en un espacio de características no lineal. Calcula productos internos mediante un kernel, sin escribir las nuevas coordenadas de cada dato. Isomap intenta conservar distancias a lo largo de una variedad: forma un grafo de vecinos, aproxima distancias geodésicas por caminos cortos y aplica MDS. t-SNE intenta conservar vecindades locales: convierte cercanías en probabilidades en alta y baja dimensión y ajusta el mapa para que se parezcan.

III.2(b). La perplejidad controla aproximadamente cuántos vecinos influyen en las similitudes de t-SNE. Un valor bajo pone más atención en vecindades muy locales y puede fragmentar el dibujo; uno alto incorpora una escala más amplia. No hay un valor universal: conviene probar varios y observar si la estructura local importante se mantiene.

III.2(c). t-SNE está diseñado para mostrar vecindades locales, no para conservar áreas de los grupos ni distancias globales. Por eso dos islas lejanas en la figura no tienen que estar igual de lejos en los datos originales; una isla grande tampoco tiene que representar un grupo más variado. Además, el mapa depende del conjunto usado para ajustarlo y la versión estándar no ofrece una regla directa para colocar observaciones nuevas. Si necesito proyectar datos futuros, usaría un método que sí tenga esa regla, como PCA.

### III.3. Elegir y validar un agrupamiento

III.3(a). Primero aclararía qué significa que dos observaciones sean parecidas para el problema. Revisaría faltantes, duplicados, valores atípicos y variables que no aportan. Después examinaría unidades y escalas: si una variable domina la distancia sólo por su unidad, la estandarizaría o escogería otra medida de similitud. También miraría correlaciones y dimensión, porque muchas variables redundantes pueden ocultar la estructura. Guardaría cada decisión para poder repetir el análisis.

III.3(b). k-medias supone grupos relativamente compactos alrededor de centros; es un buen primer intento si las escalas son comparables y los grupos parecen de tamaño parecido, pero obliga a asignar todos los puntos. Una GMM permite grupos elípticos mediante covarianzas y entrega probabilidades de pertenencia; sería útil si hay traslape, aunque requiere cuidar el número de parámetros. HDBSCAN puede descubrir formas irregulares y marcar ruido sin fijar K, además de tolerar mejor cambios de densidad. Preferiría uno u otro al mirar formas, tamaños, puntos aislados, estabilidad y el significado de los grupos; no sólo una métrica.

III.3(c). Compararía varios ajustes con índices internos adecuados, como silueta, y comprobaría si los grupos se sostienen al cambiar semillas, muestras o parámetros. Miraría también sus tamaños, perfiles y ejemplos concretos para ver si tienen sentido en el contexto. Si después apareciera una referencia externa, usaría ARI o NMI, sin haberla usado para elegir el modelo. Ningún índice interno prueba que existan grupos verdaderos: sólo mide una propiedad geométrica o estadística según una definición de similitud elegida por nosotros.
