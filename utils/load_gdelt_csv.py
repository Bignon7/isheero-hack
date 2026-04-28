"""
utils/load_gdelt_csv.py

Chargement alternatif des données GDELT depuis les archives CSV
(gdeltproject.org) — utile pour tester sans consommer le quota BigQuery.

Usage :
    python utils/load_gdelt_csv.py --year 2025 --month 04
"""

import argparse
import requests
import zipfile
import io
import pandas as pd
from pathlib import Path
from tqdm import tqdm

RAW_DIR = Path('data/raw')
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Colonnes GDELT v2 Events
GDELT_COLUMNS = [
    'GlobalEventID', 'SQLDATE', 'MonthYear', 'Year', 'FractionDate',
    'Actor1Code', 'Actor1Name', 'Actor1CountryCode', 'Actor1KnownGroupCode',
    'Actor1EthnicCode', 'Actor1Religion1Code', 'Actor1Religion2Code',
    'Actor1Type1Code', 'Actor1Type2Code', 'Actor1Type3Code',
    'Actor2Code', 'Actor2Name', 'Actor2CountryCode', 'Actor2KnownGroupCode',
    'Actor2EthnicCode', 'Actor2Religion1Code', 'Actor2Religion2Code',
    'Actor2Type1Code', 'Actor2Type2Code', 'Actor2Type3Code',
    'IsRootEvent', 'EventCode', 'EventBaseCode', 'EventRootCode',
    'QuadClass', 'GoldsteinScale', 'NumMentions', 'NumSources',
    'NumArticles', 'AvgTone',
    'Actor1Geo_Type', 'Actor1Geo_FullName', 'Actor1Geo_CountryCode',
    'Actor1Geo_ADM1Code', 'Actor1Geo_ADM2Code', 'Actor1Geo_Lat',
    'Actor1Geo_Long', 'Actor1Geo_FeatureID',
    'Actor2Geo_Type', 'Actor2Geo_FullName', 'Actor2Geo_CountryCode',
    'Actor2Geo_ADM1Code', 'Actor2Geo_ADM2Code', 'Actor2Geo_Lat',
    'Actor2Geo_Long', 'Actor2Geo_FeatureID',
    'ActionGeo_Type', 'ActionGeo_FullName', 'ActionGeo_CountryCode',
    'ActionGeo_ADM1Code', 'ActionGeo_ADM2Code', 'ActionGeo_Lat',
    'ActionGeo_Long', 'ActionGeo_FeatureID',
    'DATEADDED', 'SOURCEURL'
]

# Code FIPS pour le Bénin
BENIN_CODE = 'BC'


def get_gdelt_urls_for_month(year: int, month: int) -> list[str]:
    """Génère les URLs des fichiers GDELT pour un mois donné."""
    base = "http://data.gdeltproject.org/gdeltv2/"
    urls = []
    # GDELT publie des fichiers toutes les 15 min — on prend les fichiers journaliers
    import calendar
    days = calendar.monthrange(year, month)[1]
    for day in range(1, days + 1):
        date_str = f"{year}{month:02d}{day:02d}"
        # Fichier export journalier consolidé
        urls.append(f"{base}{date_str}000000.export.CSV.zip")
    return urls


def download_and_filter_benin(url: str) -> pd.DataFrame | None:
    """Télécharge un fichier GDELT et filtre les événements du Bénin."""
    try:
        response = requests.get(url, timeout=30)
        if response.status_code != 200:
            return None

        with zipfile.ZipFile(io.BytesIO(response.content)) as z:
            csv_name = z.namelist()[0]
            with z.open(csv_name) as f:
                df = pd.read_csv(
                    f,
                    sep='\t',
                    header=None,
                    names=GDELT_COLUMNS,
                    low_memory=False
                )

        # Filtrer Bénin
        mask = df['ActionGeo_CountryCode'] == BENIN_CODE
        return df[mask] if mask.sum() > 0 else None

    except Exception as e:
        print(f"Erreur sur {url}: {e}")
        return None


def main():
    parser = argparse.ArgumentParser(description='Télécharge les données GDELT pour le Bénin')
    parser.add_argument('--year', type=int, default=2025)
    parser.add_argument('--month', type=int, default=1)
    parser.add_argument('--max-days', type=int, default=31, help='Nombre max de jours à traiter')
    args = parser.parse_args()

    print(f"Extraction GDELT — Bénin — {args.year}/{args.month:02d}")
    urls = get_gdelt_urls_for_month(args.year, args.month)[:args.max_days]

    frames = []
    for url in tqdm(urls, desc="Téléchargement"):
        df_day = download_and_filter_benin(url)
        if df_day is not None and len(df_day) > 0:
            frames.append(df_day)

    if frames:
        result = pd.concat(frames, ignore_index=True)
        out_path = RAW_DIR / f'gdelt_benin_{args.year}{args.month:02d}.parquet'
        result.to_parquet(out_path, index=False)
        print(f"\nSauvegarde : {out_path} ({len(result):,} événements)")
    else:
        print("Aucun événement Bénin trouvé pour cette période.")


if __name__ == '__main__':
    main()
