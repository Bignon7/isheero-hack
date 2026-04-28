"""
Dashboard Streamlit — Bénin Insights Challenge
iSHEERO x DataCamp Donates 2026

Lancement :
    streamlit run dashboard/app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ─── Configuration de la page ────────────────────────────────────────────────

st.set_page_config(
    page_title="Bénin Insights — GDELT 2025-2026",
    page_icon="BJ",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── Chargement des données ───────────────────────────────────────────────────

@st.cache_data
def load_data():
    base = Path(__file__).parent.parent / 'data' / 'processed'
    path_ml = base / 'gdelt_benin_ml.parquet'
    path_clean = base / 'gdelt_benin_clean.parquet'

    if path_ml.exists():
        df = pd.read_parquet(path_ml)
    elif path_clean.exists():
        df = pd.read_parquet(path_clean)
    else:
        st.error("Aucune donnée trouvée. Lancez d'abord les notebooks 01 et 02.")
        st.stop()

    df['date'] = pd.to_datetime(df['date'])
    return df

df = load_data()

# ─── Sidebar — Filtres ────────────────────────────────────────────────────────

st.sidebar.title("Filtres")

# Filtre temporel
date_min = df['date'].min().date()
date_max = df['date'].max().date()
date_range = st.sidebar.date_input(
    "Période",
    value=(date_min, date_max),
    min_value=date_min,
    max_value=date_max
)

# Filtre type d'événement
categories = ['Toutes'] + sorted(df['event_category'].dropna().unique().tolist())
selected_cat = st.sidebar.selectbox("Type d'événement", categories)

# Filtre sentiment (si disponible)
if 'tone_label' in df.columns:
    sentiments = ['Tous'] + sorted(df['tone_label'].dropna().unique().tolist())
    selected_tone = st.sidebar.selectbox("Sentiment médiatique", sentiments)
else:
    selected_tone = 'Tous'

# Application des filtres
mask = (df['date'].dt.date >= date_range[0]) & (df['date'].dt.date <= date_range[1])
if selected_cat != 'Toutes':
    mask &= df['event_category'] == selected_cat
if selected_tone != 'Tous' and 'tone_label' in df.columns:
    mask &= df['tone_label'] == selected_tone

dff = df[mask]

# ─── En-tête ─────────────────────────────────────────────────────────────────

st.title("Bénin dans les médias mondiaux — GDELT 2025-2026")
st.caption("Hackathon iSHEERO x DataCamp Donates | Données : GDELT v2 via Google BigQuery")

# ─── Métriques clés ──────────────────────────────────────────────────────────

col1, col2, col3, col4 = st.columns(4)
col1.metric("Événements", f"{len(dff):,}")
col2.metric("Sources uniques", f"{dff['SOURCEURL'].nunique():,}" if 'SOURCEURL' in dff.columns else "—")
col3.metric("Ton moyen", f"{dff['AvgTone'].mean():.2f}" if 'AvgTone' in dff.columns else "—")
col4.metric("Score Goldstein moyen", f"{dff['GoldsteinScale'].mean():.2f}" if 'GoldsteinScale' in dff.columns else "—")

st.divider()

# ─── Visualisation 1 : Évolution temporelle ──────────────────────────────────

st.subheader("Évolution mensuelle des événements")

monthly = dff.groupby('month_label').size().reset_index(name='Événements')
monthly = monthly.sort_values('month_label')

fig1 = px.line(
    monthly,
    x='month_label',
    y='Événements',
    markers=True,
    labels={'month_label': 'Mois'},
    color_discrete_sequence=['#e91e8c']
)
fig1.update_layout(xaxis_tickangle=-30, height=350)
st.plotly_chart(fig1, use_container_width=True)

# ─── Visualisation 2 & 3 ─────────────────────────────────────────────────────

col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Types d'événements")
    cat_counts = dff['event_category'].value_counts().reset_index()
    cat_counts.columns = ['Catégorie', 'Nombre']
    fig2 = px.pie(
        cat_counts,
        names='Catégorie',
        values='Nombre',
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig2.update_layout(height=350)
    st.plotly_chart(fig2, use_container_width=True)

with col_b:
    st.subheader("Ton médiatique par mois")
    tone_monthly = dff.groupby('month_label')['AvgTone'].mean().reset_index()
    tone_monthly = tone_monthly.sort_values('month_label')
    fig3 = px.bar(
        tone_monthly,
        x='month_label',
        y='AvgTone',
        color='AvgTone',
        color_continuous_scale='RdYlGn',
        labels={'month_label': 'Mois', 'AvgTone': 'Ton moyen'}
    )
    fig3.add_hline(y=0, line_dash='dash', line_color='black')
    fig3.update_layout(xaxis_tickangle=-30, height=350, showlegend=False)
    st.plotly_chart(fig3, use_container_width=True)

# ─── Visualisation 4 : Carte ─────────────────────────────────────────────────

st.subheader("Carte des événements au Bénin")

if 'ActionGeo_Lat' in dff.columns and 'ActionGeo_Long' in dff.columns:
    geo = dff.dropna(subset=['ActionGeo_Lat', 'ActionGeo_Long'])
    geo = geo[
        geo['ActionGeo_Lat'].between(6, 12.5) &
        geo['ActionGeo_Long'].between(0.8, 3.9)
    ]
    if len(geo) > 0:
        fig4 = px.scatter_mapbox(
            geo.head(5000),
            lat='ActionGeo_Lat',
            lon='ActionGeo_Long',
            color='event_category',
            hover_name='location' if 'location' in geo.columns else None,
            zoom=6,
            center={'lat': 9.3, 'lon': 2.3},
            mapbox_style='open-street-map',
            opacity=0.55,
            height=450
        )
        st.plotly_chart(fig4, use_container_width=True)
    else:
        st.info("Aucun événement géolocalisé dans les filtres sélectionnés.")
else:
    st.info("Coordonnées géographiques non disponibles dans ce jeu de données.")

# ─── Visualisation 5 : Top acteurs ──────────────────────────────────────────

st.subheader("Acteurs les plus mentionnés")

actors = pd.concat([
    dff['Actor1Name'].dropna(),
    dff['Actor2Name'].dropna()
])
actors = actors[actors.str.len() > 2]
top = actors.value_counts().head(12).reset_index()
top.columns = ['Acteur', 'Mentions']

fig5 = px.bar(
    top.sort_values('Mentions'),
    x='Mentions', y='Acteur',
    orientation='h',
    color='Mentions',
    color_continuous_scale='Purples',
    height=400
)
fig5.update_layout(showlegend=False)
st.plotly_chart(fig5, use_container_width=True)

# ─── Footer ──────────────────────────────────────────────────────────────────

st.divider()
st.caption(
    "Source : GDELT v2 (Global Database of Events, Language and Tone) | "
    "iSHEERO x DataCamp Donates Hackathon 2026 | "
    "Code disponible sur GitHub"
)
