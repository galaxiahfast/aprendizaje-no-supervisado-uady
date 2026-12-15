# Clase 9 — Aprendizaje de variedades

**Material:** [presentación oficial](presentacion-variedades.pdf) y [laboratorio oficial](https://github.com/CursosFMAT/Aprendizaje_No_Supervisado/blob/main/Sesion_9/laboratorio_variedades.ipynb). La grabación de esta sesión no está entre los archivos locales. La fecha del 3 de diciembre se deduce de que en la grabación del día 4 el profesor se refiere a Isomap como tema visto «ayer»; no aparece una fecha explícita en la planeación.

## Idea central

PCA busca un subespacio lineal. Cuando los datos se encuentran cerca de una superficie curva de dimensión baja, una proyección lineal puede superponer puntos que están lejos si se recorre esa superficie. El ejemplo del rollo suizo lo muestra: dos puntos de capas vecinas tienen poca distancia euclidiana en 3D, pero pueden estar muy separados a lo largo de la hoja. La elección del método depende de qué relación se quiere conservar: distancias globales, distancias sobre la variedad o vecinos cercanos.

## MDS: conservar disimilitudes

El escalamiento multidimensional (MDS) coloca los objetos en pocas dimensiones para que las distancias entre ellos se aproximen a una matriz de disimilitudes. Puede partir sólo de esa matriz, incluso cuando no se conocen las variables originales. El **MDS clásico** recupera una matriz de productos internos mediante doble centrado de las distancias al cuadrado, `B = -1/2 C D² C`, y obtiene las coordenadas con una eigendescomposición. Si las distancias originales son euclidianas, su resultado coincide con las puntuaciones de PCA, salvo rotación o signo.

El **MDS métrico** minimiza iterativamente el *stress*, la discrepancia entre las distancias originales y las del mapa. Una gráfica de Shepard compara ambas. El MDS no métrico conserva principalmente el orden de las disimilitudes. Una proyección de dos dimensiones siempre sacrifica algo de la geometría original; conviene medir cuánto, no juzgar sólo la apariencia.

## Isomap: conservar distancias geodésicas

Isomap construye un grafo de `k` vecinos, estima las distancias sobre la variedad con caminos mínimos y aplica MDS clásico a esas distancias. En el rollo suizo puede «desenrollar» la hoja que PCA aplasta. `k` es decisivo: si es demasiado pequeño, el grafo se desconecta; si es grande, aparecen atajos entre capas y se pierde la geometría de la hoja. El ruido, los huecos y la presencia de varias variedades también pueden hacer poco fiables las geodésicas. Además, la matriz de distancias entre todos los puntos exige memoria cuadrática en el número de observaciones.

## t-SNE: conservar vecindades

t-SNE representa la similitud entre puntos mediante probabilidades: usa gaussianas en el espacio original y una distribución t de Student, de colas pesadas, en el mapa. Ajusta las posiciones minimizando `KL(P || Q)`. La **perplejidad** controla el número efectivo de vecinos que observa cada punto. La función de costo penaliza mucho separar vecinos reales y bastante menos alterar distancias largas: por eso t-SNE sirve principalmente para explorar estructura local.

Tres lecturas son engañosas: el tamaño de una isla no mide la dispersión original, la separación entre islas no representa necesariamente su distancia real y los ejes no son componentes interpretables como los de PCA. Una perplejidad baja incluso puede formar «grupos» visuales a partir de ruido. El inicio y la semilla cambian la disposición del mapa. No se debe elegir la configuración porque produzca la figura esperada ni usar el mapa 2D como prueba de que existen grupos.

## Práctica y criterio de comparación

El laboratorio compara PCA, MDS, Isomap y t-SNE en una muestra de Fashion-MNIST. Primero reduce a unas 50 componentes con PCA para acelerar los métodos posteriores; MDS e Isomap serían costosos sobre las 70 000 imágenes completas. Se comparan los mapas con **confiabilidad** (*trustworthiness*, conservación de vecinos), correlación de distancias y, sólo como evaluación externa, etiquetas de prendas. En la presentación, t-SNE logra un mapa legible y buena conservación local, mientras que PCA y MDS reflejan mejor la geometría global. Isomap aporta poco si los datos no forman una única variedad suave.

**Para recordar:** una visualización es una representación con pérdidas. Hay que declarar qué preserva, probar la sensibilidad a parámetros y semillas y comprobar sus conclusiones con medidas y con el problema original.
