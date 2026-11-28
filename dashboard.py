import streamlit as st
from db import conectar, consultar

st.set_page_config(page_title="SECOM", layout="wide")
st.title("SECOM: control de calidad de fabricación")

engine = conectar()

resumen = consultar("""
    SELECT COUNT(*) AS lotes,
           SUM(CASE WHEN "Pass/Fail" = 1 THEN 1 ELSE 0 END) AS fallos
    FROM secom_clean
""", engine)

lotes = int(resumen["lotes"].iloc[0])
fallos = int(resumen["fallos"].iloc[0])

col1, col2, col3 = st.columns(3)
col1.metric("Lotes", lotes)
col2.metric("Fallos", fallos)
col3.metric("% de fallos", f"{fallos / lotes * 100:.1f} %")

por_mes = consultar("""
    SELECT CAST(EXTRACT(MONTH FROM "Time") AS INT) AS mes,
           COUNT(*) AS lotes,
           SUM(CASE WHEN "Pass/Fail" = 1 THEN 1 ELSE 0 END) AS fallos
    FROM secom_clean
    GROUP BY mes
    ORDER BY mes
""", engine)
por_mes["% de fallos"] = por_mes["fallos"] / por_mes["lotes"] * 100
por_mes = por_mes.set_index("mes")

izquierda, derecha = st.columns(2)
izquierda.subheader("Fallos por mes")
izquierda.bar_chart(por_mes[["fallos"]])
derecha.subheader("Porcentaje de fallos por mes")
derecha.bar_chart(por_mes[["% de fallos"]])

st.subheader("Detalle")
st.dataframe(por_mes)