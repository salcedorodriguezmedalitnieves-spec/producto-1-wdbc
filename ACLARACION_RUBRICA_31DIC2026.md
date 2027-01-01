## Aclaración del alcance y alternativa de evaluación - 31/12/2026

La estudiante confirmó que el profesor autorizó validación cruzada anidada en lugar de una prueba nueva. Esta autorización se registra según lo comunicado por la estudiante; no se adjunta una constancia docente ni se transforma la prueba histórica en una prueba intacta.

Se conservan las 35 evaluaciones externas y las 3185 predicciones OOF ya calculadas. Cada caso de desarrollo recibe una predicción externa por familia; su etiqueta no participa en el entrenamiento, búsqueda ni elección de umbral del modelo que lo predice. La comparación entre familias sigue siendo exploratoria y el stacking conserva su composición histórica.

El uso evaluado es clasificación retrospectiva de imágenes FNA con las 30 mediciones ya disponibles, no predicción anterior a la toma de muestra ni uso clínico. UCI documenta que los predictores se calculan de imágenes digitalizadas de aspirado y separa ID, diagnóstico objetivo y características de imagen. El momento de disponibilidad del predictor se define al finalizar la extracción de características, antes de ejecutar el clasificador. Diagnóstico e ID no entran en X. No se inventan fechas clínicas ni independencia entre pacientes no verificable en esta exportación.

Fuente primaria: https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic ; DOI: 10.24432/C5DW2B. La etapa de adquisición está documentada; las fechas individuales y la secuencia del diagnóstico asistencial no están disponibles. Cualquier uso clínico futuro exige verificarlas por separado.
