# Guía del Miniproyecto 1 — Comparación de agrupamientos

## Entrega oficial

- Producto: notebook Jupyter ejecutado, individual.
- Nombre: `MP1_Apellido_Nombre.ipynb`.
- Peso: 30 % de la materia.
- Datos: 210 granos de trigo, 7 medidas geométricas y una variedad usada únicamente para validación externa.

## Regla crítica

La columna `variedad` **no se usa** para escalar, elegir `k`, ajustar parámetros ni escoger el mejor modelo. Se reserva hasta la validación externa final.

## Estructura del notebook

1. Introducción y descripción del problema.
2. Exploración, correlaciones, distribuciones y escalamiento justificado.
3. Elección del número de grupos con al menos tres criterios.
4. k-medias; jerárquico con al menos tres enlaces y dendrograma; GMM con al menos dos covarianzas; DBSCAN; HDBSCAN.
5. Tabla de silueta, Davies-Bouldin y Calinski-Harabasz.
6. Estabilidad de al menos tres métodos con 30 o más remuestreos.
7. Validación externa con ARI, NMI y tabla de contingencia.
8. Perfil del agrupamiento recomendado.
9. Conclusiones, supuestos, limitaciones y trabajo futuro.

## Lista de control

- [x] Semillas fijas en todo proceso aleatorio.
- [x] Decisiones explicadas en Markdown, no sólo código.
- [x] Parámetros justificados y ruido tratado explícitamente.
- [x] Figuras con título, ejes y leyenda.
- [x] Resultados visibles después de reiniciar y ejecutar todo.
- [x] Recomendación sustentada en geometría, métricas, estabilidad e interpretación.

## Archivos de apoyo

- `enunciado-miniproyecto-01-agrupamiento.pdf`: instrucciones oficiales.
- `seeds-dataset.csv`: copia local de los datos.
- `seeds_dataset.txt`: archivo original de UCI usado por el notebook.
- `MP1_Ortiz_Rivero_Julian_Emiliano.ipynb`: entrega final ejecutada.
- `revision-criterios-miniproyecto-01.md`: correspondencia entre rúbrica y secciones.
