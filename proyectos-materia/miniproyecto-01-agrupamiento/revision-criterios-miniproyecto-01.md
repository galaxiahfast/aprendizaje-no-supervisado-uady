# Revisión de criterios del Miniproyecto 1

Notebook final: `MP1_Ortiz_Rivero_Julian_Emiliano.ipynb`.

| Criterio | Valor | Evidencia en el notebook | Estado |
| --- | ---: | --- | --- |
| Exploración y preprocesamiento | 10 | Descriptivos, histogramas, correlaciones, dispersión, variable derivada y comparación con/sin escala | Completo |
| Número de grupos | 15 | Codo, silueta, Davies-Bouldin, Calinski-Harabasz, dendrograma y BIC; discusión de desacuerdos | Completo |
| Aplicación de métodos | 20 | k-medias, cuatro enlaces jerárquicos, GMM, DBSCAN y HDBSCAN con parámetros justificados | Completo |
| Validación interna y estabilidad | 15 | Tabla común, tratamiento del ruido y 30 pares de submuestras para tres métodos | Completo |
| Validación externa | 10 | ARI, NMI y tabla de contingencia; las etiquetas se usan sólo al final | Completo |
| Interpretación | 10 | Tamaños, medias originales/estandarizadas, eta cuadrada, cajas y árbol descriptivo | Completo |
| Conclusiones | 10 | Recomendación, relación con supuestos, limitaciones y posibles extensiones | Completo |
| Calidad del notebook | 10 | Semillas fijas, 28 celdas totales, 16 celdas de código ejecutadas, salidas visibles y figuras rotuladas | Completo |

## Comprobaciones realizadas

- 210 observaciones y 7 variables de agrupamiento, sin faltantes.
- El archivo original de UCI se lee con `sep=r"\s+"` para tolerar espacios y tabuladores.
- Las 16 celdas de código se ejecutan desde cero sin errores.
- El notebook contiene 10 figuras y todas las tablas solicitadas.
- La variedad no participa en el preprocesamiento ni en la selección de parámetros.
