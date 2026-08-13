import sqlite3

import pandas as pd
import streamlit as st


st.set_page_config(page_title="Examen Data Collection", page_icon="📊")

st.title("📊 Examen Data Collection")
st.write("Visualisation des données collectées avec Selenium.")

table = st.selectbox("Choisir les données", ["books", "gaaraas"])

with sqlite3.connect("data_collection.db") as connexion:
    df = pd.read_sql_query(f"SELECT * FROM {table}", connexion)

st.metric("Nombre de lignes", len(df))
st.dataframe(df, use_container_width=True)

if "prix" in df.columns:
    st.subheader("Répartition des prix")
    st.bar_chart(df["prix"].dropna().head(30))
