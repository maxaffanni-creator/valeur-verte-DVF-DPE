# Dossier `data/`

Ce dossier reçoit les données du projet. **Les CSV ne sont pas versionnés dans git** (trop volumineuses : environ 870 Mo au total, dont un fichier de 431 Mo, alors que GitHub refuse les fichiers de plus de 100 Mo).

## Fichiers attendus

| Fichier | Source | Taille approx. |
|---|---|---|
| `batiment_groupe.csv` | BDNB | 236 Mo |
| `batiment_groupe_dvf_open_representatif.csv` | BDNB | 20 Mo |
| `dpe_logement.csv` | BDNB | 431 Mo |
| `rel_batiment_groupe_dpe_logement.csv` | BDNB | 90 Mo |
| `adresse.csv` | BDNB | 91 Mo |
| `cantons_44.geojson` | Contours des cantons de Loire-Atlantique, retravaillés (versionné dans le dépôt) | 4,6 Mo |

Le fichier `df_data.csv` est **généré par le notebook** : inutile de le télécharger.

## Où les récupérer

**BDNB (Base de données nationale des bâtiments, CSTB)** : millésime `2026-02.b`, département 44, format CSV (~780 Mo, zip). Il est publié sur data.gouv.fr : <https://www.data.gouv.fr/datasets/base-de-donnees-nationale-des-batiments> (accès aux exports via l'API <https://www.data.gouv.fr/dataservices/api-bdnb-open>). Archive utilisée :
<https://open-data.s3.fr-par.scw.cloud/bdnb_millesime_2026-02-b/millesime_2026-02-b_dep44/open_data_millesime_2026-02-b_dep44_csv.zip>

Le script télécharge l'archive et en extrait les 5 tables (dossier `csv/` du zip) :

```bash
python scripts/telecharger_donnees.py --telecharger
# ou, si l'archive est déjà sur le disque :
python scripts/telecharger_donnees.py --archive chemin/vers/open_data_millesime_2026-02-b_dep44_csv.zip
```

**Cantons de Loire-Atlantique** : `cantons_44.geojson` **est versionné dans le dépôt** (4,6 Mo). C'est un fond de carte issu de données publiques sur les cantons de Loire-Atlantique (version « à partir de mars 2015 »), retravaillé par l'équipe dans [mapshaper.org](https://mapshaper.org) : en particulier, la propriété `libgeo` (nom du canton) a été ajoutée pour les besoins de l'analyse et de la dataviz. Il ne peut donc pas être retéléchargé à l'identique depuis la source d'origine.

Pour simplement vérifier que tout est en place :

```bash
python scripts/telecharger_donnees.py
```

## Licence des données

Les données BDNB sont diffusées sous **Licence Ouverte v2.0 (Etalab)** : réutilisation libre, y compris commerciale, sous condition de citer la source (« Source : BDNB, CSTB, millésime 2026-02.b »).
Licence : <https://www.etalab.gouv.fr/licence-ouverte-open-licence/>
