# Résumé exécutif — Bénin Insights Challenge
## iSHEERO x DataCamp Donates Hackathon 2026

**Equipe :** [Nom de votre équipe]  
**Date :** 5 mai 2026  
**GitHub :** https://github.com/[org]/benin-insights-challenge

---

## Notre démarche

Nous avons extrait [X XXX] événements GDELT liés au Bénin sur la période [mois] 2025
à [mois] 2026. Ces données proviennent de [X] sources médiatiques en [X] langues.
Notre pipeline complet est reproductible depuis le README en moins de 10 minutes.

---

## 5 Insights clés

**1. [Titre court — ex : Le Bénin est couvert positivement en période électorale]**
[2-3 phrases en langage non technique. Ex : Entre janvier et mars 2026, le ton des
articles internationaux sur le Bénin est passé de légèrement négatif à clairement
positif, coïncidant avec la période de campagne. Les médias francophones sont deux fois
plus positifs que les médias anglophones sur cette période.]

**2. [Titre court — ex : Cotonou concentre 60% de la couverture médiatique nationale]**
[2-3 phrases. Les événements géolocalisés montrent une forte concentration des
mentions à Cotonou et dans le département de l'Ouémé. Les zones rurales du nord
restent quasi-absentes de la couverture internationale, suggérant un biais géographique
important dans les données GDELT.]

**3. [Titre court — ex : Les conflits verbaux dominent mais restent minoritaires]**
[2-3 phrases. Sur l'ensemble de la période, les événements de coopération (verbale et
matérielle) représentent X% des événements recensés. Les épisodes de tensions
verbales s'intensifient autour de [période], avant de retomber rapidement.]

**4. [Titre court — ex : Les acteurs internationaux parlent plus du Bénin que les acteurs locaux]**
[2-3 phrases. L'analyse des acteurs montre que [institutions] sont les entités les plus
fréquemment citées. Les organisations régionales africaines (UA, CEDEAO) apparaissent
régulièrement, reflétant l'agenda diplomatique régional.]

**5. [Titre court — ex : Le score de stabilité reste positif malgré des pics de tension]**
[2-3 phrases. Le score Goldstein moyen sur la période est de +X,X, indiquant une
perception globalement stable. Deux pics de déstabilisation ont été détectés en
[mois] : notre modèle les classe comme des épisodes de [type d'événement].]

---

## Notre modèle ML

Notre classifieur Random Forest prédit le sentiment médiatique (positif / neutre /
négatif) avec une précision de [X]% (F1-macro : [X,X] en validation croisée 5-fold).
Les variables les plus prédictives sont le score Goldstein et le nombre de sources.

---

## Dashboard

Accessible en ligne : [URL Streamlit Cloud]

---

*Ce résumé a été rédigé en langage non technique. Le rapport complet et les notebooks
sont disponibles sur le dépôt GitHub.*
