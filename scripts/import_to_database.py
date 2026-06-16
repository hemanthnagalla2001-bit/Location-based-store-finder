"""Load stores.csv into the SQLite database, applying schema and indexes.

Run from anywhere:
    python scripts/import_to_database.py
"""

import csv
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
SQL_DIR = os.path.join(BASE_DIR, "sql")

CSV_PATH = os.path.join(DATA_DIR, "stores.csv")
DB_PATH = os.path.join(DATA_DIR, "stores.db")
CREATE_TABLES_SQL = os.path.join(SQL_DIR, "create_tables.sql")
INDEXES_SQL = os.path.join(SQL_DIR, "indexes.sql")


def run_sql_script(connection, path):
    with open(path, "r", encoding="utf-8") as sql_file:
        connection.executescript(sql_file.read())


def read_csv_rows(csv_path):
    with open(csv_path, "r", encoding="utf-8") as csv_file:
        return list(csv.DictReader(csv_file))


def insert_rows(connection, rows):
    connection.executemany(
        """
        INSERT INTO stores (
            store_name, category, address, city, province, postal_code,
            latitude, longitude, phone, website, rating, opening_hours, services_available
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (
                row["storeName"],
                row["category"],
                row["address"],
                row["city"],
                row["province"],
                row["postalCode"],
                float(row["latitude"]),
                float(row["longitude"]),
                row["phone"],
                row["website"],
                float(row["rating"]),
                row["openingHours"],
                row["servicesAvailable"],
            )
            for row in rows
        ],
    )


def main():
    if not os.path.exists(CSV_PATH):
        raise FileNotFoundError(
            f"{CSV_PATH} not found. Run scripts/generate_store_data.py first."
        )

    os.makedirs(DATA_DIR, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    try:
        run_sql_script(connection, CREATE_TABLES_SQL)
        rows = read_csv_rows(CSV_PATH)
        insert_rows(connection, rows)
        run_sql_script(connection, INDEXES_SQL)
        connection.commit()
        count = connection.execute("SELECT COUNT(*) FROM stores").fetchone()[0]
        print(f"Imported {count} stores into {DB_PATH}")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
