# Sesión 5: desarrollo conforme a los materiales docentes

**Estudiante:** Medalit Nieves Salcedo Rodriguez.  
**Curso:** Machine Learning y Deep Learning, UPeU, 2026-2.  
**Docente:** Johann A. Ospina-Galindez.

## 1. Materiales revisados antes del desarrollo

- Guía de estudio individual, ruta de aprendizaje y diapositivas S05_Metricas_Validacion.
- Plantillas docentes de teoría y auditoría, incluido el Colab actualizado.
- Grabación del 20 de diciembre de 2026: transcripción automática hasta el final y fotogramas de toda la grabación, contrastados con diapositivas y código. El reconocimiento tiene errores: no se usa como fuente única de fórmulas ni cifras. No se afirma escucha humana literal continua.
- Lecturas pertinentes: James et al. (2023), §§5.1-5.2; Kaufman et al., secciones sobre fuga y prevención; Raschka (2018), §§1-3.
- Finalmente, lectura completa de las dos páginas de la guía posterior y revisión del Producto 2 para identificar sus datos, familias, resultados y protocolo histórico.

## 2. Práctica de teoría: seguir la plantilla y comprobar resultados

Abrir `S05_Practica_Teoria.ipynb` y leer las celdas en su orden original.

1. Preparación: NumPy, pandas, matplotlib, scikit-learn e imbalanced-learn; semillas reproducibles.
2. Regresión: implementar MAE, RMSE, R² y MAPE; contrastar con la diapositiva y scikit-learn. Se corrige RMSE de la plantilla para calcular la raíz del promedio de errores cuadrados.
3. Clasificación: matriz de confusión; exactitud, precisión, sensibilidad, especificidad, F1/F2, exactitud balanceada y MCC. Explicar el efecto del desbalance en promedios macro y ponderado.
4. Discriminación: AUC por pares, curva ROC e integral; AP y curva precisión-recuperación con su prevalencia de referencia.
5. Umbral: minimizar costo con validación; evaluar la regla elegida sobre prueba sin ajustar allí el umbral.
6. Calibración: confiabilidad, ECE, Brier y log loss; comparar Naive Bayes, Platt e isotónica. Separar calibración de discriminación.
7. Validación: KFold manual, estratificación, GroupKFold, TimeSeriesSplit con gap y variabilidad de una partición. Evitar regenerar los datos de grupos después de calcular sus métricas.
8. Desbalance: pesos balanced calculados a mano; punto SMOTE; comparación sin corrección, ponderación y remuestreo. Interpretar ranking, sensibilidad, precisión, probabilidad media y Brier.
9. Completar ejercicios 8-10 y preguntas 6-7, además de conservar completos los anteriores. Todas las celdas de cálculo se ejecutaron; las salidas y comprobaciones están guardadas.

## 3. Auditoría: conservar el ejemplo heredado y corregirlo aparte

Abrir `S05_Auditoria_Fuga.ipynb`.

1. Ejecutar H1-H6 sin alterar su código: contienen el caso heredado que se debe auditar.
2. Examinar variables posteriores, ID, duplicados, pacientes compartidos, muestras sintéticas en prueba y tasas por año. Completar la tabla 2.6 con evidencia y correcciones.
3. En la parte 3, quitar duplicados y variables indebidas; entrenar con 2021-2023 y reservar 2024. Pipeline de ColumnTransformer, imputación, escalado, OneHotEncoder, SMOTE, SelectKBest y RandomForestClassifier.
4. Usar StratifiedGroupKFold por paciente para la selección. Elegir umbral mediante OOF del entrenamiento. La selección del mejor estimador antes del OOF conserva una limitación del procedimiento docente y se declara.
5. En la parte 4, comparar las métricas antes/después y ejecutar la ablación acumulativa. No confundir sus pasos con efectos causales aislados ni comparar AP sin considerar la prevalencia.
6. Resumir en una página: tabla de fugas, protocolo, microtabla, gráfico e interpretación. Archivo `S05_Resumen_Auditoria_Fuga.pdf`.
7. Concluir que el caso simulado no está listo para desplegar: quedan cronología, pacientes realmente nuevos, calibración y validación prospectiva. La prueba temporal docente comparte personas entre años.

## 4. Proyecto: aplicar lo pertinente a los datos del Producto 2

Abrir `S05_Proyecto_WDBC.ipynb` y ejecutar sus secciones de arriba abajo. Conservar `datos_wdbc.csv` y `Producto2_resultados_originales.csv` junto al notebook. En Colab, la celda de preparación recupera esos dos archivos públicos únicamente si faltan y verifica su integridad.

1. Recuperar los mismos 569 casos WDBC y 30 predictores numéricos; objetivo maligno = 1. Revisar faltantes y duplicados.
2. Reproducir la partición histórica, semilla 2026: 455 desarrollo y 114 prueba histórica. Esta última ya fue consultada en P2: no se presenta como prueba nueva intacta ni se vuelve a evaluar en esta reevaluación.
3. Principal AUC-ROC; secundarias AP, sensibilidad y Brier. Mostrar prevalencia. Usar FN:FP = 5:1 solo como supuesto académico ilustrativo.
4. Evaluar siete familias del P2: base k-NN(5), logística, k-NN ajustado, árbol podado, random forest, HistGB y stacking. La composición del stacking se fija a partir del estudio histórico; se declara esa dependencia.
5. Cinco folds externos estratificados; búsqueda de hiperparámetros con tres folds internos. Elegir el umbral con otro OOF interno que también encapsula la búsqueda. El fold externo no participa en elegir parámetros ni umbral.
6. Ajustar imputación y escalado dentro de Pipeline. No aplicar OneHotEncoder a columnas numéricas ni inventar pacientes/grupos/fechas. No imponer SMOTE o selección de variables sin justificación: esos componentes se desarrollan en el caso docente donde sí corresponden.
7. Guardar puntuaciones por fold, predicciones externas a cada entrenamiento, parámetros elegidos y comparación con los resultados originales P2.
8. Generar curvas ROC, PR, confiabilidad, comparación P2/nueva y matriz de confusión. Interpretar resultados y diferencias usando la salida real.
9. Registrar cada variable y su momento documentable en `diccionario_disponibilidad.csv`. Indicar explícitamente qué cronología e identidad no pueden comprobarse con esta exportación.
10. Documentar en 2-3 páginas métricas, protocolo, resultados, auditoría, límites, fuentes y lista de cotejo. La lista no marca como cumplidos retrospectivamente los criterios que los datos no permiten demostrar.

## 5. Cómo solicita el docente que se envíe

La guía posterior especifica:

- **Actividad individual de clase:** dos enlaces de Colab, con permiso de lectura, de las prácticas completas y ejecutadas.
- **Avance del proyecto:** documento **Métricas y protocolo de validación**, de **2 a 3 páginas**, y notebook actualizado en el **repositorio de GitHub del equipo**, con enlace al **commit correspondiente**.
- **Producto de taller:** resumen de auditoría de **una página**, con fugas, protocolo corregido, comparación y gráfico.
- El trabajo puede elaborarse en equipo, pero la **entrega en Lamb es individual**. La página es **Entregable de la sesión 5**, curso 222846, elemento 537280. La fecha mostrada es **3 de enero de 2027, 23:59**.

El paquete añade un ZIP como respaldo reproducible; el ZIP no sustituye los enlaces de Colab ni el commit de GitHub. Los enlaces finales se incluyen en el informe y en `Enlaces_de_entrega.md`. La existencia de archivos locales no implica que Lamb haya recibido el trabajo: debe comprobarse la lista «Documentos entregados» al terminar.

## Transparencia

Datos docentes de auditoría simulados; datos WDBC públicos para un ejercicio académico. No hay evidencias de ejecución fabricadas ni capturas del profesor presentadas como resultados propios. Se utilizó asistencia de IA para código, comprobaciones y redacción. La revisión de lecturas corresponde a las secciones pertinentes, no a una afirmación de lectura íntegra de todos los libros.
