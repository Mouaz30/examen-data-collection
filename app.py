import sqlite3

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Examen Data Collection",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Examen Data Collection")
st.write("Visualisation des données collectées sur Books to Scrape et Gaaraas.")

choix = st.selectbox(
    "Choisir les données",
    ["Livres", "Annonces automobiles"],
)

table = "books" if choix == "Livres" else "gaaraas"

with sqlite3.connect("data_collection.db") as connexion:
    df = pd.read_sql_query(f"SELECT * FROM {table}", connexion)

colonne_recherche = "titre" if "titre" in df.columns else "description"
recherche = st.text_input("Rechercher", placeholder="Saisir un mot")

if recherche:
    df = df[
        df[colonne_recherche]
        .fillna("")
        .str.contains(recherche, case=False, regex=False)
    ]

colonne_1, colonne_2, colonne_3 = st.columns(3)
colonne_1.metric("Nombre de lignes", len(df))
colonne_2.metric("Nombre de colonnes", len(df.columns))
colonne_3.metric("Valeurs manquantes", int(df.isna().sum().sum()))

st.subheader("Données")
st.dataframe(df, use_container_width=True, hide_index=True)

if "prix" in df.columns:
    prix = pd.to_numeric(df["prix"], errors="coerce").dropna()

    if not prix.empty:
        st.subheader("Résumé des prix")
        prix_1, prix_2, prix_3 = st.columns(3)
        prix_1.metric("Prix moyen", f"{prix.mean():,.0f}")
        prix_2.metric("Prix minimum", f"{prix.min():,.0f}")
        prix_3.metric("Prix maximum", f"{prix.max():,.0f}")

        st.subheader("Aperçu des 30 premiers prix")
        st.bar_chart(prix.head(30))
