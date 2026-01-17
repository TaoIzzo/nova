import streamlit as st
import pandas as pd
import numpy as np

st.title("Mini dashboard")

# Datos demo
np.random.seed(42)
df = pd.DataFrame({
    "tienda": np.random.choice(["A", "B", "C"], size=200),
    "ciudad": np.random.choice(["Puebla", "CDMX", "GDL"], size=200),
    "ventas": np.random.randint(50, 500, size=200),
})

st.sidebar.header("Filtros")
ciudad = st.sidebar.selectbox("Ciudad", sorted(df["ciudad"].unique()))
min_ventas, max_ventas = st.sidebar.slider("Rango de ventas", 50, 500, (100, 400))

df_f = df[(df["ciudad"] == ciudad) & (df["ventas"].between(min_ventas, max_ventas))]

col1, col2, col3 = st.columns(3)
col1.metric("Registros", len(df_f))
col2.metric("Ventas promedio", f"{df_f['ventas'].mean():.1f}")
col3.metric("Ventas totales", int(df_f['ventas'].sum()))

st.subheader("Tabla")
st.dataframe(df_f)

st.subheader("Ventas por tienda")
serie = df_f.groupby("tienda")["ventas"].sum().sort_values(ascending=False)
st.bar_chart(serie)
