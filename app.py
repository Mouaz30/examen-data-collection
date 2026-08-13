import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Data Collection Studio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data_collection.db"


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap');

    :root {
        --navy: #071827;
        --teal: #08a88a;
        --ink: #102a43;
        --muted: #60758a;
    }

    html, body, [class*="css"], [data-testid="stAppViewContainer"] {
        font-family: "DM Sans", sans-serif;
    }

    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(
                circle at 88% 2%,
                rgba(22, 199, 183, 0.12),
                transparent 24rem
            ),
            linear-gradient(180deg, #f9fbfd 0%, #f2f7fa 100%);
        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(
            165deg,
            #071827 0%,
            #0b3c49 58%,
            #087f70 100%
        );
        border-right: 1px solid rgba(255, 255, 255, 0.08);
    }

    [data-testid="stSidebar"] * {
        color: #f3fffd !important;
    }

    [data-testid="stSidebar"] [data-baseweb="radio"] label {
        padding: 0.48rem 0.65rem;
        border-radius: 0.65rem;
        transition: 0.2s ease;
    }

    [data-testid="stSidebar"] [data-baseweb="radio"] label:hover {
        background: rgba(255, 255, 255, 0.10);
    }

    .block-container {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .hero {
        position: relative;
        overflow: hidden;
        padding: 2.25rem 2.5rem;
        border-radius: 1.35rem;
        color: white;
        background:
            radial-gradient(
                circle at 90% 10%,
                rgba(45, 212, 191, 0.50),
                transparent 20rem
            ),
            linear-gradient(
                125deg,
                #071827 0%,
                #0b4855 58%,
                #089981 100%
            );
        box-shadow: 0 22px 55px rgba(7, 24, 39, 0.18);
        margin-bottom: 1.35rem;
    }

    .hero::after {
        content: "";
        position: absolute;
        width: 260px;
        height: 260px;
        border: 1px solid rgba(255, 255, 255, 0.15);
        border-radius: 50%;
        right: -80px;
        top: -110px;
        box-shadow:
            0 0 0 35px rgba(255, 255, 255, 0.035),
            0 0 0 70px rgba(255, 255, 255, 0.025);
    }

    .hero-badge {
        display: inline-block;
        padding: 0.38rem 0.72rem;
        border: 1px solid rgba(255, 255, 255, 0.22);
        background: rgba(255, 255, 255, 0.10);
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
    }

    .hero h1 {
        color: white !important;
        margin: 0.9rem 0 0.45rem;
        font-size: clamp(2rem, 4vw, 3.35rem);
        line-height: 1.03;
        letter-spacing: -0.04em;
    }

    .hero p {
        color: #d9fffa !important;
        max-width: 800px;
        font-size: 1.05rem;
        margin: 0;
    }

    .section-kicker {
        color: #078777;
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0.11em;
        text-transform: uppercase;
        margin: 1.2rem 0 0.25rem;
    }

    .dataset-card {
        min-height: 154px;
        padding: 1.35rem;
        background: rgba(255, 255, 255, 0.88);
        border: 1px solid #dce9ed;
        border-radius: 1rem;
        box-shadow: 0 10px 30px rgba(16, 42, 67, 0.07);
    }

    .dataset-card h3 {
        margin: 0.35rem 0;
        color: #102a43;
    }

    .dataset-card p {
        margin: 0;
        color: #60758a;
        line-height: 1.55;
    }

    .dataset-icon {
        display: inline-grid;
        place-items: center;
        width: 42px;
        height: 42px;
        border-radius: 12px;
        background: linear-gradient(135deg, #d8fff8, #bceee8);
        font-size: 1.35rem;
    }

    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.92);
        border: 1px solid #dce9ed;
        border-radius: 1rem;
        padding: 1.05rem 1.15rem;
        box-shadow: 0 9px 26px rgba(16, 42, 67, 0.065);
    }

    [data-testid="stMetricLabel"] {
        color: #60758a;
    }

    [data-testid="stMetricValue"] {
        color: #0a7467;
        font-weight: 800;
    }

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        border: 1px solid #dce9ed;
        border-radius: 1rem;
        overflow: hidden;
        box-shadow: 0 10px 28px rgba(16, 42, 67, 0.06);
    }

    .stButton > button,
    .stDownloadButton > button {
        border: 0;
        border-radius: 0.72rem;
        background: linear-gradient(135deg, #087f70, #0bb39b);
        color: white;
        font-weight: 700;
        min-height: 2.75rem;
        box-shadow: 0 8px 20px rgba(8, 127, 112, 0.20);
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        color: white;
        border: 0;
        transform: translateY(-1px);
    }

    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-baseweb="base-input"] {
        border-radius: 0.72rem !important;
    }

    .footer {
        margin-top: 2.2rem;
        padding: 1.1rem 0;
        border-top: 1px solid #dce9ed;
        color: #71869a;
        text-align: center;
        font-size: 0.88rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def charger_donnees(table: str) -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as connexion:
        return pd.read_sql_query(
            f"SELECT * FROM {table}",
            connexion
        )


def hero(titre: str, sous_titre: str, badge: str) -> None:
    st.markdown(
        f"""
        <div class="hero">
            <span class="hero-badge">{badge}</span>
            <h1>{titre}</h1>
            <p>{sous_titre}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def titre_section(kicker: str, titre: str) -> None:
    st.markdown(
        f'<div class="section-kicker">{kicker}</div>',
        unsafe_allow_html=True,
    )
    st.subheader(titre)


def formater_nombre(valeur: float) -> str:
    return f"{valeur:,.0f}".replace(",", " ")


def afficher_tableau(
    dataframe: pd.DataFrame,
    nom_fichier: str
) -> None:
    configuration = {}

    if "image" in dataframe.columns:
        configuration["image"] = st.column_config.ImageColumn(
            "Aperçu",
            width="small"
        )

    if "url" in dataframe.columns:
        configuration["url"] = st.column_config.LinkColumn(
            "Lien",
            display_text="Ouvrir ↗"
        )

    st.dataframe(
        dataframe,
        use_container_width=True,
        hide_index=True,
        height=460,
        column_config=configuration,
    )

    st.download_button(
        "⬇️ Télécharger les résultats filtrés",
        data=dataframe.to_csv(index=False).encode("utf-8-sig"),
        file_name=f"{nom_fichier}_filtre.csv",
        mime="text/csv",
        use_container_width=True,
    )


if not DB_PATH.exists():
    st.error(
        "La base `data_collection.db` est introuvable "
        "à côté de `app.py`."
    )
    st.stop()


books = charger_donnees("books")
gaaraas = charger_donnees("gaaraas")


with st.sidebar:
    st.markdown("## ◈ DATA STUDIO")
    st.caption("Examen de Data Collection")

    st.markdown("---")

    page = st.radio(
        "Navigation",
        [
            "🏠 Vue d’ensemble",
            "📚 Livres",
            "🚘 Véhicules",
            "ℹ️ À propos",
        ],
    )

    st.markdown("---")
    st.markdown("**Technologies**")
    st.caption(
        "Python · Selenium · Pandas · SQLite · Streamlit"
    )

    st.markdown("---")
    st.caption("Réalisé par **Thierno BAH**")


if page == "🏠 Vue d’ensemble":
    hero(
        "Data Collection Studio",
        "Une application interactive pour explorer les données "
        "collectées sur Books to Scrape et Gaaraas.",
        "Dashboard analytique",
    )

    titre_section(
        "Vue globale",
        "Les chiffres clés du projet"
    )

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "Données collectées",
        formater_nombre(len(books) + len(gaaraas))
    )

    m2.metric(
        "Livres",
        formater_nombre(len(books))
    )

    m3.metric(
        "Véhicules",
        formater_nombre(len(gaaraas))
    )

    m4.metric(
        "Sources analysées",
        "2"
    )

    titre_section(
        "Collections",
        "Deux univers de données"
    )

    c1, c2 = st.columns(2)

    with c1:
        st.markdown(
            """
            <div class="dataset-card">
                <span class="dataset-icon">📚</span>
                <h3>Books to Scrape</h3>
                <p>
                    Catalogue de livres avec titres, prix,
                    disponibilité, notes, images et liens produits.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown(
            """
            <div class="dataset-card">
                <span class="dataset-icon">🚘</span>
                <h3>Gaaraas</h3>
                <p>
                    Annonces automobiles avec année, ville, prix,
                    kilométrage, transmission et carburant.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    titre_section(
        "Analyse",
        "Aperçu visuel des collections"
    )

    g1, g2 = st.columns(2)

    with g1:
        st.markdown("#### Notes des livres")
        st.bar_chart(
            books["note"]
            .value_counts()
            .sort_index()
            .rename("Nombre de livres"),
            color="#08a88a",
        )

    with g2:
        st.markdown("#### Top 8 des villes")
        st.bar_chart(
            gaaraas["ville"]
            .fillna("Non renseignée")
            .value_counts()
            .head(8),
            color="#2b7bbb",
        )


elif page == "📚 Livres":
    hero(
        "Catalogue des livres",
        "Recherchez, filtrez et analysez les 1 000 livres "
        "collectés sur Books to Scrape.",
        "Collection Books",
    )

    titre_section(
        "Filtres",
        "Affiner les résultats"
    )

    f1, f2, f3 = st.columns([2, 1, 1])

    recherche = f1.text_input(
        "Rechercher un titre",
        placeholder="Ex. Frankenstein",
    )

    notes_disponibles = sorted(
        books["note"].dropna().unique().tolist()
    )

    note = f2.selectbox(
        "Note",
        ["Toutes"] + notes_disponibles,
    )

    prix_min = float(books["prix"].min())
    prix_max = float(books["prix"].max())

    plage_prix = f3.slider(
        "Prix (£)",
        prix_min,
        prix_max,
        (prix_min, prix_max),
    )

    filtre = books.copy()

    if recherche:
        filtre = filtre[
            filtre["titre"]
            .fillna("")
            .str.contains(
                recherche,
                case=False,
                regex=False
            )
        ]

    if note != "Toutes":
        filtre = filtre[filtre["note"] == note]

    filtre = filtre[
        filtre["prix"].between(
            plage_prix[0],
            plage_prix[1]
        )
    ]

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "Résultats",
        formater_nombre(len(filtre))
    )

    m2.metric(
        "Prix moyen",
        f"£ {filtre['prix'].mean():.2f}"
        if len(filtre)
        else "—",
    )

    m3.metric(
        "Prix minimum",
        f"£ {filtre['prix'].min():.2f}"
        if len(filtre)
        else "—",
    )

    m4.metric(
        "Note moyenne",
        f"{filtre['note'].mean():.1f} / 5"
        if len(filtre)
        else "—",
    )

    titre_section(
        "Visualisation",
        "Répartition des livres"
    )

    g1, g2 = st.columns(2)

    with g1:
        st.markdown("#### Livres par note")
        st.bar_chart(
            filtre["note"]
            .value_counts()
            .sort_index(),
            color="#08a88a",
        )

    with g2:
        st.markdown(
            "#### Prix des 30 premiers résultats"
        )

        st.bar_chart(
            filtre[["titre", "prix"]]
            .head(30)
            .set_index("titre"),
            color="#2b7bbb",
        )

    titre_section(
        "Données",
        "Tableau détaillé"
    )

    afficher_tableau(
        filtre,
        "books"
    )


elif page == "🚘 Véhicules":
    hero(
        "Marché automobile",
        "Explorez les annonces de véhicules collectées sur "
        "Gaaraas et comparez les tendances du marché.",
        "Collection Gaaraas",
    )

    titre_section(
        "Filtres",
        "Affiner les résultats"
    )

    f1, f2, f3 = st.columns([2, 1, 1])

    recherche = f1.text_input(
        "Rechercher un véhicule",
        placeholder="Ex. Toyota, Hyundai…",
    )

    villes = sorted(
        gaaraas["ville"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    ville = f2.selectbox(
        "Ville",
        ["Toutes"] + villes,
    )

    annees = pd.to_numeric(
        gaaraas["annee"],
        errors="coerce"
    ).dropna()

    annee_min = int(annees.min())
    annee_max = int(annees.max())

    plage_annee = f3.slider(
        "Année",
        annee_min,
        annee_max,
        (annee_min, annee_max),
    )

    filtre = gaaraas.copy()

    filtre["annee"] = pd.to_numeric(
        filtre["annee"],
        errors="coerce",
    )

    filtre["prix"] = pd.to_numeric(
        filtre["prix"],
        errors="coerce",
    )

    if recherche:
        filtre = filtre[
            filtre["titre"]
            .fillna("")
            .str.contains(
                recherche,
                case=False,
                regex=False
            )
        ]

    if ville != "Toutes":
        filtre = filtre[
            filtre["ville"] == ville
        ]

    filtre = filtre[
        filtre["annee"].between(
            plage_annee[0],
            plage_annee[1]
        )
    ]

    prix_valides = filtre["prix"].dropna()

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "Résultats",
        formater_nombre(len(filtre))
    )

    m2.metric(
        "Prix moyen",
        f"{formater_nombre(prix_valides.mean())} FCFA"
        if len(prix_valides)
        else "—",
    )

    m3.metric(
        "Année moyenne",
        f"{filtre['annee'].mean():.0f}"
        if filtre["annee"].notna().any()
        else "—",
    )

    m4.metric(
        "Villes",
        formater_nombre(
            filtre["ville"].nunique()
        ),
    )

    titre_section(
        "Visualisation",
        "Tendances des annonces"
    )

    g1, g2 = st.columns(2)

    with g1:
        st.markdown("#### Top 10 des villes")
        st.bar_chart(
            filtre["ville"]
            .fillna("Non renseignée")
            .value_counts()
            .head(10),
            color="#08a88a",
        )

    with g2:
        st.markdown("#### Véhicules par année")
        st.line_chart(
            filtre["annee"]
            .value_counts()
            .sort_index(),
            color="#2b7bbb",
        )

    titre_section(
        "Données",
        "Tableau détaillé"
    )

    afficher_tableau(
        filtre,
        "gaaraas"
    )


else:
    hero(
        "À propos du projet",
        "Une chaîne complète de collecte, nettoyage, stockage "
        "et visualisation de données web.",
        "Méthodologie",
    )

    titre_section(
        "Projet",
        "De la collecte au dashboard"
    )

    a1, a2, a3, a4 = st.columns(4)

    a1.metric(
        "1. Collecte",
        "Selenium"
    )

    a2.metric(
        "2. Nettoyage",
        "Pandas"
    )

    a3.metric(
        "3. Stockage",
        "SQLite"
    )

    a4.metric(
        "4. Application",
        "Streamlit"
    )

    st.markdown("### Méthodes utilisées")

    st.markdown(
        """
        - **Collecte avec code :** automatisation du navigateur
          avec Python et Selenium.
        - **Collecte sans code :** extraction avec l’extension
          Web Scraper.
        - **Préparation :** contrôle des types, valeurs manquantes
          et doublons avec Pandas.
        - **Restitution :** données enregistrées dans SQLite
          et affichées dans ce dashboard.
        """
    )

    st.info(
        "Projet réalisé par Thierno BAH dans le cadre "
        "de l’examen de Data Collection."
    )


st.markdown(
    """
    <div class="footer">
        Data Collection Studio · Books to Scrape & Gaaraas
        · Thierno BAH
    </div>
    """,
    unsafe_allow_html=True,
)
