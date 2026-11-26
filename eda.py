import pandas as pd

def cargar_limpio(ruta):
    df = pd.read_csv(ruta, parse_dates=["Time"])
    return df

def fallos_por_mes(df):
    meses = df["Time"].dt.month
    lotes = pd.crosstab(meses, df["Pass/Fail"])
    return lotes

def separar_por_fecha(df, fecha_corte):
    df_entrenamiento = df[df["Time"] < fecha_corte]
    df_prueba = df[df["Time"] >= fecha_corte]
    return df_entrenamiento, df_prueba

if __name__ == "__main__":
    df = cargar_limpio("data/secom_limpio.csv")
    print(df.shape)
    print(df["Time"].dtype)
    print(df["Pass/Fail"].value_counts())

    tabla = fallos_por_mes(df)
    print(tabla)
    print(tabla.sum())

    entrenamiento, prueba = separar_por_fecha(df, "2008-10-01")
    print(entrenamiento.shape)
    print(prueba.shape)
    print(entrenamiento["Pass/Fail"].value_counts())
    print(prueba["Pass/Fail"].value_counts())
