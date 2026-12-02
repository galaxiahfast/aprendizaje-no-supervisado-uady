# Resumen de la clase 7 — PCA

PCA encuentra direcciones ortogonales que explican la mayor varianza posible. Convierte variables posiblemente correlacionadas en componentes no correlacionados ordenados por varianza explicada.

## Construcción

1. Centrar los datos y, si las unidades difieren, estandarizarlos.
2. Calcular la matriz de covarianza.
3. Obtener eigenvalores y eigenvectores.
4. Ordenar los eigenvectores por eigenvalor descendente.
5. Proyectar los datos para obtener los scores.

Los eigenvectores son direcciones principales; los eigenvalores son la varianza capturada. Las cargas ayudan a interpretar qué variables participan en cada componente.

La SVD permite calcular PCA directamente sobre la matriz centrada y suele ser más estable numéricamente. La mejor reconstrucción lineal de rango `k` descarta las componentes restantes; su error cuadrático se relaciona con la suma de los eigenvalores omitidos.

PCA es sensible a escala y atípicos. Una proyección bidimensional útil para visualizar no implica que dos componentes conserven toda la información.

## Aclaraciones de la sesión

- Antes de PCA hay que centrar la nube; si las unidades no son comparables también se estandariza.
- Los eigenvectores dan los nuevos ejes y los eigenvalores indican cuánta variabilidad captura cada uno.
- Para que una gráfica no deforme visualmente las direcciones conviene usar una relación de aspecto igual en ambos ejes.
- SVD permite obtener las componentes sin formar explícitamente la matriz de covarianza.
- La interpretación estadística debe cuidarse para no convertir una técnica descriptiva en una afirmación sobre las personas o el fenómeno estudiado.
