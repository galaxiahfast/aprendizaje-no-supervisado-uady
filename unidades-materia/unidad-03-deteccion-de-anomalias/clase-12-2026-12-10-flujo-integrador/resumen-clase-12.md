# Clase 12 — Flujo integrador y cierre

**Fecha:** 10 de diciembre de 2026. **Material:** [presentación oficial](presentacion-flujo-integrador.pdf), [laboratorio oficial](https://github.com/CursosFMAT/Aprendizaje_No_Supervisado/blob/main/Sesion_12/laboratorio_flujo_integrador.ipynb) y grabación local (1 h 57 min, excluida de GitHub). La grabación comienza con **LOF**, tema que había quedado pendiente de la sesión 11, y luego pasa al flujo integrador.

Al inicio, el profesor aclara que ésta es la **última clase** y que la antigua planeación de 14 sesiones se redujo. Los temas retirados no deben confundirse con clases para las que haya que buscar un video.

## Continuación de la sesión 11: LOF

La primera parte retoma el **factor de valor atípico local (LOF)**. Compara la densidad de alcanzabilidad de cada punto con la de sus vecinos; un valor alto indica que está menos acompañado que ellos. Su utilidad aparece cuando los grupos normales tienen densidades distintas y un criterio global marcaría por error al grupo más disperso. Hay que estandarizar las variables, elegir `k` con cuidado y recordar que un grupo de anomalías puede parecer normal si sus integrantes son vecinos entre sí. Después comienza el cierre integrador.

## El análisis es un flujo de decisiones

El recorrido del curso une **pregunta y datos → preparación → reducción de dimensionalidad → agrupamiento → detección de anomalías → evaluación e interpretación → decisión y monitoreo**. El orden y la presencia de esas etapas dependen del problema. Cada transformación cambia lo que la siguiente puede encontrar. Por eso conviene documentar variables, escalas, criterios de selección, semillas y supuestos, y volver a revisar el flujo cuando cambien los datos.

La escala puede dominar el resultado antes de elegir un algoritmo: en el ejemplo de edad e ingreso, k-medias separa por la variable de mayor magnitud si no se estandariza. Del mismo modo, eliminar datos faltantes, codificar categorías o incluir variables derivadas define qué se considera «parecido» o «raro».

## Reducir, agrupar y detectar no siempre se ayudan

PCA puede quitar ruido y redundancia y hacer viables métodos de distancia en alta dimensión. Sin embargo, una anomalía que rompe una correlación puede aparecer en una **componente de baja varianza**, justo una que se descartaría al conservar sólo la varianza principal. La reducción debe evaluarse respecto de la tarea posterior, no sólo por su porcentaje de varianza explicada.

Hay varias formas de relacionar agrupamiento y anomalías: quitar extremos antes de ajustar k-medias o GMM; comparar cada caso con su propio grupo; o considerar el tamaño de un grupo como señal de rareza. Ninguna es automática. DBSCAN puede marcar ruido, pero ruido no equivale por sí solo a fraude, enfermedad o error. Si las anomalías forman grupos compactos, una detección dentro de cada grupo puede tratarlas como normales.

En el ejemplo **Cardio**, Mahalanobis con las 21 variables obtiene AP 0.464. Aplicar PCA antes y usar 6 componentes, elegidas sin etiquetas por el criterio de Kaiser, sube la AP a 0.587. Añadir una GMM y detectar dentro de cada grupo la baja a 0.137, porque las anomalías forman grupos propios. Es un ejemplo concreto de que más etapas no garantizan mejor resultado.

## Elegir una métrica para la pregunta real

- **Agrupamiento sin etiquetas:** inercia, silueta, Davies–Bouldin, Calinski–Harabasz, BIC y estabilidad miden aspectos distintos del resultado; ninguno certifica por sí solo una partición verdadera. ARI y NMI requieren etiquetas y se reservan para evaluación externa.
- **Reducción:** varianza y error de reconstrucción son útiles para PCA; en mapas no lineales importa cuántos vecinos se conservan y si la etapa posterior mejora.
- **Anomalías:** ROC-AUC evalúa el orden general. Cuando los positivos son raros, AP y precisión@`k` comunican mejor la cantidad de alertas útiles. La referencia de AP es la prevalencia, no cero.

En la presentación, el mismo poder de separación produce ROC-AUC parecidas al cambiar la prevalencia, pero la AP cae cuando las anomalías son menos frecuentes. Reportar la métrica sin prevalencia, capacidad de revisión o costos deja incompleta la conclusión.

## De puntuación a acción

Un detector produce puntuaciones y un orden. El **umbral** depende de la capacidad de revisar casos y de los costos de falsos positivos y falsos negativos. Si sólo pueden revisarse 100 casos diarios, interesa cuántas anomalías hay entre los 100 primeros. Una distancia de Mahalanobis o un LOF alto no es una probabilidad de fraude: harían falta etiquetas y calibración para hablar de probabilidades.

También existe retroalimentación incompleta: suelen obtenerse etiquetas sólo de los casos ya marcados, de modo que los errores que el sistema nunca muestra permanecen ocultos. Se debe vigilar la deriva de datos y revalidar el proceso.

## Sesgos y daño posible

«Sin etiquetas» no significa «sin sesgos». Los datos pueden representar de forma desigual a distintos grupos; las variables elegidas pueden ser sustitutos de atributos sensibles; y un grupo legítimo poco frecuente puede quedar marcado por un detector de densidad global. En el ejemplo simulado de la presentación, un grupo minoritario sin anomalías reales recibe muchas más alertas. La rareza estadística no justifica una sospecha sobre una persona.

El laboratorio audita tasas de alarma por grupos con **Adult**, incluso cuando sexo y raza se excluyen del modelo: otras variables pueden codificarlos indirectamente. Conviene medir resultados por grupo, documentar origen y límites de datos y modelos, proteger la privacidad y mantener revisión humana de decisiones que afecten a personas.

## Cierre de la práctica

El laboratorio combina Cardio para comparar flujos y Adult para auditar sesgos. Los criterios sin etiquetas, como Kaiser y BIC, sirven para justificar decisiones iniciales, pero no garantizan el valor óptimo para una tarea evaluada después. La conclusión del curso es justificar cada etapa por su supuesto, validar con más de un criterio y comunicar los límites del resultado antes de convertirlo en una acción.

## Aviso de evaluación durante la clase

El profesor explicó que la última evidencia sustituiría al Miniproyecto 3 y sería escrita, sin programación. Ese comentario del 10 de diciembre es histórico: el PDF del examen recibido después contiene las instrucciones finales. Esta organización no incluye soluciones del examen ni un notebook nuevo para el Miniproyecto 2.
