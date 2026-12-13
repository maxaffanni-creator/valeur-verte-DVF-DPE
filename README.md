# Valeur verte en Loire-Atlantique (DVF × DPE)

Un outil pour explorer l'impact de l'étiquette énergétique (DPE) sur le prix au m² des logements vendus en Loire-Atlantique : un rapport Power BI interactif, adossé à un notebook Python de préparation des données. L'objectif n'est pas d'apporter une réponse unique, mais de mettre l'information à disposition pour que chacun (par exemple un vendeur) aille y chercher ce qui l'intéresse.

## Ce que l'outil permet d'explorer

L'angle de départ : quel est l'impact de l'étiquette DPE sur le prix au m² des logements vendus en Loire-Atlantique, par rapport à la classe D, selon le type de bien (maison / appartement) et le canton ?

- **Territoire :** Loire-Atlantique (département 44)
- **Période :** ventes de 2014 à 2025
- **Référence :** classe D
- **Découpages :** type de bien (maison / appartement) et canton

## Aperçu

**Extrait du Power BI**

![Extrait du Power BI : carte des cantons](images/powerbi_carte_cantons.png)

**Extrait du Power BI**

![Extrait du Power BI : part des étiquettes DPE dans les ventes](images/powerbi_part_etiquettes.png)

**Extrait du Power BI**

![Extrait du Power BI : évolution des prix et des ventes par étiquette](images/powerbi_evolution_prix_ventes.png)

**Extrait du notebook Python**

![Extrait du notebook Python : prix médian au m² par canton et par note DPE](images/heatmap_prix_m2_canton_dpe.png)

**Extrait du notebook Python** : simple capture d'un graphique 3D interactif (GitHub n'affiche pas les graphiques Plotly interactifs ; pour le manipuler, exécutez le notebook en local).

![Extrait du notebook Python : graphique 3D prix, surface et note DPE](images/graphique_3d_dpe_surface_prix.png)

## Données et sources

| Donnée | Source |
|---|---|
| BDNB (Base de données nationale des bâtiments), millésime 2026-02.b, département 44. Croise les ventes DVF et les DPE. | CSTB, via [data.gouv.fr](https://www.data.gouv.fr/datasets/base-de-donnees-nationale-des-batiments) |
| Contours des cantons de Loire-Atlantique | Données publiques, retravaillées par l'équipe (voir [data/README.md](data/README.md)) |

Tables BDNB utilisées : `batiment_groupe`, `batiment_groupe_dvf_open_representatif`, `dpe_logement`, `rel_batiment_groupe_dpe_logement`, `adresse`.

**Licence des données BDNB :** [Licence Ouverte v2.0 (Etalab)](https://www.etalab.gouv.fr/licence-ouverte-open-licence/). Source : BDNB, CSTB, millésime 2026-02.b.

Les données brutes (environ 870 Mo) ne sont pas dans ce dépôt : voir [Reproduire l'analyse](#reproduire-lanalyse).

## Méthode

Le notebook [notebooks/valeur_verte_main.ipynb](notebooks/valeur_verte_main.ipynb) suit ces étapes :

1. **Import et contrôle** des 5 tables BDNB (taille, aperçu).
2. **Analyses préliminaires et jonctions** : contrôle des clés entre ventes DVF, DPE et bâtiments, nettoyage des dates, jointure des tables.
3. **Géographie** : conversion des coordonnées Lambert 93 vers GPS (WGS84), rattachement de chaque vente à son canton.
4. **Export** d'un fichier CSV (`data/df_data.csv`) pour Power Query / Power BI.
5. **Analyse exploratoire** : ventes par année et par étiquette DPE, ventes portant sur plusieurs bâtiments, nombre de DPE par bâtiment.
6. **Analyse approfondie** : approche multivariée, effet de la pression législative sur les ventes, corrélations entre note DPE, valeur foncière, surface et prix au m² par canton.
7. **Restitution** dans un rapport Power BI ([powerbi/valeur_verte.pbix](powerbi/valeur_verte.pbix)).

## Reproduire l'analyse

Prérequis : Python 3.14 (version utilisée pour le projet).

```bash
# 1. Créer l'environnement et installer les dépendances
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS : source .venv/bin/activate)
pip install -r requirements.txt

# 2. Récupérer les données BDNB (archive d'environ 780 Mo, extraction des 5 tables dans data/)
python scripts/telecharger_donnees.py --telecharger

# 3. Exécuter le notebook
jupyter nbconvert --to notebook --execute --inplace notebooks/valeur_verte_main.ipynb
# ou l'ouvrir dans VS Code / JupyterLab
```

Le notebook lit les fichiers dans `data/` et génère `data/df_data.csv`. Le fichier `data/cantons_44.geojson` est déjà fourni dans le dépôt. Le rapport Power BI s'ouvre avec Power BI Desktop (les données y sont embarquées).

## Outils

- **Python** : pandas, NumPy, GeoPandas, pyproj, Matplotlib, seaborn, Plotly (versions dans [requirements.txt](requirements.txt))
- **Power BI** : rapport interactif
- **mapshaper.org** : préparation du fond de carte des cantons

## Équipe

- Maxime Affanni
- Matthieu Duportail
- Matthieu Rubio

Projet de groupe réalisé dans le cadre du bootcamp DataBird (déc. 2026).

## Limites connues

1. **Corrélation, pas causalité.** Les écarts de prix par étiquette ne sont pas un effet « pur » du DPE : la localisation, l'âge, l'état du bien et la taille jouent aussi.
2. **Représentativité des ventes.** Le jeu de données s'appelle `dvf_open_representatif` : il n'est pas aussi précis ni exhaustif que des données notariales, qui ne sont pas publiques.
3. **Ventes portant sur plusieurs bâtiments.** Le notebook en traite (étape 3-2), et le prix au m² de ces ventes est moins fiable. La méthodologie de cet arbitrage est laissée à la Base de données nationale des bâtiments.
4. **Évolution de la réglementation du DPE.** Plusieurs réformes (la réforme 2021, l'interdiction à la location des F/G) modifient la répartition des étiquettes dans le temps, ce qui complique la comparaison entre 2014 et 2025. Les données DPE sont par ailleurs plus fournies sur les années récentes.
5. **Cantons peu fournis.** Certains cantons ont peu de ventes pour certaines étiquettes (A, G), donc des écarts instables, à tempérer au cas par cas.
6. **Millésime des données.** Les résultats dépendent du millésime BDNB utilisé (2026-02.b).
7. **Géographie.** La carte montre une variation de l'impact selon la localisation du bien dans le département. L'étude porte sur la Loire-Atlantique : même si elle indique certaines tendances, elle devrait être étendue aux autres départements pour être pertinente à l'échelle nationale.

## Feuille de route

- Rapport de data storytelling
- Pipeline dbt
- Extension aux autres départements
- Outil de consultation en ligne

## Licences

| Contenu | Licence |
|---|---|
| **Code** : notebook (`notebooks/`) et scripts (`scripts/`) | [MIT](LICENSE) |
| **Rapport Power BI et visuels** : `powerbi/`, `images/` | [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.fr) |
| **Données sources** : BDNB, DVF, DPE | Leur propre licence, [Licence Ouverte v2.0 (Etalab)](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), voir [Données et sources](#données-et-sources) |

Vous pouvez réutiliser, modifier et diffuser le code, le rapport et les visuels, y compris à des fins commerciales, à condition de citer les auteurs :

> Maxime Affanni, Matthieu Duportail, Matthieu Rubio, *Valeur verte en Loire-Atlantique (DVF × DPE)*, 2026.

Les licences MIT et CC BY 4.0 ne couvrent ni les données sources ni les ressources appartenant à des tiers (contours administratifs, fonds de carte), qui restent soumises à leurs propres conditions de réutilisation.
