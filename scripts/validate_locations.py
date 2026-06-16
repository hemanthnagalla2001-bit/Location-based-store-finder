"""Validate store records in the database for data quality issues.

Run from anywhere:
    python scripts/validate_locations.py
"""

import os
import sqlite3
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "stores.db")

REQUIRED_FIELDS = ["store_name", "category", "address", "city", "province"]
VALID_CATEGORIES = {
    "Grocery", "Pharmacy", "Electronics", "Clothing", "Restaurant",
    "Coffee Shop", "Hardware", "Fitness", "Bookstore", "Department Store",
}


def validate_row(row):
    issues = []

    for field in REQUIRED_FIELDS:
        if not row[field]:
            issues.append(f"missing {field}")

    if not (-90 <= row["latitude"] <= 90):
        issues.append(f"latitude out of range: {row['latitude']}")
    if not (-180 <= row["longitude"] <= 180):
        issues.append(f"longitude out of range: {row['longitude']}")
    if row["category"] not in VALID_CATEGORIES:
        issues.append(f"unrecognised category: {row['category']}")
    if row["rating"] is not None and not (0 <= row["rating"] <= 5):
        issues.append(f"rating out of range: {row['rating']}")

    return issues


def main():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(f"{DB_PATH} not found. Run scripts/import_to_database.py first.")

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    try:
        rows = connection.execute("SELECT * FROM stores").fetchall()
    finally:
        connection.close()

    total_issues = 0
    for row in rows:
        issues = validate_row(row)
        if issues:
            total_issues += len(issues)
            print(f"Store #{row['id']} ({row['store_name']}): {', '.join(issues)}")

    print(f"\nChecked {len(rows)} stores. Found {total_issues} issue(s).")
    sys.exit(1 if total_issues else 0)


if __name__ == "__main__":
    main()
