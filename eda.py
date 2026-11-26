import pandas as pd

def cargar_limpio(ruta):
    df = pd.read_csv(ruta, parse_dates=["Time"])
    return df

def fallos_por_mes(df):
    meses = df["Time"].dt.month
    lotes = pd.crosstab(meses, df["Pass/Fail"])
    return lotes

if __name__ == "__main__":
    df = cargar_limpio("data/secom_limpio.csv")
    print(df.shape)
    print(df["Time"].dtype)
    print(df["Pass/Fail"].value_counts())

    tabla = fallos_por_mes(df)
    print(tabla)
    print(tabla.sum())
