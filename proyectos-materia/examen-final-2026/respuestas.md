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
