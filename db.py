import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

from etl import extraer
from eda import cargar_limpio

import pandas as pd


def conectar():
    load_dotenv()
    usuario = os.getenv("POSTGRES_USER")
    contrasena = os.getenv("POSTGRES_PASSWORD")
    base = os.getenv("POSTGRES_DB")
    host = os.getenv("POSTGRES_HOST", "localhost")
    puerto = os.getenv("POSTGRES_PORT", "5432")
    url = f"postgresql+psycopg2://{usuario}:{contrasena}@{host}:{puerto}/{base}"
    return create_engine(url)


def cargar_tabla(df, nombre, engine):
    df.to_sql(nombre, engine, if_exists="replace", index=False, chunksize=500)

def consultar(sql, engine):
    return pd.read_sql(text(sql), engine)


if __name__ == "__main__":
    engine = conectar()

    sql_limpia = """
        SELECT EXTRACT(MONTH FROM "Time") AS mes,
               COUNT(*) AS lotes,
               SUM(CASE WHEN "Pass/Fail" = 1 THEN 1 ELSE 0 END) AS fallos
        FROM secom_clean
        GROUP BY mes
        ORDER BY mes
    """
    print(consultar(sql_limpia, engine))

    sql_cruda = """
        SELECT SUBSTRING("Time" FROM 6 FOR 2) AS mes, COUNT(*) AS lotes
        FROM secom_raw
        GROUP BY mes
        ORDER BY mes
    """
    print(consultar(sql_cruda, engine))