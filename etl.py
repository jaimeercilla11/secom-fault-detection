import pandas as pd
def extraer(ruta):
    df_raw = pd.read_csv(ruta)
    return df_raw

def corregir_fechas(df_raw):
    df_copy = df_raw.copy()
    t = pd.to_datetime(df_copy["Time"])
    swap = t.dt.day <= 12
    fixed = t.copy()
    fixed[swap] = pd.to_datetime(dict(
        year=t[swap].dt.year,
        month=t[swap].dt.day,
        day=t[swap].dt.month,
        hour=t[swap].dt.hour,
        minute=t[swap].dt.minute,
        second=t[swap].dt.second,
    ))
    assert fixed.is_monotonic_increasing
    df_copy["Time"] = fixed

    return df_copy

def quitar_columnas(df, umbral_nulos):
    df_copy = df.copy()
    sensores = df_copy.columns.drop(["Time", "Pass/Fail"])
    fraccion_nulos = df_copy[sensores].isna().mean()
    muchos_nulos = fraccion_nulos[fraccion_nulos > umbral_nulos].index
    distintos =  df_copy[sensores].nunique()
    unicos = distintos[distintos <= 1].index

    a_quitar = muchos_nulos.union(unicos)

    ambos = muchos_nulos.intersection(unicos)
    filas = []
    for col in a_quitar:
        if col in ambos:
            motivo = "ambos"
        elif col in muchos_nulos:
            motivo = "muchos nulos"
        else:
            motivo = "unico"
        filas.append((col, motivo))
    registro = pd.DataFrame(filas, columns=["Columna", "Motivo"])
    df_limpio = df_copy.drop(columns=a_quitar)


    return df_limpio, registro

def guardas(df, ruta):
    new_df = df.to_csv(ruta, index=False)
    return new_df

if __name__ == "__main__":
    data = "data/uci-secom.csv"
    data_raw = extraer(data)

    df_fechas = corregir_fechas(data_raw)

    df_limpio, registro = quitar_columnas(df_fechas, 0.5)

    guardas(df_limpio, "data/secom_limpio.csv")
    guardas(registro, "data/columnas_eliminadas.csv")


    leido = pd.read_csv("data/secom_limpio.csv", parse_dates=["Time"])
    print(leido.shape)
    print(leido["Time"].dtype)
    print(len(pd.read_csv("data/columnas_eliminadas.csv")))