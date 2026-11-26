import pandas as pd

def arreglo_fechas():
    df = pd.read_csv("data/uci-secom.csv")
    t = pd.to_datetime(df["Time"])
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
    assert fixed.is_monotonic_increasing   # si falla, algo cambió en el CSV
    df["Time"] = fixed