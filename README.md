# Examen Data Collection

Projet réalisé par **Thierno BAH**.

## Objectif

Collecter des données avec deux méthodes :

- avec code : Selenium et Python ;
- sans code : extension Web Scraper.

Les données sont nettoyées avec pandas, exportées en CSV, enregistrées dans SQLite et affichées dans un dashboard Streamlit.

## Structure

```text
Examen_Data_Collection/
├── 01_books/
│   ├── books_scraping_nettoyage.ipynb
│   ├── books_clean.csv
│   └── books_nocode.csv
├── 02_gaaraas/
│   ├── gaaraas_scraping_nettoyage.ipynb
│   ├── gaaraas_clean.csv
│   └── gaaraas_nocode.csv
├── 03_formulaires/
│   ├── evaluation_application_kobo.xlsx
│   ├── creer_google_form.gs
│   └── GUIDE_RAPIDE_FORMULAIRES.md
├── data_collection.db
├── app.py
├── liens_formulaires.txt
├── requirements.txt
└── README.md
```

Le projet contient les CSV collectés, leurs versions nettoyées et une base
SQLite prête à être utilisée par le dashboard.

## Exécution des notebooks

1. Importer le notebook dans Google Colab.
2. Exécuter les cellules dans l'ordre.
3. Télécharger le CSV et la base SQLite à la fin.
4. Pour Gaaraas, importer d'abord la base créée avec Books afin de conserver les deux tables.

Les notebooks fournis restent directement exécutables dans Google Colab. Une
nouvelle exécution Selenium peut régénérer les CSV et remplacer les tables de
la base.

## Créer les formulaires d’évaluation

- **KoboToolbox** : importer `03_formulaires/evaluation_application_kobo.xlsx`
  comme XLSForm, prévisualiser puis déployer.
- **Google Forms** : copier le contenu de
  `03_formulaires/creer_google_form.gs` dans un nouveau projet Google Apps
  Script, puis exécuter `creerFormulaireEvaluation`.

Les instructions rapides sont dans
`03_formulaires/GUIDE_RAPIDE_FORMULAIRES.md`. Après la création, coller les
deux liens publics dans `liens_formulaires.txt`.

## Lancer le dashboard

Placer `data_collection.db` à côté de `app.py`, puis exécuter :

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Tables SQLite

- `books` : livres collectés sur Books to Scrape ;
- `gaaraas` : annonces automobiles collectées sur Gaaraas.

## Volumes vérifiés

- collecte no-code Books : 1 000 lignes et 1 000 URL uniques ;
- collecte no-code Gaaraas : 2 000 lignes et 2 000 URL uniques ;
- table SQLite `books` : 1 000 lignes ;
- table SQLite `gaaraas` : 2 000 lignes.

Certaines annonces Gaaraas ne publient pas leur prix ou leur kilométrage. Ces
valeurs restent donc vides au lieu d'être inventées.
