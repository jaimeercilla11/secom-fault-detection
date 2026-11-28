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

def imputar_mediana(df_entrenamiento, df_prueba):
    sensores = df_entrenamiento.columns.drop(["Time", "Pass/Fail"])
    mediana_entrenamiento = df_entrenamiento[sensores].median()

    df_entrenamiento_copia = df_entrenamiento.copy()
    df_prueba_copia = df_prueba.copy()

    df_entrenamiento_copia = df_entrenamiento_copia.fillna(mediana_entrenamiento)
    df_prueba_copia = df_prueba_copia.fillna(mediana_entrenamiento)

    return df_entrenamiento_copia, df_prueba_copia

if __name__ == "__main__":
    df = cargar_limpio("data/secom_limpio.csv")

    tabla = fallos_por_mes(df)

    entrenamiento, prueba = separar_por_fecha(df, "2008-10-01")

    sensores = entrenamiento.columns.drop(["Time", "Pass/Fail"])

    print("--- ANTES DE IMPUTAR ---")
    print("Huecos en entrenamiento:", entrenamiento[sensores].isna().sum().sum())
    print("Huecos en prueba:", prueba[sensores].isna().sum().sum())

    entrenamiento_imp, prueba_imp = imputar_mediana(entrenamiento, prueba)

    print("\n--- DESPUÉS DE IMPUTAR ---")
    print("Huecos en entrenamiento:", entrenamiento_imp[sensores].isna().sum().sum())
    print("Huecos en prueba:", prueba_imp[sensores].isna().sum().sum())

