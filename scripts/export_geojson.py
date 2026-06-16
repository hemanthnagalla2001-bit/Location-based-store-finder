"""Export the stores table to GeoJSON and CSV for use in the frontend and QGIS.

Run from anywhere:
    python scripts/export_geojson.py
"""

import csv
import json
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
QGIS_DIR = os.path.join(BASE_DIR, "qgis")

DB_PATH = os.path.join(DATA_DIR, "stores.db")
GEOJSON_OUTPUTS = [os.path.join(DATA_DIR, "stores.geojson"), os.path.join(QGIS_DIR, "stores.geojson")]
CSV_OUTPUTS = [os.path.join(QGIS_DIR, "stores.csv")]

FIELDNAMES = [
    "id", "store_name", "category", "address", "city", "province", "postal_code",
    "latitude", "longitude", "phone", "website", "rating", "opening_hours",
    "services_available",
]


def fetch_stores():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    try:
        return connection.execute("SELECT * FROM stores ORDER BY id").fetchall()
    finally:
        connection.close()


def to_geojson(rows):
    features = []
    for row in rows:
        features.append(
            {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [row["longitude"], row["latitude"]],
                },
                "properties": {
                    "id": row["id"],
                    "storeName": row["store_name"],
                    "category": row["category"],
                    "address": row["address"],
                    "city": row["city"],
                    "province": row["province"],
                    "postalCode": row["postal_code"],
                    "phone": row["phone"],
                    "website": row["website"],
                    "rating": row["rating"],
                    "openingHours": row["opening_hours"],
                    "servicesAvailable": row["services_available"],
                },
            }
        )
    return {"type": "FeatureCollection", "features": features}


def write_geojson(geojson, paths):
    for path in paths:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as geojson_file:
            json.dump(geojson, geojson_file, indent=2)


def write_csv(rows, paths):
    for path in paths:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(FIELDNAMES)
            for row in rows:
                writer.writerow([row[field] for field in FIELDNAMES])


def main():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(f"{DB_PATH} not found. Run scripts/import_to_database.py first.")

    rows = fetch_stores()
    geojson = to_geojson(rows)
    write_geojson(geojson, GEOJSON_OUTPUTS)
    write_csv(rows, CSV_OUTPUTS)

    print(f"Exported {len(rows)} stores to GeoJSON: {', '.join(GEOJSON_OUTPUTS)}")
    print(f"Exported {len(rows)} stores to CSV: {', '.join(CSV_OUTPUTS)}")


if __name__ == "__main__":
    main()
