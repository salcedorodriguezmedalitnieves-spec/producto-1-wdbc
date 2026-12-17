# Producto 1 — Clasificación WDBC con k-NN

Tema provisional: confirmar aprobación del foro e integrantes antes de entregar.

## Datos
569 registros, 30 predictores, diagnóstico (1 maligno, 0 benigno). Fuente UCI: https://doi.org/10.24432/C5DW2B (CC BY 4.0). Copia incluida en scikit-learn, sin identificadores; `datos_wdbc.csv` es la copia exportada.

## Ejecución
1. Instalar Python y `pip install -r requirements.txt`.
2. Abrir `S01_Producto1.ipynb` en Jupyter o Google Colab.
3. Reiniciar y ejecutar todas las celdas. No requiere subir datos manualmente: se cargan desde la copia pública incluida en scikit-learn.
4. Las salidas incluyen curvas, tablas, CSV y JSON.

Semilla principal 2026; prueba aislada; cinco semillas de desarrollo. Adaptado de la plantilla del docente Johann A. Ospina-Galindez (UPeU). IA: ChatGPT para adaptación, ejecución y redacción; revisión final a cargo del equipo. No es un instrumento clínico.

## Semana 3 — Modelos no lineales y estructura de los datos

- Se analizaron 569 muestras WDBC y 30 predictores con una partición estratificada 80/20 y validación cruzada de cinco folds (semilla 2026).
- SVM RBF alcanzó ROC-AUC de 0.9957 en validación cruzada y 1.0000 en prueba; su ventaja frente a logística L1 (0.9950 en CV) fue marginal respecto a la variabilidad entre folds.
- PCA conservó el 91.01 % de la varianza con siete componentes; t-SNE y UMAP mostraron separación visual parcial entre diagnósticos.
- K-Means con K = 2 obtuvo silueta de 0.3710 y estabilidad ARI de 0.9626; los grupos mostraron predominio benigno (90.3 %) y maligno (92.6 %), sin constituir categorías clínicas validadas.

[Notebook ejecutado](notebooks/S03_Avance_no_lineal_no_supervisado.ipynb) · [Informe de interpretaciones](informes/S03_Interpretaciones.docx) · [Figuras y tablas](resultados/semana3/) · [Auditoría L1–L2](resultados/auditoria_l1_l2/)


## Producto 2 — Estudio comparativo de modelos

- Comparación de siete configuraciones en WDBC con una partición estratificada 80/20 y validación cruzada de cinco particiones.
- El stacking obtuvo ROC-AUC medio de 0.995 ± 0.006. La regresión logística regularizada obtuvo 0.994 ± 0.006 y requirió menos tiempo de ajuste.
- [Notebook ejecutado](notebooks/Producto2_Estudio_comparativo.ipynb) · [Informe](informes/Producto2_Informe.docx) · [Figuras y tablas](resultados/producto2/).
