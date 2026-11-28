# SECOM: detección de fallos en un proceso de fabricación

Proyecto personal de ciencia e ingeniería de datos sobre el dataset SECOM (UCI):
1.567 lotes de fabricación de semiconductores con 590 sensores y una etiqueta de
paso o fallo. Cubre el ciclo completo: ETL, almacenamiento en PostgreSQL, modelos
y un dashboard.

## Qué hace
1. **ETL (`etl.py`)**: lectura del CSV, corrección de fechas, eliminación de
   144 columnas inútiles (116 constantes y 28 con más del 50 % de valores
   perdidos) y registro de lo eliminado.
2. **Exploración (`eda.py`)**: fallos por mes, separación por fecha
   (entrenamiento hasta septiembre, prueba en octubre) e imputación con la
   mediana calculada solo con el entrenamiento.
3. **Modelos (`modelos.py`)**: random forest como referencia, con evaluación
   por PR-AUC, precisión y recall.
4. **Base de datos (`db.py`, `docker-compose.yml`)**: PostgreSQL en Docker con
   una tabla cruda (`secom_raw`) y otra limpia (`secom_clean`).
5. **Dashboard (`dashboard.py`)**: indicadores y fallos por mes con Streamlit.


## Hallazgos
- **Fechas corruptas en la copia de Kaggle:** las fechas con día de 1 a 12
  tenían el día y el mes intercambiados (446 filas fuera de julio-octubre).
  Se detectó porque el orden temporal no era creciente y se corrigió.
- **Deriva del proceso:** el porcentaje de fallos pasa del 22 % en julio al
  3 % en septiembre.
- **Resultado de los modelos:** no superan al azar de forma clara.

| Modelo | PR-AUC entrenamiento | PR-AUC prueba |
| --- | --- | --- |
| Azar (proporción de fallos) | | 0,061 |
| Random forest, 446 variables | 1,00 | 0,0715 |
| Random forest, 30 variables, profundidad 5 | 0,84 | 0,0693 |

Con solo 22 fallos en la prueba y el proceso cambiando en el tiempo, los
modelos de árboles sobreajustan y no generalizan al último mes.

## Cómo ejecutarlo
1. Descarga SECOM (por ejemplo de UCI) y guárdalo en `data/uci-secom.csv`.
2. `pip install -r requirements.txt`
3. Crea un `.env` con `POSTGRES_USER`, `POSTGRES_PASSWORD` y `POSTGRES_DB`.
4. `docker compose up -d`
5. Ejecuta `etl.py`, después `db.py` para cargar las tablas.
6. `python -m streamlit run dashboard.py`

## Limitaciones y siguientes pasos
- Probar LightGBM y un autoencoder como detector de anomalías.
- Validación cruzada temporal para una estimación menos ruidosa.