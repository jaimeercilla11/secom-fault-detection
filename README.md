# Detección de fallos con datos SECOM

Proyecto de prácticas para construir un pipeline de detección de fallos en un
entorno de fabricación a partir de lecturas de sensores.

El objetivo es predecir si un lote pasará o fallará la prueba final antes de
que ocurra el fallo, utilizando variables temporales de sensores. Como las
fallas son poco frecuentes, la exactitud no es una métrica adecuada: el modelo
se evaluará principalmente con recall, precisión y PR-AUC.

## Datos

Se utiliza el conjunto de datos **SECOM** de UCI:

- 1.567 muestras.
- 591 variables de sensores.
- Una marca temporal.
- Una etiqueta `Pass/Fail`:
  - `-1`: lote correcto.
  - `1`: fallo.

Las clases están desbalanceadas: únicamente alrededor del 6 % de las muestras
pertenece a la clase de fallos.

El archivo original se conserva sin modificar en `data/uci-secom.csv`.

## Estado actual

El proyecto incluye:

- Extracción del CSV original.
- Corrección de las fechas con formato ambiguo.
- Eliminación de variables con más del 50 % de valores nulos.
- Eliminación de variables con un único valor.
- Separación temporal entre entrenamiento y prueba.
- Imputación con la mediana calculada sobre el conjunto de entrenamiento.
- Exploración inicial de resultados y registros de eliminación.

Pendiente:

- Análisis exploratorio gráfico.
- Modelo base y modelo avanzado.
- Evaluación con métricas apropiadas para clases desbalanceadas.
- Detector de anomalías.
- Dashboard o reporte.

## Pipeline

1. `etl.py` lee el CSV raw.
2. Corrige la columna `Time`.
3. Elimina columnas con demasiados nulos o sin variabilidad.
4. Guarda `data/secom_limpio.csv`.
5. Guarda en `data/columnas_eliminadas.csv` el motivo de eliminación de cada
   columna.
6. `eda.py` divide los datos por fecha e imputa los valores restantes.

La partición temporal utilizada actualmente es:

- Entrenamiento: antes del 1 de octubre de 2008.
- Prueba: desde el 1 de octubre de 2008.

La mediana se calcula solo con el conjunto de entrenamiento y se aplica después
al conjunto de prueba.

## Ejecución

Se requieren Python y pandas.

```bash
python etl.py
python eda.py
```

Desde la raíz del proyecto.

## Métricas previstas

El rendimiento del modelo se evaluará con:

- Recall de la clase de fallo.
- Precisión.
- F1-score.
- PR-AUC.
- Matriz de confusión.

No se utilizará la exactitud como métrica principal debido al fuerte
desbalanceo de las clases.

## Próximos pasos

- Crear gráficos temporales y un resumen estadístico de sensores.
- Entrenar una regresión logística o Random Forest como modelo base.
- Compararlo con LightGBM o XGBoost.
- Ajustar el umbral de decisión según los costes de falsos positivos y negativos.
- Entrenar un detector de anomalías basado en un autoencoder.
- Publicar los resultados en un dashboard y documentar las limitaciones.