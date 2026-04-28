# Benin Insights Challenge — iSHEERO x DataCamp Donates 2026

## Description

Ce projet analyse les données GDELT des 12 derniers mois pour extraire des insights
sur le Bénin à destination de journalistes, chercheurs et décideurs publics.

## Equipe

| Profil | Nom | Responsabilités |
|--------|-----|----------------|
| Data Engineer | - | Pipeline GDELT, ingestion, nettoyage |
| Data Analyst | - | Visualisations, dashboard, executive summary |
| ML Engineer | - | Sentiment, clustering, classification |
| Data Scientist | - | Analyse, interprétation, rapport final, pitch |

## Structure du projet

```
benin-insights-challenge/
|-- data/
|   |-- raw/          # Données brutes GDELT (non versionnées)
|   |-- processed/    # Données nettoyées et enrichies
|-- notebooks/
|   |-- 01_pipeline_gdelt.ipynb       # Extraction et nettoyage
|   |-- 02_eda.ipynb                  # Analyse exploratoire
|   |-- 03_ml_sentiment.ipynb         # Modèles ML
|-- models/           # Modèles entraînés sauvegardés (.pkl, .pt)
|-- dashboard/        # Application Streamlit
|-- docs/             # Rapport final, résumé une page, pitch deck
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Usage de l'IA

Ce projet utilise des outils d'IA (ex: GitHub Copilot, Claude, ChatGPT) pour :
- Aide à la rédaction de code boilerplate
- Suggestions de visualisations
- Relecture de textes

Toutes les décisions analytiques et interprétations restent humaines.

## Lancer le projet

### 1. Cloner le repo

```bash
git clone https://github.com/<org>/benin-insights-challenge.git
cd benin-insights-challenge
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Configurer BigQuery

```bash
# Installer gcloud CLI et s'authentifier
gcloud auth application-default login
```

### 4. Lancer le pipeline GDELT

```bash
jupyter notebook notebooks/01_pipeline_gdelt.ipynb
```

### 5. Lancer le dashboard

```bash
streamlit run dashboard/app.py
```

## Données

Source : GDELT v2 via Google BigQuery (`gdelt-bq.gdeltv2.events`)
Filtre : `ActionGeo_CountryCode = 'BC'` et `YEAR >= 2025`

> Ne pas committer les fichiers CSV bruts dans le repo (voir .gitignore).

## Livrables Phase 1 (deadline : 5 mai 2026 — 23h59)

- [x] Dépôt GitHub public organisé
- [ ] Notebook EDA avec pipeline GDELT (5+ visualisations commentées + ML v1)
- [ ] Dashboard interactif en ligne (3+ visualisations + filtres temporels)
- [ ] Vidéo pitch 3 min + résumé une page (5 insights clés)

## Contact

formations@isheero.com | isheero.com
