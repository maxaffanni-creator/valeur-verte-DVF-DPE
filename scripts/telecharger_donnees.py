"""Prépare le dossier data/ pour le notebook « Valeur verte ».

Usage :
    python scripts/telecharger_donnees.py                      # vérifie les fichiers présents
    python scripts/telecharger_donnees.py --telecharger        # télécharge l'archive BDNB dép. 44 (~780 Mo) et extrait les tables
    python scripts/telecharger_donnees.py --archive <zip|url>  # idem depuis une archive déjà téléchargée ou une autre URL

L'archive est l'extraction CSV de la BDNB (millésime 2026-02.b, département 44),
publiée sur data.gouv.fr (jeu « Base de données nationale des bâtiments »).
Les données sont sous Licence Ouverte Etalab 2.0 (source : BDNB, CSTB).
"""
import argparse
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

URL_BDNB_DEP44 = (
    "https://open-data.s3.fr-par.scw.cloud/bdnb_millesime_2026-02-b/"
    "millesime_2026-02-b_dep44/open_data_millesime_2026-02-b_dep44_csv.zip"
)
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

TABLES_BDNB = [
    "batiment_groupe.csv",
    "batiment_groupe_dvf_open_representatif.csv",
    "dpe_logement.csv",
    "rel_batiment_groupe_dpe_logement.csv",
    "adresse.csv",
]
AUTRES = ["cantons_44.geojson"]  # versionné dans le dépôt, voir data/README.md


def extraire(archive: str) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    chemin = Path(archive)
    if archive.startswith(("http://", "https://")):
        chemin = DATA_DIR / "archive_bdnb.zip"
        print(f"Téléchargement de {archive} (~780 Mo, patience) ...")
        urllib.request.urlretrieve(archive, chemin)
    with zipfile.ZipFile(chemin) as z:
        noms = {Path(n).name: n for n in z.namelist()}
        for table in TABLES_BDNB:
            if table not in noms:
                print(f"  ! {table} introuvable dans l'archive")
                continue
            with z.open(noms[table]) as src, open(DATA_DIR / table, "wb") as dst:
                shutil.copyfileobj(src, dst)
            print(f"  extrait : {table}")


def verifier() -> bool:
    ok = True
    for nom in TABLES_BDNB + AUTRES:
        f = DATA_DIR / nom
        if f.exists():
            print(f"  OK       {nom} ({f.stat().st_size / 1e6:.0f} Mo)")
        else:
            print(f"  MANQUANT {nom}")
            ok = False
    return ok


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--telecharger", action="store_true", help="télécharge l'archive officielle (dép. 44)")
    parser.add_argument("--archive", help="chemin ou URL de l'archive zip BDNB (CSV, dép. 44)")
    args = parser.parse_args()
    if args.telecharger or args.archive:
        extraire(args.archive or URL_BDNB_DEP44)
    print("Vérification de data/ :")
    if verifier():
        print("Tout est en place.")
        return 0
    print("Voir data/README.md pour récupérer les fichiers manquants.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
